# -*- coding: utf-8 -*-
# Story 3: jackwener/OpenCLI

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 3] jackwener/OpenCLI                                -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_opencli.jpg" alt="OpenCLI Turn Any Website Into CLI Editorial Illustration" class="article-thumb-img">
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★576 폭발 (총 ★32,736) · 170+ 내장 어댑터 · Apache-2.0</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">jackwener / OpenCLI</span>
            </div>

            <h2 class="article-headline">
              &quot;쿠키 추출도, 헤드리스 봇 탐지도 필요 없다&quot; — 내가 로그인해 둔 Chrome을 그대로 AI 에이전트용 CLI로 바꾸는 <code>OpenCLI</code>
            </h2>
            <p class="article-snippet">
              기존 브라우저 자동화 도구들은 매번 새 헤드리스 크롬을 띄우다 Cloudflare와 로그인 벽에 막히고, 화면 캡처와 거대한 DOM 덤프로 LLM 토큰을 태워왔습니다. 오늘 GitHub 트렌딩에서 별 <strong>576개</strong>(총 ★32,736)가 쏟아진 <strong><code>jackwener/OpenCLI</code></strong>(Apache-2.0)는 경량 Browser Bridge 확장 프로그램으로 사용자의 <strong>이미 로그인된 Chrome 세션</strong>에 직접 연결해, <strong>170개 이상의 사이트 어댑터</strong>와 범용 브라우저 프리미티브를 깔끔한 JSON 커맨드(<code>{ "ok": true, "data": ... }</code>)로 노출합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 헤드리스 브라우저가 매일 아침 로그인 화면에서 좌절하는 이유
            </h3>
            <p>
              "내 X(트위터) 북마크를 정리하고, Bilibili 인기 영상을 요약한 뒤, 사내 웹 대시보드에서 리포트를 뽑아줘." 에이전트에게 이런 지시를 내릴 때마다 개발자는 지겨운 난관에 부딪힌다. Playwright나 Puppeteer로 새 브라우저를 띄우면 로그인 쿠키가 텅 비어 있고, 그렇다고 브라우저 쿠키 DB를 통째로 복호화해 내보내자니 보안 경고가 뜬다. 설령 우회하더라도 에이전트가 화면을 스크린샷으로 찍어 LLM 비전 모델에 매 턴 넘기는 순간 비용과 지연 시간이 눈덩이처럼 불어난다.
            </p>
            <p>
              오늘 GitHub 트렌딩 상위권으로 치고 올라온 <strong><code>jackwener/OpenCLI</code></strong>(오늘 ★576 · 총 ★32,736 · Apache-2.0)는 아예 발상을 뒤집었다. 새 유령 브라우저를 억지로 흉내 내는 대신, <strong>지금 당신이 로그인해 열어둔 바로 그 Google Chrome</strong>에 Chrome Web Store의 경량 Browser Bridge 확장 프로그램과 로컬 데몬을 붙여 어떤 웹사이트든 결정론적인 CLI 명령어와 JSON API로 바꿔버린다.
            </p>

            <div class="editorial-quote">
              <p>
                "OpenCLI는 <strong>170개 이상의 내장 사이트 어댑터</strong>와 범용 <code>opencli browser</code> 프리미티브를 하나의 인터페이스로 통합한다. <strong>쿠키를 파일로 내보낼 필요가 없고, 도구 자체에 내장된 LLM 토큰 과금 오버헤드도 0원이다.</strong>"
              </p>
              <small>— jackwener / OpenCLI 공식 아키텍처 &amp; opencli.info 기술 비교 문서 (Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 'MCP 만능주의'와 '비전 기반 Browser-Use' 틈새에서 CLI가 다시 뜨는가
            </h3>
            <p>
              최근 에이전트 생태계에서는 모든 도구를 무거운 MCP 서버와 비전 루프에 태우려는 흐름과 반대로, **Unix 철학에 가까운 '결정론적 CLI + JSON 계약(Contract)'**이 강력한 대안으로 부상하고 있다. Claude Code, Cursor, Codex, Hermes 같은 터미널 친화적 코딩 에이전트는 쉘에서 명령어를 치고 표준 출력 JSON을 파싱하는 데 압도적으로 능숙하기 때문이다.
            </p>
            <p>
              <strong><code>jackwener/OpenCLI</code></strong>(<code>v2.0.3</code>)는 이 접점을 정확히 파고든다. Agent-Reach 같은 상위 에이전트 하네스조차 동적 웹·SNS 백엔드로 OpenCLI를 채택할 정도로 범용성이 높으며, 심지어 Discord·Notion·Cursor 같은 Electron 데스크톱 앱까지 CLI로 자동화할 수 있는 확장성과 데스크톱 트레이 앱(<code>OpenCLIApp</code>)까지 갖췄다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 3중 레이어(어댑터 · 브라우저 프리미티브 · 스킬 저작) &amp; JSON 계약
            </h3>
            <p>
              OpenCLI가 단순 스크래퍼를 넘어 범용 에이전트 웹 인터페이스로 작동하는 구조는 크게 3개 축으로 설계됐다:
            </p>
            <ul>
              <li><strong>표준 에이전트 JSON 계약(Agent Command Contract):</strong> 모든 명령어는 기본적으로 <code>{ "ok": true, "data": ... }</code> 또는 복구 힌트가 담긴 <code>{ "ok": false, "error": { "code", "message", "hint" } }</code>를 stdout으로, 진단 로그는 stderr로 분리 출력한다. 에이전트는 거대한 HTML 전체를 읽을 필요 없이 <code>opencli hackernews top</code>이나 <code>opencli bilibili hot --limit 5</code>처럼 토큰을 90% 이상 아끼며 핵심 구조화 데이터만 건져낸다.</li>
              <li><strong>Browser Bridge 확장 프로그램 + 격리 <code>--session</code> 제어:</strong> <code>opencli browser open https://example.com --session research</code>, <code>opencli browser network --static --session research</code>, <code>opencli browser state --diagnostics</code> 같은 프리미티브를 통해 실제 로그인된 Chrome 탭에서 폼 입력·클릭·네트워크 정적 분석·스크린샷을 수행한다.</li>
              <li><strong>AI 에이전트 스스로 새 사이트 어댑터를 짜는 <code>opencli-adapter-author</code> 스킬:</strong> 내장 170+ 어댑터에 없는 사내 어드민이나 신규 웹 앱을 만나면, 에이전트에게 <code>opencli-adapter-author</code> 스킬을 물려 <code>network</code> 패킷 정찰부터 필드 디코딩·TypeScript/YAML 어댑터 생성·<code>opencli adapter test</code> 검증까지 단숨에 자동 구축한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OpenCLI Browser Bridge &amp; 170+ Deterministic Adapter 아키텍처</span>
                <span class="schematic-badge">Node.js 20+ · Chrome Bridge · 0 Token Overhead · Apache-2.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent CLI Contract</div>
                  <div class="schematic-desc">
                    Claude Code·Cursor·MCP에서 <code>opencli</code> 호출<br>
                    <code>{ "ok": true, "data": ... }</code> 표준 JSON 계약<br>
                    실패 시 <code>hint</code> 포함 에러 코드로 자가 복구
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Adapter &amp; Browser Primitives</div>
                  <div class="schematic-desc">
                    170+ 내장 사이트 어댑터 즉시 실행<br>
                    범용 <code>opencli browser open/state/network</code><br>
                    <code>adapter init|check|test</code>로 신규 어댑터 자동 생성
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Local Daemon &amp; Chrome Bridge</div>
                  <div class="schematic-desc">
                    로컬 자동 기동 데몬 + Chrome 확장 브리지<br>
                    <strong>이미 로그인된 Chrome 세션</strong> 무추출 재사용<br>
                    Electron 데스크톱 앱 및 <code>OpenCLIApp</code> 트레이 지원
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="globe" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 및 CLI 워크플로우 실화면 — opencli.info (v2.0.3)</span>
              </div>
              <img src="../assets/images/demo_opencli.png" alt="OpenCLI Official Portal and CLI Documentation" class="showcase-img">
              <p class="showcase-caption">
                ▲ opencli.info 공식 사이트 실화면. <code>npm install -g @jackwener/opencli</code> 또는 데스크톱 OpenCLIApp으로 설치한 뒤, <code>opencli doctor</code>·세션 기반 브라우저 제어·빌트인 사이트 어댑터를 즉시 활용할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 실전 과제: GUI의 시대를 CLI로 번역하는 미들웨어 전쟁
            </h3>
            <p>
              OpenCLI의 등장은 웹 자동화와 AI 에이전트 시장의 구조적 변화를 상징한다:
            </p>
            <ul>
              <li><strong>API 없는 SaaS와 폐쇄형 웹 서비스의 즉시 API화:</strong> 공식 API를 열어주지 않거나 고가 엔터프라이즈 요금제 뒤에 묶어두는 SaaS라도, 사용자가 브라우저로 로그인해 볼 수 있는 화면이라면 OpenCLI가 곧바로 파이프라인 가능한 CLI 엔드포인트로 전환한다.</li>
              <li><strong>DOM 변동성과 자동화 경계선:</strong> 물론 웹 사이트가 프론트엔드 DOM이나 내부 API 응답 스키마를 개편하면 개별 어댑터를 수선해야 하는 유지보수 숙제는 존재한다. 또한 사용자의 실제 로그인 세션을 공유하는 만큼, 에이전트에게 어떤 도메인의 쓰기·클릭 권한을 허용할지 세션 분리(<code>--session</code>)와 승인 경계를 명확히 관리하는 것이 중요하다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 모든 웹사이트가 API를 가질 필요는 없다, 우리에겐 터미널이 있으니까
            </h3>
            <p>
              웹은 사람을 위해 버튼과 메뉴를 그렸고, 에이전트는 그 버튼들을 하나씩 클릭하느라 수만 토큰을 낭비해 왔다.
            </p>
            <p>
              <strong><code>jackwener/OpenCLI</code></strong>는 그 간극을 우아하게 메운다. <strong>브라우저가 품고 있던 인증과 맥락은 그대로 살려둔 채</strong>, 웹의 모든 표면을 터미널 한 줄의 JSON 출력으로 접어 넣음으로써 에이전트 웹 자동화의 속도와 비용 방정식을 통째로 바꿔놓았다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=jackwener+OpenCLI+browser+automation+AI+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://opencli.info/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지 &amp; 비교표
              </a>
              <a href="https://github.com/jackwener/OpenCLI" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
