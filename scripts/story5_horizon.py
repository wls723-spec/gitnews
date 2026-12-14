# -*- coding: utf-8 -*-
# Story 5: horizon-rust/horizon

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] horizon-rust/horizon                              -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_horizon.jpg" alt="Horizon Minecraft 26.3 Rewritten in Rust Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★131 (총 ★12,820 · 포크 2,508) · LGPL-3.0 · Rust 2024</span>
              <span class="platform-tag">Rust Systems &amp; Game Engine</span>
              <span class="platform-tag">horizon-rust / horizon</span>
            </div>

            <h2 class="article-headline">
              "Minecraft 26.3을 Rust로 바닥부터 다시 짜다" — 122만 다운로드를 돌파한 <code>Horizon</code>, Java+Sodium보다 38% 빠른 FPS와 1,024청크 지평선을 열다
            </h2>

            <div class="article-subheadline">
              가비지 컬렉션 스파이크 없는 80+ 크레이트 Rust 2024 워크스페이스, 차등 테스트 하네스로 바닐라 레드스톤·지형 완벽 호환, 그리고 <code>launcher@0.2.110</code>의 WASM·네이티브 모드 API까지
            </div>
            <p class="article-snippet">
              15년 넘게 전 세계 게이머들의 CPU를 괴롭혀 온 Java Edition 특유의 가비지 컬렉션(GC) 끊김과 느린 기동 속도에 정면으로 도전장을 던진 프로젝트가 폭발적인 호응을 얻고 있습니다. 오늘 GitHub General·Rust 트렌딩에 동시 입성한 <strong><code>horizon-rust/horizon</code></strong>(오늘 <strong>+131스타</strong>, 총 <strong>12,820스타</strong>, 런처 <strong>122만+ 다운로드</strong>)은 Minecraft 26.3 클라이언트와 서버·게임 로직을 <code>Rust 2024</code>로 처음부터 재구현했습니다. 최적화 모드(Sodium+Lithium)를 깐 Java보다 <strong>38% 높은 FPS</strong>(바닐라 대비 3배)와 <strong>3.5배 빠른 실행</strong>, <strong>1,024청크 가시거리</strong>, HDR·DualSense·OptiFine 셰이더 호환까지 구현하며 오늘 새벽에도 <code>launcher@0.2.110</code>을 릴리스했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 15년 된 JVM의 톱니바퀴를 떼어내고 네이티브 Rust 엔진을 얹다
            </h3>
            <p>
              수많은 마인크래프트 유저들에게 게임을 켜는 의식은 인내심 테스트였다. 모드팩 몇 개만 올려도 Java 가상머신(JVM)이 램을 기가바이트 단위로 삼키며 로딩 화면을 오래 붙잡고 있었고, 험준한 협곡을 날아갈 때마다 청크 생성과 가비지 컬렉션(GC) 스탑-더-월드(Stop-the-World) 현상이 맞물려 프레임이 출렁였다. 커뮤니티가 Sodium, Lithium, FerriteCore 같은 천재적인 바이트코드 패치 모드들을 쌓아 올려 수명을 연장했지만, JVM과 레거시 싱글스레드 루프라는 뿌리 깊은 병목은 지울 수 없었다.
            </p>
            <p>
              <strong><code>horizon-rust/horizon</code></strong>은 패치나 래퍼가 아니라 "처음부터 다시 쓰기(Rewrite from Scratch)"를 택했다. Minecraft: Java Edition 26.3의 지형 생성, 몹 AI, 주민 거래, 레드스톤 틱(Tick), 네트워크 프로토콜, 전용 서버(Dedicated Server)까지 전부 Rust로 재구축하면서도, 기존 세이브 파일과 바닐라 멀티플레이어 서버에 그대로 접속할 수 있도록 1:1 호환성을 맞춰냈다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>바닐라 Java Edition 26.3과 차등 테스트 하네스(Differential Harnesses)로 매 동작을 교차 검증한다.</strong> 모드 없는 바닐라 대비 <strong>3배의 프레임레이트(148fps vs 50fps)</strong>, Sodium 풀셋 Java 대비 <strong>38% 더 높은 FPS와 3.5배 빠른 부팅</strong>을 네이티브 Rust로 실현했다."
              </p>
              <small>— Horizon 공식 벤치마크(Ryzen 7 9800X3D · RTX 5080 기준) 및 프로젝트 소개 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 <code>horizon-rust</code>는 단순 클론이 아닌 '차세대 복셀 런타임'인가
            </h3>
            <p>
              "자바로 만든 게임을 Rust로 포팅했다"는 장난감 수준 프로젝트는 과거에도 많았지만, 대개 블록 몇 개만 부수다 레드스톤이나 엔더 드래곤, 멀티플레이 패킷에서 무너졌다. Horizon이 12,820스타와 122만 건 이상의 런처 다운로드를 기록하며 진지한 생태계로 자리 잡은 이유는 <strong>극단적인 호환성 검증</strong>과 <strong>오늘(12월 14일)까지 멈추지 않는 개발 속도</strong>에 있다.
            </p>
            <p>
              12월 14일 밤 배포된 <code>launcher@0.2.110</code>과 21,000번대 PR 번호가 말해주듯, 프로젝트는 이미 전용 서버 모드의 바닐라 커맨드 가로채기(`#21266`), 커스텀 클라이언트 스킨 프로세서(`#19924`), GPU 진단 플래그(`--gpu-diag`, `#21324`), 그리고 오프라인 실행 UX 정리까지 실시간으로 다듬어지고 있다. 단순히 Java를 모방하는 수준을 넘어, 바닐라의 한계였던 32청크 벽을 깨고 <strong>1,024청크 원거리 지형 렌더링</strong>, HDR 디스플레이 출력, 컨트롤러 지원, 동적 광원, 그리고 포팅 가능한 자체 Rust·WASM 모드 플랫폼까지 밀어 붙이고 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 80+ 크레이트 모듈식 워크스페이스와 <code>wgpu</code>/SIMD 병렬 엔진
            </h3>
            <p>
              <code>horizon-rust/horizon</code>의 <code>Cargo.toml</code>을 열어보면 <code>Rust 2024</code> 에디션(<code>rust-version = "1.95"</code>) 위에 80개가 넘는 크레이트(Crates)가 정밀하게 분업화된 모습을 볼 수 있다:
            </p>
            <ul>
              <li><strong>차등 하네스(Differential Harnesses) 검증:</strong> 바닐라 Minecraft 26.3의 시드·청크·레드스톤 상태 전이를 레퍼런스 오라클로 삼아 Rust 구현체의 매 틱 연산을 대조 검증함으로써, 서바이벌·크리에이티브·하드코어 모든 차원의 미묘한 게임 규칙까지 똑같이 재현한다.</li>
              <li><strong>SIMD·멀티스레드·커스텀 청크 코덱:</strong> <code>horizon-simd</code>, <code>horizon-threads</code>, <code>horizon-chunk-codec</code>, <code>horizon-chunk-native</code> 크레이트가 메모리 할당(<code>mimalloc</code>)과 청크 압축·메싱을 병렬화해 메모리 사용량과 서버 기동 시간을 극단적으로 줄였다.</li>
              <li><strong>모던 GPU &amp; 셰이더 파이프라인:</strong> <code>wgpu-hal</code>/<code>naga</code> 기반 렌더 스택 위에 <code>horizon-hdr</code>, <code>horizon-shaders</code>, <code>horizon-optifine</code>, <code>horizon-polytone</code>, <code>horizon-dualsense</code>를 결합해 최대 1,024청크 시야, HDR 색공간, OptiFine 호환 셰이더팩, PS5 DualSense 햅틱까지 네이티브로 구동한다.</li>
              <li><strong>WASM·네이티브 Rust 모드 API &amp; <code>horizon-mcp</code>:</strong> <code>horizon-mod-wasm</code>과 <code>cargo-horizon-mod</code>, <code>horizon-port-pack</code>을 통해 기존 모드를 Rust/WASM으로 이식할 수 있으며, 런처·서버·<code>horizon-ctl</code>이 공유하는 <strong><code>horizon-mcp</code>(Model Context Protocol)</strong> 크레이트까지 내장해 AI 에이전트가 서버·월드·디버깅을 직접 제어할 여지까지 열었다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Horizon Rust 2024 차세대 복셀 클라이언트·서버 아키텍처</span>
                <span class="schematic-badge">Rust 1.95 (2024 Ed.) · 80+ Crates · LGPL-3.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Vanilla Parity &amp; Clean-Room Assets</div>
                  <div class="schematic-desc">
                    <strong>사용자 정품 26.3 에셋 추출·빌드</strong><br>
                    차등 테스트 하네스로 로직 1:1 검증<br>
                    레드스톤·몹·멀티플레이 프로토콜 호환
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. SIMD + wgpu/HDR Core</div>
                  <div class="schematic-desc">
                    <strong><code>horizon-simd</code> + <code>horizon-hdr</code></strong><br>
                    1,024청크 병렬 메싱 &amp; 무GC 스레드<br>
                    Sodium+Java 대비 +38% FPS · 3.5x 부팅
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. WASM Mods, Server &amp; MCP</div>
                  <div class="schematic-desc">
                    <strong><code>horizon-mod-wasm</code> + <code>horizon-mcp</code></strong><br>
                    OptiFine 셰이더 · 전용 서버 즉시 기동<br>
                    <code>launcher@0.2.110</code> Win/macOS/Linux
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="cpu" class="showcase-icon"></i>
                <span class="showcase-title">공식 플랫폼 &amp; 프레임 벤치마크 — playhorizon.dev (Launcher 0.2.110)</span>
              </div>
              <img src="../assets/images/demo_horizon.png" alt="Horizon Official Website and FPS Benchmark Comparison" class="showcase-img">
              <p class="showcase-caption">
                ▲ Horizon 공식 웹사이트(playhorizon.dev) 화면. 바닐라 Minecraft Java Edition 26.3 대비 3배 프레임레이트(148fps vs 50fps) 벤치마크 비교와 Windows·macOS·Linux용 Launcher 0.2.110(122만+ 다운로드) 배포 현황을 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 정품 에셋 빌더와 클린룸 재구현의 정석
            </h3>
            <p>
              인기 상용 게임을 오픈소스로 재작성하는 프로젝트들이 가장 먼저 부딪히는 암초는 기술이 아니라 저작권(DMCA)이다. Horizon 팀은 이 함정을 교과서적인 클린룸·에셋 분리 원칙으로 피해 갔다.
            </p>
            <ul>
              <li><strong>게임 파일 0바이트 배포 &amp; 정품 필수 구조:</strong> Horizon 저장소와 런처 안에는 마이크로소프트/모장(Mojang)의 마인크래프트 텍스처·사운드·에셋 파일이 단 한 바이트도 들어있지 않다. 사용자는 반드시 자신이 정당하게 구매한 Minecraft: Java Edition 26.3을 설치하고 1회 실행한 뒤, Horizon이 로컬에서 그 정품 에셋을 읽어와 호환 포맷으로 조립하는 방식이다. 이는 과거 OpenMW나 에뮬레이션 판례에서 정당성을 인정받은 '클린룸 엔진 재구현'의 전형이다.</li>
              <li><strong><code>LGPL-3.0</code> 엔진과 WASM 모드 생태계:</strong> 코어 엔진을 <code>LGPL-3.0-or-later</code>로 공개해 엔진 개선 사항은 커뮤니티에 환원되도록 묶어두되, 그 위에서 돌아가는 모드와 서버 생태계는 <code>horizon-mod-wasm</code> 샌드박스 덕분에 크로스 플랫폼 배포가 자유롭다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "만약 처음부터 네이티브 시스템 언어로 만들었더라면"에 대한 122만 명의 대답
            </h3>
            <p>
              수십 년간 유지된 거대 레거시 소프트웨어를 밑바닥부터 다시 쓰는 일은 대개 무모한 만용으로 끝나지만, 가끔 그 집요함이 플랫폼의 물리적 한계 자체를 갈아엎는 순간이 온다.
            </p>
            <p>
              <strong><code>horizon-rust/horizon</code></strong>이 바닐라 26.3과의 차등 검증이라는 고된 길을 뚫고 1,024청크의 지평선과 122만 다운로드를 끌어낸 모습은, 오늘날 Rust 기반 시스템 재작성 물결이 단순한 유행을 넘어 실제 사용자 경험의 세대교체를 일으키고 있음을 선명하게 보여준다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Horizon+Minecraft+Rust+rewrite+benchmark" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://playhorizon.dev/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지 (playhorizon.dev)
              </a>
              <a href="https://github.com/horizon-rust/horizon" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
