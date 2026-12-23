# -*- coding: utf-8 -*-
# Story 3: alibaba/open-code-review (Hybrid Deterministic + Agent Code Review CLI)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 3] alibaba/open-code-review : HYBRID CODE REVIEW    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_ocr_dec24.jpg" alt="Alibaba OpenCodeReview Hybrid Architecture Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="git-pull-request" style="width:12px;height:12px;fill:#fff;"></i> ENGINEERING #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔍 오늘 ★419 (총 ★60,329 · Apache-2.0) · v1.15.1</span>
              <span class="platform-tag">Go / Deterministic × LLM Agent</span>
              <span class="platform-tag">alibaba / open-code-review</span>
            </div>

            <h2 class="article-headline">
              "범용 코딩 에이전트에 코드 리뷰를 맡겼더니 절반은 빼먹더라" : 알리바바가 2년 실전 검증 끝에 내놓은 하이브리드 리뷰 엔진 <code>OpenCodeReview</code>
            </h2>
            <p class="article-snippet">
              대형 PR이 들어오면 알아서 파일을 건너뛰고 줄 번호를 헛짚던 기존 LLM 스킬의 고질병을 "결정론적 엔지니어링 파이프라인 × 시나리오 특화 에이전트"의 결합으로 해결한 <strong><code>alibaba/open-code-review</code></strong>가 어제 <code>v1.15.1</code> 릴리스와 함께 오늘 <strong>+419스타</strong>(총 <strong>★60,329</strong>)를 돌파했습니다. OpenSSF Gold 배지, <code>AACR-Bench</code> 공개 벤치마크, NPE·스레드 안전성·XSS·SQL 인젝션까지 정확히 짚어내는 분할 정복 아키텍처를 해부합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 500줄만 넘어가면 대충 훑고 "LGTM"을 외치던 에이전트들의 민낯
            </h3>
            <p>
              AI 코딩 에이전트가 코드를 쏟아내는 속도가 빨라질수록, PR 리뷰 대기열은 시한폭탄처럼 불어났다. 많은 팀이 급한 대로 Claude Code나 Cursor에 마크다운 규칙 파일 하나를 붙여 자동 리뷰를 시켜 보았지만, 실무 현장에서 마주한 현실은 냉혹했다. 변경 파일이 수십 개만 넘어가면 에이전트는 컨텍스트 압박을 이기지 못하고 슬그머니 뒷부분 파일을 건너뛰거나, 120번 줄의 버그를 145번 줄에 달아 '위치 표류(Position Drift)'를 일으켰다. 프롬프트 한 줄만 바꿔도 어제 잡던 NPE를 오늘 놓치는 들쑥날쑥함은 보너스였다.
            </p>
            <p>
              알리바바 그룹이 사내에서 수만 명의 개발자에게 2년간 실전 투입하며 수백만 건의 결함을 걸러낸 뒤 Apache-2.0 오픈소스로 풀어낸 <strong><code>alibaba/open-code-review</code></strong>(CLI 명령어 <code>ocr</code>)는 바로 그 "언어 모델 만능주의"에 종지부를 찍는다. 오늘 하루에만 <strong>419스타</strong>를 추가하며 누적 <strong>60,329스타</strong>를 기록했고, 어제(12월 23일) 공개된 <code>v1.15.1</code> 패치에서는 OpenTelemetry 메트릭 비활성화(<code>OTEL_METRICS_EXPORTER=none</code>)와 근거 체크포인트 도달 후 불필요한 코드 검색 억제(#2417)까지 깎아내며 실전 완성도를 끌어올렸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>범용 에이전트 스킬이 실패하는 근본 원인은 리뷰 절차에 하드 제약(Hard Constraints)이 없기 때문이다. 절대 틀려서는 안 되는 단계는 언어 모델이 아니라 결정론적 엔지니어링이 보장하고, 에이전트는 동적 맥락 탐색에만 집중해야 한다.</strong>"
              </p>
              <small>— alibaba/open-code-review 아키텍처 설계 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 "프롬프트 잘 쓰기"가 아니라 "분할 정복 파이프라인"이 답이었는가
            </h3>
            <p>
              <code>OpenCodeReview</code>의 등장 배경에는 알리바바 사내 대규모 프로덕션 트레이스 분석이 깔려 있다. 개발팀은 수만 명 개발자가 돌린 에이전트 도구 호출 로그에서 어떤 툴이 몇 번 반복 호출되는지, 새 도구를 추가할 때 전체 호출 체인이 어떻게 망가지는지를 전수 분석했다. 그 결과 내린 결론은 명확했다. 파일 선택, 연관 파일 묶기, 규칙 주입, 코멘트 위치 고정까지 전부 LLM에게 맡기면 비용과 지연 시간은 폭증하고 정밀도는 추락한다.
            </p>
            <p>
              동시에 이들은 자사 도구의 우수성을 말로 주장하는 대신, 실제 오픈소스 PR 결함 데이터셋인 <strong><code>AACR-Bench</code></strong>를 Hugging Face(<code>Alibaba-Aone/aacr-bench</code>)에 공개하고 <code>v1.15.1</code>에서는 심사 모델 설정(AACR-Bench v2.1 기준 Claude Sonnet 5.5)까지 투명하게 공시(#2416)했다. OpenSSF Best Practices <strong>Gold 배지</strong>까지 획득한 이 Go 기반 바이너리는 이제 Claude Code, Codex, Cursor, Google Antigravity, Kimi Code 어디에나 스킬로 꽂아 쓸 수 있는 표준 리뷰 하네스로 자리 잡고 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 결정론적 파일 번들링 · 템플릿 규칙 엔진 · 외부 위치 반사 모듈
            </h3>
            <p>
              <code>OpenCodeReview</code>(<code>ocr review</code> / <code>ocr scan</code>)는 이름 그대로 <strong>결정론적 엔지니어링(Deterministic Engineering)</strong>과 <strong>에이전트 동적 추론(Agent)</strong>의 엄격한 분업으로 작동한다:
            </p>
            <ul>
              <li><strong>1) 정밀 파일 선별 &amp; 스마트 번들링(Smart File Bundling):</strong> Git diff(2.41+ 기반)나 전체 디렉터리(<code>ocr scan</code>)에서 리뷰 대상 파일을 기계적으로 확정해 누락을 0%로 막는다. 이어 <code>message_en.properties</code>와 <code>message_zh.properties</code>처럼 서로 의존하는 연관 파일들을 하나의 리뷰 번들로 묶어, 각각 격리된 컨텍스트를 가진 서브 에이전트에게 병렬로 배분한다.</li>
              <li><strong>2) 템플릿 기반 규칙 매칭 &amp; 특화 툴셋:</strong> 파일 언어와 성격(Java NPE, 스레드 안전성, XSS, SQL 인젝션 등)에 맞는 규칙만 템플릿 엔진이 정확히 꽂아 주어 노이즈를 제거한다. 또한 최근 패치(#2417, #2398)는 3라운드 검색이나 근거 체크포인트 이후 에이전트가 불필요하게 파일을 헤매지 않도록 조기 수렴을 강제한다.</li>
              <li><strong>3) 외부 위치 고정(Positioning) &amp; 반사(Reflection) 모듈:</strong> 에이전트가 결함을 지적하면 독립된 외부 모듈이 실제 파일 AST·diff 라인 번호와 대조해 줄 단위 코멘트 좌표를 보정하고, 허위 경보(False Positive)를 한 번 더 반사 검증해 Precision과 Recall의 균형(F1)을 맞춘다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Alibaba OpenCodeReview 결정론적 × 에이전트 하이브리드 파이프라인</span>
                <span class="schematic-badge">Go Binary · OpenSSF Gold · Sub-Agent Bundling · AACR-Bench</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Deterministic Prep</div>
                  <div class="schematic-desc">
                    <strong>파일 전수 확정 &amp; 스마트 번들링</strong><br>
                    연관 파일 쌍 자동 그룹화 (병렬 분할)<br>
                    파일 특성별 정밀 보안·결함 규칙 주입
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Isolated Agent Review</div>
                  <div class="schematic-desc">
                    <strong>격리 컨텍스트 서브 에이전트</strong><br>
                    시나리오 특화 툴셋으로 전체 코드 탐색<br>
                    근거 체크포인트 도달 시 검색 조기 종료
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Position &amp; Reflect Gate</div>
                  <div class="schematic-desc">
                    <strong>외부 좌표 보정 &amp; 오탐 반사 검증</strong><br>
                    정확한 diff 줄 번호 매핑 (드리프트 차단)<br>
                    Claude/OpenAI/로컬 엔드포인트 범용 출력
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="shield-check" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 포털 &amp; 벤치마크 — open-codereview.ai</span>
              </div>
              <img src="../assets/images/demo_ocr_dec24.png" alt="Alibaba OpenCodeReview official portal open-codereview.ai" class="showcase-img">
              <p class="showcase-caption">
                ▲ open-codereview.ai 공식 사이트 및 아키텍처 안내 화면. 알리바바 사내 수만 명 개발자 환경에서 검증된 하이브리드 코드 리뷰 CLI의 작동 방식과 AACR-Bench 리더보드·다국어 결함 규칙 체계를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 분기점: 유료 SaaS AI 리뷰 봇의 비용 구조를 해체하다
            </h3>
            <p>
              CodeRabbit이나 Greptile 같은 상용 AI 코드 리뷰 SaaS들은 시트(Seat)당 월 15~30달러를 받으며 GitHub PR에 코멘트를 다는 비즈니스 모델을 키웠다. 그러나 기업 입장에서는 소스코드를 외부 제3자 리뷰 SaaS 서버에 넘겨야 하는 보안 부담과, 개발자 수가 늘어날수록 눈덩이처럼 불어나는 시트 요금이 늘 걸림돌이었다.
            </p>
            <ul>
              <li><strong>BYO-Model &amp; 자체 CI 완전 내재화:</strong> <code>OpenCodeReview</code>(Apache-2.0)는 Node 24/Debian Trixie CI 컨테이너나 로컬 터미널에서 곧바로 돌아가며, 기업이 이미 계약한 OpenAI·Anthropic·사내 로컬 LLM 엔드포인트만 연결하면 된다.</li>
              <li><strong>diff를 넘어선 <code>ocr scan</code> 감사:</strong> PR 변경분뿐만 아니라 낯선 레거시 저장소 전체를 디렉터리 단위로 훑는 <code>ocr scan</code> 기능까지 내장해, 오픈소스 보안 감사와 인수 실사(Due Diligence) 영역까지 흡수하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: AI가 짠 코드를 검증하는 힘은 '더 긴 프롬프트'가 아니라 '단단한 결정론'에서 나온다
            </h3>
            <p>
              생성형 AI 도구가 성숙할수록 드러나는 아이러니가 있다. 에이전트가 강력해질수록 그것을 감싸는 하네스(Harness)는 모호한 자연어보다 차갑고 결정론적인 엔지니어링 규율에 가까워져야 한다는 사실이다.
            </p>
            <p>
              빅테크 내부에서 수백만 개의 버그와 맞부딪히며 벼려진 <strong><code>OpenCodeReview</code></strong>는 오늘 모든 개발팀에 분명한 교훈을 건넨다: AI에게 자유를 주려면, 먼저 절대 어길 수 없는 파이프라인의 레일부터 깔아라.
            </p>

            <div class="project-links">
              <a href="https://open-codereview.ai" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> OpenCodeReview 공식 사이트
              </a>
              <a href="https://www.youtube.com/results?search_query=Alibaba+open-code-review+CLI" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/alibaba/open-code-review" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
