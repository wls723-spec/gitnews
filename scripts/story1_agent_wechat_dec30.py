# -*- coding: utf-8 -*-
# Story 1: thisnick/agent-wechat (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] thisnick/agent-wechat : COVER STORY               -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_agent_wechat_dec30.jpg" alt="Agent WeChat Pure Rust Protocol Client Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 일간 1위 +1,875★ (누적 ★5,084 · MIT · v4.18.0)</span>
              <span class="platform-tag">Rust / wasm32 + HTTP/WS API + OpenClaw</span>
              <span class="platform-tag">thisnick / agent-wechat</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"공식 앱도, 화면 클릭 RPA도 버렸다… 순수 Rust로 14억 위챗의 철옹성을 열다" : 에이전트 네이티브 메신저 <code>Agent WeChat</code></span>
            </h2>

            <div class="article-subheadline">
              메모리 후킹·VNC 컨테이너 없이 순수 Rust(<code>wechat-protocol</code>)로 위챗 프로토콜을 직결 — 데스크톱 앱, <code>wx</code> CLI, HTTP/WebSocket API, OpenClaw 21종 AI 툴까지 단일 허브로 통합
            </div>
            <p class="article-snippet">
              오늘 GitHub Trending 전체 최상위권(일간 <strong>+1,875스타</strong>, 누적 <strong>5,084스타</strong>)을 강타한 <strong><code>thisnick/agent-wechat</code></strong>는 전 세계에서 가장 폐쇄적인 슈퍼앱 위챗(WeChat)의 벽을 정면으로 돌파합니다. 기존 자동화 도구들이 무거운 공식 PC 클라이언트를 띄워 놓고 화면 좌표를 누르거나 DLL 인젝션을 감행하다 업데이트 한 번에 깨지던 관행을 끝내고, 순수 Rust 프로토콜 크레이트(<code>wasm32</code> 컴파일 지원) 하나로 공식 리눅스 프로필 호환·헤드리스 음성/영상 통화·모먼츠·결제 내역·AI 에이전트 연동까지 한 번에 열어젖혔습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 스크린샷을 째려보던 '장님 봇'들의 시대가 저물다
            </h3>
            <p>
              중화권 비즈니스는 물론 글로벌 공급망과 오픈소스 커뮤니티에서 위챗(WeChat)은 피할 수 없는 관문이다. 하지만 AI 에이전트에게 위챗 대화방 하나를 읽히거나 PDF 견적서 한 장을 보내게 하려는 순간, 엔지니어들은 곧장 1990년대식 고문실로 끌려간다. 공식 API는 기업 인증과 엄격한 샌드박스 뒤에 갇혀 있고, 개인 계정 자동화를 표방한 오픈소스 프로젝트들은 대개 윈도우용 공식 위챗을 켠 채 메모리를 훔쳐보거나(DLL Hooking), VNC 가상 화면 위에서 마우스 커서를 허공에 클릭하는 취약한 RPA(로봇 프로세스 자동화) 방식에 기대왔다.
            </p>
            <p>
              공식 클라이언트가 마이너 패치만 단행해도 메모리 오프셋이 틀어져 봇 전체가 뻗고, 해상도가 1픽셀만 어긋나도 엉뚱한 단체방에 메시지를 던지는 이 악몽을 끝낸 프로젝트가 바로 오늘 <code>v4.18.0</code>으로 정점을 찍은 <strong><code>thisnick/agent-wechat</code></strong>다. 개발자는 리눅스 공식 위챗 구현을 바닥부터 분석해 순수 Rust 데몬(<code>wechat-hub</code>)과 프로토콜 크레이트로 재구축했다. 터미널에 <code>wx chats list</code>를 치면 1:1 대화와 단톡방 목록이 JSON으로 쏟아지고, OpenClaw AI 에이전트는 스크린샷 한 장 찍지 않고도 21개의 정형 도구를 호출해 음성 메모를 전사하고 PDF를 첨부해 답장한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>공식 앱도, RPA도 필요 없다. Agent WeChat은 순수 Rust로 위챗 서버와 직접 대화한다. 클라이언트 업데이트마다 부서지는 GUI 클릭이나 접근성 스크래핑, VNC 컨테이너, Windows DLL·메모리 후킹은 이제 과거의 유물이다.</strong>"
              </p>
              <small>— thisnick/agent-wechat 공식 아키텍처 선언 및 README</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 단순 채팅 봇을 넘어 '헤드리스 프로토콜 플랫폼'으로 진화한 이유
            </h3>
            <p>
              <code>Agent WeChat</code>이 하루 만에 1,875개의 스타를 끌어모으며 생태계 프로젝트(SwiftUI 아이폰 클라이언트 <code>LiteTalk</code>, Rust/GPUI 데스크톱 클라이언트 <code>whochats</code>)까지 파생시킨 비결은 '한 번 뚫은 프로토콜을 가장 공학적인 계층으로 모듈화'했기 때문이다.
            </p>
            <p>
              사용자는 공식 위챗 앱을 띄우지 않고도 데스크톱 UI, <code>wx</code> CLI, HTTP/SSE·WebSocket API, 그리고 AI 에이전트 플러그인을 동일한 단일 백엔드 위에서 동시에 구동할 수 있다. 심지어 기존 리눅스용 공식 위챗 프로필 디렉터리에 <code>--official</code> 플래그로 직접 붙어 로컬 히스토리를 인플레이스(in-place)로 읽고 쓰며, 데몬이나 네트워크 연결 없이도 오프라인에서 <code>wx profiles</code>로 저장된 대화 기록을 감사할 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: OpenSSL 없는 <code>wasm32</code> 프로토콜 크레이트와 21종 에이전트 툴
            </h3>
            <p>
              이 프로젝트의 진가는 <code>crates.io</code>에 공개된 다층 Rust 크레이트 설계와 멀티모달 파이프라인에서 드러난다:
            </p>
            <ul>
              <li><strong>1) 제로-OpenSSL 순수 Rust &amp; WebAssembly 직결 (<code>wechat-protocol</code>):</strong> 비동기 순수 Rust로 구현되어 OpenSSL 외부 의존성이 없으며, <code>wasm32-unknown-unknown</code> 타깃으로 그대로 컴파일된다. 즉, 별도 데몬을 띄우지 않고도 Node.js나 브라우저·임베디드 앱 내부에 위챗 프로토콜 전송 계층을 직접 내장할 수 있다.</li>
              <li><strong>2) 원문 무손실 미디어 &amp; 헤드리스 통화 엔진 (<code>wechat-calls</code> · <code>wechat-media</code>):</strong> 일반 텍스트뿐 아니라 고해상도 원본 이미지·장문 스크린샷, 60초를 초과하는 SILK 네이티브 음성 메모, HTTP Range 기반 인라인 영상 스트리밍을 처리한다. 특히 <code>wx calls session</code>과 Calls WebSocket을 통해 GUI 없이도 Opus/PCM 오디오 스트림을 주고받는 합성(synthetic) 1:1·그룹 음성 통화 세션을 지원한다.</li>
              <li><strong>3) OpenClaw 21개 구조화 도구 &amp; 세밀한 접근 통제:</strong> <code>@agent-wechat/agent-wechat</code> 플러그인을 연결하면 에이전트에게 <code>wechat_history</code>, <code>wechat_search</code>, <code>wechat_official_accounts</code>(공중계정 기사를 마크다운으로 변환), <code>wechat_call</code> 등 21개 도구가 부여되며, 기본 비활성화된 DM·그룹 화이트리스트와 <code>@mention</code> 게이팅으로 의도치 않은 오발송을 원천 차단한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Agent WeChat 순수 Rust 프로토콜 &amp; 멀티-서피스 오케스트레이션</span>
                <span class="schematic-badge">MIT Open Source · v4.18.0 · wasm32 Ready</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Surface Clients</div>
                  <div class="schematic-desc">
                    <strong>Desktop UI · <code>wx</code> CLI · OpenClaw</strong><br>
                    21종 AI 에이전트 툴 &amp; JSON 스트림<br>
                    DM/그룹 Allowlist · <code>@mention</code> 게이팅
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Rust Hub &amp; Local Store</div>
                  <div class="schematic-desc">
                    <strong><code>wechat-hub</code> (HTTP · SSE · Calls WS)</strong><br>
                    공식 Linux 프로필 인플레이스 I/O 지원<br>
                    SILK/Opus/PCM 트랜스코딩 · 캐시
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Pure-Rust Protocol Core</div>
                  <div class="schematic-desc">
                    <strong><code>wechat-protocol</code> (No OpenSSL)</strong><br>
                    <code>wasm32</code> 컴파일 지원 · WeChat 서버 직결<br>
                    RPA·DLL 후킹·공식 앱 의존성 0%
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="message-square" class="showcase-icon"></i>
                <span class="showcase-title">공식 시뮬레이터 &amp; OpenClaw 에이전트 응답 데모 — agent-wechat</span>
              </div>
              <img src="../assets/images/demo_agent_wechat_dec30.png" alt="Agent WeChat official documentation and live chat simulator preview" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>agent-wechat</code> 공식 문서 및 내장 시뮬레이터 데모. 실제 계정 로그인 없이도 <code>pnpm client:dev</code>로 합성 대화와 PDF 첨부 파일 전송, OpenClaw 에이전트 자동 응답(<code>replied by your agent</code>) 흐름을 즉시 테스트할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 산업적 파장과 약관 리스크: 슈퍼앱 독점 생태계의 개방 압력
            </h3>
            <p>
              위챗처럼 채팅·결제(송금 및 홍바오 상태 추적)·미니프로그램·콘텐츠 구독(공중계정·채널)이 하나로 묶인 슈퍼앱은 그동안 외부 개발자와 AI 비서가 진입할 수 없는 거대한 디지털 섬이었다. <code>Agent WeChat</code>은 MIT 라이선스로 소스코드 전체를 열어젖히며 상용 제품 내장까지 허용해, 서드파티 클라이언트와 개인용 AI 비서 생태계의 빗장을 풀었다.
            </p>
            <ul>
              <li><strong>실전 보안·계정 정책 경계:</strong> 개발팀은 라이선스 섹션을 통해 "본 프로젝트는 텐센트와 무관한 독립 오픈소스이며, 비공식 클라이언트 사용 시 위챗 자체 약관에 따라 계정 제한이 발생할 수 있다"고 명확히 고지한다. 따라서 프로덕션 에이전트 연동 시에는 범위 제한(scoped) API 토큰과 Allowlist 정책, 그리고 계정 분리 전략이 필수적이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "에이전트 시대의 클라이언트란 결국 API 그 자체다"
            </h3>
            <p>
              인간을 위해 만들어진 UI를 AI가 흉내 내며 마우스를 클릭하게 만드는 것은 과도기적 타협에 불과하다. 에이전트가 진짜 일상을 도우려면 메신저의 화면 픽셀이 아니라 메시지와 미디어, 통화 스트림의 <strong>프로토콜 혈관</strong>에 직접 연결되어야 한다.
            </p>
            <p>
              <strong><code>Agent WeChat</code></strong>은 가장 완고한 닫힌 정원조차 깔끔한 Rust 크레이트와 HTTP 엔드포인트 한 세트로 얼마나 우아하게 해방될 수 있는지 증명했다. 내일이면 또 어떤 폐쇄적 데스크톱 앱이 순수 프로토콜 엔진으로 재탄생할지 업계가 숨죽여 지켜보고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=agent-wechat+thisnick+rust+openclaw" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://thisnick.github.io/agent-wechat/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 문서 &amp; 아키텍처 가이드
              </a>
              <a href="https://github.com/thisnick/agent-wechat" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
