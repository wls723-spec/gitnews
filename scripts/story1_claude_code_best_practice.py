# -*- coding: utf-8 -*-
# Story 1: shanraisshan/claude-code-best-practice (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] shanraisshan/claude-code-best-practice : COVER    -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_claude_code_best_practice.jpg" alt="From Vibe Coding to Agentic Engineering Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★899 (총 ★71,211 · 포크 7,018) · MIT</span>
              <span class="platform-tag">Agentic Engineering</span>
              <span class="platform-tag">shanraisshan / claude-code-best-practice</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"감으로 치는 '바이브 코딩'의 시대는 끝났다" : 7만 개발자가 선택한 <code>Agentic Engineering</code> 실전 아키텍처 대백과</span>
            </h2>

            <div class="article-subheadline">
              <code>CLAUDE.md</code>·서브에이전트·훅(Hooks)·<code>Advisor</code>·<code>Ralph Wiggum Loop</code>·교차 모델 검증까지 — 단일 프롬프트 요행을 소프트웨어 공학 규율로 끌어올린 <code>claude-code-best-practice</code>
            </div>
            <p class="article-snippet">
              채팅창에 "이거 멋지게 짜줘" 한 줄을 던지고 기도하던 '바이브 코딩'의 허니문이 끝났습니다. 오늘 GitHub 트렌딩 1위(<strong>+899스타</strong>, 누적 <strong>71,211스타</strong>)에 오른 <strong><code>shanraisshan/claude-code-best-practice</code></strong>는 <code>Subagents</code>, <code>Commands</code>, <code>Skills</code>, 결정론적 <code>Hooks</code>, 자동 메모리, 자기진화 <code>Ralph Wiggum Loop</code>, 그리고 Codex/Gemini와의 교차 모델 검증(Cross-Model)까지 프로덕션 에이전틱 엔지니어링의 표준 교범을 집대성했습니다. 같은 날 <strong><code>wshobson/agents</code></strong>(+203스타)와 <strong><code>anthropics/knowledge-work-plugins</code></strong>(+181스타)까지 동반 급등하며 "AI에게 무엇을 시킬까"에서 "에이전트 조직을 어떻게 설계할까"로의 세대교체가 공식화됐습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 새벽 3시, '바이브 코딩'이 남긴 스파게티 청구서 앞에서
            </h3>
            <p>
              2025년 개발자 생태계를 휩쓴 유행어 '바이브 코딩(Vibe Coding)'은 누구나 말 몇 마디로 앱을 뚝딱 만들어내는 환상을 심어주었다. 하지만 6개월이 지난 2026년 말, 프로덕션 코드베이스를 운영하는 엔지니어들의 책상 위에 쌓인 것은 환상이 아니라 <strong>컨텍스트 붕괴와 디버깅 불가능한 스파게티 코드 청구서</strong>였다. 모델의 지능은 이미 충분히 높아졌지만, 기억 장치(Memory)도, 작업 경계(Subagents)도, 강제 검증 게이트(Hooks)도 없는 단일 대화창에 10만 줄짜리 저장소를 던져 넣으면 에이전트는 금세 길을 잃고 엉뚱한 파일을 부순다.
            </p>
            <p>
              바로 그 지점에서 누적 스타 <strong>71,211개</strong>·포크 <strong>7,018개</strong>라는 경이로운 숫자로 오늘 GitHub 일간 트렌딩 정상에 선 저장소가 <strong><code>shanraisshan/claude-code-best-practice</code></strong>다. 부제부터가 단호하다. <em>"from vibe coding to agentic engineering — practice makes claude perfect."</em> 2026년 12월 16일 오전까지 매일 실시간 업데이트되는 이 저장소는 막연한 프롬프트 요령집이 아니라, 실제로 동작하는 <code>.claude/</code> 설정, 오케스트레이션 워크플로우, Boris Cherny(Claude Code 창시자)와 Andrej Karpathy·Peter Steinberger의 실전 패턴을 해부한 <strong>에이전틱 엔지니어링의 살아 있는 정전(Canon)</strong>이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>바이브 코딩이 모델의 운에 기대는 도박이라면, 에이전틱 엔지니어링은 컨텍스트·도구·검증 루프를 설계하는 시스템 공학이다.</strong> 프롬프트를 길게 쓰는 대신 <code>CLAUDE.md</code>를 깎고, 결정론적 <code>Hooks</code>로 실수를 원천 봉쇄하며, 서로 다른 모델에게 코드를 교차 감사시켜야 비로소 팀의 생산성이 10배 뛴다."
              </p>
              <small>— 에이전틱 엔지니어링 전환기 핵심 설계 원칙 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 오늘 개발자들은 다시 '베스트 프랙티스 저장소'로 몰려드는가
            </h3>
            <p>
              지금 이 저장소의 폭발은 어제와 오늘 GitHub 트렌딩을 동시에 달군 거대한 흐름과 정확히 맞물려 있다. <code>wshobson/agents</code>(오늘 <strong>+203스타</strong>, 총 <strong>43,839스타</strong>)가 185개 스킬과 다중 하네스 플러그인을 공급하고, <code>anthropics/knowledge-work-plugins</code>(오늘 <strong>+181스타</strong>, 총 <strong>38,310스타</strong>)가 지식 노동자 워크플로우를 확장하는 와중에, 정작 현장 엔지니어들이 겪는 가장 큰 갈증은 <strong>"수백 개 기능 중 내 프로젝트에 어떤 조합을 어떻게 꽂아야 하는가"</strong>였다.
            </p>
            <p>
              <code>claude-code-best-practice</code>는 Anthropic의 최신 스펙인 <code>Ultrareview</code>, <code>Advisor</code>(고난도 의사결정 시 상위 모델 자문 호출), <code>Dynamic Workflows(ultracode)</code>, <code>Agent Teams</code>, <code>No Flicker Mode</code>부터 커뮤니티 7대 개발 방법론(<code>agent-skills</code>·<code>OpenSpec</code>·<code>get-shit-done</code>·<code>BMAD-METHOD</code>·<code>oh-my-claudecode</code>·<code>Compound Engineering</code>·<code>HumanLayer</code>)의 파이프라인 단계까지 한눈에 비교·검증할 수 있는 지도를 제공한다. 게다가 모든 개념마다 이론 문서(<code>best-practice/</code>)와 바로 복제 가능한 실구현 예제(<code>implementation/</code>)를 짝지어 놓아, 읽고 끝나는 블로그 글이 아니라 곧바로 레포에 적용할 수 있는 공학 청사진으로 기능한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: '대화창'을 '자율 소프트웨어 공장'으로 바꾸는 4대 기둥
            </h3>
            <p>
              이 저장소가 제시하는 에이전틱 엔지니어링 아키텍처는 거대 단일 프롬프트 대신 <strong>4계층의 분리·격리·교차검증 메커니즘</strong>으로 작동한다:
            </p>
            <ul>
              <li><strong>1) 점진적 컨텍스트 &amp; 계층형 메모리(<code>CLAUDE.md</code> + Auto Memory):</strong> 프로젝트 루트의 <code>CLAUDE.md</code>와 <code>.claude/rules/</code>, 그리고 에이전트가 스스로 작업 교훈을 축적하는 Auto Memory를 분리한다. 전체 코드를 한꺼번에 주입해 컨텍스트 창을 오염시키는 대신, 필요 시점에만 스킬(<code>SKILL.md</code>)과 서브에이전트(<code>.claude/agents/</code>)로 컨텍스트를 격리한다.</li>
              <li><strong>2) 확률적 추론과 결정론적 통제의 결합(<code>Hooks</code> &amp; <code>Settings</code>):</strong> LLM에게 "커밋 전에 꼭 린트를 돌려줘"라고 부탁하면 언젠가 잊는다. 대신 <code>PreToolUse</code>·<code>PostToolUse</code> 훅에 포매팅·테스트·보안 가드를 걸어 <strong>에이전트가 규칙을 어길 수 없는 물리적 실행 레일</strong>을 깐다.</li>
              <li><strong>3) <code>Advisor</code> + <code>Ralph Wiggum Loop</code> 자기 진화 루프:</strong> 평소 실행은 빠르고 저렴한 모델로 돌리되 아키텍처 분기점에서만 상위 추론 모델에 자문하는 <code>advisorModel</code> 전략을 쓰고, 실패한 테스트나 리뷰 피드백을 바탕으로 통과할 때까지 스스로 루프를 도는 <code>ralph-wiggum</code> 패턴으로 완결성을 보장한다.</li>
              <li><strong>4) 교차 모델 적대적 검증(Cross-Model Adversarial Review):</strong> 같은 모델이 짠 코드를 같은 모델이 검사하면 동일한 맹점에 빠진다. Plan은 Claude로 세우고 QA·적대적 리뷰는 OpenAI Codex 플러그인(<code>/codex:adversarial-review</code>)이나 <code>pal-mcp-server</code>·<code>CLIProxyAPI</code>를 통해 Gemini/GPT에게 넘기는 <strong>이종 모델 교차 감사</strong>가 표준으로 정착했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">claude-code-best-practice 에이전틱 엔지니어링 4계층 참조 아키텍처</span>
                <span class="schematic-badge">CLAUDE.md · Subagents · Deterministic Hooks · Cross-Model QA</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Memory &amp; Isolation</div>
                  <div class="schematic-desc">
                    <strong><code>CLAUDE.md</code> · <code>Skills</code> · <code>Subagents</code></strong><br>
                    모노레포 계층 규칙 &amp; Auto Memory<br>
                    서브에이전트별 독립 컨텍스트 격리
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Deterministic Guardrails</div>
                  <div class="schematic-desc">
                    <strong><code>Hooks</code> · <code>Sandbox</code> · <code>Advisor</code></strong><br>
                    툴 호출 전후 자동 검증·포매팅 훅<br>
                    중대 결정 시 상위 추론 모델 자문
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Self-Loop &amp; Cross-QA</div>
                  <div class="schematic-desc">
                    <strong><code>Ralph Loop</code> · <code>Agent Teams</code></strong><br>
                    Codex <code>/codex:adversarial-review</code><br>
                    이종 모델 교차 감사 후 <code>/ship</code>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="book-open" class="showcase-icon"></i>
                <span class="showcase-title">공식 아키텍처 매트릭스 — shanraisshan/claude-code-best-practice GitHub 저장소</span>
              </div>
              <img src="../assets/images/demo_claude_code_best_practice.png" alt="Claude Code Best Practice Official Concepts and Implementation Matrix" class="showcase-img">
              <p class="showcase-caption">
                ▲ shanraisshan/claude-code-best-practice 공식 저장소의 핵심 개념·구현 매트릭스 화면. Subagents, Commands, Skills, Orchestration Workflows, Hooks, MCP Servers, Advisor, Ralph Loop까지 각 요소의 표준 지침과 실제 구현 파일을 일목요연하게 연결해 제공한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 모델 성능 평준화 시대, 진짜 해자는 '하네스와 팀 규율'로 이동했다
            </h3>
            <p>
              불과 1년 전만 해도 엔지니어들은 "어떤 단일 모델이 코딩 벤치마크에서 2점 더 높은가"를 두고 갈아탔다. 하지만 <code>Claude</code>, <code>GPT Astra</code>, <code>Gemini</code>, <code>DeepSeek</code>이 모두 최상위권 코딩 역량을 갖춘 지금, 단일 모델의 IQ 차이는 빠르게 상쇄되고 있다. 대신 실무 생산성과 코드 품질의 80%를 가르는 것은 <strong>모델을 감싸고 있는 에이전트 하네스(Harness), 팀의 도메인 스킬, 그리고 교차 모델 리뷰 파이프라인</strong>이다.
            </p>
            <ul>
              <li><strong>벤더 종속을 깨는 멀티 모델 라우팅의 일상화:</strong> <code>musistudio/claude-code-router</code>(3.4만★), <code>router-for-me/CLIProxyAPI</code>(3.2만★), <code>openai/codex-plugin-cc</code>(1.8만★)가 한 저장소 안에 공존한다는 사실 자체가 시사하는 바가 크다. 특정 AI 기업이 구독료나 요율을 올려도, 정형화된 <code>SKILL.md</code>와 <code>Hooks</code>·<code>MCP</code> 자산을 가진 팀은 하부 모델 엔진만 갈아 끼우며 독립성을 지킬 수 있다.</li>
              <li><strong>'AI 슬롭(Slop)' 방어선으로서의 엔지니어링 규율:</strong> 어제 Go 공식 블로그가 AI 생성 저품질 PR 폭주에 경고를 울렸듯, 누구나 코드를 1초 만에 찍어낼 수 있는 시대일수록 '적게 짜고 확실히 검증하는 규율'이 귀해진다. 이 저장소가 7만 스타를 넘긴 이유는 더 많은 코드를 생성하기 위해서가 아니라, <strong>에이전트가 짠 코드에 엔지니어의 통제권을 되찾아주기 때문</strong>이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 프롬프트를 잘 쓰는 개발자는 사라지고, '에이전트 시스템을 설계하는 아키텍트'만 남는다
            </h3>
            <p>
              채팅창에 마법의 주문처럼 긴 프롬프트를 복사해 넣던 시대는 이미 과거형이 되어가고 있다. 7만 1천여 명의 개발자가 <code>claude-code-best-practice</code>를 북마크하고 포크하는 이유는 단 하나다. 이제 코딩의 승부는 모델에게 말을 예쁘게 거는 재주가 아니라, <strong>기억·권한·훅·테스트·교차 리뷰로 구성된 신뢰 가능한 엔지니어링 파이프라인을 구축하는 능력</strong>에서 갈리기 때문이다.
            </p>
            <p>
              당신의 팀 저장소 안에는 오늘 에이전트가 안전하게 일하고 스스로 검증할 수 있는 레일이 깔려 있는가?
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=claude-code-best-practice+agentic+engineering+subagents+hooks" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/shanraisshan/claude-code-best-practice" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
