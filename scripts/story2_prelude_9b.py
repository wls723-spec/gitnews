# -*- coding: utf-8 -*-
# Story 2: OpenEuroLLM Prelude 9B (유럽 1,024 GPU · 10조 토큰 End-to-End 완전 오픈 모델)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] OpenEuroLLM Prelude 9B                            -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_prelude_9b.jpg" alt="OpenEuroLLM Prelude 9B Fully Open European Foundation Model Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="globe" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · OPEN SCIENCE</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 HN 1위 급상승 661점(126점/h) · 10조 토큰 학습 데이터·체크포인트·W&amp;B 로그까지 Apache-2.0 전면 공개</span>
              <span class="platform-tag">Hacker News &amp; Hugging Face</span>
              <span class="platform-tag">OpenEuroLLM / Prelude 9B</span>
            </div>

            <h2 class="article-headline">
              "가중치만 던져주는 '오픈웨이트'는 끝났다" — 10조 토큰 데이터·학습 로그까지 전부 깐 유럽 <code>Prelude 9B</code>
            </h2>

            <div class="article-subheadline">
              EU 디지털 유럽 프로그램 지원 컨소시엄 OpenEuroLLM이 이탈리아 시네카(CINECA) Leonardo 슈퍼컴퓨터 1,024 GPU에서 약 10T 토큰으로 사전학습한 35개 언어 기반 Apache-2.0 완전 오픈 파운데이션 모델
            </div>
            <p class="article-snippet">
              빅테크들이 가중치 파일만 떨구고 학습 데이터와 레시피는 영업비밀로 감추는 사이, 유럽 공공·연구 컨소시엄 OpenEuroLLM이 첫 공식 모델 <strong><code>Prelude 9B</code></strong>를 공개하며 오늘 해커뉴스 1위(661점)를 점령했습니다. 어닐링 전후·중간 체크포인트부터 35개 언어 10조 토큰 데이터 카탈로그, 학습 코드(<code>oellm-autoexp</code>), W&amp;B 실시간 학습 로그까지 <strong>전 과정을 Apache-2.0으로 개방</strong>한 진짜 '풀 오픈 소스' 선언입니다.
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
              <i data-lucide="flame"></i> 1. 리드: W&amp;B 학습 손실 곡선까지 대중에 깐 1,024 GPU의 투명성 실험
            </h3>
            <p>
              지난 몇 년간 AI 업계에서 "오픈 소스"라는 단어는 반쪽짜리 별칭으로 변질됐다. 모델 가중치(Weights)만 내려받게 해 줄 뿐, 어떤 데이터가 어떤 비율로 들어갔는지, 학습 중 손실 스파이크가 언제 터졌는지, 어닐링(Annealing) 구간에서 뭘 섞었는지는 흑막 뒤에 숨기는 '오픈 웨이트' 관행이 지배했기 때문이다.
            </p>
            <p>
              유럽연합(Digital Europe Programme, 협약 No 101195233)의 지원을 받는 OpenEuroLLM 컨소시엄이 이탈리아 CINECA의 <strong>Leonardo 슈퍼컴퓨터 1,024대 GPU</strong>를 돌려 내놓은 <strong><code>Prelude 9B</code></strong>는 이 불투명성에 정면으로 칼을 댔다. 베이스 모델(<code>prelude-base</code>)뿐만 아니라 <strong>pre-anneal·post-anneal·중간 체크포인트, 10조(10T) 토큰 데이터 수집·패킹 도구(<code>training-data-packer</code>), <code>oellm-autoexp</code> 학습 파이프라인, W&amp;B 학습 로그, <code>JudgeArena</code> 평가 대시보드</strong>까지 단 한 조각도 남기지 않고 <strong>Apache-2.0</strong>으로 풀었다.
            </p>

            <div class="editorial-quote">
              <p>
                "진짜 오픈 AI란 최종 체크포인트 하나를 던져주는 것이 아니라, 어닐링 전후 스냅샷과 데이터 카탈로그, W&amp;B 실험 로그, 평가 스크립트까지 <strong>누구나 제로에서 재현·감사할 수 있게 만드는 것</strong>이다."
              </p>
              <small>— OpenEuroLLM Prelude 9B 공식 발표 &amp; HN 661점 토론 (Apache-2.0 · 10T Tokens)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: EU AI Act 시대, '주권적·감사 가능한 연구 베이스라인'의 탄생
            </h3>
            <p>
              물론 해커뉴스 댓글창에서는 냉정한 현실 지적도 쏟아졌다. <em>"9B 베이스 모델이 2년 반 전 Llama 3.1 8B를 비교 대상으로 거론하는 건 아쉽지 않느냐"</em>는 성능 눈높이 비판이다. OpenEuroLLM 역시 이를 숨기지 않는다. <code>Prelude 9B</code>는 아직 지시문 튜닝(Instruct)이나 안전 정렬이 안 된 순수 다음 토큰 예측 기반 <strong>연구용 파운데이션 베이스 모델</strong>(Instruct 버전은 수주 내 출시 예정)이다.
            </p>
            <p>
              그럼에도 전 세계 연구자들이 열광하는 이유는 <strong>'투명한 데이터 계보(Data Provenance)'</strong> 때문이다. 영어·수학·코드 80%에 더해 독일어·노르웨이어·핀란드어 등 <strong>35개 언어</strong>(유럽 언어 비중 20%)를 정제된 공개 코퍼스(DCLM, Nemotron-CC, FinePDFs, HPLT 3.0, MultiSynt/MT, Starcoder, Olmo-mix, MegaMath, FineMath)로만 조합하고, 자체 학습한 <strong>256k SentencePiece BPE 토크나이저</strong>(128k 변형 포함)를 얹었다. 기업과 대학이 저작권·규제 리스크 없이 상업용 파인튜닝을 시작할 수 있는 유일무이한 '클린 베이스라인'이 열린 셈이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Qwen 3 기반 36레이어 × WSD 스케줄 × 256K 컨텍스트 확장
            </h3>
            <p>
              <code>Prelude 9B</code>는 검증된 오픈 아키텍처 위에 유럽 다국어 효율과 장문 확장을 깔끔하게 얹었다:
            </p>
            <ul>
              <li><strong>Qwen 3 계열 36레이어 밀집 디코더:</strong> 임베딩 가중치를 분리(Untied Embeddings)한 36개 트랜스포머 블록, RoPE 위치 인코딩, 그리고 어닐링 단계를 유연하게 분리할 수 있는 <strong>WSD(Warmup-Stable-Decay)</strong> 학습률 스케줄을 채택했다.</li>
              <li><strong>256k 다국어 SentencePiece BPE 토크나이저:</strong> 영어 중심 32k/128k 토크나이저에서 유럽어가 토큰 조각으로 산산이 부서지는 '토큰 세금(Tokenization Tax)'을 없애기 위해 35개 언어 분포에 맞춰 <strong>256k BPE</strong>(및 128k 옵션)를 직접 학습해 압축률과 추론 속도를 높였다.</li>
              <li><strong>4K 사전학습 후 256K 롱컨텍스트 확장 &amp; 즉시 호환성:</strong> 10조 토큰 본 학습은 4K 컨텍스트로 효율을 극대화한 뒤 어닐링·장문 단계에서 <strong>256K 토큰</strong>까지 확장했으며, 출시 직후부터 <code>transformers</code>·<code>vLLM</code>·<code>SGLang</code>과 별도 패치 없이 즉시 구동된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OpenEuroLLM Prelude 9B End-to-End 풀스택 공개 파이프라인</span>
                <span class="schematic-badge">Leonardo 1,024 GPUs · 10T Tokens · 100% Apache-2.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. 35-Lang Data &amp; Tokenizer</div>
                  <div class="schematic-desc">
                    DCLM·HPLT 3.0·FinePDFs 등 10T 토큰<br>
                    영어·수학·코드 80% + 유럽어 20%<br>
                    자체 <strong>256k BPE 토크나이저</strong>로 토큰 세금↓
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Leonardo WSD Pretraining</div>
                  <div class="schematic-desc">
                    Qwen 3 36레이어(Untied Emb·RoPE)<br>
                    4K 본학습 → <strong>256K 컨텍스트 확장</strong><br>
                    <code>oellm-autoexp</code> &amp; W&amp;B 전 로그 개방
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Transparent Checkpoints</div>
                  <div class="schematic-desc">
                    Pre/Post-Anneal·중간 스냅샷 전부 공개<br>
                    Belebele·Global MMLU·INCLUDE 상위권<br>
                    <code>vLLM</code>·<code>SGLang</code> 즉시 추론 (Instruct 예정)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 발표 페이지 실화면 — OpenEuroLLM Prelude 9B 모델·데이터·평가 허브</span>
              </div>
              <img src="../assets/images/demo_prelude_9b.png" alt="OpenEuroLLM Prelude 9B Official Announcement and Artifact Links" class="showcase-img">
              <p class="showcase-caption">
                ▲ OpenEuroLLM 공식 페이지(openeurollm.eu/blog/prelude-announcement). 10조 토큰 학습 데이터 카탈로그, W&amp;B 9B 학습 런 로그, pre/post-anneal 체크포인트, oellm-eval 및 JudgeArena 대시보드가 모두 공개되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: AI Act 규제와 '오픈 사이언스'의 복권
            </h3>
            <p>
              유럽연합 AI 법(EU AI Act)의 학습 데이터 투명성 의무가 본격화되는 시점에서, 실리콘밸리 빅테크들은 저작권 소송과 영업비밀 유출을 피하기 위해 데이터셋 구성을 철저히 비공개로 묶어 두고 있다.
            </p>
            <ul>
              <li><strong>완전한 Apache-2.0 &amp; 데이터 감사 가능성:</strong> <code>Prelude 9B</code>는 모델 가중치, 코드, 평가 점수뿐 아니라 데이터 수집기(<code>training-data-collection</code>)와 패커까지 모두 공개해 <strong>'법적으로 감사 가능한(Auditable) 오픈 파운데이션 모델'</strong>이라는 강력한 규제 해자를 확보했다.</li>
              <li><strong>남은 과제(Instruct 및 프론티어 격차):</strong> 현재는 대화형 지시 튜닝이 빠져 있고 9B 체급이라는 한계가 뚜렷하다. 하지만 곧 공개될 <code>prelude-instruct</code>와 후속 대형 모델들이 이 투명한 파이프라인 위에서 올라온다면, 공공·금융·의료 분야의 유럽·글로벌 도입 장벽은 극적으로 낮아질 것이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 블랙박스 시대에 건네는 가장 투명한 악보
            </h3>
            <p>
              컨소시엄은 이 첫 모델의 이름을 교향곡의 시작을 알리는 <strong>'프렐류드(Prelude, 서곡)'</strong>라고 지었다.
            </p>
            <p>
              지금 당장 1등 벤치마크 왕좌를 차지하지는 못하더라도, 체크포인트와 실패 흔적, 10조 토큰의 악보 전체를 세상에 내어놓은 <code>Prelude 9B</code>는 <strong>"오픈소스 AI가 다시 과학과 재현성의 영토로 돌아왔다"</strong>는 가장 반가운 신호탄이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=OpenEuroLLM+Prelude+9B+open+model" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://openeurollm.eu/blog/prelude-announcement" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 발표 &amp; 평가 허브
              </a>
              <a href="https://github.com/OpenEuroLLM/oellm-autoexp" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
