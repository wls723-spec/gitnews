# -*- coding: utf-8 -*-
# Story 1: flectar/mail (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] flectar/mail : COVER STORY                        -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_flectar_mail.jpg" alt="Flectar Mail Native Rust Email Client Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 GitHub Rust 트렌딩 #1 · 오늘 ★932 (총 ★3,547) · AGPL-3.0</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">flectar / mail</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"브라우저 엔진을 뜯어낸 순수 Rust 메일함, 유휴 메모리 19.6MB의 반란" — Electron·WebView 메일 클라이언트의 종말을 고하는 <code>Flectar Mail</code></span>
            </h2>

            <div class="article-subheadline">
              Chromium과 Gecko를 버리고 Slint 네이티브 UI와 순수 Rust HTML/CSS 렌더러 Blitz를 결합해 Thunderbird 대비 메모리 12분의 1, 자바스크립트 실행 공격 표면 0%를 실현하다
            </div>
            <p class="article-snippet">
              단순한 텍스트와 뉴스레터 몇 통을 읽기 위해 데스크톱 메일 앱이 250~440MB 이상의 RAM과 수 초의 기동 지연을 요구하는 시대는 정상일까요? 오늘 Rust 트렌딩 1위를 휩쓸며 하루 만에 별 <strong>932개</strong>를 모은 <strong><code>flectar/mail</code></strong>(<code>v0.1.0-beta.1</code>, AGPL-3.0)은 Electron·WebView를 전면 폐기하고 Rust 네이티브 파이프라인만으로 이메일·캘린더·연락처를 통합해, 유휴 상태 프라이빗 메모리 <strong>19.6~19.8 MiB</strong>라는 충격적인 실측 수치를 내놓았습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 편지 한 통 읽는 데 크롬 브라우저 한 대를 통째로 띄우던 시대
            </h3>
            <p>
              오늘날 개발자의 작업 표시줄을 열어보면 기이한 풍경이 펼쳐진다. 코드 에디터도, 메신저도, 심지어 이메일 클라이언트마저 저마다 거대한 Chromium이나 Gecko, WebKitGTK 브라우저 런타임을 하나씩 품고 수백 MB의 RAM을 갉아먹는다. Spark(Chromium)나 Outlook for Windows(Edge WebView2)는 말할 것도 없고, 오픈소스의 자존심이라 불리던 Thunderbird 159조차 같은 860통짜리 IMAP 메일함을 띄운 유휴 상태에서 프라이빗 메모리 <strong>244.1~248.1 MiB</strong>(라이브러리 포함 PSS 424~427 MiB)를 점유한다.
            </p>
            <p>
              오늘 하루 ★932개가 몰리며 Rust 트렌딩 최상단(총 ★3,547)으로 솟구친 <strong><code>flectar/mail</code></strong>은 이 비대한 관행을 정면으로 거부한다. 최근 2,173개 커밋을 담아 첫 베타(<code>v0.1.0-beta.1</code>)를 공개한 Flectar Mail은 웹 기술 래퍼를 한 겹도 쓰지 않은 순수 Rust 1.95+ 네이티브 애플리케이션이다. Linux 동일 메일함 실측에서 유휴 프라이빗 메모리 <strong>19.6~19.8 MiB</strong>(PSS 101.6~101.8 MiB), Windows에서 7개 실계정·미확인 메일 69,000통을 물린 상태에서도 창 열림 <strong>37.8 MiB</strong>·트레이 최소화 시 <strong>4.2 MiB</strong>라는 믿기 힘든 경량성을 기록했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>이메일은 단 한 번도 WebView 안에서 열리지 않는다.</strong> Flectar Mail은 내장 브라우저 엔진의 막대한 메모리 비용과 공격 표면을 피하기 위해, <strong>이메일 스크립트를 전혀 실행하지 않는 순수 Rust 네이티브 HTML/CSS 파이프라인(Blitz)</strong>으로 본문을 직접 그려낸다."
              </p>
              <small>— flectar / mail 공식 아키텍처 &amp; Linux/Windows 실측 벤치마크 리포트 (AGPL-3.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '脫(탈) WebView' 메일 클라이언트가 보안과 속도의 열쇠인가
            </h3>
            <p>
              Electron과 WebView 기반 메일 클라이언트의 진짜 문제는 RAM 몇 백 메가바이트에 그치지 않는다. 이메일은 외부의 적대적 발신자가 임의의 HTML/CSS·트래킹 픽셀·인라인 자원을 찔러 넣는 가장 위험한 수신함이다. 지금까지 대부분의 메일 앱은 이 비신뢰 문서를 파싱하기 위해 자바스크립트 JIT 컴파일러와 풀 스펙 DOM 엔진이 살아 숨 쉬는 웹 브라우저 엔진을 그대로 끌고 들어왔다.
            </p>
            <p>
              <strong><code>flectar/mail</code></strong>의 실측 비교표는 산업 전체에 날카로운 질문을 던진다. 동일 조건(Linux, IMAP 860메시지, HTML 뉴스레터 1건 표시 60초 후 측정)에서 Geary 46(WebKitGTK)은 <strong>+540%</strong>(126.2 MiB), Evolution 3.56은 <strong>+873%</strong>(192.2 MiB), Thunderbird 159는 <strong>+1,149%</strong>(248.1 MiB), Mailspring 1.26(Chromium)은 <strong>+1,490%</strong>(314.9 MiB), Aerion 0.3.6(Wails WebView)은 무려 <strong>+2,081%</strong>(437.3 MiB)의 프라이빗 메모리를 더 소모했다. Flectar Mail은 단 19.8 MiB 안에서 메일·캘린더·연락처와 종단간 암호화 동기화(Flectar Mail Sync)까지 전부 해결한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Slint 네이티브 UI × Blitz 순수 Rust HTML/CSS 렌더러 × 로컬 퍼스트 저장소
            </h3>
            <p>
              브라우저를 걷어낸 자리에서 Flectar Mail이 현대적인 멀티플랫폼 이메일 경험을 완성하는 핵심 기술 축은 3단계로 맞물려 있다:
            </p>
            <ul>
              <li><strong>Slint 네이티브 UI &amp; Blitz HTML/CSS 렌더러 분리 아키텍처:</strong> 앱 전체 인터페이스(탭·다중 창·인박스·캘린더·연락처)는 선언형 네이티브 UI 툴킷인 <strong>Slint</strong>로 컴파일되어 즉각적인 60~120fps 반응성을 확보한다. HTML 이메일 본문은 Dioxus 생태계에서 출발한 순수 Rust HTML/CSS 렌더링 엔진 <strong>Blitz</strong>가 처리하며, 이메일 내부 스크립트 실행을 구조적으로 원천 차단하고 원격 이미지는 사용자 허용 전까지 기본 차단해 트래킹 픽셀을 봉쇄한다.</li>
              <li><strong>로컬 퍼스트 오프라인 코어 &amp; 표준 프로토콜 전방위 지원:</strong> Gmail·Outlook/Microsoft 365는 물론 표준 <strong>IMAP, POP3, SMTP, JMAP, CalDAV, CardDAV</strong>를 모두 네이티브로 구현했다. 메일함과 일정 데이터는 로컬에 우선 저장되어 비행기 안이나 오프라인 환경에서도 즉각 검색·열람·작성이 가능하다.</li>
              <li><strong>종단간 암호화 Flectar Mail Sync &amp; 스마트 예약 발송(<code>v0.1.0-beta.1</code>):</strong> 기기 간 QR 코드 스캔으로 계정 설정·템플릿·스누즈·답장 알림을 종단간 암호화로 동기화하며, 예약 발송 이메일은 어떤 기기가 온라인 상태이든 중복 발송 없이 단 한 번만 정확히 전송되도록 분산 조율된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Flectar Mail Zero-WebView 순수 Rust 파이프라인 (Slint + Blitz + Local Sync)</span>
                <span class="schematic-badge">Rust 1.95+ · 19.6 MiB Idle · AGPL-3.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Protocol &amp; Local-First Core</div>
                  <div class="schematic-desc">
                    IMAP·POP3·SMTP·JMAP·CalDAV·CardDAV<br>
                    로컬 저장소 우선 동기화로 <strong>오프라인 즉시 검색</strong><br>
                    QR 페어링 기반 <strong>E2E 암호화 기기 동기화</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Blitz Zero-JS HTML Renderer</div>
                  <div class="schematic-desc">
                    Chromium/Gecko/WebView <strong>전면 배제</strong><br>
                    순수 Rust HTML/CSS 파싱 · 이메일 JS 실행 <strong>0%</strong><br>
                    원격 이미지 기본 차단으로 <strong>트래킹 픽셀 원천 봉쇄</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Slint Cross-Platform Native UI</div>
                  <div class="schematic-desc">
                    Windows·macOS·Linux·Android·iOS 단일 네이티브<br>
                    유휴 메모리 <strong>19.6 MiB</strong> (Thunderbird 대비 1/12)<br>
                    탭·다중 창·트레이 최소화 시 <strong>4.2 MiB</strong> 유지
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">네이티브 데스크톱 통합 인박스 실화면 — Flectar Mail (Slint + Blitz 렌더러)</span>
              </div>
              <img src="../assets/images/demo_flectar_mail.png" alt="Flectar Mail Native Rust Desktop Inbox UI" class="showcase-img">
              <p class="showcase-caption">
                ▲ GitHub 공식 저장소에 공개된 Flectar Mail 네이티브 데스크톱 실화면. 좌측 통합 계정 사이드바와 스레드 인박스, 우측 Blitz 기반 HTML 본문 뷰어가 브라우저 런타임 없이 20MB 미만의 메모리로 구동된다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 기술적 한계: 12배 가벼운 대신 짊어진 '실험적 렌더러'의 숙제
            </h3>
            <p>
              Flectar Mail이 <code>v0.1.0-beta.1</code>에서 맞닥뜨린 도전과 산업적 함의는 명확하다:
            </p>
            <ul>
              <li><strong>구독형 웹메일 래퍼와 거대 Electron 앱의 해자 균열:</strong> Superhuman이나 유료 데스크톱 클라이언트들이 내세우던 "빠른 속도"는 결국 Chromium 위에서 메모리와 프리로드를 쏟아부어 만든 착시에 가까웠다. AGPL-3.0으로 공개된 Flectar Mail은 네이티브 컴파일과 로컬 퍼스트 저장소만으로 훨씬 적은 자원에서 더 빠른 체감 속도를 증명하며 오픈소스 데스크톱 생태계(Linux·macOS·Windows·모바일) 전체를 흔들고 있다.</li>
              <li><strong>정직하게 밝힌 Blitz HTML 렌더러의 호환성 과제:</strong> 브라우저 엔진을 쓰지 않는 길은 미답의 영역이다. 공식 README 역시 "복잡한 레이아웃의 일부 상용 HTML 뉴스레터는 호환성 개선 작업이 진행되는 동안 완벽히 렌더링되지 않을 수 있다"는 점을 숨기지 않는다. 또한 OAuth 기반 대형 메일 공급자 연동과 OS 코드 서명(SmartScreen/Gatekeeper) 등 베타 단계의 진입 장벽을 얼마나 빠르게 매끄럽게 다듬느냐가 대중화의 분수령이 될 것이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 네이티브 소프트웨어는 죽지 않았다, 우리가 게을러졌을 뿐
            </h3>
            <p>
              지난 10년간 소프트웨어 업계는 "개발 속도를 위해 400MB RAM 정도는 사용자가 감수해야 한다"는 타협을 당연시해 왔다.
            </p>
            <p>
              <strong><code>flectar/mail</code></strong>은 그 나태한 합의에 찬물을 끼얹는 19.6MB짜리 증거다. <strong>메일함 하나를 여는 데 브라우저 10개를 띄우던 시대를 끝내고</strong>, 우리가 매일 아침 가장 먼저 여는 도구가 다시 깃털처럼 가벼워질 수 있음을 Rust 네이티브 코드로 증명해 보였다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Flectar+Mail+Rust+Blitz+email+client" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://flectar.com/mail/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지 &amp; 다운로드
              </a>
              <a href="https://github.com/flectar/mail" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
