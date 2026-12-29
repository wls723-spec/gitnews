# -*- coding: utf-8 -*-
# Story 2: physicsdolphin/nv-uefi-unlocker

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] physicsdolphin/nv-uefi-unlocker                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_nv_uefi_unlocker_dec30.jpg" alt="nv-uefi-unlocker GPU UEFI Pre-Driver Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> HARDWARE #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 일간 +452★ (누적 ★4,364 · GPL-2.0 · v2.3.0-rc6)</span>
              <span class="platform-tag">Rust UEFI DXE Pre-Driver / GTX 16 · RTX 20/30/40</span>
              <span class="platform-tag">physicsdolphin / nv-uefi-unlocker</span>
            </div>

            <h2>
              "VBIOS를 굽지도 않고, OS 드라이버가 깨어나기 전에 엔비디아의 '성능 칼질'을 되돌리다" : Rust UEFI 언로커 <code>nv-uefi-unlocker</code>
            </h2>

            <div class="article-subheadline">
              USB 체인부팅 한 번으로 GeForce GTX 16·RTX 20/30/40의 봉인된 Tensor 연산 한도를 해제하고 전원 차단 시 100% 출하 상태로 복원 — 실측 FP16·BF16·TF32 최대 2.6배 도약
            </div>
            <p class="article-snippet">
              소비자용 GeForce GPU와 고가의 워크스테이션·데이터센터 GPU를 가르는 이른바 '엔비디아의 등급 나누기 칼질(老黄刀法)'을 하드웨어 영구 개조 없이 부팅 직전 단계에서 무력화하는 Rust 프로젝트 <strong><code>physicsdolphin/nv-uefi-unlocker</code></strong>가 오늘 Rust 트렌딩을 강타했습니다. USB로 UEFI DXE 프리-드라이버를 한 번 거치고 나면 VBIOS 플래싱 없이도 RTX 3070 Ti의 FP16/TF32 스루풋이 2.1배 이상 뛰고, 전원을 끄면 흔적조차 남지 않습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 같은 실리콘 다이 위에 그어진 '반쪽짜리 속도'의 장벽
            </h3>
            <p>
              수백만 원대 게이밍·크리에이터 PC에 꽂힌 GeForce RTX 그래픽카드로 로컬 LLM 추론이나 ComfyUI 확산 모델을 돌리는 개발자라면 한 번쯤 의아함을 느꼈을 것이다. 동일한 아키텍처의 실리콘 다이를 썼는데도 소비자용 GeForce의 FP16(FP32 누산)·BF16·TF32 Tensor 코어 연산 속도는 이론치의 절반 수준(실제 RTX 3060 Ti 실측 기준 이론 피크의 46.7%)으로 묶여 있기 때문이다.
            </p>
            <p>
              전통적으로 이 소프트웨어·펌웨어 급락 제한을 풀려면 위험천만한 VBIOS 덤프와 서명 우회 플래싱을 감행해 벽돌 위험을 감수해야 했다. 그런데 오늘 <code>v2.3.0-rc6</code>(GTX 16·CMP 30HX까지 전 라인업 확장)와 커뮤니티 검증 데이터를 대거 축적하며 주목받은 <strong><code>physicsdolphin/nv-uefi-unlocker</code></strong>는 완전히 다른 길을 택했다. 운영체제(Windows·Linux·Hackintosh)의 NVIDIA 드라이버가 GPU를 집어 들기 직전인 <strong>UEFI DXE 프리-드라이버 단계</strong>에서 잠깐 개입해 잠금을 푼 뒤 OS로 바통을 넘기는 것이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신의 GeForce는 지금 절반의 속도로 AI를 돌리고 있다. nv-uefi-unlocker는 VBIOS를 단 한 바이트도 덮어쓰지 않고 드라이버 로드 직전 UEFI 단계에서 Tensor 제한을 복원하며, 전원을 끄면 즉시 공장 출하 상태로 되돌아간다.</strong>"
              </p>
              <small>— physicsdolphin/nv-uefi-unlocker 공식 프로젝트 개요 및 실측 보고서</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 수많은 커뮤니티가 GPU 모델별 A/B 벤치마크를 쏟아낸 이유
            </h3>
            <p>
              단순한 루머나 플라시보 튜닝 툴이었다면 이 저장소에 4,300개가 넘는 스타와 수백 건의 하드웨어 이슈 리포트가 쌓일 리 없다. 프로젝트 README에는 <strong>RTX 2080 Ti(FP16 58.70 → 94.97 TFLOPS, +62%)</strong>, <strong>RTX 3070 Ti(FP16 33.69 → 71.99 TFLOPS, 2.14× · TF32 2.20×)</strong>, <strong>RTX 4060 Ti 8GB(TF32 20.06 → 41.91 TFLOPS, +108.9%)</strong> 등 동일 기기·동일 클럭·동일 전력 제한 상태에서의 정밀 A/B 대조 검증표가 빼곡히 기록되어 있다.
            </p>
            <p>
              특히 일반 FP32 SIMT 연산과 메모리 대역폭 대조군은 1.00×로 동일하게 유지되면서 오직 봉인되어 있던 Tensor 행렬 연산 경로만 살아나는 '발사율 지문(issue-rate fingerprint)'이 일관되게 관측된다. 덕분에 이미지/영상 생성은 +14~75%, DirectML 추론 커널은 최대 +94%, 듀얼 GPU MoE LLM 추론 프리필(prefill)은 최대 +19%까지 향상된다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: FWSEC에서 PLM·Fuse-Shadow 해제 후 OS 체인로딩까지
            </h3>
            <p>
              Rust로 작성된 UEFI 부트로더·DXE 드라이버는 전원을 켠 직후 Windows 부트 매니저(<code>bootmgr</code>)나 Linux GRUB이 실행되기 전 짧은 찰나에 다음의 정교한 4단계 시퀀스를 완수한다:
            </p>
            <ul>
              <li><strong>1) 프리-드라이버 UEFI 체인 부팅 &amp; 스테이징:</strong> USB 메모리나 내부 ESP 파티션에서 실행된 EFI 모듈이 GPU PCIe 디바이스를 탐색하고, GTX 16(TU11x)부터 RTX 40(Ada)까지의 아키텍처별 4-Gate·스테이징 영역을 안전하게 확보한다.</li>
              <li><strong>2) FWSEC·PLM 개방 및 휘발성 Fuse-Shadow 재설정:</strong> 보안 프로세서 초기화(FWSEC) 및 <code>BOOT_DIRECT</code> 부팅 시퀀스를 거쳐 권한 레벨 마스크(PLM)와 휘발성 fuse-shadow(<code>SS0</code>/<code>SS1</code>) 오버라이드 값을 기록하고, Post-Gen3 FLR(Function Level Reset) 이후에도 선택자가 살아남는지 카나리(Canary) 검증과 Shadow ROM 재구축까지 수행한다.</li>
              <li><strong>3) <code>ssdiag</code> OS 내 생존 검증 &amp; 전원 차단 자동 복구:</strong> 모든 작업이 GPU의 비휘발성 ROM(VBIOS)이 아닌 휘발성 레지스터/섀도우 상태에서만 이루어지므로, OS 진입 후 <code>ssdiag</code> 유틸리티로 <code>UNLOCKED</code> 상태를 확인할 수 있고 시스템을 완전히 끄면(S5) 흔적 없이 원복된다. (ReBAR 및 20시리즈 <code>tpc_unlock</code>도 동시 지원)</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">nv-uefi-unlocker 비휘발성 UEFI 프리-드라이버 언락 &amp; 체인부팅 흐름</span>
                <span class="schematic-badge">Rust UEFI DXE · No VBIOS Flash · Volatile Reset</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. USB / ESP Chainload</div>
                  <div class="schematic-desc">
                    <strong>UEFI DXE 단계 선점</strong><br>
                    OS 드라이버 로드 전 GPU PCIe 핸들 확보<br>
                    4-Gate 스테이징 · Secure Boot MOK 지원
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Volatile Register Unlock</div>
                  <div class="schematic-desc">
                    <strong>FWSEC &rarr; PLM 개방 &rarr; SS0/SS1 기록</strong><br>
                    FLR 이후 카나리 무결성 &amp; GOP 핸들 복구<br>
                    ReBAR · TPC 해제 (VBIOS 미변조)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. OS Handover &amp; Auto-Revert</div>
                  <div class="schematic-desc">
                    <strong>Win/Linux 부트 &rarr; <code>ssdiag UNLOCKED</code></strong><br>
                    FP16/BF16/TF32 최대 2.6&times; 스루풋 해방<br>
                    전원 오프(Power-off) 시 즉시 순정 복귀
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="bar-chart-3" class="showcase-icon"></i>
                <span class="showcase-title">공식 인터랙티브 이론 해방 천장도(TFLOPS Ceiling) — nv-uefi-unlocker</span>
              </div>
              <img src="../assets/images/demo_nv_uefi_unlocker_dec30.png" alt="nv-uefi-unlocker interactive TFLOPS ceiling comparison chart" class="showcase-img">
              <p class="showcase-caption">
                ▲ 프로젝트가 공개한 인터랙티브 TFLOPS 비교 대시보드(<code>tflops-ceiling.html</code>). GTX 9부터 RTX 50 데스크톱·노트북·프로 카드까지 FP32/TF32/FP16/BF16/FP8 탭별로 출하 시 제한치(회색)와 아키텍처 해방 한계치(컬러 막대)를 한눈에 비교할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 하드웨어 해자 vs 소유권: "내 돈 주고 산 실리콘의 잠긴 코어는 누구의 것인가"
            </h3>
            <p>
              반도체 기업들이 수율 문제나 라인업 세분화(Market Segmentation)를 위해 동일한 칩의 특정 연산 경로를 펌웨어·퓨즈·레지스터 단에서 제한해 파는 관행은 수십 년 된 비즈니스 전략이다. 그러나 로컬 AI 모델 추론이 개인 개발자의 일상이 되면서, 이미 책상 위에 놓인 GPU의 Tensor 연산 성능이 인위적으로 절반만 열려 있다는 사실은 강력한 반발과 탐구심을 자극했다.
            </p>
            <ul>
              <li><strong>실전 제약과 안전장치:</strong> 개발진은 GTX 16·RTX 20/30/40 전 계열(단, Pascal 이전·GA100·RTX 50 제외)의 성공/실패 사례와 S3/S5 절전 모드 복귀 시 재잠금 이슈, 그리고 전력 제한(Power Wall)에 따른 실제 체감 폭의 한계를 투명하게 공개하며, 비영구적·휘발성 언락을 통해 하드웨어 영구 손상 리스크를 최소화했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 소프트웨어로 잠근 성벽은 결국 더 깊은 시스템 소프트웨어로 열린다
            </h3>
            <p>
              상용 GPU 생태계가 수조 원대의 데이터센터 마진을 지키기 위해 소비자용 카드의 행렬 연산 한도를 조일수록, 오픈소스 엔지니어들은 OS 커널보다도 더 아래층인 UEFI 부트 시퀀스까지 내려가 실리콘 본연의 잠재력을 되찾아 온다.
            </p>
            <p>
              <strong><code>nv-uefi-unlocker</code></strong>는 단순한 '무료 성능 팁'을 넘어, 소유한 하드웨어의 연산 권리를 어디까지 사용자가 통제할 수 있는가를 묻는 가장 날카로운 시스템 프로그래밍 사례로 남을 것이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/watch?v=y11Pluqoqhg" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 공식 영상 오버뷰 보기
              </a>
              <a href="https://physicsdolphin.github.io/nv-uefi-unlocker/tools/tflops-ceiling.html" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 인터랙티브 TFLOPS 천장도
              </a>
              <a href="https://github.com/physicsdolphin/nv-uefi-unlocker" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
