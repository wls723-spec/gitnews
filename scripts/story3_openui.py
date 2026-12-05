# -*- coding: utf-8 -*-
# Story 3: thesysdev/openui (The Open Standard for Generative UI)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] thesysdev/openui                                  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_openui.jpg" alt="OpenUI Generative UI Streaming Language Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="layers" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · GENERATIVE UI</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 트렌딩 3위 · 오늘 ★969 급등(총 ★18,143) · JSON 대비 토큰 67% 절감 · MIT</span>
              <span class="platform-tag">GitHub Trending #3</span>
              <span class="platform-tag">thesysdev / openui</span>
            </div>

            <h2 class="article-headline">
              "JSON은 너무 무겁고 마크다운은 너무 빈약하다" — 토큰 67% 줄이고 SwiftUI까지 뚫은 생성형 UI 표준 <code>OpenUI</code>
            </h2>

            <div class="article-subheadline">
              스트리밍 특화 DSL <code>OpenUI Lang</code>으로 LLM 응답이 흘러나오는 즉시 React·Vue·Svelte·Angular·SwiftUI 네이티브 컴포넌트를 조립해 14.2초 대기를 4.9초로 단축한 오픈소스 풀스택 프레임워크
            </div>
            <p class="article-snippet">
              AI 챗봇이 여전히 장황한 불릿 리스트나 깨진 마크다운 표만 뱉어내는 이유는 웹 UI를 기술하는 JSON 스키마가 LLM에게 지나치게 장황하고 스트리밍 중 파싱하기 어렵기 때문입니다. 오늘 하루 별 <strong>969개</strong>를 쓸어 담으며 트렌딩에 오른 MIT 오픈소스 <strong><code>thesysdev/openui</code></strong>(총 ★18,143)는 전용 스트리밍 언어 <strong><code>OpenUI Lang</code></strong>으로 Vercel JSON-Render 대비 토큰을 최대 <strong>67.1%</strong>(전체 평균 52.8%) 절감하고, 12월 5일에는 <strong><code>intelligent-ui-swift</code></strong>와 SwiftUI 렌더러까지 전격 병합하며 웹과 모바일을 아우르는 생성형 UI(GenUI) 오픈 표준으로 치고 나갔습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 차트와 폼이 그려지기까지 14.2초를 멍하니 기다리던 AI 채팅창의 종말
            </h3>
            <p>
              사용자가 AI 어시스턴트에게 "지난 3분기 매출 추이 차트와 필터 폼을 띄워줘"라고 요청했을 때, 기존 JSON 기반 생성형 UI(GenUI) 파이프라인은 중괄호와 따옴표, 반복되는 프로퍼티 키 이름을 쏟아내느라 2,200~2,400토큰을 태우기 일쑤다. 초당 60토큰 속도로 스트리밍해도 첫 화면이 완성될 때까지 평균 <strong>14.2초</strong>를 기다려야 하고, 중간에 닫는 괄호 하나가 어긋나면 전체 위젯이 하얗게 깨져버린다.
            </p>
            <p>
              Thesys 팀이 공개한 <strong><code>thesysdev/openui</code></strong>(★18,143 · 포크 1,335회 · MIT)는 바로 이 "JSON의 세금"을 정면으로 걷어냈다. <code>npx @openuidev/cli@latest create</code> 한 줄로 스캐폴딩되는 이 프레임워크는 12월 5일 하루에만 SwiftUI용 지능형 UI 패키지(<code>intelligent-ui-swift</code>, <code>#1811</code>)와 Swift 렌더러(<code>#1798</code>)를 잇달아 메인 브랜치에 합류시키며 React·Vue·Svelte·Angular·Email은 물론 iOS/macOS 네이티브 앱까지 단 하나의 언어로 통합하고 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "모델이 생성하는 UI는 구조화되어 있으면서도 동시에 토큰 단위로 스트리밍될 수 있어야 한다. <strong><code>OpenUI Lang</code>은 7개 UI 시나리오 합산 4,800토큰만으로 JSON(10,180토큰)과 동일한 대시보드·폼·차트를 그려내며</strong>, 지연 시간을 14.2초에서 4.9초로 3배 앞당긴다."
              </p>
              <small>— OpenUI Official Benchmarks (tiktoken GPT-5 Encoder · MIT License)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 Vercel <code>json-render</code>·Google <code>A2UI</code>와 다른 독자 문법을 팠는가
            </h3>
            <p>
              지금까지 GenUI 시장은 크게 두 진영으로 나뉘어 있었다. ① 모델이 자유롭게 HTML/React 코드를 생성해 <code>iframe</code> 샌드박스에 띄우는 방식(보안·스타일 일관성 취약)과 ② Vercel <code>json-render</code>·Google <code>A2UI</code>처럼 정해진 JSON 스키마를 스트리밍하는 방식(토큰 3배 낭비·느린 응답)이다.
            </p>
            <p>
              <code>OpenUI</code>는 제3의 길인 <strong>도메인 특화 컴팩트 DSL(<code>OpenUI Lang</code>)</strong>을 표준으로 제시했다. 공식 <code>tiktoken</code>(GPT-5 인코더) 벤치마크에서 연락처 폼(<code>contact-form</code>) 생성 시 Vercel JSON-Render는 893토큰, 기존 Thesys C1 JSON은 849토큰을 소모한 반면, <code>OpenUI Lang</code>은 <strong>294토큰(-67.1%)</strong>으로 끝냈다. 대시보드(2,247 → 1,226토큰), 이커머스 상품 페이지(2,449 → 1,166토큰)에서도 일관되게 절반 이하의 토큰 비용을 기록하며, LangChain/LangGraph용 AG-UI 어댑터(<code>@openuidev/langchain</code>)와 A2UI v1.0 호환 페이로드(<code>@openuidev/a2ui</code>)까지 품어 기존 에이전트 생태계와의 호환성도 확보했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Zod 스키마 기반 프롬프트 컴파일 × 프레임워크 독립 코어
            </h3>
            <p>
              <code>OpenUI</code>가 가벼우면서도 엔터프라이즈 보안과 멀티 프레임워크 이식성을 동시에 잡은 비결은 3단 파이프라인에 있다:
            </p>
            <ul>
              <li><strong>라이브러리 주도 프롬프트 자동 생성(<code>@openuidev/lang-core</code>):</strong> 개발자가 앱에서 허용할 컴포넌트(차트, 테이블, 폼 등)와 Props 타입을 <strong>Zod 스키마</strong>로 등록해 두면, 프레임워크에 전혀 의존하지 않는 코어 엔진이 LLM에게 넘길 최적화된 시스템 프롬프트와 <code>OpenUI Lang</code> 문법 가이드를 자동 생성한다.</li>
              <li><strong>점진적 스트리밍 파서 &amp; 멀티 런타임 바인딩:</strong> LLM이 <code>OpenUI Lang</code> 토큰을 흘려보내는 즉시 파서가 부분 트리를 평가(Runtime Evaluation)해 React(<code>@openuidev/react-lang</code>), Vue 3(<code>@openuidev/vue-lang</code>), Svelte 5(<code>@openuidev/svelte-lang</code>), Angular(<code>@openuidev/angular-lang</code>), SwiftUI, 그리고 무빌드 <code>browser-bundle</code>까지 지연 없이 화면을 갱신한다.</li>
              <li><strong>화이트리스트 기반 통제 렌더링 &amp; 내장 데이터 페칭:</strong> 모델은 사전에 등록된 컴포넌트 심볼과 타입 제약 바깥의 임의 HTML/JS를 주입할 수 없다. 또한 OpenAI-style 텍스트 스트림을 넘어 컴포넌트 내부의 비동기 데이터 페칭과 <code>@openuidev/devtools</code> 인스펙터, 클라우드 관측성(Observability) 버스까지 일체형으로 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OpenUI 스트리밍 생성형 UI(GenUI) 3단계 컴파일 아키텍처</span>
                <span class="schematic-badge">-52.8% Tokens vs JSON · 4.9s Latency · React/Vue/Svelte/Angular/SwiftUI</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Typed Component Registry</div>
                  <div class="schematic-desc">
                    허용할 UI 컴포넌트·Props를 <strong>Zod 스키마</strong>로 선언<br>
                    <code>@openuidev/lang-core</code>가 시스템 프롬프트 자동 합성<br>
                    허용 목록 외 임의 스크립트 생성 차단
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. OpenUI Lang Stream</div>
                  <div class="schematic-desc">
                    LLM이 JSON 중괄호 대신 압축 <strong>OpenUI Lang</strong> 방출<br>
                    연락처 폼 <strong>-67.1%</strong>, 7종 합산 <strong>-52.8%</strong> 토큰 절감<br>
                    AG-UI·LangGraph·A2UI v1.0 프로토콜 호환
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Progressive Multi-UI Render</div>
                  <div class="schematic-desc">
                    토큰 도착 즉시 부분 AST 평가 &amp; 점진적 렌더링<br>
                    React·Vue·Svelte·Angular·Email·<strong>SwiftUI</strong> 동시 지원<br>
                    60 tok/s 기준 응답 지연 14.2s &rarr; <strong>4.9s</strong> 단축
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 사이트 실화면 — openui.com OpenUI Lang vs JSON 비교 및 인터랙티브 데모</span>
              </div>
              <img src="../assets/images/demo_openui.png" alt="OpenUI Official Website and OpenUI Lang vs JSON Benchmark View" class="showcase-img">
              <p class="showcase-caption">
                ▲ OpenUI 공식 사이트(openui.com)에서 공개된 OpenUI Lang 스트리밍 아키텍처 및 JSON-Render 대비 토큰·지연시간 비교 화면. 동일한 대시보드와 차트 컴포넌트를 렌더링하면서도 절반 이하의 토큰으로 즉각적인 인터랙티브 UI를 그려내는 모습을 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 산업 분기점: '텍스트 채팅창'에서 '동적 소프트웨어 캔버스'로
            </h3>
            <p>
              <code>OpenUI</code>의 부상은 에이전트 UX와 오픈소스 거버넌스 양면에서 중요한 전환점을 보여준다:
            </p>
            <ul>
              <li><strong>API 비용 절감과 UX의 동시 해결:</strong> 기업이 AI 어시스턴트 안에 복잡한 대시보드·장바구니·설정 패널을 띄우려 할 때, JSON 토큰 비용은 곧장 마진을 갉아먹는 원가였다. <code>OpenUI Lang</code>은 MIT 오픈소스 코어 위에 오픈코어 엔터프라이즈 콘솔(<code>@openuidev/observability-cloud</code>·OpenUI Gateway)을 얹는 수익 모델을 취하면서도, 언어 스펙 자체를 개방해 에코시스템 표준 지위를 노린다.</li>
              <li><strong>사칭 코인 주의보와 오픈 표준의 진통:</strong> 주목도가 급등하자 README 상단에 <em>"OpenUI는 공식 암호화폐·토큰·코인을 발행하지 않는다"</em>는 경고문까지 내걸어야 할 만큼 투기 세력의 무임승차도 기승을 부렸다. 그럼에도 React를 넘어 SwiftUI·A2UI·에이전트 스킬(<code>npx skills add thesysdev/skills --skill openui</code>)까지 확장하는 속도는 생성형 UI가 '실험'을 넘어 프로덕션 표준으로 진입했음을 보여준다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: AI의 답변이 '문단'이 아니라 '즉석에서 조립되는 앱'이 되는 날
            </h3>
            <p>
              지난 3년간 우리는 LLM의 출력을 항상 '텍스트 스트림'이라는 좁은 파이프에 우겨넣어 왔다.
            </p>
            <p>
              <code>thesysdev/openui</code>가 열어젖힌 다음 무대에서 모델은 더 이상 설명문을 길게 적지 않는다. 토큰이 흐르는 그 4.9초 동안, 웹과 iOS 화면 위에 필요한 표·차트·입력창이 살아 움직이는 네이티브 인터페이스로 즉석에서 피어난다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=thesysdev+openui+generative+ui" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://openui.com" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 openui.com 사이트
              </a>
              <a href="https://github.com/thesysdev/openui" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
