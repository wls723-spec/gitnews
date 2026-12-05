# -*- coding: utf-8 -*-
# Story 2: mattpocock/skills (Skills For Real Engineers)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] mattpocock/skills                                 -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_mattpocock_skills.jpg" alt="Matt Pocock Skills for Real Engineers Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="wrench" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · ENGINEERING SKILLS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 트렌딩 2위 · 오늘 ★1,117 급등(총 ★340,430) · MIT 오픈소스</span>
              <span class="platform-tag">GitHub Trending #2</span>
              <span class="platform-tag">mattpocock / skills</span>
            </div>

            <h2 class="article-headline">
              "'바이브 코딩'은 끝났다, 이제 시니어 엔지니어의 규율을 이식하라" — 맷 포콕의 에이전트 스킬 킷 <code>mattpocock/skills</code>
            </h2>

            <div class="article-subheadline">
              거대하고 경직된 스펙 프레임워크(GSD·BMAD·Spec-Kit)를 거부하고 <code>/grill-me</code>·<code>/tdd</code>·<code>/implement-spec</code>·<code>/improve-codebase-architecture</code> 등 작고 조합 가능한 실전 스킬로 코드베이스 부패를 막는 엔지니어링 표준
            </div>
            <p class="article-snippet">
              코딩 에이전트가 수백 줄짜리 PR을 순식간에 쏟아내면서 개발자들의 고민은 '코드 생성 속도'에서 '통제 불능의 스파게티 코드(Ball of Mud)'로 옮겨갔습니다. 오늘 하루에만 별 <strong>1,117개</strong>가 쏟아지며 누적 <strong>★340,430</strong>을 돌파한 TypeScript 구루 맷 포콕(Matt Pocock)의 <strong><code>mattpocock/skills</code></strong>는 개발자의 통제권을 빼앗는 무거운 올인원 워크플로우 대신, 에이전트가 코딩 전 집요하게 역질문(<code>/grill-me</code>)하고 도메인 용어집(<code>GLOSSARY.md</code>)과 TDD·병렬 스펙 구현·아키텍처 심화 리포트를 수행하게 만드는 조합형 <code>SKILL.md</code> 모음집입니다.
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
              <i data-lucide="flame"></i> 1. 리드: 프롬프트 한 줄로 만든 앱이 일주일 만에 수정 불가능한 진흙탕이 되는 순간
            </h3>
            <p>
              "완벽하게 작동하는 줄 알았는데 기능 하나 고치려니 전체가 무너진다." AI 코딩 에이전트 도입 첫 달의 달콤함이 지나간 개발팀이라면 누구나 한 번쯤 마주하는 악몽이다. 에이전트는 묻지 않고 추측하며, 프로젝트 고유의 용어 대신 20단어짜리 장황한 변수명을 지어내고, 테스트 없이 코드를 얹어 기술 부채(Software Entropy)를 빛의 속도로 증폭시킨다.
            </p>
            <p>
              Total TypeScript와 AI Hero로 알려진 엔지니어 맷 포콕(Matt Pocock)이 <code>.agents</code> 디렉토리를 통째로 열어젖힌 <strong><code>mattpocock/skills</code></strong>(총 <strong>★340,430</strong> · 포크 <strong>28,886회</strong> · MIT)는 바로 이 현장의 피로감을 정면으로 돌파한다. 오늘 12월 5일에도 <code>implement-spec</code>의 서브에이전트 핸즈온 위임(<code>#1556</code>)과 <code>handoff</code> 문서 날짜·만료 경고(<code>#1554</code>)가 연달아 반영되며, Claude Code·Codex·Copilot·Gemini CLI·Cursor·OpenCode·Devin을 아우르는 실전 엔지니어링 표준으로 각광받고 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "GSD, BMAD, Spec-Kit 같은 접근법은 프로세스 전체를 소유하려 들지만, 그 과정에서 <strong>개발자의 통제권을 빼앗고 프로세스 자체의 버그를 고치기 어렵게 만든다.</strong> 이 스킬들은 작고, 수정하기 쉬우며, 서로 조합할 수 있도록 수십 년의 엔지니어링 기본기를 압축한 것이다."
              </p>
              <small>— Matt Pocock (mattpocock/skills 공식 선언 · MIT License)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 에이전트가 실패하는 4가지 고질병과 시니어 엔지니어링의 역습
            </h3>
            <p>
              맷 포콕은 에이전트 코딩이 실패하는 원인을 추상적인 모델 지능 부족이 아니라, 에릭 에반스(DDD)·켄트 벡(XP)·존 오스터하우트(<em>A Philosophy of Software Design</em>)가 수십 년간 경고해 온 <strong>4가지 소프트웨어 공학 실패 모드</strong>에서 찾는다:
            </p>
            <p>
              ① <strong>요구사항 오해:</strong> 개발자 자신도 정확히 무엇을 원하는지 모르는 상태에서 코딩부터 시킨다. → <code>/grill-me</code>와 <code>/grill-with-docs</code>로 에이전트가 설계 결정 트리의 모든 가지를 집요하게 인터뷰하게 만든다. ② <strong>장황한 어휘 불일치:</strong> 도메인 개념을 몰라 생각 토큰을 낭비한다. → <code>GLOSSARY.md</code>와 인라인 ADR(아키텍처 결정 기록)을 자동 갱신해 "레슨이 파일 시스템에 구체화되는 단계"라는 긴 문장을 <em>"materialization cascade"</em> 두 단어로 압축한다. ③ <strong>피드백 루프 부재:</strong> 작동 확인 없이 코드를 쌓는다. → 수직 슬라이스 단위 Red-Green-Refactor <code>/tdd</code>와 단계별 게이트 디버깅 <code>/diagnosing-bugs</code>로 묶는다. ④ <strong>진흙탕 아키텍처:</strong> 얕고 파편화된 모듈이 난립한다. → <code>/improve-codebase-architecture</code>가 정기적으로 코드베이스를 훑어 '깊은 모듈(Deep Modules)' 통합 후보를 시각적 HTML 리포트로 제안한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: User-Invoked 오케스트레이터와 Model-Invoked 규율의 2축 분리
            </h3>
            <p>
              <code>mattpocock/skills</code>가 여타 프롬프트 모음과 결정적으로 다른 지점은 스킬을 <strong>호출 주체(Who invokes)</strong>와 <strong>실행 경계</strong>에 따라 엄격히 이원화한 아키텍처에 있다:
            </p>
            <ul>
              <li><strong>User-Invoked(사용자 호출형) vs Model-Invoked(모델 자율 호출형):</strong> <code>/grill-me</code>, <code>/to-spec</code>, <code>/to-tickets</code>, <code>/implement-spec</code>, <code>/wayfinder</code> 같은 사용자 호출형 스킬은 전체 작업 흐름을 오케스트레이션한다. 반면 <code>tdd</code>, <code>domain-modeling</code>, <code>codebase-design</code>, <code>code-review</code>, <code>grilling</code> 같은 모델 호출형 스킬은 필요할 때 에이전트가 스스로 꺼내 쓰는 재사용 가능한 공학 규율이다. 사용자 호출형은 모델 호출형을 부를 수 있지만, 다른 사용자 호출형은 부르지 못하게 막아 순환 혼란을 차단한다.</li>
              <li><strong>트레이서 불릿(Tracer-Bullet) 티켓 &amp; 프론티어 병렬 구현:</strong> <code>/to-tickets</code>가 스펙을 선행 의존성 엣지(Blocking edges)가 명시된 수직 슬라이스 티켓으로 쪼개면, <code>/implement-spec</code>이 준비된 프론티어(Ready frontier) 티켓마다 구현 서브에이전트들을 병렬 투입한다. 직후 <code>/code-review</code>가 <strong>Standards 축(코딩 표준·Fowler 스멜)</strong>과 <strong>Spec 축(원본 스펙 충실도)</strong>을 분리된 병렬 서브에이전트로 교차 검증해 컨텍스트 오염을 원천 봉쇄한다.</li>
              <li><strong>멀티 하네스 네이티브 배포:</strong> Claude Code·Codex·Copilot용 자동 업데이트 플러그인 마켓플레이스와 Gemini CLI, 그리고 <code>npx skills@latest add mattpocock/skills</code>(<code>skills.sh</code>)를 통해 Cursor·OpenCode·Devin·Windsurf·Pi까지 즉시 편집 가능한 마크다운으로 이식된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">mattpocock/skills 실전 엔지니어링 파이프라인 (Alignment → Deep Design → Verified PR)</span>
                <span class="schematic-badge">User-Invoked Orchestrators × Model-Invoked Disciplines</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Grill &amp; Ubiquitous Language</div>
                  <div class="schematic-desc">
                    <code>/grill-with-docs</code>로 설계 트리 전수 인터뷰<br>
                    <code>GLOSSARY.md</code>·인라인 ADR 자동 정제<br>
                    <code>/to-spec</code> → <code>/to-tickets</code> <strong>트레이서 불릿 분할</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Parallel TDD Execution</div>
                  <div class="schematic-desc">
                    <code>/implement-spec</code>이 Ready 티켓 병렬 배분<br>
                    <code>/tdd</code> Red-Green-Refactor 수직 슬라이스<br>
                    <code>/diagnosing-bugs</code> <strong>가설·계측 게이트 루프</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Dual-Axis Review &amp; Deepen</div>
                  <div class="schematic-desc">
                    <code>/code-review</code>(Standards vs Spec 분리 검증)<br>
                    <code>/pr</code> 최소 시각화 + Blast Radius 경고<br>
                    <code>/improve-codebase-architecture</code> <strong>주기적 리팩터</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 배포 포털 실화면 — skills.sh/mattpocock/skills 스킬 레지스트리 및 설치 인덱스</span>
              </div>
              <img src="../assets/images/demo_mattpocock_skills.png" alt="skills.sh mattpocock skills Official Registry and CLI Installer" class="showcase-img">
              <p class="showcase-caption">
                ▲ 공식 스킬 레지스트리(skills.sh/mattpocock/skills)에서 제공되는 20여 종의 엔지니어링·생산성 스킬 목록과 멀티 에이전트 원라인 설치 인덱스. Claude Code·Codex·Copilot·Cursor·Gemini CLI 등 팀이 쓰는 어떤 하네스에도 즉시 동일한 공학 워크플로우를 이식할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: '프로세스 독점 프레임워크' 대 '열린 마크다운 스킬'
            </h3>
            <p>
              2026년 에이전트 개발 생태계에서는 소프트웨어 수명주기를 블랙박스 파이프라인으로 감싸는 상용·대형 프레임워크와, 소스가 100% 투명하게 노출된 경량 스킬 생태계 간의 노선 경쟁이 치열하다:
            </p>
            <ul>
              <li><strong>편집 가능성과 팀 문화의 내재화:</strong> 무거운 스펙 오케스트레이터는 초기 데모는 멋지지만, 사내 이슈 트래커(Linear/GitHub/로컬 파일)나 고유 배포 규칙에 어긋나는 순간 디버깅 지옥으로 변한다. <code>mattpocock/skills</code>는 처음 실행하는 <code>/setup-matt-pocock-skills</code> 단계에서 팀의 트래커·라벨·문서 위치를 물어보고, 모든 규칙을 사람이 읽고 고칠 수 있는 MIT 마크다운으로 남긴다.</li>
              <li><strong>모델 발전에 따른 수명(Bitter Lesson) 방어:</strong> 차세대 프론티어 모델이 나올수록 과도한 프롬프트 꼼수는 오히려 모델의 손발을 묶는 족쇄가 되지만, '구현 전 모호성 해소', '도메인 용어 통일', '작은 TDD 루프', '두 축 분리 코드 리뷰' 같은 고전 소프트웨어 공학 원칙은 인간과 AI 모두에게 유효한 불변의 레버리지로 남는다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 에이전트 시대의 진짜 생산성은 '코드를 쓰기 전에 얼마나 날카롭게 묻는가'에서 갈린다
            </h3>
            <p>
              누구나 AI에게 "로그인 기능 만들어줘"라고 말할 수 있는 시대에, 결과물의 품질을 가르는 것은 모델 파라미터 수가 아니라 작업에 들어가기 전 에이전트와 주고받는 설계의 밀도다.
            </p>
            <p>
              <code>mattpocock/skills</code>를 설치한 개발자의 터미널에서 가장 자주 울리는 명령어가 코드 생성이 아니라 <strong><code>/grill-me</code>(나를 집요하게 취조해줘)</strong>라는 사실은, 시니어 엔지니어링의 본질이 AI 시대에도 여전히 '명확한 사고와 짧은 피드백 루프'에 있음을 웅변한다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Matt+Pocock+skills+for+real+engineers+AI+coding" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://skills.sh/mattpocock/skills" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 skills.sh 스킬 허브
              </a>
              <a href="https://github.com/mattpocock/skills" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
