# -*- coding: utf-8 -*-
# Story 1: tiann/iDroid (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] tiann/iDroid : COVER STORY                        -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_idroid.jpg" alt="iDroid Native iOS User Space on Unrooted Android Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 GitHub 공개 9.9시간 만에 ★1,252 폭발 (126.7★/h) · v0.1</span>
              <span class="platform-tag">GitHub Early Rocket</span>
              <span class="platform-tag">tiann / iDroid</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"루팅도 에뮬레이터도 없이 안드로이드폰에서 순정 iOS 27.2.1이 부팅됐다" — XNU 커널 호환 레이어로 애플 성벽을 뚫은 <code>iDroid</code></span>
            </h2>

            <div class="article-subheadline">
              KernelSU 창시자 tiann이 공개한 ARM64 네이티브 iOS 유저스페이스 실행기: Linux seccomp으로 <code>svc #0x80</code> 시스템콜을 가로채 200여 개 데몬과 SpringBoard를 안드로이드 앱 샌드박스 안에서 구동하다
            </div>
            <p class="article-snippet">
              그동안 안드로이드에서 iOS를 돌린다는 상상은 거대한 QEMU 전가상화나 탈옥·커널 패치의 영역으로만 치부되었습니다. 그러나 공개 9.9시간 만에 별 <strong>1,252개</strong>와 포크 <strong>254개</strong>를 쓸어 담은 <strong><code>tiann/iDroid</code></strong>(<code>v0.1</code>)는 Apple 펌웨어를 단 1바이트도 번들링하지 않은 채, 안드로이드 arm64 CPU 위에서 <strong>CPU 에뮬레이션과 하이퍼바이저 없이</strong> iOS 27.2.1의 <code>launchd</code>와 <code>SpringBoard</code> 홈 화면을 일반 앱 내부에서 그대로 부팅해 냈습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 11GB의 애플 순정 IPSW가 안드로이드 앱 데이터 폴더에서 깨어나는 순간
            </h3>
            <p>
              일반적인 안드로이드 스마트폰에 <code>iDroid-v0.1.apk</code>를 설치하고 실행하면, 기기는 루트 권한을 요구하지도, 부트로더 언락을 묻지도 않는다. 초기 설정 마법사(<code>SetupActivity</code>)가 Armv8.3(LSE·RCpc·JSCVT·PAuth) 지원과 Linux 커널 5.13+, 8GB 메모리, 50GB 여유 공간을 확인한 뒤 사용자가 안드로이드 13+의 유령 프로세스(phantom processes, 기본 32개) 제한만 풀어주면 곧바로 애플 공식 CDN 서버에서 iPhone14,7용 <strong>iOS 27.2.1(24B156)</strong> 펌웨어의 3대 핵심 파트(디바이스 트리, System 볼륨, OS Cryptex 약 11GB)를 HTTP 레인지 재개 다운로드로 받아온다.
            </p>
            <p>
              약 2분간 Go 기반 전처리기 <code>fwprep</code>이 APFS 이미지를 풀어 <code>dyld</code> 공유 캐시를 준비하고 나면, 마침내 검은 화면 중앙에 사과 로고가 떠오르고 수십 초 뒤 익숙한 <strong>iOS <code>SpringBoard</code> 홈 화면</strong>이 안드로이드 화면 위에 펼쳐진다. KernelSU로 안드로이드 루팅 생태계의 표준을 바꿨던 개발자 <code>tiann</code>이 12월 9일 밤 기습 공개한 <strong><code>tiann/iDroid</code></strong>는 불과 9.9시간 만에 시간당 <strong>126.7개</strong>의 스타가 쏟아지며 모바일 시스템 엔지니어링 커뮤니티를 발칵 뒤집어 놓았다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>CPU 에뮬레이션도 하이퍼바이저도 없다.</strong> <code>iDroid</code>는 수정되지 않은 순정 iOS 유저스페이스—<code>launchd</code>와 약 200개의 데몬, <code>backboardd</code>, <code>SpringBoard</code>—를 안드로이드 기기의 arm64 CPU 위에서, <strong>루트 권한 없는 평범한 앱 안에서 네이티브로 실행</strong>한다."
              </p>
              <small>— tiann / iDroid 공식 아키텍처 명세 (v0.1 Release Notes &amp; README)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "가상 머신"이 아닌 "커널 인격 레이어(Kernel Personality)"가 갖는 파괴력
            </h3>
            <p>
              모바일 OS 간 크로스 부팅 시도는 늘 '성능'과 '법적 저작권'이라는 두 개의 벽에 부딪혀 좌초했다. QEMU 에뮬레이터나 KVM 가상화를 얹으면 명령어 변환 오버헤드로 배터리가 녹아내리거나 비루팅 기기에서 KVM 접근 자체가 차단된다. 반대로 커스텀 ROM이나 개조 펌웨어를 배포하는 순간 애플 저작권 침해의 직격탄을 맞는다.
            </p>
            <p>
              <strong><code>iDroid</code></strong>가 선택한 해법은 리눅스 세계에서 Wine이 Windows 바이너리를 돌리고 Darling이 macOS를 돌리던 <strong>시스템콜 변환 호환 레이어</strong>를 모바일 Arm64 실리콘과 최신 iOS 27.2.1에 적용한 것이다. iOS와 안드로이드는 이미 같은 ARM64 명령어 집합(ISA)을 사용한다. 즉, iOS 바이너리의 일반 연산 명령어는 안드로이드 CPU가 아무 번역 없이 네이티브 속도로 직접 실행할 수 있으며, 오직 커널을 호출하는 순간(<code>svc #0x80</code>)만 XNU의 언어를 Linux의 언어로 통역해 주면 된다는 제1원리에 도달한 것이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>seccomp</code> <code>svc #0x80</code> 트랩, 공유 메모리 Mach IPC, 그리고 Metal→Vulkan 브릿지
            </h3>
            <p>
              <code>iDroid</code> 내부의 가상 XNU 커널인 <code>ikernel</code>이 200여 개 iOS 데몬을 속여 홈 화면까지 부팅시키는 메커니즘은 4단계 정밀 공학의 결정체다:
            </p>
            <ul>
              <li><strong><code>seccomp</code> 명령어 주소 키 기반 <code>svc #0x80</code> 트랩 &amp; <code>ikernel</code>:</strong> Linux 커널과 XNU 커널은 ARM64에서 똑같이 <code>svc</code> 트랩을 쓰지만 시스템콜 번호와 규약이 완전히 다르다. <code>ikernel</code>은 게스트 iOS 코드가 내리는 모든 <code>svc #0x80</code> 호출을 호출 명령어 주소 기준으로 <code>seccomp</code> 필터로 가로챈 뒤, BSD 시스템콜, Mach 트랩, Mach IPC(포트·권한·메시지·MIG 커널 객체 요청), <code>kqueue/kevent</code>, <code>pthread</code> 워크큐, IOKit 요청으로 직접 응답한다.</li>
              <li><strong>1 iOS 프로세스 = 1 Linux <code>fork</code> 프로세스 &amp; 공유 메모리 아레나:</strong> 각각의 iOS 데몬은 별도 스레드 에뮬레이션이 아니라 실제 Linux <code>fork</code> 프로세스로 생성되어 앱 UID와 샌드박스 내부에서 실행된다. 이들 프로세스가 공유해야 하는 XNU 커널 상태(Mach 포트, 메시지 큐, 프로세스 테이블)는 단일 공유 메모리 아레나(Shared Memory Arena) 위에서 동기화된다.</li>
              <li><strong><code>fwprep cache</code> 오프라인 바이너리 전처리 &amp; PAC 해제:</strong> 첫 부팅 전 <code>tools/fwprep</code>(Go 작성, <code>libfwprep.so</code>)이 AEA 암호화 아카이브와 APFS 이미지에서 시스템 볼륨을 풀고, <code>dyld</code> 공유 캐시를 슬라이드 0 기준으로 재배치(rebase)하며 스레드 포인터 읽기 명령어를 재작성한다. <code>arm64e</code> 포인터 인증(PAC) 키는 비활성화해 서명된 포인터를 일반 포인터처럼 처리한다.</li>
              <li><strong>디바이스 트리 기반 IOKit 합성 &amp; <code>reims-vgpu</code> Metal→Vulkan 파이프라인:</strong> 하드웨어를 에뮬레이션하는 대신 폰 자신의 디바이스 트리로 IOKit 레지스트리를 구축한다. 화면은 Core Animation 소프트웨어 렌더러 또는 <code>reims-vgpu</code>를 거쳐 iOS Metal 호출을 안드로이드 Vulkan으로 직결하는 GPU 가속 경로를 타며, 소리는 iOS 오디오 서버에 서드파티 드라이버 형태로 로드되는 자체 <code>guest/audio</code>가 믹싱해 <code>ikernel</code>로 넘긴다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">iDroid Zero-Emulator XNU 호환 파이프라인 (Android User Space → iOS 27.2.1)</span>
                <span class="schematic-badge">No Root · No KVM · ARM64 Native · reims-vgpu</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. fwprep &amp; dyld Cache Prep</div>
                  <div class="schematic-desc">
                    Apple CDN서 11GB IPSW 직접 수신<br>
                    AEA/APFS 해제 및 <strong>dyld 슬라이드 0 재배치</strong><br>
                    스레드 포인터 재작성 · PAC 키 오프
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. seccomp svc #0x80 &amp; ikernel</div>
                  <div class="schematic-desc">
                    ARM64 명령어 네이티브 실행 + <strong>seccomp 트랩</strong><br>
                    BSD Syscall · Mach IPC · MIG · kqueue 통역<br>
                    <strong>공유 메모리 아레나</strong>로 Linux <code>fork</code> 프로세스 연결
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. SpringBoard &amp; Metal→Vulkan</div>
                  <div class="schematic-desc">
                    <code>launchd</code> + 200여 데몬 + <code>SpringBoard</code> 부팅<br>
                    디바이스 트리 IOKit · HID 터치 · <code>guest/audio</code><br>
                    <strong>reims-vgpu</strong> 경유 Metal → Vulkan GPU 가속
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="smartphone" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 포털 및 실행 아키텍처 실화면 — iDroid (idroid.run)</span>
              </div>
              <img src="../assets/images/demo_idroid.png" alt="iDroid Official Demo and Architecture Portal" class="showcase-img">
              <p class="showcase-caption">
                ▲ tiann/iDroid 공식 웹사이트(idroid.run) 실화면. 애플 바이너리를 전혀 포함하지 않고 사용자 기기가 직접 순정 iOS 27.2.1 IPSW를 내려받아 안드로이드 비루팅 앱 샌드박스 내부에서 SpringBoard까지 네이티브 부팅하는 구조를 안내하고 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 하드웨어 수직 통합의 균열과 <em>Sega v. Accolade</em>
            </h3>
            <p>
              <code>iDroid</code>가 던지는 충격은 기술적 경이로움 너머 모바일 플랫폼 독점 구조의 심장부를 겨눈다:
            </p>
            <ul>
              <li><strong>애플 바이너리 Zero-Bundling과 클린룸 호환성 판례:</strong> 과거 iOS 시뮬레이터나 비공식 포팅 프로젝트들이 법적 분쟁에 휘말린 주원인은 애플 저작물 재배포였다. 반면 <code>iDroid</code>는 저장소 내에 애플 소프트웨어·코드·에셋을 단 한 줄도 포함하지 않으며, 호환성 확보를 위한 시스템콜 인터페이스 구현은 미 연방항소법원의 <em>Sega v. Accolade</em> 및 <em>Sony v. Connectix</em> 상호운용성 페어 유즈 법리를 정조준한다. (다만 <code>README</code>는 다운로드한 IPSW 이용에 따른 애플 라이선스 준수 책임은 사용자 본인에게 있음을 명시한다.)</li>
              <li><strong>아직 남은 초기 빌드(v0.1)의 과제와 하드웨어 락인 해체:</strong> 현재 <code>iDroid</code>는 Work in Progress 상태로 50GB라는 막대한 저장 공간, 안드로이드 <code>phantom processes</code> 제한 해제, 일부 기기별 GPU 호환성 제약이 남아 있다. 그럼에도 안드로이드 디바이스가 <code>App Store</code>나 <code>iOS</code> 전용 생태계를 물리적 기기 교체 없이 네이티브 속도로 품을 수 있다는 사실 자체가, "iOS는 오직 아이폰 실리콘 위에서만 돈다"는 애플의 수십조 원짜리 하드웨어 해자에 균열을 내는 신호탄이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: OS의 주인은 실리콘을 제조한 회사가 아니라, 그 위에서 커널을 다시 쓰는 엔지니어다
            </h3>
            <p>
              KernelSU로 안드로이드 커널 공간을 재정의했던 개발자는 이제 리눅스 유저스페이스 안에 또 하나의 XNU 커널 인격을 세워 iOS의 문을 두드렸다.
            </p>
            <p>
              <strong><code>tiann/iDroid</code></strong>는 에뮬레이터의 시대가 저물고 <strong>이종 OS 간 네이티브 ABI 통역의 시대</strong>가 열렸음을 알리는 <code>v0.1</code> 선언문이다. <strong>주머니 속 안드로이드폰이 원한다면 언제든 iOS를 한 겹의 앱처럼 띄워 올릴 수 있는 날</strong>, 스마트폰 플랫폼의 절대 국경선은 더 이상 실리콘 위에 그어지지 않는다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=tiann+iDroid+iOS+on+Android+native" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://idroid.run/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (idroid.run)
              </a>
              <a href="https://github.com/tiann/iDroid" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
