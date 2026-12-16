# -*- coding: utf-8 -*-
# Story 2: Zaneris/passenger (TRENDING #2 - Cross-Platform Open-Source C#/.NET IDE)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] Zaneris/passenger                                 -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_passenger.jpg" alt="Passenger Open-Source C# and .NET IDE Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="bug" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★521 (총 ★1,863 · 포크 135) · C# / .NET 11 · MIT</span>
              <span class="platform-tag">Open-Source IDE</span>
              <span class="platform-tag">Zaneris / passenger</span>
            </div>

            <h2>Visual Studio와 Rider의 유료 장벽을 깨는 무료 오픈소스 .NET IDE의 등장 : <code>Zaneris/passenger</code></h2>

            <div class="article-subheadline">
              Windows·macOS·Linux 네이티브 Avalonia UI 위에 올라탄 <strong>0.27µs 타임트래블 스텝백 디버깅</strong>·Hot Reload·프로파일러·DB Deck·<code>--mcp-attach</code> AI 에이전트 IDE 제어
            </div>
            <p class="article-snippet">
              Visual Studio for Mac이 2024년 단종되고 JetBrains Rider의 상용 라이선스 부담이 커진 .NET 생태계에 묵직한 반란이 일어났습니다. 오늘 GitHub에서 하루 만에 <strong>+521스타</strong>를 쓸어 담은 <strong><code>Zaneris/passenger</code></strong>(<code>v0.5.7</code>)는 .NET 11과 C# 15·Avalonia 기반으로 Windows·macOS·Linux에서 동일하게 작동하는 완전 무료 MIT 오픈소스 IDE입니다. 단순한 경량 에디터가 아니라 <strong>호출당 0.27µs 오버헤드의 스텝백(Step-Back) 타임트래블 디버거</strong>, Hot Reload, EventPipe 프로파일러, DB Deck, 그리고 <code>--mcp-attach</code>를 통한 AI 에이전트 직접 구동까지 유료 엔터프라이즈 도구의 핵심 무기를 통째로 내장했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: "예외가 터진 뒤, 왜 시간을 거꾸로 되감아 볼 수 없을까?"
            </h3>
            <p>
              C#과 .NET 개발자에게 IDE 선택지는 오랫동안 기묘한 독과점 상태였다. Windows에서는 무거운 Visual Studio에 묶여야 했고, 2024년 8월 Visual Studio for Mac이 공식 은퇴한 뒤 macOS와 Linux 개발자들은 사실상 JetBrains Rider의 유료 구독이나 기능이 헐거운 VS Code C# Dev Kit(일부 디버깅/테스트 도구는 상용 라이선스 종속) 사이에서 타협해야 했다. 특히 타임트래블 디버깅, 메모리 힙 스냅샷 비교, 다중 Aspire 컨테이너 디버깅 같은 고급 무기는 언제나 고가 엔터프라이즈 플랜의 전유물이었다.
            </p>
            <p>
              오늘 하루에만 <strong>+521스타</strong>를 끌어올리며 개발자 커뮤니티를 발칵 뒤집은 <strong><code>Zaneris/passenger</code></strong>는 그 고정관념을 정면으로 부순다. 계정 로그인도, 라이선스 키도, 텔레메트리도 없는 순수 MIT 오픈소스 IDE인 <code>Passenger</code>는 프로그램이 처리되지 않은 예외(Unhandled Exception)로 멈춘 바로 그 화면에서 버튼 하나만 누르면 <strong>방금 예외를 던진 호출과 그 직전 메서드들의 인자·반환값 타임라인을 거꾸로 걸어 올라간다</strong>.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>유료 IDE나 고가 애드온에 갇혀 있던 도구들을 IDE 기본값으로 풀어놓았다.</strong> 계정 로그인도, 라이선스 키도, 텔레메트리도 없이, 첫 디버깅 세션부터 모든 호출을 기록해 예외 지점에서 그대로 과거로 걸어 들어갈 수 있다."
              </p>
              <small>— Zaneris/passenger 프로젝트 아키텍처 선언 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 단순 VS Code 포크가 아닌, .NET 11 + Roslyn + Avalonia 네이티브 풀스택 IDE
            </h3>
            <p>
              최근 등장하는 AI 에디터의 90%가 Electron 기반 VS Code 포크인 것과 달리, <code>Passenger</code>는 <strong>.NET 11 자체와 Avalonia UI로 바닥부터 새로 지은 네이티브 IDE</strong>다. 자체 내장 .NET 11 런타임 위에서 구동되며 C# 15의 최신 문법(유니온 타입 컬러링·디버거 값 표시, <code>with(...)</code> 컬렉션 식)은 물론 .NET 11의 런타임 <code>async</code> 디버깅까지 완벽히 추적한다. 비동기 <code>await</code>에서 Step Over를 누르면 어느 스레드에서 재개되든 정확히 다음 줄에 멈춘다.
            </p>
            <p>
              더 놀라운 점은 현업 엔지니어가 매일 부딪히는 주변 도구까지 단일 창에 녹여냈다는 사실이다. PostgreSQL·SQL Server·MySQL·SQLite·MongoDB·Redis·DynamoDB를 라이브 스키마 자동완성과 함께 단일 트랜잭션으로 편집하는 <strong>DB Deck</strong>, Avalonia·WPF·MAUI·WinForms 실시간 XAML 프리뷰와 Live Visual Tree, Compose·Dockerfile·.NET Aspire 멀티 서비스 동시 디버깅, Blazor WebAssembly 브라우저 디버깅, 그리고 Godot 4 C#/GDScript 게임 개발 통합까지 갖췄다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 0.27µs 호출 기록기 &amp; AI 에이전트용 <code>--mcp-attach</code>
            </h3>
            <p>
              <code>Passenger</code>가 경량 오픈소스이면서도 상용 IDE를 위협하는 기술적 해자를 뚫어낸 핵심 엔진은 세 가지 축으로 작동한다:
            </p>
            <ul>
              <li><strong>1) 0.27µs 인-프로세스 스텝백 기록기 + ICorDebug 디버거:</strong> SharpDbg와 ICorDebugSharp를 발전시킨 자체 디버거가 실행 중인 프로그램 내부에서 호출당 약 <strong>0.27마이크로초(µs)</strong>의 초저비용으로 인자·반환값·예외를 기록한다. 중단점에 걸리면 실행되지 않을 분기 코드를 회색으로 처리하고 스냅샷 포인트로 무중단 상태 수집까지 해낸다.</li>
              <li><strong>2) EventPipe 기반 샘플링 프로파일러 &amp; 힙 디프:</strong> 첫 명령어부터 혹은 실행 중 프로세스에 <code>Cmd+Opt+P</code>로 즉시 붙어(macOS에서도 별도 서명/개발자 권한 설정 불필요) 플레임 그래프, GC 할당량, 두 힙 스냅샷 간의 생존 객체 차이를 추적한다.</li>
              <li><strong>3) <code>--mcp-attach</code> &amp; <code>--mcp FOLDER</code> 에이전트 네이티브 제어:</strong> <code>Passenger</code>는 Claude Code·Codex·Copilot·Antigravity가 파일만 텍스트로 뒤지는 대신 <strong>IDE 자체를 사람처럼 조종</strong>하게 만든다. <code>--mcp-attach</code>는 열려 있는 IDE 창에 붙어 중단점 설정·변수 수정·Hot Reload·Avalonia/Godot UI 버튼 클릭까지 수행하며(모든 쓰기 도구마다 2분 타임아웃의 <code>Allow Once / Allow for This Session</code> 승인 게이트 작동), <code>--mcp FOLDER</code>는 헤드리스 백그라운드 모드로 자율 작업을 수행한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Zaneris/passenger v0.5.7 크로스플랫폼 IDE &amp; MCP 에이전트 엔진</span>
                <span class="schematic-badge">.NET 11 · Roslyn · ICorDebug · 0.27µs Step-Back · Avalonia</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Time-Travel &amp; Hot Reload</div>
                  <div class="schematic-desc">
                    <strong>호출당 0.27µs 인-프로세스 기록</strong><br>
                    예외 지점 역추적 &amp; 분기 미리보기<br>
                    실행 중 Hot Reload · Blazor/Aspire 디버깅
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Full-Stack Dev Workbench</div>
                  <div class="schematic-desc">
                    <strong>Roslyn + EventPipe 프로파일러</strong><br>
                    DB Deck(10+ DB) · N+1 SQL 탐지<br>
                    XAML Live Tree · Godot 4 C#/GDScript
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Human-Gated Agent MCP</div>
                  <div class="schematic-desc">
                    <strong><code>--mcp-attach</code> / <code>--mcp FOLDER</code></strong><br>
                    에이전트가 직접 빌드·디버깅·UI 클릭<br>
                    <code>Allow Once / Session</code> 승인 게이트
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 IDE 사이트 — Zaneris/passenger (passenger-ide.net)</span>
              </div>
              <img src="../assets/images/demo_passenger.png" alt="Passenger Official Cross-Platform C# and .NET IDE Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ Zaneris/passenger 공식 웹사이트 및 스텝백(Step-Back) 타임트래블 디버거·라이브 타임라인 실구동 화면. 예외가 발생한 코드 라인 아래에 원인과 호출 기록이 카드 형태로 즉시 펼쳐지며 Windows·macOS(Apple Silicon/Intel)·Linux에서 동일하게 작동한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: "Visual Studio 종속과 IDE 유료 라이선스 모델의 균열"
            </h3>
            <p>
              <code>Passenger</code>의 부상은 .NET 생태계뿐 아니라 상용 IDE 비즈니스 모델 전반에 묵직한 질문을 던진다. Microsoft는 Windows 전용 Visual Studio와 독점 C# Dev Kit 디버거 라이선스를 통해 플랫폼 종속을 유지해 왔고, JetBrains는 Rider 유료 구독으로 Mac/Linux 시장을 사실상 독점해 왔다. 특히 Visual Studio for Mac 종료 이후 macOS Apple Silicon에서 "제대로 된 무료 네이티브 .NET IDE"는 거대한 공백이었다.
            </p>
            <ul>
              <li><strong>MIT 라이선스의 상업적 파급력:</strong> 기업 개발팀 입장에서도 개인 개발자용 무료 라이선스 제한이나 원격 텔레메트리 규정을 걱정할 필요 없이, 사내 표준 C#/.NET 개발 환경과 CI/AI 에이전트 테스트 하네스로 <code>Passenger</code>를 자유롭게 배포·개조할 수 있다.</li>
              <li><strong>에이전트 시대의 IDE 재정의:</strong> 코드 자동완성만 잘하는 에디터는 이미 차고 넘친다. 이제 개발자와 AI 에이전트가 동시에 갈증을 느끼는 영역은 <strong>'실행 중 런타임 검증(디버깅·프로파일링·UI 인터랙션)'</strong>이다. <code>Passenger</code>가 에이전트에게 IDE의 눈과 손(<code>--mcp-attach</code>)을 열어준 것은 상용 IDE들이 아직 따라오지 못한 선제적 한 수다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 디버거도 프로파일러도, 그리고 에이전트의 작업실도 '모두의 공용 인프라'가 된다
            </h3>
            <p>
              좋은 개발 도구의 부재는 늘 특정 언어 생태계의 성장을 가로막는 보이지 않는 세금이었다. <code>Zaneris/passenger</code>는 "무료 오픈소스는 기능이 부족한 장난감"이라는 오랜 편견을 0.27µs 스텝백 디버깅과 멀티 컨테이너 Aspire 지원, 그리고 에이전트 MCP 제어로 정면 반박한다.
            </p>
            <p>
              당신이 다음에 C# 예외를 마주했을 때, 로그를 뒤지며 추측하는 대신 코드의 시간을 거꾸로 돌릴 자유가 이제 누구에게나 무료로 열렸다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Passenger+open+source+C%23+.NET+IDE+Zaneris" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://passenger-ide.net/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (passenger-ide.net)
              </a>
              <a href="https://github.com/Zaneris/passenger" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
