# -*- coding: utf-8 -*-
# Story 3: KeygraphHQ/shannon

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] KeygraphHQ/shannon                                -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_shannon.jpg" alt="Shannon Autonomous AI Pentester Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★672 (총 ★54,026 · 포크 6,632) · AGPL-3.0 · v3.7.0</span>
              <span class="platform-tag">Autonomous AI Pentester</span>
              <span class="platform-tag">KeygraphHQ / shannon</span>
            </div>

            <h2 class="article-headline">
              "익스플로잇이 성공하지 못하면 리포트에 한 줄도 못 쓴다" — 5.4만 스타 <code>Shannon</code>, 바이브 코딩 시대의 364일 보안 공백을 메우다
            </h2>

            <div class="article-subheadline">
              소스코드를 읽고 공격 경로를 추론한 뒤 실제 브라우저·CLI로 라이브 앱을 뚫어 PoC까지 입증하는 자율 AI 모의해킹 에이전트 (<code>v3.7.0</code> &amp; Git 워크트리 직접 스캔 지원)
            </div>
            <p class="article-snippet">
              Claude Code와 Cursor로 매일 기능을 배포하지만, 모의해킹(Pentest)은 1년에 단 한 번뿐인 나머지 364일의 보안 공백이 프로덕션을 위협하고 있습니다. 오늘 GitHub 트렌딩에서 <strong>+672스타</strong>(총 <strong>54,026스타</strong>)를 기록한 Keygraph의 <strong><code>KeygraphHQ/shannon</code></strong>은 정보이론의 아버지 클로드 섀넌(Claude Shannon)의 이름에서 유래한 자율 AI 펜테스터입니다. 정적 분석기 특유의 수백 개 오탐 경고 대신, 도커 워커와 브라우저 자동화로 <strong>실제 익스플로잇을 실행해 뚫린 취약점만 증명</strong>하고 SARIF 표준 리포트로 뱉어냅니다.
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
              <i data-lucide="flame"></i> 1. 리드: 1년에 한 번 받는 모의해킹 보고서가 무용지물이 된 날
            </h3>
            <p>
              과거의 소프트웨어 릴리스 주기는 분기나 반기 단위였고, 외부 보안 컨설턴트를 불러 모의해킹을 수행하는 연례 행사가 나름의 방어선 노릇을 했다. 그러나 AI 코딩 에이전트가 하루에도 수십 번씩 새로운 API 엔드포인트와 인증 로직을 머지하는 2026년 현재, 연 1회 모의해킹은 나머지 364일 동안 구멍 뚫린 배를 띄워놓고 항해하는 것이나 다름없다. 그렇다고 기존 SAST/DAST 스캐너를 CI에 달아놓으면, 맥락 없는 "잠재적 위험(Potential Issue)" 수백 건을 쏟아내어 개발자들이 알림을 통째로 무시하게 만든다.
            </p>
            <p>
              <strong><code>KeygraphHQ/shannon</code></strong>은 보안 엔지니어들이 수십 년간 외면해 온 '오탐(False Positive) 홍수'를 단 하나의 철칙으로 잘라냈다. 바로 <strong>"No exploit, no report(익스플로잇이 없으면 리포트도 없다)"</strong>다. Shannon은 소스코드를 먼저 화이트박스 관점에서 해독해 잠재적 공격 벡터를 찾고, 곧장 살아 움직이는 스테이징 웹 앱과 API를 향해 헤드리스 브라우저와 커맨드라인 툴을 쏘아 실제 침투를 시도한다. 작동하는 개념증명(PoC)으로 문이 열렸을 때만 최종 보안 보고서에 기록한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>본질적으로 모의해킹은 정보이론의 문제다.</strong> 매번의 프로브(Probe)는 시스템 상태에 대한 불확실성을 줄여나가는 과정이며, <strong>Shannon은 소스코드 분석과 실전 익스플로잇 실행을 결합해 오직 검증된 공격 경로만 보고한다.</strong>"
              </p>
              <small>— Keygraph Shannon 설계 철학 및 README 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: <code>v3.7.0</code>과 Git 워크트리 스캔, 그리고 다중 모델 벤치마크 공개
            </h3>
            <p>
              Shannon이 5만 4천 스타를 돌파하고 오늘 다시 급상승한 배경에는 실전 CI/CD 통합성과 투명한 모델 벤치마크가 있다. 최신 <code>v3.7.0</code>(12월 2일 릴리스)에서는 느린 사내 모델 엔드포인트에 맞춘 스캔 타임아웃 튜닝과 스캔 시작 전 xAI/OpenAI 사이버 보안 접근 권한 사전 검증(<code>#552</code>), 그리고 개발자가 브랜치를 오가며 즉시 검증할 수 있는 <strong>Git 워크트리(Worktree) 직접 스캔</strong> 논의 및 워크플로우가 고도화됐다.
            </p>
            <p>
              또한 Keygraph 팀은 Doyensec의 AI 애플리케이션 보안 테스트 플랫폼 비교 연구(Aikido vs XBOW)에 등장한 동일 버전의 <code>Photoview 2.4.0</code>을 대상으로 <strong>DeepSeek v4 Flash</strong>, <strong>Grok 4.6</strong>, <strong>Claude Opus 5</strong> 세 모델을 물려 스캔한 PDF 보고서와 SARIF 아티팩트 원문을 저장소에 통째로 공개했다. 특정 폐쇄형 블랙박스 보안 벤더에 의존하지 않고, BYOK(Bring Your Own Key)와 커스텀 프록시 URL만으로 누구나 모델별 취약점 탐지 능력과 비용을 직접 비교·검증할 수 있게 만든 것이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 화이트박스 소스 추론 + 도커 격리 브라우저 실전 타격
            </h3>
            <p>
              단순 블랙박스 퍼저(Fuzzer)가 API 파라미터에 무작위 문자열을 던지며 시간을 낭비할 때, Shannon은 소스코드를 지도로 삼아 급소를 노린다:
            </p>
            <ul>
              <li><strong>화이트박스 코드 분석 &amp; 공격 벡터 매핑:</strong> 저장소 소스코드(로컬 디렉터리 또는 Git worktree)의 라우트, 미들웨어, 인증 검사, DB 쿼리 흐름을 정적으로 파고들어 논리 결함과 인젝션·권한 우회 가능 지점을 후보 경로로 추려낸다.</li>
              <li><strong>Docker 워커 기반 라이브 익스플로잇 실행:</strong> Node.js 22+ <code>npx</code> 워크플로우가 Docker 격리 워커 컨테이너를 기동하면, 에이전트가 실제 실행 중인 타깃 앱과 API에 브라우저 자동화 및 HTTP/CLI 페이로드를 주입해 익스플로잇 성립 여부를 끝까지 확인한다.</li>
              <li><strong>BYOK 및 엔터프라이즈 게이트웨이 유연성:</strong> Anthropic, OpenAI, xAI, AWS Bedrock은 물론 커스텀 Base URL을 통해 사내 LLM 게이트웨이나 프록시 모델에도 연결할 수 있어 민감한 소스코드 유출 우려를 통제한다.</li>
              <li><strong>재현 가능한 PoC &amp; SARIF 표준 출력:</strong> 검증을 통과한 진짜 취약점만 추려 PDF 리포트와 GitHub Security 탭 등에 즉시 연동 가능한 <code>.sarif</code> 포맷으로 출력한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Shannon v3.7.0 화이트박스·실전 익스플로잇 검증 파이프라인</span>
                <span class="schematic-badge">Node 22+ · Docker Worker · BYOK &amp; SARIF · AGPL-3.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Source &amp; Attack Path Mapping</div>
                  <div class="schematic-desc">
                    <strong>로컬 코드 · Git Worktree 분석</strong><br>
                    인증·라우팅·입력 검증 경로 추론<br>
                    BYOK 모델(Opus 5 / Grok / DeepSeek)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Live Docker Exploitation</div>
                  <div class="schematic-desc">
                    <strong>격리 워커 + 브라우저·CLI 타격</strong><br>
                    스테이징 앱/API 대상 실전 페이로드<br>
                    오탐 제거: PoC 실패 시 즉시 폐기
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Verified PoC &amp; SARIF Gate</div>
                  <div class="schematic-desc">
                    <strong>"No Exploit, No Report"</strong><br>
                    재현 가능한 PoC 리포트 &amp; SARIF 생성<br>
                    CI/CD SDLC 상시 시프트 레프트
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="shield-check" class="showcase-icon"></i>
                <span class="showcase-title">공식 플랫폼 대시보드 — Keygraph Shannon (keygraph.io)</span>
              </div>
              <img src="../assets/images/demo_shannon.png" alt="Keygraph Shannon Continuous Agentic Pentesting Platform Dashboard" class="showcase-img">
              <p class="showcase-caption">
                ▲ Keygraph 공식 플랫폼(keygraph.io)의 연속적 에이전트 모의해킹(Continuous Agentic Pentesting) 대시보드 화면. Critical/High/Medium 심각도별 검증 취약점 집계, SLA 위반 및 MTTR 추적, 셀프호스팅·BYOK 배포 옵션을 시각화한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: AI 해킹 도구의 양날의 검과 SDLC 시프트 레프트
            </h3>
            <p>
              AI 에이전트가 코드를 읽고 실제 공격 페이로드를 짜서 실행한다는 사실은 보안 산업의 판도를 뒤흔드는 동시에, 모델 공급사들의 정책 충돌을 불러오는 민감한 영역이다. 실제로 최근 OpenAI와 xAI 등이 사이버 공격 악용을 막기 위해 전용 사이버 액세스 검증 절차를 도입하면서, Shannon <code>v3.7.0</code> 역시 스캔 시작 전 해당 권한을 사전 확인하는 안전장치를 추가했다.
            </p>
            <ul>
              <li><strong>연례 컨설팅 및 고가 폐쇄형 SaaS 위협:</strong> XBOW나 Aikido 같은 상용 AI 펜테스트 플랫폼이 건당·연간 고가 계약을 요구하는 가운데, Keygraph는 오픈소스 <code>Shannon</code>(AGPL-3.0)을 전면 공개하고 초기 스타트업·비영리 단체에는 상용 플랫폼까지 무료 개방하는 공격적 전략으로 개발자 신뢰를 선점했다.</li>
              <li><strong>방어자와 공격자의 비대칭 해소:</strong> 인가된 스테이징 환경과 Git 워크트리에 대해서만 실행하도록 통제하면서도, 인간 전문가가 챙기지 못하는 수많은 사내 마이크로서비스와 내부 API의 '나머지 364일'을 상시 방어 체계 안으로 끌어들이는 데 성공했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "Hey Claude, run Shannon"이 배포 전 마지막 관문이 된다
            </h3>
            <p>
              AI가 작성한 코드를 인간이 눈으로 전부 감사하던 시대는 이미 지나갔다. AI가 짠 코드의 보안 구멍은, 그 코드를 뚫어볼 수 있는 또 다른 AI 에이전트가 매 커밋마다 직접 두드려 확인해야 한다.
            </p>
            <p>
              개발자가 코드 리뷰를 올리기 전 터미널에 <em>"Shannon 돌려봐"</em> 한 마디만 남기고, 실제 뚫린 취약점의 PoC와 SARIF만 받아 고치는 풍경. <strong><code>KeygraphHQ/shannon</code></strong>이 5만 4천 스타의 지지를 받으며 증명하는 것은 결국 보안의 미래 역시 '경고의 양'이 아니라 '증명의 정확도'에 달려 있다는 사실이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Keygraph+Shannon+AI+pentester+open+source" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://keygraph.io/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 플랫폼 (keygraph.io)
              </a>
              <a href="https://github.com/KeygraphHQ/shannon" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
