# -*- coding: utf-8 -*-
# Story 3: elementalsouls/Claude-BugHunter (GitHub Daily #1)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] elementalsouls/Claude-BugHunter : AI Red Team OS  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_claude_bughunter.jpg" alt="Claude-BugHunter Autonomous Bug Hunting and Red Team Skill Bundle Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · GITHUB TRENDING #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 전체 트렌딩 1위 (+10,723★) · ★31,651 · 85개 스킬·681건 실제 바운티 패턴 탑재</span>
              <span class="platform-tag">GitHub Trending #1</span>
              <span class="platform-tag">elementalsouls / Claude-BugHunter</span>
            </div>

            <h2 class="article-headline">
              "코딩 에이전트가 단숨에 시니어 버그 헌터로 변신한다" — 하루 만에 +10,723스타를 쓸어 담은 85개 공격 스킬 번들 <code>Claude-BugHunter</code>
            </h2>

            <div class="article-subheadline">
              공개된 HackerOne 리포트 681건과 24대 취약점 클래스, M365·Okta·vCenter 엔터프라이즈 침투 체인, 7단계 오탐 검증 게이트, Burp·HackerOne MCP를 단일 플러그인으로 묶어 Claude Code를 자율 레드팀 오퍼레이터로 바꾸는 MIT 오픈소스 <code>elementalsouls/Claude-BugHunter</code>
            </div>
            <p class="article-snippet">
              GitHub 전체·파이썬 일간/주간 트렌딩을 동시에 휩쓸며 단숨에 <strong>+10,723스타(누적 ★31,651, 포크 3,213개)</strong>를 폭발시킨 <strong><code>elementalsouls/Claude-BugHunter</code></strong>는 단순한 보안 프롬프트 모음이 아닙니다. 85개의 자동 트리거 스킬, 16개의 슬래시 명령어(<code>/recon</code>·<code>/hunt</code>·<code>/chain</code>·<code>/validate</code>), 실제 공개 버그바운티 리포트 681건에서 정제한 58개 <code>hunt-*</code> 플레이북, 그리고 스코프 이탈과 PII 노출을 막는 Python CLI·MCP 위생 레이어까지 통합한 실전용 보안 연구 하네스입니다.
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
              <i data-lucide="flame"></i> 1. 리드: <code>/plugin install</code> 한 줄로 깨어나는 681건의 실전 취약점 기억
            </h3>
            <p>
              기존 AI 코딩 에이전트에게 "이 웹 앱의 보안 취약점을 찾아줘"라고 시키면 대부분 천편일률적인 XSS 경고나 이미 패치된 이론적 교과서 문구만 늘어놓다 끝난다. 범용 모델에게 결여된 것은 "실제 현업 버그 헌터들이 어떤 단서에서 어떤 우회 테이블을 꺼내 들고, 서로 무관해 보이는 정보 노출 두 개를 어떻게 치명적인 계정 탈취(ATO) 체인으로 엮는가"에 대한 절차적 기억이다.
            </p>
            <p>
              보안 연구자 사친 샤르마(Sachin Sharma)가 공개한 <code>Claude-BugHunter</code>는 바로 그 빈틈을 85개의 모듈식 스킬(57개 자체 제작, 20개 커뮤니티 기여, 8개 벤더 통합)과 <code>cbh</code> 파이썬 CLI, <code>recon-manifest.schema.json</code> 스키마로 메웠다. 사용자가 평범한 영어로 테스트 대상을 설명하기만 하면 주제에 맞는 스킬이 자동 로드되어 6단계 파이프라인을 따라 정찰부터 익스플로잇 검증, 보고서 작성까지 일사천리로 밀고 나간다.
            </p>

            <div class="editorial-quote">
              <p>
                "한 번 설치하면 Claude Code는 챗봇이기를 멈추고 시니어 버그 헌팅 연구원이나 레드팀 오퍼레이터처럼 행동하기 시작한다. 기법과 체인 템플릿, VRT 심각도 매핑, 플랫폼 CVE 체인, 보안 위생을 모두 숙지한 채 — 그리고 철저히 <strong>허용된 스코프(In-Scope) 내부</strong>에 머무른다."
              </p>
              <small>— Sachin Sharma, elementalsouls/Claude-BugHunter 아키텍처 문서 (2026.12 · ★31,651 · +10,723★)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 85개 스킬이 'AI 슬롭 보고서' 폭주 시대의 해답으로 떠올랐나
            </h3>
            <p>
              2025~2026년 버그바운티 플랫폼(HackerOne, Bugcrowd)과 오픈소스 메인테이너들은 AI가 쏟아내는 '환각 기반 가짜 취약점 보고서(AI Slop)' 홍수에 몸살을 앓아왔다. 근거도 재현 절차도 없는 스캐너 복붙 보고서가 심사 대역폭을 마비시켰기 때문이다.
            </p>
            <p>
              <code>Claude-BugHunter</code>가 폭발적 스타(+10,723★)를 얻은 결정적 이유는 공격 지식(58개 <code>hunt-*</code> 웹앱 스킬 + 681건의 출처 인용 패턴)만큼이나 강력한 <strong>오탐 제거 및 스코프 통제 게이트</strong>에 있다. 스코프 밖(OOS) 자산을 건드리지 못하도록 <code>cbh/scope_import.py</code>가 프로그램 스코프를 구조화해 <code>~/Targets/&lt;name&gt;/</code> 작업공간을 고정하고, 발견된 취약점은 4갈래 검증 게이트(<code>PASS · KILL · CHAIN-REQUIRED · DOWNGRADE</code>)를 통과해야만 보고서로 승격된다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 6단계 오케스트레이션 × 3계층 스킬 스택 × MCP 툴링
            </h3>
            <p>
              <code>docs/architecture.md</code>에 정의된 <code>Claude-BugHunter</code>의 아키텍처는 비선형적이지만 엄격한 상태 머신을 따른다:
            </p>
            <ul>
              <li><strong>Think (사고 &amp; 정찰 계층):</strong> <code>bb-methodology</code>·<code>redteam-mindset</code>이 5단계 비선형 헌팅 규율을 잡고, <code>osint-methodology</code>가 29개 자산 유형 그래프와 시간 예산 기반 정찰 매니페스트(<code>recon-manifest.md</code>)를 생성한다.</li>
              <li><strong>Hunt Webapps &amp; Hit the Perimeter (공격 무기고):</strong> 24개 취약점 클래스(<code>hunt-auth-bypass</code>·<code>hunt-ato</code>·<code>hunt-business-logic</code>·<code>hunt-api-misconfig</code> 등 58종)가 공개된 681건의 HackerOne 리포트(이 중 608건 개별 인용·감사 가능)에서 추출한 우회 테이블을 제공한다. 여기에 M365/Entra, Okta, vCenter, SSL-VPN 어플라이언스, SharePoint, 클라우드 IAM용 2024~2026 CVE 침투 체인 8종이 더해진다.</li>
              <li><strong>Ship It (7문항 검증 게이트 &amp; Burp/HackerOne MCP):</strong> Burp MCP로 실제 HTTP 트래픽을 검사하고, <code>/validate</code>·<code>triage-validation</code>의 7-Question Gate로 재현성과 비즈니스 임팩트를 재검증한다. 이후 <code>evidence-hygiene</code>가 민감한 PII(개인정보)를 자동 마스킹해 Bugcrowd/HackerOne VRT 규격 보고서로 출력한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Claude-BugHunter 6-Phase 자율 버그 헌팅 &amp; 검증 파이프라인</span>
                <span class="schematic-badge">85 Skills · 16 Commands · 681 Disclosed Patterns</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Scope &amp; Recon (<code>cbh</code>)</div>
                  <div class="schematic-desc">
                    <code>scope_import.py</code>로 In/Out 스코프 고정<br>
                    29종 자산 그래프 &amp; <code>recon-manifest</code> 구축<br>
                    HackerOne MCP 연동(공개 검색/중복 확인)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Hunt &amp; Chain (58+8 Skills)</div>
                  <div class="schematic-desc">
                    681건 바운티 패턴 기반 58개 <code>hunt-*</code> 스킬<br>
                    Okta·Entra·VPN·IAM 2024–2026 CVE 체이닝<br>
                    Burp MCP 트래픽 변조 및 <code>/chain</code> 공격 조합
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Validate Gate &amp; Ship</div>
                  <div class="schematic-desc">
                    7-Question Gate → <code>PASS / KILL / CHAIN / DOWNGRADE</code><br>
                    <code>evidence-hygiene</code> 자동 PII 마스킹·증거 정리<br>
                    VRT 심각도 기반 제출용 리포트·OOS 반박문 생성
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 실화면 — elementalsouls.github.io/Claude-BugHunter 아키텍처 &amp; 스킬 매트릭스</span>
              </div>
              <img src="../assets/images/demo_claude_bughunter.png" alt="Claude-BugHunter Official Documentation Portal" class="showcase-img">
              <p class="showcase-caption">
                ▲ Claude-BugHunter의 공식 인터랙티브 포털(elementalsouls.github.io/Claude-BugHunter). 6단계 파이프라인과 85개 스킬, 16개 슬래시 명령어, 681건의 공개 취약점 패턴 체계를 한눈에 탐색할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 산업적 함의 &amp; 보안 윤리 분기점: 상용 AI 펜테스트 구독을 위협하는 오픈소스 스킬
            </h3>
            <p>
              불과 1년 전만 해도 자율형 AI 취약점 탐색·레드팀 에이전트는 연 수천~수만 달러를 받는 폐쇄형 보안 SaaS 스타트업들의 전유물이었다. 그러나 <code>Claude-BugHunter</code>는 <strong>"LLM 모델 자체가 아니라, 수백 건의 실제 취약점 보고서에서 추출한 도메인 플레이북과 엄격한 검증 게이트가 실력을 가른다"</strong>는 사실을 MIT 라이선스 하에 만천하에 증명했다.
            </p>
            <ul>
              <li><strong>이중 용도(Dual-Use) 딜레마와 방어자 우선 활용:</strong> 인가된 레드팀·버그바운티·DVWA·OWASP Juice Shop 테스트를 전제로 제작되었지만, 이처럼 고도화된 공격 플레이북이 완전 공개됨에 따라 기업 보안팀 역시 배포 전 CI/CD 단계에서 동일한 85개 스킬로 자사 API와 클라우드 IAM을 먼저 두드려보는 '자율 방어 감사'가 필수가 됐다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 방패의 속도가 창의 속도를 따라잡는 유일한 방법
            </h3>
            <p>
              공격의 기술이 85개의 마크다운 스킬과 한 줄의 <code>/plugin install</code> 명령으로 패키징되어 누구나 실행할 수 있는 시대가 이미 도착했다.
            </p>
            <p>
              이제 보안의 승패는 "누가 더 비싼 상용 스캐너를 샀는가"가 아니라, 우리 팀의 코드와 인프라가 배포되기 직전 스스로의 취약점을 검증하고 막아낼 수 있는 지능형 방어 하네스를 얼마나 빠르게 내재화하느냐에 달려 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Claude+BugHunter+AI+bug+bounty+skills" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://elementalsouls.github.io/Claude-BugHunter/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 문서 포털 바로가기
              </a>
              <a href="https://github.com/elementalsouls/Claude-BugHunter" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
