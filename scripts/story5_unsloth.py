# -*- coding: utf-8 -*-
# Story 5: unslothai/unsloth (Unsloth Native Desktop App + Qwen4 & Local Training/Inference)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] unslothai/unsloth                                 -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_unsloth.jpg" alt="Unsloth Native Desktop App for Local Inference and Fine-Tuning Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #5 · LOCAL AI DESKTOP</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 트렌딩 · 오늘 ★476 급등(총 ★81,638) · Apache-2.0 오픈소스</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">unslothai / unsloth</span>
            </div>

            <h2 class="article-headline">
              "실행과 학습의 경계를 부순 첫 번째 네이티브 AI 데스크톱" — <code>Qwen4</code> 9.3GB 로컬 구동부터 GGUF 직접 LoRA 학습·에이전트 연결까지 <code>Unsloth Desktop</code>
            </h2>

            <div class="article-subheadline">
              70% 적은 VRAM·2배 빠른 파인튜닝 엔진 위에 Windows·macOS·Linux 네이티브 데스크톱 앱과 <code>unsloth start claude/codex/hermes</code> 원커맨드 에이전트 연동을 결합한 올인원 로컬 AI 스튜디오
            </div>
            <p class="article-snippet">
              그동안 로컬 AI 도구는 모델을 '돌리는(Inference) 앱'과 '가르치는(Fine-tuning) 노트북'으로 쪼개져 있었습니다. <code>v0.1.929-beta</code> 릴리즈와 함께 네이티브 데스크톱 앱 <strong>Unsloth Desktop</strong>으로 재탄생하며 오늘 별 <strong>476개</strong>(총 ★81,638)를 끌어모은 <strong><code>unslothai/unsloth</code></strong>(Apache-2.0)는 <strong>1M 컨텍스트·비전 지원 <code>Qwen4-35B-A3B</code>(3B 활성 MoE)를 ~9.3GB RAM/VRAM으로 로컬 구동</strong>할 뿐만 아니라, <strong>GGUF 파일 위에서 직접 LoRA 학습</strong>을 돌리고 <code>unsloth start claude</code> 한 줄로 코딩 에이전트까지 즉시 연결합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 주피터 노트북의 늪에서 빠져나와 데스크톱 아이콘으로 변신한 Unsloth
            </h3>
            <p>
              지난 2년간 오픈소스 AI 진영에서 Unsloth의 이름은 곧 "무료 Colab이나 24GB GPU 한 장에서 라마와 큐원 모델을 2배 빠르고 VRAM 70% 덜 쓰며 파인튜닝하게 해주는 마법의 파이썬 커널"의 대명사였다. 하지만 아무리 Triton 커널이 빨라도 일반 개발자나 연구자가 CLI 명령줄과 <code>bitsandbytes</code> 의존성 충돌을 매번 해결하며 학습과 추론 환경을 오가기는 번거로웠다.
            </p>
            <p>
              2026년 12월, Unsloth는 과감히 자기 정체성을 다시 썼다. <strong>"모델을 실행하고 학습시키는 최초의 네이티브 데스크톱 앱"</strong>(Windows x64/ARM64 · macOS DMG · Linux deb/AppImage)을 정식 출격시키며, <code>Qwen4-35B-A3B</code>·<code>DeepSeek-V4</code>·<code>GLM-5.3-Flash</code>·<code>MiniMax-H3</code>·<code>Gemma 4</code>·<code>FLUX</code>를 아우르는 완전한 로컬 워크벤치로 거듭난 것이다. 오늘 하루에만 <strong>★476</strong>이 쏟아지며 누적 <strong>★81,638</strong>에 오른 것은 이 '학습+추론+에이전트' 통합 전략이 정확히 급소를 찔렀음을 증명한다.
            </p>

            <div class="editorial-quote">
              <p>
                "Unsloth는 모델을 실행하고 학습시키는 최초의 데스크톱 앱이다. <strong>Dynamic GGUF를 통해 비전·1M 컨텍스트의 Qwen4-35B-A3B를 단 ~9.3GB RAM/VRAM에서 로컬 구동하고, GGUF 위에서 직접 LoRA 파인튜닝을 돌리며</strong>, <code>unsloth start claude</code> 한 줄로 모든 코딩 에이전트를 연결한다."
              </p>
              <small>— unslothai / unsloth (v0.1.929-beta · Apache-2.0 License)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 Ollama·LM Studio와 다른 '학습 내장형 로컬 런타임'이 필요한가
            </h3>
            <p>
              로컬 추론 GUI 시장에는 이미 Ollama와 LM Studio, Jan 같은 쟁쟁한 주자들이 버티고 있다. 그럼에도 Unsloth Desktop이 단숨에 차별화되는 이유는 <strong>"추론만 해서는 내 도메인 코드와 사내 문서에 맞춘 진짜 개인화 모델이 되지 않는다"</strong>는 한계를 깨뜨렸기 때문이다.
            </p>
            <p>
              Unsloth Desktop 안에서는 PDF·CSV·DOCX 문서로 데이터셋을 빚어내는 <em>Data Recipes</em>부터, <strong>GGUF 양자화 파일에 직접 LoRA/QLoRA/GRPO/DPO 강화학습을 거는 파인튜닝</strong>, 이미지·비디오 확산 모델 생성, 샌드박싱된 로컬 파일·브라우저 제어(Computer Use), 그리고 지식 베이스(Knowledge Base) 내 이미지·비디오 검색까지 하나의 앱 안에서 순환한다. 즉, 내 PC에서 모델을 돌리다 아쉬운 부분이 보이면 그 자리에서 바로 데이터를 먹여 내 전용 모델로 다시 구워낼 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Dynamic GGUF 9.3GB 압축과 GGUF 직접 LoRA·MXFP4/NVFP4 샤딩
            </h3>
            <p>
              최근 릴리즈(<code>v0.1.929-beta</code>)와 최신 커밋(<code>#21916</code>·<code>#21884</code>·<code>#21900</code>)을 보면 Unsloth가 단순 UI 래핑을 넘어 바닥 커널 레벨에서 얼마나 집요하게 메모리 장벽을 깎아냈는지 드러난다:
            </p>
            <ul>
              <li><strong>Qwen4-35B-A3B Dynamic GGUF (~9.3GB):</strong> 총 35B 파라미터 중 토큰당 3B만 활성화하는 최신 MoE 모델(비전 + 1M 네이티브 컨텍스트 지원)에 대해 민감한 레이어는 고정밀도를 유지하고 비민감 레이어는 공격적으로 압축하는 <em>Dynamic GGUF(<code>UD-IQ4_XS</code> 등)</em>를 배포해 일반 소비자용 12~16GB 노트북에서도 거뜬히 돌아간다.</li>
              <li><strong>GGUF 직접 LoRA 학습 &amp; 스케일 블록 경계 NVFP4 샤딩:</strong> 기존에는 파인튜닝을 하려면 거대한 16비트 원본 체크포인트를 다시 받아야 했지만, 이제는 이미 다운로드한 <strong>GGUF 위에서 바로 LoRA 학습</strong>이 가능하며, 다중 GPU 환경에서도 <code>MXFP4</code>와 <code>NVFP4</code> 패킹 베이스를 스케일 블록 경계에 맞춰 텐서 병렬 샤딩(<code>#21900</code>)해 정확도 손실 없이 VRAM을 70% 절감한다.</li>
              <li><strong><code>unsloth start</code> 원커맨드 하네스 연동 &amp; 샌드박스 Computer Use:</strong> <code>unsloth start claude</code>·<code>codex</code>·<code>vscode</code>·<code>hermes</code>·<code>opencode</code>·<code>pi</code>·<code>openclaw</code> 명령 한 줄이면 OpenAI 호환 로컬 엔드포인트가 각 코딩 에이전트에 자동 결선된다. 여기에 파일 접근 범위를 제한하는 샌드박싱과 Cloudflare HTTPS 원격 터널링까지 기본 내장됐다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Unsloth Desktop: 로컬 추론·파인튜닝·에이전트 통합 실행 엔진</span>
                <span class="schematic-badge">Apache-2.0 · 2× Speed / -70% VRAM · Dynamic GGUF &amp; MLX</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Backend Engine</div>
                  <div class="schematic-desc">
                    NVIDIA CUDA · AMD ROCm · Intel · <strong>Vulkan · MLX</strong><br>
                    <code>Qwen4</code>(~9.3GB) · <code>DeepSeek-V4</code> · <code>Gemma 4</code><br>
                    MXFP4/NVFP4 텐서 병렬 샤딩 지원
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. In-App Train &amp; RAG Loop</div>
                  <div class="schematic-desc">
                    PDF/DOCX → <strong>Data Recipes</strong> 데이터셋 생성<br>
                    <strong>GGUF 직접 LoRA</strong> · QLoRA · GRPO/DPO 강화학습<br>
                    이미지·비디오 멀티모달 지식 베이스 검색
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Unsloth Start &amp; Sandbox</div>
                  <div class="schematic-desc">
                    <code>unsloth start claude / codex / hermes</code><br>
                    샌드박스 파일 격리 + <strong>Computer/Browser Use</strong><br>
                    LAN 및 Cloudflare HTTPS 원격 서빙
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 데스크톱 앱 실화면 — Unsloth Desktop에서 구동 중인 Qwen4-35B-A3B 로컬 추론·스튜디오 UI</span>
              </div>
              <img src="../assets/images/demo_unsloth.png" alt="Unsloth Desktop App Running Qwen4 Locally" class="showcase-img">
              <p class="showcase-caption">
                ▲ unslothai/unsloth 공식 저장소에 공개된 Unsloth Desktop 네이티브 애플리케이션 실화면. 모델 탐색 및 Dynamic GGUF/MLX 실행, 컨텍스트·추론 파라미터 제어, 데이터 레시피 기반 파인튜닝과 로컬 에이전트 연동까지 단일 데스크톱 인터페이스에 통합된 모습을 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: Apache-2.0 개방성과 클라우드 파인튜닝 플랫폼에 대한 압박
            </h3>
            <p>
              Unsloth가 순수 훈련 라이브러리에서 데스크톱 앱까지 <strong>Apache-2.0</strong> 생태계로 확장한 파급력은 로컬 AI 시장의 지형을 재편한다:
            </p>
            <ul>
              <li><strong>추론 전용 앱들과의 정면 승부:</strong> 클로즈드 소스 프리웨어로 무료 제공되는 LM Studio와 달리, Unsloth Desktop과 코어는 Apache-2.0 오픈소스로 공개되어 기업 내부망·보안 환경에서도 감사 후 마음껏 배포할 수 있으며, 훈련(LoRA/RL)까지 품고 있어 연구자와 1인 개발자의 도구 사슬을 한 번에 압축한다.</li>
              <li><strong>클라우드 Fine-Tuning API 비용의 붕괴:</strong> OpenAI나 Fireworks 등 클라우드 파인튜닝 플랫폼에 사내 데이터를 올려 수백 달러씩 쓰던 중소 팀들에게, 9.3GB~24GB급 GPU/Mac 한 대로 데이터를 직접 굽고 바로 <code>unsloth start</code>로 코딩 에이전트에 물리는 폐쇄 루프(Closed Loop)는 데이터 주권과 비용 두 마리 토끼를 동시에 잡아주는 현실적 대안이 됐다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 내 컴퓨터 안의 AI는 '남이 구운 모델'을 받아쓰기만 하는 손님이 아니다
            </h3>
            <p>
              로컬 AI의 제1막이 "내 컴퓨터에서도 챗봇이 돌아간다"는 신기함이었다면, 제2막은 "내 데이터로 내 모델을 다듬고 내 에이전트를 먹여 살리는 주권"이다.
            </p>
            <p>
              <strong><code>Unsloth Desktop</code></strong>은 그동안 연구실의 노트북 코드 속에 잠들어 있던 그 70% VRAM 절감의 연금술을 누구나 더블클릭할 수 있는 데스크톱 앱 위에 올려놓았다. 이제 모델을 고르는 시대에서, 내 책상 위에서 직접 길러 쓰는 시대로 넘어왔다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Unsloth+Desktop+Qwen4+local+fine+tuning" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://unsloth.ai/docs/desktop" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 Unsloth Desktop 문서
              </a>
              <a href="https://github.com/unslothai/unsloth" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
