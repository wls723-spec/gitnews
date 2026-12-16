# -*- coding: utf-8 -*-
# Story 3: ardia-browser/ardia (TRENDING RUST - Open-Source Arc+Dia Chromium Browser with Agent CLI)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] ardia-browser/ardia                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_ardia.jpg" alt="Ardia Open-Source Chromium Browser with Agent CLI Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="compass" style="width:12px;height:12px;fill:#fff;"></i> TRENDING RUST</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★166 (총 ★4,455 · 포크 586) · Rust / Chromium 159 · GPL-3.0</span>
              <span class="platform-tag">Open Browser</span>
              <span class="platform-tag">ardia-browser / ardia</span>
            </div>

            <h2>"내장 AI 강요는 사양합니다, 내 에이전트는 내가 고른다" — Arc·Dia의 미학을 계승한 오픈소스 브라우저 : <code>Ardia</code></h2>

            <div class="article-subheadline">
              Chromium 159 디구글링 빌드 · uBlock Origin 완전 내장 · iCloud E2EE 동기화 · 그리고 Claude Code/Codex 토큰을 최대 절반으로 줄인 <code>ardia</code> CLI
            </div>
            <p class="article-snippet">
              Arc 브라우저의 사실상 유지보수 전환과 후속작 Dia의 폐쇄적 AI 구독 모델에 지친 파워 유저들이 대거 이동하고 있습니다. 오늘 Rust 트렌딩 상위권에 오른 <strong><code>ardia-browser/ardia</code></strong>(<code>v0.2.51</code>, 총 <strong>4,455스타</strong>)는 WebKit이나 Electron이 아닌 <strong>진짜 Chromium 159</strong> 엔진 위에서 구글 텔레메트리를 도려내고, Arc의 수직 사이드바·3분할 뷰·프로필 테마와 <strong>풀버전 uBlock Origin</strong>을 기본 내장한 GPL-3.0 오픈소스 브라우저입니다. 특히 내장 챗봇 구독을 끼워 파는 대신 <code>ardia browse</code>·<code>ardia computer</code> CLI를 열어, 내가 이미 쓰는 Claude Code·Codex를 꽂아 최소 토큰으로 웹을 자동화하게 설계했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 사랑받던 브라우저가 AI 챗봇으로 돌변했을 때, 유저들은 출구를 찾았다
            </h3>
            <p>
              수직 탭과 우아한 사이드바로 전 세계 개발자·디자이너의 열광적 지지를 받았던 Arc 브라우저가 사실상 개발 정체 국면에 접어들고, 제작사 The Browser Company가 'AI 네이티브 브라우저' Dia로 방향을 틀자 커뮤니티에는 깊은 배신감과 공백이 남았다. 사용자는 웹 서핑을 방해하지 않는 깨끗한 공간과 분할 화면, 강력한 광고 차단을 원했지, 브라우저 창 한쪽을 차지하며 별도 요금제를 요구하는 폐쇄형 AI 사이드바를 원한 것이 아니었다.
            </p>
            <p>
              오늘 GitHub Rust 트렌딩에서 뜨거운 호응을 얻고 있는 <strong><code>ardia-browser/ardia</code></strong>는 README 첫 줄부터 그 정서를 대변하는 한 마디를 내걸었다. <em>"Touch grass. Arc's sidebar and Dia's polish on real Chromium. Zero built-in AI — bring your own agent with <code>ardia</code> CLI."</em> macOS(Apple 공증 DMG·Intel 포함), Windows(x64/Arm64), Linux(Arch·Debian·Ubuntu·Fedora·Flatpak·AppImage), iPhone(TestFlight), Android(APK)까지 전 플랫폼을 아우르는 이 오픈소스 브라우저는 "브라우저는 중립적 실행 플랫폼이어야 한다"는 원칙을 코드로 증명하고 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>브라우저 내부에 특정 AI 모델과 과금 체계를 박아 넣지 않았다.</strong> 대신 <code>ardia</code> CLI 플러그인을 켜면 당신이 이미 쓰는 Claude Code와 Codex가 기존 로그인 세션 그대로, 가장 적은 토큰으로 브라우저를 제어한다."
              </p>
              <small>— Ardia 브라우저 아키텍처 &amp; CLI 설계 철학 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '디구글링 Chromium 159 + uBlock Origin + iCloud 동기화' 조합인가
            </h3>
            <p>
              시중의 수많은 대안 브라우저들은 두 가지 함정 중 하나에 빠지곤 했다. WebKit/Electron 기반이라 Chrome DevTools와 확장 프로그램 호환성이 깨지거나, Chromium을 쓰면서도 구글 백그라운드 핑(Ping)과 자체 클라우드 계정 가입을 강요하는 문제다. <code>Ardia</code>는 이 딜레마를 정공법으로 돌파했다. Chrome 자체 프레임워크 기반 <strong>Chromium 159</strong>를 직접 빌드해 Google 백그라운드 텔레메트리를 컴파일 단계에서 제거하고, Chromium이 기본으로 빼두는 <strong>H.264/AAC 코덱</strong>까지 포함시켰다.
            </p>
            <p>
              여기에 Chrome Web Store 확장 생태계가 100% 그대로 동작하면서도, 별도 설정 없이 <strong>쿠키 배너 차단까지 포함된 풀버전 uBlock Origin</strong>이 기본 탑재된다. 더 인상적인 것은 동기화 방식이다. <code>Ardia</code>는 중앙 서버를 운영하며 사용자 브라우징 기록을 수집하는 대신, 사용자 개인의 <strong>iCloud Drive 폴더에 종단간 암호화(E2EE)로 북마크·확장·공간을 동기화</strong>한다. 유휴 탭 1개 기준 CPU 점유율 0.5% 미만, 최근 5개 이후 백그라운드 탭 자동 동결 및 30분 후 절전 처리까지 실사용 디테일을 빠짐없이 챙겼다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 144회 벤치마크로 입증된 <code>ardia browse</code> 토큰 최적화
            </h3>
            <p>
              <code>Ardia</code>가 단순한 'Arc 복제품'을 넘어 2026년 말 에이전트 시대의 표준 브라우저로 주목받는 결정적 이유는 <strong>Command Line 플러그인(<code>~/.local/bin/ardia</code>)</strong>의 효율성에 있다:
            </p>
            <ul>
              <li><strong>1) <code>ardia browse script</code> &amp; 백그라운드 CDP 실행:</strong> 매 클릭마다 거대한 DOM 트리와 스크린샷을 통째로 LLM 컨텍스트에 들이붓는 기존 MCP 브라우저 방식과 달리, 에이전트가 <code>withTab('...', p => ...)</code> 형태의 짧은 JavaScript/CDP 스크립트를 한 번에 던져 여러 페이지를 백그라운드 임시 탭에서 비교·추출하고 작업이 끝나면 탭을 자동 정리한다.</li>
              <li><strong>2) 실측 144회 벤치마크 압승:</strong> 2026년 11월 7일 8종 로컬 웹 앱(캘린더·지출·리서치·예약·쇼핑·그리드·칸반·멀티탭)을 대상으로 진행한 144회 동일 프롬프트 테스트에서, <strong>Codex(GPT-6.1 Sol)</strong> 기준 <code>Ardia</code>는 총 <strong>3.66M 토큰(전원 통과)</strong>을 소모해 <code>Aside</code>(4.93M·지출 태스크 1/3만 통과)와 <code>OpenCode Browse</code>(7.59M)를 압도했다. <strong>Claude Code(Opus 5.5)</strong> 기준에서도 <strong>5.00M 토큰</strong>으로 <code>Aside</code>(6.01M)·<code>OpenCode</code>(8.47M)보다 최대 41% 적은 토큰으로 전 과제를 통과했다.</li>
              <li><strong>3) <code>ardia computer</code> 하이브리드 제어 &amp; 승인 게이트:</strong> 브라우저를 넘어 Terminal·Finder·Mail·Calendar 같은 네이티브 Mac 앱까지 연계해야 할 때는 <code>ardia computer</code>로 매끄럽게 확장되며, 서드파티 프로그램이 브라우저 제어권을 요청할 때는 반드시 사용자 승인을 거치고 상단 <code>Stop</code> 버튼으로 즉시 세션을 끊을 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">ardia-browser/ardia v0.2.51 아키텍처 및 에이전트 CLI 제어 구조</span>
                <span class="schematic-badge">Chromium 159 · uBlock Origin · iCloud E2EE · 3.66M Token Bench</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Clean Chromium Core</div>
                  <div class="schematic-desc">
                    <strong>De-Googled Chromium 159</strong><br>
                    풀버전 uBlock Origin 기본 내장<br>
                    H.264/AAC 코덱 · 백그라운드 탭 절전
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Arc-Grade Workspace UI</div>
                  <div class="schematic-desc">
                    <strong>수직 사이드바 · 최대 3분할 창</strong><br>
                    그라데이션 테마 · Little Ardia 팝업<br>
                    Arc/Dia/Chrome 원클릭 이주 &amp; E2EE 동기화
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Bring-Your-Own Agent CLI</div>
                  <div class="schematic-desc">
                    <strong><code>ardia browse</code> + <code>ardia computer</code></strong><br>
                    기존 프로필 로그인 세션 백그라운드 재사용<br>
                    Codex 3.66M · Claude 5.00M 초절약 실행
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout" class="showcase-icon"></i>
                <span class="showcase-title">공식 브라우저 데모 — ardia-browser/ardia (ardia.dev)</span>
              </div>
              <img src="../assets/images/demo_ardia.png" alt="Ardia Browser Official Website and Workspace Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ Ardia 공식 웹사이트 및 데스크톱 UI 실구동 화면. 상단 툴바를 없애고 수직 사이드바로 주소창·고정 타일·프로필을 통합했으며, 드래그만으로 최대 3개 분할 창과 플로팅 PiP, 그리고 터미널 기반 CLI 에이전트 연결을 제공한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: AI 브라우저의 '번들링 독점' vs 오픈소스 중립성
            </h3>
            <p>
              2026년 들어 Chrome의 Gemini 내장, OpenAI의 브라우저/Skydive 공세, Perplexity Comet, TBC의 Dia까지 거의 모든 상용 브라우저가 <strong>"자사 AI 구독을 팔기 위한 트로이 목마"</strong>로 변모하고 있다. 문제는 브라우저 벤더가 자사 에이전트에만 특권적 DOM·세션 접근을 허용하고 외부 CLI/에이전트는 막아 버리는 순간, 사용자는 원치 않는 모델 구독료와 프라이버시 수집을 동시에 강요받게 된다는 점이다.
            </p>
            <ul>
              <li><strong>GPL-3.0 카피레프트의 방패:</strong> <code>Ardia</code>가 GPL-3.0 라이선스를 선택한 것은 의미심장하다. 누군가 이 코드를 가져다 상용 폐쇄형 AI 브라우저로 포장해 다시 사용자를 가두려 할 경우, 모든 수정 소스를 공개해야만 한다. 광고 차단(uBlock Origin) 역시 Manifest V3 압박에 휘둘리지 않고 브라우저 자체 수준에서 수호된다.</li>
              <li><strong>단일 모델 종속 없는 "Zero Built-in AI"의 역설적 경쟁력:</strong> 브라우저 자체에 LLM을 넣지 않았기 때문에 <code>Ardia</code>는 모델 유지비도, 서버 비용도, API 키 관리 부담도 없다. 사용자가 오늘 Claude Code를 쓰다가 내일 Codex나 로컬 오픈 모델로 갈아타도 브라우저는 그대로 남는다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 가장 훌륭한 AI 브라우저는 '자체 AI가 없는 브라우저'다
            </h3>
            <p>
              자동차가 내장 음악 스트리밍 구독을 강요하지 않고 표준 Bluetooth/CarPlay만 열어주듯, 웹 브라우저 역시 특정 AI 기업의 영업 창구가 아니라 사용자가 선택한 도구가 가장 빠르고 안전하게 달릴 수 있는 도로여야 한다.
            </p>
            <p>
              <code>Ardia</code>는 우리가 Arc에게서 사랑했던 깔끔한 작업 공간과, Chromium의 호환성, uBlock의 자유, 그리고 내 에이전트에게 브라우저 제어권을 넘기는 깔끔한 CLI 규격까지 모두 한 그릇에 담아냈다. 이제 브라우저를 바꿀 핑계조차 사라졌다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Ardia+browser+open+source+Arc+alternative+CLI" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://ardia.dev/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (ardia.dev)
              </a>
              <a href="https://github.com/ardia-browser/ardia" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
