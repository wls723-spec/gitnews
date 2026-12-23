# -*- coding: utf-8 -*-
# Story 5: storytold/effectcraft (Pure Rust Motion Graphics & Compositor)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 5] storytold/effectcraft : PURE RUST COMPOSITOR     -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_effectcraft_dec24.jpg" alt="EffectCraft Pure Rust Motion Graphics Compositor Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="film" style="width:12px;height:12px;fill:#fff;"></i> CREATIVE RUST #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🎬 오늘 ★51 (총 ★10,133 · MIT/Apache-2.0) · v0.26.0</span>
              <span class="platform-tag">Pure Rust 1.95+ / Native &amp; Web Compositor</span>
              <span class="platform-tag">storytold / effectcraft</span>
            </div>

            <h2 class="article-headline">
              "FFmpeg도, 어도비 구독도 필요 없다" : 308개 이펙트·3D 카메라·양방향 Lottie·MCP 에이전트 제어까지 순수 Rust로 깎은 모션 스튜디오 <code>EffectCraft</code>
            </h2>
            <p class="article-snippet">
              모션 그래픽과 VFX 업계에서 수십 년간 독점 지위를 누려온 Adobe After Effects에 맞서, <strong>308개 내장 이펙트</strong>·9종 레이어 스타일·베지어 그래프 에디터·JS 익스프레션(<code>wiggle</code>, <code>loopOut</code>)·3D 조명·자체 Rust VP9/AV1/HEVC/ProRes 인코더까지 바닥부터 순수 Rust로 구축한 <strong><code>storytold/effectcraft</code></strong>가 오늘 <strong>★10,133</strong>을 돌파했습니다. 특히 Git 디프가 가능한 JSON 프로젝트(<code>.ecproj</code>)와 에이전트용 내장 MCP 서버가 여는 '코드·에이전트 기반 모션 디자인'을 조명합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 크리에이티브 클라우드 해지 위약금 앞에서, 순수 러스트 타임라인이 열리다
            </h3>
            <p>
              모션 디자이너와 영상 편집자들에게 Adobe After Effects는 애증의 상징이었다. 키프레임 그래프 에디터와 퍼펫 툴, <code>wiggle()</code> 익스프레션, 3D 카메라 레이어 같은 업계 표준 작업 방식이 수십 년간 그 안에 갇혀 있었기 때문이다. 매달 치솟는 Creative Cloud 구독료와 무거운 구형 C++ 코드베이스, 그리고 바이너리 프로젝트 파일(<code>.aep</code>) 때문에 팀 간 버전 관리나 자동화 스크립팅조차 극도로 까다로웠지만, 마땅한 오픈소스 대안은 존재하지 않았다.
            </p>
            <p>
              바로 그 빈자리를 순수 Rust 1.95+로 정면 돌파하고 있는 ArtCraft 커뮤니티의 프로젝트 <strong><code>storytold/effectcraft</code></strong>(MIT OR Apache-2.0)가 오늘 누적 <strong>10,133스타</strong>를 넘어섰다. macOS·Windows(네이티브 ARM64 MSI 포함)·Linux·FreeBSD는 물론 웹 브라우저 빌드(<code>cargo xtask web</code>)까지 단일 코드베이스로 지원하는 이 앱은, 단순히 "비슷한 UI 흉내"에 그치지 않고 <strong>308개의 내장 이펙트</strong>, <strong>38가지 블렌드 모드</strong>, <strong>양방향 Lottie 내보내기/가져오기</strong>, 그리고 <strong>FFmpeg 없는 순수 Rust 코덱 엔진</strong>을 얹어 실무 워크플로우를 통째로 재현해 냈다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>EffectCraft는 모션 디자이너들이 몸에 익힌 패널(Project, Composition, Timeline, Graph Editor)과 단축키(A, P, S, R, T, U)를 그대로 따르면서도, Git으로 diff할 수 있는 JSON 프로젝트 파일과 에이전트가 직접 키프레임을 조종하는 MCP 브리지를 처음부터 내장했다.</strong>"
              </p>
              <small>— storytold/effectcraft 공식 아키텍처 및 v0.26.0 / v0.27-nightly 개발 노트</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 2026년 코딩 에이전트 시대에 "스크립터블 컴포지터"가 폭발하는가
            </h3>
            <p>
              지금까지 AI 에이전트에게 제품 런칭 영상이나 UI 모션 그래픽을 시키려면 Remotion 같은 React 코드 렌더링에 의존하거나, 검은 상자 같은 동영상 생성 AI의 뭉개진 픽셀을 받아들여야 했다. 디자이너가 타임라인에서 1프레임 단위로 미세 조정할 수도 없고, 반대로 디자이너의 컴포지션 파일을 에이전트가 이해하고 수정할 수도 없었다.
            </p>
            <p>
              <code>EffectCraft</code>가 개발자와 크리에이터 양쪽에서 동시에 주목받는 결정적 이유는 <strong>인간 디자이너의 GUI와 AI 에이전트의 API가 같은 <code>.ecproj</code> JSON 상태 트리를 공유</strong>한다는 점이다. <code>effectcraft-cli mcp</code>를 실행하면 Claude Code나 OpenCode 같은 에이전트가 stdio MCP로 연결되어 타임라인의 레이어 위치, 키프레임 이징, Lottie 내보내기, 헤드리스 MP4 렌더링까지 직접 수행하고, 디자이너는 곧바로 그래프 에디터를 열어 베지어 핸들을 손으로 다듬을 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 308종 Rust 이펙트 파이프라인 · 제로 FFmpeg 코덱 · 제어 채널 &amp; MCP 브리지
            </h3>
            <p>
              최근 <code>v0.26.0</code> 및 12월 23일 나이틀리(<code>distort4.rs</code> 메쉬 노드 최적화 등)까지 초고속으로 진화 중인 <code>EffectCraft</code>의 기술 스택은 세 개의 축으로 구성된다:
            </p>
            <ul>
              <li><strong>1) 표준 모션 디자인 커널 &amp; 308개 이펙트:</strong> 선형·베지어·홀드·Easy Ease(F9) 키프레임과 값/속도 그래프 에디터, 셰이프 트림 패스·리피터, 5종 퍼펫 핀(Position, Advanced, Bend, Starch, Overlap), JavaScript 익스프레션(<code>thisComp.layer(...)</code>, 픽휩), 그리고 레이트레이싱 소프트 섀도우를 지원하는 3D 카메라·조명을 모두 Rust로 구현했다.</li>
              <li><strong>2) 제로 FFmpeg 순수 Rust 인코더 &amp; 양방향 Lottie:</strong> 외부 GPL/LGPL 바이너리인 FFmpeg에 의존하지 않고 <code>craft-libs</code>의 순수 Rust 코덱으로 H.264 MP4, ProRes(Proxy~4444 XQ 알파 포함), HEVC, AV1, WebM(VP9/AV1 + Opus), 32-bit EXR 시퀀스를 직접 인코딩한다. 또한 웹·앱용 <code>.json</code> / <code>.lottie</code> 파일을 플러그인 없이 양방향 변환한다.</li>
              <li><strong>3) 3중 에이전트 제어 (CLI · Control Socket · MCP):</strong> 단발성 CLI(<code>effectcraft-cli set Main '#1' transform/position ...</code>), 실행 중인 GUI 위젯 자동화 ID를 클릭하고 스크린샷을 찍는 TCP 제어 채널(<code>--control 9877</code>, 실행별 토큰 인증), 그리고 <code>.mcp.json</code>과 OpenCode 스킬을 기본 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">EffectCraft 순수 Rust 컴포지터 &amp; 인간-에이전트 협업 아키텍처</span>
                <span class="schematic-badge">Rust 1.95+ · 308 Effects · Zero-FFmpeg Codecs · MCP/CLI</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Human GUI &amp; .ecproj State</div>
                  <div class="schematic-desc">
                    <strong>Desktop(W/M/L) &amp; Web 빌드</strong><br>
                    Graph Editor · Puppet · 3D Camera<br>
                    Git diff 가능한 버전 관리 JSON 포맷
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Agent Control &amp; MCP Bridge</div>
                  <div class="schematic-desc">
                    <strong><code>effectcraft-cli mcp</code> &amp; <code>--control</code></strong><br>
                    속성 트리·키프레임·렌더 명령 제어<br>
                    실행 중 창 UI 브리지 &amp; 헤드리스 분기
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Pure-Rust Render Queue</div>
                  <div class="schematic-desc">
                    <strong>308개 이펙트 &amp; 제로 FFmpeg 인코딩</strong><br>
                    ProRes 4444 XQ · AV1 · HEVC · VP9<br>
                    플러그인 없는 양방향 Lottie 입출력
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layers" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 페이지 &amp; 컴포지터 UI — getartcraft.com/apps/effectcraft</span>
              </div>
              <img src="../assets/images/demo_effectcraft_dec24.png" alt="EffectCraft pure Rust motion graphics compositor UI preview" class="showcase-img">
              <p class="showcase-caption">
                ▲ getartcraft.com/apps/effectcraft 및 공식 저장소에 공개된 EffectCraft 컴포지터 작업 화면. Project, Composition 뷰어, 다층 Timeline, Properties/Effect Controls 패널이 익숙한 도킹 구조로 배치되어 있으며 브라우저와 네이티브 앱에서 동일하게 구동된다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 라이선스 전략: MIT/Apache-2.0 생태계와 FFmpeg 종속 탈출
            </h3>
            <p>
              수많은 오픈소스 영상 툴이 기업 내장이나 상업용 웹 배포에서 발목을 잡히는 지점은 크게 두 가지였다. 첫째는 FFmpeg(GPL/LGPL) 라이선스 컴플라이언스 문제, 둘째는 독점 포맷 호환성이다. <code>EffectCraft</code>는 이 두 문제를 아예 뿌리부터 제거했다.
            </p>
            <ul>
              <li><strong>퍼미시브 라이선스(MIT OR Apache-2.0) + 자체 코덱:</strong> FFmpeg를 완전히 배제하고 순수 Rust 인코더·디코더를 탑재해, 웹(WebAssembly)과 기업용 파이프라인 어디에나 라이선스 오염 걱정 없이 내장할 수 있다.</li>
              <li><strong>크리에이티브 스위트 생태계(ArtCraft):</strong> 사진 편집기 <code>PhotoCraft</code>의 레이어드 컴포지트 파일을 그대로 불러오는 연동 구조까지 구축하며, Adobe Creative Cloud 전체를 오픈소스 Rust 스위트로 대체하려는 장기 비전을 현실화하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 크리에이티브 도구가 비로소 Git과 에이전트의 언어를 말하기 시작했다
            </h3>
            <p>
              디자인 툴이 클라우드 독점 기업의 갇힌 정원으로 남아 있던 시절에는, 영상 한 컷을 수정하려 해도 무거운 GUI를 띄우고 사람이 일일이 마우스를 움직여야만 했다.
            </p>
            <p>
              사람에게는 익숙한 타임라인과 308개의 이펙트를, 에이전트에게는 JSON 프로젝트와 MCP 브리지를 동시에 쥐여 준 <strong><code>EffectCraft</code></strong>는 묻고 있다: 코드가 Git으로 협업하듯, 모션 그래픽 역시 오픈소스와 버전 관리 위에서 진화할 준비가 되었는가?
            </p>

            <div class="project-links">
              <a href="https://getartcraft.com/apps/effectcraft" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> EffectCraft 공식 사이트
              </a>
              <a href="https://www.youtube.com/results?search_query=EffectCraft+open+source+Rust+After+Effects" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/storytold/effectcraft" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
