# -*- coding: utf-8 -*-
# Story 2: zed-industries/gpui

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] zed-industries/gpui                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_gpui.jpg" alt="Zed GPUI GPU-Accelerated Rust UI Framework Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 오늘 ★948 (총 ★4,509) · HN 293점 동시 화제</span>
              <span class="platform-tag">Rust UI / GPU</span>
              <span class="platform-tag">zed-industries / gpui</span>
            </div>

            <h2 class="article-headline">
              "Electron을 만든 사람이 Electron을 끝내러 돌아왔다" — Zed의 120fps Rust GPU 프레임워크 <code>GPUI</code>, 독립 오픈소스 저장소로 전격 분리
            </h2>

            <div class="article-subheadline">
              Metal·DirectX 11·wgpu·WebAssembly를 단일 Rust 코드로 120Hz 직결하는 하이브리드 UI 엔진, AI 에이전트 시대의 Rust 부상과 함께 생태계 전면 개방
            </div>
            <p class="article-snippet">
              Atom과 Electron의 공동 창시자 네이선 소보(Nathan Sobo)가 수년간 Zed 에디터 내부에 품고 다듬어 온 GPU 가속 Rust UI 프레임워크 <strong><code>zed-industries/gpui</code></strong>가 마침내 Zed 모노레포에서 독립해 별도 저장소와 <code>crates.io</code> 크레이트로 출범했습니다. 공개 직후 GitHub Rust·전체 트렌딩에서 하루 <strong>948스타</strong>(누적 <strong>4,509스타</strong>)를 쓸어 담고 Hacker News에서도 <strong>293점</strong>의 열띤 토론을 끌어내며, 차세대 네이티브·웹 통합 UI의 게임 체인저로 부상했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 120fps 게임 엔진처럼 텍스트를 그리는 에디터의 심장, 드디어 세상으로 나오다
            </h3>
            <p>
              2010년대 중반 네이선 소보(Nathan Sobo)가 Atom을 만들며 공동 창안한 Electron은 웹 기술만으로 3대 OS 데스크톱 앱을 찍어내는 기적을 일으켰지만, 동시에 무거운 Chromium 메모리 점유율과 스크롤 지연이라는 지울 수 없는 '성능 천장'을 남겼다. 그가 Zed를 설계하며 던진 질문은 단순했다. <em>"게임 엔진이 120fps로 3D 월드를 그리는데, 왜 코드 에디터는 키 입력 하나를 8.3ms 안에 그려내지 못하는가?"</em>
            </p>
            <p>
              2026년 12월 9일, Zed Industries는 에디터 저장소 안에 묶여 있던 그래픽 심장부 <strong><code>GPUI</code></strong>를 독립 저장소(<code>zed-industries/gpui</code>)와 <code>gpui.rs</code> 공식 포털, 그리고 최신 <code>crates.io</code> 릴리즈로 분리했다. 단순히 Zed 하나만을 위한 내부 부품이 아니라, 차기 협업 앱 <code>Delta</code>와 전 세계 Rust 개발자가 즉시 가져다 쓸 수 있는 범용 Apache-2.0 GPU UI 프레임워크로 공식 선언한 것이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>에이전트가 Rust의 학습 비용을 바꿨다.</strong> 과거엔 에이전트가 borrow checker 오류를 고치는 속도보다 만드는 속도가 더 빨랐지만, 이제는 Rust 코드를 단번에 맞게 짠다. 웹 스택을 고르던 팀들이 이제 <strong>GPUI 기반 네이티브 앱</strong>을 묻고 있다."
              </p>
              <small>— Nathan Sobo, "GPUI Has Its Own Repository" (Zed 공식 블로그, 2026-12-09)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: Virtual DOM 없는 선언형 Rust UI와 '웹 어셈블리'까지 삼킨 이식성
            </h3>
            <p>
              오랫동안 Rust GUI 생태계는 파편화와 잦은 API 격변, 그리고 실전 프로덕션 검증 부족이라는 숙제를 안고 있었다. 반면 <code>GPUI</code>는 이미 수십만 개발자가 매일 수 시간씩 두드리는 Zed 에디터와 차기 제품 <code>Delta</code>에서 매 밀리초 검증을 마친 엔진이다.
            </p>
            <p>
              더 결정적인 돌파구는 브라우저다. <code>Delta</code>의 협업 스레드는 링크 클릭만으로 설치 없이 열려야 했고, Zed 팀은 이를 위해 <code>GPUI</code>를 <strong>WebAssembly</strong>로 포팅했다. 데스크톱에서 Metal과 DirectX 11, wgpu를 두드리던 그 동일한 Rust 뷰 코드가 이제 브라우저 탭 안에서도 GPU 가속 캔버스로 그대로 그려진다. HTML/DOM 트리를 우회하는 순수 네이티브-웹 통합 아키텍처가 현실화된 순간이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Immediate + Retained 하이브리드 렌더링과 <code>cx.notify()</code> 모델
            </h3>
            <p>
              <code>GPUI</code>가 게임 엔진급 반응 속도와 React 수준의 생산성을 동시에 거머쥔 비결은 세 가지 아키텍처 선택에 있다:
            </p>
            <ul>
              <li><strong>하이브리드(Immediate + Retained) 렌더링 파이프라인:</strong> 매 프레임 전체 UI를 처음부터 계산하는 순수 Immediate Mode의 낭비와, 거대한 객체 트리를 Diff하는 Retained Mode의 병목을 절충했다. <code>Entity</code>가 상태를 소유하고, 화면에 표시되는 뷰만 엘리먼트 트리를 즉시 생성해 레이아웃(Flexbox) 계산 후 GPU 셰이더 배치를 쏘아 올린다.</li>
              <li><strong>Virtual DOM 없는 명시적 상태 전파 (<code>cx.notify()</code>):</strong> React의 hooks나 Virtual DOM 비교 연산 없이, 평범한 Rust 구조체(struct) 상태를 바꾼 뒤 <code>cx.notify()</code>를 호출하면 다음 프레임이 곧장 GPU에 제출된다. 레이아웃과 스타일링은 Tailwind CSS 문법을 닮은 유창한 Rust 메서드 체이닝(<code>div().flex().gap_2().bg(...)</code>)으로 작성한다.</li>
              <li><strong>멀티 백엔드 GPU 추상화 &amp; AccessKit 접근성:</strong> macOS <code>Metal</code>, Windows <code>DirectX 11</code>, Linux <code>wgpu</code>/Vulkan, 그리고 웹 <code>WebAssembly</code>(실험적 iOS 포함)까지 플랫폼 네이티브 그래픽 API에 직접 셰이더 데이터를 넘긴다. 동시에 <code>AccessKit</code> 통합과 가상화 리스트, 커스텀 셰이더까지 내장했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">GPUI 120fps 크로스 플랫폼 GPU 렌더링 파이프라인 (Desktop + WebAssembly)</span>
                <span class="schematic-badge">Apache-2.0 · No Virtual DOM · Hybrid Immediate/Retained</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. State &amp; Declarative View</div>
                  <div class="schematic-desc">
                    순수 Rust Struct 상태 갱신 → <code>cx.notify()</code><br>
                    Tailwind 스타일 체이닝 + Flexbox 레이아웃<br>
                    Virtual DOM Diff 없는 <strong>Zero-Overhead 트리</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Hybrid Scene &amp; Shaders</div>
                  <div class="schematic-desc">
                    게임 엔진식 <strong>Batch Quad / Text / Path 셰이더</strong><br>
                    실시간 텍스트 셰이핑·가상화 스크롤·AccessKit<br>
                    호스트-의존성 패치(<code>calloop</code> 등) 명시적 관리
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Native &amp; Wasm Backends</div>
                  <div class="schematic-desc">
                    macOS <strong>Metal</strong> · Windows <strong>DirectX 11</strong><br>
                    Linux <strong>wgpu / Vulkan</strong> · Browser <strong>WebAssembly</strong><br>
                    Zed &amp; Delta 프로덕션 <strong>120Hz 프레임 보장</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="cpu" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 및 프레임워크 아키텍처 실화면 — GPUI (gpui.rs)</span>
              </div>
              <img src="../assets/images/demo_gpui.png" alt="GPUI Official Framework Website gpui.rs" class="showcase-img">
              <p class="showcase-caption">
                ▲ 독립 저장소 출범과 함께 공개된 GPUI 공식 포털(gpui.rs) 실화면. Metal·DX11·wgpu·WebAssembly 기반 120fps GPU 렌더링 아키텍처와 Zed·Delta 프로덕션 레퍼런스를 제공하고 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: 에이전트 코딩이 연 Rust GUI 전성시대
            </h3>
            <p>
              Zed가 <code>GPUI</code>를 Apache-2.0 독립 저장소로 떼어낸 결정은 단순한 코드 정리 이상의 전략적 함의를 지닌다:
            </p>
            <ul>
              <li><strong>AI 코딩 에이전트 × Rust 시너지:</strong> 과거 웹 개발자들이 Electron을 고른 이유는 'JavaScript가 쉬워서'였다. 그러나 최신 코딩 에이전트들이 Rust의 소유권 모델과 컴파일러 에러를 자율적으로 해결하기 시작하면서, "에이전트가 짜주니까 가장 빠르고 안전한 Rust + GPUI를 쓰자"는 새로운 기술 선택 방정식이 성립하고 있다.</li>
              <li><strong>Pre-1.0 실용주의와 커뮤니티 확장:</strong> <code>GPUI</code>는 아직 pre-1.0 단계로 Zed·Delta와 함께 API가 빠르게 진화하며 MSRV를 고정하지 않는다. 그럼에도 이미 커뮤니티에서는 <code>longbridge/gpui-kit</code>이나 GPUI 기반 네이티브 메신저(<code>zalux-r</code>) 같은 컴포넌트·앱 생태계가 폭발 중이며, Apache-2.0 라이선스는 상용 데스크톱·웹 앱 기업들의 채택 장벽을 완전히 제거한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 크롬 탭 하나 띄울 메모리로, 네이티브 우주 하나를 그리는 시대
            </h3>
            <p>
              Electron의 창시자가 10년 만에 직접 내놓은 해답은 "브라우저를 더 잘 포장하는 법"이 아니라 "애플리케이션을 처음부터 GPU 셰이더 위에 세우는 법"이었다.
            </p>
            <p>
              <strong><code>zed-industries/gpui</code></strong>의 독립은 Rust가 서버·시스템 영역을 넘어 <strong>데스크톱과 브라우저 UI의 주류 엔진</strong>으로 진입하는 분수령이다. 이제 에이전트와 함께 코드를 쓰는 개발자에게 "웹의 유연함"과 "네이티브 120fps의 쾌감"은 더 이상 양자택일의 문제가 아니다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Zed+GPUI+Rust+UI+framework" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://gpui.rs/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (gpui.rs)
              </a>
              <a href="https://github.com/zed-industries/gpui" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
