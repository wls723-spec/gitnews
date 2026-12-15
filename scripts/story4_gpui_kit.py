# -*- coding: utf-8 -*-
# Story 4: longbridge/gpui-kit (GPUI Kit v1.0.0 First Stable Release)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] longbridge/gpui-kit                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_gpui_kit.jpg" alt="GPUI Kit v1.0.0 Rust Desktop UI Framework Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="layers" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★490 (총 ★22,974 · 포크 1,443) · Apache-2.0 · v1.0.0</span>
              <span class="platform-tag">Rust UI Framework</span>
              <span class="platform-tag">longbridge / gpui-kit</span>
            </div>

            <h2>Zed의 GPUI 엔진이 범용 데스크톱 표준으로 폭발하다 : <code>GPUI Kit</code> <code>v1.0.0</code> 정식 출격</h2>

            <div class="article-subheadline">
              스냅샷 의존을 끊고 공식 <code>GPUI 0.3.0</code> 위에 세운 75종 이상 컴포넌트·120FPS GPU 렌더링·WASM 웹 빌드·<code>AccessKit</code> 접근성·<code>gpui-shell</code> JS 확장 런타임
            </div>
            <p class="article-snippet">
              "Rust로 예쁜 데스크톱 앱을 만들려면 UI 컴포넌트부터 바닥부터 다 짜야 한다"는 오랜 변명이 공식 종언을 고했습니다. 누적 <strong>22,974스타</strong>(오늘 <strong>+490스타</strong>)를 기록한 <strong><code>longbridge/gpui-kit</code></strong>이 마침내 첫 번째 시맨틱 버전 <strong><code>v1.0.0</code></strong> 정식 릴리스를 발표했습니다. 75개 이상의 프로덕션급 UI 컴포넌트, 20만 줄 코드 에디터(Tree-sitter+LSP), 수십만 행 가상화 데이터 테이블, WebAssembly 웹 빌드, 그리고 <code>gpui-shell</code> JavaScript 플러그인 호스팅까지 단일 크레이트로 통합하며 오늘 Rust 생태계 최대의 화제로 떠올랐습니다.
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
              <i data-lucide="flame"></i> 1. 리드: Zed의 심장을 떼어내 누구나 쓸 수 있는 '데스크톱 shadcn'으로 빚다
            </h3>
            <p>
              Rust가 시스템 프로그래밍과 CLI 도구를 평정한 지는 오래지만, 유독 GUI 데스크톱 영역에서는 오랫동안 춘추전국시대가 이어졌다. <code>egui</code>는 게임 디버거 같은 즉시 모드(Immediate Mode) 미학에 머물렀고, <code>Tauri</code>는 결국 웹뷰(DOM)를 품어야 했다. Zed 에디터가 GPU 가속 기반 <code>GPUI</code>를 공개했을 때 전 세계 Rust 개발자들이 환호했지만, 막상 빈 캔버스 위에서 드롭다운·도킹 탭·가상 테이블·접근성 트리를 처음부터 구현하려니 엄두가 나지 않았다.
            </p>
            <p>
              금융 트레이딩 데스크톱 앱(Longbridge Pro)을 실제 상용 서비스로 굴리며 축적한 컴포넌트를 통째로 오픈소스로 풀어낸 <strong><code>longbridge/gpui-kit</code></strong>이 어제(12월 14일) <strong><code>v1.0.0</code></strong>을 선언하며 그 갈증을 완전히 해소했다. 불안정한 프리릴리스 스냅샷(<code>gpui-pre</code>)을 벗어던지고 공식 독립 크레이트 <code>GPUI 0.3.0</code>으로 백엔드를 정식 안착시키면서, 앞으로 API 호환성을 깨지 않는 시맨틱 버저닝을 약속한 것이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>동작(Behavior)은 기반 레이어에 속하고, 표현(Presentation)은 애플리케이션에 속한다.</strong> <code>gpui-base</code>의 상태·접근성 인프라와 <code>gpui-component</code>의 완성형 UI를 분리해, <strong>완제품 앱부터 독자적 디자인 시스템까지 한 번에 세울 수 있게 했다.</strong>"
              </p>
              <small>— GPUI Kit v1.0.0 아키텍처 선언 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 <code>v1.0.0</code> 릴리스 직후 Rust GUI 프로젝트들이 줄줄이 갈아타는가
            </h3>
            <p>
              바로 위 기사에서 다룬 <code>Rusty Teams</code>처럼 GPUI 기반 네이티브 데스크톱 앱이 속속 등장하는 가운데, <code>gpui-kit v1.0.0</code>은 이제 막 시작하려는 팀들이 1년 치 보일러플레이트를 건너뛰고 곧장 제품 개발로 돌입할 수 있게 만드는 '완성형 스타터 팩'이다.
            </p>
            <p>
              실제 스펙을 보면 웬만한 웹 프레임워크를 압도한다. 75개 이상의 폼·네비게이션·오버레이·차트·독 레이아웃 컴포넌트는 기본이고, 20만 줄 소스 파일을 버벅임 없이 여는 Tree-sitter·LSP 내장 코드 에디터, 수십만 행 가상 스크롤 테이블, 그리고 <code>wasm32-unknown-unknown</code> 타깃 컴파일을 통해 <strong>동일한 Rust 데스크톱 UI 쇼케이스를 웹 브라우저에서도 WebAssembly로 그대로 실행</strong>할 수 있다. 특히 <code>v1.0.0</code>에 새로 추가된 <code>gpui_kit::driver</code>는 소켓이나 스크립트로 실제 앱 윈도우를 헤드리스 구동하며 포인터·키보드·AccessKit 접근성 트리까지 자동 테스트할 수 있게 해준다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 3단 레이어 분리와 <code>gpui-shell</code>의 역발상 확장성
            </h3>
            <p>
              웹(Electron/React) 진영이 Rust 앱에 대해 늘 제기하던 반론은 "컴파일된 네이티브 바이너리는 배포 후 플러그인이나 동적 UI 확장이 어렵지 않느냐"는 것이었다. <code>gpui-kit</code>은 3계층 모듈화로 이 질문에 정면으로 답한다:
            </p>
            <ul>
              <li><strong><code>gpui-base</code> (Headless Behavior &amp; AccessKit):</strong> <code>shadcn</code>이나 Radix UI가 웹에서 했던 것처럼, 시각적 스타일을 뺀 순수 상태 머신·포커스 관리·<code>AccessKit</code> 스크린리더 역할/속성·키보드 내비게이션 인프라만 따로 떼어내 재사용할 수 있다.</li>
              <li><strong><code>gpui-component</code> (Styled 120fps Desktop System):</strong> macOS와 Windows 네이티브 감성을 따르는 75종 이상의 테마 지원 컴포넌트와 리사이즈 가능한 도킹 패널, 네이티브 Markdown/HTML 렌더러, 구문 강조, 내장 차트를 제공한다.</li>
              <li><strong><code>gpui-shell</code> (Capability-Gated JS Extension Runtime):</strong> 배포가 끝난 Rust 호스트 앱을 포크하거나 재컴파일하지 않고도 JavaScript 스크립트로 새 패널과 비즈니스 로직을 얹을 수 있다. 이때 모든 시스템 권한은 호스트가 하나씩 명시적으로 부여하는 샌드박스 모델을 따른다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">GPUI Kit v1.0.0 3단 레이어 아키텍처 &amp; 크로스 타깃 파이프라인</span>
                <span class="schematic-badge">GPUI 0.3.0 · 75+ Components · AccessKit · WASM · gpui-shell</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Foundation: gpui-base</div>
                  <div class="schematic-desc">
                    <strong>무스타일 인터랙션 코어</strong><br>
                    상태·포커스·가상화 엔진<br>
                    AccessKit 내장 &amp; <code>gpui_kit::driver</code> E2E
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. UI &amp; Shell Layer</div>
                  <div class="schematic-desc">
                    <strong><code>gpui-component</code> + <code>gpui-shell</code></strong><br>
                    75+ 위젯 · 도킹 · 20만 줄 코드 에디터<br>
                    권한 격리 JS 플러그인 동적 호스팅
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. GPU &amp; WASM Targets</div>
                  <div class="schematic-desc">
                    <strong>단일 Rust 코드 → 멀티 타깃</strong><br>
                    macOS · Windows · Linux 120FPS<br>
                    <code>wasm32-unknown-unknown</code> 웹 동시 구동
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout-dashboard" class="showcase-icon"></i>
                <span class="showcase-title">공식 프레임워크 사이트 &amp; 컴포넌트 쇼케이스 — gpui-kit.com</span>
              </div>
              <img src="../assets/images/demo_gpui_kit.png" alt="GPUI Kit v1.0.0 Official Website and Component Documentation" class="showcase-img">
              <p class="showcase-caption">
                ▲ GPUI Kit 공식 웹사이트(gpui-kit.com) 화면. 75개 이상의 Rust 네이티브 UI 컴포넌트, 가상화 데이터 테이블, 도킹 레이아웃, WebAssembly 웹 데모 및 v1.0.0 프레임워크 아키텍처를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 상용 금융 앱이 증명한 실전성과 라이선스 개방성
            </h3>
            <p>
              수많은 오픈소스 UI 라이브러리가 취미 프로젝트로 시작해 유지보수 중단으로 사라지곤 한다. 반면 <code>longbridge/gpui-kit</code>은 실제 상용 데스크톱 트레이딩 플랫폼(Longbridge Pro)의 첫날부터 프로덕션으로 쓰이며 매일 실전 버그(오늘자 커밋 #4824 다이얼로그 팝업 레이어, #4823 IME 조합 커밋 수정 등)가 실시간으로 고쳐지는 드문 사례다.
            </p>
            <ul>
              <li><strong>AI 에이전트 친화적 레시피와 테스트 드라이버:</strong> 저장소에 <code>examples/ai_recipes</code>와 헤드리스 통합 테스트 드라이버(<code>gpui_kit::driver</code>)를 공식 포함해, Claude Code나 Codex 같은 코딩 에이전트가 Rust 데스크톱 UI를 짠 뒤 스스로 검증 커맨드를 돌려 합격 여부를 판정할 수 있도록 설계했다.</li>
              <li><strong>Apache-2.0 생태계 확장 효과:</strong> 관대한 라이선스와 단일 크레이트(<code>gpui-kit</code>) 재수출(Re-export) 구조 덕분에 버전 충돌 지옥 없이 기업 사내 툴, AI 워크벤치, 차세대 데스크톱 앱들이 대거 Rust 네이티브 진영으로 유입되고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: Electron을 욕하던 시대는 끝났다, 이제는 120FPS로 갈아탈 도구까지 완비됐다
            </h3>
            <p>
              오랫동안 개발자들은 "Rust GUI가 좋다는 건 알지만, 달력 피커 하나·가상 테이블 하나 직접 짜느니 그냥 Electron 쓰겠다"며 타협해 왔다. <code>gpui-kit v1.0.0</code>은 바로 그 마지막 핑계를 지워버렸다.
            </p>
            <p>
              오늘 <code>Rusty Teams</code>가 메신저 시장에서 보여준 속도 혁명과 <code>gpui-kit v1.0.0</code>이 열어젖힌 컴포넌트 표준화가 맞물리면서, 2027년 데스크톱 소프트웨어 시장은 다시 한번 '네이티브의 역습'을 목격하게 될 것이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=gpui-kit+Rust+GPUI+desktop+framework" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://gpui-kit.com/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 문서 &amp; 쇼케이스 (gpui-kit.com)
              </a>
              <a href="https://github.com/longbridge/gpui-kit" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
