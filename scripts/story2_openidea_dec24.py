# -*- coding: utf-8 -*-
# Story 2: l0ng-ai/openidea (Native Rust Rebuild of IntelliJ IDEA)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 2] l0ng-ai/openidea : NATIVE RUST IDE               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_openidea_dec24.jpg" alt="OpenIDEA Native Rust IDE Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> DEV TOOLS #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 오늘 ★326 (총 ★16,719 · Apache-2.0) · v0.1.63-nightly</span>
              <span class="platform-tag">Rust + Tauri / Native IDE</span>
              <span class="platform-tag">l0ng-ai / openidea</span>
            </div>

            <h2 class="article-headline">
              "RAM 2GB 먹던 IntelliJ를 169MB로 줄였다" : 익숙한 단축키와 툴 윈도우 그대로 Rust로 재건한 네이티브 IDE <code>OpenIDEA</code>
            </h2>
            <p class="article-snippet">
              VS Code의 가벼움은 부럽지만 IntelliJ IDEA의 강력한 키맵·검색(Search Everywhere)·디버거·DB 클라이언트 습관을 버릴 수 없던 개발자들을 정조준한 <strong><code>l0ng-ai/openidea</code></strong>가 오늘 <strong>+326스타</strong>(총 <strong>★16,719</strong>)를 돌파했습니다. 770개 파일 프로젝트를 여는 데 <strong>0.9초</strong>(IntelliJ 3.1초), 작업 준비 완료 <strong>1.1초</strong>(IntelliJ 13.2초), 메모리 점유율 <strong>169MB</strong>(IntelliJ 2,011MB)라는 압도적 수치와 샌드박스 WebAssembly 플러그인 생태계를 파헤칩니다.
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
              <i data-lucide="flame"></i> 1. 리드: <code>Shift+Shift</code>를 두 번 두드리는데 13초를 기다려야 했던 이유
            </h3>
            <p>
              자바(JVM)와 스윙(Swing)으로 지어진 JetBrains IntelliJ IDEA는 지난 20년간 백엔드와 풀스택 엔지니어들에게 가장 완벽한 통합 개발 환경이었다. 하지만 프로젝트가 커질수록 노트북 팬이 비명을 지르며 RAM 2~4GB를 순식간에 삼켜 버리는 무거움은 숙명처럼 여겨졌다. 반면 Zed나 Neovim 같은 차세대 초고속 에디터로 넘어가려 하면, 몸에 밴 IntelliJ 키맵과 좌우 툴 윈도우, 내장 DB·HTTP 클라이언트, 통합 디버거(DAP)를 한꺼번에 포기해야 하는 이주 비용이 발목을 잡았다.
            </p>
            <p>
              <strong><code>l0ng-ai/openidea</code></strong>는 바로 그 교차로에서 등장한 반란이다. "당신이 이미 알고 있는 IDE를 Rust로 다시 지었다"는 슬로건 아래, 60개 이상의 언어(LSP/DAP)와 Git·터미널·데이터베이스·HTTP 클라이언트를 모두 품고도 JVM을 완전히 걷어냈다. 12월 23일 하루에만 Java JShell 클래스패스 연동(#12988), Spring Thymeleaf 접두사 해석(#12989), 초기 인터랙션 지연 로딩 최적화(#12399), Find in Files 함수명 표기(#12994) 커밋이 분 단위로 쏟아지며 총 <strong>16,719스타</strong>를 넘어섰다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>OpenIDEA는 IntelliJ IDEA의 작업 방식—키맵, 툴 윈도우, Search-Everywhere 습관—을 그대로 Rust 코어 기반 네이티브 앱으로 옮겨 왔다. 770개 파일 프로젝트를 여는 데 1.1초, 메모리는 169MB면 충분하다.</strong>"
              </p>
              <small>— l0ng-ai/openidea 공식 벤치마크 및 프로젝트 매니페스토</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "169MB vs 2,011MB" — 일렉트론과 JVM 양쪽을 겨냥한 제3의 IDE 전쟁
            </h3>
            <p>
              2026년의 IDE 시장은 일렉트론 기반 AI 포크(Cursor, Windsurf 등)와 무거운 JVM 기반 JetBrains 제품군으로 양분되어 있다. 하지만 동시에 로컬에서 LLM 에이전트·Docker 컨테이너·테스트 러너 여러 개를 띄워야 하는 현대 개발자에게, 에디터 혼자 2GB 이상의 RAM과 48초 분량의 CPU 코어 타임을 태우는 것은 치명적인 병목이다.
            </p>
            <p>
              <code>openidea</code>가 공개한 외부 계측 벤치마크(<code>perf/compare</code>, Windows 11 32코어 AMD 환경, <code>freqtrade</code> 약 770개 Python 파일 기준 5회 중간값)는 충격적이다. <code>IntelliJ IDEA 2026.2.3</code>이 창을 띄우는 데 3.1초, CPU 안정화까지 13.2초, <strong>2,011MB</strong>의 메모리(USS)와 47.9초의 CPU 타임을 소모할 때, <code>OpenIDEA</code>는 창 표시 <strong>0.9초</strong>, 준비 완료 <strong>1.1초</strong>, 메모리 <strong>169MB</strong>(약 12배 절감), CPU 타임 <strong>2.4초</strong>, 종료 <strong>0.3초</strong>를 기록했다. (물론 저장소 측도 "IDEA가 더 깊은 Python 정적 분석을 수행하므로 '준비 완료'의 작업량이 동일하지는 않다"고 정직하게 주석을 달았다.)
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Rust 코어 · 비블로킹 초기 부팅 · 샌드박스 WebAssembly 플러그인
            </h3>
            <p>
              <code>OpenIDEA</code>가 IDE의 복잡한 기능을 유지하면서도 네이티브 속도를 끌어낸 핵심 비결은 세 가지 아키텍처 결단에 있다:
            </p>
            <ul>
              <li><strong>1) Rust 코어 + Tauri 네이티브 UI &amp; 선제적 인터랙션(#12399):</strong> 60개 이상 언어의 구문·인사이트(LSP), 디버거(DAP), Git, 터미널, DB·HTTP 클라이언트를 Rust 백엔드로 구동한다. 특히 최근 반영된 <code>perf(startup)</code> 패치는 모든 보조 기능이 로드되기 전에 에디터 첫 입력과 네비게이션을 즉시 풀어 주어 체감 대기 시간을 지웠다.</li>
              <li><strong>2) IntelliJ 100% 친화적 워크플로우:</strong> <code>Shift+Shift</code>(Search Everywhere), 도킹 툴 윈도우, Spring/Thymeleaf 템플릿 경로 해석(#12989), 모듈 클래스패스가 연결된 JShell 콘솔(#12988)까지 JetBrains 사용자들이 매일 쓰는 근육 기억을 그대로 재현한다.</li>
              <li><strong>3) 샌드박스 WebAssembly(Wasm) 플러그인 시스템:</strong> JVM 클래스로더에 플러그인을 직접 얹어 IDE 전체가 뻗거나 느려지던 기존 방식 대신, 모든 확장 액션·자동완성·퀵픽스를 격리된 Wasm 컴포넌트로 실행한다. 테마·아이콘·언어 문법은 코드 한 줄 없이 선언만으로 추가 가능하며 <code>openidea-plugin new</code> CLI로 즉시 제작한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OpenIDEA Rust 네이티브 코어 &amp; Wasm 샌드박스 플러그인 구조</span>
                <span class="schematic-badge">169MB USS · 0.9s Launch · 60+ Languages · Wasm Plugins</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. IntelliJ Ergonomic Shell</div>
                  <div class="schematic-desc">
                    <strong>Tauri + 익숙한 툴 윈도우</strong><br>
                    Search Everywhere · IDEA 키맵<br>
                    즉시 입력 가능한 비블로킹 부팅
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Rust Core &amp; Toolchains</div>
                  <div class="schematic-desc">
                    <strong>60+ 언어 LSP · DAP · Git · DB/HTTP</strong><br>
                    169MB 메모리 · CPU 타임 2.4초<br>
                    JShell · Spring/Thymeleaf 네이티브 통합
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Sandboxed Wasm Plugins</div>
                  <div class="schematic-desc">
                    <strong>메모리 격리된 확장 컴포넌트</strong><br>
                    액션·자동완성·퀵픽스 안전 실행<br>
                    <code>openidea-plugin new</code> · 노코드 테마
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout-dashboard" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 포털 &amp; 벤치마크 — openidea.sh</span>
              </div>
              <img src="../assets/images/demo_openidea_dec24.png" alt="OpenIDEA official website openidea.sh native Rust IDE preview" class="showcase-img">
              <p class="showcase-caption">
                ▲ openidea.sh 공식 포털 및 제품 화면. macOS(Homebrew <code>brew install --cask l0ng-ai/tap/openidea</code>)·Windows·Linux는 물론 모바일 동반 앱까지 지원하는 Apache-2.0 오픈소스 Rust IDE의 구조와 IntelliJ 대비 12배 메모리 절감 수치를 공개하고 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 분기점: 유료 구독 IDE와 Wasm 확장 생태계의 충돌
            </h3>
            <p>
              JetBrains는 지난 수년간 IntelliJ IDEA Ultimate를 중심으로 연 수백 달러의 기업용·개인용 유료 구독 모델(DB 도구, HTTP 클라이언트, Spring 프레임워크 심층 지원 등)을 굳건히 지켜 왔다. 무료 오픈소스인 Community Edition은 의도적으로 데이터베이스 클라이언트와 Spring·웹 프레임워크 기능을 제외해 두었기 때문이다.
            </p>
            <ul>
              <li><strong>Apache-2.0 풀스택의 파괴력:</strong> <code>OpenIDEA</code>는 Ultimate의 핵심 유료 무기였던 <strong>DB 클라이언트, HTTP 클라이언트, Spring/Thymeleaf 통합, 다중 언어 디버거</strong>를 처음부터 Apache-2.0 오픈소스 기본 패키지에 포함시켰다.</li>
              <li><strong>AI 시대의 IDE 경량화 압력:</strong> 에디터가 2GB를 점유하던 과거와 달리, 백그라운드에서 여러 코딩 에이전트와 로컬 추론 서버를 띄워야 하는 2026년 환경에서 169MB 네이티브 IDE의 경제성은 개발팀의 하드웨어 비용까지 직접 바꾼다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 근육 기억은 남기고, JVM의 무게만 내려놓다
            </h3>
            <p>
              개발자들에게 IDE 교체는 단순한 프로그램 변경이 아니라, 수년간 손끝에 익은 수백 개의 단축키와 사고방식을 새로 배우는 고통이다. <code>OpenIDEA</code>가 영리한 지점은 바로 이것이다—개발자에게 새로운 습관을 강요하는 대신, 20년 된 습관을 그대로 Rust와 WebAssembly의 몸체에 이식했다.
            </p>
            <p>
              <code>0.9초</code> 만에 열리는 인텔리제이가 오픈소스로 풀린 지금, 무거운 자바 힙 메모리를 감내해야 할 명분은 빠르게 사라지고 있다.
            </p>

            <div class="project-links">
              <a href="https://openidea.sh" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> OpenIDEA 공식 사이트
              </a>
              <a href="https://www.youtube.com/results?search_query=OpenIDEA+Rust+IDE+IntelliJ" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/l0ng-ai/openidea" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
