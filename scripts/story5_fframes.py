# -*- coding: utf-8 -*-
# Story 5: dmtrKovalenko/fframes (Programmatic Video Rendering Framework in Rust)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] dmtrKovalenko/fframes                             -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_fframes.jpg" alt="FFrames Rust Programmatic Video Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="film" style="width:12px;height:12px;fill:#fff;"></i> STORY #5 · VIDEO &amp; RUST</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 Rust 트렌딩 1위 · 오늘 ★552(총 ★5,174) · Remotion 대비 30배+ 빠른 Rust+SVG+GPU 영상 엔진</span>
              <span class="platform-tag">GitHub Rust Trending</span>
              <span class="platform-tag">dmtrKovalenko / fframes</span>
            </div>

            <h2 class="article-headline">
              "헤드리스 크롬에서 웹페이지를 녹화하던 시대는 끝났다" — Remotion보다 30배 빠른 Rust·SVG 비디오 엔진 <code>fframes</code>
            </h2>

            <div class="article-subheadline">
              매 프레임을 <code>svgr!</code> 매크로 SVG 트리와 비트 그리드 타임라인으로 기술하고, Skia GPU 래스터라이저와 병렬 인코더로 직송하는 MIT 오픈소스 '비디오 바이브 코딩' 프레임워크 (v1.4.2)
            </div>
            <p class="article-snippet">
              AI 코딩 에이전트에게 홍보 영상이나 데이터 모션 그래픽을 짜달라고 시킬 때 가장 큰 걸림돌은 렌더링 속도였습니다. React와 헤드리스 Chromium으로 매 프레임 스크린샷을 찍는 기존 방식은 에이전트가 10초짜리 영상을 고쳐 미리 보기만 해도 수분을 잡아먹었기 때문입니다. 오늘 GitHub Rust 트렌딩 1위(하루 <strong>★552</strong>, 총 <strong>★5,174</strong>)를 휩쓴 <strong><code>dmtrKovalenko/fframes</code></strong>는 브라우저를 통째로 걷어내고 순수 Rust <code>svgr!</code> 매크로와 Skia GPU 셰이더 파이프라인을 결합해 <strong>Remotion 대비 30배 이상</strong> 빠른 속도를 구현했습니다. 공식 에이전트 스킬(<code>npx skills add https://fframes.studio</code>)과 비트 그리드 동기화까지 갖춰 '영상 바이브 코딩'의 표준 엔진으로 급부상하고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 10만 개 SVG 오브젝트가 춤추는 영상을 브라우저 없이 밀리초 단위로 굽다
            </h3>
            <p>
              개발자 <strong>Dmytro Kovalenko</strong>가 만든 <code>fframes</code>의 공식 웹사이트(<code>fframes.studio</code>) 첫 문장은 단호하다. <em>"웹페이지에서 브라우저로 영상이 구워지길 기다리며 몇 시간씩 낭비하지 마라."</em>
            </p>
            <p>
              기존 프로그래매틱 비디오 도구(Remotion 등)는 웹 개발자에게 익숙한 React/CSS 문법을 쓸 수 있는 대신, 실제 렌더링 단계에서 보이지 않는 Chromium 브라우저 탭 수십 개를 띄워 DOM 레이아웃을 계산하고 PNG를 캡처해 FFmpeg로 넘기는 무거운 우회로를 택했다. AI 에이전트가 코드를 수정하고 시각 결과를 확인하며 반복(Iterate)해야 하는 '에이전트 시대'에는 이 느린 피드백 루프가 치명적 약점이 됐다. 오늘 Rust 트렌딩 정상을 찍고 최신 <strong>v1.4.2</strong>(전 구간 단일 패스 비트레이트 제어 <code>segment_frames</code> 및 <code>override_fps</code> 지원)까지 밀어 올린 <strong><code>dmtrKovalenko/fframes</code></strong>는 정반대의 1차 원리 해법을 제시한다.
            </p>

            <div class="editorial-quote">
              <p>
                "코드로 영상을 짤 때 수천 줄을 인간이 직접 쓰지 않을 것이라면 목표는 명확하다. <strong>AI 에이전트를 위한 압도적 반복 속도, 인간을 위한 즉각적 실시간 프리뷰, 그리고 Remotion 대비 30배를 넘는 업계 최고속 렌더링</strong>이다."
              </p>
              <small>— dmtrKovalenko/fframes 공식 문서 &amp; v1.4.2 (MIT · Rust + SVG + Skia GPU)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '비디오 바이브 코딩'은 브라우저가 아니라 Rust+SVG로 수렴하는가
            </h3>
            <p>
              <code>fframes</code>가 단순한 고성능 Rust 라이브러리를 넘어 오늘 하루에만 552개의 스타를 끌어모은 결정적 계기는 <strong>에이전트 워크플로우와의 완벽한 결합</strong>이다. 사용자는 <code>npx skills add https://fframes.studio</code> 한 줄로 Claude Code·Codex 같은 코딩 에이전트에 <code>fframes</code> 공식 스킬을 꽂은 뒤 자연어로 모션 그래픽·제품 데모·데이터 스토리텔링 영상을 주문할 수 있다.
            </p>
            <p>
              게다가 <code>fframes</code>는 단순 사각형 애니메이션 수준에 머물지 않는다. 저장소 내 예제들을 보면 128초짜리 런칭 필름을 음악 비트 그리드에 칼같이 동기화(<code>fframes-intro</code>)하는가 하면, <strong>SkSL 셰이더와 Shadertoy 레이마처(Raymarcher)</strong>를 SVG 클리핑 마스크 안에 합성하고, 3D 로보틱 암, NEON SIMD YUV420 색공간 가속, 실시간 오디오 스펙트럼 시각화까지 Rust 타입 안전성 아래 구현한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>svgr!</code> 선언형 SVG × <code>Skia GPU</code> 직송 × 병렬 세그먼트 인코딩
            </h3>
            <p>
              <code>fframes</code>가 웹 기반 비디오 렌더러들을 압도하는 3단계 아키텍처는 다음과 같다:
            </p>
            <ul>
              <li><strong><code>svgr!</code> 매크로 &amp; 선언형 타임라인:</strong> Rust의 <code>render_frame</code> 함수 안에서 JSX처럼 직관적인 <code>fframes::svgr!(&lt;svg ...&gt;)</code> 매크로로 각 프레임의 벡터 트리를 반환한다. <code>fframes::timeline!</code> 매크로와 이징(Easing) 함수를 조합하면 시간·프레임 인덱스·오디오 비트에 맞춘 변환(Transform)이 컴파일 타임에 검증된다.</li>
              <li><strong>지오메트리 캐싱 &amp; Skia GPU 직접 인계:</strong> HTML DOM 트리나 브라우저 레이아웃 엔진 없이 Rust가 SVG 지오메트리를 캐싱하고 Skia/SkSL 셰이더로 래스터라이징한다. 특히 GPU 메모리에 그려진 프레임을 CPU 왕복 복사 없이 인코더로 바로 넘기는 경로와 ARM NEON YUV420 변환 최적화가 병목을 지워버린다.</li>
              <li><strong>병렬 세그먼트 vs 단일 패스 레이트 컨트롤:</strong> 기본 모드에서는 영상을 짧은 세그먼트 단위로 쪼개 모든 CPU/GPU 코어에서 동시 인코딩하며, <code>v1.4.2</code>에서 추가된 <code>EncoderOptions::segment_frames</code>를 전체 프레임 수로 설정하면 x264의 <code>maxrate</code>·<code>bufsize</code>가 파일 전체에 정밀 적용되는 단일 패스 마스터링도 선택할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">fframes 무(無)브라우저 Rust+SVG+GPU 비디오 렌더링 파이프라인</span>
                <span class="schematic-badge">30×+ Faster than Remotion · Skia GPU · MIT Open Source</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent Skill &amp; <code>svgr!</code></div>
                  <div class="schematic-desc">
                    <code>npx skills add fframes.studio</code><br>
                    Rust <code>svgr!</code> 매크로로 SVG·SkSL 기술<br>
                    <code>timeline!</code> 비트 그리드 &amp; 오디오 동기화
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Skia GPU &amp; NEON</div>
                  <div class="schematic-desc">
                    Chromium DOM 레이아웃 <strong>완전 제거</strong><br>
                    지오메트리 캐시 + Shadertoy 레이마칭<br>
                    GPU 프레임 직접 인계 &amp; NEON YUV420
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Parallel MP4 Export</div>
                  <div class="schematic-desc">
                    멀티코어 세그먼트 병렬 인코딩(30×↑)<br>
                    v1.4.2 <code>segment_frames</code> 정밀 비트레이트<br>
                    실시간 프리뷰로 <strong>초고속 AI 반복 루프</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 스튜디오 실화면 — fframes.studio 에이전트 스킬 연동 &amp; 코드 기반 비디오 데모</span>
              </div>
              <img src="../assets/images/demo_fframes.png" alt="FFrames Official Studio Website and Programmatic Video Framework" class="showcase-img">
              <p class="showcase-caption">
                ▲ fframes 공식 사이트(fframes.studio). <code>npx skills add https://fframes.studio</code> 명령으로 코딩 에이전트에 스킬을 주입하거나 <code>cargo fframes new</code>로 즉시 프로젝트를 생성해 Rust + SVG + GPU 기반의 초고속 모션 그래픽을 렌더링할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: SaaS 영상 렌더 팜에서 로컬 GPU 직렬화로
            </h3>
            <p>
              그동안 코드 기반 영상 자동화 시장은 무거운 Chromium 클러스터를 클라우드에 띄워 분당 과금하는 렌더 팜 SaaS(AWS Lambda 분산 렌더링 등)가 핵심 비즈니스 모델이었다. 하지만 렌더링 속도가 30배 이상 빨라져 개발자 노트북이나 단일 GPU 서버에서 몇 초 만에 MP4가 떨어지기 시작하면 상황은 달라진다.
            </p>
            <ul>
              <li><strong>React/CSS 생태계 vs Rust 타입 안전성 트레이드오프:</strong> 물론 웹 프론트엔드 개발자에게는 CSS Flexbox/Grid와 npm 패키지 생태계를 그대로 끌어다 쓰는 Remotion이 여전히 진입 장벽이 낮다. <code>fframes</code> 역시 Rust 컴파일 환경과 <code>svgr!</code> 문법을 요구한다는 문턱이 존재하지만, <strong>코드 작성의 90%를 AI 에이전트가 대신하는 '바이브 코딩' 시대</strong>에는 인간이 Rust 문법을 외울 필요 없이 결과물의 렌더링 속도와 그래픽 품질(SkSL 셰이더)이 곧 경쟁력이 된다.</li>
              <li><strong>MIT 라이선스의 개방성:</strong> Remotion 등 상용 라이선스 제약이 걸린 대안들과 달리 <code>fframes</code>는 순수 <strong>MIT 라이선스</strong>를 채택해 기업 내 자동화 영상 파이프라인이나 상용 SaaS 백엔드에 로열티 부담 없이 내장할 수 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 에이전트가 코드를 짤 때, 인간은 100배 빠른 캔버스만 쥐여주면 된다
            </h3>
            <p>
              인간이 마우스로 타임라인을 1프레임씩 끌던 시대를 거쳐, 이제 코딩 에이전트가 수백 줄의 모션 그래픽 코드를 수초 만에 작성하는 시대가 열렸다.
            </p>
            <p>
              에이전트의 사고 속도를 따라가지 못해 브라우저 스크린샷 루프 속에서 헐떡이던 기존 영상 도구들을 뒤로하고, <code>fframes</code>는 <strong>"AI가 코드를 쓰니, 엔진은 사람 편한 JS가 아니라 GPU와 기계가 가장 좋아하는 Rust+SVG로 간다"</strong>는 차세대 미디어 툴체인의 정석 공식을 증명해 보이고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=fframes+Rust+video+rendering+framework+Remotion" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://fframes.studio/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 FFrames 스튜디오
              </a>
              <a href="https://github.com/dmtrKovalenko/fframes" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
