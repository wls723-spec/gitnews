# -*- coding: utf-8 -*-
# Story 2: Qwen/Qwen4-35B-A3B (Hybrid Gated DeltaNet + Sparse Attention + 20.5B N-gram PLE MoE)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] Qwen/Qwen4-35B-A3B                                -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_qwen4_35b.jpg" alt="Qwen4-35B-A3B Hybrid Linear Sparse Attention and N-gram PLE Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · OPEN WEIGHTS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 HN 1위 폭발 960점 · 234댓글 · Apache-2.0 · 3.8B 활성 파라미터 + 1M 네이티브 컨텍스트</span>
              <span class="platform-tag">Hacker News &amp; Hugging Face</span>
              <span class="platform-tag">Qwen / Qwen4-35B-A3B</span>
            </div>

            <h2 class="article-headline">
              "연산량은 3.8B에 묶고, 어휘 기억은 20.5B N-gram 테이블에서 꺼내다" — 하이브리드 1M 오픈 모델 <code>Qwen4-35B-A3B</code>
            </h2>

            <div class="article-subheadline">
              Gated DeltaNet 선형 어텐션(3층)과 Qwen Sparse Attention(1층)을 10회 교차 적층하고, 4개 잔차 스트림(Gated Residual)과 1,000만 엔트리 Per-Layer N-gram 임베딩(PLE)을 얹은 차세대 온디바이스 멀티모달 MoE
            </div>
            <p class="article-snippet">
              Alibaba Qwen 팀이 차세대 <code>Qwen4</code> 오픈 웨이트 시리즈의 포문을 여는 <strong><code>Qwen4-35B-A3B</code></strong>(Apache-2.0)를 Hugging Face에 전격 공개하며 해커뉴스 960점을 돌파했습니다. 핵심은 주 파라미터 35B(토큰당 활성 <strong>~3.8B</strong>, 256개 라우팅 익스퍼트) 외에 2번째 디코더 레이어에 <strong>~20.5B 규모의 Per-Layer N-gram Embedding(PLE)</strong> 테이블을 분리 배치해 추가 FLOPs나 어텐션 KV 캐시 부담 없이 모델 지능을 끌어올린 설계입니다. 네이티브 텍스트·이미지·비디오 입력과 <strong>1,048,576(1M) 토큰 컨텍스트</strong>를 지원하며 출시 당일 <code>llama.cpp</code>·<code>MLX</code>·<code>vLLM</code>·<code>SGLang</code>에 동시 통합됐습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 3.8B 활성 연산의 가벼움으로 DeepSWE 61.8·GPQA 86.9를 넘보다
            </h3>
            <p>
              로컬 GPU나 Mac Studio(Unified Memory) 위에서 1M 컨텍스트와 멀티모달 에이전트를 굴리려는 개발자들에게 "작은 활성 파라미터 + 거대한 표현력"은 영원한 성배였다. <code>Qwen3.8-Flash-Next</code>에서 아키텍처를 선공개했던 Alibaba Qwen 팀이 오늘 마침내 정식 프로덕션 오픈 모델 <strong><code>Qwen4-35B-A3B</code></strong>를 <strong>Apache-2.0</strong> 라이선스로 투하하자, 해커뉴스(960점·234댓글)와 로컬 LLM 생태계가 일제히 반응했다.
            </p>
            <p>
              공식 모델 카드의 벤치마크 성적표는 체급의 공식을 거스른다. 토큰당 활성 파라미터가 <strong>약 3.8B</strong>(메인 MoE 35B + N-gram PLE 20.5B + MTP 2B, 총 ~56B)에 불과한 모델이 소프트웨어 엔지니어링 벤치마크 <code>DeepSWE v1.1</code>에서 <strong>61.8</strong>(전작 Qwen3.8-Flash-Next 58.7, Qwen3.8-27B 42.2 상회)을 찍었고, <code>NL2Repo</code> <strong>51.7</strong>, <code>AutomationBench-AA</code> <strong>57.9</strong>, <code>HealthBench Professional</code> <strong>47.4</strong>, <code>VideoIndex</code> <strong>52.9</strong>, <code>GPQA</code> <strong>86.9</strong>를 기록하며 훨씬 무거운 선행 모델을 따라잡거나 앞질렀다.
            </p>

            <div class="editorial-quote">
              <p>
                "2번째 디코더 레이어의 20.5B 파라미터 PLE 테이블에서 토큰당 <strong>오직 16개 행만 O(1) 룩업으로 읽어 들인다</strong>. 추가 어텐션 FLOPs나 KV 캐시 증가 없이 모델 품질을 극대화하고, <code>llama.cpp</code>·<code>MLX</code>·<code>vLLM</code>·<code>SGLang</code>과 <code>MTP</code> 드래프터까지 Day-0로 동시 지원한다."
              </p>
              <small>— Hugging Face &amp; Qwen Team 공식 릴리스 블로그 (2026.12.04 · Apache-2.0 · 1M Context)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '메모리 룩업(PLE)'과 '3:1 하이브리드 어텐션'이 핵심인가
            </h3>
            <p>
              오랫동안 LLM 아키텍처는 "지식을 늘리려면 행렬 곱셈(FFN/MoE)과 어텐션 파라미터를 키워야 한다"는 1차원 공식에 묶여 있었다. 하지만 행렬 곱셈은 매 토큰마다 GPU 연산 유닛과 메모리 대역폭을 무겁게 긁어가고, 표준 풀 어텐션은 컨텍스트가 100만 토큰에 가까워질수록 KV 캐시가 폭증해 온디바이스 구동 자체를 불가능하게 만든다.
            </p>
            <p>
              <code>Qwen4-35B-A3B</code>의 해답은 두 갈래 구조 혁신이다. 첫째, 자주 등장하는 지역적 패턴과 구문 기억은 연산이 비싼 트랜스포머 블록 대신 <strong>1,000만 엔트리 거대 임베딩 테이블(PLE) 조회</strong>로 떠넘겨 FLOPs를 아낀다. 둘째, 40개 레이어 중 75%(30층)를 고정 크기 상태를 갱신하는 선형 어텐션(<code>Gated DeltaNet</code>)으로 채우고, 25%(10층)만 정밀 <code>Qwen Sparse Attention(QSA)</code>에 할당해 <strong>1,048,576 토큰 네이티브 컨텍스트</strong>를 얇은 KV 캐시 위에서 굴린다. 출시 즉시 BF16·FP8·OMLX·GGUF 양자화와 Multi-Token Prediction(MTP) 드래프터, 4단계 추론 강도 조절(<code>xhigh</code> / <code>high</code> / <code>low</code> / <code>off</code>)까지 함께 풀린 점이 현업 채택 속도를 폭발시켰다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>3×DeltaNet + 1×QSA</code> × <code>20.5B PLE</code> × <code>4-Stream Gated Residual</code>
            </h3>
            <p>
              <code>Qwen4-35B-A3B</code>의 40개 디코더 레이어는 단순한 기존 MoE가 아니라 4가지 정교한 모듈이 맞물린 하이브리드 엔진이다:
            </p>
            <ul>
              <li><strong>10 × (3 × Gated DeltaNet → 1 × Qwen Sparse Attention):</strong> 앞선 3개 레이어는 <code>Gated DeltaNet</code>(V 32헤드·QK 16헤드, 헤드 차원 128)으로 선형 시간 복잡도의 고정 크기 상태 메모리를 업데이트하고, 4번째 레이어인 <code>QSA</code>(Q 16헤드·KV 2헤드, 차원 256)는 4토큰 단위로 평균 낸 키 인덱서(4 Query : 1 Shared Key)를 통해 최대 <strong>512개 블록(2,048토큰)</strong>만 정밀 선별해 어텐션을 수행한다.</li>
              <li><strong>2번째 레이어의 20.5B Per-Layer N-gram Embedding(PLE):</strong> 10,000,000개 엔트리로 구성된 거대 바이그램/트라이그램 테이블에서 각 토큰당 직전 2개 토큰 조합 8행 + 직전 3개 토큰 조합 8행, 총 <strong>16개 행만 조회</strong>한 뒤 짧은 1D 합성곱(Convolution)으로 인접 문맥 패턴을 섞어 잔차 스트림에 주입한다.</li>
              <li><strong>4-스트림 Gated Residual &amp; 256-Expert MoE + 네이티브 ViT:</strong> 각 토큰의 2,048차원 임베딩을 4개 잔차 스트림으로 복제해 학습된 게이트로 혼합·분배하며, MoE 블록은 256개 중 8개 라우팅 익스퍼트 + 1개 공유 익스퍼트(중간 차원 512)를 활성화한다. 비전 인코더는 16×16 패치(2×2 병합)와 초당 2프레임 비디오 쌍 어텐션을 네이티브 지원한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Qwen4-35B-A3B (35B+20.5B PLE · 3.8B Active) 하이브리드 1M MoE 구조</span>
                <span class="schematic-badge">3:1 DeltaNet+QSA · 4-Stream Residual · 1,048,576 Native Context</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Vision &amp; 20.5B N-gram PLE</div>
                  <div class="schematic-desc">
                    ViT(16×16 패치·2fps 비디오 쌍)<br>
                    Layer 2: 1,000만 N-gram 테이블 탑재<br>
                    토큰당 <strong>16행만 O(1) 조회</strong>(연산 부담↓)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. 10×(3 DeltaNet + 1 QSA)</div>
                  <div class="schematic-desc">
                    75% <code>Gated DeltaNet</code> 고정 상태 메모리<br>
                    25% <code>QSA</code>: 512블록(2,048토큰) 정밀 선별<br>
                    <strong>1M 컨텍스트</strong> KV 캐시 대폭 절감
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. 4-Stream MoE &amp; MTP</div>
                  <div class="schematic-desc">
                    4개 <code>Gated Residual</code> 스트림 동적 게이팅<br>
                    256개 중 <strong>8+1 익스퍼트(~3.8B 활성)</strong><br>
                    멀티스텝 <code>MTP</code> 드래프터 &amp; 4단계 추론 강도
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 모델 카드 실화면 — Qwen4-35B-A3B vs Qwen3.8-Flash-Next 12종 벤치마크 비교</span>
              </div>
              <img src="../assets/images/demo_qwen4_35b.png" alt="Qwen4-35B-A3B Official Hugging Face Benchmark Results Chart" class="showcase-img">
              <p class="showcase-caption">
                ▲ Hugging Face 공식 모델 카드(huggingface.co/Qwen/Qwen4-35B-A3B). DeepSWE v1.1(61.8), NL2Repo(51.7), AutomationBench-AA(57.9), HealthBench Professional(47.4), Chartography(27.8), VideoIndex(52.9) 등 에이전트·코딩·비디오 벤치마크에서 선행 모델을 대거 앞지른 수치를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 실전 트레이드오프: '35B+20.5B PLE'의 램(RAM) 현실과 Day-0 생태계
            </h3>
            <p>
              해커뉴스(234댓글)에서는 아키텍처에 대한 찬사와 함께 온디바이스 구동 시 반드시 짚어야 할 <strong>메모리 용량 현실</strong>이 날카롭게 논의됐다. 모델 이름에는 <code>35B-A3B</code>가 붙어 있지만, 20.5B짜리 N-gram 임베딩(PLE)과 2B MTP까지 합친 실제 전체 파라미터는 <strong>약 56B(FP16 기준 ~112GB, 4비트 양자화 시 ~30GB+ 수준)</strong>에 달하기 때문이다.
            </p>
            <ul>
              <li><strong>CPU/통합 메모리 오프로딩 친화성:</strong> 다행히 20.5B PLE는 매 스텝 16개 행만 룩업(희소 메모리 접근)하므로 GPU VRAM에 전부 올릴 필요 없이 시스템 RAM이나 Apple Silicon 통합 메모리·SSD mmap에 두어도 디코딩 속도 저하가 적다. 즉 32~64GB RAM급 Mac이나 보급형 GPU+대용량 RAM 워크스테이션을 정확히 겨냥한 설계다.</li>
              <li><strong>Apache-2.0과 Day-0 풀스택 지원:</strong> Qwen 팀이 Hugging Face, <code>llama.cpp</code>, <code>vLLM</code>, <code>SGLang</code>, <code>TRL</code>(사이버 방어 RL 파인튜닝 레시피까지 공개)과 손잡고 출시 당일 모든 추론·학습 엔진을 한꺼번에 맞물려 내놓은 전략은 상용 에이전트 인프라의 기본 오픈 모델을 선점하려는 포석이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 무작정 계산하는 모델에서 '찾아보며 추론하는 모델'로
            </h3>
            <p>
              지난 수년간 트랜스포머는 매 토큰마다 수십억 번의 부동소수점 곱셈을 반복하며 어휘 지식과 추론 능력을 한꺼번에 처리하려 했다.
            </p>
            <p>
              <code>Qwen4-35B-A3B</code>는 20.5B짜리 거대한 N-gram 사전(PLE)으로 '기억'을 분리하고, 3:1 선형·희소 어텐션으로 '문맥'을 압축하며, 3.8B의 날렵한 MoE로 '추론'만 돌리는 분업의 미학을 완성했다. <strong>이제 온디바이스 AI의 크기 기준은 총 파라미터가 아니라 "메모리 계층마다 얼마나 영리하게 쪼개 담았는가"로 바뀐다.</strong>
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Qwen4+35B+A3B+architecture+Gated+DeltaNet+PLE" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://huggingface.co/blog/qwen4" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> Hugging Face 기술 블로그
              </a>
              <a href="https://huggingface.co/Qwen/Qwen4-35B-A3B" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="box"></i> Hugging Face 모델 카드
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
