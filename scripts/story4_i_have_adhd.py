# -*- coding: utf-8 -*-
# Story 4: ayghri/i-have-adhd

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 4] ayghri/i-have-adhd                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_i_have_adhd.jpg" alt="i-have-adhd Coding Agent Output Discipline Editorial Illustration" class="article-thumb-img">
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★308 폭발 (총 ★65,541) · v0.5.0 릴리즈 · MIT</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">ayghri / i-have-adhd</span>
            </div>

            <h2 class="article-headline">
              &quot;좋은 질문이네요! 도움이 되었길 바랍니다!&quot;를 금지하라 — 코딩 에이전트의 장황한 서론을 잘라내고 단 1줄의 행동만 남기는 <code>i-have-adhd</code>
            </h2>
            <p class="article-snippet">
              코딩 에이전트에게 버그 수정을 물으면 정작 고쳐야 할 파일과 줄 번호는 장황한 칭찬·배경 설명·마무리 인사 속에 파묻히기 일쑤입니다. 성인 ADHD 인지 도구를 LLM 출력 규율로 재설계해 오늘 하루 <strong>308스타</strong>(총 ★65,541)가 몰린 <strong><code>ayghri/i-have-adhd</code></strong>(<code>v0.5.0</code>, MIT)는 "다음 행동부터 먼저 쓰라", "추임새와 요약을 금지하라" 등 10대 절대 규칙으로 Claude Code·Codex·Devin·OpenCode·Copilot의 응답 구조를 완전히 개조합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 당신의 작업 기억(Working Memory)을 갉아먹는 AI의 '친절한 수다'
            </h3>
            <p>
              "Great question! Let me think about this..." 로 시작해 인증 미들웨어의 철학부터 의존성 버전 점검 조언까지 8줄을 늘어놓은 뒤, 마지막에 "Hope this helps!"로 닫는 AI의 전형적 말투. 당장 <code>src/auth.ts</code>의 42번째 줄을 고쳐 테스트를 돌려야 하는 개발자에게 이 '예의 바른 서론과 결말'은 친절이 아니라 인지 부하(Cognitive Load)다. 핵심 명령어를 찾으려 스크롤을 내리는 순간 작업 흐름은 끊기고, 긴 문단 속에서 실행 의지는 식어버린다.
            </p>
            <p>
              오늘 GitHub 트렌딩에서 별 <strong>308개</strong>를 더하며 총 <strong>65,541 스타</strong>를 넘어선 <strong><code>ayghri/i-have-adhd</code></strong>(MIT)는 README 마지막 줄에 이렇게 적어놓았다: <em>"Star ⭐ if it saved you one scroll past one 'Great question!'"</em>. J. 러셀 램지와 앤서니 로스테인의 저서 『The Adult ADHD Tool Kit』을 "인간이 하루를 정리하는 법"이 아닌 <strong>"LLM이 인간에게 답을 내놓는 규율"</strong>로 뒤집어 설계한 이 오픈소스 스킬은, 12월 6일 공개된 <code>v0.5.0</code>에서 Devin·OpenCode·Kimi Code·GitHub Copilot·Oh My Pi·Claude Code까지 지원 범위를 넓히며 개발자들의 필수 기본 스킬로 자리 잡고 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>답을 아는 것과 답을 실행하는 것은 다르다.</strong> '이해했다'와 '끝냈다' 사이의 마찰에서 모든 작업이 죽는다. <strong><code>i-have-adhd</code>는 첫 줄에 곧장 실행할 파일·줄 번호·명령어를 꽂아 넣고, 2분 안에 끝낼 단 하나의 다음 행동으로 매 턴을 닫는다.</strong>"
              </p>
              <small>— ayghri / i-have-adhd 공식 SKILL.md 5대 인지 원칙 &amp; 10대 출력 규칙 (MIT)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 6만 5천 명의 비(非)ADHD 개발자까지 'ADHD 친화적 출력'을 설치하는가
            </h3>
            <p>
              이 프로젝트의 부제는 <em>"ADHD-friendly outputs. No ADHD diagnosis needed!"</em>다. 실제로 GitHub 스타 6만 5천 개를 누른 대다수 엔지니어들이 주목한 진실은 단순하다. 터미널 창 4개를 동시에 띄우고 컨텍스트 스위칭을 반복하는 현대 개발자의 작업 환경에서는, <strong>누구나 작업 기억이 좁아진 '상황적 ADHD' 상태</strong>에 놓인다는 점이다.
            </p>
            <p>
              기존 에이전트들이 RLHF(인간 피드백 기반 강화학습) 과정에서 "길고 공손하며 포괄적인 답변이 높은 점수를 받도록" 훈련되면서, 정작 실전 코딩 현장에서는 <strong>스스로 읽지도 않을 500토큰짜리 서론과 마무리 인사</strong>가 생산성과 토큰 비용을 동시에 갉아먹고 있었다. <code>i-have-adhd</code>는 단 1개의 스킬 마크다운 파일과 플러그인 매니페스트만으로 그 기본값을 강제 전복한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 5대 인지 법칙 기반 10대 강제 규율 &amp; 세션 영속성(Persistence)
            </h3>
            <p>
              <code>skills/i-have-adhd/SKILL.md</code>가 "단순히 짧게 답하라(be concise)"는 흔한 프롬프트와 결정적으로 다른 지점은 3가지 구조적 설계에 있다:
            </p>
            <ul>
              <li><strong>5대 인지 과학 기반의 10대 행동 규율:</strong> 작업 기억 소멸("X를 기억해 두세요" 금지), 실행 마찰 최소화(첫 줄 = 즉시 실행할 명령/경로), 모호한 시간 감각 교정("금방" 대신 구체적 '분' 단위 예측), 도파민 피드백(완료한 성취를 눈에 띄게 표시)에 근거해 ① 다음 행동 선행 ② 다단계 번호 매기기(한 단계에 'and then' 중복 금지) ③ 2분 내 단일 다음 스텝 종결 ④ 곁가지(Tangents) 차단 ⑤ 매 턴 상태 재진술 ⑥ 목록 최대 5개 상한 ⑦ 서론·요약·맺음말(No preamble, No recap, No closers) 전면 금지를 적용한다.</li>
              <li><strong>세션 단위 영속성(Persistence) &amp; 모드 전환 제어:</strong> <code>/i-have-adhd</code>를 한 번 호출하면 몇 턴이 지나거나 주제가 바뀌어도 규칙이 풀리지 않으며, 사용자가 <code>"stop adhd mode"</code> 또는 <code>"normal mode"</code>를 선언할 때만 한 줄 확인 후 기본 말투로 복귀한다.</li>
              <li><strong>멀티 에이전트 플러그인 생태계(<code>v0.5.0</code>):</strong> Claude Code 플러그인 마켓플레이스뿐 아니라 Codex, Devin, OpenCode(<code>opencode plugin add</code>), GitHub Copilot 개인 스킬, Kimi Code v2.3+, Oh My Pi(omp)까지 15개 이상의 언어로 번역된 공식 설치 경로와 <code>SessionStart</code> 훅을 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">i-have-adhd 인지 부하 제거 &amp; 에이전트 출력 재구성 파이프라인 (v0.5.0)</span>
                <span class="schematic-badge">10 Hard Rules · Multi-Agent Plugin · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Strip Fluff &amp; Preamble</div>
                  <div class="schematic-desc">
                    "Great question!"·"Hope this helps!" <strong>전면 삭제</strong><br>
                    배경 철학·곁가지 조언(Tangents) <strong>차단</strong><br>
                    실패 오류도 감정·수식어 없이 <strong>사실만 보고</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Action-First Structuring</div>
                  <div class="schematic-desc">
                    첫 줄에 <strong>파일:줄번호 + 명령어</strong> 즉시 노출<br>
                    다단계 작업은 최대 5개 이하 <strong>단일 행동 번호표</strong><br>
                    매 턴 현재 상태(State)와 완료 성과 가시화
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. 2-Minute Next Step &amp; Lock</div>
                  <div class="schematic-desc">
                    분(Minute) 단위 구체적 예상 소요 시간 명시<br>
                    끝맺음은 <strong>2분 내 실행 가능한 단 1개 행동</strong><br>
                    <code>"stop adhd mode"</code> 전까지 전 턴 영속 유지
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="columns" class="showcase-icon"></i>
                <span class="showcase-title">실제 LLM 응답 전후 비교 — ayghri/i-have-adhd Before vs After</span>
              </div>
              <img src="../assets/images/demo_i_have_adhd.png" alt="i-have-adhd Before and After Agent Output Comparison" class="showcase-img">
              <p class="showcase-caption">
                ▲ GitHub 공식 저장소의 Before / After 비교 화면. 동일한 <code>src/auth.ts</code> 토큰 검증 수정 질문에 대해 기존 LLM이 7줄의 장황한 추론과 인사말을 늘어놓는 반면, 적용 후에는 곧바로 줄 번호·3단계 번호 목록·다음 실패 시 행동 지침 1줄만 출력한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 설계 철학: 프롬프트 한 장이 모델을 바꾸는 UX 혁명
            </h3>
            <p>
              코드 한 줄의 알고리즘보다 <code>SKILL.md</code> 규율 10줄이 6만 5천 스타를 끌어모은 사건은 AI 도구 시장의 본질을 비춘다:
            </p>
            <ul>
              <li><strong>토큰 경제학과 개발자 집중력의 동시 절감:</strong> 불필요한 서론·요약·맺음말을 깎아내면 인간이 읽고 행동으로 옮기는 시간이 줄어들 뿐 아니라, 매 턴 주고받는 컨텍스트 윈도우 낭비와 출력 토큰 비용까지 함께 감소한다.</li>
              <li><strong>적용 경계(브레인스토밍·장문 설계 시 예외):</strong> 물론 아키텍처 트레이드오프를 깊이 토론하거나 다양한 아이디어를 발산해야 할 때는 의도적으로 곁가지와 맥락이 필요하다. 바로 그 때문에 <code>i-have-adhd</code>는 영구 시스템 프롬프트를 덮어쓰는 대신 <code>/i-have-adhd</code>와 <code>"stop adhd mode"</code>로 전환 가능한 상태 머신(Session Persistence) 구조를 택했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 똑똑한 AI보다 '내 눈앞에서 바로 움직이게 만드는 AI'가 이긴다
            </h3>
            <p>
              수년간 모델 벤치마크는 "얼마나 박학다식하게 길게 설명하는가"를 좇아왔지만, 정작 키보드 앞에 앉은 개발자가 원하는 것은 단 3줄의 명확한 다음 행동이었다.
            </p>
            <p>
              <strong><code>ayghri/i-have-adhd</code></strong>는 복잡한 파인튜닝 없이도 <strong>인간 인지 구조에 맞춘 출력 포맷 규율만으로 코딩 에이전트의 체감 지능과 실행력을 2배로 끌어올릴 수 있음</strong>을 65,541개의 스타로 증명했다.
            </p>

            <div class="project-links">
              <a href="https://youtu.be/NEl8kPWZP_Y" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/ayghri/i-have-adhd" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
