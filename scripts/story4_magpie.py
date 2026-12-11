# -*- coding: utf-8 -*-
# Story 4: yetone/magpie

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] yetone/magpie                                     -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_magpie.jpg" alt="Magpie Unified AI Subscription Pool and Local Privacy Masking Gateway Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="layers" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★370 (총 ★47,908) · MIT · Go · v0.1.6262</span>
              <span class="platform-tag">Subscription Pool &amp; Gateway</span>
              <span class="platform-tag">yetone / magpie</span>
            </div>

            <h2 class="article-headline">
              "ChatGPT Pro 구독으로 Claude Code를 돌리고, 한도 차면 Kimi·GLM이 무중단 바통을 받는다" — 모든 AI 요금제를 한 통에 합친 <code>Magpie</code>
            </h2>

            <div class="article-subheadline">
              <code>127.0.0.1:3425</code> 로컬 게이트웨이 하나로 70여 종 코딩 에이전트의 모델·구독·프라이버시 마스킹을 원자적으로 통합 제어
            </div>
            <p class="article-snippet">
              월 20달러·200달러씩 내는 AI 구독이 늘수록 아이러니는 커집니다. 어떤 날은 Claude 한도가 바닥나고 ChatGPT Pro 할당량은 90%가 남는데, 두 구독은 각자 전용 앱 안에 갇혀 서로 빌려 쓸 수가 없습니다. Neovim <code>avante.nvim</code>의 원작자 <strong>yetone</strong>이 Go로 빚어낸 <strong><code>yetone/magpie</code></strong>는 오늘 GitHub Go 트렌딩에서 <strong>+370스타</strong>(누적 <strong>47,908스타</strong>, 포크 <strong>4,483회</strong>)를 기록하며, 모든 구독·API 키·로컬 모델을 단일 로컬 게이트웨이 풀로 묶어 어떤 에이전트에서나 교차·페일오버 사용하도록 해방했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 제각각 잠겨 있던 AI 구독의 '벽'을 뜯어고친 로컬 스위치보드
            </h3>
            <p>
              개발자의 노트북에는 어느새 Claude Code, Codex, Gemini CLI, Antigravity CLI, Cursor, Zed, Crush, T3 Code가 겹겹이 쌓여 있다. 문제는 도구마다 설정 파일 경로와 JSON/YAML/TOML 포맷이 다르고, 무엇보다 내가 결제한 Claude Max·ChatGPT Pro·GitHub Copilot·GLM Coding Plan·Kimi Code 구독이 오직 판매처가 허락한 앱 안에서만 숨을 쉰다는 점이다. 한쪽 요금제에서 5시간 한도(5-hour limit) 경고등이 켜지는 순간, 다른 요금제의 넉넉한 잔여량을 보며 손가락만 빨아야 했다.
            </p>
            <p>
              어제(12월 11일) 하루에도 <code>v0.1.6261</code>·<code>v0.1.6262</code>를 연달아 배포하며 맹렬히 진화 중인 <strong><code>yetone/magpie</code></strong>는 이 '벤더 사일로'를 로컬 머신 위에서 단칼에 꿰뚫는다. <code>curl -fsSL https://usemagpie.ai/install.sh | sh</code> 한 줄로 실행되는 단일 Go 바이너리는 macOS 메뉴바·Windows·Linux 데스크톱·TUI·웹 UI·Docker·안드로이드 Termux까지 지원하며, 내 컴퓨터에 깔린 70여 종 이상의 에이전트를 자동 인식해 단 하나의 모델 목록으로 통합한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신의 ChatGPT Pro 위에서 Claude Code를, Claude Max 위에서 Codex를, GLM Coding Plan 위에서 Claude Desktop을 돌려라.</strong> 하나의 한도가 소진되면 다음 계정과 다음 프로바이더가 이어받으므로, 에이전트는 단 한 번도 에러를 보지 못한다."
              </p>
              <small>— yetone/magpie 공식 README 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 단순 프록시를 넘어선 '원자적 설정 편집 + 스마트 라우팅 + 로컬 프라이버시'
            </h3>
            <p>
              시중의 단순 LLM 프록시는 사용자가 직접 각 에이전트 설정 파일을 뒤져 <code>BASE_URL</code>을 고치고, 장애가 나면 에러 코드를 토해내기 일쑤였다. 반면 <code>Magpie</code>는 <strong>에이전트 설정 주권·무중단 쿼터 페일오버·프롬프트 탈민감화</strong>라는 실무 3대 난제를 한 번에 해결한다.
            </p>
            <p>
              첫째, UI나 CLI(<code>magpie claude deepseek/deepseek-v4-pro</code>)에서 모델을 고르면 기존 설정 파일의 주석·줄 순서·포맷을 1바이트도 망가뜨리지 않고 오직 해당 키만 원자적으로(atomically) 교체하며, <code>magpie save work</code> 같은 프로필 단위로 작업 환경을 통째로 저장·복원한다. 둘째, <code>routing=smart</code> 그룹을 묶어 두면 구독 계정 중 하나의 한도가 소진될 때 같은 프로바이더의 다음 계정 또는 다음 모델로 즉시 넘겨 세션을 살린다. 셋째, <code>--uninstall</code> 시 모든 에이전트의 설정을 원래대로 되돌려 놓고 떠나는 깔끔한 책임감까지 갖췄다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>127.0.0.1:3425</code> 프로토콜 번역기와 2단계 로컬 프라이버시 마스킹
            </h3>
            <p>
              <code>Magpie</code>가 70여 종의 이질적인 코딩 에이전트와 10여 개 이상의 프로바이더를 매끄럽게 교차 연결하는 내부 엔진은 두 축으로 작동한다:
            </p>
            <ul>
              <li><strong>양방향 3대 프로토콜 번역 게이트웨이 (<code>127.0.0.1:3425</code>):</strong> 로컬 게이트웨이가 OpenAI Chat, OpenAI Responses, Anthropic Messages, Gemini API 형식을 실시간 상호 변환한다. 스트리밍(SSE)은 물론이고 툴 호출(tool calls)과 추론(reasoning) 블록까지 손실 없이 번역해 중계한다.</li>
              <li><strong>기존 구독 세션 자동 탐색(옵트아웃 지원):</strong> Claude Code·Codex의 로컬 로그인 파일이나 macOS 키체인에서 이미 로그인된 구독 토큰을 읽어 풀(pool)에 등록하며, 원치 않을 경우 <code>magpie accounts discovery off</code>나 <code>MAGPIE_NO_ACCOUNTS=1</code>로 API 키 전용 모드만 쓸 수도 있다.</li>
              <li><strong>2단계 로컬 프라이버시 마스킹 (<code>Settings → Privacy</code>):</strong> 에이전트가 <code>.env</code>나 로그 속 API 키·비밀키·이메일·카드번호를 프롬프트에 실어 날릴 때, 규칙 기반(체크섬 검증 포함) 탐지와 선택적 1.6 GB 로컬 CPU 모델이 내 컴퓨터 밖으로 요청이 나가기 직전 값을 <code>{{API_KEY_k3v9x2mq}}</code> 같은 플레이스홀더로 치환한다. 모델 응답 스트림과 툴 호출 인자가 돌아올 때는 다시 원문으로 복원되므로, <strong>로컬 에이전트는 정상 작동하고 외부 벤더 서버에는 가짜 토큰만 남는다</strong>.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Magpie 통합 구독 풀 &amp; 로컬 프라이버시 마스킹 게이트웨이</span>
                <span class="schematic-badge">MIT · Go · 127.0.0.1:3425 · Zero-Secret Leak</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. 70+ Coding Agents</div>
                  <div class="schematic-desc">
                    Claude Code · Codex · Gemini CLI · Antigravity<br>
                    Cursor · Zed · Crush · T3 Code · OpenCode<br>
                    <strong>원자적 Config 재작성</strong> &amp; 프로필(Work/Budget)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Magpie Local Gateway</div>
                  <div class="schematic-desc">
                    <code>127.0.0.1:3425</code> OpenAI/Anthropic/Gemini 변환<br>
                    <strong>2단계 프라이버시 마스킹</strong> (규칙 + 1.6GB CPU)<br>
                    <code>{{API_KEY_...}}</code> 치환 &amp; 응답/툴인자 복원
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Unified Plan Pool</div>
                  <div class="schematic-desc">
                    Claude · ChatGPT Pro · Copilot · Kimi · GLM<br>
                    BYOK API 키 &amp; 로컬 모델 단일 풀 통합<br>
                    <strong>쿼터 소진 시 자동 계정·모델 페일오버</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 통합 게이트웨이 및 모델 풀 대시보드 — Magpie (usemagpie.ai)</span>
              </div>
              <img src="../assets/images/demo_magpie.png" alt="Magpie Official Website and Agent Model Pool Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ yetone/magpie 공식 사이트(usemagpie.ai) 실화면. 여러 유료 구독과 API 키를 단일 풀로 엮어 각 코딩 에이전트에 원하는 모델을 할당하고 쿼터를 실시간 추적한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 4만 7천 스타의 열광과 빅테크 '구독 약관(ToS)'의 정면 충돌
            </h3>
            <p>
              <code>Magpie</code>가 불과 두 달 반 만에 47,908스타를 모은 배경에는 폭발적 수요만큼이나 첨예한 <strong>계약·정책적 긴장</strong>이 존재한다:
            </p>
            <ul>
              <li><strong>번들 구독 경제학 vs API 종량제 마진:</strong> Anthropic(Claude Pro/Max), OpenAI(ChatGPT Pro), GitHub(Copilot) 같은 빅테크가 월 정액제로 손실 보전성 높은 할당량을 주는 이유는 "자사 공식 앱 안에서만, 인간 속도로 소비할 것"을 전제하기 때문이다. <code>Magpie</code>가 이 구독 세션을 프로토콜 번역 게이트웨이에 물려 타사 에이전트나 자동 풀로 돌리는 행위는 가격 차익거래(arbitrage)를 극대화하지만, 동시에 벤더의 서비스 약관(ToS) 위반 및 계정 정지 리스크와 항상 줄타기를 한다.</li>
              <li><strong>투명한 공급망 신뢰와 탈민감화 방패:</strong> 민감한 키체인·토큰을 다루는 도구인 만큼 <code>yetone/magpie</code>는 <strong>MIT 오픈소스</strong>로 소스를 전면 공개하고, 모든 릴리스 바이너리에 GitHub Actions 빌드 증명(<code>gh attestation verify</code>)과 Apple 공증을 부착했다. 또 로컬 프라이버시 마스킹 기능은 기업 보안팀이 클라우드 LLM 도입을 막는 가장 큰 이유인 '시크릿 유출' 우려를 로컬에서 물리적으로 차단하는 강력한 셀링 포인트로 작동한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 구독을 파는 시대가 끝나고, '컴퓨트 크레딧의 자유 시장'을 요구하는 개발자들
            </h3>
            <p>
              개발자들은 매달 200달러씩 서너 군데 AI 회사에 조공을 바치면서도 정작 급한 마감 밤에 한쪽 한도가 막히면 발을 동동 굴러야 하는 불합리에 지쳤다.
            </p>
            <p>
              <strong><code>yetone/magpie</code></strong>는 "내가 정당하게 결제한 토큰과 구독은 내가 고른 어떤 에이전트에서든 쓸 권리가 있다"는 개발자 주권 선언을 코드로 구현한 스위치보드다. 빅테크가 자사 에이전트 울타리를 높일수록, 그 울타리를 가로지르는 까치(Magpie)의 날갯짓은 더 거세질 수밖에 없다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=yetone+magpie+ai+subscription+gateway" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://usemagpie.ai/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (usemagpie.ai)
              </a>
              <a href="https://github.com/yetone/magpie" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
