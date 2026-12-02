# -*- coding: utf-8 -*-
# Story 4: mxhm11cr/WSM (Windows Subsystem for macOS)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] mxhm11cr/WSM : Windows Subsystem for macOS        -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_wsm.jpg" alt="mxhm11cr/WSM Windows Subsystem for macOS Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="layers" style="width:12px;height:12px;fill:#fff;"></i> STORY #4 · OS VIRTUALIZATION</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🪟 14시간 만에 ★692(48.7★/h) · Metal vGPU 지원 · 웜 실행 1.4초 · WSL처럼 macOS 앱을 개별 창으로 띄운다</span>
              <span class="platform-tag">GitHub New &amp; C++ Hypervisor</span>
              <span class="platform-tag">mxhm11cr / WSM</span>
            </div>

            <h2 class="article-headline">
              "윈도우 바탕화면 위에 Safari와 Mac App Store가 네이티브 창처럼 뜬다" — <code>Windows Subsystem for macOS (WSM)</code>
            </h2>

            <div class="article-subheadline">
              WSL(WSLg)이 리눅스 GUI 앱을 윈도우 작업표시줄에 녹여냈듯, WHP 하이퍼바이저·Metal 가상 GPU·개별 창 컴포지터(<code>wsm-compositor</code>)를 결합해 macOS Tahoe 26 앱을 윈도우 데스크톱 개별 창으로 포워딩하는 C++ 런타임 <code>WSM v0.2.1</code>
            </div>
            <p class="article-snippet">
              그동안 윈도우 PC에서 macOS 앱을 돌리려면 무거운 전체 화면 가상머신(VM) 창 안에 갇히거나 해킨토시 부트로더와 씨름해야 했습니다. 공개 14시간 만에 <strong>692스타</strong>를 모으며 급상승한 <strong><code>mxhm11cr/WSM</code></strong>은 백그라운드 macOS 런타임을 윈도우 하이퍼바이저 플랫폼(WHP) 위에서 관리하면서, 각 macOS 앱 창과 Metal GPU 가속, 공유 클립보드, 작업표시줄 아이콘을 윈도우 데스크톱으로 직접 통합합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 전체 화면 VM 박스를 부수고 윈도우 작업표시줄로 걸어 나온 macOS
            </h3>
            <p>
              윈도우 11 데스크톱의 탐색기에서 <code>.dmg</code>나 <code>.pkg</code> 설치 파일을 더블클릭한다. 몇 초 뒤 바탕화면 한가운데 낯익은 macOS Safari와 Mac App Store 창이 별도의 윈도우 작업표시줄 아이콘을 달고 독립된 창으로 뜬다. 뒤편에는 검은색 VMware 콘솔이나 20년 전 맥 데스크톱 배경화면조차 보이지 않는다.
            </p>
            <p>
              오늘 C++ 커뮤니티와 깃허브 신규 저장소 랭킹을 휩쓴 <strong><code>mxhm11cr/WSM</code>(Windows Subsystem for macOS, v0.2.1)</strong>의 풍경이다. 마이크로소프트의 WSL(Windows Subsystem for Linux)에서 영감을 받아 탄생한 이 프로젝트는 <strong>콜드 부팅 47~49초, 유휴 상태 재개 후 앱 실행 약 2.5초, 웜 앱 실행 첫 화면 표시 1.4~2.4초</strong>라는 실측 성능과 함께 압축 런타임 디스크 18.7 GB 구성을 공개하며 14시간 만에 약 700명의 개발자를 끌어모았다.
            </p>

            <div class="editorial-quote">
              <p>
                "WSL이 리눅스 앱에 했던 것처럼, WSM은 백그라운드에서 가상화된 macOS 런타임을 관리하고 지원 앱들을 <strong>윈도우 앱들과 나란히 개별 창으로 제시</strong>한다. 유휴 시 런타임을 일시 중지했다가 필요할 때 즉시 재개할 수 있다."
              </p>
              <small>— mxhm11cr/WSM 프로젝트 공식 README (v0.2.1 · 14.2h 만에 ★692)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 개발자들은 'OS 경계의 투명화(Seamless Window Forwarding)'에 열광하는가
            </h3>
            <p>
              크로스플랫폼 시대가 열렸다고는 하지만 iOS/macOS 전용 빌드 검증, Safari 웹 렌더링 디버깅, 맥 전용 네이티브 툴체인을 확인하기 위해 윈도우 엔지니어들은 여전히 값비싼 보조 맥 미니를 책상 밑에 두거나 느린 원격 VNC 화면에 의존해 왔다.
            </p>
            <p>
              <code>WSM</code>이 겨냥한 급소는 단순 가상화가 아니라 <strong>'WSL급 UX 통합'</strong>이다. 시작 메뉴와 바탕화면 바로가기를 자동 생성하고, 윈도우 드라이브 접근과 공유 클립보드, 키보드 매핑(Command ↔ Ctrl/Win), 심지어 가상 GPU를 통한 <strong>Metal 지원</strong>까지 게스트 macOS Tahoe 26 런타임에 꽂아 넣어 OS 전환의 심리적·물리적 마찰을 지워버렸다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: WHP 하이퍼바이저 × <code>wsm-compositor</code> × 게스트 에이전트 브리지
            </h3>
            <p>
              <code>mxhm11cr/WSM</code> 저장소의 C++·Objective-C 소스 트리(<code>src/wsm-core</code>, <code>wsm-runtime</code>, <code>wsm-compositor</code>, <code>wsm-guest-agent</code>)는 호스트와 게스트를 촘촘한 RPC·컴포지터 파이프라인으로 엮어낸다:
            </p>
            <ul>
              <li><strong>호스트 런타임 &amp; WHP 검증(<code>wsm-core</code> / <code>wsm-runtime</code>):</strong> 윈도우 10(21H2+)·11 x64 환경의 하드웨어 가상화 및 Windows Hypervisor Platform(WHP) 가용성을 사전 점검한 뒤 백그라운드 macOS 런타임의 수명주기를 제어한다. 최근 커밋에서도 QMP ASCII 타이핑 신뢰성과 macOS Tahoe 디스크 검증, WHP 사전 체크를 집중 보강했다.</li>
              <li><strong>개별 창 포워딩 컴포지터(<code>wsm-compositor</code>):</strong> 게스트 macOS 데스크톱 전체를 한 장의 비트맵으로 송출하는 대신, 게스트 측 에이전트(<code>wsm-guest-agent</code>)가 실행 중인 개별 앱 창의 좌표·버퍼·상태를 추적해 호스트 <code>wsm-compositor</code>로 전달한다. 호스트는 이를 독립된 Win32 창과 작업표시줄 아이콘으로 렌더링하고 입력 이벤트를 역방향으로 주입한다.</li>
              <li><strong>Metal vGPU &amp; 통합 런처(<code>wsm-manager</code>):</strong> macOS 이미지를 내장 배포하지 않고 초기 설정 마법사가 애플 서버에서 직접 내려받도록 설계됐으며, 가상 GPU를 통해 Metal 그래픽 API 가속을 노출한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">mxhm11cr/WSM 백그라운드 macOS 런타임 및 개별 창 컴포지터 구조</span>
                <span class="schematic-badge">Windows 11 WHP · macOS Tahoe 26 · Warm Launch 1.4~2.4s</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Windows Host &amp; Manager</div>
                  <div class="schematic-desc">
                    <code>wsm-manager</code> 앱 라이브러리·<code>.dmg/.pkg</code> 연결<br>
                    시작 메뉴 바로가기 · 공유 클립보드 · 드라이브 마운트<br>
                    작업표시줄 독립 아이콘 및 Win32 입력 포워딩
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Service &amp; Compositor</div>
                  <div class="schematic-desc">
                    <code>wsm-runtime</code>: 유휴 시 일시정지 / 2.5초 재개<br>
                    <code>wsm-compositor</code>: 개별 앱 창 프레임 버퍼 합성<br>
                    WHP 하이퍼바이저 + Metal 가상 GPU 가속 브리지
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. macOS Guest Runtime</div>
                  <div class="schematic-desc">
                    <code>wsm-guest-agent</code>: 앱 창 추적 및 세션 중계<br>
                    macOS Tahoe 26 환경(압축 디스크 18.7 GB)<br>
                    Safari·Mac App Store 등 웜 실행 <strong>1.4~2.4초</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — mxhm11cr/WSM v0.2.1 공식 저장소 및 C++·Objective-C 아키텍처</span>
              </div>
              <img src="../assets/images/demo_wsm.png" alt="mxhm11cr/WSM GitHub Repository and v0.2.1 Release" class="showcase-img">
              <p class="showcase-caption">
                ▲ mxhm11cr/WSM 저장소 실화면. C++(77.2%)와 Objective-C(2.2%) 기반으로 Windows 10/11 x64 위에서 macOS Tahoe 26 앱들을 개별 창으로 띄우며, 14시간 만에 692스타와 v0.2.1 릴리스를 기록했다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: Apple EULA의 벽과 '하드웨어 락인'의 균열
            </h3>
            <p>
              기술적 매력을 넘어 <code>WSM</code>이 던지는 가장 날카로운 파장은 역시 <strong>애플의 플랫폼 독점 정책과 EULA(최종 사용자 사용권 계약)</strong> 정면 충돌 가능성이다.
            </p>
            <ul>
              <li><strong>OS 이미지를 빼고 코드만 배포한 방어 전략:</strong> <code>WSM</code>은 저작권이 걸린 macOS 복구 이미지를 패키지 내부에 동봉하지 않고 설치 마법사가 애플 공식 경로에서 내려받도록 분리했다. 또한 어제 Take-Two의 DMCA 칼바람을 맞았던 게임 호환 레이어(<code>VIctory</code>) 사례와 달리 커널/바이너리 에셋을 재배포하지 않는 가상화 오케스트레이션 구조다.</li>
              <li><strong>남은 법적·기술적 한계:</strong> 그럼에도 애플의 macOS 소프트웨어 라이선스는 '애플 브랜드 하드웨어(Mac)'가 아닌 비-애플 x86 PC에서의 가상화 구동을 엄격히 금지하고 있다. 또한 저장소 내 명확한 오픈소스 라이선스 파일이 아직 명시되지 않았고, 앱별 호환성과 x64-ARM64 전환기 macOS Tahoe의 장기 지원 여부는 리스크로 남아 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 운영체제가 '성채'에서 '백그라운드 런타임'으로 격하되는 순간
            </h3>
            <p>
              불과 10년 전만 해도 데스크톱 운영체제를 바꾼다는 것은 디스크를 밀고 재부팅해야 하는 일대 사건이었다. WSL이 리눅스를 윈도우 속 작은 서브시스템으로 흡수한 데 이어, 이제 개발자 커뮤니티는 macOS조차 하나의 '백그라운드 창 포워딩 서비스'로 길들이려 한다.
            </p>
            <p>
              하드웨어 제조사가 소프트웨어로 세워둔 국경선이 하이퍼바이저와 컴포지터 코드 몇만 줄 앞에서 이토록 빠르게 흐려진다면, 미래의 PC 사용자에게 '내가 지금 어떤 OS를 쓰고 있는가'라는 질문 자체가 구시대의 유물이 될지도 모른다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=WSM+Windows+Subsystem+for+macOS+github" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/mxhm11cr/WSM" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
