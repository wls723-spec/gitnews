# -*- coding: utf-8 -*-
# Story 1: magnitudedev/magnitude (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] magnitudedev/magnitude : COVER STORY              -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_magnitude.jpg" alt="Magnitude GPU RAM SSD Tiered Local AI Inference Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 GitHub 트렌딩 폭발 · 오늘 ★1,026 (총 ★11,667) · Apache-2.0</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">magnitudedev / magnitude</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"VRAM 장벽을 부수고 GPU·RAM·NVMe SSD를 하나로 묶다" — 일상 하드웨어에서 초거대 MoE 모델을 돌리는 오픈소스 추론 엔진 <code>Magnitude</code></span>
            </h2>

            <div class="article-subheadline">
              희소 MoE 모델의 '활성 전문가 5%' 특성을 파고들어 SSD에서 RAM, VRAM으로 가중치를 실시간 프리페치하고 칩별 커널을 자동 컴파일해 맥북·PC에서도 클라우드 없는 에이전트 추론을 구현하다
            </div>
            <p class="article-snippet">
              최신 오픈소스 프론티어 모델이 수십~수백 GB로 불어나면서 일반 개발자의 맥북이나 게이밍 PC는 메모리 용량 한계에 가로막혀 왔습니다. 오늘 하루에만 별 <strong>1,026개</strong>가 추가되며 총 <strong>11,667 스타</strong>를 돌파한 Rust 기반 추론 엔진 <strong><code>magnitudedev/magnitude</code></strong>(Apache-2.0)는 모델을 GPU·시스템 RAM·NVMe SSD 3계층으로 분산 배치한 뒤 토큰 생성마다 다음 전문가를 선제 적재(Prefetch)하고, <strong>Pi·OpenCode·Hermes·Codex·Claude Code</strong>를 클릭 한 번으로 로컬 모델에 연결합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 12GB VRAM 그래픽카드 앞에서 멈춰 섰던 '로컬 AI'의 벽을 넘다
            </h3>
            <p>
              2026년 오픈소스 AI 생태계의 가장 아이러니한 병목은 모델 품질이 아니라 <strong>'메모리 용량세(Memory Tax)'</strong>다. <code>Qwen 4 35B A3B</code>나 <code>DeepSeek-V4.1-Flash</code>처럼 오픈 웨이트 모델의 지능은 상용 API를 바짝 추격했지만, 19~44GB에 달하는 양자화 파일조차 흔한 12GB RTX 3060이나 24GB~48GB 맥북 앞에선 그림의 떡이었다. 운영체제의 디스크 스왑에 기대는 순간 추론 속도는 초당 1~2토큰으로 추락하고 시스템 전체가 얼어붙기 일쑤였다.
            </p>
            <p>
              오늘 GitHub 트렌딩 최상단(오늘 ★1,026 · 총 ★11,667)을 휩쓴 <strong><code>magnitudedev/magnitude</code></strong>는 이 문제를 하드웨어 증설이 아닌 <strong>스토리지 계층 스케줄링과 칩 맞춤형 커널 컴파일</strong>로 정면 돌파한다. Apple Silicon(M4 Pro·M5 Pro), NVIDIA(RTX 3060·3090·5090·DGX Spark), AMD, Intel GPU는 물론 CPU 단독 환경까지 가리지 않고 실행 파일 하나로 설치되며, 로컬 에이전트들이 동시에 뿜어내는 긴 컨텍스트 요청을 클라우드 API 비용 0원으로 받아낸다.
            </p>

            <div class="editorial-quote">
              <p>
                "오늘날 대형 오픈 모델 대부분은 수백 개의 작은 조각으로 나뉜 초희소 MoE(Mixture-of-Experts)이며, <strong>토큰 하나를 생성할 때마다 실제로 활성화되는 전문가는 약 5%뿐</strong>이다. <strong>Magnitude는 공유 레이어와 핵심 전문가를 VRAM에, 차순위 전문가를 시스템 RAM에, 나머지를 NVMe SSD에 배치한 뒤 매 토큰마다 GPU가 필요로 하기 직전에 다음 전문가를 미리 끌어올린다.</strong>"
              </p>
              <small>— magnitudedev / magnitude 공식 아키텍처 문서 &amp; 벤치마크 리포트 (Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 'GPU+RAM+SSD 3단 스트리밍'이 에이전트 시대의 게임 체인저인가
            </h3>
            <p>
              지금까지 로컬 추론 엔진의 문법은 단순했다. "모델 전체를 VRAM에 욱여넣고, 넘치면 포기하거나 느려지는 걸 감수하라." 하지만 코딩 에이전트(Codex, OpenCode, Hermes, Pi, Cline)가 백그라운드에서 파일을 읽고 테스트를 돌리며 분당 수만 토큰을 주고받는 시대에는 <strong>단일 챗봇이 아닌 동시 에이전트(Concurrent Agents)를 버틸 수 있는 유연한 메모리와 공유 프리픽스 캐시</strong>가 필수다.
            </p>
            <p>
              Magnitude의 <code>v0.3.16</code> 공식 벤치마크는 그 파괴력을 수치로 증명한다. <code>Inkling 2 Mini</code>(총 26.4B · 활성 5.4B · 128 전문가)를 NVFP4 19GB로 돌릴 때 RTX 5090(32GB)+64GB RAM+PCIe 5.0 SSD 환경에서 프리필 <strong>16,933 tok/s</strong>·디코드 <strong>396 tok/s</strong>를 기록했고, 44GB 용량의 <code>Qwen 4 35B A3B</code> 역시 RTX 5090에서 디코드 <strong>241 tok/s</strong>, 24GB RTX 3090에서 <strong>88 tok/s</strong>, 맥 미니 M5 Pro(48GB)에서 <strong>75 tok/s</strong>를 뽑아냈다. 심지어 12GB VRAM RTX 3060에서도 <code>IQ3_S</code>(11GB) 기준 <strong>73 tok/s</strong>(NVFP4 19GB 기준 23 tok/s)로 실사용 가능한 속도를 지킨다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 3계층 MoE 프리페치, 온칩 커널 튜닝 &amp; 제로 웨어 Direct I/O
            </h3>
            <p>
              Magnitude가 "모든 기기에 같은 범용 커널을 얹는" 기존 로컬 런타임들과 결정적으로 갈라지는 지점은 3가지 저수준 엔지니어링에 있다:
            </p>
            <ul>
              <li><strong>읽기 전용 Direct Uncached SSD 스트리밍:</strong> OS 페이지 캐시나 스왑을 경유해 PC를 버벅이게 만드는 대신, 비캐시 직접 읽기(Direct Uncached Read)로 NVMe SSD에서 RAM을 거쳐 VRAM으로 전문가를 순수 읽기 전용으로 실어 나른다. 쓰기 작업이 전혀 없어 SSD 수명 저하(Flash Wear)가 0에 수렴한다.</li>
              <li><strong>실행 머신 맞춤형 커널 컴파일 &amp; 최적 드래프터 페어링:</strong> 모델을 다운로드하는 순간 사용자의 정확한 GPU/CPU 미세아키텍처를 프로파일링해 모델별 연산 커널을 자동 컴파일·최적화하고, <code>DFlash 2</code> 같은 최적의 추측 디코딩(Speculative Decoding) 드래프터를 자동 결합한다.</li>
              <li><strong>동적 KV 메모리 축소(Flexing KV) &amp; 원클릭 에이전트 연결:</strong> 에이전트 세션이 유휴 상태로 들어가면 KV 캐시 점유량을 즉시 줄여 다른 데스크톱 작업의 반응성을 보장하며, Pi·OpenCode·Hermes·OpenClaw·Codex·Claude Code·Oh My Pi·Cline 및 OpenAI 호환 엔드포인트와 원클릭으로 맞물린다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Magnitude 3-Tier (VRAM · RAM · NVMe SSD) MoE 스트리밍 &amp; 에이전트 런타임 구조</span>
                <span class="schematic-badge">Rust Engine · Zero-Swap Direct Read · Apache-2.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Machine Profiler &amp; Auto-Kernel</div>
                  <div class="schematic-desc">
                    Apple Silicon·NVIDIA·AMD·Intel 자동 감지<br>
                    칩·모델 맞춤형 커널 <strong>즉시 컴파일 최적화</strong><br>
                    <code>DFlash 2</code> 등 추측 디코딩 드래프터 결합
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. 3-Tier MoE Predictive Prefetch</div>
                  <div class="schematic-desc">
                    VRAM(공유 레이어·고빈도) + RAM + NVMe SSD<br>
                    활성 전문가(~5%) 예측 및 <strong>선제 비동기 적재</strong><br>
                    읽기 전용 Direct I/O로 <strong>SSD 마모 0%</strong> 보장
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Flexing KV &amp; One-Click Agents</div>
                  <div class="schematic-desc">
                    공유 프리픽스 캐시 + 유휴 세션 KV 자동 축소<br>
                    Pi·OpenCode·Hermes·Codex <strong>원클릭 연동</strong><br>
                    GGUF 호환 &amp; 완전 오프라인 <strong>토큰 비용 $0</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 배포 포털 및 데스크톱 UI 실화면 — magnitude.dev 모델 프로파일러 &amp; 크로스플랫폼 런타임</span>
              </div>
              <img src="../assets/images/demo_magnitude.png" alt="Magnitude Official Portal and Local Desktop App UI" class="showcase-img">
              <p class="showcase-caption">
                ▲ magnitude.dev 공식 실화면. macOS(Apple Silicon/Intel), Windows x64, Linux(.deb/.rpm/pacman) 데스크톱 앱과 헤드리스 CLI(<code>curl -fsSL https://magnitude.dev/install.sh | sh</code>)를 모두 지원하며, 사용자의 맥북 프로·메모리·디스크 여유 공간을 자동 진단해 최적의 GGUF 모델을 추천한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 산업 분기점: 토큰 종량제 클라우드 독점에 맞선 '개인 컴퓨트'의 반격
            </h3>
            <p>
              Magnitude의 급부상은 AI 인프라 시장의 중심축이 어떻게 이동하는지 선명히 보여준다:
            </p>
            <ul>
              <li><strong>에이전트 시대의 API 청구서 쇼크 탈출:</strong> 채팅 1~2줄 주고받던 시절과 달리, 코딩·리서치 에이전트가 하루 종일 백그라운드에서 도는 환경에서는 클라우드 토큰 과금이 순식간에 월 수백 달러로 치솟는다. Apache-2.0으로 풀린 Magnitude는 이미 책상 위에 놓인 노트북의 RAM과 초고속 NVMe SSD를 연산 파이프라인의 일부로 편입시켜 한계 비용을 전기료 수준으로 낮춘다.</li>
              <li><strong>GGUF 생태계와의 공존 및 향후 과제:</strong> 독자 포맷을 강요하지 않고 Hugging Face의 기존 GGUF 생태계와 파인튜닝 모델을 그대로 수용하면서도, 하드웨어별 커널 튜닝으로 성능을 끌어올린 점이 영리하다. 다만 NVMe SSD 대역폭(PCIe 3.0 대 5.0)과 활성 전문가 크기에 따라 디코드 속도가 크게 갈리므로, 극단적으로 큰 모델을 구형 스토리지에 걸면 여전히 프리필·디코드 지연이 발생한다는 물리적 제약은 남아 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 가장 강력한 AI 클라우드는 이미 당신의 SSD 안에 있다
            </h3>
            <p>
              수년 동안 우리는 더 똑똑한 AI를 쓰려면 GPU를 더 사거나 데이터센터에 구독료를 내야 한다고 배웠다.
            </p>
            <p>
              <strong><code>magnitudedev/magnitude</code></strong>는 그 고정관념을 한 줄의 스케줄링 원리로 뒤집는다. <strong>VRAM과 RAM, 그리고 수백 GB씩 비어 있던 NVMe SSD가 하나의 파이프라인으로 엮이는 순간</strong>, 당신의 평범한 랩톱은 더 이상 클라우드 터미널이 아니라 온전한 프론티어 추론 노드가 된다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Magnitude+open+source+inference+engine+GPU+RAM+SSD" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://magnitude.dev" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지 &amp; 벤치마크
              </a>
              <a href="https://github.com/magnitudedev/magnitude" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
