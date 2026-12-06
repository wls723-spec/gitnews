# -*- coding: utf-8 -*-
# Story 1: RinDig/icm-architect (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] RinDig/icm-architect : COVER STORY                -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_icm_architect.jpg" alt="ICM Architect Folder Structure as Agent Architecture Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 GitHub 트렌딩 1위 · 오늘 ★2,810 폭발(총 ★7,204) · MIT 오픈소스</span>
              <span class="platform-tag">GitHub Trending #1</span>
              <span class="platform-tag">RinDig / icm-architect</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"수백 줄 오케스트레이션 코드를 지우고, 폴더 구조 자체를 에이전트 아키텍처로 만들다" — 해석 가능한 컨텍스트 방법론 <code>icm-architect</code></span>
            </h2>

            <div class="article-subheadline">
              번호 매긴 디렉토리와 <code>AGENTS.md</code>·<code>CONTEXT.md</code>·마크다운 파일만으로 멀티에이전트 프레임워크를 대체하고, '워크 테스트'로 에이전트의 컨텍스트 부패를 원천 차단하는 오픈 <code>SKILL.md</code> 설계자
            </div>
            <p class="article-snippet">
              에이전트 워크플로우가 길어질수록 개발자들은 LangChain·CrewAI·AutoGen 같은 무거운 오케스트레이션 코드 위에 상태 머신과 메시지 버스를 덧대느라 진을 뺍니다. 오늘 하루에만 별 <strong>2,810개</strong>가 쏟아지며 GitHub 전체 트렌딩 1위를 휩쓴 <strong><code>RinDig/icm-architect</code></strong>(총 ★7,204 · MIT)는 <em>"해석 가능한 컨텍스트 방법론(ICM, arXiv:2603.16021)"</em>에 따라 <strong>번호 매긴 폴더가 실행 순서를, 계층 구조가 컨텍스트 스코프를, 평문 마크다운이 상태를 담는 순수 파일시스템 아키텍처</strong>를 즉석에서 설계·마이그레이션해 줍니다.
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
              <i data-lucide="flame"></i> 1. 리드: 블랙박스 오케스트레이션 코드의 역설과 1970년대 유닉스로의 회귀
            </h3>
            <p>
              2026년 에이전트 엔지니어들이 가장 자주 마주하는 악몽은 모델의 지능 부족이 아니라 <strong>'오케스트레이션 스파게티'</strong>다. 5단계짜리 리서치-초안-검증 파이프라인 하나를 돌리겠다고 수천 줄의 파이썬 상태 그래프와 에이전트 간 메시지 패싱 코드를 짜고 나면, 정작 중간 3단계에서 에이전트가 왜 엉뚱한 결론을 냈는지 디버깅하려면 또 다른 관측(Observability) 대시보드를 띄워야 한다. 인간은 폴더를 열어보고 싶을 뿐인데, 상태는 메모리와 데이터베이스 내부에 갇혀 있다.
            </p>
            <p>
              오늘 GitHub 트렌딩 전체 1위를 압도적 격차(★2,810)로 석권한 <strong><code>RinDig/icm-architect</code></strong>는 정반대의 도발을 던진다. Jake Van Clief와 David McDermott의 논문 <em>「Interpretable Context Methodology: Folder Structure as Agentic Architecture」(arXiv:2603.16021)</em>을 오픈 <code>Agent Skills</code> 규격으로 구현한 이 스킬은, <strong>"프레임워크 코드를 지우고 운영체제의 폴더 구조를 아키텍처로 쓰라"</strong>고 선언한다. Codex, Gemini CLI, Hermes Agent, Claude Code, Cursor 어디서든 <code>~/.agents/skills/icm-architect</code>에 폴더를 넣고 <em>"이 작업을 ICM으로 설계해 줘"</em>라고 말하면, 에이전트 스스로 워크플로우를 3대 원소(시퀀스·선반·카탈로그)로 쪼개 검증 가능한 폴더 트리로 빚어낸다.
            </p>

            <div class="editorial-quote">
              <p>
                "ICM(Interpretable Context Methodology)은 오케스트레이션 코드를 구조(Structure)로 대체한다. <strong>번호가 매겨진 폴더가 순서를 나르고, 계층이 컨텍스트 범위를 가두며, 평문 마크다운 파일이 상태를 보유한다.</strong> 기억력이 전혀 없는 단일 에이전트라도 그 순간에 딱 맞는 파일만 읽어 멀티에이전트 프레임워크의 일을 해내고, 사람은 어느 폴더든 열어 현재 시스템 상태를 한눈에 본다."
              </p>
              <small>— RinDig / icm-architect README &amp; arXiv:2603.16021 (MIT License)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 2026년 말 개발자들은 다시 '파일시스템=컨텍스트'에 열광하는가
            </h3>
            <p>
              초기 에이전트 붐이 "컨텍스트 창이 100만 토큰이니까 모든 문서를 한꺼번에 밀어 넣자"는 방향이었다면, 실전 엔지니어링의 결론은 정반대였다. 거대한 프롬프트 속에 1단계 규칙과 4단계 예시와 잡다한 과거 로그가 뒤섞이면 LLM의 주의력(Attention)이 분산되는 <strong>컨텍스트 부패(Context Rot)</strong>가 발생한다.
            </p>
            <p>
              <code>icm-architect</code>가 내놓은 해법은 놀라울 정도로 유닉스 철학("한 단계가 한 가지 일만 한다", "모든 입출력은 편집 가능한 평문 텍스트")과 닮아 있다. 단계별 컨텍스트를 2,000~8,000토큰 수준으로 날카롭게 격리(Layered Context Loading)하고, 각 단계의 산출물을 다음 단계 폴더의 입력 파일로 남기면, 인간은 언제든 중간 파일을 열어 직접 한 줄 고친 뒤 다음 단계를 재개할 수 있다. 특정 벤더 SDK나 파이썬 런타임에 100% 무관한 순수 폴더·마크다운 규격이기에 <strong>모델이 바뀌고 하네스가 교체돼도 에이전트 시스템 전체가 Git 저장소 안에 영구히 살아남는다.</strong>
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 3대 원소(Sequence·Shelf·Catalog)와 무결성 '워크 테스트'
            </h3>
            <p>
              <code>icm-architect</code>는 단순한 디렉토리 템플릿 생성기가 아니라, 신규 설계(<strong>Build</strong>)와 기존 난장판 폴더 재구조화(<strong>Restructure</strong>) 두 모드를 갖춘 5계층 컨텍스트 엔지니어링 엔진이다:
            </p>
            <ul>
              <li><strong>3대 기본 원소와 5대 레시피:</strong> 모든 워크스페이스는 ① <strong>시퀀스(Sequence)</strong>(번호가 매겨져 앞 단계 출력이 다음 단계 입력이 되는 흐름), ② <strong>선반(Shelf)</strong>(동일한 스키마의 파일들이 놓이는 보관함), ③ <strong>카탈로그(Catalog)</strong>(하위 경로를 가리키는 경량 인덱스) 3가지 원소로 조립된다. 이를 조합해 <em>Pipeline, Record library, Knowledge bundle(출처 대비 인용 전수 검증 포함), Context map, System map</em> 5가지 중첩 가능한 형태를 찍어낸다.</li>
              <li><strong>기존 폴더 감사 &amp; 5종 파일 분류(Restructure):</strong> 이미 뒤엉킨 저장소나 옵시디언 볼트를 넘기면 모든 파일을 <code>catalog / contract / factory / product / dead</code> 5가지로 분류하고 상호 참조 링크를 추적해 이주 맵(Migration Map)을 승인받은 뒤 안전하게 재배치한다.</li>
              <li><strong>매 단계 게이트 체크 &amp; 워크 테스트(Walk Test):</strong> 모든 단계 끝에는 사람·스크립트·경량 모델 중 하나가 수행하는 <code>check</code> 게이트가 놓여 잘못된 추론이 다음 단계로 증폭되는 것을 막는다. 또한 내장된 무의존 Python 3 스크립트(<code>scripts/links.py</code>, <code>quotes.py</code>, <code>index.py</code>, <code>viz.py</code>)가 <code>_tools/</code>로 복사되어 깨진 경로와 출처 없는 인용을 검증하고, <strong>"메모리가 0인 새 에이전트가 파일만 읽고 방향을 잡아 작업을 수행하고 상태를 보고할 수 있는가"</strong>라는 <em>Walk Test</em>를 통과해야 빌드가 완료된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">ICM (Interpretable Context Methodology) 5계층 파일시스템 아키텍처</span>
                <span class="schematic-badge">3 Primitives · 5 Forms · Walk Test Validated</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Entry &amp; Context Routing</div>
                  <div class="schematic-desc">
                    루트 <code>AGENTS.md</code>(Layer 0 진입점)<br>
                    <code>CONTEXT.md</code> 카탈로그가 하위 단계 라우팅<br>
                    벤더 종속 코드·SDK <strong>완전 제로화</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Sequence &amp; Shelf Isolation</div>
                  <div class="schematic-desc">
                    <code>01_</code> → <code>02_</code> → <code>03_</code> 번호 폴더로 순서 고정<br>
                    단계별 <code>stage-CONTEXT.md</code> + 레퍼런스 격리<br>
                    매 단계 말미 <strong>Human/Script Check 게이트</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. _tools/ &amp; Walk Test</div>
                  <div class="schematic-desc">
                    <code>links.py</code>·<code>quotes.py</code>·<code>viz.py</code> 무결성 검증<br>
                    무기억 에이전트 <strong>Walk Test</strong> 통과 보장<br>
                    Git 이력만으로 전체 에이전트 상태 감사
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 실화면 — RinDig/icm-architect 스킬 아키텍처 및 템플릿·검증 스크립트 구성</span>
              </div>
              <img src="../assets/images/demo_icm_architect.png" alt="RinDig/icm-architect GitHub Repository and Skill Architecture" class="showcase-img">
              <p class="showcase-caption">
                ▲ RinDig/icm-architect 저장소 실화면. 단일 SKILL.md 라우터를 중심으로 references/(core·forms·system-map·bundle-from-sources), 14종의 템플릿(CONTEXT.md·claim.md·stage-CONTEXT.md 등), 그리고 표준 라이브러리 기반 검증·시각화 도구(index.py·links.py·quotes.py·viz.py)가 에이전트 하네스 구분 없이 즉시 동작하도록 패키지화되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 아키텍처 분기점: 프레임워크 락인(Lock-in)의 종말과 오픈 스킬 표준
            </h3>
            <p>
              <code>icm-architect</code>의 부상은 상용 에이전트 오케스트레이션 플랫폼들에게 불편한 질문을 던진다:
            </p>
            <ul>
              <li><strong>SDK에서 프로토콜과 디렉토리 규격으로의 권력 이동:</strong> 그동안 벤더들은 자체 에이전트 SDK와 독자 메모리 DB에 개발자의 워크플로우를 묶어두려 했지만, <code>agentskills.io</code> 표준과 <code>AGENTS.md</code>가 정착하면서 똑똑한 워크플로우의 본체는 코드가 아니라 <strong>재사용 가능한 마크다운 지식 자산</strong>이 되었다. 모델이 Anthropic에서 OpenAI나 로컬 Qwen4로 바뀌어도 폴더 트리만 넘기면 그대로 돌아간다는 점은 기업 아키텍트들에게 가장 강력한 탈(脫)종속 보험이다.</li>
              <li><strong>적용 한계와 명확한 경계:</strong> 물론 ICM이 만능은 아니다. 논문과 지침이 스스로 선을 긋듯, 수백 개의 병렬 웹소켓 이벤트를 0.1초 단위로 주고받는 실시간 멀티에이전트 협업이나 비선형 분기 루프는 여전히 코드 기반 런타임의 영역이다. 반면 인간이 중간 산출물을 감사·수정해야 하는 리서치, 문서화, 코드 감사, 파이프라인 자동화에서는 무거운 프레임워크를 압도하는 투명성을 제공한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 가장 견고한 에이전트 아키텍처는 메모장이 아니라 파일 탐색기에 있다
            </h3>
            <p>
              우리는 오랫동안 AI 에이전트를 조율하려면 복잡한 추상화 계층과 그래프 엔진이 필수라고 믿어왔다.
            </p>
            <p>
              <code>RinDig/icm-architect</code>가 던진 해답은 50년 전 유닉스가 증명했던 진실의 2026년판 복권이다. <strong>좋은 폴더 이름과 명확한 경계, 그리고 사람이 읽을 수 있는 평문 파일</strong>—그것만으로도 단일 에이전트는 가장 정교한 팀처럼 일한다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Interpretable+Context+Methodology+icm-architect" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://arxiv.org/abs/2603.16021" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="file-text"></i> arXiv:2603.16021 원문 논문
              </a>
              <a href="https://github.com/RinDig/icm-architect" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
