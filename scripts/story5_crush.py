# -*- coding: utf-8 -*-
# Story 5: charmbracelet/crush

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] charmbracelet/crush                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_crush.jpg" alt="Charmbracelet Crush v1.0.0 Glamorous Terminal Coding Agent Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="terminal" style="width:12px;height:12px;fill:#fff;"></i> HN FRONT #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">💘 v1.0.0 정식 출시 · 총 ★29,471 · HN 146점</span>
              <span class="platform-tag">Go Terminal Agent</span>
              <span class="platform-tag">charmbracelet / crush</span>
            </div>

            <h2 class="article-headline">
              "에이전트가 띄운 터미널을 내가 가로채 타이핑하고 다시 넘긴다" — Charm의 터미널 코딩 에이전트 <code>Crush</code>, 대망의 v1.0.0 출격
            </h2>

            <div class="article-subheadline">
              Go 정적 바이너리 하나로 macOS·FreeBSD·Android까지 누비는 아름다운 TUI, 대화형 터미널 핸드오버 및 연구 기반 컨텍스트 압축 탑재
            </div>
            <p class="article-snippet">
              4만 개가 넘는 오픈소스 터미널 앱의 심장을 빚어온 CLI 장인 <strong>Charmbracelet</strong>(Bubble Tea·Lip Gloss 제작사)의 에이전트형 코딩 클라이언트 <strong><code>charmbracelet/crush</code></strong>가 드디어 <strong><code>v1.0.0</code></strong> 정식 버전을 내걸고 오늘 Hacker News(146점·94댓글)를 뜨겁게 달궜습니다. 누적 스타 <strong>29,471개</strong>(포크 <strong>2,436회</strong>)를 돌파한 이 Go 정적 단일 바이너리는 사람과 에이전트가 같은 실시간 터미널을 주고받는 '터미널 핸드오버'와 세션 중간 모델 전환, 그리고 2년 뒤 MIT로 전환되는 <code>FSL-1.1-MIT</code> 라이선스 실험까지 담아냈습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 흑백 터미널에 색채와 손맛을 불어넣은 장인들이 만든 코딩 동반자
            </h3>
            <p>
              Node.js와 Electron 덩어리가 수백 MB의 램을 삼키는 와중에, Charmbracelet 생태계는 고작 몇 메가바이트짜리 Go 정적 바이너리 하나로 터미널을 예술 작품처럼 다루는 개발자들의 성지였다. 그 Charm이 만든 코딩 에이전트 <strong><code>Crush</code></strong>가 기나긴 야간(nightly) 빌드를 거쳐 마침내 <code>v1.0.0</code>과 공식 문서 포털(<code>crush.charm.land</code>)을 세상에 내놓았다.
            </p>
            <p>
              오늘 Hacker News에서는 "Claude Code나 Pi가 있는데 왜 굳이 Crush를 써야 하는가?"를 두고 94개의 댓글이 격돌했다. 답은 <code>Crush</code>의 두 가지 집착—<strong>어디서나 도는 순수 Go 정적 바이너리의 기동성</strong>과, <strong>에이전트와 인간이 한 화면·한 터미널 세션을 매끄럽게 공유하는 상호작용의 품격</strong>—에 있었다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>이제 진짜 터미널(Real terminals)이다.</strong> Crush도 그 터미널을 쓰고, 당신도 쓸 수 있으며, 둘이 <em>동시에</em> 같은 터미널을 쓸 수 있다. 에이전트가 막히면 키보드를 가로채 직접 입력한 뒤 다시 에이전트에게 넘겨라."
              </p>
              <small>— charmbracelet/crush v1.0.0 릴리스 노트 (2026-12-10)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "왜 또 하나의 하네스인가?"에 대한 Charm식 해답 — LSP·채널·핸드오버
            </h3>
            <p>
              단순한 LLM 채팅 CLI는 이제 차고 넘친다. 하지만 <code>Crush v1.0.0</code>이 기존 터미널 에이전트들과 궤를 달리하는 지점은 터미널을 '텍스트 로그 창'이 아닌 <strong>완전한 IDE·운영 조종석</strong>으로 다룬다는 데 있다.
            </p>
            <p>
              첫째, <code>Crush</code>는 사람이 코드를 짤 때처럼 <strong>언어 서버 프로토콜(LSP)</strong>에 직접 접속해 심볼 정의와 타입 오류를 컨텍스트로 끌어들인다. 둘째, <strong><code>Claude Channels</code> 호환 MCP 푸시</strong>를 지원해 사용자가 키보드를 두드리지 않아도 CI 실패나 웹훅 이벤트가 곧바로 세션 안으로 밀려들어 와 에이전트가 자율 대응한다. 셋째, <code>alt+m</code> 모드 선택기와 <code>ctrl+l</code> 모델 피커로 <strong>세션 맥락을 잃지 않은 채 대화 한가운데서 LLM을 갈아타고</strong>, Windows PowerShell·WSL·Android·FreeBSD·OpenBSD·NetBSD까지 단일 바이너리로 똑같이 작동한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Interactive Terminal Handover &amp; 연구 기반 Tail-Preserving Compaction
            </h3>
            <p>
              <code>v1.0.0</code> 릴리스가 내세운 두 가지 핵심 엔지니어링 진화는 에이전트 코딩의 만성 질환이던 '컨텍스트 망각'과 '대화형 CLI 먹통'을 정면 돌파한다:
            </p>
            <ul>
              <li><strong>실시간 대화형 터미널 핸드오버 (<code>terminal-handover</code>):</strong> 기존 에이전트들은 <code>vim</code>, 대화형 설치 마법사, <code>ssh</code> 프롬프트, 2FA 입력을 만나면 무한 타임아웃에 빠졌다. <code>Crush v1.0.0</code>은 실제 PTY(가상 터미널)를 TUI 안에 통합해, 에이전트가 실행한 대화형 프로세스에 사람이 즉시 키보드 제어권을 넘겨받아 암호나 선택지를 입력하고 다시 에이전트에게 제어권을 반환한다.</li>
              <li><strong>연구 기반 Tail-Preserving 컨텍스트 압축:</strong> 컨텍스트 창이 90%(<code>auto-summarize-threshold 90</code>)에 달하면 무작정 앞뒤를 날리는 대신, 최신 대화 꼬리(기본 15% 또는 <code>tail-tokens 40000</code>)는 <strong>한 글자도 손대지 않고 원문 그대로 보존</strong>하며 이전 구간만 요약하고 오래된 거대 도구 출력을 가지치기한다. 요약 카드 옆에는 전체 원문 트랜스크립트 파일이 남고, <code>observe-memory true</code>를 켜면 턴마다 소형 모델이 핵심 의사결정과 제약사항을 별도 기억으로 추출해 유지한다.</li>
              <li><strong><code>Catwalk</code> 오픈 모델 레지스트리 &amp; Bash 플러그인:</strong> 지원 모델 카탈로그는 커뮤니티가 PR로 함께 가꾸는 오픈 저장소 <code>charmbracelet/catwalk</code>에서 분리 관리하며, 복잡한 SDK 없이 Bash 스크립트만으로 새 프로바이더와 도구를 꽂는 플러그인 구조와 HTTP 서버 모드까지 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Charm Crush v1.0.0 정적 바이너리 &amp; 하이퍼/캣워크 생태계 구조</span>
                <span class="schematic-badge">Go Static Binary · Terminal Handover · FSL-1.1-MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Charm TUI &amp; Handover</div>
                  <div class="schematic-desc">
                    macOS · Linux · Windows · BSD · Android 지원<br>
                    <strong>대화형 PTY 핸드오버</strong> (인간 ↔ 에이전트 동시 제어)<br>
                    <code>alt+m</code> 모드 메뉴 &amp; <code>ctrl+l</code> 실시간 모델 스위칭
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Context &amp; Integrations</div>
                  <div class="schematic-desc">
                    <strong>Tail-Preserving 압축</strong> (최근 40k 토큰 원문 보존)<br>
                    <strong>LSP</strong> 심볼 추적 + <strong>MCP</strong> (http/stdio/sse) + Channels<br>
                    <code>observe-memory</code> 결정사항 추출 &amp; Bash 플러그인
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Catwalk &amp; Charm Hyper</div>
                  <div class="schematic-desc">
                    오픈 모델 목록 저장소 <strong>Catwalk</strong> 연동<br>
                    Anthropic · OpenAI · Gemini · Bedrock · 로컬 LLM<br>
                    공식 유료 백엔드 <strong>Hyper</strong> (오픈웨이트 + ZDR/GDPR)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal-square" class="showcase-icon"></i>
                <span class="showcase-title">공식 Crush 터미널 TUI 코딩 에이전트 실구동 데모 — charmbracelet/crush</span>
              </div>
              <img src="../assets/images/demo_crush.png" alt="Charmbracelet Crush v1.0.0 Terminal Coding Agent Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ charmbracelet/crush v1.0.0 공식 터미널 인터페이스 실화면. Charm 특유의 시인성 높은 TUI 레이아웃 위에서 다중 세션, LSP 컨텍스트, 실시간 도구 실행과 모드 전환을 수행한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: <code>FSL-1.1-MIT</code> 2년 시한부 오픈소스와 <code>Hyper</code> 추론 수익 모델
            </h3>
            <p>
              그동안 모든 라이브러리를 아낌없이 MIT로 풀어왔던 Charmbracelet이 주력 AI 제품 <code>Crush</code>에서 꺼내 든 비즈니스 카드는 매우 현실적이고 전략적이다:
            </p>
            <ul>
              <li><strong><code>FSL-1.1-MIT</code> (Functional Source License) 채택:</strong> GitHub API가 `NOASSERTION`으로 표시하는 <code>Crush</code>의 라이선스는 <strong>FSL-1.1-MIT</strong>다. 누구나 소스를 읽고 수정하고 사내·개인 업무에 무료로 쓸 수 있지만, <strong>경쟁 상용 제품·호스팅 서비스를 만드는 행위만 2년간 제한한 뒤 2년 후 자동으로 순수 MIT로 전환</strong>된다. <code>Crush</code>를 그대로 베껴 껍데기만 바꾼 경쟁 SaaS가 나오는 것을 막으면서도, 일정 기간 뒤에는 커뮤니티 공유 자산으로 환원하겠다는 타협점이다.</li>
              <li><strong>ZDR·GDPR 준수 공식 추론 서비스 <code>Hyper</code>:</strong> Charm은 클라이언트 구독료를 받는 대신, <code>Crush</code>에 최적화된 오픈웨이트 모델 추론 백엔드 <strong><code>Hyper</code>(<code>hyper.charm.land</code>)</strong>를 구독·선불제로 판매한다. 특히 데이터 보존 0(Zero Data Retention)과 GDPR 준수를 전면 내세워, 터미널 오픈소스로 팬덤을 모은 뒤 안전하고 빠른 공식 모델 API에서 지속 가능한 매출을 뽑아내는 선순환을 구축했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 무거운 IDE의 시대가 흔들릴수록, 터미널 장인의 손끝이 빛난다
            </h3>
            <p>
              브라우저 엔진을 통째로 띄우는 에디터들이 램을 몇 기가바이트씩 삼킬 때, 무료 오픈소스 CLI 장인들은 수십 년 묵은 터미널 위에서 가장 가볍고 빠르며 쾌적한 코딩 조종석을 조용히 완성해 냈다.
            </p>
            <p>
              <strong><code>charmbracelet/crush v1.0.0</code></strong>은 에이전트 도구가 꼭 무겁고 투박하거나 단일 모델 벤더에 종속될 필요가 없음을 증명한다. 오늘 밤 원격 SSH 서버나 가벼운 터미널 창 하나만 열어 두고도, 우리는 가장 세련된 오픈소스 코딩 에이전트와 키보드를 나란히 맞잡을 수 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=charmbracelet+crush+terminal+coding+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://crush.charm.land/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 문서 사이트 (crush.charm.land)
              </a>
              <a href="https://github.com/charmbracelet/crush" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
