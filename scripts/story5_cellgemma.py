# -*- coding: utf-8 -*-
# Story 5: google/cellgemma-e4b (Google DeepMind CellGemma)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] google/cellgemma-e4b : Google DeepMind CellGemma  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_cellgemma.jpg" alt="Google DeepMind CellGemma Open Weights Foundation Model Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="dna" style="width:12px;height:12px;fill:#fff;"></i> STORY #5 · BIO-AI OPEN WEIGHTS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🧬 HN 558점+303점 · 5억 6,400만 세포 상태 학습 · 32개 벤치마크 전원 돌파 · CAR-T 항암 실증 (Apache-2.0)</span>
              <span class="platform-tag">Hacker News &amp; Hugging Face</span>
              <span class="platform-tag">google / cellgemma-e4b</span>
            </div>

            <h2 class="article-headline">
              "작년 27B 모델의 6분의 1 크기로 CAR-T 내성 암세포를 무너뜨릴 약물을 찾아냈다" — Google DeepMind 오픈 웨이트 <code>CellGemma</code>
            </h2>

            <div class="article-subheadline">
              경량 <code>Gemma 4 E4B</code> 아키텍처에 2만 개 전용 유전자 토큰과 잔차 디코더(Residual Decoder)를 탑재해 단일 워크스테이션 GPU에서 100만 회 이상 가상 약물 스크리닝을 수행하고 실제 갑상선암 세포의 CAR-T 면역치료 반응을 습식 실험실(Wet-lab)에서 입증한 오픈 파운데이션 모델
            </div>
            <p class="article-snippet">
              대형 바이오 AI 모델은 막대한 클라우드 GPU 클러스터를 요구하는 탓에 정작 일선 대학·병원 실험실에서는 그림의 떡인 경우가 많았습니다. 구글 딥마인드가 <strong>Apache-2.0</strong> 라이선스로 전면 공개한 <strong><code>CellGemma</code>(<code>cellgemma-e4b</code>)</strong>는 5억 6,400만 개 이상의 세포 상태 데이터를 학습한 <strong>Gemma 4 E4B 기반 경량 모델</strong>로, 32개 유전자 발현 예측 벤치마크 모두에서 통계적 평균을 뛰어넘고 실제 항암 CAR-T 내성 극복 약물까지 실험실 검증을 마쳤습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 27B 거대 모델의 1/6 체급으로 32개 평가표를 싹쓸이한 '세포 문장' 모델
            </h3>
            <p>
              항암 면역치료의 게임 체인저로 불리는 CAR-T 세포 치료제도 고형암 앞에서는 종종 무력해진다. 암세포 표면에 CAR-T가 인식할 항원(예: GPNMB) 발현량이 낮거나 아예 숨어 있으면, T세포가 암세포를 지나쳐 버리기 때문이다. 연구자들은 2만여 개 인간 유전자와 1만 5,000여 종의 약물 조합을 하나씩 배양접시에 떨어뜨려 볼 수 없어 오직 직관과 기존 문헌에 의존해 왔다.
            </p>
            <p>
              2026년 12월 1일, 구글 딥마인드가 공개해 해커 뉴스(558점+303점)를 뜨겁게 달군 <strong><code>CellGemma</code></strong>는 이 '실험실의 암흑 속 바늘 찾기'를 단일 워크스테이션 GPU 위로 끌어내렸다. 작년 27B(270억) 파라미터 모델의 <strong>6분의 1</strong> 크기인 <code>Gemma 4 E4B</code> 기반임에도, 단순 통계 평균 대비 <strong>약 50% 더 많은 실제 생물학적 신호</strong>를 포착하며 연구에 포함된 <strong>32개 벤치마크 평가 전부를 석권한 유일한 모델</strong>이 됐다.
            </p>

            <div class="editorial-quote">
              <p>
                "값비싼 클라우드 컴퓨팅 클러스터 없이도 전 세계 생물학자들이 단일 워크스테이션 GPU에서 빠르고 안전하며 저렴하게 대규모 가상 스크리닝을 실행할 수 있다. <strong><code>CellGemma</code>가 우선순위로 꼽은 저분자 약물을 전처리하자, CAR-T 단독으로는 죽지 않던 종양 세포들이 완전히 제거됐다.</strong>"
              </p>
              <small>— Shekoofeh Azizi &amp; Joelle Barral, Google DeepMind CellGemma 발표 (2026.12.01 · Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 범용 거대 모델이 아니라 '도메인 특화 경량 오픈 모델'인가
            </h3>
            <p>
              그동안 많은 세포 파운데이션 모델들이 실패한 지점은 엉뚱한 데 있었다. 수만 개의 유전자 중 약물 투여 후에도 변하지 않는 배경 유전자(Housekeeping genes)나 모든 독성 약물에서 똑같이 나타나는 일반적 스트레스 반응만 열심히 맞히느라, 정작 <strong>"특정 약물이 이 세포의 생존 우회 경로를 어떻게 비트는가"</strong>라는 핵심 변동치를 놓쳤기 때문이다.
            </p>
            <p>
              <code>CellGemma</code>는 환자 종양 데이터셋부터 저분자 약물, 사이토카인, CRISPR 유전자 교란까지 <strong>4대 생물학적 개입과 5억 6,400만 개 세포 상태</strong>를 학습한 뒤, 기저 평균과의 차이(Residual Shift)만 정밀 타격하도록 설계됐다. 게다가 데이터 반출이 극도로 민감한 병원·제약사가 자체 GPU 서버에 곧바로 내려받아 쓸 수 있도록 <strong>완전한 Apache-2.0 오픈 웨이트</strong>로 풀었다는 점이 결정적이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 2만 개 전용 유전자 토큰 × 생물학적 컨텍스트 × 잔차 디코더
            </h3>
            <p>
              <code>google/cellgemma-e4b</code>가 작은 파라미터 크기에도 27B급 성능을 뛰어넘은 비결은 세 가지 아키텍처 혁신에 있다:
            </p>
            <ul>
              <li><strong>약 20,000개 전용 유전자 토큰('Cell Sentence' 압축):</strong> 일반 LLM 토크나이저는 생소한 인간 유전자 이름을 여러 조각으로 찢어 컨텍스트를 낭비한다. <code>CellGemma</code>는 약 2만 개(Space UI 기준 <code>19.8k Gene Vocab</code>)의 인간 유전자 각각에 고유 토큰 1개를 할당해, 세포 하나를 활성 유전자들의 정렬된 시퀀스인 '세포 문장(Cell Sentence)'으로 무손실 압축한다.</li>
              <li><strong>분자 구조 &amp; 단백질 네트워크 결합 컨텍스트:</strong> 신약 후보 물질에 대한 반응을 예측할 때 이름만 외우는 것이 아니라 화학 약물의 분자 구조와 표적 유전자·사이토카인의 국소 단백질 상호작용 네트워크를 함께 입력받아 미지의 약물에도 일반화한다.</li>
              <li><strong>기저 평균 차분(Residual Shift) 집중 및 Wet-lab 실증:</strong> 변하지 않는 배경 유전자를 버리고 기대 평균 대비 상향/하향 이동하는 유전자만 생성한다. 연구진은 이를 통해 2만 개 유전자·1만 5,000개 약물에 대한 <strong>100만 회 이상의 가상 시뮬레이션</strong>을 돌려 갑상선암 세포의 표면 <code>GPNMB</code> 항원을 끌어올리는 약물을 추려냈고, 48시간 공배양 형광 현미경 실험에서 GPNMB CAR-T 세포가 내성 암세포를 사멸시키는 것을 직접 확인했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Google DeepMind CellGemma 단일세포 섭동(Perturbation) 예측 파이프라인</span>
                <span class="schematic-badge">Gemma 4 E4B · 564M Cell States · 32/32 Benchmarks · Apache-2.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Cell Sentence &amp; Context</div>
                  <div class="schematic-desc">
                    약 2만 개 전용 유전자 토큰(1유전자=1토큰)<br>
                    화학 약물 분자 구조 + 단백질 상호작용망 결합<br>
                    약물·사이토카인·CRISPR·다중 유전자 조합 입력
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Gemma 4 E4B + Residual</div>
                  <div class="schematic-desc">
                    5억 6,400만 세포 상태 학습 경량 E4B 백본<br>
                    배경 노이즈 배제, 평균 대비 변동 유전자만 출력<br>
                    <strong>32/32 벤치마크</strong> 전원 통계 평균 돌파
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Virtual Screen → Wet-Lab</div>
                  <div class="schematic-desc">
                    단일 워크스테이션 GPU로 100만 회+ 가상 탐색<br>
                    갑상선암 <code>GPNMB</code> 항원 증폭 약물 선별<br>
                    48h 공배양서 <strong>CAR-T 내성 종양 제거</strong> 실증
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">Hugging Face Space 실화면 — CellGemma Perturbation Studio 라이브 시뮬레이터</span>
              </div>
              <img src="../assets/images/demo_cellgemma.png" alt="Google DeepMind CellGemma Hugging Face Space Perturbation Studio" class="showcase-img">
              <p class="showcase-caption">
                ▲ Hugging Face Spaces에 공식 배포된 CellGemma Perturbation Studio 실화면. 비처리 A549 폐암 세포에 파노비노스타트(Panobinostat) 등을 처리했을 때 Gemma 4 E4B + 잔차 디코더가 예측하는 상향/하향 유전자 변화율을 브라우저에서 직접 시뮬레이션할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: Apache-2.0 오픈 웨이트가 흔드는 바이오 SaaS의 벽
            </h3>
            <p>
              수조 원대 신약 개발 시장에서 폐쇄형 SaaS AI 모델들은 "우리 클라우드로 환자 유전체 데이터를 올리면 표적을 골라주겠다"는 구독 모델을 내세워 왔다. 그러나 실제 임상 환자 데이터를 다루는 병원은 개인정보·규제(HIPAA 등) 때문에 외부 클라우드 업로드를 극도로 꺼린다.
            </p>
            <ul>
              <li><strong>Apache-2.0 완전 개방의 파급력:</strong> 구글 딥마인드가 <code>cellgemma-e4b</code> 가중치와 기술 보고서, 인터랙티브 스튜디오를 <strong>Apache-2.0</strong>으로 풀어버림으로써, 이제 어떤 바이오 스타트업이나 대학 병원도 로컬 GPU 한 장 위에 세계 최고 수준의 세포 섭동 시뮬레이터를 자유롭게 온프레미스 구축하고 상업화할 수 있게 됐다.</li>
              <li><strong>전임상 한계와 검증 책임:</strong> 물론 <code>CellGemma</code>는 실험실 배양 세포주(in vitro)에서의 초기 개념 증명을 마쳤을 뿐, 실제 인체 임상 효능이나 전신 독성을 보증하지는 않는다. 예측 후보군은 반드시 정식 Wet-lab 검증과 독성 시험을 거쳐야 한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: '가장 큰 모델'의 경쟁이 끝나고 '가장 잘 깎인 모델'의 시대가 온다
            </h3>
            <p>
              언어 모델의 세계에서는 더 많은 파라미터와 더 거대한 데이터센터가 진리처럼 여겨졌다. 하지만 세포의 언어를 해독하는 전쟁에서는 27B의 6분의 1 크기인 4B급 모델이 불필요한 배경 소음을 도려내고 2만 개의 정밀 토큰으로 무장해 실험실 현장을 먼저 열었다.
            </p>
            <p>
              거대한 클라우드 대신 연구자의 책상 밑 GPU 한 장에서 암세포의 우회로를 먼저 시뮬레이션하는 날, 생물학의 속도는 마침내 실리콘의 속도를 닮아가기 시작한다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Google+DeepMind+CellGemma+cancer+CAR-T+2026" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://huggingface.co/spaces/google/cellgemma" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> Hugging Face 데모 체험
              </a>
              <a href="https://huggingface.co/google/cellgemma-e4b" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="box"></i> 모델 가중치(HF) 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
