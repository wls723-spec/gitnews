# -*- coding: utf-8 -*-
# Story 4: lusor-ai/lusor

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 4] lusor-ai/lusor                                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_lusor_dec29.jpg" alt="Lusor Real Mobile Device AI Agent Infrastructure Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="smartphone" style="width:12px;height:12px;"></i> MOBILE AGENT #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 일간 +922★ (누적 ★2,549 · MIT) · v0.7.15</span>
              <span class="platform-tag">TypeScript + Pi Runtime / Real iPhone &amp; Android</span>
              <span class="platform-tag">lusor-ai / lusor</span>
            </div>

            <h2 class="article-headline">
              "시뮬레이터가 아니라 '진짜 아이폰과 안드로이드 앱'을 에이전트가 직접 조종한다" : <code>Pi</code> 기반 모바일 제어 인프라 <code>Lusor</code>
            </h2>
            <p class="article-snippet">
              브라우저 자동화의 시대는 갔습니다. 오늘 <strong>+922스타</strong>(오늘 <code>v0.7.15</code> 릴리스)를 끌어모은 <strong><code>lusor-ai/lusor</code></strong>는 앱스토어 설치나 로그인 상태조차 없는 깡통 시뮬레이터 대신, 내 책상 위 실물 폰이나 클라우드 아이폰·안드로이드를 Claude·Codex·Hermes·<code>@lusor/sdk</code>에 직접 연결해 결정론적 스크립트와 AI 폴백을 동시에 실행합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 모바일 앱 생태계는 왜 AI 에이전트에게 가장 단단한 블랙박스였는가
            </h3>
            <p>
              웹 세상의 AI 에이전트는 Playwright와 CDP, DOM 트리를 타고 자유롭게 버튼을 누르고 데이터를 긁어 온다. 그러나 모바일로 넘어오는 순간 상황은 180도 달라진다. 배달 앱, 금융 앱, 소셜 숏폼, 커머스 생태계의 핵심 기능은 모바일 웹이 아니라 네이티브 iOS·Android 앱 안에 갇혀 있다. 게다가 Xcode iOS 시뮬레이터나 Android 에뮬레이터는 내가 직접 컴파일한 디버그 앱만 띄울 뿐, 앱스토어에서 내려받은 실제 소비자용 앱과 로그인된 실계정 상태, 푸시 알림·SMS 인증 흐름을 그대로 품지 못한다.
            </p>
            <p>
              오늘 GitHub Trending 상위권에 오르며 방금 <code>v0.7.15</code>를 배포한 <strong><code>lusor-ai/lusor</code></strong>(MIT, 누적 2,549스타)는 에이전트를 모바일 앱 실전 무대로 끌어내는 오픈소스 CLI·SDK(<code>npx lusor-ai</code>, <code>@lusor/sdk</code>)다. 사용자는 회원가입 없이 내 안드로이드 폰(Wi-Fi 무선 디버깅·USB ADB)이나 맥에 연결된 아이폰(WDA 터널·<code>iproxy</code>)을 즉시 Claude Code·Codex·Cursor·ChatGPT·Hermes 에이전트의 손발로 만들거나, 원할 경우 클라우드 실물 폰 팜과 연결해 대규모 워크플로우를 돌릴 수 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>시뮬레이터는 당신이 직접 빌드한 앱을 테스트할 뿐이다. Lusor는 사람들이 실제로 살아가는 진짜 앱을 실행한다. 정해진 흐름은 결정론적 <code>phone.*</code> 코드로 밀고, 화면이 바뀌는 순간에만 AI 에이전트로 폴백하라.</strong>"
              </p>
              <small>— lusor-ai/lusor 공식 설계 철학 (<code>Built on Pi</code> 아키텍처)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 <code>phone.*</code> 코드 + 세대별 스냅샷 참조(<code>{ ref, seq }</code>) 조합이 판을 바꾸는가
            </h3>
            <p>
              기존 모바일 AI 에이전트(일명 'VLM 스크린샷 클릭커')들은 매 스텝마다 화면 전체를 캡처해 비전 모델에 보내고 "지금 버튼 좌표 어디야?"를 묻느라 느리고 비싸며, 팝업 하나만 늦게 떠도 엉뚱한 광고를 눌러 버리는 고질병을 안고 있었다.
            </p>
            <p>
              <code>Lusor</code>는 Pi 코딩 에이전트 런타임(<code>@earendil-works/pi-coding-agent</code>) 위에 <strong><code>InteractEngine</code></strong>이라는 단일 허리(Narrow Waist)를 구축해 이 비효율을 정면 해결했다. 에이전트가 이미 파악한 로그인·검색·결제 플로우는 <strong>결정론적 <code>phone.*</code> TypeScript 코드</strong>로 컴파일해 밀리초 단위로 재실행하고, A/B 테스트나 약관 팝업처럼 예기치 못한 UI 변화가 닥쳤을 때만 세대 번호(<code>{ ref, seq }</code>)가 매겨진 접근성 트리 스냅샷으로 AI 에이전트 폴백을 가동한다. 심지어 안드로이드 크롬 안의 웹뷰/브라우저는 CDP로 Playwright까지 직결한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Pi 런타임 · WDA 터널 · AndroidWorld 116/116 벤치마크의 실체
            </h3>
            <p>
              <code>Lusor</code>는 로컬 하드웨어 제어와 클라우드 폰 팜의 경계를 다음과 같은 3계층 구조로 통합한다:
            </p>
            <ul>
              <li><strong>1) 로컬 무계정 Android &amp; iOS 27 Wi-Fi 페어링:</strong> Android는 계정 없이 <code>adb connect</code>(Wi-Fi/USB/에뮬레이터)로 즉시 연결된다. iPhone은 Mac의 Xcode WebDriverAgent(<code>--wda-url</code> 터널 또는 <code>iproxy</code>)로 구동하거나, iOS 27 환경에서는 TestFlight 베타 앱을 통해 PC 없이 Wi-Fi로 직접 페어링할 수 있다. 오늘 릴리스된 <code>v0.7.15</code>에서는 비밀번호·토큰을 안전하게 입력하는 <code>type_secret</code> 전용 ADB 라우팅(<code>#160</code>)까지 보강됐다.</li>
              <li><strong>2) <code>InteractEngine</code> 좁은 허리(Narrow Waist) 모델:</strong> 코딩 에이전트 MCP, <code>@lusor/sdk</code>, <code>npx lusor-ai</code> CLI 세 가지 진입점이 모두 동일한 <code>InteractEngine</code>을 통해 Android/iPhone 드라이버를 호출한다. <code>--record</code> 플래그를 켜면 <code>recording.mp4</code>와 <code>steps.json</code>을 로컬에 기록해 디버깅 재현성을 보장한다.</li>
              <li><strong>3) 프로덕션 벤치마크 검증 (투명한 단서 포함):</strong> 2026년 11월 기준 Lusor 프로덕션 빌드는 AndroidWorld 벤치마크에서 Mobilerun 채점기 기준 <strong>116/116(100%)</strong>, Google 원본 채점기 기준 <strong>114/116</strong>을 작업당 중앙값 48.2초·총 모델 비용 $2.95로 통과했다. (단, 공식 README는 이 수치가 프로덕션 클라우드 빌드 기준이며 오픈소스 로컬 CLI 자체는 별도 벤치마크되지 않았음을 명시적으로 구분하고 있다.)</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Lusor Pi 기반 하이브리드 모바일 에이전트 &amp; 디바이스 드라이버 아키텍처</span>
                <span class="schematic-badge">MIT Open Source · @lusor/sdk · iOS &amp; Android Real Hardware</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent &amp; SDK Entry</div>
                  <div class="schematic-desc">
                    <strong>Claude · Codex · Hermes · @lusor/sdk</strong><br>
                    <code>SKILL.md</code> 온보딩 &amp; <code>npx lusor-ai</code><br>
                    Pi 에이전트 루프 (<code>pi-coding-agent</code>)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. InteractEngine Narrow Waist</div>
                  <div class="schematic-desc">
                    <strong>결정론적 <code>phone.*</code> + AI 폴백</strong><br>
                    세대 스냅샷 <code>{ ref, seq }</code> 참조 검증<br>
                    시크릿 안전 입력(<code>type_secret</code>) &amp; CDP 브리지
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Real Device Farm / Local</div>
                  <div class="schematic-desc">
                    <strong>Android (ADB/Wi-Fi) · iPhone (WDA/iOS 27)</strong><br>
                    로컬 실기기 무계정 무료 제어<br>
                    또는 Lusor Cloud ($40/월 폰 + SMS/Vault)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout" class="showcase-icon"></i>
                <span class="showcase-title">공식 모바일 에이전트 플랫폼 및 데모 포털 — lusor.ai</span>
              </div>
              <img src="../assets/images/demo_lusor_dec29.png" alt="Lusor real mobile device AI agent platform homepage" class="showcase-img">
              <p class="showcase-caption">
                ▲ lusor.ai 공식 인터페이스. 로컬 안드로이드·아이폰을 코드와 에이전트로 제어하는 MIT 오픈소스 CLI/SDK와 클라우드 실물 디바이스 팜(Vault·SMS·Mail 연동)을 단일 아키텍처로 통합해 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 모바일 생태계 충돌: Appium/Browserbase 다음 전장은 '클라우드 실물 폰'
            </h3>
            <p>
              웹 자동화 시장에서 Browserbase와 Playwright가 에이전트의 표준 브라우저 인프라가 되었듯, 모바일에서는 Appium 같은 10년 전 QA 프레임워크를 대체할 <strong>에이전트 네이티브 모바일 인프라</strong> 전쟁이 막 불붙었다.
            </p>
            <ul>
              <li><strong>로컬 오픈소스 확산 + 클라우드 디바이스 수익화:</strong> 개발자 개인은 내 폰에 무료 MIT CLI를 물려 앱 자동화·데이터 수집·E2E 테스트를 짜고, 24시간 무인 크롤링이나 다중 기기·SMS 인증(Vault)·미국 번호가 필요한 기업은 월 40달러짜리 Lusor Cloud Phone으로 자연스럽게 이동하는 구조다.</li>
              <li><strong>모바일 플랫폼과의 긴장 관계:</strong> 실물 기기 위에서 실제 소비자 앱을 자동 조작할 수 있게 되면서, 은행·티켓팅·배달·소셜 앱들의 봇 탐지 및 기기 무결성 검증(Play Integrity / App Attest)과 에이전트 합법 대리 실행(Authorized Agent) 간의 기술·약관 줄다리기도 한층 치열해질 전망이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 에이전트가 브라우저 탭을 넘어 주머니 속 앱으로 걸어 들어오다
            </h3>
            <p>
              우리가 하루에 쓰는 디지털 서비스의 80%는 웹 브라우저가 아니라 스마트폰 홈 화면의 아이콘 뒤에 들어 있다. 에이전트가 진정한 개인 비서나 QA 엔지니어가 되려면 결국 그 유리 화면을 직접 터치할 수 있어야 했다.
            </p>
            <p>
              <strong><code>Lusor</code></strong>는 <strong>"시뮬레이터가 아니라 진짜 앱, 무작정 VLM 캡처가 아니라 결정론적 코드 + AI 폴백"</strong>이라는 명쾌한 해답을 들고 모바일 에이전트 인프라의 문을 열었다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=lusor-ai+lusor+mobile+agent+iPhone+Android" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://lusor.ai" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 &amp; 문서
              </a>
              <a href="https://github.com/lusor-ai/lusor" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
