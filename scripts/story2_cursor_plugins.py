# -*- coding: utf-8 -*-
# Story 2: cursor/plugins (IDE & Coding Agent Plugin Standard War)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] cursor/plugins                                    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_cursor_plugins.jpg" alt="Cursor Plugins Agentic Ecosystem Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="puzzle" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★780 (총 ★25,292 · 포크 2,936) · TypeScript</span>
              <span class="platform-tag">Agent Plugin Spec</span>
              <span class="platform-tag">cursor / plugins</span>
            </div>

            <h2>IDE 확장의 시대가 끝나고 '에이전트 플러그인 표준 전쟁'이 시작됐다 : <code>cursor/plugins</code></h2>

            <div class="article-subheadline">
              <code>.cursor-plugin/plugin.json</code> 매니페스트로 재편되는 워크플로우 마켓플레이스 — <code>thermos</code>·<code>orchestrate</code>·<code>pr-review-canvas</code>부터 SaaS 연동까지, <code>openai/plugins</code>와의 정면 격돌
            </div>
            <p class="article-snippet">
              단순한 코드 자동완성 확장(Extension) 시장은 끝났습니다. 오늘 GitHub 트렌딩 최상위권을 휩쓴 <strong><code>cursor/plugins</code></strong>(오늘 <strong>+780스타</strong>, 총 <strong>25,292스타</strong>)는 코드 리뷰 캔버스(<code>pr-review-canvas</code>), 병렬 클라우드 에이전트 오케스트레이션(<code>orchestrate</code>), 초고강도 보안·품질 감사(<code>thermos</code>), 그리고 Gmail·Salesforce·Figma·GitHub 같은 서드파티 SaaS 통합을 단일 <code>.cursor-plugin/plugin.json</code> 규격으로 묶어냈습니다. 같은 날 <strong><code>openai/plugins</code></strong>(+232스타)와 <strong><code>openai/skills</code></strong>(+509스타)까지 동반 급등하며 코딩 에이전트 진영의 '차세대 앱스토어 패권 전쟁'이 본격화됐습니다.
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
              <i data-lucide="flame"></i> 1. 리드: VS Code 마켓플레이스가 '인간'을 위한 것이라면, 새 마켓은 '에이전트'를 위한 것이다
            </h3>
            <p>
              지난 10년간 개발자 도구 생태계를 지배한 것은 VS Code 확장(<code>.vsix</code>)이었다. 구문 강조, 린터, 버튼 몇 개를 에디터 사이드바에 얹는 방식이었다. 하지만 개발의 주체가 인간 손가락에서 자율 코딩 에이전트로 넘어가면서 기존 에디터 플러그인 모델은 한계에 부딪혔다. 에이전트에게는 버튼 아이콘이 아니라 <strong>구조화된 스킬 지침, MCP 서버 연결, 훅(Hooks), 서브에이전트 위임 규칙, 그리고 캔버스 UI 렌더링 능력</strong>이 한 패키지로 필요했다.
            </p>
            <p>
              오늘 무려 <strong>+780스타</strong>를 추가하며 2만 5천 스타 고지를 넘긴 <strong><code>cursor/plugins</code></strong>는 바로 그 전환점의 산물이다. 저장소 커밋 로그를 열어보면 불과 몇 시간 전까지도 <code>moneycoach</code>(#1546), <code>shiftbrook</code>(#1545) 등 서드파티 SaaS·핀테크·개발 도구 플러그인 PR이 시간 단위로 쏟아져 들어오고 있다. 동시에 맞은편에서는 <code>openai/plugins</code>가 <code>.codex-plugin/plugin.json</code> 규격으로 Figma·Notion·SwiftUI·Daybreak 보안 플러그인을 밀어 올리며 정면 승부에 나섰다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>에이전트 시대의 플러그인은 에디터 UI 위젯이 아니다.</strong> 하나의 매니페스트 안에 스킬·MCP·서브에이전트 오케스트레이션·리뷰 캔버스를 담아, <strong>팀 전체의 엔지니어링 감각을 설치 가능한 소프트웨어로 패키징하는 규격이다.</strong>"
              </p>
              <small>— 에이전트 플러그인 생태계 아키텍처 분석</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 개발자들은 단순 프롬프트 복붙 대신 '공식 플러그인 매니페스트'로 몰리는가
            </h3>
            <p>
              2025년 말부터 유행했던 <code>SKILL.md</code> 파일 복사 방식은 개인 실험에서는 빛났지만, 50명·500명 규모의 팀과 SaaS 통합으로 가면 금세 관리 불능 상태에 빠졌다. 인증 스코프는 어디에 저장하는지, 여러 클라우드 에이전트를 병렬로 쪼개는 워크플로우는 어떻게 검증하는지, PR 디프를 줄글 대신 시각화 캔버스로 띄우려면 무엇이 필요한지 표준이 없었기 때문이다.
            </p>
            <p>
              <code>cursor/plugins</code>는 루트 디렉터리마다 독립적인 <code>.cursor-plugin/plugin.json</code>을 두어 이 파편화를 한 번에 정리했다. Cursor 내부 엔지니어들이 직접 깎아 올린 <code>thermos</code>(병렬 서브에이전트 기반 심층 보안·정확성 감사), <code>orchestrate</code>(플래너·워커·검증자 구조로 대형 작업을 병렬 클라우드 에이전트에 팬아웃), <code>continual-learning</code>(대화 기록에서 고신호 규칙만 추출해 <code>AGENTS.md</code>를 점진 갱신) 같은 내부 무기들이 전 세계 개발자의 IDE로 그대로 복제되고 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>plugin.json</code> 한 장이 연결하는 4계층 에이전트 런타임
            </h3>
            <p>
              <code>cursor/plugins</code>와 오늘 동반 급등한 <code>openai/plugins</code>의 구조를 뜯어보면, 에이전트 플러그인 표준이 놀랍도록 비슷한 4계층 아키텍처로 수렴하고 있음을 알 수 있다:
            </p>
            <ul>
              <li><strong>1) 매니페스트 &amp; 마켓플레이스 레지스트리:</strong> 각 디렉터리가 독립 패키지처럼 작동하며 <code>.cursor-plugin/plugin.json</code>(Codex는 <code>.codex-plugin/plugin.json</code>)에 메타데이터·권한·카테고리를 선언한다. <code>create-plugin</code> 스캐폴더가 규격 검증까지 자동화한다.</li>
              <li><strong>2) 캔버스 &amp; 휴먼-인-더-루프 인터페이스:</strong> <code>pr-review-canvas</code>는 수많은 변경 파일을 중요도 순으로 묶어 탐색 가능한 리뷰 캔버스로 그려주고, <code>docs-canvas</code>는 방대한 문서를 에이전트와 사람이 함께 보는 인터랙티브 보드로 바꾼다.</li>
              <li><strong>3) 메타-에이전트 워크플로우 &amp; 모델 라우팅:</strong> <code>advisor</code> 플러그인은 작업이 막히거나 중대 결정을 내리기 직전 더 강력한 상위 추론 모델을 호출하도록 지시하고, <code>ralph-loop</code>는 자기참조 반복 루프를 강제하며, <code>pstack</code>·<code>dyl-stack</code>은 근본 원인 중심의 엔지니어링 규율을 주입한다.</li>
              <li><strong>4) 서드파티 MCP &amp; 엔터프라이즈 SaaS 브리지:</strong> <code>third_party/</code> 아래에는 Gmail, Google Workspace 전종, Gong, Salesforce, HubSpot, Intercom, Ashby, Zoom, GitHub, Playwright가 줄지어 입점해 IDE가 곧 전사 업무 자동화 허브로 변모한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">cursor/plugins 에이전트 플러그인 표준 및 4계층 런타임 구조</span>
                <span class="schematic-badge">.cursor-plugin/plugin.json · MCP · Canvas · Subagents</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Declarative Manifest</div>
                  <div class="schematic-desc">
                    <strong><code>.cursor-plugin/plugin.json</code></strong><br>
                    독립 패키지 디렉터리 구조<br>
                    <code>create-plugin</code> 자동 스캐폴딩·검증
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Engineering Workflows</div>
                  <div class="schematic-desc">
                    <strong><code>thermos</code> · <code>orchestrate</code> · <code>advisor</code></strong><br>
                    병렬 클라우드 에이전트 팬아웃<br>
                    <code>AGENTS.md</code> 지속 학습 · <code>ralph-loop</code>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Visual Canvas &amp; SaaS MCP</div>
                  <div class="schematic-desc">
                    <strong><code>pr-review-canvas</code> · <code>docs-canvas</code></strong><br>
                    GitHub · Figma · Salesforce · HubSpot<br>
                    TypeScript <code>cursor-sdk</code> &amp; Origin API
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="blocks" class="showcase-icon"></i>
                <span class="showcase-title">공식 플러그인 카탈로그 — cursor/plugins GitHub 저장소</span>
              </div>
              <img src="../assets/images/demo_cursor_plugins.png" alt="Cursor Plugins Official Repository Catalog" class="showcase-img">
              <p class="showcase-caption">
                ▲ cursor/plugins 공식 저장소의 플러그인 마켓플레이스 목록. Cursor 공식 개발자 도구(thermos, orchestrate, pr-review-canvas, cursor-sdk)와 서드파티 SaaS 통합 디렉터리가 단일 매니페스트 규격 아래 집결해 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: <code>.cursor-plugin</code> vs <code>.codex-plugin</code>, 또 한 번의 포맷 전쟁
            </h3>
            <p>
              오늘 트렌딩 차트에서 <code>cursor/plugins</code>(★25,292), <code>openai/plugins</code>(★9,147), <code>openai/skills</code>(★30,212), <code>anthropics/claude-plugins-official</code>(★76)가 나란히 순위권에 오른 장면은 결코 우연이 아니다. AI 코딩 시장은 이제 모델 지능 경쟁을 넘어 <strong>"서드파티 SaaS와 사내 개발 도구가 어느 플랫폼의 플러그인 규격을 1순위로 지원하는가"</strong>라는 생태계 록인(Ecosystem Lock-in) 전쟁에 돌입했다.
            </p>
            <ul>
              <li><strong>양다리 전략과 표준화 압력:</strong> Figma, Notion, Playwright, MoneyCoach 같은 서드파티 개발사 입장에서는 <code>.cursor-plugin/</code>, <code>.codex-plugin/</code>, <code>.claude-plugin/</code>을 따로 관리하는 비용이 커질 수밖에 없다. 결국 MCP(Model Context Protocol)와 <code>SKILL.md</code>가 호환 표준이 됐듯, 플러그인 매니페스트 역시 오픈 표준 수렴 압력을 받을 가능성이 크다.</li>
              <li><strong>공급망 보안(Supply Chain)의 새 뇌관:</strong> 플러그인 하나가 IDE 터미널, 비밀키, GitHub PR, 사내 Salesforce DB를 동시에 쥐게 되면서, <code>cli-for-agent</code>와 <code>agent-compatibility</code> 같은 안전성·권한 감사 도구의 중요성이 폭증하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 시니어 엔지니어의 노하우는 구두 전수가 아니라 PR로 병합된다
            </h3>
            <p>
              과거 뛰어난 팀의 엔지니어링 문화는 위키 문서나 구두 코드 리뷰로만 흐릿하게 전수됐다. 하지만 <code>cursor/plugins</code> 속 <code>dyl-stack</code>이나 <code>thermos</code>를 보면, 특정 시니어 개발자가 문제를 파고드는 사고 순서와 검증 루틴 자체가 이제 코드화되어 누구나 설치할 수 있는 플러그인이 됐다.
            </p>
            <p>
              오늘 당신의 팀이 구축하는 에이전트 플러그인 디렉터리는 단순한 편의 스크립트가 아니라, 내일의 AI 개발자들이 출근하자마자 장착할 <strong>회사의 실행 가능한 집단지성</strong>이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Cursor+plugins+marketplace+agent+workflows" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/cursor/plugins" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
