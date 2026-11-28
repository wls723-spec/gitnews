# -*- coding: utf-8 -*-
# Story 3: pithings/unkernel (unkernel.dev)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] pithings/unkernel : Real Linux Compiled to Wasm   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_unkernel.jpg" alt="Real Linux Kernel Compiled to WebAssembly in Browser Tab Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · SYSTEMS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🐧 HN 559점 · ★3,431 · 브라우저에서 1.7초 만에 부팅되는 진짜 Linux 커널</span>
              <span class="platform-tag">Hacker News &amp; WebAssembly OS</span>
              <span class="platform-tag">pithings / unkernel</span>
            </div>

            <h2 class="article-headline">
              "에뮬레이터 껍데기가 아니다, 커널 자체를 WebAssembly로 컴파일했다" — 브라우저 탭 안에서 진짜 <code>fork</code>·<code>ext4</code>·Debian을 돌리는 'Unkernel'
            </h2>

            <div class="article-subheadline">
              가상 하드웨어 전체를 흉내 내느라 느려터졌던 기존 웹 VM의 한계를 깨고, Linux 7.x 커널(MMU·<code>epoll</code>·<code>overlayfs</code>·TCP/IP)을 단일 Wasm 모듈로 컴파일해 시스템 콜 170ns·<code>fork</code> 60μs 속도로 ARM64 Debian·Alpine을 구동하는 브라우저 리눅스 (GPL-2.0)
            </div>
            <p class="article-snippet">
              웹 브라우저 안에서 리눅스를 띄운다는 아이디어는 오래되었지만, x86 CPU와 PCI 버스·디스크 컨트롤러까지 모두 자바스크립트로 에뮬레이션하는 탓에 부팅에만 수십 초가 걸리곤 했습니다. 푸야 파르사(Pooya Parsa)가 공개한 <strong><code>pithings/unkernel</code></strong>은 발상을 완전히 뒤집었습니다. 사용자 공간(ARM64 바이너리)만 내장 JIT 에뮬레이터(<code>kwemu</code>)로 돌리고, <strong>Linux 7.x 커널 본체는 아예 <code>arch/wasm</code> 타깃의 네이티브 WebAssembly로 컴파일</strong>했습니다. 그 결과 브라우저에서 단 3.6MiB 커널을 내려받아 2초 이내에 실제 Debian GNU/Linux 13 셸로 부팅합니다(HN <strong>559점</strong>·★<strong>3,431</strong>).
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
              <i data-lucide="flame"></i> 1. 리드: 페이지 열자마자 1.76초 만에 떨어진 Debian Trixie 셸
            </h3>
            <p>
              브라우저 주소창에 <code>unkernel.dev</code>를 입력하면 서버에 원격 터미널(SSH)을 붙이는 것도, 가짜 자바스크립트 리눅스 흉내를 내는 것도 아닌 진짜 기적이 눈앞에서 벌어진다. <code>3.6 MiB</code>짜리 <code>unkernel-smp.wasm</code> 파일이 내려와 컴파일되는 데 걸리는 시간은 16밀리초. 곧바로 2GB 메모리가 할당되고 스트리밍된 Debian 이미지가 마운트되더니, 단 <strong>1.76초</strong> 만에 <em>"Welcome to Debian GNU/Linux 13 (trixie) on unkernel (aarch64)"</em> 프롬프트가 깜빡인다.
            </p>
            <p>
              놀라운 것은 셸 프롬프트가 뜬 뒤다. <code>apt</code>로 패키지를 설치하고, 백그라운드에서 4개의 <code>md5sum</code> 프로세스를 동시에 돌려도 단일 프로세스와 거의 같은 벽시계 시간으로 병렬 처리된다. 터미널에서 <code>npx unkernel</code> 한 줄을 치면 Node.js 위에서도 0.3초 만에 Alpine Linux가 부팅된다. 서버도, Docker 데몬도, VMware도 없는 순수 클라이언트 로컬 실행이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '하드웨어 에뮬레이션'을 버리고 커널을 Wasm으로 옮긴 이유
            </h3>
            <p>
              기존의 브라우저 리눅스(v86 등)는 하드웨어 전체를 에뮬레이션하고 그 위에 수정 없는 리눅스 커널을 얹는 방식이었다. 문제는 시스템이 느리게 느껴지는 주원인—프로세스 생성, 시스템 콜, 페이지 폴트, 파일·네트워크 I/O—이 모두 <strong>커널 경로를 지나갈 때마다 에뮬레이터 오버헤드를 정면으로 맞는다</strong>는 점이었다. 반면 WebContainer 계열은 커널 없이 Node.js API로 POSIX를 흉내 내기 때문에 <code>overlayfs</code>, <code>cgroups</code>, <code>epoll</code> 같은 진짜 리눅스 동작을 기대할 수 없었다.
            </p>

            <div class="editorial-quote">
              <p>
                "시스템을 느리게 만드는 작업의 대부분은 커널 안에 있습니다. Unkernel은 커널(시스템 콜·스케줄러·메모리 관리·ext4·TCP/IP)을 에뮬레이션하지 않고 <strong>직접 WebAssembly 기계어로 컴파일</strong>했습니다. 덕분에 <code>getppid</code> 시스템 콜은 170나노초(QEMU 1.7μs), <code>fork+exit+wait</code>는 60마이크로초(QEMU 1.2ms)로 네이티브에 육박합니다."
              </p>
              <small>— Pooya Parsa (pi0), Unkernel 공식 아키텍처 &amp; 벤치마크 (2026.11 · HN 559점 · ★3,431)</small>
            </div>

            <p>
              그 파급력은 즉각 다른 오픈소스 실험으로 번졌다. 같은 날 해커 뉴스에 오른 <code>fzakaria/tabernetes</code>는 바로 이 브라우저 내 Wasm 리눅스 게스트 개념을 차용해, 사이트에 접속한 전 세계 방문자의 브라우저 탭을 Kubernetes 워커 노드로 편입시켜 64타일 Mandelbrot 이미지를 분산 렌더링하는 데 성공했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>arch/wasm</code> 커널 + <code>kwemu</code> ARM64 JIT + 0의존성 TS SDK
            </h3>
            <p>
              <code>Unkernel</code>이 브라우저와 Node.js 양쪽에서 진짜 리눅스 7.x의 에지 케이스까지 완벽하게 재현하는 내부 구조는 세 개의 정교한 부품이 맞물린 결과다:
            </p>
            <ul>
              <li><strong>실제 MMU를 갖춘 <code>arch/wasm</code> 커널:</strong> <code>vfork</code>만 간신히 도는 NOMMU 포팅이 아니라 페이지 테이블을 갖춘 진짜 MMU가 구현되어 있다. 따라서 <code>fork</code>, <code>mmap</code>, Copy-on-Write(CoW), 공유 메모리, 스레드, 시그널이 실제 리눅스 서버와 똑같이 작동한다. 심지어 <code>cgroups</code>, 네임스페이스, <code>userfaultfd</code>, <code>fanotify</code>, <code>TUN</code>까지 살아 있어 Ubuntu 26.10 <code>systemd</code> 부팅까지 소화한다.</li>
              <li><strong>커널 내장 AArch64 에뮬레이터 &amp; JIT(<code>kwemu</code>):</strong> 수정 없는 표준 Debian/Alpine ARM64 바이너리를 그대로 실행하기 위해 사용자 공간 명령어는 커널과 한 몸으로 링크된 <code>kwemu</code>가 맡는다. 특히 자주 도는 핫 루프와 OpenSSL이 쓰는 <code>AES</code>·<code>PMULL</code>·<code>SHA</code> 암호화 명령어는 실행 중 즉시 WebAssembly로 JIT 컴파일해 속도를 끌어올린다.</li>
              <li><strong>진짜 파일시스템 &amp; 0의존성 SDK(<code>npm install unkernel</code>):</strong> 읽기 전용 배포판 이미지 위에 지속성(Persistent) <code>ext4</code> 디스크를 <code>overlayfs</code>로 겹쳐 쓰며, 리눅스 자체 TCP/IP 스택이 호스트 소켓이나 Wisp 프록시를 통해 인터넷에 닿는다. 프레임버퍼·evdev 마우스/터치·ALSA 사운드·<code>AF_VSOCK</code>까지 지원해 타입스크립트 5줄이면 앱 안에 리눅스를 임베드한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Unkernel 하이브리드 실행 모델 — 커널 Wasm 직결 vs 사용자 공간 JIT</span>
                <span class="schematic-badge">Linux 7.x in Wasm · ~170ns Syscall · 1.76s Browser Boot</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box">
                  <div class="schematic-box-title">1. Unmodified ARM64 Userland</div>
                  <div class="schematic-desc">
                    표준 Debian 13 / Alpine / Ubuntu <code>aarch64</code> 패키지<br>
                    <strong><code>kwemu</code> JIT:</strong> 핫 코드 &amp; OpenSSL AES/SHA를 Wasm으로 동적 번역<br>
                    최대 16코어 SMP 멀티스레딩 실행 지원
                  </div>
                </div>
                <div class="schematic-box accent">
                  <div class="schematic-box-title">2. Linux 7.x Core (<code>arch/wasm</code>)</div>
                  <div class="schematic-desc">
                    에뮬레이션 없이 <strong>직접 Wasm 컴파일된 진짜 커널</strong><br>
                    실제 MMU(CoW/<code>mmap</code>/<code>fork</code>) · <code>ext4</code> · <code>overlayfs</code><br>
                    Linux TCP/IP 스택 · <code>cgroups</code> · Framebuffer · ALSA
                  </div>
                </div>
                <div class="schematic-box">
                  <div class="schematic-box-title">3. Zero-Dep TypeScript SDK</div>
                  <div class="schematic-desc">
                    <code>createKernel({ distro })</code> 단 몇 줄로 앱 내 임베드<br>
                    Browser (SharedArrayBuffer) &amp; Node.js (<code>npx unkernel</code>)<br>
                    Wisp 프록시 / 호스트 소켓 네트워킹 &amp; 영구 디스크
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">unkernel.dev 실구동 캡처 — 3.6 MiB Wasm 커널 로드 후 1.76초 만에 부팅된 Debian 13 (trixie)</span>
              </div>
              <img src="../assets/images/demo_unkernel.png" alt="Unkernel Running Real Debian GNU/Linux 13 in Web Browser" class="showcase-img">
              <p class="showcase-caption">
                ▲ unkernel.dev 실제 브라우저 접속 화면: unkernel-smp.wasm(3.6 MiB) 컴파일 16ms, Debian 스트리밍 마운트 후 1.76초 만에 aarch64 셸 부팅 완료.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 &amp; 인프라 분기점: 클라우드 샌드박스 비용을 '사용자 브라우저'로 오프로딩하다
            </h3>
            <p>
              지난 몇 년간 AI 코딩 에이전트와 인터랙티브 교육 플랫폼, 브라우저 IDE 스타트업들은 모두 똑같은 청구서 앞에서 신음했다. 사용자마다 격리된 리눅스 컨테이너(Firecracker, Fly Machines, E2B)를 클라우드에서 띄워주려다 보니 무료 사용자만 늘어도 GPU·서버 비용이 기하급수적으로 불어났기 때문이다.
            </p>
            <ul>
              <li><strong>서버리스 비용 0원 클라이언트 샌드박스:</strong> <code>npm install unkernel</code>로 AI 에이전트용 코드 실행 샌드박스나 데이터베이스 실습 환경, 보안 CTF 랩을 아예 사용자의 브라우저 메모리 안으로 옮기면 클라우드 컨테이너 오케스트레이션과 보안 격리 비용이 사실상 0에 수렴한다. WebAssembly 샌드박스 자체가 브라우저 탭 단위로 완벽한 메모리 격리를 제공하기 때문이다.</li>
              <li><strong>GPL-2.0 커널과 라이선스 경계:</strong> 리눅스 커널 본체(<code>pithings/unkernel</code>)는 GPL-2.0을 따르므로 커널 소스 수정 시 공개 의무가 따르지만, JavaScript SDK를 통해 리눅스 위에서 사용자 애플리케이션을 구동하는 생태계 결합은 기존 클라우드·임베디드 리눅스와 동일한 명확한 법적 경계 위에 놓인다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 브라우저는 마침내 또 하나의 아키텍처가 되었다
            </h3>
            <p>
              리눅스는 1991년 386 PC에서 출발해 서버와 스마트폰, 우주선까지 정복했고 이제 마침내 <code>arch/wasm</code>이라는 이름으로 웹 브라우저를 네이티브 하드웨어로 삼기 시작했다.
            </p>
            <p>
              에뮬레이션의 겹을 한 꺼풀 벗겨내고 커널을 Wasm으로 직결한 순간, 웹 페이지는 문서를 보여주는 뷰어에서 완전한 POSIX 운영체제로 변모했다. 내일 우리가 쓰는 개발 도구나 AI 에이전트의 터미널이 클라우드 컨테이너가 아니라 지금 열려 있는 브라우저 탭 한 귀퉁이에서 1.7초 만에 깨어난다 해도 이제는 전혀 이상하지 않다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=unkernel+linux+webassembly+browser" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://unkernel.dev/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="external-link"></i> 브라우저 리눅스 직접 부팅
              </a>
              <a href="https://github.com/pithings/unkernel" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
