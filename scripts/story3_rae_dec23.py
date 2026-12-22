# -*- coding: utf-8 -*-
# Story 3: kalil0321/reverse-api-engineer (Turn Websites into Typed APIs)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 3] kalil0321/reverse-api-engineer : WEB-TO-API      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_rae_dec23.jpg" alt="Reverse API Engineer Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="code-2" style="width:12px;height:12px;fill:#fff;"></i> API AUTOMATION #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 오늘 ★457 (총 ★7,707 · MIT) · v0.18.0 출시</span>
              <span class="platform-tag">Python + Browser MCP / HAR Synthesis</span>
              <span class="platform-tag">kalil0321 / reverse-api-engineer</span>
            </div>

            <h2 class="article-headline">
              "개발자 도구에서 cURL 복사하던 노가다를 끝내다" : 웹사이트를 11개 언어 타입형 API로 깎아내는 <code>Reverse API Engineer</code>
            </h2>
            <p class="article-snippet">
              공식 API를 막아두거나 비싼 엔터프라이즈 요금제 뒤로 숨긴 웹사이트 데이터를 긁어오려면 매번 무거운 헤드리스 브라우저를 띄우거나 크롬 DevTools 네트워크 탭에서 cURL을 일일이 복사해야 했습니다. 브라우저 트래픽(HAR)을 포착해 파이썬·TypeScript·Go·Rust 등 <strong>11개 언어의 깔끔한 API 클라이언트</strong>로 자동 컴파일해 주는 <strong><code>kalil0321/reverse-api-engineer</code></strong>가 <code>v0.18.0</code>(OpenCode 2·자격증명 <code>.env</code> 격리·속도 30% 단축) 출시와 함께 오늘 +457스타를 기록했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 18개 뉴욕 숙소와 애플 채용 공고 뒤에 숨어 있던 JSON 한 줄의 비밀
            </h3>
            <p>
              개발자라면 누구나 한 번쯤 겪어본 장면이 있다. 공식 API 문서가 없는 서비스나, 연간 수천만 원짜리 B2B 계약을 맺어야만 API 키를 내주는 웹사이트에서 필요한 데이터를 주기적으로 가져와야 하는 상황이다. 결국 크롬 개발자 도구(DevTools)의 Network 탭을 열고, 수백 개의 정적 이미지와 트래킹 스크립트 사이에서 진짜 데이터가 오가는 XHR/GraphQL 패킷을 눈이 빠지게 뒤진 뒤, <code>Copy as cURL</code>을 눌러 파이썬 스크립트로 덕지덕지 땜질하게 된다.
            </p>
            <p>
              <strong><code>kalil0321/reverse-api-engineer</code></strong>(CLI 명령 <code>rae</code>)는 바로 그 지루한 리버스 엔지니어링을 에이전트 시대의 자동화 파이프라인으로 바꿨다. 터미널에 <code>"애플 채용 페이지에서 모든 공고를 가져오는 API를 만들어 줘"</code>라고 한 줄 입력하면, 브라우저가 직접 사이트를 탐색하며 네트워크 트래픽을 <code>HAR</code> 파일로 낚아챈 뒤 모델이 인증 헤더·페이지네이션·스키마를 해독해 <code>api_client.py</code>와 타입 정의, 실행 예제까지 폴더 하나에 딱 떨어지게 생성한다. 12월 21일 <code>v0.18.0</code> 릴리스 직후 오늘 하루에만 <strong>457스타</strong>를 보태며 누적 <strong>7,707스타</strong>를 돌파했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>웹사이트를 API로 바꾸라. 당신이 직접 브라우저를 조작하거나 에이전트가 탐색하게 두면, 사이트가 실제로 호출하는 숨은 엔드포인트를 포착해 Python·TS·Go·Java·Rust 등 깔끔한 타입형 클라이언트를 즉시 만들어 낸다. 더 이상 DevTools를 열고 cURL을 복사할 필요가 없다.</strong>"
              </p>
              <small>— kalil0321/reverse-api-engineer 공식 문서 및 reverseapi.dev 데모</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "매번 브라우저를 돌리는 에이전트"에서 "가벼운 API 클라이언트를 생성하는 컴파일러"로
            </h3>
            <p>
              최근 유행하는 브라우저 자동화 에이전트들은 데이터를 하나 조회할 때마다 매번 수백 MB짜리 Chromium을 띄워 클릭하고 DOM을 파싱한다. 느리고, 비싸고, UI 버튼 위치만 살짝 바뀌어도 깨진다. 반면 <code>reverse-api-engineer</code>의 철학은 <strong>"브라우저는 단 한 번, 리버스 엔지니어링 단계에서만 쓰고 프로덕션에서는 순수 HTTP API 호출만 남겨라"</strong>이다.
            </p>
            <p>
              12월 21일 나온 <strong><code>v0.18.0</code></strong>은 실무 투입 완성도를 한 단계 더 끌어올렸다. 첫째, 로컬 Playwright MCP 바이너리를 매번 <code>npx</code>로 새로 받지 않고 <code>~/.reverse-api/node</code> 캐시에서 즉시 기동해 초기 실행 시간을 9.4초에서 <strong>6.5초로 약 30% 단축</strong>했다. 둘째, 최근 오픈소스 진영에서 급부상한 <strong>OpenCode 2(2.6.6) 서버 API</strong> 및 로컬 Ollama 컨텍스트 검증을 정식 지원한다. 셋째, 포착된 쿠키·인증 토큰을 생성된 소스코드 안에 하드코딩하지 않고 별도 <code>.env</code> 파일로 자동 격리하며, 에이전트가 웹페이지에 입력하는 민감 정보는 세션 로그에 남기지 않도록 보안 위생을 대폭 강화했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 3모드(Manual · Agent · Engineer) &amp; Chrome-MCP · HAR 합성 루프
            </h3>
            <p>
              <code>rae</code>는 사용자가 로그인 세션 유무와 자동화 수준에 따라 <code>Shift+Tab</code>으로 세 가지 모드를 오가며 최적의 트래픽 포착 경로를 선택하게 설계됐다:
            </p>
            <ul>
              <li><strong>1) 3가지 브라우저 캡처 드라이버:</strong> 기본 <code>chrome-mcp</code>는 사용자의 실제 Chrome(146+ 원격 디버깅 포트)에 붙어 기존 로그인·쿠키 세션을 그대로 재활용하고, <code>auto</code> 모드는 격리된 Playwright MCP로 정밀 <code>HAR</code> 파일을 기록하며, Vercel의 <code>agent-browser</code> CLI 연동 및 <code>manual</code>(수동 조작 후 자동 역공학) 모드도 지원한다.</li>
              <li><strong>2) HAR 트래픽 정제 &amp; 시크릿 보호:</strong> 캡처된 거대 HAR 파일에서 광고·이미지·정적 에셋을 걷어내고, 실제 JSON/GraphQL 페이로드와 인증 흐름만 모델에 넘긴다. 최신 커밋(#262)에서는 <code>author</code> 같은 일반 단어를 시크릿 키로 오인하던 필터 버그까지 정교하게 다듬었다.</li>
              <li><strong>3) 11개 언어 타입형 SDK 합성 &amp; 재엔지니어링(<code>engineer</code>):</strong> 한 번 HAR 파일을 확보해 두면 LLM 호출을 다시 긁어올 필요 없이 <code>engineer &lt;run_id&gt;</code> 명령으로 Python, TypeScript, JavaScript, Go, Java, C#, PHP, Ruby, C, PowerShell 등 원하는 언어로 클라이언트를 몇 번이고 재생성할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Reverse API Engineer (rae v0.18.0) 웹-투-API 합성 파이프라인</span>
                <span class="schematic-badge">Chrome MCP / Playwright HAR · Secret Isolation · 11-Lang Client Gen</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Capture (Agent / Manual)</div>
                  <div class="schematic-desc">
                    <strong>실브라우저 세션 &amp; HAR 기록</strong><br>
                    chrome-mcp · Playwright · agent-browser<br>
                    XHR·GraphQL·인증 헤더 정밀 포착
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Sanitize &amp; Synthesize</div>
                  <div class="schematic-desc">
                    <strong>트래픽 해독 &amp; 시크릿 격리</strong><br>
                    노이즈 제거 후 엔드포인트·스키마 추론<br>
                    쿠키·토큰은 코드 밖 <code>.env</code>로 분리
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Typed Client Output</div>
                  <div class="schematic-desc">
                    <strong>11개 언어 즉시 실행 SDK</strong><br>
                    <code>api_client.py</code> · Go · TS · Rust 등 생성<br>
                    <code>engineer &lt;id&gt;</code>로 무제한 재생성
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="globe" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 웹 UI — reverseapi.dev ("Turn websites into APIs")</span>
              </div>
              <img src="../assets/images/demo_rae_dec23.png" alt="Reverse API Engineer official website reverseapi.dev" class="showcase-img">
              <p class="showcase-caption">
                ▲ reverseapi.dev 공식 웹사이트 메인 화면. <code>uv tool install reverse-api-engineer</code> 단 한 줄로 설치해 에어비앤비·스팀·채용 포털 등 웹 UI 뒤에 숨은 JSON 엔드포인트를 46초 만에 타입형 클라이언트로 변환하는 RAE Desktop 및 CLI 워크플로우를 제공한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: "데이터는 UI 뒤에 가둘 수 없다"
            </h3>
            <p>
              수많은 웹 플랫폼이 일반 사용자에게는 무료 웹 화면으로 모든 목록과 가격을 보여주면서, 정작 개발자와 파트너사에는 공식 API를 닫아버리거나 천문학적인 데이터 API 구독료를 청구한다. 기존에는 스크래퍼가 무거운 헤드리스 브라우저를 유지보수해야 했기에 플랫폼의 잦은 CSS 클래스 변경만으로도 데이터 파이프라인이 수시로 망가졌다.
            </p>
            <ul>
              <li><strong>웹 스크래핑 SaaS의 해자 붕괴:</strong> <code>reverse-api-engineer</code>는 프론트엔드 HTML 파싱을 건너뛰고 백엔드 API 스키마 자체를 자동 추출하므로, 웹사이트 디자인이 리뉴얼돼도 살아남는 훨씬 견고한 클라이언트를 1분 안에 손에 쥐여 준다.</li>
              <li><strong>법적·윤리적 경계선:</strong> 공개 웹 트래픽의 상호운용성 분석과 자동화는 미국 제9연방항소법원의 <em>hiQ Labs v. LinkedIn</em> 판례에서 공개 데이터 접근권과 서비스 약관(ToS)의 충돌로 치열하게 다퉈온 영역이다. <code>rae</code>가 <code>v0.18.0</code>에서 인증 자격증명을 강제 분리하고 로컬 OpenCode·Ollama 및 코딩 에이전트 스킬(<code>npx skills add</code>)로 직접 통합된 것은, 이 기술이 이제 소수의 데이터 브로커를 넘어 모든 개발자의 일상 자동화 도구로 내려왔음을 뜻한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 모든 웹사이트는 이미 스스로의 API를 말하고 있었다
            </h3>
            <p>
              브라우저가 화면을 그릴 수 있다면, 그 뒤에는 이미 깔끔한 JSON 데이터를 실어 나르는 HTTP API가 뛰고 있다. 다만 그것을 사람 눈이 읽을 수 있는 코드로 번역해 줄 통역사가 없었을 뿐이다.
            </p>
            <p>
              단 한 번의 브라우저 방문을 11개 언어의 영구적인 SDK로 증류해 내는 <strong><code>Reverse API Engineer</code></strong> 앞에서, "우리 서비스는 공식 API가 없습니다"라는 변명은 이제 더 이상 데이터 장벽으로 작동하지 않는다.
            </p>

            <div class="project-links">
              <a href="https://reverseapi.dev" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> reverseapi.dev 공식 사이트
              </a>
              <a href="https://www.youtube.com/results?search_query=reverse-api-engineer+HAR+API+client" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/kalil0321/reverse-api-engineer" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
