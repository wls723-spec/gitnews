# -*- coding: utf-8 -*-
# Story 2: everettjf/PocketNT

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 2] everettjf/PocketNT                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_pocketnt_dec28.jpg" alt="PocketNT User-Mode NT Kernel on Android Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="smartphone" style="width:12px;height:12px;"></i> OS KERNEL #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 45시간 만에 ★1,248 (27.3★/h · GPL-3.0) · v0.2.3</span>
              <span class="platform-tag">C++ + seccomp + Vulkan D3D11 / Android</span>
              <span class="platform-tag">everettjf / PocketNT</span>
            </div>

            <h2 class="article-headline">
              "가상머신 없이 안드로이드 폰에서 윈도우 ARM64·x64 앱을 네이티브 실행하다" : Direct3D 11→Vulkan 직결 유저모드 NT 커널 <code>PocketNT</code>
            </h2>
            <p class="article-snippet">
              에뮬레이터도, VM도, 루팅도, PC 연결도 없습니다. 12월 26일 등장한 <strong><code>everettjf/PocketNT</code></strong>는 일반 Android 앱 프로세스 안에 <code>ntdll.dll</code>과 정품 Windows DLL을 직접 적재해 ARM64 윈도우 앱은 휴대폰 CPU에서 네이티브로, x64 앱(LibreOffice·Audacity 4)은 Windows의 <code>Prism</code> 번역기로 구동하는 유저모드 NT 커널입니다.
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
              <i data-lucide="flame"></i> 1. 리드: Pixel 10 Pro 화면 위에 뜬 Windows 탐색기와 Audacity 4 x64
            </h3>
            <p>
              스마트폰에서 데스크톱 Windows 프로그램을 돌리려는 시도는 대개 두 갈래 막다른 골목으로 향했다. 무거운 QEMU 가상머신 위에 OS 전체를 띄워 배터리를 녹이거나, Wine/Box64 조합에 수많은 환경변수를 수동으로 꿰맞춰 겨우 창 하나를 띄우는 방식이었다. 어느 쪽이든 데스크톱 Windows의 <code>lsass</code>, 로컬 RPC·COM, MSI 설치 패키지, 그리고 Microsoft의 정품 <code>Prism</code> x64 바이너리 번역기까지 매끄럽게 품기는 어려웠다.
            </p>
            <p>
              이번 연휴(12월 26일) 공개되어 <strong>1,248스타</strong>를 돌파한 <strong><code>everettjf/PocketNT</code></strong>는 완전히 다른 길을 택했다. Android 12 이상 ARM64 폰에 APK를 설치하면 PC 없이 휴대폰에서 직접 Microsoft 서버로부터 6.4GB 정식 Windows 11 Pro 26H2(빌드 26300.10251) 이미지를 받아 압축을 푼 뒤, <strong>가상머신 없이 일반 Android 프로세스 안에서 Windows 바이너리와 Microsoft 정품 DLL을 그대로 실행</strong>한다. Pixel 10 Pro 실기 시연에서는 탐색기와 PowerShell 7, VS Code, Microsoft Edge는 물론 x64용 LibreOffice Calc와 Audacity 4까지 Vulkan GPU 가속과 사운드를 달고 매끄럽게 돌아갔다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>PocketNT는 유저모드 NT 커널이다. 수정되지 않은 Windows 프로그램과 Microsoft의 자체 DLL을 일반 Android 프로세스로 적재해 ARM64 코드는 폰 CPU에서 직접 실행하고, 이들이 호출하는 시스템 콜에 직접 응답한다. 가상머신은 없다.</strong>"
              </p>
              <small>— everettjf/PocketNT 공식 아키텍처 선언 (<code>iDroid</code>에서 영감을 받은 클린룸 구현)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 <code>seccomp</code> + <code>LdrInitializeThunk</code> 직결 방식이 게임 체인저인가
            </h3>
            <p>
              Wine이 Win32 API(<code>kernel32.dll</code>, <code>user32.dll</code> 등)를 리눅스 위에서 통째로 다시 구현하는 전략을 쓴다면, <code>PocketNT</code>는 iOS 앱을 Android에서 구동하던 <code>iDroid</code>의 아이디어에서 출발해 <strong>"Microsoft의 정품 유저모드 DLL을 그대로 쓰고, 오직 커널 경계(`ntdll.dll`의 `svc` 시스템 콜)만 흉내 내는"</strong> NT 커널 에뮬레이션 아키텍처를 택했다.
            </p>
            <p>
              덕분에 .NET 10과 .NET Framework 4.8(WinForms·WPF), Electron, MSI 인스톨러, 심지어 Windows 11 for Arm에 내장된 x64 동적 번역기 <strong><code>Prism</code></strong>까지 별도 재구현 없이 정품 DLL 체인 그대로 동작한다. 12월 27일 밤 배포된 <code>v0.2.3</code>에서는 ARMv8.1 원자적(Atomic) 명령어가 없는 구형 칩셋(Snapdragon 680/685 등)에서 커널 트랩으로 인해 느려지던 락(Lock) 연산을 실행 시점 바이너리 패치로 대체해 <strong>락 획득 속도를 약 40배 끌어올리기까지</strong> 했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: PEB/TEB 부트스트랩 · <code>seccomp</code> 시스템 콜 가로채기 · Zygote 세션 메모리
            </h3>
            <p>
              <code>docs/architecture.md</code>가 밝히는 <code>PocketNT</code>의 동작 원리는 운영체제 커널 교과서를 손으로 다시 쓴 듯 정교하다:
            </p>
            <ul>
              <li><strong>1) Windows 로더 위임 부팅(<code>boot.cpp</code>):</strong> <code>pocketnt</code>가 프로세스 주소 공간에 <code>ntdll.dll</code>과 대상 EXE를 매핑하고 PEB·TEB·<code>KUSER_SHARED_DATA</code>·API Set 스키마·NLS 테이블을 세팅한 뒤 첫 스레드를 <code>LdrInitializeThunk</code>로 진입시킨다. 그 순간부터는 Microsoft 정품 Windows 로더가 나머지 DLL 의존성과 초기화를 스스로 처리한다.</li>
              <li><strong>2) 빌드 비종속 <code>seccomp</code> 시스템 콜 트랩:</strong> Windows 코드가 커널 호출(<code>svc</code> 명령)을 날리면 Linux <code>seccomp</code> 필터가 시그널로 가로채 <code>PocketNT</code> 유저모드 커널 핸들러로 넘긴다. 시작 시점에 <code>ntdll.dll</code>에서 직접 시스템 콜 번호를 읽어 들이므로 특정 Windows 빌드에 하드코딩으로 묶이지 않는다.</li>
              <li><strong>3) 세션 Zygote(<code>spawn.hpp</code>) &amp; Direct3D 11→Vulkan:</strong> Android가 앱의 자식 프로세스 생성을 엄격히 제한하기 때문에, <code>seccomp</code> 적용 전 초기에 포크해 둔 단일 Zygote 프로세스가 새 Windows 프로세스를 낳아 공유 세션 메모리(<code>win32k/session.cpp</code>)로 창·GDI·레지스트리 변경분을 나눈다. 그래픽은 Microsoft Direct3D 런타임이 <code>PocketNT</code> 디스플레이 드라이버를 로드해 폰의 Vulkan 드라이버로 직접 그리며, GPU가 없으면 WARP 소프트웨어 렌더러로 폴백한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">PocketNT 유저모드 NT 커널 &amp; ARM64/x64 실행 파이프라인</span>
                <span class="schematic-badge">No VM · seccomp SVC Trap · D3D11 over Vulkan</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Unmodified PE + MS DLLs</div>
                  <div class="schematic-desc">
                    <strong>ARM64 네이티브 / x64 via Prism</strong><br>
                    <code>boot.cpp</code> → PEB/TEB 구성<br>
                    <code>LdrInitializeThunk</code> 정품 로더 실행
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. User-Mode NT Kernel Trap</div>
                  <div class="schematic-desc">
                    <strong>seccomp <code>svc</code> 시그널 가로채기</strong><br>
                    Zygote 포크(<code>spawn.hpp</code>) &amp; 공유 세션<br>
                    v0.2.3 ARMv8.1 원자적 락 패치(40×↑)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Android Hardware Bridge</div>
                  <div class="schematic-desc">
                    <strong>Vulkan · AAudio · Linux Kernel</strong><br>
                    D3D11→Vulkan 드라이버 직결 렌더링<br>
                    저장공간·클립보드·네트워크 소켓 통합
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor-smartphone" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 &amp; Pixel 10 Pro 실기 구동 화면 — pocketnt.com</span>
              </div>
              <img src="../assets/images/demo_pocketnt_dec28.png" alt="PocketNT running Windows programs natively on Pixel 10 Pro Android" class="showcase-img">
              <p class="showcase-caption">
                ▲ pocketnt.com 공식 포털 및 실기 시연 화면. 별도 가상머신이나 루팅 없이 Android 12+ 기기에서 Windows 탐색기, 작업 관리자, PowerShell, 그리고 Prism 번역기를 탄 x64용 LibreOffice Calc·Audacity 4까지 구동하는 모습을 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 경계선: 클린룸 역공학과 '정품 이미지 직접 다운로드' 원칙
            </h3>
            <p>
              모바일 칩셋 성능이 데스크톱 턱밑까지 올라온 오늘날, 모바일과 PC를 가르는 마지막 장벽은 하드웨어가 아니라 OS 호환성과 앱 생태계의 장벽이었다. <code>PocketNT</code>는 그 장벽을 법적·기술적으로 가장 영리한 우회로로 뚫었다.
            </p>
            <ul>
              <li><strong>클린룸 구현 &amp; 무재배포 원칙:</strong> <code>PocketNT</code> 저장소 자체에는 Microsoft 코드가 단 한 줄도 포함되지 않는다. 공개된 구조체 레이아웃과 런타임 시스템 콜 관찰만으로 작성된 GPL-3.0 클린룸 구현이며, 실행에 필요한 Windows 11 파일(6.4GB)은 사용자가 앱 내에서 Microsoft 서버로부터 정품 약관 동의 후 직접 내려받도록 설계해 저작권 분쟁 소지를 원천 차단했다.</li>
              <li><strong>명확한 보안 경계 고지:</strong> 개발팀은 <code>PocketNT</code>가 Android 앱 샌드박스 권한 안에서만 돌 뿐 내부적으로 Windows 파일 권한이나 브라우저 샌드박스 격리를 완전히 강제하지는 못하므로 "신뢰할 수 없는 파일은 열지 말라"고 투명하게 경고한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 주머니 속 스마트폰이 '범용 PC 커널 호스트'가 되는 순간
            </h3>
            <p>
              아직 32비트 x86 앱 미지원(<code>0.2.5</code> 로드맵 예정)과 스토어 UWP 앱 제한이 남아 있지만, 안드로이드 폰 한 대가 가상머신의 벽을 허물고 데스크톱 NT 바이너리를 네이티브 프로세스로 품기 시작했다는 사실만으로도 의미는 막중하다.
            </p>
            <p>
              <strong><code>PocketNT</code></strong>는 이제 막 질문을 던지기 시작했다: 모바일 OS와 데스크톱 OS를 굳이 두 대의 기기로 나누어 들고 다녀야 할 이유가, 앞으로도 계속 남아 있을까?
            </p>

            <div class="project-links">
              <a href="https://pocketnt.com" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> PocketNT 공식 사이트
              </a>
              <a href="https://youtu.be/5ws9RY33JBY" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/everettjf/PocketNT" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
