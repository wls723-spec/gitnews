# -*- coding: utf-8 -*-
# Story 1: QuixiAI/nvdriver (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] QuixiAI/nvdriver : COVER STORY                    -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_nvdriver.jpg" alt="QuixiAI nvdriver Clean-Room Rust NVIDIA Kernel Driver Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 HN 919점 · 454댓글 · ★3,951 · "당신이 산 GPU, 드라이버가 훔쳐간 성능을 돌려준다"</span>
              <span class="platform-tag">Hacker News &amp; Rust Kernel</span>
              <span class="platform-tag">QuixiAI / nvdriver</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"엔비디아가 펌웨어·드라이버에 박아둔 계급 장벽을 부수다" — 순수 <code>#![no_std]</code> Rust 클린룸 NVIDIA 커널 드라이버 <code>nvdriver</code></span>
            </h2>

            <div class="article-subheadline">
              수정 없는 CUDA·PyTorch·NCCL·<code>llama.cpp</code>를 그대로 구동하면서 RTX 게이밍 카드의 P2P 차단, 256 MiB BAR1 족쇄, vGPU 20분 감속 타이머, 구형 아키텍처 배제를 통째로 해제하고 V100 HBM2 대역폭을 +26.8% 끌어올린 MIT 오픈소스 드라이버 (★3,951 · 476포크)
            </div>
            <p class="article-snippet">
              엔비디아 GPU를 샀다고 해서 실리콘의 모든 능력을 쓸 수 있는 것은 아닙니다. RTX 3090·4090·5090의 PCIe P2P 통신은 드라이버 룩업 테이블 맨 윗줄에서 인위적으로 차단되어 있고, 256 MiB BAR1 캡과 가상머신 20분 감속 타이머, Maxwell·Pascal·Volta 구형 아키텍처 컷오프가 겹겹이 둘러싸여 있습니다. 에릭 하트포드(Eric Hartford)의 QuixiAI가 공개한 <strong><code>QuixiAI/nvdriver</code>(<code>nvidia_rs.ko</code>)</strong>는 기존 유저스페이스 스택과 100% 호환되는 순수 <code>#![no_std]</code> Rust 리눅스 커널 드라이버로 이 소프트웨어 봉쇄를 정면 돌파했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: <code>nv-kernel.o_binary</code> 해부에서 드러난 '의도적 시장 분할 테이블'
            </h3>
            <p>
              리눅스 서버에 꽂힌 8장의 Tesla V100-SXM2-32GB(합계 256 GiB VRAM)가 일제히 HBM2 메모리 클럭을 877.5 MHz 상한선에서 <strong>1,107.0 MHz</strong>까지 끌어올리자, PyTorch STREAM Triad 대역폭 계측기가 순식간에 카드당 <strong>1,041.72 GB/s</strong>, 8GPU 합산 <strong>8.33 TB/s(8,334.1 GB/s)</strong>를 찍었다. 엔비디아의 순정 독점 드라이버 <code>580.178.04</code>(821.85 GB/s) 대비 단숨에 <strong>+26.8%</strong>가 폭증한 수치였다.
            </p>
            <p>
              더 놀라운 대목은 그 위에서 돌아간 소프트웨어다. 수정하지 않은 순정 <code>libcuda.so</code>, PyTorch, cuDNN, NCCL, <code>llama.cpp</code>, 그리고 <code>nvidia-smi</code>가 1비트의 패치도 없이 그대로 실행됐다. 단지 커널 공간의 <code>nvidia.ko</code> 자리를 <strong>순수 <code>#![no_std]</code> Rust로 처음부터 새로 짠 클린룸 커널 드라이버 <code>nvidia_rs.ko</code></strong>로 바꿔 끼웠을 뿐이다.
            </p>

            <div class="editorial-quote">
              <p>
                "우리가 <code>nv-kernel.o_binary</code>를 역공학해 밝혀낸 것은 몇 개의 사소한 하드웨어 에라타가 아니었다. 그것은 <strong>당신의 GPU 실리콘이 이미 할 수 있는 기능을 인위적으로 불구로 만들어 시장을 분할하도록 설계된 중앙집중식 소프트웨어 잠금 시스템</strong>이었다."
              </p>
              <small>— Eric Hartford / QuixiAI, nvdriver 기술 보고서(blog-nvidia-artificial-restrictions.md) (2026.12 · HN 919점 · 454댓글)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 Rust 클린룸 드라이버가 AI 인프라의 급소를 찔렀는가
            </h3>
            <p>
              엔비디아가 2022년 <code>open-gpu-kernel-modules</code>를 공개했을 때 업계는 환호했지만, 실상은 껍데기뿐이었다. 핵심 제어 로직은 <code>nv-kernel.o_binary</code> 블롭과 GSP(GPU System Processor) 펌웨어로 옮겨갔고, Maxwell·Pascal·Volta 같은 구형 데이터센터 카드는 단일 <code>arch &lt;= 0x15</code> 조건문 한 줄로 오픈 드라이버에서 내쳐졌다. 게이밍 RTX 3090·4090·5090 카드는 같은 PCIe 스위치 아래 묶어도 드라이버가 P2P를 막아 데이터를 CPU RAM으로 우회시켰으며, KVM 하이퍼바이저(<code>KVMKVMKVM</code> CPUID)를 감지하면 20분·24시간 타이머로 vGPU 성능을 강제 저하시켰다.
            </p>
            <p>
              <code>nvdriver</code>는 엔비디아의 바이너리 블롭에 의존하지 않고 하드웨어 프로토콜과 <code>RMAPI</code>·<code>ioctl</code> ABI만 100% 재구현해, 소비자와 중소 AI 연구소가 이미 구매한 실리콘의 권리를 되찾아준다는 점에서 해커 뉴스에서 <strong>919점·454개 댓글</strong>이라는 폭발적 반응을 이끌어냈다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>#![no_std]</code> Rust 코어 + <code>CONFIG_MODVERSIONS</code> 브리지 + 7대 락 해제
            </h3>
            <p>
              <code>QuixiAI/nvdriver</code> 저장소(<code>src/nvidia</code>, <code>src/common/abi</code>)는 리눅스 커널이라는 극도로 까다로운 환경에서 기존 엔비디아 동반 모듈(<code>nvidia-uvm.ko</code>, <code>nvidia-modeset.ko</code>, <code>nvidia-drm.ko</code>)과 정확히 맞물리도록 정교하게 설계됐다:
            </p>
            <ul>
              <li><strong>10/10 커널 ABI 위생을 통과한 순수 <code>#![no_std]</code> Rust 코어:</strong> <code>x86_64-unknown-none</code>과 <code>aarch64-unknown-none</code> 타깃에서 GOT 재배치 0건, SIMD/x87 명령 0건, 외부 <code>memcpy</code>·<code>memset</code> 심볼 0건, 스택 프레임 1,024바이트 이하 규칙을 준수하며 최소 C 심과 정적 링크된다. ARM64 PCIe 보드(RK3588, Ampere Altra 등)용 비일관성 DMA 캐시 동기화까지 내장했다.</li>
              <li><strong>동반 커널 모듈 및 유저스페이스 0-diff 패리티:</strong> 정확한 <code>CONFIG_MODVERSIONS</code> 심볼 브리지를 통해 순정 <code>nvidia-uvm.ko</code>·<code>nvidia-drm.ko</code>와 결합하므로, CUDA·PyTorch·NVENC/NVDEC·<code>nvidia-smi</code>가 77/77 CUDA 패리티 스위트를 통과하며 8GPU NCCL <code>AllReduce</code>에서도 오차 <code>0.0</code>(<code>59.71 GB/s</code> BusBW)을 기록했다.</li>
              <li><strong>전 세대 통합 &amp; 7대 소프트웨어 잠금 동시 해제:</strong> <code>RMDynBar1P2PEnable=1</code>과 <code>RMDisableFeatureDisablement=1</code>로 PCIe·동적 BAR1 P2P와 Resizable BAR1을 기본 활성화하고, 리눅스 네이티브 <code>dma-buf</code>+<code>P2PDMA</code>(GPUDirect RDMA), 무제한 NVENC 세션, CMP 마이닝 카드(<code>170HX</code>·<code>90HX</code> 등) 풀 컴퓨트 언락, Ada Tensor 속도 제한 해제, 비특권 프로파일링(<code>unpriv_profiling=1</code>), Maxwell~Rubin(<code>GR100</code>) 전 세대 단일 지원을 구현했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">QuixiAI/nvdriver 커널 교체 및 하드웨어 잠금 해제 아키텍처</span>
                <span class="schematic-badge">Unmodified CUDA/PyTorch ↔ nvidia_rs.ko (#![no_std] Rust)</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Unmodified User &amp; UVM</div>
                  <div class="schematic-desc">
                    순정 <code>libcuda.so</code> · PyTorch · NCCL · <code>llama.cpp</code><br>
                    순정 <code>nvidia-uvm.ko</code> · <code>nvidia-drm.ko</code> 재사용<br>
                    <code>CONFIG_MODVERSIONS</code> ABI 브리지로 0-diff 연결
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. <code>nvidia_rs.ko</code> Core</div>
                  <div class="schematic-desc">
                    순수 <code>#![no_std]</code> Rust (x86_64 &amp; ARM64)<br>
                    Maxwell/Pascal/Volta 네이티브 + Turing~Rubin GSP-RM<br>
                    <code>/sys/class/hwmon</code> 실시간 센서·클럭 직접 노출
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Silicon Locks Removed</div>
                  <div class="schematic-desc">
                    PCIe·BAR1 P2P + Resizable BAR1 + GPUDirect RDMA<br>
                    V100 HBM2 1107 MHz(<code>1,041.7 GB/s</code>, +26.8%)·8× <code>8.33 TB/s</code><br>
                    vGPU 타이머·NVENC 세션 캡·CMP 컴퓨트 봉쇄 제거
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — QuixiAI/nvdriver 벤치마크 및 8× Tesla V100 실측 패리티 보고서</span>
              </div>
              <img src="../assets/images/demo_nvdriver.png" alt="QuixiAI/nvdriver GitHub Repository and Benchmark Parity" class="showcase-img">
              <p class="showcase-caption">
                ▲ 순정 독점 드라이버 580.178.04와 동일 하드웨어에서 대결한 nvdriver의 실측 벤치마크 표. STREAM Triad 1,041.72 GB/s(+26.8%), FP16 Tensor GEMM 107.17 TFLOPS(+9.7%), llama.cpp pp512 34,884 tok/s(+12.3%)를 기록했다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 클린룸 재구현의 합법성과 '엔비디아 세금'의 균열
            </h3>
            <p>
              엔비디아의 천문학적 데이터센터 마진은 단순한 칩 성능을 넘어 <strong>기능 차등(Market Segmentation)</strong>에서 나온다. 동일한 PCIe 버스와 NVENC 인코더를 품고도 GeForce와 Quadro·Datacenter GPU 사이에 소프트웨어 장벽을 세워 수 배에서 수십 배 높은 가격표를 정당화해 왔기 때문이다.
            </p>
            <ul>
              <li><strong>클린룸 MIT 라이선스 방어막:</strong> <code>nvdriver</code>는 엔비디아의 독점 바이너리 코드나 저작물을 재배포하지 않는다. 합법적 상호운용성을 위한 인터페이스·레지스터 프로토콜 분석과 순수 Rust 클린룸 재구현(MIT 라이선스)을 택해 <code>Sega v. Accolade</code> 이래 확립된 리버스 엔지니어링의 법적 지대를 밟고 있다.</li>
              <li><strong>남은 한계와 GSP 펌웨어의 벽:</strong> Turing 이후 세대는 여전히 GSP 펌웨어(<code>620.70.06</code> / <code>580</code> 호환)와 RPC 통신에 의존하므로 서명된 펌웨어 내부의 일부 제약까지 완전히 우회하기는 어렵고, 커널 드라이버 특성상 프로덕션 배포에는 추가 검증이 필요하다. 그러나 "내가 산 GPU를 내가 통제한다"는 선언만으로도 오픈소스 생태계의 판도를 흔들기에 충분했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 하드웨어의 진정한 소유권은 누가 쥐고 있는가
            </h3>
            <p>
              수백만 원짜리 GPU를 책상 아래 꽂아두고도 드라이버의 <code>if</code> 문 한 줄 때문에 P2P와 메모리 대역폭을 봉인당한 채 살아온 AI 엔지니어들에게 <code>nvdriver</code>는 단순한 Rust 실험작이 아니다.
            </p>
            <p>
              폐쇄형 드라이버가 세워놓은 가짜 계급표가 <code>nvidia_rs.ko</code> 한 개로 무너지는 순간, 우리는 비로소 묻게 된다. 우리가 돈을 지불해 구매한 것은 실리콘의 물리적 한계인가, 아니면 제조사가 허락한 소프트웨어 구독권인가.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=QuixiAI+nvdriver+Rust+NVIDIA+kernel+driver" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/QuixiAI/nvdriver" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
