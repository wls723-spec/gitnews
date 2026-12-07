# -*- coding: utf-8 -*-
# Story 5: storytold/photocraft

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 5] storytold/photocraft                             -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_photocraft.jpg" alt="PhotoCraft Pure Rust Clean-Room Photoshop Editorial Illustration" class="article-thumb-img">
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 Rust 트렌딩 · 오늘 ★207 (총 ★83,540) · MIT / Apache-2.0</span>
              <span class="platform-tag">GitHub Trending (Rust)</span>
              <span class="platform-tag">storytold / photocraft</span>
            </div>

            <h2 class="article-headline">
              &quot;어도비 포토샵을 순수 Rust 클린룸으로 바닥부터 재건축하다&quot; — GPU 컴포지터와 MCP 제어까지 품은 <code>PhotoCraft</code>
            </h2>
            <p class="article-snippet">
              월 구독료와 무거운 Electron 래퍼를 거부하고 순수 <strong>100% Rust + <code>wgpu</code></strong>로 포토샵급 레이어·마스크·보정·벡터·타이포그래피를 구현한 <strong><code>storytold/photocraft</code></strong>(총 ★83,540 · MIT/Apache-2.0)가 Rust 트렌딩에 올랐습니다. 309개 <code>psd-tools</code> 테스트 중 <strong>307개</strong>의 PSD 렌더링을 그대로 재현하고, 모든 편집 명령을 CLI·JSON·MCP 서버로 AI 에이전트에게까지 개방합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 35년 된 크리에이티브 독점 성벽을 정면으로 두드리는 순수 Rust 망치
            </h3>
            <p>
              수십 년간 크리에이티브 소프트웨어 시장에는 두 가지 통념이 있었다. 하나는 "PSD 포맷의 방대한 레이어·블렌딩·이펙트·벡터 사양을 완전히 호환하는 무료 오픈소스 대체재는 불가능하다"는 것이고, 다른 하나는 "데스크톱 그래픽 툴은 어도비의 월 구독료와 클라우드 계정을 벗어나기 어렵다"는 것이었다. 기존 오픈소스 이미지 편집기들이 훌륭함에도 불구하고 현업 디자이너의 복잡한 `.psd` 파일을 열면 레이어 스타일과 조정 레이어, 텍스트 박스가 뭉개지기 일쑤였다.
            </p>
            <p>
              오늘 Rust 트렌딩을 달군 ArtCraft의 <strong><code>storytold/photocraft</code></strong>(오늘 ★207 · 총 ★83,540 · MIT OR Apache-2.0)는 <strong>"어도비 포토샵의 오픈소스 클린룸 재구현(Clean-room reimplementation)"</strong>을 정면으로 선언한다. C/C++ 레거시나 Electron 웹뷰 없이 100% Rust로 작성되었으며, macOS·Windows·Linux·FreeBSD는 물론 웹(WebGPU)까지 겨냥한다. 더 놀라운 것은 친숙한 단축키(`⌘J`, `⇧⌘D`)와 UI 배치를 유지하면서도, 코퍼스 내 <strong>309개 PSD 테스트 파일 중 307개</strong>의 렌더링 결과를 재저장 후에도 픽셀 단위로 유지하고 <strong>116개 셰이프 레이어 전체(116/116)</strong>를 포토샵과 동일하게 그려낸다는 점이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>100% Rust로 바닥부터 다시 만든 Adobe Photoshop의 오픈소스 클린룸 재구현.</strong> Electron도 웹뷰도 기다림도 없다. 모든 동작이 하나의 커맨드로 설계되어 있어 UI, CLI, JSON 제어 채널, 혹은 <strong>MCP 서버를 통해 AI 에이전트가 동일한 엔진을 직접 구동</strong>할 수 있다."
              </p>
              <small>— storytold / photocraft 공식 README &amp; ArtCraft 아키텍처 (MIT OR Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '클린룸 포토샵'이 2026년 에이전트 시대와 만나 폭발했는가
            </h3>
            <p>
              단순히 "공짜 포토샵"이었다면 8만 3천 개가 넘는 스타가 이렇게 빠르게 모이지 않았을 것이다. PhotoCraft가 2026년 개발자들과 디자이너들을 동시에 사로잡은 비밀은 <strong>네이티브 GPU 속도</strong>와 <strong>에이전트 네이티브(Agent-ready) 커맨드 아키텍처</strong>의 결합에 있다.
            </p>
            <p>
              기존 이미지 편집 툴을 AI 에이전트가 다루려면 화면을 캡처하고 마우스를 흉내 내는 불안정한 GUI 자동화에 의존해야 했다. 반면 PhotoCraft는 내부의 모든 캔버스 조작—조정 레이어 16종(Curves·Levels·Vibrance·LUT `.cube`/`.3dl` 등), 레이어 스타일(Drop Shadow·Bevel &amp; Emboss·Stroke·`Patt` 패턴), 온캔버스 타이포그래피, 베지어 벡터 결합, 스마트 오브젝트 필터—을 <strong>원자적 커맨드(Command)</strong>로 정의해 두었다. README에 실린 호쿠사이의 〈가나가와 해변의 높은 파도 아래〉나 모네·반 고흐·안셀 애덤스 편집 화면들 자체가 이 오프스크린 JSON 제어 채널을 통해 실제 앱이 렌더링한 산출물이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: `wgpu` GPU 컴포지터, CoW 타일 메모리 &amp; 커맨드 기반 MCP 제어
            </h3>
            <p>
              PhotoCraft가 대용량 고해상도 캔버스에서도 실시간 미리보기와 무손실 이력을 유지하는 엔지니어링의 핵심은 3단으로 나뉜다:
            </p>
            <ul>
              <li><strong>`wgpu` + Copy-on-Write(CoW) 타일 엔진:</strong> Metal(macOS), Vulkan(Linux/Windows), DX12(Windows), WebGPU를 아우르는 `wgpu` GPU 컴포지터 위에서 이미지를 타일 단위로 관리한다. 브러시 한 획을 긋거나 복제해도 변경된 타일만 쓰기 시 복사(CoW)되므로 전체 History와 히스토리 브러시를 적은 메모리로 유지하며, 3.6MP 이미지에 반경 180 가우시안 블러를 멀티스레드 러닝썸(Running-sum) 박스 패스로 1초 미만 만에 실시간 프리뷰한다.</li>
              <li><strong>정밀 PSD 호환 파이프라인 &amp; 로컬 스마트 선택:</strong> 조정 레이어 16종, 레이어 스타일, 편집 가능한 텍스트 레이어, 벡터 패스(불리언 연산 포함)를 PSD 바이너리 구조와 양방향 라운드트립한다. 또한 피사체 선택(Select Subject)과 오브젝트 선택도 클라우드 계정이나 원격 전송 없이 로컬 머신에서 바로 돌아간다.</li>
              <li><strong>UI · CLI · JSON · MCP 4중 제어 채널:</strong> 사람이 마우스로 조작하는 UI와 에이전트가 호출하는 CLI/JSON/MCP 서버가 완전히 동일한 커맨드 버스를 공유해, 에이전트가 직접 레이어를 쌓고 커브를 조정한 뒤 PSD나 JPG/PNG로 내보내는 비파괴 워크플로우가 가능하다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">PhotoCraft 100% Rust 클린룸 그래픽 엔진 &amp; 4중 제어 아키텍처</span>
                <span class="schematic-badge">wgpu (Metal·Vulkan·DX12) · 307/309 PSD Parity · MCP Native</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Unified Command Bus</div>
                  <div class="schematic-desc">
                    데스크톱 GUI + CLI + <strong>JSON 제어 채널</strong><br>
                    AI 에이전트 직접 구동용 <strong>MCP 서버</strong> 내장<br>
                    모든 조작의 100% History 스텝·실행 취소
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. wgpu &amp; CoW Tile Engine</div>
                  <div class="schematic-desc">
                    <strong>Copy-on-Write 타일</strong>로 무손실 메모리 절약<br>
                    Metal·Vulkan·DX12·WebGPU 네이티브 가속<br>
                    16종 조정 레이어·실시간 필터(&lt;1s) 처리
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Clean-Room PSD &amp; Vector</div>
                  <div class="schematic-desc">
                    <code>psd-tools</code> <strong>307/309 파일</strong> 픽셀 동등성<br>
                    셰이프 레이어 <strong>116/116</strong>·타이포·레이어 스타일<br>
                    로컬 AI 선택(No Cloud · MIT/Apache-2.0)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">네이티브 앱 실화면 — PhotoCraft에서 호쿠사이 〈가나가와 해변의 높은 파도 아래〉 PSD 레이어·Curves·Vibrance 실시간 편집</span>
              </div>
              <img src="../assets/images/demo_photocraft.png" alt="PhotoCraft Native Rust App Editing The Great Wave with Curves and Layers" class="showcase-img">
              <p class="showcase-caption">
                ▲ storytold/photocraft 공식 앱 실화면. 좌측 툴바와 상단 옵션 바, 우측 RGB 히스토그램 Curves 에디터, 그리고 하단 Layers 패널의 Curves·Vibrance 조정 레이어, Type 레이어, Drop Shadow 이펙트까지 현업 포토샵 사용자에게 즉각 익숙한 네이티브 인터페이스로 구동되는 모습을 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 클린룸 역공학의 정통성과 구독 경제의 균열
            </h3>
            <p>
              PhotoCraft의 행보는 기술적 성취를 넘어 소프트웨어 저작권과 산업 권력 구조에서 중요한 이정표를 세운다:
            </p>
            <ul>
              <li><strong>클린룸 재구현(Clean-Room Reimplementation)의 법적 정당성:</strong> <em>Sega v. Accolade</em>와 <em>Sony v. Connectix</em> 판례 이래, 독점 상용 바이너리나 코드를 도용하지 않고 공개된 파일 포맷과 기능적 호환성을 독립적으로 재구현하는 클린룸 엔지니어링은 공정 이용과 상호운용성의 정당한 권리로 인정받아 왔다. PhotoCraft가 MIT/Apache-2.0 듀얼 라이선스로 PSD 호환성과 벡터·필터 엔진을 투명하게 공개한 것은 크리에이터들에게 가장 강력한 데이터 해방 출구를 열어준다.</li>
              <li><strong>'초기 알파(Early Alpha)'의 현실과 1조 원대 구독 모델의 균열:</strong> 물론 어도비 포토샵의 35년 치 방대한 플러그인 생태계와 3D·생성형 AI 통합 기능을 하루아침에 완전히 대체하긴 어렵고, 프로젝트 스스로도 아직 초기 알파 단계임을 명시한다. 하지만 로컬 머신에서 무료로 돌아가는 네이티브 Rust 엔진이 이미 99% 수준의 PSD 호환성과 MCP 에이전트 자동화까지 갖췄다는 사실만으로도 "AI가 그래픽 툴을 직접 다루는 시대"의 주도권이 폐쇄형 SaaS에서 오픈소스로 기울고 있음을 웅변한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 도구의 주인은 구독 플랫폼이 아니라 파일과 커맨드를 쥔 창작자다
            </h3>
            <p>
              파일을 열기 위해 매달 통행세를 내고, 소프트웨어의 내부 동작을 자동화하기 위해 화면 위에서 마우스 좌표를 더듬던 시대는 끝나가고 있다.
            </p>
            <p>
              <strong><code>storytold/photocraft</code></strong>는 Rust의 메모리 안전성과 <code>wgpu</code>의 원시 속도, 그리고 에이전트 친화적 커맨드 아키텍처를 결합해 <strong>'내 컴퓨터에 영구히 소유할 수 있는 프로급 이미지 스튜디오'</strong>를 현실로 불러왔다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=PhotoCraft+Rust+open+source+Photoshop+ArtCraft" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://getartcraft.com/apps/photocraft" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 페이지 (ArtCraft)
              </a>
              <a href="https://github.com/storytold/photocraft" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
