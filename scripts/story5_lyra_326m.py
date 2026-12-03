# -*- coding: utf-8 -*-
# Story 5: luka0x12/Lyra (14세 개발자가 단일 RTX 3060 Ti로 6.4B 토큰 사전학습 완주한 Lyra-326M)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] luka0x12/Lyra (Lyra-326M)                         -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_lyra_326m.jpg" alt="luka0x12/Lyra-326M Trained on Single RTX 3060 Ti Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #5 · LOCAL AI</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GH ★465(25.9h) · 단일 8GB RTX 3060 Ti · 57 kWh 전력으로 64억 토큰 제로베이스 사전학습 완주</span>
              <span class="platform-tag">GitHub New &amp; Hugging Face</span>
              <span class="platform-tag">luka0x12 / Lyra</span>
            </div>

            <h2 class="article-headline">
              "데이터센터 없이 8GB 게이밍 GPU 한 장으로 64억 토큰을 굽다" — 세르비아 14세 개발자의 <code>Lyra-326M</code>
            </h2>

            <div class="article-subheadline">
              단 한 장의 RTX 3060 Ti(8 GB VRAM)·32 GB RAM으로 180시간(57 kWh) 동안 195,312 스텝 사전학습·~78k SFT·커스텀 TUI 채팅까지 바닥부터 완주하고 9대 PyTorch 장애 일지까지 공개한 풀스택 LLM 프로젝트 (Apache-2.0)
            </div>
            <p class="article-snippet">
              거대 AI 연구소들이 수만 장의 H100 클러스터와 기가와트급 원전을 논할 때, 세르비아의 14세 개발자가 방 한구석의 <strong>단일 RTX 3060 Ti(8 GB VRAM)</strong>만으로 무작위 초기화 상태에서 <strong>64억(6.4B) 토큰</strong>을 학습해 낸 326M 파라미터 트랜스포머 <strong><code>luka0x12/Lyra</code></strong>가 하루 만에 465스타를 돌파했습니다. 단순한 장난감 코드가 아니라 제로카피 <code>memmap</code> 스트리밍, <code>val loss 2.32</code>(PPL 10.19) 달성, 그리고 9건의 처절한 디버깅 기록(<code>Failure Ledger</code>)까지 담아낸 엔지니어링 교과서입니다.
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
              <i data-lucide="flame"></i> 1. 리드: 전기료 57 kWh와 180시간의 밤이 만들어 낸 '검증 손실 2.32 nats'
            </h3>
            <p>
              오늘날 대부분의 오픈소스 AI 프로젝트는 거대 기업이 배포한 수십 기가바이트짜리 사전학습 가중치 위에 <code>LoRA</code> 어댑터를 몇 시간 얹는 미세조정(Fine-tuning)에 머문다. 랜덤 가중치에서 시작해 수십억 토큰의 사전학습(Pretraining), 지시 튜닝(SFT), 추론 CLI까지 전 과정을 혼자 바닥부터 짜 올리는 경험은 데이터센터 접근권이 있는 연구자들의 특권처럼 여겨졌다.
            </p>
            <p>
              그러나 공개 25.9시간 만에 GitHub ★465를 모은 <strong><code>luka0x12/Lyra</code></strong>는 그 고정관념을 깨뜨렸다. 세르비아의 14세 개발자가 집 안 PC 한 대(<strong>NVIDIA RTX 3060 Ti 8 GB + 시스템 RAM 32 GB</strong>)에 코드명 <code>PTL-1(NINE-SEVEN)</code>을 걸고 약 180시간(전력 총량 <strong>57 kWh</strong>) 동안 초당 약 10,000토큰 속도로 <strong>195,312 스텝</strong>을 돌렸다. 16,384 어휘의 초기 교차 엔트로피 <code>ln(16384)=9.704 nats</code>에서 출발한 모델은 FineWeb-Edu(70%)·Cosmopedia v2(20%)·Python-Edu(10%) <strong>64억 토큰</strong>을 삼킨 끝에 <strong>검증 손실 2.32 nats(퍼플렉시티 10.19)</strong>에 도달했다.
            </p>

            <div class="editorial-quote">
              <p>
                "제한된 8 GB VRAM 위에서 학습 파이프라인을 바닥부터 짜면 PyTorch가 숨겨둔 모든 엣지 케이스와 정면 충돌한다. 대시보드가 <code>35.2</code>의 가짜 손실을 띄웠던 <strong>8배 손실 착시(8x Loss Illusion)</strong>, 10시간의 연산을 날려버린 <code>best.pt</code> 재개 버그, <code>torch.compile</code> CUDA 그래프 충돌까지 <strong>9가지 실패 일지</strong>를 남김없이 기록했다."
              </p>
              <small>— luka0x12/Lyra 아키텍처 &amp; Failure Ledger (2026.12 · ★465 · Apache-2.0 Code)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 326M 소형 모델의 '실패 일지'가 거대 연구소 논문보다 뜨거운가
            </h3>
            <p>
              솔직히 326M 파라미터 모델이 GPT나 Claude와 지능을 겨룰 수는 없다. <code>Lyra</code>가 전 세계 엔지니어들의 마음을 훔친 이유는 성능 숫자가 아니라 <strong>'극한 제약 조건에서 길어 올린 시스템 엔지니어링의 순도'</strong>다.
            </p>
            <p>
              32 GB 시스템 RAM에서 토큰 ID를 파이썬 리스트로 쥐면 정수당 36바이트를 먹어 6.45억 토큰 지점에서 즉시 OOM으로 사망하는 문제, <code>F.cross_entropy</code> 직전 수동 <code>.float()</code> 캐스팅이 134 MB짜리 FP32 텐서를 생성해 VRAM 8 GB를 터뜨리는 문제, <code>torch.load(..., map_location="cuda")</code>가 체크포인트 참조를 놓지 않아 1.3 GB를 누수시키는 문제까지 — 수천만 달러짜리 클러스터에서는 돈으로 덮고 넘어갈 비효율을 8 GB GPU의 칼날 위에서 하나하나 도려내며 얻은 실전 해법이 고스란히 코드로 박혀 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 제로카피 <code>memmap</code> × 융합 <code>bf16</code> 손실 × 길이 버킷 SFT
            </h3>
            <p>
              <code>Lyra-326M</code>은 최신 트랜스포머 표준과 8 GB VRAM 생존 기법을 정밀하게 결합했다:
            </p>
            <ul>
              <li><strong>모던 24레이어 디코더 &amp; 분산 제어:</strong> <code>RMSNorm</code>, <code>SwiGLU</code>(은닉 차원 <code>h=2816</code>), 어텐션 엔트로피 붕괴를 막는 <code>QK-norm</code>, 그리고 24층 잔차 스트림 분산을 억제하는 <code>1 / sqrt(24)</code> 잔차 스케일링(Residual Scaling)을 적용했다.</li>
              <li><strong>10,000 tok/s를 쥐어짠 4대 VRAM 최적화:</strong> (1) 134 MB FP32 캐스트를 없앤 <code>bf16</code> 네이티브 융합 교차 엔트로피, (2) <code>data.py</code>의 크래시 안전 제로카피 <code>int32 memmap</code> 스트리밍 및 핀드(Pinned) 버퍼 재사용, (3) <code>set_to_none=True</code>와 충돌하는 <code>max-autotune</code> 대신 <code>torch.compile(mode="default")</code> 적용, (4) CUDA 할당기 단편화를 막는 <code>expandable_segments:True</code>와 stride-1 액티베이션 체크포인팅으로 8 GB 안에 32,768토큰 배치를 안착시켰다.</li>
              <li><strong><code>Second Voice</code> SFT &amp; 6-버킷 컴파일:</strong> <code>tulu-3</code>·<code>OpenOrca</code>·<code>SciQ</code>·<code>DailyDialog</code>·<code>python-18k-alpaca</code> 및 수제 정체성 데이터(<code>lyra_sft.jsonl</code> 1,000건) 등 약 7.8만 개 예제를 어시스턴트 전용 손실 마스킹으로 학습시켰다. 매 배치 길이가 달라 <code>torch.compile</code>이 수백 번 재컴파일되던 스래싱 현상은 <strong>6개 정적 길이 버킷(128~1024)</strong>으로 스냅해 완전히 해결했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">luka0x12/Lyra-326M 단일 8GB RTX 3060 Ti 풀스택 학습 아키텍처</span>
                <span class="schematic-badge">6.4B Tokens · 10k tok/s · 180h (57 kWh) · Val Loss 2.32</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Zero-Copy Data Stream</div>
                  <div class="schematic-desc">
                    FineWeb-Edu 70%·Cosmopedia 20%·Python 10%<br>
                    <code>int32</code> 디스크 직송 <code>memmap</code> 스트리밍<br>
                    32 GB RAM OOM 회피 · 핀드 버퍼 재사용
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. 8GB VRAM Pretraining</div>
                  <div class="schematic-desc">
                    24L RMSNorm·SwiGLU·QK-norm·<code>1/√24</code><br>
                    <code>bf16</code> 융합 CE(-134MB)·<code>expandable_segments</code><br>
                    195,312 스텝 → <strong>Val Loss 2.32 nats</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Second Voice SFT &amp; CLI</div>
                  <div class="schematic-desc">
                    ~78k 예제 어시스턴트 전용 마스킹 학습<br>
                    6개 정적 길이 버킷으로 <code>compile</code> 스래싱 제거<br>
                    Ollama풍 <code>chat.py</code> &amp; HF <code>safetensors</code> 공개
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — luka0x12/Lyra 저장소 및 Failure Ledger·아키텍처 문서</span>
              </div>
              <img src="../assets/images/demo_lyra_326m.png" alt="luka0x12/Lyra GitHub Repository and Failure Ledger" class="showcase-img">
              <p class="showcase-caption">
                ▲ luka0x12/Lyra 공식 저장소 실화면. 사전학습(PTL-1)·지시학습(Second Voice)·터미널 채팅(chat.py)·아키텍처 심층 문서·9대 실패 일지(Failure Ledger)와 함께 Hugging Face(Lyra-326M-base / Instruct) 가중치까지 모두 공개되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 라이선스 구조: 오픈 코드(Apache-2.0)와 SFT 데이터의 경계
            </h3>
            <p>
              저자는 프로젝트의 법적·상업적 경계마저 정확히 짚어냈다. 파이프라인 코드 전체는 완전한 상업적 활용이 가능한 <strong>Apache-2.0</strong>이고, 직접 손으로 작성한 1,000개의 정체성 데이터셋(<code>lyra_sft.jsonl</code>)은 퍼블릭 도메인(<strong>CC0</strong>)으로 풀었다.
            </p>
            <ul>
              <li><strong>가중치의 <code>CC-BY-NC-4.0</code> 제한과 교훈:</strong> 다만 SFT 데이터 혼합물에 포함된 <code>DailyDialog</code>(CC BY-NC-SA 4.0)와 <code>Tulu-3</code> 비상업적 서브셋 때문에 최종 공개된 <code>Lyra-326M-Instruct</code> 가중치 자체는 비상업적 라이선스(<code>CC-BY-NC-4.0</code>)가 적용된다. 상업용 소형 모델을 원하는 개발자라면 Apache-2.0 학습 파이프라인과 <code>lyra_sft.jsonl</code>(CC0)만 떼어내 깨끗한 데이터셋으로 재학습할 수 있도록 깔끔히 모듈화해 두었다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 거인의 어깨가 아니라 자신의 책상 위에서 시작된 첫 모델
            </h3>
            <p>
              15억 토큰 구간에서 모델이 "프랑스의 수도는 룩셈부르크"라고 헛소리를 늘어놓던 '취한 베이스 모델(Drunk Base Model)' 시기를 견뎌내고, 14살 엔지니어는 64억 토큰의 끝에서 마침내 자기만의 목소리를 가진 작은 AI를 깨워 냈다.
            </p>
            <p>
              <code>Lyra-326M</code>은 AI 시대의 가장 값진 교육적 진실을 증명한다. 프론티어 모델은 수조 원짜리 클러스터가 만들지 몰라도, <strong>트랜스포머의 영혼을 진짜로 이해하는 차세대 엔지니어는 여전히 책상 위 8 GB 그래픽카드 한 장과 밤샘 실패 일지에서 태어난다</strong>는 사실을.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Lyra+326M+RTX+3060+Ti+pretrain+from+scratch" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://huggingface.co/luka0x12/Lyra-326M-Instruct" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> Hugging Face 모델 카드
              </a>
              <a href="https://github.com/luka0x12/Lyra" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
