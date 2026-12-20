# -*- coding: utf-8 -*-
# Story 3: google-research/harness2 (TRENDING DAILY #1)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] google-research/harness2 : TRENDING DAILY #1      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_harness2_dec21.jpg" alt="Google Research Harness2 Recursive Agent Harnessing Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> GOOGLE RESEARCH #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🧠 오늘 ★2,231 (총 ★30,857 · 포크 3,074) · Apache-2.0</span>
              <span class="platform-tag">Python / Recursive Harnessing</span>
              <span class="platform-tag">google-research / harness2</span>
            </div>

            <h2 class="main-headline article-headline">
              "모델 가중치는 1바이트도 건드리지 않고, 에이전트 스스로 하네스를 재귀 진화시킨다" : 구글 리서치 <code>Harness²</code>
            </h2>

            <div class="article-subheadline">
              정답지 없는 오픈월드 태스크에서 <code>Propose–Probe–Compose</code>로 작업용 하네스를 즉석 개조하고, '개선 하네스(Improvement Harness)'까지 재귀 학습시키는 2계층 자가 최적화 엔진
            </div>
            <p class="article-snippet">
              에이전트 성능의 절반 이상이 모델 자체가 아니라 프롬프트·도구·기억·서브에이전트 설계(Harness)에 달려 있다는 사실은 이제 상식입니다. 오늘 GitHub 일간·Python 트렌딩 1위(<strong>+2,231스타</strong>, 총 <strong>30,857스타</strong>)에 오른 <strong><code>google-research/harness2</code></strong>는 한 발 더 나아가 <strong>"에이전트가 실전 과제를 풀면서 자기 자신의 하네스와, 그 하네스를 고치는 메타 방법론까지 재귀적으로 업그레이드한다"</strong>는 프레임워크를 Apache-2.0으로 공개했습니다. 모델 가중치는 고정한 채 WorkBuddy-Bench에서 최대 <strong>+11.5점</strong>, LAB 법률 벤치마크 부분 통과율 <strong>+11.8%p</strong>를 끌어올린 비결이 코드로 열렸습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 처음 보는 실전 업무 앞에서, 에이전트가 직접 도구를 깎아 쓰고 자기 매뉴얼을 고쳐 쓰다
            </h3>
            <p>
              수개월간 개발자가 수작업으로 다듬어 놓은 코딩 에이전트 프롬프트도, 막상 법률 문서 검토(LAB)나 생소한 오피스·웹 자동화(WorkBuddy-Bench) 같은 '설계 당시 보지 못했던 오픈월드 과제'를 만나면 맥없이 무너진다. 그렇다고 매번 모델 파인튜닝(RL/SFT)을 돌리자니 비용과 시간이 천문학적으로 들고, 기존 자동 프롬프트 최적화 기법들은 훈련용 정답지(Ground Truth)가 있어야만 돌아갔다.
            </p>
            <p>
              노스웨스턴 대학과 구글 클라우드 AI 리서치(Google Cloud AI Research) 팀이 공개한 <strong><code>google-research/harness2</code></strong>(논문 <code>arXiv:2610.14224</code>)는 발상을 완전히 뒤집었다. 에이전트를 <code>Agent = Model(고정) + Harness(편집 가능)</code>으로 분리한 뒤, 모델 가중치는 손대지 않고 모델 주변을 감싼 <strong>8대 하네스 구성요소</strong>를 실전 실행 도중에 직접 수정·검증·합성한다. 더 놀라운 점은 단일 과제만 잘 풀고 끝내는 것이 아니라, <strong>"내가 방금 어떻게 하네스를 고쳐서 성공했는가"라는 개선 경험 자체를 다음 과제를 위한 영구 메모리('개선 하네스')에 다시 축적한다</strong>는 것이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>에이전트를 최적화(Harnessing)하라. 그리고 그 자기 개선 과정 자체를 다시 최적화(Harnessing-level recursion)하라.</strong> 정답 피드백이 없는 오픈월드에서도 실행 간의 행동 대비(Behavioral Contrast)만으로 더 나은 하네스가 탄생한다."
              </p>
              <small>— Google Research Harness² 프로젝트 개요 및 논문 핵심 명제 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '프롬프트 엔지니어링'이 '재귀적 하네스 공학'으로 대체되는가
            </h3>
            <p>
              그동안 빅테크와 오픈소스 커뮤니티는 더 큰 모델 파라미터를 깎는 데 열중하다가, 최근 1년 사이 <strong>하네스(Harness)가 에이전트 지능의 실질적 승수</strong>라는 점을 깨달았다. 하지만 인간 엔지니어가 모든 도메인 예외 상황을 <code>AGENTS.md</code>나 툴 설명서에 일일이 손으로 적어 넣는 방식은 확장성에 명백한 한계가 있었다.
            </p>
            <p>
              <code>Harness²</code>의 공개 데이터는 재귀적 자가 개선의 위력을 숫자로 입증한다. <code>Gemini 3.5 Flash / OpenCode</code>와 <code>GLM-5</code> 조합으로 세 가지 전문 벤치마크를 돌린 결과, 단 한 번의 Harness² 스텝만으로도 기본 하네스 대비 <strong>WorkBuddy-Bench 최대 +11.5점</strong>(Code <code>73.4 → 80.8</code>, Web <code>69.9 → 78.3</code>, Office <code>74.0 → 83.4</code>), <strong>JobBench +4.5점</strong>, <strong>LAB 부분 통과율 +11.8%p</strong> 상승을 기록했다. 게다가 과제 수준 재귀 예산(<code>--k</code>)을 1에서 5로 늘리면 점수가 꺾이지 않고 계속 우상향(WB-Code <code>+4.3점</code> 추가 상승)하며, <code>OpenCode</code>뿐 아니라 <code>Codex</code> 실행기(<code>--substrate cx</code>)까지 즉시 연결할 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 8대 편집 가능 컴포넌트와 2중 재귀(Propose–Probe–Compose) 루프
            </h3>
            <p>
              Harness²는 모델 주변의 런타임 환경을 <strong>시스템 프롬프트·가드레일·메모리·스킬(컨텍스트 구성), 도구 가이드·스크립트(도구 인터페이스), 서브에이전트(위임 오케스트레이션), 플러그인(미들웨어)</strong> 등 8가지 편집 가능 컴포넌트로 추상화하고, 두 층위의 재귀 루프를 회전시킨다:
            </p>
            <ul>
              <li><strong>1) 과제 수준 재귀 (Task-level Recursion — Propose–Probe–Compose):</strong> 정답지 없이도 작동하는 핵심 엔진. 초기 하네스로 과제를 실행한 뒤, '하네스 에디터'가 범용(Invariant) 수정안과 도메인 특화(Domain) 수정안을 각 <code>K</code>개씩 제안(Propose)한다. 동일한 과제에 후보 하네스들을 실제로 탐침 실행(Probe)한 뒤, 실행 결과들 사이의 <strong>행동 차이(Behavioral Contrast)</strong>만 분석해 장점만 취합한 최종 하네스를 합성(Compose)한다.</li>
              <li><strong>2) 병렬(Parallel) vs 순차(Sequential) 스케일링:</strong> <code>--mode parallel</code>은 <code>K</code>개 일반 후보와 <code>K</code>개 도메인 후보를 넓게 탐색해 공유 증거에서 <code>K</code>개 합성안을 뽑아내며, <code>--mode sequential</code>은 직전 단계에서 다듬어진 하네스와 누적 증거를 다음 스텝으로 이어받아 깊게 연마한다.</li>
              <li><strong>3) 하네싱 수준 재귀 (Harnessing-level Recursion — Experience Reflector):</strong> 각 과제가 끝나면 '경험 성찰기(Experience Reflector)'가 어떤 하네스 편집이 왜 통했는지 근거를 정리해 영구 <strong>개선 하네스($\mathcal{R}$)</strong>를 업데이트한다. 덕분에 에이전트는 과제를 치를수록 '하네스를 고치는 실력' 자체가 복리처럼 쌓인다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Google Research Harness² 2계층 재귀 에이전트 최적화 파이프라인</span>
                <span class="schematic-badge">Frozen Model Weights · 8 Editable Components · OpenCode &amp; Codex</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Propose &amp; Probe (Task)</div>
                  <div class="schematic-desc">
                    <strong>범용 + 도메인 후보 하네스 탐침</strong><br>
                    8개 컴포넌트(프롬프트·도구·메모리 등) 변형<br>
                    정답지 없이 동일 태스크 실전 실행 대조
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Contrastive Compose</div>
                  <div class="schematic-desc">
                    <strong>행동 차이 기반 최적 하네스 합성</strong><br>
                    Parallel(폭 탐색) / Sequential(깊이 연마)<br>
                    결함 제거 및 성공 전략 결합 산출물 도출
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Experience Reflector</div>
                  <div class="schematic-desc">
                    <strong>개선 하네스($\mathcal{R}$) 영구 업데이트</strong><br>
                    채택된 하네스·증거 기반 교훈 아카이빙<br>
                    다음 오픈월드 과제 시작 성능 지속 상승
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="activity" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 페이지 — harness2.github.io 벤치마크 성과 및 재귀 아키텍처</span>
              </div>
              <img src="../assets/images/demo_harness2_dec21.png" alt="Harness2 official project page showing WorkBuddy-Bench results and recursive architecture" class="showcase-img">
              <p class="showcase-caption">
                ▲ harness2.github.io 공식 연구 페이지 화면. Gemini 3.5 Flash / OpenCode 기준 WorkBuddy-Bench(Code·Web·Office)에서 Meta-Harness와 기존 베이스라인을 큰 폭으로 앞서는 성능 그래프와 k=1→5 스케일링 곡선, Task-level 및 Harnessing-level 2중 재귀 구조가 시각화되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 모델 학습이 막힌 시대에 열린 '추론 시간 자기진화'의 고속도로
            </h3>
            <p>
              오늘 Story #2에서 본 것처럼 프론티어 모델 가중치나 사전학습 연구의 문턱이 높아지고, 기업 고객 데이터가 사내 보안망을 벗어날 수 없는 상황에서 <strong>가중치 업데이트 없이 동작하는 Apache-2.0 오픈소스 하네스 최적화</strong>는 기업 AI 엔지니어링의 결정적 돌파구다.
            </p>
            <ul>
              <li><strong>추론 컴퓨팅(Test-Time Compute)의 구조화:</strong> 단순히 모델이 "생각(Chain-of-Thought)"을 길게 하게 두는 수준을 넘어, 실제 샌드박스 안에서 도구 사용법과 서브에이전트 배치를 실험·비교하고 <code>harness2-demo</code>처럼 결정론적 로컬 실행기로 검증까지 돌리는 '시스템 레벨 테스트타임 스케일링'이 표준화되고 있다.</li>
              <li><strong>평가 오염(Benchmark Contamination) 경고:</strong> 구글 리서치 팀 스스로도 README에서 "<code>OpenCode</code>·<code>Codex</code> 실행기의 네트워크가 열려 있으면 온라인에 공개된 벤치마크 채점 기준에 접근할 위험이 있으므로 평가 전 반드시 네트워크를 차단하라"고 경고했다. 에이전트가 영리해질수록 하네스 자가 진화가 '치팅 경로'가 아닌 '실제 문제 해결'을 향하도록 격리하는 보안 설계가 필수 과제로 떠올랐다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 똑같은 엔진이라도, 스스로 튜닝하는 팀의 에이전트는 어제와 다르다
            </h3>
            <p>
              인간 개발자가 <code>SKILL.md</code>와 시스템 프롬프트를 수동으로 고쳐가며 에이전트를 달래던 시대는 이제 반자동 공방에서 자동화 공장으로 넘어가고 있다. <code>Harness²</code>는 모델이 똑같더라도 주변의 8개 기어를 재귀적으로 다시 조립하는 것만으로 전혀 다른 차원의 에이전트가 탄생함을 코드와 숫자로 증명했다.
            </p>
            <p>
              당신의 에이전트 워크플로우는 오늘 실패한 작업에서 단지 에러 로그만 남겼는가, 아니면 내일 더 잘 일할 수 있도록 자기 자신의 작업 매뉴얼을 한 줄 고쳐 놓았는가?
            </p>

            <div class="project-links">
              <a href="https://harness2.github.io" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> Harness² 공식 연구 페이지
              </a>
              <a href="https://www.youtube.com/results?search_query=Harness2+Recursive+Agent+Harnessing+Google+Research" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/google-research/harness2" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
