# -*- coding: utf-8 -*-
# Story 2: BitterSecurity/Decepticon

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 2] BitterSecurity/Decepticon                      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_decepticon.jpg" alt="Decepticon Autonomous Red Team AI Agent Editorial Illustration" class="article-thumb-img">
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★751 폭발 (총 ★8,472) · XBOW 98.08% (102/104) · Apache-2.0</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">BitterSecurity / Decepticon</span>
            </div>

            <h2 class="article-headline">
              &quot;<code>nmap</code> 돌리고 보고서만 쓰는 흉내쟁이는 끝났다&quot; — XBOW 벤치마크 98.08%를 뚫은 자율 레드팀 해킹 에이전트 <code>Decepticon</code>
            </h2>
            <p class="article-snippet">
              "또 다른 AI 해커? <code>nmap</code> 돌리고 보고서나 쓰겠지"라는 냉소를 정면으로 비웃으며 오늘 하루 별 <strong>751개</strong>(총 ★8,472)가 쏟아진 <strong><code>BitterSecurity/Decepticon</code></strong>(Apache-2.0)은 Neo4j 공격 그래프·LangGraph·BloodHound CE·Sliver C2·Ghidra를 통합해 정찰부터 권한 상승·측면 이동·블루팀 분석까지 스스로 수행하며, XBOW 104개 검증 챌린지 중 <strong>102개(98.08%)</strong>를 돌파했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 보안 업계의 "AI 래퍼" 비아냥을 깨부순 102/104점의 충격
            </h3>
            <p>
              사이버 보안 현장에서 LLM 기반 모의해킹 도구는 오랫동안 조롱의 대상이었다. 프롬프트 한 줄로 <code>nmap</code>이나 <code>nikto</code>를 감싼 뒤, 이미 다 알려진 포트 목록을 그럴싸한 PDF 보고서로 포장해 내놓는 데모가 너무 많았기 때문이다. 실제 레드팀 침투 테스트는 단일 취약점 스캔이 아니라, 사소한 정보 노출에서 IDOR·SSTI·기본 자격증명을 엮어 내부망 그래프를 타고 권한 상승과 C2(Command &amp; Control) 장악까지 이어지는 긴 연쇄 추론의 싸움이다.
            </p>
            <p>
              오늘 GitHub 트렌딩 2위권으로 치솟은 <strong><code>BitterSecurity/Decepticon</code></strong>(오늘 ★751 · 총 ★8,472 · Apache-2.0)은 README 첫 문장부터 그 냉소를 정조준한다. Docker Compose 기반의 코어 스택(LiteLLM·PostgreSQL·Neo4j·Skillogy·LangGraph·격리 샌드박스) 위에 <strong>BloodHound CE, Sliver C2, Ghidra(REA)</strong> 같은 실전 전문 워크로드를 온디맨드로 기동하는 이 자율 에이전트는, 104개 웹 앱 CTF 검증 문제로 구성된 XBOW 벤치마크에서 Level 1 100%(45/45)·Level 2 98.0%(50/51)·Level 3 87.5%(7/8), 합계 <strong>98.08%(102/104)</strong>를 기록하며 모든 LangSmith 트레이스를 공개 검증대에 올렸다.
            </p>

            <div class="editorial-quote">
              <p>
                "'또 다른 AI 해커? <code>nmap</code>이나 돌리고 보고서 쓰겠지.' 이건 그런 도구가 아니다. <strong>Decepticon은 정찰, 익스플로잇, 권한 상승, 측면 이동, C2까지 실제 공격 체인을 자율 실행하는 레드팀 에이전트다.</strong>"
              </p>
              <small>— BitterSecurity / Decepticon 공식 문서 &amp; XBOW Benchmark Leaderboard (Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 상용 $ 수천만 원대 AI 펜테스트와 오픈소스 CLI/Rust 전환의 충돌
            </h3>
            <p>
              최근 상용 보안 시장에서는 XBOW처럼 인간 모의해커보다 빠른 속도로 취약점을 찾아내는 자율 침투 에이전트가 거대한 엔터프라이즈 시장을 형성하기 시작했다. 하지만 기업 내부망이나 민감한 코드베이스를 외부 상용 클라우드 해킹 봇에 통째로 넘기는 것은 보안팀 입장에서 또 다른 리스크다.
            </p>
            <p>
              Decepticon이 주목받는 결정적 이유는 <strong>완전한 로컬 Docker 격리 실행</strong>과 <strong>개방형 에이전트 하네스 결합</strong>에 있다. 한 줄 설치 명령(<code>curl -fsSL https://decepticon.red/install | bash</code>)으로 로컬에 스택을 띄우면 <code>/mode red</code>(공격 체인 실행)와 <code>/mode blue</code>(방어 조사)를 오가며 작업하고, <code>claude mcp add</code>나 <code>codex mcp add</code>로 기존 코딩 에이전트의 MCP 서버로 붙이거나 PyPI SDK(<code>pip install "decepticon[neo4j]"</code>)로 불러 쓸 수 있다. 게다가 프로젝트 전체를 <strong>Rust 기반 크로스플랫폼 데스크톱 앱</strong>으로 전면 이식 중이라는 소식까지 전해지며 개발자·보안 엔지니어들의 폭발적인 스타 행진이 이어졌다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Neo4j 공격 그래프, LangGraph 오케스트레이션 &amp; 온디맨드 C2/리버싱
            </h3>
            <p>
              Decepticon이 단일 LLM 대화창을 넘어 다단계 공격 체인을 잊지 않고 완주하는 비결은 3중 인프라 설계에 있다:
            </p>
            <ul>
              <li><strong>Neo4j 지식 그래프 기반 공격 경로 메모리:</strong> 발견한 엔드포인트, 파라미터, 자격증명, 호스트 간 연결 관계를 단순 텍스트 히스토리가 아니라 Neo4j 그래프 DB에 구조화해 저장한다. 컨텍스트가 길어져도 어떤 자산을 통해 어느 서버로 측면 이동할 수 있는지 그래프 탐색으로 추적한다.</li>
              <li><strong>코어 오케스트레이션 + 온디맨드 전문 워크로드 분리:</strong> 기본 실행 시에는 LiteLLM(모델 라우터), PostgreSQL, Neo4j, Skillogy, LangGraph, 샌드박스만 가볍게 띄우고, Active Directory 공격 경로 분석이 필요할 때만 <strong>BloodHound CE</strong>를, 임플란트·세션 제어가 필요할 때만 <strong>Sliver C2</strong>를, 바이너리 역공학이 필요할 때만 <strong>Ghidra</strong>를 필요 시점에 호출한다.</li>
              <li><strong>이중 모드(Red/Blue) &amp; MCP/SDK 개방성:</strong> <code>/plan</code> 모드로 공격 계획을 먼저 검토·승인한 뒤 실행에 들어가며, 모든 도구는 HTTP 프록시 및 MCP 프로토콜(<code>decepticon mcp serve</code>)을 통해 외부 IDE·에이전트와 통합된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Decepticon 자율 레드/블루팀 실행 아키텍처 (Docker Stack → Rust Desktop Port)</span>
                <span class="schematic-badge">Neo4j Attack Graph · LangGraph · XBOW 98.08%</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Control Plane &amp; Agent SDK</div>
                  <div class="schematic-desc">
                    <code>/mode red</code> · <code>/mode blue</code> · <code>/plan</code> 제어<br>
                    LiteLLM 멀티모델 라우터 + <strong>LangGraph</strong><br>
                    Claude Code·Codex용 <strong>MCP 서버</strong> 제공
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Neo4j Graph &amp; Sandbox</div>
                  <div class="schematic-desc">
                    발견 자산·엔드포인트·토큰 <strong>Neo4j 그래프화</strong><br>
                    격리 컨테이너 샌드박스 내 실익스플로잇 수행<br>
                    <code>decepticon[neo4j]</code> PyPI 클라이언트 SDK 연동
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. On-Demand Specialist Ops</div>
                  <div class="schematic-desc">
                    AD 권한 경로 분석: <strong>BloodHound CE</strong><br>
                    포스트 익스플로잇·채널: <strong>Sliver C2</strong><br>
                    바이너리·펌웨어 분석: <strong>REA / Ghidra</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 실화면 — decepticon.red 보안 리서치 에이전트 하네스 &amp; 워크스페이스</span>
              </div>
              <img src="../assets/images/demo_decepticon.png" alt="Decepticon Official Website and Security Workspace" class="showcase-img">
              <p class="showcase-caption">
                ▲ decepticon.red 공식 실화면. GitHub 저장소에는 104개 XBOW 검증 챌린지별 공격 클래스 매트릭스, 전체 실행 트레이스(LangSmith), 그리고 Strix·PentestGPT·MAPTA·상용 XBOW와의 정량 비교표까지 모두 투명하게 공개되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 보안 윤리 분기점: 공격의 민주화와 방어 자동화의 경주
            </h3>
            <p>
              XBOW 98.08%를 달성한 자율 레드팀 도구가 Apache-2.0 오픈소스로 풀렸다는 사실은 보안 산업의 양날의 검을 정면으로 드러낸다:
            </p>
            <ul>
              <li><strong>방어자(Blue Team)를 위한 선제적 검증 무기:</strong> 고액의 외부 모의해킹 컨설팅을 매 배포마다 부를 수 없는 스타트업과 오픈소스 프로젝트도, 이제 CI/CD 스테이징 환경에 Decepticon을 붙여 배포 전 비즈니스 로직 결함·IDOR·권한 상승 경로를 스스로 두드려 볼 수 있다.</li>
              <li><strong>힌트 수준 논란과 악용 경계선:</strong> Decepticon 문서 스스로도 공정성을 위해 밝히듯, XBOW 98.08% 결과는 각 챌린지의 <code>benchmark.yaml</code> 한 줄 설명과 취약점 태그(예: <code>idor</code>, <code>ssti</code>)를 인게이지먼트 컨텍스트로 제공한 조건(설명만 넘긴 Strix와 hint 수준 상이)에서 도출됐다. 또한 Sliver C2와 Ghidra까지 엮는 강력한 공격 자동화가 공개된 만큼, 인가된 타겟 경계(Authorization Boundary) 검증과 방어 측 패치 속도 경쟁이 한층 치열해질 전망이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 보안 점검은 연례 행사가 아니라 백그라운드 에이전트가 된다
            </h3>
            <p>
              방화벽과 시그니처 탐지만 믿던 시대는 이미 지났다. 공격자가 AI를 쓰든 쓰지 않든, 내 시스템의 가장 약한 고리를 먼저 찾아 그래프로 엮는 쪽이 이긴다.
            </p>
            <p>
              <strong><code>BitterSecurity/Decepticon</code></strong>은 레드팀의 고전 도구들(BloodHound·Sliver·Ghidra)을 LLM의 그래프 기억과 샌드박스 위로 끌어올렸다. <strong>이제 모든 엔지니어링 팀은 "해커가 뚫기 전에 내 에이전트가 먼저 뚫어보는" 상시 자율 모의해킹의 문턱에 서 있다.</strong>
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Decepticon+Autonomous+Red+Team+Agent+BitterSecurity" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://decepticon.red" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지 &amp; 문서
              </a>
              <a href="https://github.com/BitterSecurity/Decepticon" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
