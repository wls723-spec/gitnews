# -*- coding: utf-8 -*-
# Story 4: Niko1221/Strata (Big AI models on any consumer hardware)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] Niko1221/Strata                                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_strata.jpg" alt="Strata Cross-Vendor Consumer GPU Inference Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #4 · LOCAL INFERENCE</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 트렌딩 4위 · 오늘 ★787 급등(총 ★51,925) · 전 GPU 벤더 원클릭 지원 · MIT</span>
              <span class="platform-tag">GitHub Trending #4</span>
              <span class="platform-tag">Niko1221 / Strata</span>
            </div>

            <h2 class="article-headline">
              "NVIDIA부터 AMD·Intel Arc·Apple Silicon까지 원클릭 설치" — 초대형 AI를 내 PC에 올리는 오픈 추론 엔진 <code>Strata</code>
            </h2>

            <div class="article-subheadline">
              복잡한 CUDA·ROCm 환경 설정 없이 <code>v0.2.28</code> 데스크톱 앱·터미널 모니터 한 번으로 <code>Qwen4-35B-A3B</code>·<code>Hy4-Flash</code>를 6GiB 그래픽카드에서도 띄우고 <code>strata connect</code>로 코딩 에이전트와 직결하는 MIT 엔진
            </div>
            <p class="article-snippet">
              최신 오픈 웨이트 모델(Qwen4, Tencent Hy4-Flash, Inkling 2 Mini)이 매일 쏟아져도 일반 개발자가 내 PC에서 돌리려면 CUDA 버전 충돌, GGUF 샤드 분할, ROCm 플래그와 씨름해야 했습니다. 오늘 하루 별 <strong>787개</strong>가 몰리며 누적 <strong>★51,925</strong>를 찍은 C++ 기반 MIT 오픈소스 <strong><code>Niko1221/Strata</code></strong>는 Windows·Linux·macOS 원클릭 인스톨러 하나로 하드웨어에 맞는 엔진(<code>strata-q4-lite</code> 등)을 자동 내려받아 <strong>6~12GiB 소비자용 GPU에서도 대형 MoE 모델을 즉각 가동</strong>하게 해줍니다.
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
              <i data-lucide="flame"></i> 1. 리드: 모델은 열렸는데 내 그래픽카드에서 돌리는 문턱이 아직도 높았다
            </h3>
            <p>
              어제와 오늘 오픈 웨이트 커뮤니티의 화두는 단연 <code>Qwen4-35B-A3B</code>와 <code>Tencent Hy4-Flash</code> 같은 초거대 하이브리드 MoE 모델들이다. 하지만 막상 개인 워크스테이션에 올려보려 하면 곧장 현실의 벽에 부딪힌다. AMD Radeon RX 7900·9070 유저는 ROCm/HIP 컴파일에 막히고, Intel Arc 리눅스 유저는 백엔드 빌드에 좌절하며, Windows 데스크톱 유저는 수십 기가바이트짜리 양자화 팩(<code>UD-IQ4_XS</code>, <code>SQ-64</code>) 중 내 VRAM과 시스템 RAM에 맞는 버전을 고르다가 지쳐 떨어지기 일쑤다.
            </p>
            <p>
              <strong><code>Niko1221/Strata</code></strong>(총 <strong>★51,925</strong> · 포크 <strong>6,016회</strong> · MIT)는 바로 그 "설치와 하드웨어 파편화"의 고통을 통째로 제거하며 폭발적 지지를 얻고 있다. 12월 5일 배포된 <strong><code>v0.2.28</code></strong> 및 <strong><code>Control 0.1.75.2</code></strong> 업데이트에서는 Apple Silicon용 <code>strata-q4-lite</code> 엔진 패키지와 AMD Radeon RX 6000/7000/9000 리눅스 최적화, MTP 드래프팅·2-스텝 루프 토글, 비전('Read pictures') 샤드 자동 로딩, 그리고 <code>fp16</code>·<code>fp8</code>·<code>k8v8</code> KV 캐시 선택 기능까지 GUI/CLI에 모두 담아냈다.
            </p>

            <div class="editorial-quote">
              <p>
                "무료이고, 오픈소스이며, 온전히 당신의 컴퓨터에서 돌아간다. <strong>설치 프로그램을 실행하면 첫 시작 시 당신의 그래픽카드(NVIDIA·AMD·Intel·Apple)에 딱 맞는 엔진만 자동으로 받아오며</strong>, <code>Qwen4-35B-A3B</code> 모든 팩을 최소 6GiB GPU나 16GiB Mac에서도 시동할 수 있다."
              </p>
              <small>— Strata v0.2.28 (Niko1221/Strata · MIT License)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '하드웨어 4대 진영'을 아우르는 로컬 AI 런타임 전쟁
            </h3>
            <p>
              그동안 로컬 AI 추론 시장은 사실상 "NVIDIA CUDA 우선, 나머지는 알아서 빌드"라는 암묵적 계급 구조 아래 있었다. 그러나 2026년 들어 AMD의 Strix Halo(Ryzen AI Max)·Radeon RX 9000 시리즈, Intel Arc, Apple Silicon 통합 메모리 머신, 그리고 개인용 DGX Spark까지 소비자 하드웨어가 다극화되면서 단일 벤더에 갇히지 않는 통합 런타임의 가치가 급상승했다.
            </p>
            <p>
              <code>Strata</code>는 여기에 <strong>"모델 패밀리별 맞춤형 셰이프 엔진(Model-shape engine) + 하드웨어 메모리 티어링"</strong>이라는 영리한 해법을 내놨다. 예컨대 <code>Qwen4-35B-A3B</code>는 12GiB GPU용 <strong>Strata Compact(11.49 GB)</strong>, 24GiB용 <strong>Balanced(22.64 GB)</strong>, 32GiB용 <strong>Ultra(28.08 GB)</strong>로 정교하게 패키징했고, 거대한 <code>Tencent Hy4-Flash</code>는 시스템 RAM 용량(64/96/128 GiB)과 소형 VRAM(8~16 GiB)을 결합해 굴리는 <code>SQ-64</code>·<code>SQ-96</code>·<code>SQ-128</code> 팩으로 쪼개 놓았다. ISTA-DASLab(GSQ-RCO)과 Unsloth 양자화 팩을 1급 시민으로 통합한 점도 실전성을 끌어올린 요인이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 데스크톱 제어판 × 터미널 모니터 × <code>strata connect</code> 에이전트 브리지
            </h3>
            <p>
              <code>Strata</code>는 단순한 채팅 GUI 래퍼가 아니라, 모델 형태별 전용 엔진과 코딩 에이전트 연동을 결합한 3계층 로컬 인프라다:
            </p>
            <ul>
              <li><strong>Control 데몬 &amp; 셰이프별 전용 엔진 자동 배포:</strong> <code>Control(0.1.75.2)</code> 레이어가 호스트의 OS·GPU 아키텍처를 감지해 Qwen4용 <code>strata-q4-lite</code>, Inkling/Ling 엔진, Hy4 엔진 중 필요한 바이너리만 선택적으로 업데이트·격리 구동한다. 이미 받은 엔진은 건드리지 않고 새 모델 셰이프 엔진만 차등 내려받는 구조라 업데이트가 가볍다.</li>
              <li><strong>실시간 하드웨어 텔레메트리 &amp; 라이브 코드 프리뷰:</strong> 데스크톱 앱(<code>app-chat.png</code>)은 채팅과 파일 탐색기, 실시간 코드 프리뷰를 나란히 띄워주며, 터미널 앱(<code>strata launch</code>)은 모델 활성도·토큰 생성 속도(tok/s)·VRAM/RAM 점유율·최근 API 요청 로그를 실시간 대시보드로 추적한다.</li>
              <li><strong><code>strata connect</code> 원라인 에이전트 직결:</strong> 로컬 추론 서버는 OpenAI 호환 API와 Anthropic 호환 API를 동시에 노출한다. 터미널에서 <code>strata connect</code>를 실행하면 <strong>Claude Code, Codex CLI, OpenCode, oh-my-pi, pi.dev, Hermes Agent, OpenClaw</strong>에 로컬 엔드포인트를 즉시 연결해 API 과금 0원의 오프라인 코딩 에이전트를 가동한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Strata 크로스 벤더 로컬 AI 추론 &amp; 에이전트 연결 파이프라인</span>
                <span class="schematic-badge">NVIDIA/AMD/Intel/Apple · Control 0.1.75.2 · OpenAI &amp; Anthropic APIs</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Auto Hardware Profiling</div>
                  <div class="schematic-desc">
                    RTX 20~50·RX 6000~9000·Intel Arc·M1+ 감지<br>
                    RAM/VRAM 티어별 <strong>Compact·Balanced·SQ</strong> 추천<br>
                    CUDA·HIP·Metal 전용 엔진 자동 다운로드
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Shape-Optimized Engine</div>
                  <div class="schematic-desc">
                    <code>strata-q4-lite</code>·Hy4·Inkling 전용 엔진 구동<br>
                    MTP 드래프팅·비전(Picture) 샤드·<code>fp8/k8v8</code> 캐시<br>
                    6~12GiB GPU에서도 <strong>대형 MoE 가속 실행</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Unified Studio &amp; Agent API</div>
                  <div class="schematic-desc">
                    데스크톱 채팅 + 라이브 프리뷰 + 터미널 모니터<br>
                    <code>strata connect</code>로 Claude Code·Codex 직결<br>
                    계정·클라우드 전송 제로, <strong>100% 온디바이스 프라이버시</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 실화면 — Strata 데스크톱 앱 채팅·파일·라이브 코드 프리뷰 통합 워크스페이스</span>
              </div>
              <img src="../assets/images/demo_strata.png" alt="Strata Desktop App Chat Files and Live Code Preview Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ Niko1221/Strata 공식 저장소에 공개된 데스크톱 앱 실구동 화면. 단일 창 안에 로컬 AI 채팅, 파일 트리, 실시간 코드 프리뷰가 통합되어 있으며, 터미널에서는 GPU 메모리·생성 속도·MTP 드래프팅 상태를 실시간 모니터링할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 산업 분기점: 로컬 추론의 'Ollama/LM Studio' 구도를 흔드는 순수 MIT 엔진
            </h3>
            <p>
              그동안 일반 사용자용 로컬 LLM 런처 시장은 편리하지만 폐쇄적 바이너리 비중이 큰 LM Studio와, CLI 편의성은 높지만 Windows/AMD/신형 MoE 최적화 속도가 아쉽다는 평을 듣던 Ollama가 양분해 왔다:
            </p>
            <ul>
              <li><strong>완전 MIT 오픈소스 + 양자화 리서치 생태계 직결:</strong> <code>Strata</code>는 소스 코드와 Control 업데이트 메커니즘 전체를 MIT 라이선스로 공개하는 동시에, ISTA-DASLab·Unsloth·agentionai 같은 최전선 양자화 랩들의 최신 포맷(<code>GSQ-RCO</code>, <code>UD-IQ4_XS</code>, <code>NVFP4</code>)을 출시 당일 단위로 엔진에 태우는 기민함을 보였다. 후원사(Linger, Olares)와 GitHub Sponsors만으로 유지되는 커뮤니티 모델 역시 개발자 신뢰를 얻은 배경이다.</li>
              <li><strong>로컬 코딩 에이전트 비용 제로화의 전초기지:</strong> <code>Claude Code</code>와 <code>Codex CLI</code> 같은 에이전트가 하루에 수백만 토큰을 소비하면서, 클라우드 API 요금 폭탄을 피하려는 개인·보안 중시 기업들에게 "내 PC의 24GiB GPU + Strata"는 가장 현실적인 대안이 되고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 하드웨어 로고를 묻지 않고 "내 책상 위에서" 프론티어를 돌린다
            </h3>
            <p>
              불과 1년 전만 해도 35B~100B급 멀티모달 모델과 코딩 에이전트를 로컬에서 굴리려면 리눅스 드라이버를 깎아낼 줄 아는 시스템 해커의 인내심이 필요했다.
            </p>
            <p>
              <code>Niko1221/Strata</code>가 보여준 5만 1천 스타의 열기는, 이제 그래픽카드 제조사나 OS를 가리지 않고 <strong>더블클릭 한 번으로 내 책상 위 하드웨어를 프론티어 AI 워크스테이션으로 바꾸는 시대</strong>가 열렸음을 알리는 신호탄이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Niko1221+Strata+local+AI+inference+engine" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/Niko1221/Strata" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
