# -*- coding: utf-8 -*-
# Story 4: context-dot-dev/blood-browser

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 4] context-dot-dev/blood-browser                    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_bloodbrowser_dec28.jpg" alt="Blood Browser Chromium-Free 26MB Headless Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="globe" style="width:12px;height:12px;"></i> ENGINE #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 48시간 만에 ★3,234 (67.1★/h · MIT) · v0.1.10</span>
              <span class="platform-tag">Blood Lang / CDP + Playwright + MCP</span>
              <span class="platform-tag">context-dot-dev / blood-browser</span>
            </div>

            <h2 class="article-headline">
              "크로미움 273MB를 버리고 26MB 단일 바이너리로 933페이지를 29MB 메모리에 크롤링하다" : Blood 언어로 밑바닥부터 짠 <code>Blood Browser</code>
            </h2>
            <p class="article-snippet">
              AI 에이전트가 웹페이지 하나를 읽겠다고 300MB짜리 헤드리스 크롬과 1GB RAM을 태우는 비효율에 종지부를 찍는 <strong><code>context-dot-dev/blood-browser</code></strong>가 공개 48시간 만에 <strong>3,234스타</strong>를 기록했습니다. 크로미움 없이 <code>Blood</code> 언어로 처음부터 구축한 <strong>26MB</strong> 단일 파일 브라우저로, Playwright·Puppeteer·Selenium·MCP까지 그대로 꽂아 쓰면서도 메모리는 <strong>34배</strong> 적게, 크롤링은 <strong>3.8배</strong> 빠르게 해치웁니다.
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
              <i data-lucide="flame"></i> 1. 리드: 웹 스크레이퍼 하나 돌리려고 거대한 크롬 엔진을 통째로 짊어지던 날들
            </h3>
            <p>
              오늘날 AI 에이전트에게 웹 브라우징 능력을 붙이거나 대규모 크롤러를 띄울 때 개발자가 마주하는 첫 번째 비용은 언제나 '헤드리스 크로미움(Headless Chromium)'의 엄청난 체급이다. <code>chrome-headless-shell</code> 151만 해도 디스크에서 <strong>273MB</strong>를 차지하고, 실제 933개 페이지를 순회하는 크롤링 작업에는 무려 <strong>1,011MB</strong>의 메모리와 21.2초의 CPU 시간을 소모한다. 오디오·비디오 디코더, WebRTC, GPU 컴포지팅, 멀티프로세스 샌드박스까지 인간용 데스크톱 브라우저의 모든 무게를 에이전트가 고스란히 떠안아야 했기 때문이다.
            </p>
            <p>
              12월 25일 공개되어 <code>v0.1.10</code>까지 숨 가쁘게 달려온 <strong><code>context-dot-dev/blood-browser</code></strong>는 그 거대한 짐을 바닥부터 덜어냈다. 크롤러 인프라 기업 Context.dev가 <em>"우리 웹 크롤러가 훨씬 적은 자원으로 더 빠르게 돌 수 있는지 확인하고 싶어서"</em> 직접 만든 이 브라우저는 크로미움을 단 1바이트도 품지 않았다. 이번 성탄절 연휴 GitHub를 휩쓴 신흥 시스템 언어 <strong>Blood</strong>(<code>blood-lang.org</code> — <code>anomalyco/bloodshot</code> ★4,478·<code>Mail-0/BloodUI</code> ★147·<code>Heman10x-NGU/llama.blood</code> ★227 동시 폭발)로 밑바닥부터 새로 작성해, 단 <strong>26MB</strong> 단일 바이너리 안에 JS 엔진·DOM·CSS·레이아웃·페인트·CDP 서버·MCP까지 모두 담아냈다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>단 하나의 26MB 파일 안에 담긴 완전한 브라우저. 스크레이핑과 자동화를 위해 Blood 언어로 밑바닥부터 작성했다. 내부에 크로미움은 없다. 933페이지 크롤링에 29MB 메모리(헤드리스 크로미움 1,011MB 대비 34배 절감)와 3.8초만 쓴다.</strong>"
              </p>
              <small>— context-dot-dev/blood-browser 공식 벤치마크 및 프로젝트 소개</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 Playwright 호환성 + 20ms 콜드 스타트 조합이 파괴적인가
            </h3>
            <p>
              과거에도 가벼운 HTML 파서나 <code>jsdom</code> 같은 흉내 내기 도구는 있었다. 하지만 현대 웹의 JavaScript 실행, CSS 계산 레이아웃, 스크린샷·PDF 캡처, 그리고 기존 자동화 생태계(Playwright/Puppeteer/Selenium) 호환을 동시에 충족하지 못해 결국 개발자들은 다시 크롬 컨테이너로 돌아가곤 했다.
            </p>
            <p>
              <code>Blood Browser</code>는 <code>blood-browser serve --cdp</code> 한 줄만 띄우면 기존 Playwright(<code>chromium.connectOverCDP</code>)와 Puppeteer 코드를 <strong>단 한 줄만 바꿔 그대로 재사용</strong>할 수 있다. 작은 페이지 기준 실행부터 스크린샷 촬영까지 <strong>20ms</strong>(크로미움 144ms 대비 7배), Puppeteer 스크립트 100회 반복은 <strong>0.58초</strong>(4.4초 대비 7.6배) 만에 끝난다. 게다가 <code>blood-browser mcp</code>를 내장해 Claude Code·Codex·Cursor가 즉각 호출할 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Blood 효과 시스템을 통한 컴파일 타임 격리 · 아레나 <code>u32</code> 인덱스 · 지연 계산
            </h3>
            <p>
              <code>docs/ARCHITECTURE.md</code>를 보면 <code>Blood Browser</code>가 크로미움 없이도 빠르고 안전한 비결이 Blood 언어의 고유한 설계와 결합되어 있음을 알 수 있다:
            </p>
            <ul>
              <li><strong>1) 컴파일러가 강제하는 무권한 페이지 엔진 ("Pages hold no authority"):</strong> Blood 언어는 모든 함수가 자신이 사용하는 호스트 서비스(Effect/Capability)를 명시하도록 강제한다. 브라우저 코어(HTML/CSS/레이아웃/페인트/JS/Web API)는 파일·소켓 서비스를 단 하나도 임포트하지 못하므로, 웹페이지 코드가 파일이나 네트워크에 직접 접근하는 것이 <strong>컴파일 타임에 원천 봉쇄</strong>된다. 모든 통신은 I/O 스레드의 <code>net.Handle</code>(<code>net.Cmd</code>/<code>net.Event</code> 채널)을 거쳐 프록시·사설망 차단·용량 정책 검사를 통과해야만 나간다.</li>
              <li><strong>2) 포인터 없는 평탄 아레나(Flat Arenas) &amp; <code>u32</code> 인덱스:</strong> DOM 노드, 박스, 스타일, AST, JS 객체가 모두 거대한 힙 포인터 그래프 대신 평탄한 배열 아레나에 담겨 <code>u32</code> 인덱스로 서로를 가리킨다. 캐시 지역성이 극대화될 뿐 아니라 페이지 종료 시 아레나 통째로 단숨에 해제되고, 잘못된 인덱스는 메모리 오염 대신 즉시 트랩(Trap)으로 멈춘다.</li>
              <li><strong>3) 1페이지 1프로세스 풀 + 극단적 지연 계산(Do Less):</strong> <code>v0.1.10</code>에서는 HTTPS 혼합 콘텐츠 차단, Web Worker CSP <code>worker-src</code> 강제, 무한 루프 스크립트 타임아웃 생존 처리까지 보강됐다. 또한 함수 단위 JIT/컴파일, 필요 시점에만 재계산하는 스타일/레이아웃, Markdown 추출 시 페인트 스킵으로 불필요한 연산을 철저히 쳐냈다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Blood Browser 무권한 샌드박스 &amp; 1-Page-1-Process 아키텍처</span>
                <span class="schematic-badge">26MB Single Binary · 34× Less RAM · 20ms Capture</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Automation &amp; Agent Entry</div>
                  <div class="schematic-desc">
                    <strong>CLI · HTTP · CDP · WebDriver · MCP</strong><br>
                    Playwright / Puppeteer 한 줄 연결<br>
                    Markdown / JSON / PDF / PNG 출력
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Isolated Page Worker (Main)</div>
                  <div class="schematic-desc">
                    <strong>JS + DOM + CSS + Layout + Paint</strong><br>
                    평탄 아레나 &amp; <code>u32</code> 인덱스 구조<br>
                    호스트 파일/소켓 권한 제로(컴파일 보장)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Policy-Enforced I/O Thread</div>
                  <div class="schematic-desc">
                    <strong><code>net.Cmd</code> / <code>net.Event</code> 채널 게이트</strong><br>
                    TLS · 프록시 · 쿠키 · CSP · 사설망 차단<br>
                    크래시 워커 즉시 폐기 &amp; 수 ms 재기동
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="compass" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 &amp; 크로미움 대비 벤치마크 — bloodbrowser.context.dev</span>
              </div>
              <img src="../assets/images/demo_bloodbrowser_dec28.png" alt="Blood Browser official website bloodbrowser.context.dev benchmarks" class="showcase-img">
              <p class="showcase-caption">
                ▲ bloodbrowser.context.dev 공식 웹사이트 화면. 26MB 단일 바이너리로 933페이지를 29MB RAM(크로미움 1,011MB)에 주파하는 실측 벤치마크와 Playwright/MCP 즉시 연동 가이드를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 충격: 클라우드 브라우저 API 시장과 Blood 언어의 동반 부상
            </h3>
            <p>
              AI 에이전트 붐을 타고 Browserbase, Firecrawl, 클라우드 헤드리스 브라우저 API 기업들이 "무거운 크롬 컨테이너 풀을 대신 띄워 준다"며 막대한 요금을 받는 동안, <code>Blood Browser</code>는 MIT 라이선스로 브라우저 엔진 자체의 비용 구조를 10분의 1 이하로 깎아 내렸다.
            </p>
            <ul>
              <li><strong>명확한 한계와 정직한 스펙 공개:</strong> 오디오·비디오 재생은 지원하지 않으며, 봇 차단을 우회하기 위해 신원을 위장하지 않고 정직하게 자체 유저 에이전트를 밝힌다. 무거운 SPA 웹앱은 크롬이 더 빠를 수 있지만, 대량 문서 수집·에이전트 리서치·테스트 영역에서는 압도적인 밀도 우위를 점한다.</li>
              <li><strong>Blood 언어(0.0.23)의 실전 데뷔:</strong> 이번 연휴 동시에 폭발한 <code>anomalyco/bloodshot</code>(5MB 네이티브 바이너리 3D 패스트레이싱 영화 스튜디오, ★4,478)과 함께, <code>Blood Browser</code>는 신흥 시스템 언어 Blood가 실제 고성능 인프라를 짤 수 있는 성숙도에 도달했음을 전 세계에 각인시켰다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 인간용 브라우저가 아니라 '에이전트용 브라우저'의 탄생
            </h3>
            <p>
              지난 30년간 브라우저는 인간의 눈을 즐겁게 하기 위해 4K 영상과 3D 게임을 품으며 수백 MB의 거인으로 진화해 왔다. 하지만 웹을 가장 많이 읽는 주체가 인간에서 AI 에이전트와 크롤러로 바뀌는 순간, 그 거대한 몸집은 축복이 아니라 세금이 된다.
            </p>
            <p>
              <strong><code>Blood Browser</code></strong>가 던지는 메시지는 명쾌하다: 에이전트에게 필요한 것은 유튜브가 돌아가는 거대한 크롬이 아니라, 20밀리초 만에 HTML과 DOM을 정확히 낚아채는 26MB짜리 날카로운 작살이다.
            </p>

            <div class="project-links">
              <a href="https://bloodbrowser.context.dev" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> Blood Browser 공식 사이트
              </a>
              <a href="https://www.youtube.com/results?search_query=blood+browser+context+dev+headless" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/context-dot-dev/blood-browser" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
