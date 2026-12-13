# -*- coding: utf-8 -*-
# Story 5: AlexsJones/llmfit

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] AlexsJones/llmfit                                 -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_llmfit.jpg" alt="AlexsJones llmfit Rust GPU Cluster and Local LLM Sizing Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🦀 오늘 ★193 (총 ★40,157 · 포크 2,736) · MIT · v1.1.24</span>
              <span class="platform-tag">Rust LLM Sizing</span>
              <span class="platform-tag">AlexsJones / llmfit</span>
            </div>

            <h2 class="article-headline">
              "vLLM 띄우기 전에 터질지 말지 1초 만에 안다" — 쿠버네티스 GPU 클러스터 계획까지 품은 Rust <code>llmfit v1.1.24</code>
            </h2>

            <div class="article-subheadline">
              로컬 Apple Silicon·CUDA·ROCm부터 멀티노드 Kubernetes/Ray B200 GPU 풀까지 메모리 대역폭·TP/PP 샤딩·동시 접속자 수를 계산하는 MIT 단일 바이너리
            </div>
            <p class="article-snippet">
              수백억 파라미터 오픈웨이트 모델을 내려받아 1시간 넘게 vLLM을 올리다가 `CUDA OOM`이나 잘못된 텐서 병렬(TP) 분할로 튕겨 본 적 없는 개발자는 없을 것입니다. 총 <strong>40,157스타</strong>를 돌파하고 어제(12월 13일) 최신 <strong><code>v1.1.24</code></strong>를 배포한 Rust 기반 CLI/TUI <strong><code>AlexsJones/llmfit</code></strong>(오늘 <strong>+193스타</strong>)은 이제 단일 PC 사이징 도구를 넘어섰습니다. <code>v1.1.23~24</code>에서 <strong>Kubernetes GPU 자동 탐색·Cluster Plan TUI 페이지·Blackwell 대역폭 보정</strong>까지 탑재하며 멀티노드 LLM 인프라의 사전 검증 표준으로 도약했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 40GB 모델을 24GB GPU에 구겨 넣는 '추측 게임'을 끝낸 단 하나의 Rust 명령어
            </h3>
            <p>
              2026년 로컬·사내 AI 엔지니어의 하루는 끝없는 스펙 계산으로 시작된다. <em>"내 M5 맥북 24GB 통합 메모리에서는 Q4_K_M 양자화가 몇 tok/s 나올까? 8노드 GPU 클러스터에 GLM-5.3을 3장씩 쪼개 띄우면 vLLM이 시작 시점에 거부하지 않을까?"</em> 모델 카탈로그에는 GGUF, AWQ, GPTQ, EXL2, FP8, NVFP4까지 양자화 변종이 수천 개씩 쏟아지지만, 정작 "내 하드웨어에서 진짜 쾌적하게 도는가"를 한눈에 보여주는 계기판은 없었다.
            </p>
            <p>
              <strong><code>AlexsJones/llmfit</code></strong>은 터미널에서 단 여섯 글자(<code>llmfit</code>)를 치는 순간 CPU 코어, 가용 RAM, 개별/통합 GPU(CUDA·Apple Metal·AMD ROCm·Intel OneAPI)와 설치된 런타임(Ollama, llama.cpp, MLX, Docker Model Runner, LM Studio, vLLM)을 즉시 스캔한다. 그리고 수백 개 모델의 메모리 점유, 예상 토큰 속도(tok/s), 품질, 컨텍스트 길이를 4차원으로 점수화해 '내 기계에 딱 맞는(Fit) 순위표'로 펼쳐 보인다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>vLLM을 띄우는 데 1시간을 허비하고 크래시 로그를 보기 전에 먼저 확인하라.</strong> 대부분의 모델은 3장 GPU로 나눌 수조차 없다. <strong><code>llmfit</code>은 vLLM이 수락할 텐서·파이프라인 병렬 배치만 골라내고, 맞지 않으면 시작 전에 단호히 불가 판정을 내린다.</strong>"
              </p>
              <small>— AlexsJones/llmfit Cluster Mode(v1.1.22~24) 설계 안내 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 12월 12~13일 연타 릴리스(<code>v1.1.23~24</code>)가 여는 쿠버네티스 클러스터 시대
            </h3>
            <p>
              단순한 노트북용 GPU 계산기였다면 4만 스타를 넘긴 지금 시점에 다시 릴리스마다 화제를 모으지는 않았을 것이다. <code>llmfit</code>이 최근 폭풍 성장을 이어가는 이유는 개인 맥북에서 대규모 엔터프라이즈 GPU 클러스터로 전장을 넓혔기 때문이다.
            </p>
            <p>
              12월 초 <code>v1.1.22</code>에서 노드 내 텐서 병렬(TP)과 노드 간 파이프라인 병렬(PP) 계산을 도입한 데 이어, 12월 12일 <code>v1.1.23</code>은 <strong><code>llmfit cluster init --kubernetes</code>를 통한 Kubernetes 클러스터 GPU 자동 탐색과 TUI 내 전용 <code>Cluster Plan</code> 페이지(<code>K</code> 단축키)</strong>를 탑재했다. 바로 다음 날인 12월 13일에는 <strong>Blackwell(B200) 아키텍처 대역폭 보정과 Kubernetes VRAM 거부 사유 문구 정교화</strong>를 담은 <code>v1.1.24</code>가 곧바로 배포됐다. 이제 8노드 52장 B200 풀(9,311GB VRAM)에서도 <code>TP32 PP=1</code> 샤딩이 어떤 GPU 슬롯을 점유하고 4k 컨텍스트 기준 동시 세션을 288개까지 감당하는지 터미널 그리드 한 화면으로 시뮬레이션한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 메모리 대역폭 물리 모델, 커뮤니티 실측 PR, 그리고 Read-Only 클러스터 탐색
            </h3>
            <p>
              어떻게 <code>llmfit</code>은 밀집(Dense) 모델뿐만 아니라 MoE(전문가 혼합) 모델의 실제 활성 파라미터와 동시 세션 KV 캐시까지 오차 없이 산출할까? 워크스페이스(<code>llmfit-core</code>, <code>llmfit-tui</code>, <code>llmfit-desktop</code>, <code>llmfit-python</code>)는 네 가지 엔지니어링 기둥 위에 서 있다:
            </p>
            <ul>
              <li><strong>MoE·컨텍스트 래더·KV 캐시 정밀 물리 모델:</strong> 단순 파라미터 수 × 양자화 비트로 끝내지 않고, MoE 모델의 활성 파라미터 비율과 <code>fp16</code>/<code>fp8</code> KV 캐시, OS 예약 메모리, SSD 모델 저장 공간 여유분(<code>llmfit storage --keep 3 --json</code>)까지 함께 계산한다. <code>llmfit info "&lt;model&gt;"</code>를 치면 모든 추정치가 어떤 수식과 가정에서 나왔는지 근거와 검증 명령까지 투명하게 출력한다.</li>
              <li><strong>실측 기반 크라우드소싱 루프 (<code>llmfit bench --share</code>):</strong> 추측을 실제 숫자로 대체하기 위해 TUI 안에서 로컬 서버에 직접 추론 벤치마크를 돌리고, <code>gh</code> CLI나 별도 계정 없이도 결과를 GitHub PR로 바로 기여할 수 있다. 병합된 실측값은 다음 릴리스에 실려 동일 하드웨어 사용자에게 추정치 대신 <code>✓</code> 실측 tok/s로 표시된다.</li>
              <li><strong>무변경(Read-Only) Kubernetes &amp; Ray 클러스터 플래너:</strong> <code>llmfit cluster init --kubernetes</code> 또는 <code>--ray-url</code>을 실행하면 현재 유휴 GPU 자원만 한 번 읽어 <code>cluster.toml</code>을 생성할 뿐, 클러스터에 파드나 잡을 절대 스케줄링하지 않는다. TUI에서는 <code>p</code>(정밀도)·<code>n</code>(노드)·<code>f</code>(경계 적합)·<code>c</code>(컨텍스트 래더)·<code>v</code>(KV 정밀도)·<code>u</code>(동시 사용자) 토글을 누르며 실시간으로 최적 배치를 찾는다.</li>
              <li><strong>에이전트·오케스트레이터용 JSON &amp; REST API 서버 (<code>llmfit serve</code>):</strong> <code>llmfit recommend --json</code>은 <code>v1.1.22~23</code>에서 안정적 코드 값(<code>--codes</code>)을 도입해 자동 배포 스크립트나 코딩 에이전트가 파싱하기 쉽게 다듬었고, Docker 이미지(<code>ghcr.io/alexsjones/llmfit serve --port 8787</code>)로 올리면 <code>/api/v1/system</code>, <code>/api/v1/models</code> REST API와 웹 UI까지 즉시 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">llmfit v1.1.24 하드웨어 프로파일링 &amp; Kubernetes/Ray Cluster Plan 아키텍처</span>
                <span class="schematic-badge">Rust Workspace · CUDA / Metal / ROCm / K8s · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Hardware &amp; Cluster Probe</div>
                  <div class="schematic-desc">
                    로컬 CPU·RAM·VRAM·통합 메모리 자동 감지<br>
                    <strong>K8s / Ray</strong> 유휴 GPU 읽기 전용 수집<br>
                    <code>cluster.toml</code> 생성 (클러스터 변경 0건)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Memory-Bandwidth &amp; TP/PP Solver</div>
                  <div class="schematic-desc">
                    MoE 활성 파라미터 · KV 캐시 · Blackwell 대역폭 반영<br>
                    <strong>vLLM 수락 가능한 TP/PP 샤딩</strong> 조합 계산<br>
                    동시 세션 수 · SSD 여유 공간 · <code>✓</code> 실측치 매칭
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. TUI / JSON / HTTP Serving</div>
                  <div class="schematic-desc">
                    인터랙티브 TUI (<code>Cluster Plan [K]</code> GPU 그리드)<br>
                    에이전트 연동용 <code>recommend --json --codes</code><br>
                    <strong><code>llmfit serve</code></strong> 웹 대시보드 &amp; <code>/api/v1/*</code> 제공
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal" class="showcase-icon"></i>
                <span class="showcase-title">실구동 TUI Cluster Plan 화면 — AlexsJones/llmfit v1.1.24</span>
              </div>
              <img src="../assets/images/demo_llmfit.png" alt="llmfit Cluster Plan TUI Screenshot on 8-node B200 GPU Pool" class="showcase-img">
              <p class="showcase-caption">
                ▲ AlexsJones/llmfit의 최신 Cluster Plan TUI 실화면. 로컬 Apple M5(24GB 통합 메모리) 감지 정보와 함께 8노드 52 GPU(9,311GB VRAM) B200 클러스터 풀에서 `GLM-5.3` 양자화 변종별 적합도(Perfect), `TP32 PP=1` GPU 점유 그리드, 4k 기준 288 동시 세션 예측치를 실시간 시각화한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: SignPath 서명 공급망과 프라이버시 우선 로컬 인프라
            </h3>
            <p>
              클라우드 GPU 비용이 기업의 손익을 좌우하는 시대에 "모델 크기를 과대 산정해 불필요한 H100/B200 인스턴스를 빌리는 낭비"는 곧바로 수억 원의 낭비로 이어진다. <code>llmfit</code>은 이 비용 최적화 영역을 벤더 종속 없는 <code>MIT</code> 오픈소스 단일 바이너리로 장악했다.
            </p>
            <ul>
              <li><strong>SignPath 기반 Windows 바이너리 공급망 무결성:</strong> 개발자 머신이나 사내 쿠버네티스 노드에 직접 올리는 CLI인 만큼 보안 신뢰가 생명이다. <code>llmfit</code>은 GitHub Actions 릴리스 파이프라인에 SignPath Foundation 인증서 기반 <code>sign-windows</code> 게이트를 도입해, 디지털 서명·재패키징·체크섬 검증을 통과하지 못한 Windows 바이너리는 아예 릴리스에 첨부하지 않는 엄격한 보류 정책을 시행한다.</li>
              <li><strong>제로 텔레메트리(Strict Privacy)와 <code>cargo-binstall</code>·<code>uvx</code> 전방위 배포:</strong> 사용자가 명시적으로 모델 다운로드나 리더보드 공유(<code>--share</code>)를 누르지 않는 한 외부 네트워크로 어떠한 시스템 정보도 전송하지 않으며, Homebrew·WinGet·Scoop·MacPorts·<code>uvx</code>·Docker까지 모든 패키지 생태계를 덮어 인프라 팀의 진입 장벽을 0으로 만들었다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 오픈웨이트 시대의 진짜 병목은 '다운로드'가 아니라 '배치(Fit)'다
            </h3>
            <p>
              매일 새로운 100B·500B 모델이 Hugging Face에 쏟아지지만, 결국 내 랩톱과 사내 클러스터에서 단 1초의 낭비 없이 돌아가는 모델만이 살아남는다.
            </p>
            <p>
              <strong><code>AlexsJones/llmfit</code></strong>은 감에 의존하던 로컬·클러스터 LLM 배포를 순수한 메모리 대역폭 공학과 검증 가능한 TUI 그리드로 끌어내렸다. 터미널에서 <code>llmfit</code>을 한 번 치는 3초가, 3시간짜리 GPU 배포 삽질을 조용히 예방하고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=llmfit+Rust+local+LLM+hardware+cluster" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/AlexsJones/llmfit" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
