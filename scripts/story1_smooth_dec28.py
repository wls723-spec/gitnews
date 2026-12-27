# -*- coding: utf-8 -*-
# Story 1: fursonek/smooth (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] fursonek/smooth : COVER STORY                     -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_smooth_dec28.jpg" alt="Smooth Rust Windows 11 Shell Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 72시간 만에 ★8,596 (118.9★/h · GPL-3.0) · v0.6.0</span>
              <span class="platform-tag">Rust + DirectComposition / Windows 11 Shell</span>
              <span class="platform-tag">fursonek / smooth</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"작업 표시줄과 시작 메뉴를 통째로 뜯어고치다" : 브라우저 엔진 없이 순수 Rust와 Windows 컴포지터로 빚은 유리 알약 셸 <code>Smooth</code></span>
            </h2>

            <div class="article-subheadline">
              단 4.2MB 단일 실행 파일 · 120ms 기동 · 25MB 메모리 — WebView2·백그라운드 서비스·계정 없이 AI 요금제 잔여 링과 실시간 창 미리보기까지 품은 데스크톱 혁명
            </div>
            <p class="article-snippet">
              크리스마스 이브(12월 24일)에 조용히 공개된 지 단 사흘 만에 <strong>8,596스타</strong>(시간당 +118.9★)를 쓸어 담은 Rust 프로젝트 <strong><code>fursonek/smooth</code></strong>가 Windows 개발자 생태계를 뒤흔들고 있습니다. React Native와 WebView2, XAML 아일랜드가 뒤엉켜 수백 MB를 삼키던 Windows 11 기본 셸을 단 <strong>4.2MB</strong> 네이티브 바이너리로 대체하면서도, 시스템 파일을 단 한 줄도 건드리지 않는 가드 프로세스 안전장치까지 갖춰 "진짜 OS 엔지니어링이란 무엇인가"를 증명해 보였습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 4.2MB 바이너리 하나가 Windows 11의 10년 묵은 UI 부채를 비웃다
            </h3>
            <p>
              Windows 11에서 <kbd>Win</kbd> 키를 누르거나 작업 표시줄 오른쪽의 빠른 설정을 열 때마다 개발자들이 느끼는 미묘한 박자는 우연이 아니다. 오늘날 데스크톱 OS의 셸(Shell)은 순수 그래픽 레이어 위에 웹 기반 추천 피드, XAML 프로세스, 백그라운드 텔레메트리, 그리고 계정 동기화 데몬이 겹겹이 얹힌 거대한 복합체가 됐다. 시작 메뉴를 띄우는 데만 수백 메가바이트의 RAM이 묶이고, 클릭과 시각적 반응 사이에는 어김없이 반 박자의 지연이 끼어든다.
            </p>
            <p>
              12월 24일 공개되어 연휴 기간 내내 GitHub 트렌딩 최상단을 휩쓴 <strong><code>fursonek/smooth</code></strong>는 그 무거운 성채를 단 하나의 <strong>4.2MB</strong>짜리 <code>smooth.exe</code>로 대체한다. 12월 26일 배포된 <code>v0.6.0</code>은 한국어를 포함한 16개 언어를 품은 채, 작업 표시줄·시작 메뉴·<code>Alt+Tab</code>·빠른 설정·클립보드 히스토리(<code>Win+V</code>)를 브라우저 엔진이나 백그라운드 서비스 없이 통째로 다시 썼다. 심지어 <code>smooth --try</code> 명령으로 기존 Windows 작업 표시줄 옆에 나란히 띄워 보고 마음에 들지 않으면 흔적 없이 닫을 수도 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>Smooth는 작업 표시줄, 시작 메뉴, Alt+Tab, 빠른 설정을 대체한다. Rust로 작성된 단일 네이티브 프로그램이며, Windows 자체가 사용하는 컴포지터로 직접 그린다. 브라우저 엔진도, 백그라운드 서비스도, 계정도 없다.</strong>"
              </p>
              <small>— fursonek/smooth 공식 선언 및 <code>docs/DESIGN.md</code> 아키텍처 원칙</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 8,500명의 개발자가 '예쁜 작업 표시줄'이 아니라 '컴포지터 셸'에 열광하는가
            </h3>
            <p>
              과거에도 Windows 작업 표시줄을 꾸미는 서드파티 툴은 많았다. 그러나 대부분은 DLL 인젝션으로 <code>explorer.exe</code> 내부에 기생하다가 Windows 누적 업데이트가 뜨면 화면을 까맣게 먹통으로 만들거나, 반대로 Electron·웹뷰로 화려한 독(Dock)을 흉내 내다가 500MB 메모리를 잡아먹고 60Hz 프레임 드랍을 일으켰다.
            </p>
            <p>
              <code>Smooth</code>가 단 사흘 만에 폭발적인 지지를 얻은 이유는 <strong>"절대 작업 표시줄을 잃어버리지 않는 시스템 안전성"</strong>과 <strong>"AI 코딩 시대에 맞춘 워크플로우"</strong>를 동시에 잡았기 때문이다. 중앙의 유리 알약(The Pill)은 재생 중인 음악 파형과 타이머, 2FA 로그인 코드 자동 복사, 방금 찍은 스크린샷 드래그 보관은 물론, <code>T3 Code</code>·<code>Claude Code</code>·<code>Codex</code>의 로컬 잔여 한도를 읽는 원형 링과 에이전트 승인 알림까지 품었다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 2-윈도우 컴포지터 모델과 <code>GetMessageW</code> 제로 폴링 설계
            </h3>
            <p>
              <code>docs/DESIGN.md</code>에 공개된 <code>Smooth</code>의 내부 구조는 6개 Rust 크레이트(<code>motion</code>·<code>shapes</code>·<code>compose</code>·<code>core</code>·<code>platform</code>·<code>shell</code>)로 철저히 분리되어 있으며, 3가지 엔지니어링 원칙 위에서 돌아간다:
            </p>
            <ul>
              <li><strong>1) 리다이렉션 비트맵 없는 2-윈도우 구조:</strong> 각 모니터마다 화면 전체를 덮는 한 쌍의 창만 둔다. <code>showing</code> 창은 클릭을 모두 통과시키며 Windows 네이티브 컴포지터 비주얼 트리를 직접 들고 있고, 보이지 않는 <code>input</code> 창은 아일랜드·패널 영역만 히트 테스트 영역으로 잘라낸다. 덕분에 중앙 알약이 홈 패널로 커질 때도 창 크기를 재할당(Resize)할 필요 없이 컴포지터가 모니터 주사율 그대로 스프링 애니메이션을 밀어낸다.</li>
              <li><strong>2) <code>GetMessageW</code> 완전 이벤트 기반 대기:</strong> 아무 일도 일어나지 않을 때는 CPU 프레임 루프를 돌리지 않고 커널 메시지 큐에서 완전히 잠든다. CPU·메모리·디스크 아일랜드가 켜져 있을 때도 16코어 Ryzen 7 9800X3D 기준 유휴 점유율은 <strong>1개 코어의 0.4~0.9%</strong>, 메모리 점유율은 단일 1080p 화면 기준 <strong>25MB</strong>(트리플 모니터 37MB)에 불과하다.</li>
              <li><strong>3) 1MB 미만 가드 프로세스 안전장치:</strong> <code>Smooth</code>는 타 프로세스에 게스트 코드를 주입하지 않으며 시스템 파일을 수정하지 않는다. 시작 직전 기존 작업 표시줄 상태를 기록해 두고 <strong>1MB 미만</strong>의 초소형 감시 프로세스가 곁에서 대기하다가, 크래시나 강제 종료가 발생하면 그 즉시 Windows 작업 표시줄을 원상 복구한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Smooth 6-Crate 네이티브 컴포지터 &amp; 가드 프로세스 아키텍처</span>
                <span class="schematic-badge">4.2MB Binary · 120~150ms Boot · 25MB RAM</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Pure Logic &amp; Springs</div>
                  <div class="schematic-desc">
                    <strong>motion · shapes · core</strong><br>
                    언제든 중단 가능한 스프링 물리<br>
                    배경화면 팔레트 추출 &amp; OS 독립 테스트
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Windows Compositor Layer</div>
                  <div class="schematic-desc">
                    <strong>compose · showing / input</strong><br>
                    DirectComposition 글래스 &amp; 실시간 썸네일<br>
                    <code>GetMessageW</code> 대기 (유휴 CPU 0.4~0.9%)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Guard &amp; AI Pill Ecosystem</div>
                  <div class="schematic-desc">
                    <strong>&lt;1MB Watchdog + Local AI Rings</strong><br>
                    종료 즉시 작업 표시줄 자동 복구<br>
                    Claude Code·Codex·T3 Code 잔여량 추적
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 &amp; 글래스 아일랜드 UI 프리뷰 — github.com/fursonek/smooth</span>
              </div>
              <img src="../assets/images/demo_smooth_dec28.png" alt="Smooth Windows 11 Rust shell glass islands and pill preview" class="showcase-img">
              <p class="showcase-caption">
                ▲ fursonek/smooth 공식 저장소에 공개된 데스크톱 셸 프리뷰. 배경화면 색상을 실시간으로 머금은 반투명 글래스 아일랜드와 중앙 알약(음악 파형·알림·빠른 설정·시작 메뉴)이 Windows 네이티브 컴포지터 위에서 120~150ms 만에 기동한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; OS 철학의 충돌: GPL-3.0 셸과 MIT UI 코어의 분리
            </h3>
            <p>
              빅테크 OS 벤더들은 오랫동안 "데스크톱 셸은 OS의 일부이므로 서드파티가 대체할 수 없다"는 전제 위에서 작업 표시줄 광고, 추천 앱, 계정 강제 연동, 그리고 WebView2 기반 무거운 위젯을 밀어 넣어 왔다. <code>Smooth</code>는 관리자 권한도, 시스템 파일 패치도 없이 공개 컴포지터 API만으로 그 전제를 정면 반박한다.
            </p>
            <ul>
              <li><strong>라이선스 듀얼 구조:</strong> 셸 본체(<code>core</code>, <code>platform</code>, <code>shell</code>)는 <strong>GPL-3.0</strong>으로 공개해 파생 배포 시 소스 공개를 의무화하되, 순수 물리·색상·컴포지터 추상화 크레이트인 <code>motion</code>·<code>shapes</code>·<code>compose</code>는 <strong>MIT 또는 Apache-2.0</strong>으로 별도 개방해 다른 Rust 데스크톱 앱들이 그대로 가져다 쓸 수 있도록 생태계를 열었다.</li>
              <li><strong>로컬 프라이버시 원칙:</strong> 텔레메트리가 전혀 없으며, 비밀번호 관리자가 비공개로 표시한 클립보드 항목은 자동 제외된다. GitHub 버전 체크 외에 날씨(Open-Meteo), <code>.ics</code> 캘린더, 커스텀 JSON AI 한도 URL은 사용자가 직접 켤 때만 네트워크를 탄다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 4.2MB가 증명한 '네이티브의 복수'
            </h3>
            <p>
              하드웨어가 빨라졌다는 핑계로 수백 메가바이트짜리 웹 런타임을 OS 바닥에 깔아 두던 시대에, <code>Smooth</code>는 마치 1990년대 어셈블리 장인들처럼 "고작 작업 표시줄 하나 띄우는 데 25MB면 충분하다"는 사실을 묵직한 코드로 증명했다.
            </p>
            <p>
              <strong><code>Smooth</code></strong>가 던지는 질문은 단순하지만 서늘하다: 우리가 매일 수십 번씩 누르는 시작 메뉴가 느렸던 이유는 정말 컴퓨터가 느려서가 아니라, 만든 이들이 가볍게 만들 이유를 잃었기 때문이 아니었을까?
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=fursonek+smooth+windows+11+rust+shell" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/fursonek/smooth" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
