# -*- coding: utf-8 -*-
# Story 2: BitterSecurity/Decepticon

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 2] BitterSecurity/Decepticon                        -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_decepticon_dec29.jpg" alt="Decepticon Autonomous Red Team Agent Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-alert" style="width:12px;height:12px;"></i> OFFENSIVE AI #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 일간 2위 +1,547★ (누적 ★28,067 · Apache-2.0)</span>
              <span class="platform-tag">LangGraph &rarr; Rust Quantum Agent / Red Team</span>
              <span class="platform-tag">BitterSecurity / Decepticon</span>
            </div>

            <h2 class="article-headline">
              "또 <code>nmap</code> 돌리고 보고서 쓰는 AI 해커는 끝났다" : <code>LangGraph</code>에서 순수 Rust <code>Quantum Agent</code>로 탈바꿈하는 자율 레드팀 엔진 <code>Decepticon</code>
            </h2>
            <p class="article-snippet">
              오늘 Ansible Galaxy 공식 레지스트리와 Mistral Vibe 샌드박스 침해 사건이 보안 업계를 흔드는 가운데, GitHub 트렌딩 최상단에는 자율 공격·방어 AI 에이전트 <strong><code>BitterSecurity/Decepticon</code></strong>(하루 <strong>+1,547★</strong>)과 Go 기반 경쟁작 <code>BaaRai/ARTEX</code>(+1,374★)가 나란히 급상승했습니다. Docker Compose 기반의 실전 레드팀 에이전트에서 Rust 기반 차세대 런타임 및 블루팀(<code>AutoBot</code>) 교전 아키텍처로 진화 중인 내부 설계를 해부합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 2.5개월 만에 쏟아진 보안 패치와 'AI 공격 자동화' 시대의 도래
            </h3>
            <p>
              오늘 Hacker News 보안판을 뜨겁게 달군 화두는 단순한 개별 취약점이 아니었다. Ansible 공식 레지스트리(Galaxy) 침해 사건 스레드에서 한 개발자가 남긴 <em>"이제 AI가 우리가 수십 년간 '설마 여기까지 뒤지겠어'라며 숨겨 두었던 낡은 모호성 방어선(Security through obscurity)을 3차원 비행기처럼 단숨에 넘어 버린다"</em>는 탄식이 수백 개의 추천을 받았다.
            </p>
            <p>
              바로 그 변화의 한복판에서 <strong><code>BitterSecurity/Decepticon</code></strong>이 오늘 하루에만 <strong>1,547개</strong>의 스타(누적 28,067스타, Apache-2.0)를 쓸어 담으며 GitHub 트렌딩 2위에 올랐다. 프로젝트 대문의 첫 문장은 기존 LLM 래퍼들을 정면으로 조롱한다: <em>"또 다른 AI 해커라고? 맞춰 볼까 — <code>nmap</code> 한 번 돌리고 보고서 써 주는 녀석이지?"</em> <code>Decepticon</code>은 단발성 스캐너 호출기가 아니라, Docker Compose 격리 스택 위에서 실제 공격자(Red Team)의 작전 계획을 세우고 브라우저·터미널을 직접 다루며, 심지어 방어 에이전트(<code>AutoBot</code>)와 연속 교전을 벌이는 오픈소스 자율 보안 플랫폼이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>Decepticon과 AutoBot의 결합은 인간을 흉내 내는 보조 도구가 아니라 비인간·AI 네이티브 보안 시스템이다. 그 메커니즘은 일회성 보고서가 아니라 공격과 방어의 연속적인 상호작용에 있다.</strong>"
              </p>
              <small>— BitterSecurity/Decepticon 공식 로드맵 및 아키텍처 문서</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 보안 팀들은 '단순 프롬프트 해킹'이 아닌 '상태 그래프 + Rust 런타임'을 요구하는가
            </h3>
            <p>
              초기 AI 모의해킹 도구들은 LLM에게 <code>bash</code> 도구 하나만 쥐여 주고 "이 서버를 뚫어 봐"라고 지시하는 수준이었다. 결과는 뻔했다. 몇 턴만 지나도 컨텍스트 창이 장황한 스캔 로그로 넘쳐 나고, AI는 방금 확인한 포트를 잊어버리거나 잘못된 엔드포인트에서 무한 루프에 빠졌다.
            </p>
            <p>
              오늘 함께 트렌딩에 오른 Go 기반 <strong><code>BaaRai/ARTEX</code></strong>(+1,374★, AGPL-3.0)가 '자산 그래프(Asset Graph)'와 '탐색 그래프(Exploration Graph)'를 분리해 모든 발견 사항을 실제 HTTP 요청/응답 영수증에 묶는 방식을 택했다면, <code>Decepticon</code>은 현재 공개 릴리스(<code>v2.2.2</code>)의 Python <code>LangGraph</code> 오케스트레이션을 과감히 버리고 <strong>순수 Rust 기반 <code>Quantum Agent</code>(v3.0.0 패리티 게이트)</strong>로 통째로 이식하는 대수술을 진행 중이다. 오늘 커밋 로그만 봐도 <code>decepticon-quantum-agent</code>, <code>quantum-server</code>, 텔레메트리 분류기 패치가 실시간으로 올라오고 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>v2.2.2</code> LangGraph 스택에서 <code>Quantum Agent</code> Rust 코어로의 세대교체
            </h3>
            <p>
              <code>Decepticon</code>의 저장소는 마케팅용 데모와 실제 오픈소스 설치본(OSS Installer)의 경계를 투명하게 공개하면서 다음 3단계 엔진 구조를 밟고 있다:
            </p>
            <ul>
              <li><strong>1) 이원화된 에이전트 런타임(<code>v2.2.2</code> vs <code>Live Source</code>):</strong> 현재 <code>curl -fsSL https://decepticon.red/install | bash</code>로 설치하는 안정판 <code>v2.2.2</code>는 <code>decepticon-langgraph</code>와 <code>langgraph dev</code> Docker Compose 스택을 띄워 터미널 CLI와 작전 계획(Operation Plan)을 구동한다. 반면 최신 소스 Compose는 이미 Rust 포트인 <code>decepticon-quantum-agent</code>와 <code>decepticon-quantum-server</code>를 기동해 v3.0.0 게이트를 검증하고 있다.</li>
              <li><strong>2) 브라우저 뷰 &amp; 작전 리플레이 워크스페이스:</strong> 저장소 내 <code>assets/web-preview</code>와 사이트 프리뷰에서 확인되듯, <code>Decepticon</code>은 콘솔 출력뿐 아니라 탐색 중 확보한 브라우저 뷰(03-browser-view), 타깃별 작전 계획(02-operation-plan), 그리고 각 단계의 실행 결과를 시간순으로 재현하는 워크스페이스 리플레이 모델을 제공한다.</li>
              <li><strong>3) <code>DECEPTICON_ENABLE_BLUE=1</code> 적대적 블루팀 공진화:</strong> 환경변수로 블루팀 모드를 활성화하면 별도 프리릴리스 프로젝트인 <code>BitterSecurity/AutoBot</code> 그래프가 함께 등록되어, 레드팀 에이전트가 뚫은 경로를 블루팀 에이전트가 실시간으로 탐지·차단하며 공방 루프를 돌린다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Decepticon v2.2.2 &rarr; v3.0 Quantum Agent 자율 레드팀/블루팀 교전 구조</span>
                <span class="schematic-badge">Apache-2.0 · Docker Compose v2 · Rust Porting Active</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. CLI &amp; Operation Intake</div>
                  <div class="schematic-desc">
                    <strong>decepticon onboard + Tauri Shell(개발 중)</strong><br>
                    타깃 범위·예산·작전 목표(Intent) 정의<br>
                    Operation Plan 상태 머신 초기화
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Quantum Agent / LangGraph</div>
                  <div class="schematic-desc">
                    <strong>decepticon-quantum-server (Rust)</strong><br>
                    명령 실행 · 브라우저 뷰 캡처 · 도구 텔레메트리<br>
                    체크포인트 직전 타깃 의도 기록(<code>#2090</code>)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Red-Blue Continuous Loop</div>
                  <div class="schematic-desc">
                    <strong>AutoBot 그래프 연동 (ENABLE_BLUE=1)</strong><br>
                    단발성 리포트 대신 지속적 침투·방어 검증<br>
                    워크스페이스 리플레이 &amp; 증적 보관
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout" class="showcase-icon"></i>
                <span class="showcase-title">공식 워크스페이스 리플레이 화면 — github.com/BitterSecurity/Decepticon</span>
              </div>
              <img src="../assets/images/demo_decepticon_dec29.png" alt="Decepticon autonomous red team workspace replay and operation plan preview" class="showcase-img">
              <p class="showcase-caption">
                ▲ BitterSecurity/Decepticon 공식 저장소에 수록된 워크스페이스 리플레이(`01-workspace.png`) 화면. 에이전트가 수립한 작전 계획(Operation Plan)과 실제 실행 로그, 저장된 브라우저 뷰가 한 화면에서 추적된다(현재 Tauri 데스크톱 셸은 개발 중이며, OSS 배포본은 CLI + Docker Compose로 제공).
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 보안 산업의 분기점: 연간 모의해킹 보고서의 종말
            </h3>
            <p>
              전통적인 기업 보안 시장은 1년에 한두 번 외부 컨설턴트에게 수천만 원을 지불하고 PDF 모의해킹 보고서를 받는 구조에 기대어 왔다. 그러나 하루에도 수십 번씩 마이크로서비스가 배포되고 AI 코딩 에이전트가 신규 API 엔드포인트를 쏟아내는 시대에, 1년짜리 스냅샷 감사는 배포 첫날 이미 낡은 문서가 된다.
            </p>
            <ul>
              <li><strong>Apache-2.0 개방형 코어 vs 상용 데스크톱 전략:</strong> <code>Decepticon</code>은 핵심 엔진과 Docker Compose 런타임을 가장 관대한 기업 친화 라이선스인 <strong>Apache-2.0</strong>으로 풀어 사내 폐쇄망 도입 장벽을 없앤 뒤, Tauri 기반 데스크톱 셸과 엔터프라이즈 워크플로우(대기자 명단 운영)로 상용 접점을 넓히고 있다.</li>
              <li><strong>이중 용도(Dual-Use) 윤리 경계:</strong> <code>Decepticon</code>과 <code>ARTEX</code> 같은 자율 레드팀 도구가 오픈소스로 풀릴수록, 방어자가 먼저 자사 인프라에 이 에이전트를 상시 배치해 취약점을 털어내지 않으면 외부 공격자의 AI 에이전트가 먼저 0-day와 설정 오류를 찾아내는 비대칭 레이스가 가속화된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 방어자도 이제 자신의 인프라를 매일 스스로 해킹해야 한다
            </h3>
            <p>
              "보안은 결국 공격자와 방어자 중 누가 먼저 자동화의 임계점을 넘느냐의 싸움"이라는 오랜 격언이, 이제 Rust로 다시 쓰이는 오픈소스 레드팀 에이전트의 형태로 현실이 되었다.
            </p>
            <p>
              <strong><code>Decepticon</code></strong>의 폭발적인 인기는 단순한 해킹 도구의 유행이 아니라, <strong>"정적인 보안 점검표 시대가 끝나고 AI 대 AI의 상시 교전 시대가 열렸음"</strong>을 알리는 신호탄이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=BitterSecurity+Decepticon+autonomous+red+team+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://decepticon.red/#workspace-preview" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 워크스페이스 프리뷰
              </a>
              <a href="https://github.com/BitterSecurity/Decepticon" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
