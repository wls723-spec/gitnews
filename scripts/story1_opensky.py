# -*- coding: utf-8 -*-
# Story 1: saadkamal/opensky (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] saadkamal/opensky : COVER STORY                   -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_opensky.jpg" alt="Opensky Open-Source Desktop AI Control Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 공개 24시간 만에 ★810 (포크 144) · MIT · v0.7.0</span>
              <span class="platform-tag">Computer-Use AI</span>
              <span class="platform-tag">saadkamal / opensky</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"OpenAI Skydive의 속도 쇼크, 하루 만에 오픈소스로 깨뜨리다" : <code>Opensky</code>, OS·모델 종속 없는 데스크톱 AI 제어권을 되찾다</span>
            </h2>

            <div class="article-subheadline">
              OpenAI Skydive 발표 직후 24시간 만에 터진 오픈소스 컴퓨터 유즈 반격 — 로컬 Whisper 266ms 스크롤·macOS/Windows/Linux(Hyprland) 통합 제어·<code>GPT-6.3 Astra</code> Codex 빌드의 역설
            </div>
            <p class="article-snippet">
              OpenAI가 차세대 데스크톱 에이전트 <strong>Skydive</strong>를 공개하며 Hacker News(788점·758댓글)를 뒤흔든지 채 하루도 지나지 않아, 오픈소스 진영의 반격이 폭발했습니다. macOS·Windows·Linux(X11/Hyprland) 전 플랫폼에서 음성·텍스트로 화면을 제어하는 MIT 오픈소스 <strong><code>saadkamal/opensky</code></strong>가 공개 24.4시간 만에 <strong>810스타</strong>·<strong><code>v0.7.0</code></strong>을 돌파했고, 동시에 <code>icode-dive</code>(★324)·<code>localdive</code>(★179)·<code>DeskDive</code>(★62) 등 오픈소스 대체재들이 동시다발로 쏟아졌습니다. 로컬 Whisper 기반 <strong>266ms</strong> 초저지연 명령과 Gemini 4 Live·Ollama·MiniCPM까지 원하는 모델을 직접 고르는 개방성이 빅테크 폐쇄형 데스크톱 독점에 균열을 내고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 3초 걸리는 AI 비서라면, 차라리 마우스를 잡는 게 빠르다
            </h3>
            <p>
              지난 2년간 빅테크가 내놓은 '컴퓨터 유즈(Computer Use)' 데모의 치명적 약점은 단 하나, <strong>참을 수 없는 지연 시간</strong>이었다. 화면을 캡처해 클라우드 비전 모델로 올리고, 좌표를 추론해 JSON을 내려받아 마우스를 옮기는 동안 3~5초가 흘렀다. 개발자나 일반 사용자 입장에서는 "음소거 버튼 눌러줘"라고 말하고 기다리느니 그냥 손으로 클릭하는 편이 열 배 빨랐다. 바로 이 지점에서 OpenAI가 전격 공개한 <strong>Skydive</strong>의 초고속 반응 속도는 업계에 충격을 던졌다.
            </p>
            <p>
              하지만 그 충격이 채 가시기도 전인 24시간 만에 더 기묘한 역습이 벌어졌다. 개발자 Saad Kamal이 공개한 <strong><code>saadkamal/opensky</code></strong>는 OpenAI의 폐쇄형 데스크톱 클라이언트와 특정 OS/계정 종속을 기다리는 대신, 공개 API와 로컬 모델을 조합해 <strong>macOS(Apple 공증 DMG)·Windows(서명된 EXE)·Linux(AppImage·X11·Hyprland)</strong>용 데스크톱 제어 바를 통째로 MIT 오픈소스로 풀어버렸다. 더 아이러니한 대목은 제작자가 이 경쟁작을 OpenAI의 <code>GPT-6.3 Astra</code>와 Codex로 24시간 만에 깎아내어 <code>v0.7.0</code>까지 릴리스했다는 사실이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>내가 직접 버튼을 찾아 클릭하는 것보다 에이전트 응답이 느리다면, 나는 그냥 마우스를 쓸 것이다.</strong> 공개 API와 로컬 라우팅만으로도 빅테크의 폐쇄형 데모 속도에 얼마나 근접할 수 있는지 증명하고 싶었다."
              </p>
              <small>— saadkamal/opensky 제작자의 아키텍처 실험 선언 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 하루 만에 터진 '포스트-Skydive' 오픈소스 대격돌
            </h3>
            <p>
              오늘 GitHub 생성 30시간 이내 저장소 생태계는 사실상 <strong>'OpenAI Skydive 해방 전쟁'</strong>이라 불러도 과언이 아니다. 선두에 선 <code>saadkamal/opensky</code>(★810)를 필두로, Go 기반 로컬 퍼스트 런타임 <code>icodehq/icode-dive</code>(★324), Python 오디오 컴퓨터 유즈 <code>EschatiaLabs/localdive</code>(★179), 16MB 초경량 Rust 바이너리(<6ms 캡처) <code>lymvista/DeskDive</code>(★62), Tauri 실험작 <code>weishuyue/SkydiveKit</code>(★12)까지 단 하루 만에 5개 이상의 진지한 오픈소스 대안이 쏟아져 나왔다.
            </p>
            <p>
              그중에서도 <code>Opensky</code>가 압도적 1위를 차지한 이유는 단순한 API 래퍼를 넘어 <strong>실전 사용성과 검증된 지연 시간 데이터</strong>를 갖췄기 때문이다. M3 Max 환경에서 로컬 Whisper와 결합한 "Scroll down" 명령은 마지막 음성 블록 종료 후 화면 픽셀 변화까지 <strong>중간값 266ms(20회 연속 262~271ms)</strong>를 기록했다. 한국어를 포함한 74개 언어 가이드를 동시 지원하며, 단 12시간 전 배포된 <code>v0.7.0</code>에서는 UI 명령 바를 슬림화하고 마우스 포인터를 움직이지 않고도 OS 접근성 트리에서 버튼을 직접 눌러주는 <strong>로컬 컨트롤 타겟팅</strong>과 <strong>Allow once / Cancel 승인 게이트</strong>까지 완성했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: "비전 LLM을 부르지 않는 것이 가장 빠른 비전 제어다"
            </h3>
            <p>
              <code>Opensky</code>가 공개 API를 쓰면서도 체감 지연 시간을 극적으로 깎아낸 핵심 비밀은 <strong>계층적 단축 라우팅(Hierarchical Short-Circuit Routing)</strong>에 있다:
            </p>
            <ul>
              <li><strong>0ms 로컬 명령·OS 접근성 우선 탐색:</strong> "스크롤 내려", "라벨 띄워" 같은 기본 탐색이나 "검색 버튼 가리켜줘" 요청은 클라우드 스크린샷을 찍지 않는다. 먼저 로컬 Whisper(267ms)나 텍스트 파서로 의도를 분기하고, macOS·Windows·Linux X11의 활성 윈도우 컨트롤 트리를 로컬에서 직접 조회해 비전 모델 호출 자체를 생략한다.</li>
              <li><strong>모델·백엔드 무관 멀티 커넥션:</strong> 실시간 화면 공유와 음성을 한 번에 스트리밍하는 <strong>Gemini 4 Live(1.31초 레이블 응답)</strong>, ChatGPT Codex 연동, OpenRouter 네온 모델군은 물론이고 완전 오프라인 구동을 원하는 사용자를 위해 <strong>Ollama(<code>qwen3-vl:2b-instruct</code>, 1.14초 제어)</strong>·<strong>MiniCPM Live</strong>·<strong>MonstarX Studio</strong>까지 연결 메뉴에서 클릭 한 번으로 교체한다.</li>
              <li><strong>인간 중심 안전 게이트(Review &amp; Abort):</strong> 게임패드 스틱 드리프트로 포인터가 흔들릴 때 명령이 오작동하지 않도록 포인터 허용 오차 모드를 제공하며, 민감한 클릭·입력 실행 직전에는 대상 컨트롤과 입력 텍스트를 띄워 <code>Allow once</code> 또는 <code>Esc</code>(1초 내 2회 연타 시 즉시 중단·숨김) 안전장치를 강제한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Opensky v0.7.0 계층적 초저지연 데스크톱 제어 파이프라인</span>
                <span class="schematic-badge">266ms Local · 1.14s Ollama · 1.31s Gemini 4 Live · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multimodal Input &amp; Fast Path</div>
                  <div class="schematic-desc">
                    <strong><code>Ctrl+Space</code> 플로팅 바</strong><br>
                    로컬 Whisper 음성 인식 (266ms)<br>
                    기본 스크롤·UI 컨트롤 트리 0-LLM 매칭
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Pluggable Vision / Live Router</div>
                  <div class="schematic-desc">
                    <strong>클라우드 vs 완전 로컬 선택</strong><br>
                    Gemini 4 Live · Codex · OpenRouter<br>
                    Ollama <code>qwen3-vl:2b</code> · MiniCPM Live
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Cross-OS Actuation &amp; Gate</div>
                  <div class="schematic-desc">
                    <strong>macOS · Windows · X11/Hyprland</strong><br>
                    포인터 미이동 직접 클릭 · <code>Allow once</code><br>
                    <code>Esc</code> 즉시 중단 &amp; 프라이버시 컷
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 데모 플랫폼 — saadkamal/opensky (saadkamal.github.io/opensky)</span>
              </div>
              <img src="../assets/images/demo_opensky.png" alt="Opensky Official Cross-Platform Desktop AI Demo Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ Opensky 공식 웹 사이트 및 Linux·macOS·Windows 데스크톱 실사용 데모 화면. 음성 명령만으로 쇼핑몰 리뷰 탐색·장바구니 담기, 2048 게임 이어하기, LibreOffice·Excalidraw 동시 작업을 처리하는 오픈소스 컴퓨터 유즈 환경을 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: "OS의 눈과 손은 특정 구독 서비스에 묶일 수 없다"
            </h3>
            <p>
              빅테크 AI 연구소들이 컴퓨터 유즈 에이전트에 열광하는 이유는 분명하다. 브라우저와 OS 위의 클릭권을 장악하는 순간, 기존 SaaS 앱들의 UI는 단순한 '백엔드 실행면'으로 격하되고 AI 구독 서비스가 최상위 운영체제(Meta-OS)가 되기 때문이다. OpenAI가 Skydive를 통해 노리는 것도 ChatGPT 구독을 OS 전역의 제어 레이어로 끌어올리는 록인(Lock-in) 효과다.
            </p>
            <ul>
              <li><strong>마이크·화면 상시 공유 프라이버시와 로컬 주권:</strong> 상시 화면 캡처와 마이크 스트리밍을 클라우드 빅테크 서버에 맡기는 것은 기업 보안 규정상 수용하기 어렵다. <code>Opensky</code>와 <code>localdive</code> 같은 오픈소스 진영은 Ollama·MiniCPM 등 완전 로컬 비전 모델을 선택할 수 있게 열어두어, 데이터 주권이 필요한 개인과 기업에게 유일한 탈출구를 제공한다.</li>
              <li><strong>OS 접근성 권한 강화와의 충돌:</strong> 공교롭게도 오늘 Hacker News에서는 차기 macOS 27.3의 강화된 접근성 권한(AX App Access) 정책이 데스크톱 자동화 앱들을 대거 차단할 수 있다는 경고가 함께 화제가 됐다. 빅테크 OS 벤더가 보안 명분으로 서드파티 접근성 API를 조이는 가운데, 오픈소스 데스크톱 에이전트가 얼마나 투명한 권한 모델과 서명·공증 생태계를 유지하느냐가 생존의 분수령이 될 것이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 폐쇄형 에이전트 공개에서 오픈소스 해방까지, 이제는 '24시간'이면 충분하다
            </h3>
            <p>
              과거에는 빅테크가 새로운 AI 인터페이스를 공개하면 오픈소스 진영이 이를 따라잡는 데 6개월에서 1년이 걸렸다. 2026년 12월 오늘, 그 격차는 단 하루로 줄어들었다. 심지어 빅테크의 코딩 에이전트(<code>GPT-6.3 Astra</code>)가 빅테크의 폐쇄형 제품(<code>Skydive</code>)에 맞서는 MIT 오픈소스 경쟁작(<code>Opensky</code>)을 하루 만에 빌드해 패키징하는 풍경까지 펼쳐졌다.
            </p>
            <p>
              내 컴퓨터 화면을 보고 마우스를 대신 움직이는 권한을 특정 기업의 클라우드에 독점시킬지, 아니면 <strong><code>Opensky</code></strong>처럼 내가 고른 모델과 로컬 하드웨어 위에서 투명하게 돌릴지는 이제 완전히 사용자의 선택에 달려 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Opensky+OpenAI+Skydive+open+source+computer+use" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://saadkamal.github.io/opensky/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 데모 페이지 (opensky)
              </a>
              <a href="https://github.com/saadkamal/opensky" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
