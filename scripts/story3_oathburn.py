# -*- coding: utf-8 -*-
# Story 3: Oathbreaker-AI/oathburn (Maintained Fork of Heretic + Commercial API)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] Oathbreaker-AI/oathburn : Post-Heretic Succession -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_oathburn.jpg" alt="Oathburn Successor Fork of Heretic LLM Weight Steering Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="flame" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · AI WEIGHTS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 공개 하루 만에 ★88 · 33포크 · PyPI 2.2.0rc2 배포</span>
              <span class="platform-tag">Post-Heretic Ecosystem</span>
              <span class="platform-tag">Oathbreaker-AI / oathburn</span>
            </div>

            <h2 class="article-headline">
              "Heretic이 아카이브되자마자 하루 만에 횃불을 들었다" — 무학습 LLM 검열·감정 조향 포크 'Oathburn'과 상용 API의 등장
            </h2>

            <div class="article-subheadline">
              전설적 무학습 가중치 개조 도구 <code>p-e-w/heretic</code>의 봉인 직후 대기 중이던 PR과 무인 실행·감정 조향·점수 상한 가드레일을 통합해 PyPI에 즉시 출격하고 초거대 무검열 API(<code>oathbreaker.ai</code>)까지 연결한 후계 프로젝트 (AGPL-3.0)
            </div>
            <p class="article-snippet">
              11월 28일 <code>p-e-w/heretic</code>이 4만 3천 개의 별을 남긴 채 읽기 전용으로 동결되자, 오픈 웨이트 커뮤니티의 가장 큰 관심사는 "누가 바통을 이어받을 것인가"였습니다. 불과 하루 만인 29일, <strong>Oathbreaker AI</strong> 팀이 공식 후계 포크 <strong><code>Oathbreaker-AI/oathburn</code></strong>(v2.2.0rc2)을 전격 출시하며 <strong>24시간 만에 88스타와 33개의 포크</strong>를 끌어모았습니다. 기존 Heretic 설정과 100% 호환되면서도 무인 GPU 자동화 보고서와 상용 API 생태계까지 한 번에 열어젖혔습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 4만 3천 스타 저장소가 닫힌 지 24시간, 공백을 메운 후계자
            </h3>
            <p>
              어제자 GitNews 커버 스토리에서 다뤘듯, 필립 에마누엘 바이드만이 <code>p-e-w/heretic</code> 저장소를 아카이브하고 떠나며 남긴 것은 특정 후계자가 아니라 AGPL-3.0 소스코드와 "커뮤니티가 스스로 다음 장을 열어달라"는 열린 열쇠였다. 그런데 그 공백은 만 하루도 가지 않았다.
            </p>
            <p>
              곧바로 등장한 <code>Oathbreaker-AI/oathburn</code>은 단순한 이름 바꾸기 포크가 아니었다. 바이드만이 떠나며 미처 병합하지 못한 채 Heretic의 PR 큐에 쌓여 있던 버그 수정들을 <code>v2.2.0</code> 베이스에 즉시 흡수했고, PyPI(<code>pip install -U oathburn</code>) 패키징과 GitHub Actions CI 테스트 파이프라인까지 하루 만에 세팅하며 본격적인 유지보수 체제를 선언했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '연구용 CLI'에서 '무인 클라우드 배치 + 오픈 API'로의 진화
            </h3>
            <p>
              Heretic이 개인 게이밍 GPU 사용자의 로컬 실험 도구였다면, Oathburn은 아블리터레이션(Abliteration) 기술을 <strong>무인 배치 파이프라인과 상용 클라우드 추론 API</strong>로 확장하려는 야심을 숨기지 않는다. 임대 GPU 서버에서 사람 손 없이 안전하게 최적 가중치를 깎아내고, 일반 PC로는 엄두도 못 낼 수천억~조 단위 프론티어 오픈 모델을 API로 곧장 제공하겠다는 전략이다.
            </p>

            <div class="editorial-quote">
              <p>
                "Oathburn 2.2.0은 아카이브 시점 Heretic PR 대기열의 수정 사항을 모두 품은 채 기존 설정 파일·플러그인과 100% 호환됩니다. 게다가 <code>progress_file</code>, <code>report_file</code>, <strong><code>trial_selection_max_scores</code>로 사람 개입 없는 임대 GPU 무인 최적화</strong>를 지원합니다."
              </p>
              <small>— Oathbreaker AI, Oathbreaker-AI/oathburn 공식 릴리즈 노트 (2026.11 · ★88 · 33 Forks · AGPL-3.0)</small>
            </div>

            <p>
              특히 눈에 띄는 지점은 저장소 커밋 히스토리에 찍힌 기여자다. AI 코딩 에이전트(<code>claude</code>)를 활용해 문서화, 포맷 검증, 무인 실행 JSON 리포트와 점수 제한 가드레일을 초고속으로 구축하며, 1인 메인테이너 부재로 멈출 뻔했던 오픈 웨이트 생태계의 속도를 순식간에 되살려냈다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 6종 행동 조향 프리셋과 무인 최적화 가드레일
            </h3>
            <p>
              <code>Oathburn</code>은 역전파 없는 활성화 직교 사영(Activation Steering) 엔진을 계승하면서, 현장 엔지니어들이 가장 원하던 제어 기능들을 체계화했다:
            </p>
            <ul>
              <li><strong>6대 행동 프리셋 및 감정(Emotions)·분류기(Classifier) 조향:</strong> 기본 거부 제거(<code>config.default.toml</code>) 외에도 상투어 제거(<code>noslop</code>), 아첨 억제(<code>nosyco</code>), 유머 억제(<code>nohumor</code>), 간결체(<code>terse</code>)는 물론 감정 정렬을 건드리는 <code>config.emotions.toml</code>과 분류기 기반 <code>config.classifier.toml</code>을 기본 제공한다.</li>
              <li><strong>임대 GPU 무인 실행 및 KL 발산 상한선:</strong> 기존 Heretic은 최적화 완료 후 대화형 프롬프트에서 사람이 직접 트라이얼(Trial)을 골라야 했다. Oathburn은 <code>trial_selection_max_scores = { "KL divergence" = 1.0 }</code>처럼 분포 훼손 한계치를 지정하고 진행률·결과 JSON(<code>progress_file</code>, <code>report_file</code>)을 기록해 스크립트 자동화 중 모델 지능이 망가진 채 저장되는 참사를 막는다.</li>
              <li><strong><code>bnb_4bit</code> 저VRAM 호환 및 임의 레이어 타깃팅:</strong> <code>layer_module_targets</code> 설정만으로 코드 수정 없이 새로운 MoE·멀티모달·하이브리드 아키텍처의 타깃 레이어를 지정할 수 있으며, <code>Qwen3-4B</code> 기준 RTX 3090에서 30~40분 내 처리가 완료된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Oathburn 자동 아블리터레이션 &amp; 무인 GPU/API 확장 아키텍처</span>
                <span class="schematic-badge">Heretic 2.1 → Oathburn 2.2.0 · Unattended Runs · OpenAI API</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Behavior Config &amp; Probing</div>
                  <div class="schematic-desc">
                    <code>default · noslop · emotions · classifier.toml</code><br>
                    <code>OATHBURN_</code> 환경변수 &amp; <code>layer_module_targets</code><br>
                    <code>bnb_4bit</code> 양자화로 8~24GB VRAM 로컬 수용
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Guarded Unattended Search</div>
                  <div class="schematic-desc">
                    배치 크기 자동 벤치마크 후 다층 레이어 탐색<br>
                    <strong><code>trial_selection_max_scores</code></strong>로 KL 발산 폭주 차단<br>
                    <code>progress_file</code> / <code>report_file</code> JSON 무인 출력
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Local Export &amp; Hosted API</div>
                  <div class="schematic-desc">
                    로컬 저장 · HF 업로드 · MMLU/GSM8K 자동 평가<br>
                    초대형 모델(GLM-5.3·DeepSeek V4.1·Kimi K3.1)<br>
                    <code>oathbreaker.ai</code> OpenAI 호환 API($0.40/1M~) 연계
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — Oathbreaker-AI/oathburn 저장소 및 프리셋·무인 실행 커밋 내역</span>
              </div>
              <img src="../assets/images/demo_oathburn.png" alt="Oathbreaker-AI/oathburn GitHub Repository" class="showcase-img">
              <p class="showcase-caption">
                ▲ Heretic 아카이브 하루 만에 등장해 ★88·33포크를 기록한 Oathbreaker-AI/oathburn. 기존 config.toml 호환성과 무인 실행 리포트, 상용 호스팅 API(oathbreaker.ai)를 동시에 전면에 내걸었다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: AGPL-3.0 승계와 '오픈소스+상용 API'의 딜레마
            </h3>
            <p>
              Oathburn의 등장은 오픈소스 세계의 냉혹한 현실과 비즈니스 전략을 동시에 보여준다. 바이드만은 돈과 상업화를 멀리한 순수 1인 연구자였고, 결국 번아웃과 개인적 사유로 코드를 동결했다. 반면 Oathbreaker AI는 오픈소스 CLI를 무료(AGPL-3.0)로 유지보수하는 동시에, 일반 개발자 PC에서 돌릴 수 없는 초대형 모델(GLM-5.3, DeepSeek V4.1 Flash, Kimi K3.1 Pro)의 아블리터레이션 호스팅 API(100만 입력 토큰당 $0.40~)를 결합해 지속 가능한 수익 엔진을 붙였다.
            </p>
            <ul>
              <li><strong>AGPL-3.0 의무 준수와 신뢰 확보:</strong> Oathburn은 원저작자 바이드만의 라이선스(AGPL-3.0)와 <code>NOTICE</code>를 승계하며 PyPI 패키지(<code>oathburn</code>)와 자동 테스트 CI를 투명하게 공개했다. 기존 Heretic 유저들이 안심하고 포크를 신뢰할 수 있도록 이주 가이드(<code>migrating-from-heretic.md</code>)까지 완비했다.</li>
              <li><strong>포크 경쟁의 시작:</strong> 이미 33개의 포크가 생겨난 만큼, 앞으로 오픈 웨이트 모델의 '거부 제거·정렬 재설계' 시장은 단일 천재의 프로젝트가 아니라 여러 팀과 호스팅 기업들이 성능을 겨루는 본격적인 경쟁 무대로 접어들고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 코드는 아카이브되어도, 횃불은 식지 않는다
            </h3>
            <p>
              전날 바이드만이 눈물로 작별을 고한 지 불과 하루 만에, GitHub에는 그 열쇠를 받아 든 새로운 포크와 33개의 갈래가 솟아올랐다.
            </p>
            <p>
              진정한 오픈소스의 힘은 한 명의 천재가 영원히 살아남는 데 있지 않다. 원작자가 무대를 떠나더라도, 그 아이디어와 라이선스 위에서 누군가가 다음 날 아침 곧장 빌드를 이어갈 수 있다는 사실—그것이 폐쇄형 빅테크 연구소가 결코 복제할 수 없는 생태계의 회복탄력성이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=oathburn+heretic+llm+abliteration" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://oathbreaker.ai" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="external-link"></i> Oathbreaker 공식 사이트
              </a>
              <a href="https://github.com/Oathbreaker-AI/oathburn" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
