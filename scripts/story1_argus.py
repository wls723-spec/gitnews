# -*- coding: utf-8 -*-
# Story 1: Ray-lea/Argus (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] Ray-lea/Argus : COVER STORY                       -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_argus.jpg" alt="Ray-lea Argus Rust GPUI Windows Task Manager Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★1,408 (총 ★15,939) · AGPL-3.0 · v0.8.0</span>
              <span class="platform-tag">GitHub Rust #1</span>
              <span class="platform-tag">Ray-lea / Argus</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"작업 관리자 정렬 한 번에 4.8초? 30년 된 Windows 병목을 GPU로 갈아엎다" : Rust 차세대 시스템 모니터 <code>Argus</code></span>
            </h2>

            <div class="article-subheadline">
              Windows 네이티브 API 직결과 Zed의 GPUI Kit GPU 렌더링, 30일 타임머신 히스토리, 로컬 MCP 읽기 전용 AI 진단을 통합한 10.6 MiB 오픈소스 모니터
            </div>
            <p class="article-snippet">
              컴퓨터가 버벅이는 바로 그 순간, 정작 원인 프로세스를 잡아야 할 Windows 기본 작업 관리자(<code>taskmgr.exe</code>)마저 정렬 한 번에 <strong>2.5~4.8초</strong>씩 멈춰 서곤 합니다. 오늘 GitHub Rust 트렌딩 1위(<strong>+1,408스타</strong>, 총 <strong>15,939스타</strong>)로 치솟은 <strong><code>Ray-lea/Argus</code></strong>(<code>v0.8.0</code>)는 Zed 에디터의 GPU 가속 UI 엔진 <strong>GPUI Kit</strong>과 Rust <code>windows</code> 크레이트(<code>0.101.0</code>)로 화면 전환·정렬을 <strong>28~88ms</strong>대로 압축했습니다. 30일 장기 리소스 기록, 파일 점유(Lock) 드래그 추적, 포트 연결 끊기, 로컬 Named Pipe 기반 <strong>MCP 읽기 전용 AI 진단</strong>까지 단일 네이티브 앱에 묶었습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 백 개의 눈을 뜬 거인, 잠든 Windows 커널 텔레메트리를 깨우다
            </h3>
            <p>
              개발자와 파워유저가 Windows에서 <code>Ctrl+Shift+Esc</code>를 누를 때마다 마주하는 풍경은 묘한 아이러니였다. 시스템이 과부하에 걸려 지금 당장 메모리 누수 프로세스나 포트를 점유한 데몬을 솎아내야 할 때, 정작 내장 작업 관리자 자체가 유휴 PC에서도 콜드 스타트 <code>2,970ms</code>, 부하 상태에서는 <code>6,215ms</code>를 소비하며 <strong>항목 선택 한 번에 4.85초(<code>4,858ms</code>)씩 응답을 멈췄다</strong>. 더구나 성능 탭 그래프는 고작 최근 60초만 보여주고 창을 닫는 순간 증발하며, CPU 온도·전력(W)·디스크 SMART 수명·파일 잠금 프로세스를 보려면 각각 다른 서드파티 유틸리티와 리소스 모니터를 따로 열어야 했다.
            </p>
            <p>
              그리스 신화의 '백 개의 눈을 가진 거인(Argus Panoptes)'에서 이름을 따온 <strong><code>Ray-lea/Argus</code></strong>는 이 파편화된 Windows 시스템 관측 도구를 Rust 2024 에디션 워크스페이스(<code>argus-core</code>, <code>argus-service</code>, <code>argus-app</code>, <code>src-gpui</code>) 하나로 재건축했다. <code>10.6 MiB</code> 인스톨러 안에 x64와 ARM64 네이티브 바이너리를 모두 품고, 디스플레이 주사율에 맞춰 GPU 위에서 120~165Hz로 부드럽게 흐르는 실시간 차트와 30일치 회고 타임라인을 기본 탑재했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>시스템이 바쁠수록 격차는 잔인하게 벌어진다.</strong> 부하 걸린 노트북에서 Windows 작업 관리자가 PID 정렬에 <code>2.55초</code>, 행 선택에 <code>4.85초</code>를 허비하는 동안, <strong>Argus는 모든 화면 전환과 정렬을 <code>100ms</code> 이내(28~88ms)로 끝낸다.</strong>"
              </p>
              <small>— Ray-lea/Argus 공식 벤치마크(AMD Ryzen 9 9950X · Intel Core i5-13500HX 실측) 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '단순 빠른 작업 관리자'가 아니라 '30일 블랙박스 + MCP AI 관측 허브'인가
            </h3>
            <p>
              <code>Argus</code>가 단순히 UI 프레임워크만 바꾼 클론이었다면 1만 5천 개가 넘는 스타와 하루 +1,408스타의 폭발적 지지를 얻지 못했을 것이다. 진짜 차별점은 <strong>"어제 오후 3시 5분에 왜 내 PC가 갑자기 버벅였는가?"</strong>라는 사후 포렌식 질문에 답하는 구조에 있다. 기본 작업 관리자가 과거 60초의 휘발성 그래프만 그리던 것과 달리, Argus는 프로세스별 CPU·메모리·디스크·네트워크·GPU 점유 이력을 기본적으로 <strong>30일간 로컬에 보존</strong>한다. 사용자는 히스토리 그래프에서 <code>15:05~15:20</code> 구간을 두 번 클릭하는 것만으로 당시 가장 바빴던 프로세스 순위를 즉시 역추적한다.
            </p>
            <p>
              여기에 최근 커밋(12월 11일)까지 겹치며 AI 코딩 에이전트 시대와 맞물렸다. Argus 설정의 <strong>AI Access(MCP)</strong> 스위치를 켜면, 로컬의 Claude Code나 Antigravity 같은 에이전트가 <code>argus.exe --mcp</code> stdio 브리지를 통해 <strong>30일 성능 히스토리와 실행 중인 프로세스·태스크바 창 제목·서비스·시작 프로그램 목록을 읽기 전용으로 조회</strong>해 "어제 오후 왜 빌드가 느려졌는지" 스스로 진단 보고서를 작성한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Direct Win32/WDK 직결, GPUI GPU 캔버스, 그리고 Named Pipe MCP 격리
            </h3>
            <p>
              어떻게 C++/WinUI 기반의 Microsoft 순정 도구보다 최대 68배 빠른 응답성과 커널급 하드웨어 가시성을 동시에 구현했을까? <code>Cargo.toml</code>과 아키텍처 문서에는 네 가지 핵심 엔지니어링 기둥이 드러난다:
            </p>
            <ul>
              <li><strong><code>windows 0.101.0</code> WDK/Win32 직접 호출 &amp; 이중 권한 분리:</strong> 중간 WMI 래퍼를 건너뛰고 <code>Win32_System_Diagnostics_Etw</code>, <code>Win32_System_RestartManager</code>, <code>Wdk_Storage_FileSystem</code>, <code>Win32_Graphics_DXCore</code>/<code>Dxgi</code>, <code>Win32_Networking_WinSock</code> API를 Rust에서 직접 호출한다. CPU 온도와 전력(W) 등 커널 센서가 필요한 부분만 권한이 인가된 <code>argus-service</code> 백그라운드 서비스가 전담하고 UI는 일반 사용자 권한으로 분리해 공격 표면을 최소화했다.</li>
              <li><strong>GPUI Kit 기반 GPU 네이티브 렌더링 (<code>vendor/gpui-pre</code>):</strong> Electron이나 WebView2의 무거운 DOM 재계산을 배제하고 Zed의 <code>gpui-pre</code>와 자체 <code>gpui-pre-windows</code> 백엔드로 14코어(P-코어 6 + E-코어 8) 스파크라인과 수백 행의 프로세스 트리를 GPU 셰이더로 직접 그린다. 유휴 PC 기준 콜드 스타트 <code>739ms</code>(기본 앱 <code>2,970ms</code>), 페이지 전환 <code>28~33ms</code>를 달성한 비결이다.</li>
              <li><strong>IFEO 기반 무결점 시스템 교체 &amp; 안전 복구:</strong> <code>Ctrl+Shift+Esc</code> 호출을 가로챌 때 시스템 바이너리를 변조하는 대신, Windows 표준 <code>Image File Execution Options\taskmgr.exe</code>의 <code>Debugger</code> 레지스트리 값만 단독 연결하고 기존 <code>Debugger</code>나 <code>UseFilter</code> 충돌이 감지되면 즉시 거부하며 독립 복구 도구를 함께 제공한다.</li>
              <li><strong>사용자 한정 Named Pipe 기반 Read-Only MCP 게이트웨이:</strong> <code>Allow AI clients</code>를 켜면 현재 Windows 사용자 계정만 접근 가능한 로컬 Named Pipe가 생성되며 원격 네트워크 연결은 원천 차단된다. 에이전트는 최신 샘플과 저장된 히스토리만 읽을 뿐, 추가 샘플링을 유발하거나 프로세스 종료·서비스 변경 같은 파괴적 쓰기 권한을 절대 갖지 못한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Argus v0.8.0 Rust 네이티브 관측 엔진 &amp; Read-Only MCP 파이프라인</span>
                <span class="schematic-badge">Rust 2024 · GPUI Kit · Direct Win32/WDK · AGPL-3.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Kernel &amp; Win32 Collectors</div>
                  <div class="schematic-desc">
                    <strong><code>argus-core</code> + <code>argus-service</code></strong><br>
                    ETW · DXCore · RestartManager · SMART 직접 수집<br>
                    핸들/프로세스 누수 탐지 &amp; <strong>30일 히스토리</strong> 저장
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. GPUI GPU Renderer</div>
                  <div class="schematic-desc">
                    <strong><code>src-gpui</code></strong> (Mica · 11개 언어 · 다크/라이트)<br>
                    콜드 스타트 <strong>739ms</strong> · 정렬/전환 <strong>28~88ms</strong><br>
                    드래그 파일 잠금 추적 · 포트 연결 즉시 차단
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Local Named Pipe MCP</div>
                  <div class="schematic-desc">
                    <strong><code>argus.exe --mcp</code></strong> (stdio 브리지, 기본 OFF)<br>
                    현재 사용자 전용 Named Pipe · <strong>100% 읽기 전용</strong><br>
                    프로세스·창 제목·히스토리·서비스 AI 진단 제공
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="cpu" class="showcase-icon"></i>
                <span class="showcase-title">공식 인터랙티브 UI 실화면 — Ray-lea/Argus v0.8.0 (argustask.com)</span>
              </div>
              <img src="../assets/images/demo_argus.png" alt="Argus v0.8.0 GPUI Windows Task Manager Interface Showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ Ray-lea/Argus 공식 사이트(argustask.com/en/)의 인터랙티브 UI 데모 실화면. 상단 CPU(온도·전력 포함)·메모리·디스크·네트워크·GPU 실시간 스파크라인과 하단 앱/프로세스 트리, 우측 하드웨어 인스펙터가 단일 GPUI 창에서 구동된다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: Sysinternals의 빈자리를 찌른 AGPL-3.0 네이티브 르네상스
            </h3>
            <p>
              지난 20년간 Windows 심층 진단은 Microsoft Sysinternals(Process Explorer, Process Monitor, TCPView)의 독무대였지만, 이 도구들은 오래된 Win32 GDI UI와 파편화된 툴킷에 머물러 있고 GPU·NPU·30일 타임시리즈·AI MCP 연동 시대의 요구를 따라잡지 못했다. 상용 시스템 유틸리티 시장 역시 구독제 최적화 앱들이 장악하고 있다.
            </p>
            <ul>
              <li><strong><code>AGPL-3.0-or-later</code>와 서명된 업데이트 공급망:</strong> <code>Ray-lea/Argus</code>는 코드 전체를 <code>AGPL-3.0-or-later</code>로 공개하면서도 워크스페이스 내에 <code>tools/update-signer</code>와 <code>crates/argus-update-signature</code> 크레이트를 직접 구축해 안정/베타 채널 백그라운드 업데이트의 무결성을 암호학적으로 검증한다. 상용 포크가 코드를 폐쇄적으로 흡수해 재판매하는 것을 막는 강력한 카피레프트 방패다.</li>
              <li><strong>로컬 MCP 시대의 권한 경계(Principle of Least Privilege):</strong> AI 에이전트에게 OS 제어권을 통째로 넘기는 유행 속에서, Argus가 <strong>"에이전트는 관찰만 하고 종료·변경 버튼은 인간만 누른다"</strong>는 엄격한 읽기 전용 경계와 사용자 범위 Named Pipe 격리를 택한 점은 향후 OS 유틸리티와 에이전트 연동의 보안 레퍼런스가 될 전망이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: OS 기본 도구가 게을러질 때, 커뮤니티는 Rust로 심장을 다시 짠다
            </h3>
            <p>
              터미널과 에이전트가 데스크톱의 중심이 될수록 역설적으로 가장 중요한 인프라는 "내 컴퓨터 안에서 지금 무슨 일이 벌어지고 있는지 1밀리초의 거짓말 없이 보여주는 창"이다.
            </p>
            <p>
              <strong><code>Ray-lea/Argus</code></strong>는 Electron의 무거움도, 30년 전 레거시 작업 관리자의 4.8초 프리징도 거부했다. Rust와 GPUI가 만나 데스크톱 유틸리티가 다시 '네이티브의 쾌감'을 되찾는 순간, <code>Ctrl+Shift+Esc</code>를 누르는 경험 자체가 완전히 달라지고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Argus+Rust+Windows+Task+Manager+GPUI" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://argustask.com/en/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 인터랙티브 데모 (argustask.com)
              </a>
              <a href="https://github.com/Ray-lea/Argus" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
