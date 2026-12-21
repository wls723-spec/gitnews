# -*- coding: utf-8 -*-
# Story 2: google/GNM (Generative aNthropometric Model and Ecosystem)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 2] google/GNM : DIGITAL HUMAN INFRASTRUCTURE        -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_gnm_dec22.jpg" alt="Google GNM 3D Parametric Digital Human Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="user-check" style="width:12px;height:12px;fill:#fff;"></i> DIGITAL HUMAN #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🧬 오늘 ★1,826 (총 ★6,487 · Apache-2.0) · GNM Body 전격 공개</span>
              <span class="platform-tag">Python / 3D Parametric Human</span>
              <span class="platform-tag">google / GNM</span>
            </div>

            <h2 class="article-headline">
              "SMPL·FLAME의 독점 라이선스 시대를 끝내다" : 구글이 Apache-2.0으로 전면 개방한 3D 디지털 휴먼 게놈 <code>GNM</code>
            </h2>
            <p class="article-snippet">
              그동안 학계와 산업계가 3D 인간 모델(SMPL, FLAME)을 쓰려면 상용화 때마다 까다로운 비상업적 라이선스 장벽과 치아·혀·안구가 빠진 불완전한 메시에 발목이 잡혔습니다. 12월 17일 <code>GNM Prediction</code>에 이어 어제(12월 21일) 전신 <strong><code>GNM Body</code> 프리뷰</strong>까지 연달아 투하한 구글의 <strong><code>google/GNM</code></strong>은 37,105개 정점의 통합 전신·안면·구강·손 토폴로지와 NumPy·JAX·PyTorch·TensorFlow 네이티브 백엔드를 <strong>상업적 제약 없는 Apache-2.0</strong>으로 풀어내며 하루 만에 1,826스타를 쓸어 담았습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 3D 아바타를 상용 서비스에 얹으려던 스타트업들이 마주하던 보이지 않는 벽
            </h3>
            <p>
              가상 피팅, AI 영상 더빙, 게임 캐릭터 자동 생성, 휴머노이드 로봇 모션 리타게팅을 만드는 팀이라면 누구나 한 번쯤 같은 벽에 부딪혀 봤을 것이다. 연구 논문 구현 단계에서는 업계 표준처럼 쓰이는 <code>SMPL</code>이나 <code>FLAME</code> 같은 3D 파라메트릭 인체 모델(3DMM)을 불러다 쓰면 그만이지만, 막상 프로덕션 제품으로 출시하려 하면 비싼 별도 상용 라이선스 협상을 거쳐야 했다. 게다가 입을 벌려 말하거나 눈동자를 굴릴 때 필수적인 안구·치아·잇몸·혀 같은 해부학적 구조는 비어 있거나 따로 붙여야 하는 경우가 허다했다.
            </p>
            <p>
              구글이 인류 게놈(Genome)에서 이름을 따와 공개한 <strong><code>google/GNM</code></strong>(Generative aNthropometric Model)은 이 오랜 족쇄를 단숨에 끊어냈다. 7월 <code>GNM Head</code> 논문(<code>arXiv:2607.23687</code>)의 토대 위에 12월 17일 단안 영상 3D 복원 파이프라인 <code>GNM Prediction</code>을 풀더니, 어제(12월 21일) 곧바로 전신 모델인 <strong><code>GNM Body</code> 프리뷰</strong>를 릴리스하며 오늘 GitHub 트렌딩 3위(<strong>+1,826스타</strong>, 총 6,487스타)와 Hacker News 메인에 동시 입성했다. 무엇보다 중요한 한 줄은 라이선스 파일에 적혀 있다: <strong>Apache 2.0</strong>.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>GNM은 인간 게놈과 동음이의어로 명명된 새로운 파라메트릭 모델로, 머리·얼굴·목·안구·치아·혀부터 전신·손까지 아우르는 디지털 휴먼의 청사진을 비상업과 상업 모두에 열려 있는 Apache 2.0 라이선스로 제공한다.</strong>"
              </p>
              <small>— google/GNM 공식 생태계 선언 및 GNM Head 기술 보고서</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 생성형 AI 시대에 '순수 선형' 해부학 모델이 다시 왕좌에 오르는가
            </h3>
            <p>
              가우시안 스플래팅과 비디오 확산 모델이 판치는 2026년에 왜 구글은 굳이 정밀한 3D 메쉬와 골격 파라미터를 깎았을까? 비디오 모델 혼자서 사람을 그리면 프레임이 바뀔 때마다 손가락 개수가 변하거나, 입술 모양과 치아 배열이 일그러지는 고질병을 고치기 어렵다. 결국 생성형 비전 모델이 일관된 인간을 그리려면 <strong>엄밀한 기하학적 조건 신호(Conditioning Signal)</strong>가 필요하며, 동시에 미분 가능한(Differentiable) 물리·렌더링 파이프라인에 꽂힐 수 있어야 한다.
            </p>
            <p>
              어제 공개된 <code>GNM Body</code>는 심지어 <strong>신경망 포즈 보정 레이어가 단 하나도 없는 순수 선형(Purely Linear) 미분 가능 모델</strong>로 설계되었다. 무거운 MLP 보정망 없이도 64개 골격 조인트와 24개 절차적 스윙-트위스트(Swing-Twist) 보조 조인트를 결합해 팔다리가 비틀릴 때 소시지처럼 찌그러지는 LBS(Linear Blend Skinning) 특유의 '캔디 래퍼(Candy-wrapper) 붕괴'를 수학적으로 방지했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 골격-연조직 분리 352차원 정체성과 4대 프레임워크 동시 지원
            </h3>
            <p>
              <code>google/GNM</code> 생태계는 크게 기하학 엔진인 <strong><code>GNM Shape</code>(Head &amp; Body)</strong>와 인식 스택인 <strong><code>GNM Head Prediction</code></strong>으로 구성된다:
            </p>
            <ul>
              <li><strong>단일 통합 전신 토폴로지:</strong> <code>GNM Body</code>는 전신 피부, 양손, 안구, 치아·잇몸, 혀까지 총 <strong>37,105개 정점(37,000 쿼드 / 74,000 삼각형)</strong>의 단일 연결 메시로 통합되어 있어 파트 간 접합면 깨짐 없이 OpenXR 캐릭터나 게임 엔진으로 직행한다.</li>
              <li><strong>골격 비율과 연조직의 완전 분리(352차원 Identity):</strong> 61차원의 뼈 축척 모드(<code>skeletal_pca_mapping</code>)와 291차원의 표면·부위(체형·얼굴·치아·손·안구) 형태 모드를 분리했다. 덕분에 키와 팔다리 비율을 독립적으로 늘리면서도 인체 비례 상관관계를 유지하거나 개별 뼈 길이만 정확히 편집할 수 있다.</li>
              <li><strong>195 자유도 전신 포즈 + 383차원 표정:</strong> 64개 제어 조인트(195 DoFs) + 24개 사지 비틀림 보조 조인트가 전신을 구동하는 동시에, <code>GNM Head</code>와 공유하는 383차원 표정 공간으로 동공 크기·혀·입술·눈꺼풀까지 세밀하게 제어한다.</li>
              <li><strong>어디서나 도는 4대 백엔드 &amp; 단안 영상 복원:</strong> 모델 가중치는 첫 실행 시 Hugging Face Hub / Kaggle Models에서 자동 캐시되며, <strong>NumPy, JAX, PyTorch, TensorFlow</strong> 네 가지 백엔드를 모두 공식 지원한다. <code>GNM Prediction</code>은 일반 RGB 카메라 영상만으로 2D 랜드마크를 뽑아 3D GNM Head 메시를 즉시 피팅한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">GNM Ecosystem: 3D 파라메트릭 인체 모델 &amp; 단안 인지 파이프라인</span>
                <span class="schematic-badge">37,105 Vertices · 352D Identity · 383D Expression · 88-Joint Rig</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Disentangled Params</div>
                  <div class="schematic-desc">
                    <strong>골격(61D) + 연조직(291D) 분리</strong><br>
                    383차원 안면·구강·안구 표정 공간<br>
                    일반 단안 RGB 영상서 파라미터 역추정
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Zero-NN Linear Rig</div>
                  <div class="schematic-desc">
                    <strong>64 제어 + 24 트위스트 보조 조인트</strong><br>
                    신경망 보정 없이 캔디래퍼 현상 차단<br>
                    NumPy · JAX · PyTorch · TF 네이티브
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Unified 3D Output</div>
                  <div class="schematic-desc">
                    <strong>37,105 정점(74k 삼각형) 통합 메시</strong><br>
                    피부·손·안구·치아·혀 단일 토폴로지<br>
                    OpenXR · 생성 AI 조건 신호 즉시 활용
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="box" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 쇼케이스 — google.github.io/GNM 파라메트릭 디지털 휴먼 &amp; 전신/두부 복원</span>
              </div>
              <img src="../assets/images/demo_gnm_dec22.png" alt="Google GNM official project webpage showcasing 3D digital human model" class="showcase-img">
              <p class="showcase-caption">
                ▲ google.github.io/GNM 공식 프로젝트 페이지 실제 캡처 화면. 해부학적 정밀도를 갖춘 GNM Head(안구·치아·혀 포함), 전신 GNM Body 프리뷰, 단안 RGB 입력으로부터 3D 휴먼 메시를 피팅해 OpenXR 캐릭터로 구동하는 GNM Prediction 파이프라인을 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: 왜 빅테크가 3D 인체 표준의 통행세를 없애는가
            </h3>
            <p>
              수년간 디지털 휴먼·AR·패션 테크 분야의 수많은 스타트업들은 독일 막스플랑크 연구소(MPI) 계열의 <code>SMPL/SMPL-X/FLAME</code> 라이선스 조항 때문에 상업 제품마다 별도 계약을 맺거나, 자체 스캔 데이터를 구축하느라 막대한 비용을 치렀다. 구글은 고해상도 3D 스캔 데이터베이스와 아티스트 제작 해부학 에셋을 결합한 결과물을 아예 <strong>Apache-2.0</strong>으로 풀어버림으로써 기존 상용 라이선스 해자를 사실상 무력화했다.
            </p>
            <ul>
              <li><strong>AI 아바타·모션·XR 표준 선점:</strong> Google은 자사 Android XR / OpenXR 생태계와 Veo·Gemini 멀티모달 파이프라인 바깥의 오픈소스 커뮤니티까지 모두 동일한 37,105-정점 표준 토폴로지 위로 끌어들이고 있다. 앞으로 오픈소스 3D 아바타 데이터셋과 표정 리타게팅 어댑터들이 GNM 좌표계 기준으로 쌓이기 시작하면 그 자체로 거대한 표준 네트워크 효과가 발생한다.</li>
              <li><strong>미분 가능 물리와 에이전트 연계:</strong> JAX·PyTorch에서 곧바로 미분되는 순수 선형 연산 덕분에, 1초 만에 수천 명의 가상 인간을 배치 시뮬레이션하거나 비전-언어-행동(VLA) 모델의 인체 동작 검증기로 붙이기에 이상적이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 모든 개발자의 노트북 안에 해부학적 인간 표준이 하나씩 들어간다
            </h3>
            <p>
              웹에 HTML이, 이미지에 PNG가 있듯이, 디지털 세상에서 '인간의 몸과 표정'을 기술하는 데에도 누구나 로열티 없이 가져다 쓸 수 있는 공용 언어가 필요했다.
            </p>
            <p>
              <code>pip install</code> 한 번으로 <code>NumPy</code>와 <code>PyTorch</code> 위에서 치아와 혀, 64개 관절까지 살아 움직이는 3D 인간 게놈을 무료로 소환할 수 있게 된 오늘, 디지털 휴먼과 3D AI의 상용화 시계는 한 단계 더 빨라졌다.
            </p>

            <div class="project-links">
              <a href="https://google.github.io/GNM/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> GNM 공식 프로젝트 웹페이지
              </a>
              <a href="https://www.youtube.com/results?search_query=Google+GNM+Generative+Anthropometric+Model" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/google/GNM" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
