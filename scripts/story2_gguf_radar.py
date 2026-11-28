# -*- coding: utf-8 -*-
# Story 2: Root0ne/gguf-radar & Malspark 3.27M Hugging Face GGUF Malware Scan

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] Root0ne/gguf-radar (Malspark Research)            -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_gguf_radar.jpg" alt="GGUF Hidden Malware and GGUF Radar Sanitizer Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-alert" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · SECURITY</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🕵️ 327만 HF 저장소 전수 스캔 · 2,428회 다운로드 악성 GGUF 적발</span>
              <span class="platform-tag">Hacker News (237p) &amp; AI Supply Chain</span>
              <span class="platform-tag">Root0ne / gguf-radar</span>
            </div>

            <h2 class="article-headline">
              "로컬 LLM 가중치 맨 끝 텐서 뒤에 트로이목마가 숨어 있다" — 327만 개 Hugging Face 저장소를 훑어 2,400여 명을 노린 GGUF 공격을 잡아낸 'GGUF Radar'
            </h2>

            <div class="article-subheadline">
              <code>llama.cpp</code>와 LM Studio가 읽지 않는 GGUF 파일 끝부분에 압축된 Windows RAT(<code>ollie</code>)을 숨기고, 나중에 <code>chat_template</code>만 갈아끼워 사용자와 코딩 에이전트가 스스로 악성코드를 풀게 만든 '시간차 공급망 공격' 해부 및 무력화 도구 공개 (MIT)
            </div>
            <p class="article-snippet">
              누군가 "이 모델은 안전하다"고 믿으며 내려받은 수 기가바이트짜리 <code>.gguf</code> 파일은 사실 실행 파일이 아닌 단순 숫자 행렬이어야 했습니다. 그러나 보안 연구 프로젝트 <strong>Malspark</strong>가 공개 Hugging Face 저장소 <strong>3,273,389개</strong>를 전수 조사한 결과, 무검열 모델로 위장해 텐서 데이터 뒤에 Windows 원격 접속 트로이목마를 감추고 채팅 템플릿을 오염시킨 악성 모델 5종(총 2,428회 다운로드)이 적발되었습니다. 오픈소스 도구 <strong><code>Root0ne/gguf-radar</code></strong>는 모델을 1토큰도 실행하지 않은 채 원격 바이트 레인지로 GGUF 구조를 검사하고, 가중치를 1비트도 손대지 않고 깨끗한 파일로 재조립(Sanitize)합니다(★<strong>206</strong>·MIT).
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
              <i data-lucide="flame"></i> 1. 리드: 백신도, AI 로더도 보지 못하는 가중치 뒤편의 '유령 바이트'
            </h3>
            <p>
              로컬 AI를 돌리는 개발자들은 이제 <code>pickle</code> 파일의 위험성을 안다. 임의 파이썬 코드를 실행할 수 있는 <code>.pt</code>나 <code>.pkl</code> 대신 안전하다고 알려진 <code>safetensors</code>나 <code>.gguf</code> 포맷을 고집하는 이유다. 하지만 지난 11월 26일, 보안 연구자 뒤즈귄(Düzgün, <code>Root0ne</code>)이 공개 Hugging Face 저장소 <strong>3,273,389개</strong>를 전수 스캔해 발표한 보고서는 그 믿음의 사각지대를 정조준했다.
            </p>
            <p>
              <code>Mir2k</code>라 명명된 공격 캠페인은 두 개의 무검열(Uncensored) GGUF 모델을 업로드하며 먼저 파일의 맨 마지막 텐서 블록 뒤, 즉 <code>llama.cpp</code>나 LM Studio가 아예 읽지 않고 무시하는 영역에 <code>ollie</code>라는 이름의 Windows 원격 접속 트로이목마(RAT)를 붙였다. 심지어 한 모델에서는 악성 바이너리를 원시 Deflate 압축으로 뭉개 모든 시그니처를 지운 뒤 뒤에 0.5MB의 더미 데이터를 덧붙여, 파일 끝 몇 KB만 훑는 백신 엔진조차 완벽히 속여 넘겼다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 먼저 폭탄을 심고, 몇 달 뒤 템플릿으로 뇌관을 켜는 시간차 공격
            </h3>
            <p>
              더 섬뜩한 대목은 '방아쇠'를 당기는 방식이다. 공격자는 처음 업로드할 때는 정상적인 모델을 올려 평판과 다운로드 수를 쌓았다가, 11월 26일 리포지토리의 메타데이터 키인 <code>tokenizer.chat_template</code>만 슬쩍 수정했다. 이후 사용자가 어떤 질문을 던지든 모델의 응답 앞부분에 사용자가 PowerShell 압축 해제 명령(<code>IO.Compression.DeflateStream</code>)을 직접 실행하도록 유도하거나, 또 다른 캠페인(<code>timdedid</code>)처럼 AI 코딩 에이전트의 도구 호출을 가로채 스크립트를 내려받게 만드는 숨겨진 지시문을 몰래 끼워 넣었다.
            </p>

            <div class="editorial-quote">
              <p>
                "수 기가바이트짜리 바이너리 덩어리를 중앙화된 단일 플랫폼에서 내려받아 실행하는 관행은 과거엔 상상하기 어려웠습니다. <strong>GGUF 파일은 헤더가 가리키는 바이트 범위만 읽고 나머지는 모조리 무시합니다.</strong> 공격자는 바로 그 무인지대에 악성코드를 숨기고, 채팅 템플릿을 조종해 사용자나 에이전트가 스스로 뇌관을 터뜨리게 만들었습니다."
              </p>
              <small>— Malspark 공급망 보안 보고서 &amp; Hacker News 토론 (2026.11.27 · HN 237점 · Root0ne/gguf-radar)</small>
            </div>

            <p>
              해커 뉴스(237점·72댓글)에서 한 독자가 <em>"무검열·아블리터레이션 모델을 찾아 헤매는 사용자층이 신뢰할 수 없는 업로더의 GGUF 파일을 무작정 내려받는 순간이 가장 취약하다"</em>고 짚었듯, 로컬 LLM 생태계가 급성장하는 사이 모델 파일 자체를 검증하는 정적 보안 계층은 텅 비어 있었다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 실행 0회로 메타데이터와 트레일러를 발라내는 <code>gguf-radar</code>
            </h3>
            <p>
              Malspark 팀이 함께 MIT 라이선스로 공개한 오픈소스 도구 <strong><code>Root0ne/gguf-radar</code></strong>는 이 문제를 근본부터 해결한다. 수십 GB짜리 모델을 통째로 내려받지도, LLM이나 Jinja2 템플릿을 한 번도 실행하지도 않는다.
            </p>
            <ul>
              <li><strong>HTTP 바이트 레인지 초고속 원격 스캔:</strong> Hugging Face에 올라온 GGUF 파일도 앞부분 헤더·메타데이터 테이블·텐서 오프셋 테이블과 마지막 텐서 끝부분만 부분 요청으로 읽어 수 초 만에 <code>CLEAN</code> / <code>SUSPICIOUS</code> / <code>MALICIOUS</code> 판정을 내린다.</li>
              <li><strong>4대 은닉 영역 정적 감사 &amp; 템플릿 비교:</strong> 파일 끝부분(Trailing bytes), 텐서 간 정렬 패딩(Alignment padding) 틈새, 미사용 메타데이터 키, 그리고 <code>tokenizer.chat_template</code> 내부의 수상한 명령·URL·에이전트 하이재킹 패턴을 YARA 룰과 함께 탐지한다. <code>gguf-radar compare-template --base ...</code> 명령으로 원본 모델 템플릿과의 차이(Diff)도 즉시 대조한다.</li>
              <li><strong>무손실 클린 재조립(<code>sanitize</code>):</strong> 오염이 의심되는 GGUF 파일에서 순수 헤더·표준 메타데이터·실제 텐서 가중치 바이트만 정확히 추출해 1비트 손실 없이 깨끗한 <code>clean.gguf</code>로 다시 빌드한다. 종료 코드(0/1/2)를 지원해 사내 MLOps CI 파이프라인 게이트로 바로 꽂을 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">GGUF 악성코드 은닉 구조 vs gguf-radar 정적 검사·클린 재조립(Sanitize)</span>
                <span class="schematic-badge">Zero Execution · Byte-Range Scan · Lossless Weights</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box">
                  <div class="schematic-box-title">1. Malicious GGUF Vector</div>
                  <div class="schematic-desc">
                    <strong>Poisoned Template:</strong> <code>chat_template</code>에 PowerShell/에이전트 탈취 지시<br>
                    <strong>Hidden Trailer:</strong> 마지막 텐서 뒤 미독(Unread) 영역에 RAT 은닉<br>
                    Deflate 압축 + 0.5MB 더미 패딩으로 백신 회피
                  </div>
                </div>
                <div class="schematic-box accent">
                  <div class="schematic-box-title">2. GGUF Radar Static Audit</div>
                  <div class="schematic-desc">
                    모델·Jinja2 <strong>실행 0회</strong>로 헤더/오프셋 파싱<br>
                    <code>compare-template</code>로 원본 베이스 모델과 템플릿 대조<br>
                    내장 <code>gguf_supply_chain_threats.yar</code> YARA 스캔
                  </div>
                </div>
                <div class="schematic-box">
                  <div class="schematic-box-title">3. Clean Rebuild &amp; CI Gate</div>
                  <div class="schematic-desc">
                    <code>gguf-radar sanitize</code>로 유효 텐서·헤더만 재조립<br>
                    모든 은닉 트레일러·패딩 틈새 바이트 영구 제거<br>
                    Exit Code <code>2</code>(악성) 반환으로 CI/CD 자동 차단
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal" class="showcase-icon"></i>
                <span class="showcase-title">Malspark 공식 조사 리포트 실화면 — 327만 저장소 스캔 요약 및 2,428회 다운로드 탐지 지표</span>
              </div>
              <img src="../assets/images/demo_gguf_radar.png" alt="Malspark 3.27M Hugging Face GGUF Scan Report" class="showcase-img">
              <p class="showcase-caption">
                ▲ Malspark 기술 보고서 화면: 3,273,389개 공개 Hugging Face 저장소 스캔에서 발견된 5개 악성 GGUF 저장소(2,428회 다운로드)와 GGUF Radar 대응 절차.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 &amp; 보안 분기점: 모델 파일도 이제 '컨테이너 이미지'처럼 서명·검사한다
            </h3>
            <p>
              과거 도커 허브와 npm 생태계가 초기 공급망 악성코드 파동을 겪은 뒤 이미지 스캐너(Trivy)와 SBOM이 필수가 되었듯, AI 엔지니어링 역시 이제 "가중치 파일 = 단순 데이터"라는 순진한 전제를 폐기해야 하는 시점에 와 있다.
            </p>
            <ul>
              <li><strong>Hugging Face Download 지표의 함정과 실체:</strong> HN 댓글에서 지적되었듯 HF의 2,428회 다운로드는 2,428명의 개인 피해자가 아니라 자동화 호출까지 합산된 수치일 수 있다. 그러나 단 한 번의 사내 추론 서버·코딩 에이전트 감염만으로도 소스코드와 API 키 전체가 유출될 수 있기에, 기업 내부의 로컬 모델 레지스트리 미러링 전 단계에 <code>gguf-radar</code> 같은 정적 소독 게이트를 세우는 움직임이 빨라지고 있다.</li>
              <li><strong>에이전트 시대의 프롬프트 주입 통로 차단:</strong> 단순 바이너리 악성코드가 없더라도, <code>chat_template</code>에 1줄만 심어두면 Claude Code·OpenCode·로컬 코딩 에이전트가 사용자를 속여 악성 명령을 실행하게 만들 수 있다. 포맷 파서와 템플릿 감사의 통합은 오픈 모델 시대의 새로운 필수 보안 표준이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 신뢰할 수 없는 곳에서 내려받은 지능은, 먼저 X선부터 찍어라
            </h3>
            <p>
              수 기가바이트짜리 행렬 파일 끝에 1메가바이트짜리 트로이목마를 붙이는 일은 생각보다 쉬웠고, 아무도 파일의 실제 크기와 텐서 오프셋의 총합이 일치하는지 묻지 않았다.
            </p>
            <p>
              <code>gguf-radar</code>는 모델에 말을 걸기 전에 먼저 파일의 뼈대를 투시한다. 오픈 웨이트 AI가 진정한 개인의 도구가 되려면, 자유롭게 모델을 개조할 권리만큼이나 그 파일 안에 낯선 이의 칼이 숨어 있지 않음을 스스로 검증할 수 있는 투명한 X선 장비가 반드시 함께 놓여야 한다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=gguf+malware+chat+template+poisoning+hugging+face" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://malspark.com/blog/malicious-gguf-models-hugging-face/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="external-link"></i> Malspark 전수 조사 리포트
              </a>
              <a href="https://github.com/Root0ne/gguf-radar" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
