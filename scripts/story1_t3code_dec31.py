# -*- coding: utf-8 -*-
# Story 1: pingdotgg/t3code (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] pingdotgg/t3code : COVER STORY                    -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_t3code_dec31.jpg" alt="T3 Code Coding Agent Control Plane Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 일간 +1,464★ (누적 ★118,377 · MIT · v0.1.18)</span>
              <span class="platform-tag">TypeScript / Desktop · Web · iOS · Android</span>
              <span class="platform-tag">pingdotgg / t3code</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"책상 앞에서 Claude Code를 깨우고, 지하철에서 폰으로 커맨드를 승인한다" : 코딩 에이전트 제어 평면의 표준 <code>T3 Code</code></span>
            </h2>

            <div class="article-subheadline">
              내 PC 위 로컬 에이전트(Claude·Codex 등)를 단일 이벤트 소싱 허브로 통합 — 데스크톱 앱과 <code>t3</code> CLI, 웹(<code>app.t3.codes</code>), iOS·Android 네이티브 앱으로 잇는 오픈소스 제어 평면
            </div>
            <p class="article-snippet">
              오늘 GitHub Trending 최상위권(일간 <strong>+1,464스타</strong>, 누적 <strong>118,377스타</strong>)을 점령한 <strong><code>pingdotgg/t3code</code></strong>는 개발자가 터미널 창 열 개를 띄워 놓고 에이전트 승인 프롬프트를 기다리던 시대를 끝냅니다. 자신의 기존 AI 구독이나 API 키를 그대로 쓴 채, 책상 위 워크스테이션에서 실행되는 코딩 에이전트 스레드들을 하나의 빠른 제어 평면(Control Plane)에 올리고, 자리를 비운 사이 스마트폰 앱에서 실시간 파일 변경과 셸 명령 승인을 원격으로 완결짓습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 의자에서 일어나는 순간 멈춰 서던 '로컬 터미널 에이전트'의 한계
            </h3>
            <p>
              2026년 연말, 소프트웨어 엔지니어의 하루는 코드를 직접 타이핑하는 시간보다 Claude Code나 Codex CLI 같은 자율 에이전트가 테스트 스위트를 돌리고 리팩토링 브랜치를 깎아내는 동안 다음 판단을 내려주는 시간으로 재편되었다. 하지만 이 워크플로우에는 치명적인 물리적 족쇄가 채워져 있었다. 에이전트가 위험한 <code>rm</code> 명령이나 데이터베이스 마이그레이션 직전 "계속 실행할까요?(Approve)"라고 멈춰 서는 순간, 로컬 맥북 앞을 떠난 개발자는 아무것도 할 수 없기 때문이다.
            </p>
            <p>
              SSH 터미널을 억지로 모바일 화면에 띄워 TUI 줄바꿈과 싸우거나, 사내 코드베이스를 클라우드 샌드박스 SaaS에 통째로 넘기길 거부하던 개발자들에게 <strong><code>pingdotgg/t3code</code></strong>(<code>v0.1.18</code>)는 전혀 다른 해답을 제시한다. 에이전트 실행 자체는 내 컴퓨터(또는 사내 워크스테이션)의 로컬 환경에서 그대로 돌리되, 그 위를 감싸는 <strong>제어 평면(Control Plane)</strong>만을 데스크톱·웹·iOS·Android로 해방시킨 것이다. 사무실 모니터에서 Claude Code 스레드를 열어 아키텍처를 지시하고, 점심을 먹으러 나가며 폰으로 Codex가 제안한 패치를 승인하는 풍경이 단 한 줄의 <code>npx t3@latest</code>로 열린다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>T3 Code는 당신의 머신 위에서 코딩 에이전트들을 실행하고 하나의 빠른 인터페이스로 묶어준다. 책상에서 스레드를 시작하고, 다음 단계는 폰에서 승인하라.</strong>"
              </p>
              <small>— pingdotgg/t3code 공식 아키텍처 선언 및 README</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 개발자들은 IDE가 아니라 '에이전트 제어 평면'으로 몰려가는가
            </h3>
            <p>
              불과 1년 전만 해도 시장은 VS Code 포크 경쟁에 매몰되어 있었다. 그러나 오늘 <code>T3 Code</code>가 11만 8천 스타의 거대한 생태계로 성장하고, 커뮤니티에서 전용 스레드 보드(<code>threadwall</code>)나 멀티-에이전트 킷(<code>t3-teamkit</code>)까지 파생되는 이유는 명확하다. 코딩 에이전트가 파일 편집기 안에서 보조를 맞추는 부조종사(Copilot)에서, 백그라운드에서 독립적으로 PR을 생성하는 <strong>비동기 작업자(Worker)</strong>로 변모했기 때문이다.
            </p>
            <p>
              비동기 작업자를 다루는 데 필요한 것은 구문 강조(Syntax Highlighting)가 아니라 <strong>상태 머신, 권한 게이팅, 체크포인트 롤백, 그리고 멀티 호스트 오케스트레이션</strong>이다. <code>T3 Code</code>는 사용자의 기존 구독(Claude/OpenAI 등)이나 개인 API 키를 중개 수수료 없이 그대로 활용하면서, 데스크톱·웹 브라우저(<code>app.t3.codes</code>)·모바일 앱이 <code>T3 Connect</code>를 통해 로컬 호스트와 안전한 암호화 채널로 연결되는 구조를 오픈소스(MIT)로 완성했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 내구성 있는 의도 커밋과 레인 격리 오케스트레이션
            </h3>
            <p>
              <code>T3 Code</code>의 내부 아키텍처 문서(<code>01_architecture.md</code>)를 열어보면, 단순한 웹소켓 래퍼가 아니라 분산 시스템 수준의 견고한 상태 엔진이 자리 잡고 있음을 알 수 있다:
            </p>
            <ul>
              <li><strong>1) 소유 호스트 실행 원칙 &amp; 내구성 의도 커밋(Durable Intent):</strong> 데스크톱 앱이 로컬 서버를 번들링하더라도 실제 작업은 항상 해당 환경을 소유한 호스트에서 실행된다. 클라이언트 선호 설정은 로컬에 남기고, 명령 승인(Ack)은 <code>EventSink</code>가 이벤트·프로젝션·영수증·아웃박스(Outbox)를 원자적으로 커밋한 뒤에야 통지하여 네트워크 단절 시에도 상태 불일치가 발생하지 않는다.</li>
              <li><strong>2) 스레드별 레인 순서 보장과 행(Hang) 격리:</strong> <code>EffectWorker</code>는 스레드 단위로 실행 순서를 엄격히 보존하되, 특정 프로바이더 프로세스가 응답 없이 멈추더라도(Hung) 전체 <code>Stop</code>이나 정리(Cleanup) 흐름이 블로킹되지 않도록 격리한다. 재시작 시 유실된 프로세스 이펙트는 즉시 안전하게 회수한다.</li>
              <li><strong>3) 비파괴 체크포인트 &amp; <code>T3 Connect</code> 다중 기기 페어링:</strong> 에이전트 턴이 끝나고 서버가 체크포인트 커밋을 완료하기 전까지 리더는 대기 상태가 되며, 체크포인트는 사용자의 작업 브랜치를 오염시키지 않는 별도 영역에 격리된다. 또한 <code>t3 connect --for &lt;email&gt;</code> 명령과 터미널 인증 코드 대조를 통해 헤드리스 리눅스 서버나 원격 워크스테이션까지 모바일 앱에 안전하게 편입시킨다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">T3 Code 이벤트 소싱 제어 평면 &amp; 멀티-디바이스 원격 승인 파이프라인</span>
                <span class="schematic-badge">MIT Open Source · v0.1.18 · Local-First Control Plane</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Device Control UI</div>
                  <div class="schematic-desc">
                    <strong>Desktop · Web · iOS · Android</strong><br>
                    <code>app.t3.codes</code> &amp; 네이티브 모바일 승인<br>
                    코드 확인 기반 <code>T3 Connect</code> 호스트 페어링
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Orchestration v2 Core</div>
                  <div class="schematic-desc">
                    <strong><code>EventSink</code> &amp; <code>EffectWorker</code></strong><br>
                    이벤트·프로젝션·아웃박스 원자적 커밋<br>
                    브랜치 비오염 체크포인트 &amp; 행(Hang) 격리
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Local Agent Providers</div>
                  <div class="schematic-desc">
                    <strong>Claude Code · Codex · Outside Agents</strong><br>
                    사용자 기존 구독/API 키 직접 실행<br>
                    로컬 <code>t3</code> 데몬 · 백그라운드 트레이 상주
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="smartphone" class="showcase-icon"></i>
                <span class="showcase-title">공식 멀티-플랫폼 제어 평면 &amp; 모바일 원격 승인 데모 — T3 Code</span>
              </div>
              <img src="../assets/images/demo_t3code_dec31.png" alt="T3 Code official website and desktop-to-mobile coding agent control interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>t3.codes</code> 공식 포털 및 데스크톱·모바일 연동 화면. 로컬 맥/리눅스 워크스테이션에서 실행 중인 Claude Code 스레드 결과를 확인하고, iOS/Android 앱에서 Codex의 셸 명령 권한을 원터치로 승인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자와 상표권 경계: '코드의 자유'와 '브랜드 통제'의 분리
            </h3>
            <p>
              <code>T3 Code</code>는 원격 에이전트 관제를 월 수십 달러의 클라우드 구독 모델로 가두려던 기존 AI 코딩 스타트업들의 해자를 정면으로 위협한다. 소스코드 전체가 MIT 라이선스로 열려 있는 데다, 무료 <code>t3</code> 바이너리와 오픈 프로토콜만으로 사내 개발 서버부터 개인 iPhone까지 연결되기 때문이다.
            </p>
            <ul>
              <li><strong>흥미로운 MIT + TRADEMARK.md 이중 전략:</strong> T3 Tools, Inc.는 소스코드에는 제약 없는 MIT 라이선스를 부여하면서도, <code>TRADEMARK.md</code>를 통해 "MIT는 코드에만 적용되며 <code>T3 Code</code> 명칭·로고·트레이드 드레스를 공식 앱인 것처럼 오인하게 만드는 포크나 앱스토어 재배포에는 법적 조치를 취한다"고 선을 그었다. 오픈소스 생태계의 확산 속도를 극대화하되 공식 네트워크(<code>T3 Connect</code>)와 브랜드 신뢰도를 지키는 현대적 오픈코어 거버넌스의 단면이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "키보드를 떠난 순간에도 개발은 계속된다"
            </h3>
            <p>
              한때 개발자의 생산성은 모니터 앞에 앉아 있는 물리적 시간에 비례했다. 그러나 자율 코딩 에이전트 시대의 생산성은 <strong>'인간의 의사결정 병목을 얼마나 가볍고 안전하게 해소하느냐'</strong>에 달려 있다.
            </p>
            <p>
              <strong><code>T3 Code</code></strong>는 에이전트에게 권한을 전부 내어주는 무모한 자동화도, 화면 앞에 묶여 있는 수동 감시도 거부한다. 코드 실행은 내 머신에 두고, 통제권만 주머니 속으로 옮겨온 이 영리한 제어 평면이 2027년 개발자 워크플로우의 새로운 기본값이 되고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=T3+Code+pingdotgg+coding+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://t3.codes" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 사이트 &amp; 웹 앱 체험
              </a>
              <a href="https://github.com/pingdotgg/t3code" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
