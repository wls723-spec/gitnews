# -*- coding: utf-8 -*-
# Story 3: openhackai/OpenHack (Open-Source Local AI Pentest Harness)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 3] openhackai/OpenHack : AI OFFENSIVE SECURITY      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_openhack_dec22.jpg" alt="OpenHack Autonomous AI Pentest Harness Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-check" style="width:12px;height:12px;fill:#fff;"></i> SECURITY HARNESS #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🛡️ 오늘 ★1,189 (총 ★4,009 · AGPL-3.0) · v2.1.1 출시</span>
              <span class="platform-tag">TypeScript (Bun) + Docker / AI Pentester</span>
              <span class="platform-tag">openhackai / OpenHack</span>
            </div>

            <h2 class="article-headline">
              "보고서만 뱉는 스캐너는 가라, PoC까지 직접 뚫어 증명한다" : 단일 바이너리 오픈소스 모의해킹 하네스 <code>OpenHack v2.1.1</code>
            </h2>
            <p class="article-snippet">
              기존 정적 보안 분석기(SAST)가 수백 개의 '가능성 경고(False Positive)'를 쏟아내며 개발자를 지치게 할 때, <strong><code>openhackai/OpenHack</code></strong>은 도커(Docker) 샌드박스 안에서 브라우저·<code>sqlmap</code>·<code>ffuf</code>·<code>curl</code>을 직접 쥐고 웹앱을 외부에서 공격한 뒤 별도 에이전트의 교차 재현과 실행 가능한 PoC(Proof of Concept)까지 뽑아냅니다. 로그인도 클라우드 전송도 없이 <code>curl</code> 한 줄로 깔리는 로컬 보안 하네스가 오늘 <strong>+1,189스타</strong>를 쓸어 담았습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 밤 11시 배포 전, 개발자 대신 Docker 감옥으로 들어간 AI 모의해커
            </h3>
            <p>
              금요일 밤 배포를 앞두고 결제 콜백 엔드포인트를 고친 개발자가 터미널에 <code>openhack</code> 단 한 줄을 입력한다. 곧이어 <code>http://127.0.0.1:6969</code> 로컬 대시보드가 열리고, Docker 안에 격리된 공격 샌드박스가 가동된다. 에이전트는 단순 패턴 매칭으로 경고를 띄우는 대신 실제 공격자처럼 라우트 지도를 그린 뒤 권한 우회 경로를 탐색한다. 의심스러운 지점이 포착되면 두 번째 독립 검증 에이전트가 바통을 넘겨받아 직접 <code>curl</code>과 헤드리스 브라우저로 익스플로잇을 재현하고, 개발자가 당장 복붙해 테스트할 수 있는 PoC 스크립트를 인박스에 올려놓는다.
            </p>
            <p>
              오늘 GitHub 트렌딩 5위(<strong>+1,189스타</strong>, 누적 4,009스타)에 오른 <strong><code>openhackai/OpenHack</code></strong>는 지난 12월 18일 <strong><code>v2.1.1</code></strong>(macOS Apple 공증 및 Linux x64/ARM64 단일 Bun 실행 바이너리)을 출시하며 AI 보안 업계의 판을 흔들고 있다. 계정 가입도, 소스코드 외부 SaaS 보관도 없이 로컬에서 돌아가는 완전한 공격·방어 하네스다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>OpenHack은 두 가지를 수행한다. 소스 스캔은 코드베이스를 매핑하고 후보 취약점을 반박·판정해 직접 실행 가능한 PoC를 제공하며, 모의해킹(Pentest)은 Docker 샌드박스 외부에서 실행 중인 웹앱을 공격한 뒤 별도 에이전트가 모든 발견을 재현·검증한다.</strong>"
              </p>
              <small>— openhackai/OpenHack 공식 아키텍처 문서 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 보안 팀과 개발자는 '오탐 99%' 스캐너보다 '교차 검증 PoC'에 열광하는가
            </h3>
            <p>
              올해 CVE 취약점 등록 속도가 폭발하고(해커뉴스에서도 2026년 CVE가 32배 속도로 폭증했다는 리포트가 화제다), AI로 코드를 찍어내는 속도가 빨라지면서 기존 보안 파이프라인은 완전히 포화 상태다. 반대로 수천만 원대 상용 AI 펜테스트 SaaS는 민감한 사내 코드와 스테이징 엔드포인트를 외부 클라우드에 통째로 넘겨야 한다는 거부감이 컸다.
            </p>
            <p>
              OpenHack은 이 두 불만을 정확히 겨냥했다. 스캔 이력·발견 내역·API 키는 100% 로컬 워크스페이스에 머무른다. 사용자는 OpenAI·Anthropic·Morph API 키는 물론 OpenRouter·Groq·DeepSeek·로컬 vLLM·Ollama·LM Studio까지 자유롭게 꽂을 수 있고, 소스 스캔은 이미 구독 중인 <code>Codex</code>나 <code>Claude Code</code> CLI 인증까지 토큰 복사 없이 격리 임시 디렉터리에서 재사용한다. 게다가 스캔 비용 폭주를 막기 위해 기본 <strong>$50 상한선(Spend Limit)</strong> 가드레일까지 내장했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 3-컨테이너 이그레스 프록시 격리와 적대적 교차 판정 루프
            </h3>
            <p>
              OpenHack의 모의해킹 및 소스 스캔 엔진이 헛소리를 줄이고 안전하게 실전 공격을 수행하는 내부 메커니즘은 세 가지 설계 원칙 위에 서 있다:
            </p>
            <ul>
              <li><strong>1) 3-컨테이너 격리 &amp; 범위 제한 프록시(Scope Egress Proxy):</strong> 모의해킹(Pentest) 모드에서는 별도 Python 설치 없이 3개의 전용 Docker 이미지(<em>펜테스트 엔진</em>, <em>브라우저·curl·ffuf·sqlmap이 담긴 공격 샌드박스</em>, <em>이그레스 프록시</em>)가 뜬다. 샌드박스의 유일한 출구는 허용된 대상 호스트만 통과시키는 프록시이며, 모든 요청에 <code>X-OpenHack-Engagement: &lt;ID&gt;</code> 헤더를 강제 삽입해 타깃 서버 소유자가 허가된 테스트 트래픽임을 즉시 식별·차단할 수 있게 한다.</li>
              <li><strong>2) 적대적 다단계 검증(Challenge &amp; Reproduce):</strong> 소스 스캔은 <code>매핑 &rarr; 집중 리뷰 &rarr; 반론 제기(Challenge) &rarr; 증거 판정</code>을 거치며, 웹 펜테스트는 공격 에이전트가 찾은 취약점을 <strong>전혀 별개의 독립 에이전트가 처음부터 재현</strong>해야만 <code>Validated</code> 배지를 달아준다.</li>
              <li><strong>3) 코딩 에이전트 직결 핸드오프:</strong> 대시보드의 각 취약점은 요청/응답 원문 증거, PoC, 라우트 연결 그래프와 함께 <strong>'Copy for agent'</strong> 버튼으로 바로 내 코딩 에이전트(Claude Code, Codex 등)에게 패치를 넘길 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OpenHack v2.1.1 로컬 AI 보안 스캔 &amp; Docker 3-컨테이너 펜테스트 파이프라인</span>
                <span class="schematic-badge">Single Bun Binary · Egress Scope Proxy · Independent PoC Reproducer</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Local CLI &amp; Providers</div>
                  <div class="schematic-desc">
                    <strong><code>openhack</code> 단일 실행 파일</strong><br>
                    로컬 대시보드(<code>:6969</code>) &amp; 비용 상한($50)<br>
                    API·Ollama·Codex/Claude CLI 격리 연동
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Sandboxed Attack</div>
                  <div class="schematic-desc">
                    <strong>3-Docker 격리 &amp; 범위 프록시</strong><br>
                    브라우저·<code>ffuf</code>·<code>sqlmap</code> 실전 탐색<br>
                    <code>X-OpenHack-Engagement</code> 헤더 강제
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Validated PoC Inbox</div>
                  <div class="schematic-desc">
                    <strong>독립 에이전트 재현 &amp; 반론 검증</strong><br>
                    확인된 취약점만 PoC·라우트 그래프 제공<br>
                    'Copy for agent'로 즉시 패치 연계
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 &amp; v2 대시보드 실구동 화면 — 온보딩·스캔·PoC 취약점 리뷰</span>
              </div>
              <img src="../assets/images/demo_openhack_dec22.png" alt="OpenHack v2 dashboard demo showing onboarding, scanning, and reviewing validated findings" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/openhackai/OpenHack 공식 저장소에 공개된 OpenHack v2 실제 동작 화면. 로컬 웹 대시보드에서 AI 공급자를 연결하고, 코드베이스 및 실행 중 웹앱을 탐색해 재현 검증(Validated)된 취약점과 PoC를 검토하는 워크플로우.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 라이선스 전략: AGPL-3.0 전환과 '오픈 코어 + Pro' 모델
            </h3>
            <p>
              OpenHack의 저장소 하단을 유심히 보면 흥미로운 라이선스 변천사가 눈에 띈다. 초기 <code>v2.0.0</code>까지는 MIT 라이선스였으나, 이번 최신 릴리스에서는 <strong>AGPL-3.0</strong>을 채택하고 대시보드 안에 엔터프라이즈용 <em>OpenHack Pro</em>(비즈니스 영향 평가, 자동 수정 PR, Slack 연동) 안내를 분리해 두었다.
            </p>
            <ul>
              <li><strong>무단 상용 SaaS 복제 차단:</strong> 누구나 로컬에서 무료로 자사 앱을 스캔·검증할 수 있도록 코드와 단일 바이너리를 100% 개방하되, 경쟁 클라우드 업체가 이를 그대로 가져다 유료 호스팅 SaaS로 파는 행위만 AGPL-3.0으로 봉쇄하는 전형적인 오픈소스 보안 회사의 영리한 해자 구축 전략이다.</li>
              <li><strong>오펜시브 AI의 양날의 검:</strong> 공격 에이전트가 이토록 쉽고 싸게 보급되면, 방어자가 배포 전 <code>openhack</code>을 돌리지 않을 경우 외부의 악의적 봇이 그 취약점을 먼저 찾아내는 비대칭이 즉각 현실화된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 보안 점검은 '분기별 외주'가 아니라 커밋 직전 로컬 루프다
            </h3>
            <p>
              에이전트가 코드를 10배 빠르게 짜내는 세상에서는 취약점 역시 10배 빠르게 생산된다. 그 속도를 따라잡을 수 있는 유일한 방법은 코드와 실행 환경을 가장 잘 아는 개발자의 로컬 터미널 옆에 <strong>스스로 익스플로잇을 재현할 줄 아는 화이트햇 에이전트</strong>를 상주시키는 것이다.
            </p>
            <p>
              오늘 배포를 누르기 전, 당신의 스테이징 서버 문을 두드려 줄 첫 번째 <code>openhack</code> 검증관은 바로 내 터미널 안에 있다.
            </p>

            <div class="project-links">
              <a href="https://openhack.com" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> OpenHack 공식 사이트 &amp; 벤치마크
              </a>
              <a href="https://www.youtube.com/results?search_query=openhackai+OpenHack+pentest+harness" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/openhackai/OpenHack" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
