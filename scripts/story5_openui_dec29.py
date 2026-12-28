# -*- coding: utf-8 -*-
# Story 5: thesysdev/openui

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 5] thesysdev/openui                                 -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_openui_dec29.jpg" alt="OpenUI Generative UI Open Standard Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="layout-grid" style="width:12px;height:12px;"></i> GEN-UI STANDARD #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 일간 +687★ (누적 ★28,096 · MIT) · JSON 대비 토큰 67% 절감</span>
              <span class="platform-tag">TypeScript / React · Vue · SwiftUI · Compose · Slack</span>
              <span class="platform-tag">thesysdev / openui</span>
            </div>

            <h2 class="article-headline">
              "무거운 JSON 대신 토큰 67%를 아끼는 스트리밍 UI 언어로, 앱과 메신저를 동시에 렌더링하다" : 생성형 UI 오픈 표준 <code>OpenUI</code>
            </h2>
            <p class="article-snippet">
              LLM에게 차트나 인터랙티브 폼을 그리게 할 때마다 거대한 JSON 스키마가 토큰과 지연시간을 갉아먹던 시대가 저물고 있습니다. 오늘 GitHub 트렌딩에서 <strong>+687스타</strong>(누적 28,096스타)를 더한 <strong><code>thesysdev/openui</code></strong>는 스트리밍 우선 문법 <code>OpenUI Lang</code>을 통해 토큰을 최대 <strong>67%</strong> 줄이면서도 React·Vue·Svelte·Angular·SwiftUI·Jetpack Compose는 물론 Slack·Teams·Discord·Telegram 카드까지 한 번에 그려냅니다.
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
              <i data-lucide="flame"></i> 1. 리드: 2026년에도 AI가 <code>Markdown</code> 글줄만 뱉고 있어야 할까?
            </h3>
            <p>
              사용자가 AI 어시스턴트에게 "지난 분기 매출 추이와 지역별 재고 비교, 그리고 발주 승인 버튼을 만들어 줘"라고 물었을 때, 대부분의 챗봇은 여전히 깨알 같은 마크다운 표와 글줄을 주르륵 늘어놓는다. 아예 프런트엔드 UI를 직접 생성하려 해도 개발자들은 두 가지 벽에 부딪혀 왔다. 모델이 즉석에서 React 코드를 짜게 하면 보안 샌드박스와 깨진 임포트가 발목을 잡고, 정해진 컴포넌트 JSON 스키마로 출력하게 하면 중괄호와 키 이름 반복 때문에 토큰 소모가 폭증하고 스트리밍이 끝날 때까지 화면이 멈춰 버린다.
            </p>
            <p>
              오늘 GitHub Trending 상위권에 오르며 누적 <strong>28,096스타</strong>(MIT)를 돌파한 <strong><code>thesysdev/openui</code></strong>는 바로 그 '대화형 AI와 네이티브 인터페이스 사이의 병목'을 풀기 위해 등장한 생성형 UI(Generative UI) 풀스택 표준이다. 핵심에는 <strong><code>OpenUI Lang</code></strong>이라는 초경량 스트리밍 전용 언어가 있다. <code>npx @openuidev/cli@latest create</code> 한 줄이면 개발자가 허용한 디자인 시스템 컴포넌트에서 시스템 프롬프트를 자동 추출하고, 모델이 토큰을 토해 내는 즉시 실시간으로 차트·폼·테이블·레이아웃을 조립해 보여준다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신의 컴포넌트 라이브러리가 모델이 생성할 수 있는 UI를 정의한다. OpenUI Lang은 모델 출력을 단순 텍스트로 취급하는 대신 JSON 대비 최대 67% 적은 토큰으로 스트리밍하며, Slack·Teams·Discord·모바일 네이티브까지 동일한 결과물을 인터랙티브 카드로 렌더링한다.</strong>"
              </p>
              <small>— thesysdev/openui 공식 문서 및 코어 아키텍처 명세</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 28,000명의 개발자가 'HTML 생성'이 아닌 'OpenUI Lang 계약'을 선택하는가
            </h3>
            <p>
              프런트엔드 팀이 AI에게 화면 생성을 맡길 때 가장 두려워하는 것은 "브랜드 디자인 시스템 붕괴"와 "프롬프트 인젝션 기반 임의 스크립트 실행"이다. Claude Artifacts처럼 매번 통짜 HTML/JS를 생성하는 방식은 원샷 프로토타입에는 좋지만, 실제 프로덕션 SaaS 대시보드나 사내 메신저 봇에 그대로 붙이기에는 무겁고 일관성이 없다.
            </p>
            <p>
              <code>OpenUI</code>는 반대로 <strong>"컴포넌트 카탈로그 계약(Contract)"</strong>을 중심에 세운다. 프레임워크 비종속 코어인 <code>@openuidev/lang-core</code>가 개발자의 컴포넌트 목록을 읽어 모델용 프롬프트를 만들고, 모델은 오직 허용된 컴포넌트와 속성만 간결한 <code>OpenUI Lang</code> 스트림으로 내보낸다. 덕분에 임의의 악성 JS가 실행될 여지가 없고, 토큰 수 자체가 JSON보다 67%나 줄어들어 첫 UI 조각이 화면에 뜨는 체감 속도(TTFB)가 극적으로 빨라진다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>@openuidev/lang-core</code> 스트리밍 파서와 11개 채널·프레임워크 런타임
            </h3>
            <p>
              오늘(12월 28~29일)도 CLI 무깃허브(<code>git</code>/GitHub 없이 프로젝트 생성) 기능과 패키지 버전 업데이트가 쉴 새 없이 병합된 <code>OpenUI</code>의 기술 스택은 다음과 같이 조립된다:
            </p>
            <ul>
              <li><strong>1) 제로-의존성 코어 파서(<code>@openuidev/lang-core</code>):</strong> React나 Angular에 묶이지 않은 순수 TypeScript 코어 계층이 타입 검증, 프롬프트 자동 생성, 그리고 닫히지 않은 스트리밍 토큰을 실시간 AST로 복원하는 점진적(Progressive) 평가 엔진을 담당한다.</li>
              <li><strong>2) 웹·모바일 네이티브 멀티 런타임:</strong> 동일한 <code>OpenUI Lang</code> 스트림을 받아 웹 5대 프레임워크(<strong>React, Vue, Svelte, Angular</strong>)는 물론 모바일 양대 네이티브 UI인 <strong>SwiftUI(iOS)</strong>와 <strong>Jetpack Compose(Android)</strong>까지 1차(First-party) 런타임으로 그려낸다.</li>
              <li><strong>3) <code>@openuidev/channels</code> 메신저 네이티브 어댑터 &amp; LangChain 통합:</strong> 웹앱이 없는 업무 환경에서도 빛을 발한다. <code>@openuidev/channels</code>를 붙이면 같은 모델 출력을 <strong>Slack, Microsoft Teams, Discord, Telegram, WhatsApp</strong> 각각의 네이티브 인터랙티브 카드/블록으로 변환해 주며, <code>@openuidev/langchain</code>으로 LangGraph 에이전트 서버와 즉시 연결된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OpenUI Lang 스트리밍 생성형 UI &amp; 멀티 채널 렌더링 파이프라인</span>
                <span class="schematic-badge">MIT · 67% Fewer Tokens vs JSON · Web + Mobile + Chat</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Component Catalog &rarr; Prompt</div>
                  <div class="schematic-desc">
                    <strong>@openuidev/lang-core</strong><br>
                    허용된 차트·폼·테이블 스펙 추출<br>
                    디자인 시스템 제약 기반 시스템 프롬프트 생성
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Compact Streaming Stream</div>
                  <div class="schematic-desc">
                    <strong>LLM / LangGraph (@openuidev/langchain)</strong><br>
                    장황한 JSON 대신 <code>OpenUI Lang</code> 방출<br>
                    토큰 67% 절감 · 토큰 도착 즉시 점진 파싱
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Multi-Target Renderers</div>
                  <div class="schematic-desc">
                    <strong>Web · Native · @openuidev/channels</strong><br>
                    React/Vue/Svelte/Angular + SwiftUI/Compose<br>
                    Slack · Teams · Discord · Telegram 카드 직결
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout" class="showcase-icon"></i>
                <span class="showcase-title">공식 Generative UI 표준 포털 및 비교 데모 — openui.com</span>
              </div>
              <img src="../assets/images/demo_openui_dec29.png" alt="OpenUI Open Standard for Generative UI official site and comparison demo" class="showcase-img">
              <p class="showcase-caption">
                ▲ openui.com 공식 인터페이스. React·Vue·Svelte·Angular·Lynx 등을 아우르는 단일 스펙과 함께, 일반 텍스트/마크다운 응답('Without')과 OpenUI Lang 기반 인터랙티브 생성형 UI('With OpenUI')의 차이를 실시간으로 대비해 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 표준 경쟁: '마크다운 챗봇'에서 '에이전트 네이티브 OS UI'로
            </h3>
            <p>
              오늘 Hacker News에서 175점을 기록한 <strong><code>FastAPI MCP</code></strong> 통합이나 최근 급증한 사내 AI 코파일럿 프로젝트들을 보면, 백엔드 도구 연결 표준은 이미 MCP(Model Context Protocol)로 빠르게 수렴하고 있다. 반면 "에이전트가 받아온 데이터를 사용자 눈앞에 어떤 UI로 띄울 것인가"에 대한 프런트엔드 표준은 Vercel AI SDK의 React 전용 RSC 스트리밍이나 각 사의 독자 JSON 포맷으로 찢어져 있었다.
            </p>
            <ul>
              <li><strong>크로스-에코시스템 중립성:</strong> <code>OpenUI</code>는 React 독점을 깨고 SwiftUI·Jetpack Compose·메신저 채널까지 단일 언어로 묶어, 사내 에이전트가 웹 대시보드에서든 Slack 채널에서든 똑같은 인터랙티브 승인 폼을 띄울 수 있게 만든다.</li>
              <li><strong>사칭 코인 경고와 오픈 거버넌스:</strong> 프로젝트가 급성장하자 이름을 도용한 가짜 암호화폐가 등장했고, 메인테이너들은 README 최상단에 "OpenUI는 어떠한 코인이나 토큰도 발행하지 않는다"는 경고를 박아 두며 순수 MIT 오픈소스 표준 수호에 집중하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 텍스트 상자 안에 갇혀 있던 소프트웨어 인터페이스가 녹아내리다
            </h3>
            <p>
              사용자가 매번 고정된 100개의 메뉴 버튼을 외우고 찾아다니는 대신, 의도를 말하면 그 순간 가장 필요한 입력 폼과 시각화 차트가 눈앞에 솟아났다가 사라지는 시대. 그 비전이 실현되려면 프런트엔드 모델 출력 자체가 인간이 읽기 편한 문장이나 기계적인 JSON이 아니라, <strong>UI 그 자체를 스트리밍하기 위해 태어난 언어</strong>여야 했다.
            </p>
            <p>
              <strong><code>OpenUI</code></strong>는 마크다운 채팅창의 한계를 67% 가벼운 문법으로 뚫어내며, 2027년 모든 앱의 앞단을 '실시간 생성 인터페이스'로 바꿀 가장 강력한 오픈 표준 후보로 떠올랐다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=thesysdev+openui+generative+ui+lang" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://www.openui.com/playground" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> OpenUI Playground 체험
              </a>
              <a href="https://github.com/thesysdev/openui" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
