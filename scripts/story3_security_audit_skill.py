# -*- coding: utf-8 -*-
# Story 3: cloudflare/security-audit-skill

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] cloudflare/security-audit-skill                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_security_audit_skill.jpg" alt="Cloudflare Security Audit Skill Multi-Phase Harness Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🛡️ 오늘 ★835 (총 ★86,981 · 포크 6,355) · MIT</span>
              <span class="platform-tag">AppSec Agent Harness</span>
              <span class="platform-tag">cloudflare / security-audit-skill</span>
            </div>

            <h2 class="article-headline">
              "발견한 에이전트는 절대 검증하지 않는다" — Cloudflare 사내 취약점 사냥꾼의 씨앗 <code>security-audit-skill</code>, 스크립트 유닛 리뷰로 대개편
            </h2>

            <div class="article-subheadline">
              12개 파일 단위 병렬 유닛 리뷰, git 베이스라인 증분 CI, 14종 공격 클래스 팩, 제2의 독립 검증 에이전트를 무의존 Node.js 게이트로 묶은 오픈소스 보안 감사 스킬
            </div>
            <p class="article-snippet">
              코딩 에이전트에게 "이 코드 보안 취약점 찾아줘"라고 시키면 대충 훑어보고 오탐 투성이 체크리스트를 내놓기 일쑤입니다. Cloudflare가 자사 전사 취약점 발굴 하네스(<code>Build your own vulnerability harness</code>)의 원형으로 공개한 <strong><code>cloudflare/security-audit-skill</code></strong>(오늘 <strong>+835스타</strong>, 총 <strong>86,981스타</strong>)은 최근 스크립트 기반 <code>unit-review</code>·<code>diff-review</code> 아키텍처로 전면 재구축되며 다시 폭발적인 주목을 받고 있습니다. 중간 규모 저장소 전체 감사를 $17~51·1~2.5시간 내에 끝내고 SARIF·베이스라인까지 출력합니다.
            </p>
            <div class="article-action">
              <span>메모 펼치기</span>
              <i data-lucide="chevron-down" class="chevron-icon"></i>
            </div>
          </div>
        </div>

        <div class="article-detail" onclick="event.stopPropagation()">
          <div class="editorial-content">

            <h3 class="editorial-section-title">
              <i data-lucide="flame"></i> 1. 리드: SAST 정규식 룰이 놓치는 논리 결함, 이제 수십 개의 읽기 전용 에이전트가 유닛 단위로 찢어 본다
            </h3>
            <p>
              전통적인 정적 분석기(SAST)는 패턴 매칭에는 빠르지만, "왜 인증 미들웨어를 우회하는 특정 라우트에서만 테넌트 격리가 풀리는가" 같은 문맥적·설계적 결함 앞에서는 장님이 된다. 반대로 LLM에게 거대한 모노레포를 통째로 던져주면 컨텍스트 윈도우 중간이 흐려지면서 가장 치명적인 파일 몇 개를 건너뛴다.
            </p>
            <p>
              Cloudflare 보안 AI 리서치 팀이 <strong><code>cloudflare/security-audit-skill</code></strong>을 통해 내놓은 해법은 거창한 상용 플랫폼이 아니라 <strong>"외부 패키지 의존성이 전혀 없는 Node.js 스크립트(.cjs)와 엄격한 에이전트 분업 계약"</strong>이다. OpenCode, Claude Code, Codex, Pi(`omp`)의 스킬 폴더에 복사해 넣은 뒤 <code>security audit this codebase</code>라고 말하면, 에이전트는 즉시 저장소를 분석해 투입할 에이전트 수와 예상 비용·시간을 사용자에게 먼저 보고하고 허락을 받은 뒤에야 수십 개의 읽기 전용 감사 군단을 출격시킨다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>적대적 검증(Adversarial Validation)이 핵심이다.</strong> <strong>결함을 찾아낸 에이전트는 결코 그 결함을 확정(verify)하지 못한다.</strong> 반드시 맥락이 분리된 제2의 모델이 원시 코드 경로를 역추적해 과장이나 오탐을 기각해야만 보고서에 오른다."
              </p>
              <small>— cloudflare/security-audit-skill 설계 원칙(Design Principles) 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 8만 7천 스타 스킬이 최근 '유닛 리뷰 + 증분 CI'로 진화했는가
            </h3>
            <p>
              초기 버전이 120~150개 에이전트를 6~9시간 동안 돌려 샌드박스 재현까지 시도하는 중량급 '6단계 감사(Six-phase audit)' 중심이었다면, 최근(11월 말~12월 초) 대규모 재건축을 거치며 이 저장소는 <strong>일상적 CI/CD와 PR 리뷰에 즉시 투입 가능한 '유닛 리뷰(Unit Review) + 디프 리뷰(Diff Review)' 이중 엔진</strong>으로 거듭났다.
            </p>
            <p>
              실측 벤치마크가 그 이유를 증명한다. Cloudflare 팀이 `gpt-6.1-sol` 및 `claude-opus-5-5`(`medium` effort)로 측정한 결과, 47개 유닛 규모 서비스 전체 감사는 약 $17(1~1.7시간), 65개 유닛은 약 $20(2시간), 183개 유닛 대규모 프레임워크도 225개 에이전트로 약 $51(2.5시간)에 완주했다. 게다가 한 번 전체 감사를 돌아 <code>baseline.json</code>(파일별 콘텐츠 ID와 기존 결함 목록)을 만들어 두면, 매일 밤 도는 증분 감사(<code>--stale-only</code>)는 변경된 파일이 속한 <strong>약 13%의 유닛만 다시 읽어 토큰 비용을 기존 대비 16~20% 수준</strong>으로 떨어뜨린다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 14종 공격 클래스 패킷 빌더와 제2 검증 게이트
            </h3>
            <p>
              어떻게 외부 npm 패키지 하나 없이 에이전트들의 환각을 통제하고 재현 가능한 보안 리포트(<code>FINAL-REPORT.md</code>, <code>findings.json</code>, SARIF)를 뽑아내는가? 저장소 내부에는 정교한 결정론적 파이프라인이 깔려 있다:
            </p>
            <ul>
              <li><strong>무의존 유닛 분할 &amp; 14종 도메인 공격 패킷 (<code>unit-review/plan-units.cjs</code> &amp; <code>framework-defaults.cjs</code>):</strong> 저장소 파일을 약 12개 단위의 독립 유닛으로 자르고, 각 유닛의 코드 성격에 맞춰 메모리 안전성(<code>MEMORY-SAFETY-AND-BINARY.md</code>), AI/LLM 프롬프트 인젝션(<code>AI-AND-LLM.md</code>), HTTP/인증(<code>WEB-PROTOCOL-AND-AUTH.md</code>), 공급망·릴리스(<code>SUPPLY-CHAIN-AND-RELEASE.md</code>), 멀티테넌트 생명주기(<code>DATA-ISOLATION-AND-LIFECYCLE.md</code>) 등 특화 공격 클래스와 프레임워크 보안 기본값 6KB를 동적으로 꽂아 넣어 패킷을 생성한다.</li>
              <li><strong>이중 패스(Two-Pass) + 크로스유닛(Cross-Unit) &amp; 생명주기 감사:</strong> 각 유닛 리뷰어는 ① 입력에서 실행 지점까지의 순방향 패스, ② 필수 보안 제어 누락을 짚는 역방향 패스를 돈다. 이어 <code>cross-unit.cjs</code>가 유닛 간 경계 문제를 잇고, <code>advise.cjs</code>가 추천하는 생애주기 만료·경쟁 상태(lifecycle), 동급 라우트 누락 비교(entry-point), Git 보안 수정 이력 재발 추적(<code>--history</code>), OSV 의존성 도달성(<code>deps/scan-deps.cjs</code>) 패스를 연쇄 실행한다.</li>
              <li><strong>엄격한 JSON 스키마 게이트와 독립 반증(<code>merge-units.cjs</code> &amp; <code>diff-review/gate.cjs</code>):</strong> 단일 실행은 전체 잠재 취약점의 약 절반만 건진다는 실측 교훈에 따라, <code>--also</code> 병합 및 상위 결함 재검색(<code>variant.md</code>), 그리고 10개 결함당 1명씩 붙는 제2의 검증 에이전트가 '심각도 과장'과 '심층 방어 부재(단순 권고사항)'를 걸러내 <code>confirmed</code> / <code>conditional</code> / <code>refuted</code> 판정을 내린다.</li>
              <li><strong>OS 강제 샌드박스 경계 (6-Phase 모드):</strong> 코드를 실제로 실행해 익스플로잇을 재현해야 하는 6단계 감사에서는 외부 네트워크 차단·허용 환경변수 화이트리스트·리소스 제한이 걸린 OS 샌드박스가 없으면 절대 코드를 실행하지 않고 <code>needs_validation</code> 상태로 안전하게 멈춘다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Cloudflare security-audit-skill 3모드 계층형 에이전트 보안 감사 파이프라인</span>
                <span class="schematic-badge">Zero-Dep Node.js (.cjs) · SARIF &amp; Baseline · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Planner &amp; Attack Packets</div>
                  <div class="schematic-desc">
                    <strong><code>advise.cjs</code> + <code>plan-units.cjs</code></strong><br>
                    ~12파일 유닛 분할 · 14종 공격 클래스 자동 매칭<br>
                    <code>THREAT-MODEL.md</code> &amp; 프레임워크 기본값 주입
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Parallel Hunters &amp; Cross-Pass</div>
                  <div class="schematic-desc">
                    읽기 전용 에이전트 유닛별 2-Pass 병렬 감사<br>
                    <strong><code>cross-unit.cjs</code></strong> · 라이프사이클 · Git 히스토리<br>
                    <code>deps/scan-deps.cjs</code> OSV 도달성 판별
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Adversarial Gate &amp; CI Diff</div>
                  <div class="schematic-desc">
                    제2의 모델 독립 검증(<code>confirmed</code> / <code>refuted</code>)<br>
                    <strong><code>baseline.json</code></strong> · SARIF · Code Quality 출력<br>
                    <strong><code>diff-review/gate.cjs</code></strong> 기존 결함 제외 후 PR 차단
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="shield-check" class="showcase-icon"></i>
                <span class="showcase-title">공식 감사 워크플로우 매트릭스 — cloudflare/security-audit-skill</span>
              </div>
              <img src="../assets/images/demo_security_audit_skill.png" alt="Cloudflare Security Audit Skill Workflow Modes and Outputs" class="showcase-img">
              <p class="showcase-caption">
                ▲ cloudflare/security-audit-skill 공식 저장소(README)에 명세된 3대 감사 워크플로우 매트릭스. 전체 코드베이스용 Unit Review(`advise.cjs` + `FINAL-REPORT.md` + `baseline.json`), CI용 Diff Review, 샌드박스 재현용 Six-phase audit의 에이전트 구조와 산출물 규격을 한눈에 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 빅테크 내부 보안 하네스의 MIT 개방과 프라이버시 경계
            </h3>
            <p>
              수억 원대 연간 라이선스를 받는 엔터프라이즈 앱섹(AppSec) 및 AI 펜테스팅 벤더들이 속속 등장하는 가운데, 인터넷 트래픽의 심장부를 지키는 Cloudflare가 자사 취약점 발굴 하네스의 근간을 <code>MIT</code> 라이선스로 통째로 풀어버린 파장은 작지 않다.
            </p>
            <ul>
              <li><strong>데이터 주권(Zero Third-Party SaaS):</strong> 소스 코드를 외부 보안 스타트업 서버로 업로드할 필요 없이, 개발 팀이 이미 계약한 모델 프로바이더(Claude Code, OpenCode, Codex)의 하네스 안에서만 모든 감사가 완결된다. 공개 패키지 버전을 OSV에 조회하거나 의존성 소스를 내려받기 전에도 반드시 인간에게 사전 승인을 구하도록 설계됐다.</li>
              <li><strong>실전 보안 운영과의 조율:</strong> 저장소 자체가 "단일 실행은 전체 결함의 절반 정도만 잡으므로 중요 코드는 2회 병합(<code>--also</code>)하라", "모든 보고 리드에는 실행 검증 없는 코드 리딩 추론이므로 조치 전 직접 확인하라"는 한계를 투명하게 공개한다. 또한 발견된 결함과 <code>baseline.json</code>을 공개 저장소에 커밋하지 말 것을 경고하며 오픈소스 보안 공시의 책임 경계까지 가이드라인에 못 박았다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 보안 감사는 '더 똑똑한 단일 프롬프트'가 아니라 '결함 있는 인간과 AI를 견제하는 절차'다
            </h3>
            <p>
              소프트웨어 보안에서 가장 위험한 환상은 "AI가 한 번 훑고 문제없다고 했다"는 안도감이다.
            </p>
            <p>
              <strong><code>cloudflare/security-audit-skill</code></strong>은 단 한 줄의 마법 프롬프트 대신, 파일을 12개씩 쪼개고, 공격 클래스를 14개로 나누고, 찾은 놈과 검증하는 놈을 갈라놓고, 변경분만 베이스라인과 대조하는 집요한 '감사 절차의 코드화'를 보여준다. 에이전트 시대의 앱섹 표준은 바로 이 무의존 스크립트 폴더 위에서 자라고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Cloudflare+security+audit+skill+vulnerability+harness" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/cloudflare/security-audit-skill" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
