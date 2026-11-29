# -*- coding: utf-8 -*-
# Story 4: edwardwc/ferrule-os (Capability-Oriented Rust Microkernel)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] edwardwc/ferrule-os : Zero-Dep Rust Microkernel   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_ferrule_os.jpg" alt="Ferrule Capability-Oriented Rust Microkernel and Zero-Copy DAG Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #4 · KERNEL &amp; RUST</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🦀 29시간 만에 ★79 · 외부 크레이트 0개 · ~1,920줄 Ring 0 마이크로커널</span>
              <span class="platform-tag">Rust Systems &amp; OS</span>
              <span class="platform-tag">edwardwc / ferrule-os</span>
            </div>

            <h2 class="article-headline">
              "외부 크레이트 0개, 커널은 1,920줄로 족하다" — Kani 정형 검증과 제로카피 비순환 DAG 네트워킹을 품은 Rust 마이크로커널 'Ferrule'
            </h2>

            <div class="article-subheadline">
              리눅스 모놀리식 커널의 수천만 줄 공격 표면을 거부하고, Ring 0를 오직 하드웨어 보호·권한(Capability) 원장으로만 축소한 뒤 NIC 드라이버·방화벽·POSIX 셸까지 전부 Ring 3 락프리 SPSC 파이프라인으로 격리한 x86-64 <code>#![no_std]</code> OS (0BSD)
            </div>
            <p class="article-snippet">
              운영체제 커널에서 버그 하나는 곧 시스템 전체의 루트 권한 탈취로 이어집니다. <strong><code>edwardwc/ferrule-os</code></strong>는 Rust의 단일 소유권(Ownership) 철학을 OS 경계선 자체에 이식한 x86-64 마이크로커널입니다. 외부 의존성 제로의 <code>#![no_std]</code> Rust로 작성된 <strong>Ring 0 코드는 단 약 1,920줄</strong>에 불과하며, 네트워크 카드 드라이버와 상태 추적 방화벽, POSIX 호환 계층은 모두 분리된 Ring 3 샌드박스 위에서 복사도 락도 없는(Zero-copy, Lock-free) 비순환 DAG 링 버퍼로 패킷을 넘깁니다.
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
              <i data-lucide="flame"></i> 1. 리드: 3천만 줄 거대 커널 시대에 던진 1,920줄의 반란
            </h3>
            <p>
              오늘날 표준 리눅스 커널은 3,000만 줄을 훌쩍 넘어섰다. 파일시스템, 네트워크 스택, USB 드라이버, 방화벽 규칙까지 모조리 최고 특권 모드인 Ring 0에 한데 들어가 있다 보니, 드라이버 한 곳의 메모리 오염이 커널 전체를 무너뜨린다. 그렇다고 기존 마이크로커널을 쓰자니 IPC 컨텍스트 스위칭과 패킷 복사 비용이 발목을 잡는다는 게 반세기 OS 공학의 오랜 딜레마였다.
            </p>
            <p>
              지난 24시간 동안 GitHub Rust 개발자들 사이에서 79개의 별을 모으며 빠르게 주목받은 <code>edwardwc/ferrule-os</code>는 이 오래된 난제에 현대적 해답을 들이밀었다. Ring 0의 덩치를 약 1,920줄(KPTI·Intel VT-d IOMMU·SMP 2코어 부팅 포함)까지 극한으로 깎아내고, 패킷 데이터가 Ring 3 서비스 사이를 지나갈 때 단 1바이트의 복사나 스핀락도 발생하지 않게 만든 것이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '관습적 격리'를 끝내고 수학적 증명(Kani)으로 OS 경계를 봉인하다
            </h3>
            <p>
              Ferrule이 단순한 취미용 토이 커널과 완전히 선을 긋는 지점은 <strong><code>kernel_model/</code> 크레이트</strong>에 있다. 약 490줄짜리 이 순수 상태 머신은 아예 <strong><code>#![forbid(unsafe_code)]</code></strong>를 선언해 안전하지 않은 메모리 조작을 컴파일 단계에서 원천 금지한다. 그리고 이 동일한 모델을 Ring 0 커널 본체와 호스트 5만 회 퍼즈 테스트, 그리고 AWS의 Rust 정형 검증기 <strong>Kani(<code>#[cfg(kani)]</code>)</strong>가 공유한다.
            </p>

            <div class="editorial-quote">
              <p>
                "Rust가 단일 소유권 규칙을 관습이 아닌 구조적 법칙으로 만든 것처럼, Ferrule은 <strong>자원 소유권, 권한 감쇠(Authority Attenuation), 비순환 제로카피 데이터플로우</strong>를 운영체제 경계의 핵심 법칙으로 삼습니다."
              </p>
              <small>— edwardwc, Ferrule OS 공식 아키텍처 선언 (2026.11 · ★79 · 0BSD · Rust #![no_std])</small>
            </div>

            <p>
              실제 QEMU 2코어(<code>-smp 2</code>) 환경에서 구동된 결과는 놀랍다. 악의적 <code>fault_probe</code> 프로세스가 불법 포트 접근(<code>in al, 0x3F8</code>)이나 권한 우회를 시도하면 즉시 <code>-13 EPERM</code> 또는 <code>#GP</code> 하드웨어 폴트로 해당 PID만 사살·회수될 뿐, 다른 Ring 3 네트워크 서비스와 <code>ferrule-sh</code> 셸은 눈 하나 깜짝하지 않고 정상 동작한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: VT-d IOMMU · CNode 권한 원장 · 일방향 SPSC DAG 파이프라인
            </h3>
            <p>
              <code>Ferrule</code>은 x86-64 하드웨어가 제공하는 보안과 병렬성 기능을 단 하나의 낭비 없이 엮어냈다:
            </p>
            <ul>
              <li><strong>최소화된 Ring 0(<code>kernel/</code> ~1,920 LOC):</strong> POSIX, VFS, 힙 할당기, 전역 락이 아예 없다. 오직 <code>CR3</code> 주소 공간 분리, <code>W^X</code>/<code>NX</code>, <code>SMEP</code>/<code>SMAP</code>, 14페이지 KPTI 트램폴린, <code>IOPL=0</code> + 8KiB 전면 차단 TSS IOPB, 그리고 <strong>Intel VT-d IOMMU</strong>(39비트 3레벨 페이지 테이블로 VirtIO NIC의 DMA 접근을 Ring 0 RAM <code>&lt; 0x800000</code> 밖으로 물리 격리)만 책임진다.</li>
              <li><strong>위조 불가능한 <code>CNode</code> 권한 감쇠 &amp; Kani 7/7 증명:</strong> 프로세스마다 보유한 <code>CNodeTable</code>은 <code>R/W/X/GRANT/DMA/IO/CONSOLE</code> 권한 비트를 단조 감소(Attenuation) 방식으로만 위임·회수한다. 16,384쌍 전수 테스트와 Kani 7개 증명 하네스가 공간 격리와 프레임 회수 누수 0건을 수학적으로 입증했다.</li>
              <li><strong>이중 매핑 <code>PacketPool</code> 기반 락프리 DAG 네트워킹:</strong> <code>nic_driver</code>(VA <code>0x4000_0000</code>), <code>conntrack</code>(<code>0x5000_0000</code>, Core 1 고정), <code>posix_sandbox</code>(<code>0x6000_0000</code>)가 감쇠된 <code>CNode</code>로 <strong>동일한 물리 패킷 풀을 서로 다른 가상 주소에 이중 매핑</strong>한다. 패킷 소유권은 캐시 라인 정렬된 락프리 SPSC 링(<code>NIC → conntrack → POSIX → NIC</code>)을 따라 오직 앞으로만 전진하며, QEMU TCG 기준 5만 패킷 벤치마크에서 스핀락·복사 0회로 패킷당 약 324사이클을 기록했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Ferrule OS 격리 경계 &amp; 제로카피 비순환 DAG 패킷 흐름</span>
                <span class="schematic-badge">Ring 0 (~1.9k LOC) · Kani Verified · 0-Copy SPSC DAG</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Ring 3 NIC &amp; Conntrack</div>
                  <div class="schematic-desc">
                    VirtIO 1.0 MMIO 드라이버 (VT-d DMA 격리)<br>
                    <code>rx_to_ct</code> 락프리 SPSC로 패킷 소유권 이양<br>
                    Core 1 고정 4-샤드 O(1) 방화벽 핫스왑(Acquire/Release)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Ring 3 POSIX &amp; Shell</div>
                  <div class="schematic-desc">
                    동일 물리 <code>PacketPool</code> 이중 매핑 (복사 0바이트)<br>
                    Ring 3 <code>posix_sandbox</code> 내 <code>tmpfs</code>·제로카피 소켓<br>
                    <code>ferrule-sh</code>로 SLIRP ICMP 핑·파일 입출력 수행
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Ring 0 Hardware Ledger</div>
                  <div class="schematic-desc">
                    <code>kernel_model</code> (<code>#![forbid(unsafe_code)]</code>) 기반<br>
                    KPTI · W^X · SMEP/SMAP · <code>CNode</code> 권한 감쇠<br>
                    오류 PID만 사살(Fault Containment) 후 프레임 100% 회수
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — edwardwc/ferrule-os 저장소 및 Rust #![no_std] 커널·모델 구조</span>
              </div>
              <img src="../assets/images/demo_ferrule_os.png" alt="edwardwc/ferrule-os Rust Capability Microkernel Repository" class="showcase-img">
              <p class="showcase-caption">
                ▲ 0BSD 퍼블릭 도메인 라이선스로 공개된 edwardwc/ferrule-os. kernel/(~1,920 LOC), kernel_model/(Kani 정형 검증), user/(Ring 3 드라이버·방화벽·POSIX)가 깔끔하게 분리되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 인프라 분기점: AI 에이전트 시대의 OS 보안과 0BSD 개방
            </h3>
            <p>
              수천 개의 자율 AI 에이전트가 로컬 머신과 클라우드 엣지에서 신뢰할 수 없는 코드를 내려받아 실행하는 오늘날, 전통적인 Linux 컨테이너나 거대한 모놀리식 커널의 커널 익스플로잇 리스크는 인프라 기업들의 가장 비싼 보험료가 되었다. Ferrule이 보여주는 "1,920줄 TCB(신뢰 컴퓨팅 기반) + VT-d 하드웨어 IOMMU + 정형 검증된 능력 기반(Capability) 모델"은 차세대 보안 샌드박스와 네트워크 어플라이언스가 지향해야 할 이상적인 청사진을 제시한다.
            </p>
            <ul>
              <li><strong>완전 무제약 0BSD 라이선스 &amp; AI 협업 개발 흔적:</strong> Ferrule은 GPL이나 Apache와 달리 저작권 표시 의무조차 없는 극단적 개방형 라이선스(<code>0BSD</code>)를 택했다. 또한 커밋 로그를 보면 개발자 <code>edwardwc</code>와 AI 엔지니어링 에이전트(<code>devin-ai-integration[bot]</code>)가 Kani 증명과 SMP·VirtIO ICMP 핑 구현을 함께 밀어붙인 점도 흥미로운 대목이다.</li>
              <li><strong>실전 검증과 한계:</strong> 현재 QEMU 2코어와 SLIRP 네트워킹, Kani 7/7 증명을 통과했으나 아직 상용 서버 하드웨어 드라이버 생태계를 갖춘 범용 OS는 아니다. 대신 <em>'모던 Rust와 정형 검증기가 만나면 2천 줄 미만의 커널로 어디까지 가능한가'</em>를 입증한 살아있는 레퍼런스다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 가장 안전한 커널은 가장 적은 코드가 들어있는 커널이다
            </h3>
            <p>
              보안은 수백 개의 방어 패치를 덧대는 일이 아니라, 애초에 신뢰해야 할 코드의 면적을 줄이는 일이다.
            </p>
            <p>
              3,000만 줄의 유산 위에서 땜질하던 시대를 뒤로하고, 단 1,920줄의 검증된 Rust 원장과 일방향 제로카피 데이터플로우로 OS의 뼈대를 다시 세운 Ferrule의 실험은 시스템 프로그래밍이 여전히 얼마나 날카롭게 진화할 수 있는지를 증명한다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=rust+microkernel+capability+kani+formal+verification" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/edwardwc/ferrule-os" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
