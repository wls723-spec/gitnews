#!/usr/bin/env bash
# run_daily.sh - GitNews 데일리 오픈소스 & AI 트렌드 자동 발행 스크립트
# - 무한 행 방지 및 실행 타임아웃
# - 파일 기반 OAuth 토큰 강제 (cron 환경에서 GNOME Keyring 구계정 로드 방지)
# - 실행 전/실패 시 계정 우선순위 및 할당량 자동 전환
# - 실패 시 재시도 (최대 3회 백오프) 및 긴급 자가복구
set -eo pipefail

export LANG=ko_KR.UTF-8
export LC_ALL=ko_KR.UTF-8
export PATH="/home/jini/.local/bin:/usr/local/bin:/usr/bin:/bin:$PATH"

# Force agy CLI to use the file-based OAuth token (~/.gemini/antigravity-cli/antigravity-oauth-token)
# managed by Hermes WebUI & agy_quota_priority, instead of stale GNOME Keyring entries under cron.
if [ -z "${SSH_CONNECTION:-}${SSH_CLIENT:-}${SSH_TTY:-}" ]; then
  export SSH_CONNECTION="127.0.0.1 1 127.0.0.1 22"
fi

WORKSPACE="/home/jini/workspace/gitnews"
LOG_FILE="$WORKSPACE/cron.log"
TODAY=$(date '+%Y-%m-%d')
TARGET_HTML="$WORKSPACE/news/${TODAY}.html"
AGY_BIN="/home/jini/.local/bin/agy"
QUOTA_PRIORITY_SCRIPT="/home/jini/workspace/hermes/data/hermes_home/scripts/agy_quota_priority.py"
WEBUI_BASE="http://127.0.0.1:8787"

TMP_OUT=""
cleanup() {
  if [ -n "${TMP_OUT:-}" ] && [ -f "$TMP_OUT" ]; then
    rm -f "$TMP_OUT"
  fi
}
trap cleanup EXIT

log() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" >> "$LOG_FILE"
}

sync_agy_account() {
  if [ -f "$QUOTA_PRIORITY_SCRIPT" ]; then
    log "Syncing AGY account priority via agy_quota_priority.py..."
    python3 "$QUOTA_PRIORITY_SCRIPT" --verbose >> "$LOG_FILE" 2>&1 || \
      log "⚠️ agy_quota_priority.py returned non-zero (non-fatal)."
  fi

  local usage_summary=""
  if usage_summary=$(timeout 20 "$AGY_BIN" usage 2>&1 | tr '\r' '\n' | sed -E 's/\x1b\[[0-9;]*[A-Za-z]//g' | grep -E '(Models|models|Limit|Quota:|Remaining)' || true); then
    if [ -n "$usage_summary" ]; then
      log "AGY quota snapshot:"
      while IFS= read -r line; do
        echo "  $line" >> "$LOG_FILE"
      done <<< "$usage_summary"
    else
      log "⚠️ agy usage returned empty Quota summary."
    fi
  else
    log "⚠️ Failed to fetch agy usage summary (non-fatal)."
  fi
}

fallback_agy_account_on_quota() {
  log "Attempting automatic AGY account fallback via Hermes WebUI..."
  WEBUI_BASE="$WEBUI_BASE" python3 - <<'PY' >> "$LOG_FILE" 2>&1 || true
import datetime as dt
import json
import os
import urllib.error
import urllib.request

base = os.environ.get("WEBUI_BASE", "http://127.0.0.1:8787")

def ts_log(msg: str) -> None:
    ts = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {msg}", flush=True)

def http_json(method: str, url: str, body: dict | None = None, timeout: float = 20.0) -> dict:
    data = None
    headers = {"Accept": "application/json"}
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))

def gemini_min_remaining(acc: dict) -> float | None:
    if acc.get("status") != "ok":
        return None
    min_rem = None
    for grp in acc.get("groups") or []:
        if not isinstance(grp, dict):
            continue
        gid = str(grp.get("id") or "").strip().lower()
        gname = str(grp.get("name") or grp.get("displayName") or "").strip().lower()
        if gid != "gemini" and "gemini" not in gname:
            continue
        for b in grp.get("buckets") or []:
            rem = b.get("remaining_percent")
            if rem is None:
                continue
            rem_f = float(rem)
            if min_rem is None or rem_f < min_rem:
                min_rem = rem_f
    return min_rem

try:
    overview = http_json("GET", f"{base}/api/quota/overview?refresh=1")
except Exception as exc:
    ts_log(f"⚠️ Fallback skipped: WebUI overview unreachable ({exc})")
    raise SystemExit(0)

agy = overview.get("antigravity") or {}
accounts = agy.get("accounts") or []
active_id = str(agy.get("active_account_id") or "").strip()
active_email = str(agy.get("active_email") or "").strip().lower()

best = None
best_rem = -1.0
for acc in accounts:
    if not isinstance(acc, dict):
        continue
    acc_id = str(acc.get("id") or "").strip()
    acc_email = str(acc.get("email") or "").strip().lower()
    if (active_id and acc_id == active_id) or (active_email and acc_email == active_email):
        continue
    rem = gemini_min_remaining(acc)
    if rem is not None and rem > 0.0 and rem > best_rem:
        best_rem = rem
        best = acc

if not best:
    ts_log("⚠️ Fallback found no alternate account with remaining Gemini quota > 0%.")
    raise SystemExit(0)

target_id = str(best.get("id") or "")
target_email = str(best.get("email") or target_id)
try:
    res = http_json("POST", f"{base}/api/quota/antigravity/select", {"account_id": target_id})
    if res.get("ok"):
        ts_log(f"✓ Switched AGY account for retry: {active_email or active_id} -> {target_email} (gemini_min={best_rem:.1f}%)")
    else:
        ts_log(f"⚠️ AGY account fallback rejected for {target_email}: {res}")
except Exception as exc:
    ts_log(f"⚠️ Failed to switch AGY account to {target_email}: {exc}")
PY
}

echo "============================================================" >> "$LOG_FILE"
log "Starting GitNews Daily Generation for ${TODAY}..."
echo "============================================================" >> "$LOG_FILE"

cd "$WORKSPACE"

sync_agy_account

MAX_RETRIES=3
SUCCESS=false

for attempt in $(seq 1 $MAX_RETRIES); do
  log "[Attempt $attempt/$MAX_RETRIES] Running daily generation pipeline via agy..."
  TMP_OUT=$(mktemp)

  # Run agy with a 20-minute safety timeout to prevent permanent hanging
  set +e
  timeout 1200 "$AGY_BIN" --dangerously-skip-permissions -p "$WORKSPACE 오늘거(${TODAY}) 지침서대로 완성해서 배포까지 해줘" 2>&1 | tee -a "$LOG_FILE" > "$TMP_OUT"
  AGY_EXIT=${PIPESTATUS[0]}
  set -e

  if [ "$AGY_EXIT" -eq 0 ]; then
    # Verify if target file exists and is not empty
    if [ -s "$TARGET_HTML" ]; then
      log "✓ Verification passed: ${TARGET_HTML} exists and is populated."
      SUCCESS=true
      rm -f "$TMP_OUT"
      TMP_OUT=""
      break
    else
      log "✗ Attempt $attempt failed: ${TARGET_HTML} does not exist or is empty."
    fi
  else
    log "✗ Attempt $attempt exited with status ${AGY_EXIT} or timed out."
    if grep -qE "RESOURCE_EXHAUSTED|Individual quota reached|code 429" "$TMP_OUT"; then
      log "⚠️ Quota/429 error detected on attempt $attempt. Refreshing account priority and attempting fallback..."
      sync_agy_account
      fallback_agy_account_on_quota
    fi
  fi

  rm -f "$TMP_OUT"
  TMP_OUT=""

  if [ "$attempt" -lt "$MAX_RETRIES" ]; then
    log "Waiting 30 seconds before retry..."
    sleep 30
  fi
done

# If all normal attempts failed, trigger emergency self-healing call with error logs
if [ "$SUCCESS" = false ]; then
  log "⚠️ All $MAX_RETRIES standard attempts failed! Triggering emergency self-healing agy run..."
  set +e
  timeout 1200 "$AGY_BIN" --dangerously-skip-permissions -p "긴급: $WORKSPACE 오늘자(${TODAY}) 기사 자동 생성이 3회 연속 실패했습니다. 최근 cron.log 오류를 분석하여 원인을 즉시 해결하고 오늘자 뉴스를 반드시 생성 및 배포해주세요." >> "$LOG_FILE" 2>&1
  HEAL_EXIT=$?
  set -e
  if [ "$HEAL_EXIT" -eq 0 ] && [ -s "$TARGET_HTML" ]; then
    log "✓ Emergency self-healing run succeeded: ${TARGET_HTML} exists."
    SUCCESS=true
  else
    log "✗ Emergency self-healing run also failed (exit=${HEAL_EXIT})."
  fi
fi

PUBLIC_SITE="$WORKSPACE/public_site"
log "Syncing static output to ${PUBLIC_SITE}..."
if mkdir -p "$PUBLIC_SITE/news" \
  && cp -a "$WORKSPACE/index.html" "$PUBLIC_SITE/index.html" \
  && cp -a "$WORKSPACE/news/"*.html "$PUBLIC_SITE/news/"; then
  log "✓ public_site synced successfully."
else
  log "⚠️ public_site sync failed (non-fatal; deployment continues)."
fi

log "GitNews Daily Generation Script Finished."
