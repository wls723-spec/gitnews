# -*- coding: utf-8 -*-
# Story 4: yushui2022/Moltskin-Browser

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] yushui2022/Moltskin-Browser                       -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_moltskin_dec30.jpg" alt="Moltskin Browser C++ Patched Chromium Fingerprint Isolation Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield" style="width:12px;height:12px;fill:#fff;"></i> BROWSER KERNEL #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 일간 +500★ (누적 ★2,105 · MIT · v1.0.20)</span>
              <span class="platform-tag">Patched Chromium 159 C++ / FastAPI + 72 MCP Tools</span>
              <span class="platform-tag">yushui2022 / Moltskin-Browser</span>
            </div>

            <h2>
              "수백 달러짜리 클라우드 안티-디텍트 구독을 끝내다" : C++ 패치 Chromium 159 기반 AI 브라우저 <code>Moltskin</code>
            </h2>

            <div class="article-subheadline">
              10개 직교 C++ 커널 패치(<code>41/41</code> 네이티브 프로브 통과)와 프록시 실패 시 실행 차단, 로컬 TOTP 볼트, 그리고 72개 MCP 툴을 100% 무료·MIT 오픈소스로 통합
            </div>
            <p class="article-snippet">
              오늘 Python 트렌딩을 달군 <strong><code>yushui2022/Moltskin-Browser</code></strong>(일간 <strong>+500스타</strong>, <code>v1.0.20</code>)는 멀티 계정 운영과 AI 웹 에이전트 자동화 시장에서 월 수십~수백 달러를 받던 상용 안티-디텍트 브라우저 SaaS에 직격탄을 날립니다. 자바스크립트 몽키패치(확장프로그램) 수준이 아니라 Chromium <code>159.0.8154.113</code> C++ 소스 자체에 10가지 커널 패치를 심어 프로필별 하드웨어·Canvas·WebAudio 지문을 완벽히 격리하고, 72개 MCP 도구와 Playwright CDP 3줄 연동을 제공합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 봇 탐지 레이더에 줄줄이 걸려들던 헤드리스 에이전트들의 딜레마
            </h3>
            <p>
              오늘날 AI 에이전트에게 실제 웹사이트를 조작하게 시키면 어김없이 두 가지 벽에 부딪힌다. 하나는 <code>navigator.webdriver</code>와 일관성 없는 GPU/Canvas/WebAudio 핑거프린트 조합 때문에 접속하자마자 봇 차단망에 걸려 계정이 잠기는 문제이고, 다른 하나는 여러 계정의 쿠키와 프록시 세션이 뒤섞여 실제 IP가 노출되거나 보안 사고로 이어지는 문제다.
            </p>
            <p>
              이를 피하려다 보니 개발자와 리서처들은 결국 AdsPower, Multilogin, BitBrowser 같은 폐쇄형 상용 안티-디텍트 브라우저에 매달 수십만 원의 구독료를 내고 민감한 쿠키와 자격 증명을 외부 클라우드 서버에 맡겨야 했다. 오늘 <code>v1.0.20</code>과 함께 주목받은 MIT 라이선스 프로젝트 <strong><code>yushui2022/Moltskin-Browser</code></strong>는 이 시장의 판을 통째로 로컬 오픈소스로 뒤집어 놓았다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>100% 로컬 퍼스트, 영구 무료, 텔레메트리 제로. Moltskin은 패치된 Chromium 159 C++ 커널 위에 프로필별 하드웨어 지문·프록시·자격 증명 볼트를 격리하고, Antigravity·Claude Code·Codex·Playwright가 즉시 조종할 수 있는 72개 MCP 도구를 얹었다.</strong>"
              </p>
              <small>— yushui2022/Moltskin-Browser 공식 아키텍처 명세</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: JS 스푸핑 확장프로그램이 절대 따라올 수 없는 'C++ 커널 10대 패치'
            </h3>
            <p>
              웹사이트의 안티봇 스크립트는 JavaScript 레벨에서 <code>Object.defineProperty</code>로 브라우저 속성을 변조하는 어설픈 위장을 프로토타입 체인 검사나 WebWorker 불일치 탐지로 0.1초 만에 간파한다. <code>Moltskin</code>은 아예 <strong>Chromium 159.0.8154.113 C++ 소스 코드 단계에서 10개의 직교 커널 패치</strong>를 빌드해 41/41 네이티브 탐지 프로브를 통과하도록 설계했다.
            </p>
            <p>
              각 창은 독립된 프로필 디렉터리에서 일관성 있게 샘플링된 OS·GPU·화면 해상도·폰트·Canvas·WebAudio 지문과 WebRTC 누출 차단을 적용받으며, 기존 AdsPower·BitBrowser의 로컬 API 호환 브리지와 CSV/Excel 1-클릭 마이그레이션까지 내장해 상용 툴 탈출 경로를 완벽히 깔아 놓았다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Fail-Closed 프록시 체이닝, 72개 MCP 툴, OS 키체인 볼트
            </h3>
            <p>
              <code>Moltskin-Browser</code>는 단순한 패치 브라우저 바이너리를 넘어, 로컬 데몬(FastAPI 23개 라우터 + SQLite WAL)과 에이전트 제어 레이어가 촘촘하게 맞물려 있다:
            </p>
            <ul>
              <li><strong>1) Fail-Closed 스마트 프록시 풀 &amp; 지오 정렬:</strong> <code>SOCKS5</code>, <code>SOCKS5 over TLS(socks5-tls)</code>, Clash/Mihomo YAML을 그대로 붙여넣어 프로필마다 프록시를 묶는다. 핵심은 <strong>프록시 연결이 실패하면 크롬 창 자체를 아예 띄우지 않아(Fail-Closed)</strong> 실제 IP 노출을 원천 차단하며, 출구 IP 중복 경고와 타임존/언어 자동 정렬까지 수행한다.</li>
              <li><strong>2) 72개 내장 MCP 도구 &amp; 3줄 Playwright CDP 연동:</strong> <code>moltskin-browser install-skills --with-mcp</code> 명령으로 Antigravity·Claude Code·Codex·Cursor에 즉시 등록되며, 프로필 생성(14종)·프록시(8종)·CDP 페이지 제어(24종)·TOTP 2FA 자동입력/자격증명(13종) 등 총 72개 도구를 제공한다. GUI 없이 백그라운드 데몬이나 단독 커널(<code>--moltskin-*</code> 플래그)만 분리 실행하는 것도 가능하다.</li>
              <li><strong>3) 무확장 네이티브 번역 &amp; 로컬 암호화 볼트:</strong> 브라우저 자체 언어 헤더(<code>Accept-Language</code>)를 건드리지 않으면서 각 창에 바인딩된 프록시를 경유해 SQLite 캐시 기반 이중 언어 번역을 제공하고, 비밀번호와 2FA TOTP 시크릿은 클라우드가 아닌 macOS Keychain 및 Windows DPAPI로 로컬 암호화한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Moltskin v1.0.20 커널 지문 격리 &amp; Zero-GUI 에이전트 제어 구조</span>
                <span class="schematic-badge">Chromium 159 C++ · 41/41 Probes · 72 MCP Tools</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent &amp; SDK Layer</div>
                  <div class="schematic-desc">
                    <strong><code>moltskin-mcp</code> (72 Tools) · Playwright CDP</strong><br>
                    Antigravity · Claude Code · Codex · Side Agent<br>
                    민감 액션 인간 승인 게이트(Human Approval)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Local FastAPI &amp; Vault</div>
                  <div class="schematic-desc">
                    <strong>127.0.0.1 데몬 (23 Routers · SQLite WAL)</strong><br>
                    OS Keychain / DPAPI 암호화 TOTP 볼트<br>
                    Fail-Closed 프록시 체이닝(SOCKS5-TLS)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Patched Chromium 159</div>
                  <div class="schematic-desc">
                    <strong>10종 C++ 커널 지문 패치 (41/41 통과)</strong><br>
                    창별 독립 OS/GPU/Canvas/WebAudio 프로파일<br>
                    WebRTC 누출 차단 · AdsPower API 호환
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout-dashboard" class="showcase-icon"></i>
                <span class="showcase-title">공식 Moltskin v1.0.20 프로필 콘솔 및 AI Dock 화면 — moltskin.org</span>
              </div>
              <img src="../assets/images/demo_moltskin_dec30.png" alt="Moltskin Browser v1.0.20 profile manager and AI dock showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>moltskin.org</code> 공식 웹 및 데스크톱 워크스페이스 콘솔. 각 프로필에 독립된 프록시 IP, 2FA TOTP 자동 채움, 비밀번호 볼트, AI Dock 제어 패널이 통합되어 있으며 macOS ARM64/x64, Windows, Linux용 사전 빌드 바이너리를 모두 무료 제공한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 신뢰성 검증: "브라우저 커널의 민주화와 투명성"
            </h3>
            <p>
              수년간 멀티 계정·스크래핑·브라우저 자동화 업계는 "패치된 Chromium 커널을 빌드하고 유지하는 난이도"를 독점 해자로 삼아 높은 월정액과 불투명한 클라우드 데이터 저장을 강요해 왔다. <code>Moltskin</code>은 MIT 라이선스로 커널 패치와 데몬을 공개하고, macOS 공증(Notarized) `.dmg`부터 Windows 인스톨러, Linux `.deb`와 단독 커널 바이너리(SHA-256 검증 포함)까지 투명하게 배포함으로써 이 해자를 허물었다.
            </p>
            <ul>
              <li><strong>안전한 자동화 가드레일:</strong> 내장된 Side Agent는 로컬 스킬을 스캔할 때 신뢰할 수 있는 스킬만 명시적으로 선택하도록 강제하고, 결제·계정 설정 등 민감한 동작에는 사용자 승인 게이트를 두어 자율 에이전트의 오작동 위험을 통제한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "에이전트 시대의 브라우저는 클라우드가 아니라 내 로컬 커널에서 돈다"
            </h3>
            <p>
              AI 에이전트가 웹에서 실제로 일하려면 로그인 세션과 프록시, 그리고 봇 탐지에 걸리지 않는 정상적인 브라우저 환경이 필수다. 하지만 그 대가로 내 계정 비밀번호와 세션 쿠키를 제3자 클라우드 SaaS에 넘길 이유는 이제 사라졌다.
            </p>
            <p>
              <strong><code>Moltskin-Browser</code></strong>는 패치된 Chromium C++ 커널과 72개의 MCP 도구를 내 컴퓨터 안에 온전히 되돌려 놓으며, 에이전트 웹 자동화의 기본 런타임 표준을 다시 쓰고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Moltskin-Browser+Chromium+anti-detect+MCP+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://moltskin.org/en/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 &amp; 다운로드
              </a>
              <a href="https://github.com/yushui2022/Moltskin-Browser" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
