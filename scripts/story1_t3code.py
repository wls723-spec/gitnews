# -*- coding: utf-8 -*-
# Story 1: pingdotgg/t3code (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] pingdotgg/t3code : COVER STORY                    -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_t3code.jpg" alt="T3 Code Open-Source Control Plane for Coding Agents Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★1,216 (총 ★95,855) · MIT · v0.1.15</span>
              <span class="platform-tag">GitHub Trending #1</span>
              <span class="platform-tag">pingdotgg / t3code</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"책상에서 Claude Code를 띄우고, 지하철에서 스마트폰으로 다음 커밋을 승인한다" — 모든 코딩 에이전트를 단일 원격 관제실로 묶은 <code>T3 Code</code></span>
            </h2>

            <div class="article-subheadline">
              구독 토큰 재판매 없이 로컬 머신의 Claude Code·Codex·OpenCode·Antigravity·ACP 에이전트를 타입드 RPC로 제어하는 MIT 오픈소스 컨트롤 플레인
            </div>
            <p class="article-snippet">
              코딩 에이전트가 터미널에 갇혀 있는 한, 개발자는 자리에 앉아 권한 승인 프롬프트를 기다리는 '인간 인터럽트 핸들러' 신세를 면하기 어렵습니다. 누적 스타 <strong>95,855개</strong>(오늘 <strong>+1,216개</strong>, 포크 <strong>16,329회</strong>)를 돌파한 <strong><code>pingdotgg/t3code</code></strong>는 데스크톱·웹·iOS/Android 앱을 하나의 내구 서버와 Git worktree 파이프라인으로 연결해, 어느 기기에서나 에이전트 스레드를 이어받고 모델을 교체하며 PR까지 단번에 밀어 넣는 개방형 표준 컨트롤 플레인을 구축했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 터미널의 고독한 에이전트에서 '주머니 속 관제실'로
            </h3>
            <p>
              개발자가 노트북 앞에서 <code>Claude Code</code>에게 대규모 리팩토링 스레드를 던져놓고 자리를 비우는 순간, 작업은 곧장 <code>Allow bash command?</code> 승인 대기 상태에서 멈춰 선다. 반대로 사내 워크스테이션에 <code>Codex</code>를 돌려놓고 이동 중 <code>OpenCode</code>나 <code>Antigravity</code>로 바통을 넘기고 싶어도, 각 도구는 저마다의 세션 파일과 터미널 프로세스 안에 고립되어 있었다.
            </p>
            <p>
              오늘 GitHub TypeScript 트렌딩 최상단과 전체 피드를 장악한 <strong><code>pingdotgg/t3code</code></strong>(<code>v0.1.15</code>)는 바로 이 파편화된 에이전트 실행 환경을 단일 <strong>오픈소스 컨트롤 플레인</strong>으로 통합한다. <code>curl -fsSL https://t3.codes/install.sh | sh</code> 또는 <code>npx t3@latest</code>로 내 컴퓨터에 <code>t3</code> 서버를 띄우는 순간, 책상 위 데스크톱 앱과 브라우저(<code>app.t3.codes</code>), 그리고 주머니 속 iOS·Android 앱이 모두 동일한 실시간 스레드와 터미널·Git diff 상태를 공유한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신의 구독을 그대로 쓴다.</strong> <code>T3 Code</code>는 토큰을 재판매하지 않는다. 이미 로그인된 에이전트를 구동할 뿐이다. 스레드 도중에 모델을 바꾸고, Claude가 Codex에게 작업을 넘기게 하라."
              </p>
              <small>— pingdotgg / t3code 공식 아키텍처 &amp; README 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '에이전트 UI 래퍼'가 아니라 '환경 소유권 경계'가 핵심인가
            </h3>
            <p>
              시중에는 이미 Codex 데스크톱 앱, Claude Desktop, Conductor, Cursor Glass 같은 화려한 에이전트 클라이언트들이 존재한다. 하지만 대부분은 특정 벤더의 클라우드 샌드박스나 단일 모델 종속성에 묶여 있거나, 모바일·원격 워크스테이션 환경에서 로컬 파일시스템과 Git worktree를 안전하게 넘나드는 데 한계를 드러냈다.
            </p>
            <p>
              <code>T3 Code</code>의 설계 철학은 <strong>실행 환경의 주권 분리</strong>에 있다. 아키텍처 문서(<code>01_architecture.md</code>)가 못 박은 대원칙처럼, 원격 클라이언트는 결코 자신의 파일시스템이나 자격 증명을 서버에 덮어쓰지 못한다. 실제 프로바이더 프로세스, 터미널, Git worktree, 체크포인트, 내구성 상태는 오직 작업 공간을 소유한 호스트 서버(<code>apps/server</code>)가 쥐고, 웹·데스크톱·모바일 클라이언트는 인증된 타입드 RPC 계약을 통해서만 상태를 구독하고 명령을 승인한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 4계층 소유권 경계와 ACP 다중 프로바이더 오케스트레이션
            </h3>
            <p>
              드롭된 프레임 하나조차 버그로 취급하는 <code>T3 Code</code>의 고성능 원격 제어 파이프라인은 4개의 명확한 모듈 경계 위에서 작동한다:
            </p>
            <ul>
              <li><strong><code>apps/server</code> (내구 실행 &amp; Git Worktree 엔진):</strong> 각 에이전트 스레드마다 독립된 Git worktree를 할당해 병렬 작업 충돌을 원천 차단한다. 터미널 PTY, 체크포인트 스냅샷, 파일시스템 감시와 프로바이더 자식 프로세스를 모두 서버가 전담한다.</li>
              <li><strong><code>packages/contracts</code> (버전 독립 타입드 와이어 경계):</strong> 서로 다른 버전으로 배포되는 모바일·웹 앱과 호스트 서버가 깨지지 않도록 엄격한 타입드 RPC 계약을 강제한다. 구독 채널은 클라이언트가 현재 화면에 필요한 상태만 선별 전송해 모바일 네트워크에서도 즉각 반응한다.</li>
              <li><strong><code>packages/client-runtime</code> (크로스 플랫폼 도메인 상태 동기화):</strong> 데스크톱, 웹, iOS/Android가 재연결 로직과 멀티 환경 상태 머신을 완전히 공유하므로 네트워크가 끊겼다 붙어도 실행 맥락이 어긋나지 않는다.</li>
              <li><strong><code>packages/provider-*</code> &amp; ACP 어댑터:</strong> Claude Code, Codex, OpenCode, Grok Build, Antigravity, Kiro, Pi, Muse Code, fx 및 모든 ACP(Agent Client Protocol) 호환 에이전트를 단일 능력(capability) 추상화 뒤로 숨겨, 스레드 중간에 에이전트와 모델을 자유롭게 핸드오프한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">T3 Code 원격 에이전트 컨트롤 플레인 (Desktop / Web / Mobile → Host Server)</span>
                <span class="schematic-badge">MIT · Typed RPC · Tailscale / T3 Connect · ACP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Surface Client</div>
                  <div class="schematic-desc">
                    Desktop · Web (<code>app.t3.codes</code>) · iOS/Android<br>
                    <strong>client-runtime</strong>으로 재연결·도메인 상태 공유<br>
                    로컬 LAN · Tailscale · <strong>T3 Connect</strong> 암호화 접속
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Contracts &amp; Host Server</div>
                  <div class="schematic-desc">
                    <strong>packages/contracts</strong> 타입드 RPC 경계<br>
                    <code>apps/server</code>가 파일시스템·자격증명·체크포인트 독점<br>
                    스레드별 격리된 <strong>Git Worktree</strong> &amp; Diff/PR 원클릭
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Provider &amp; ACP Mesh</div>
                  <div class="schematic-desc">
                    <code>packages/provider-*</code> 어댑터 계층<br>
                    Claude Code · Codex · OpenCode · Antigravity · ACP<br>
                    <strong>대화 도중 모델/에이전트 핸드오프</strong> 무중단 실행
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor-smartphone" class="showcase-icon"></i>
                <span class="showcase-title">공식 멀티 디바이스 컨트롤 플레인 실화면 — T3 Code (Desktop + Mobile)</span>
              </div>
              <img src="../assets/images/demo_t3code.png" alt="T3 Code Desktop and Mobile Remote Agent Approval Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ pingdotgg/t3code 공식 데스크톱 및 모바일 연동 인터페이스 실화면. 데스크톱에서 실행된 Claude 스레드와 동일한 세션 상태에서 모바일 앱으로 Codex의 다음 명령 실행을 즉시 승인·제어하는 모습을 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: "아무것도 팔지 않는다"는 전략과 MIT + 상표권 방어선
            </h3>
            <p>
              <code>T3 Code</code>가 빅테크의 폐쇄형 에이전트 IDE와 갈라서는 지점은 <strong>무과금 중립성과 정교한 라이선스 분리</strong>에 있다:
            </p>
            <ul>
              <li><strong>API 마크업 없는 순수 오케스트레이션 해자:</strong> 대부분의 상용 AI 코딩 플랫폼은 토큰 과금 마진이나 월 구독 락인(lock-in)에 의존한다. 반면 <code>T3 Code</code>는 사용자의 기존 Claude/Codex/Gemini 구독 세션을 그대로 구동하며, 중계 수수료나 강제 클라우드를 끼워 넣지 않는다. 이 중립성 덕분에 특정 모델 벤더가 새 CLI를 내놓을 때마다 오히려 <code>T3 Code</code>의 컨트롤 플레인 가치가 커지는 역설적 네트워크 효과가 작동한다.</li>
              <li><strong>MIT 소스 개방과 <code>TRADEMARK.md</code> 브랜드 경계:</strong> 9만 5천 스타와 1만 6천 포크가 쏟아진 가운데, 프로젝트는 소스 코드를 100% <strong>MIT 라이선스</strong>로 개방하되 <code>TRADEMARK.md</code>를 통해 'T3 Code' 명칭·워드마크·앱 아이콘 등 상표권(T3 Tools, Inc.)은 철저히 분리했다. 누구나 소스를 포크해 자체 도구를 만들 수 있지만, 사칭 앱이나 비공식 스토어 패키징에는 법적 대응을 불사하겠다는 현대 오픈소스 거버넌스의 모범적 방어선이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 모델 전쟁이 격화될수록, 승자는 '가장 좋은 관제탑'을 쥔 쪽이다
            </h3>
            <p>
              어제의 최강 코딩 모델이 내일 아침 새로운 버전으로 교체되는 시대, 개발자가 진짜로 갈망하는 것은 특정 벤더에 종속된 닫힌 에디터가 아니라 모든 에이전트를 내 머신 위에서 자유롭게 지휘할 수 있는 표준 조종석이다.
            </p>
            <p>
              <strong><code>pingdotgg/t3code</code></strong>는 데스크톱과 모바일, 로컬 터미널과 원격 워크스테이션 사이의 장벽을 허물며 <strong>에이전트 시대의 공용 컨트롤 플레인</strong>이 어떤 모습이어야 하는지 실증했다. 오늘 밤 자리에 앉아 시작한 에이전트 작업의 마지막 PR 승인 버튼은, 이제 출근길 전철 안 당신의 손끝에서 눌린다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=t3+code+pingdotgg+coding+agents+remote" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://t3.codes/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (t3.codes)
              </a>
              <a href="https://github.com/pingdotgg/t3code" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
