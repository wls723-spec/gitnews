# -*- coding: utf-8 -*-
# Story 4: jesdga95/basalt

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 4] jesdga95/basalt                                  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_basalt.jpg" alt="Basalt NVIDIA Blackwell Local MoE Inference Engine Editorial Illustration" class="article-thumb-img">
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★622 폭발 (총 ★3,986) · Blackwell sm_120 · CUDA 13 · MIT</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">jesdga95 / basalt</span>
            </div>

            <h2 class="article-headline">
              &quot;NVIDIA Blackwell과 DGX Spark의 혈관을 끝까지 쥐어짜다&quot; — 초고속 NVFP4·MoE 오프로드 C++ 로컬 추론 엔진 <code>Basalt</code>
            </h2>
            <p class="article-snippet">
              범용 크로스플랫폼 지원 대신 오직 NVIDIA Blackwell(<code>sm_120</code>)과 DGX Spark(GB10 Arm64) 하드웨어 극한 최적화에 올인해 오늘 하루 별 <strong>622개</strong>가 쏟아진 <strong><code>jesdga95/basalt</code></strong>(총 ★3,986 · MIT)는 VRAM에 못 들어가는 MoE 전문가를 시스템 RAM과 피어 GPU로 실시간 분산하고, <code>NVFP4-DQ6_K</code> 패킹과 <code>MTP·DFlash 2·DSpark</code> 드래프터로 309 tok/s급 디코드를 뽑아냅니다.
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
              <i data-lucide="flame"></i> 1. 리드: "모두를 위한 엔진"을 버리고 Blackwell 실리콘에 모든 것을 걸다
            </h3>
            <p>
              추론 엔진 세계에서 흔한 미덕은 '포용성'이다. 구형 CPU부터 맥북, 라데온, 인텔까지 다 돌리는 것이 정석처럼 여겨졌다. 하지만 1세대 전 아키텍처와 호환성을 맞추려다 보면 정작 최신 <strong>NVIDIA Blackwell(`sm_120`)</strong>과 데스크톱 AI 슈퍼컴퓨터 <strong>DGX Spark(`GB10` Arm64, 12.1)</strong>, 그리고 RTX Spark 노트북(`N1X`)이 가진 CUDA 13·NVFP4 텐서 코어 잠재력을 100% 끌어내기 어렵다.
            </p>
            <p>
              오늘 GitHub 전체 트렌딩에서 별 <strong>622개</strong>를 끌어모으며 급상승한 C++20/CUDA 엔진 <strong><code>jesdga95/basalt</code></strong>(MIT)는 정반대의 극단적 선택을 내렸다. <code>Strata</code>에서 포크해 <code>Infernix</code>·<code>NInfer</code>·<code>llama.cpp</code>의 고성능 커널을 날카롭게 재조립한 Basalt는 구형 GPU 지원을 과감히 잘라내고 오직 Blackwell과 GB10 생태계에 특화해, <strong>Qwen3.8-Flash-Next·DeepSeek-V4.1-Flash(1M 컨텍스트)·Qwen4-35B-A3B·Hy4-flash·Inkling 2 Mini·Gemma 4·GLM-5.3-Flash</strong>를 단일 OpenAI/Anthropic 호환 서버로 서빙한다.
            </p>

            <div class="editorial-quote">
              <p>
                "Basalt는 Linux/Windows x64의 NVIDIA Blackwell GPU(sm_120)와 Arm64 기반 DGX Spark(GB10) 위에서 작동하며, <strong>VRAM에 다 들어가지 않는 Mixture-of-Experts의 전문가 레이어는 시스템 RAM과 추가 피어 GPU로 넘겨 실행한다.</strong> 서버는 OpenAI와 Anthropic API 규격을 모두 구사한다."
              </p>
              <small>— jesdga95 / basalt 공식 README &amp; 엔진 명세 (MIT License)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 2026년 말 Blackwell 개인 워크스테이션 유저들이 Basalt로 몰리는가
            </h3>
            <p>
              지금 로컬 LLM 유저들의 고민은 단 하나다. "RTX 5090(32GB) 한두 장이나 DGX Spark 128GB 장비를 책상 밑에 두었는데, 100만(1M) 토큰 컨텍스트를 지원하는 초거대 MoE 모델들을 데이터센터 vLLM 클러스터처럼 빠르게 돌릴 순 없을까?" 특히 코딩 에이전트(Claude Code 등 Anthropic API 클라이언트)를 로컬 모델에 직접 연결하려면 <strong>낮은 토큰 지연시간, 대용량 탄력 KV 캐시, 그리고 멀티 슬롯 동시 처리</strong>가 필수다.
            </p>
            <p>
              Basalt 공식 웹 UI 실화면이 보여주듯, 듀얼 GPU + 시스템 RAM 환경에서 `Qwen3.8-Flash-Next`(`NVFP4-DQ6_K`)를 서빙할 때 프리필 <strong>9,457 tok/s</strong>, 디코드 <strong>309.0 tok/s</strong>를 기록하면서도 4개 동시 슬롯의 드래프트 수락률(68~81%)과 VRAM(76.3%)·Peer GPU(17.5%)·CPU-RAM(6.2%) 전문가 히트맵을 실시간으로 시각화해 준다. 심지어 `basalt-probe` 진단 도구와 `basalt-bench`, `basalt-vision`(NVDEC GPU 비디오 프레임 디코딩 지원)까지 네이티브 CMake/Ninja 바이너리 4종으로 깔끔하게 떨어진다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: `.basalt` 하이브리드 양자화, 모델별 전용 드래프터 &amp; 3-Way 전문가 라우팅
            </h3>
            <p>
              Basalt가 범용 GGUF 로더보다 Blackwell 위에서 한 체급 높은 처리량을 내는 핵심 설계는 3가지다:
            </p>
            <ul>
              <li><strong>NVFP4 + DQ6_K 혼합 정밀도 `.basalt` 팩:</strong> 어텐션과 민감한 레이어에는 고정밀도를 유지하고 대다수 전문가 가중치는 Blackwell 네이티브 <strong>NVFP4</strong> 및 <strong>DQ6_K</strong>로 패킹한다. <code>int8</code> KV 캐시와 탄력적(Elastic) KV 백킹(<code>+172 MiB</code> 등 실시간 압축·해제)으로 262K~1M 장기 컨텍스트에서도 VRAM 고갈을 방어한다.</li>
              <li><strong>모델 패밀리별 맞춤형 추측 디코딩(Speculative Drafters):</strong> 모든 모델에 똑같은 드래프터를 붙이지 않는다. <code>Qwen3.8-Flash-Next</code>에는 <strong>MTP</strong>, <code>DeepSeek-V4.1-Flash</code>·<code>Inkling 2 Mini</code>·<code>ERNIE-5.5-Flash</code>에는 <strong>DSpark</strong>, <code>Qwen3.8-27B</code>·<code>Qwen4-35B-A3B</code>에는 <strong>DFlash 2</strong>, <code>Hy4-flash</code>에는 <strong>DFly2</strong>를 기본 활성화해 평균 2.4~3.5개 토큰을 한 번에 수락시킨다.</li>
              <li><strong>멀티 GPU 피어 + 호스트 RAM 상주 전문가(<code>resident-experts</code>) &amp; NVDEC 비전:</strong> <code>"gpu-mode": "peer"</code>로 다중 GPU를 묶고 부족분은 호스트 RAM에 상주시킨다. 또한 <code>--vision</code> 플래그로 이미지·PDF는 물론 Qwen4·Flash-Next용 비디오 프레임을 GPU NVDEC(또는 CPU)로 직접 디코딩해 멀티모달 API 요청을 처리한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Basalt Blackwell(sm_120 / GB10) 특화 MoE &amp; Speculative Decoding 엔진 구조</span>
                <span class="schematic-badge">CUDA 13 · NVFP4 · OpenAI &amp; Anthropic Dual API</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Dual API &amp; Vision Ingest</div>
                  <div class="schematic-desc">
                    OpenAI + <strong>Anthropic API</strong> 네이티브 서빙<br>
                    PDF·이미지·비디오(<strong>NVDEC GPU 디코딩</strong>)<br>
                    4+ 멀티 슬롯 동시 요청 및 Prefix 캐싱
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Elastic KV &amp; Peer/RAM MoE</div>
                  <div class="schematic-desc">
                    <code>NVFP4-DQ6_K</code> <code>.basalt</code> 팩 + <code>int8</code> 탄력 KV<br>
                    VRAM(76%+) → Peer GPU → <strong>System RAM</strong> 분산<br>
                    <code>resident-experts</code>로 지연 없는 전문가 호출
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Model-Specific Drafters</div>
                  <div class="schematic-desc">
                    <strong>MTP</strong> · <strong>DSpark</strong> · <strong>DFlash 2</strong> · <strong>DFly2</strong> 자동 매칭<br>
                    Blackwell(sm_120) &amp; GB10(12.1) 전용 커널<br>
                    드래프트 수락률 70~81%로 <strong>300+ tok/s</strong> 달성
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 웹 UI 실화면 — jesdga95/basalt 실시간 309 tok/s 디코드 &amp; VRAM·Peer·RAM 전문가 분포 모니터</span>
              </div>
              <img src="../assets/images/demo_basalt.png" alt="Basalt Local Inference Server Live Web UI Dashboard" class="showcase-img">
              <p class="showcase-caption">
                ▲ jesdga95/basalt 공식 웹 UI 실화면. 마지막 요청 기준 디코드 309.0 tok/s, 프리필 9,457 tok/s 지표와 함께 우측 상단에 전문가(Experts) 조회 분포(VRAM 76.3% · Peer card 17.5% · CPU-RAM 6.2%)가 육각형 히트맵으로 실시간 표시되며, 하단 4개 슬롯에서 드래프터 수락률과 탄력적 KV 캐시 상태까지 투명하게 추적한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 하드웨어 분기점: 범용 런타임과 아키텍처 특화 커널의 2원화
            </h3>
            <p>
              Basalt의 등장은 로컬 추론 소프트웨어 생태계가 한 단계 성숙하며 전문화(Specialization)로 접어들었음을 시사한다:
            </p>
            <ul>
              <li><strong>데이터센터급 기법의 책상 위 이식:</strong> 1인·커뮤니티 주도 MIT 오픈소스 프로젝트가 CUDA 13, NVFP4, 멀티 GPU 피어 통신, 모델별 전용 추측 디코더까지 묶어 상용 엔터프라이즈 서빙 엔진을 위협하는 속도를 냈다. 특히 <code>Strata</code>를 포크해 Blackwell 하드웨어 계층에 깊숙이 파고든 전략이 유효했다.</li>
              <li><strong>명확한 진입 장벽과 리눅스 런타임 제약:</strong> 반대로 말하면 이 속도는 철저한 하드웨어 제약 위에서 나온다. CUDA 13과 compute capability 12.0(Blackwell) 또는 GB10/N1X가 필수이며, 프리빌드 리눅스 바이너리는 `glibc 2.38`·`GCC 13+` 이상을 요구해 Ubuntu 22.04에서는 컨테이너나 소스 빌드가 필요하다. 오늘 1위를 차지한 `Magnitude`가 "내가 이미 가진 모든 맥·PC·SSD"를 겨냥한다면, `Basalt`는 "최신 Blackwell 워크스테이션의 한계치를 뚫는 레이싱 머신"이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 최신 실리콘의 진가는 범용 호환성이 아니라 '전용 기어'에서 터진다
            </h3>
            <p>
              좋은 엔진이 모두를 만족시킬 필요는 없다. 때로는 구형 지원을 과감히 버리고 단 하나의 아키텍처에 영혼을 깎아 넣는 편이 훨씬 멀리 간다.
            </p>
            <p>
              <strong><code>jesdga95/basalt</code></strong>는 Blackwell 세대 개인용 AI 워크스테이션이 단순한 게임·렌더링 PC가 아니라 <strong>100만 토큰 프론티어 모델 서빙 노드</strong>로 변모하는 순간을 가장 날카롭게 증명하고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Basalt+local+inference+engine+Blackwell+CUDA" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://basalt.jgulfo.com" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지 (basalt.jgulfo.com)
              </a>
              <a href="https://github.com/jesdga95/basalt" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
