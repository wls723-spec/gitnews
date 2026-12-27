# -*- coding: utf-8 -*-
# Story 3: yetone/alma

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 3] yetone/alma                                      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_alma_dec28.jpg" alt="Alma Cross-Platform AI Agent Harness Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="terminal" style="width:12px;height:12px;"></i> AGENT HARNESS #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 82시간 만에 ★6,835 (82.7★/h · MIT) · v0.4.3151</span>
              <span class="platform-tag">Go (Mygo) + Swift 6 + Kotlin / E2E Relay</span>
              <span class="platform-tag">yetone / alma</span>
            </div>

            <h2 class="article-headline">
              "책상 앞 Claude Code·Codex·pi 에이전트의 승인을 아이폰·안드로이드 손안에서 누르다" : 5대 플랫폼 E2E 통합 지휘소 <code>Alma</code>
            </h2>
            <p class="article-snippet">
              <code>avante.nvim</code>으로 유명한 개발자 <code>yetone</code>이 12월 24일 공개한 <strong><code>yetone/alma</code></strong>가 나흘 만에 <strong>6,835스타</strong>를 모았습니다. macOS·Windows·Linux 네이티브 데스크톱(Go+Mygo)부터 Swift 6 iOS(TestFlight)·Kotlin Android APK까지 묶고, 종단간 암호화 릴레이로 모든 로컬 코딩 에이전트를 채팅 스레드처럼 실시간 감시·응답하게 만듭니다.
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
              <i data-lucide="flame"></i> 1. 리드: 점심 먹으러 나간 사이 멈춰 있던 에이전트 4개를 주머니에서 깨우다
            </h3>
            <p>
              2026년 말 개발자들의 가장 흔한 탄식은 "에이전트가 느려서"가 아니라 "내가 자리를 비운 사이 권한 승인(Permission Prompt) 창 앞에서 40분째 멈춰 서 있어서"다. 터미널 탭 세 개에 Claude Code, Codex CLI, pi 에이전트를 각각 걸어 두고 커피를 가지러 갔다 오면, 셋 중 둘은 <code>Run tests? [y/N]</code> 같은 한 줄짜리 질문 앞에서 꼼짝없이 인간을 기다리고 있다.
            </p>
            <p>
              Neovim 생태계의 거물 프로젝트 <code>avante.nvim</code>을 만든 <code>yetone</code>이 연휴 직전 오픈소스로 내놓은 <strong><code>yetone/alma</code></strong>(공식 포털 <code>alma.now</code>)는 바로 그 '에이전트 대기 병목'을 정면으로 부순다. <code>herdr</code> 에이전트 관리 계층의 GUI 클라이언트이자 자체 에이전트 하네스인 <code>Alma</code>는 내 워크스테이션에서 돌아가는 모든 Claude Code·Codex·pi 세션을 단일 메신저 타임라인처럼 펼쳐 보여 주고, <strong>어떤 에이전트가 지금 내 대답을 기다리는지</strong> 알려 주며, 종단간 암호화(E2E) 릴레이를 통해 아이폰과 안드로이드 스마트폰에서도 즉시 승인·지시할 수 있게 해 준다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>Alma는 macOS, Windows, Linux, iPhone, Android용 herdr GUI 클라이언트이자 AI 에이전트 하네스다. 모든 Claude Code, Codex, pi 에이전트를 채팅으로 보여 주고, 누가 당신을 필요로 하는지 알려 주며, 책상에서든 폰에서든 바로 답장하게 해 준다.</strong>"
              </p>
              <small>— yetone/alma 공식 저장소 및 <code>alma.now</code> 아키텍처 개요</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 개발자들은 또 하나의 Electron 앱 대신 Go+Swift+Kotlin 네이티브 풀스택에 열광하는가
            </h3>
            <p>
              에이전트 대시보드 프로젝트들은 그동안 대부분 웹 브라우저 탭이나 무거운 Electron 래퍼에 그쳤다. 반면 <code>Alma</code>의 저장소 구조를 열어 보면 그 진정성이 단번에 읽힌다. 데스크톱은 Go와 Mygo(<code>desktop-native/</code>)로 네이티브 창을 띄우고, iOS/iPadOS는 <strong>Swift 6 + SwiftUI</strong>(<code>ios-native/</code>), Android는 <strong>Kotlin + Jetpack Compose</strong>(<code>android-native/</code>)로 각 플랫폼 정통 네이티브 클라이언트를 동시에 구축했다.
            </p>
            <p>
              여기에 내장 브라우저·로컬 메모리·스킬·MCP와 전 주요 모델 프로바이더를 직접 품은 자체 에이전트 엔진까지 결합했고, 심지어 <code>postmortem/</code> 디렉토리에는 Gemini 프록시 JSON 스키마 버그나 OAuth MCP 토큰 관리 장애 등 10건이 넘는 내부 장애 회고록까지 가감 없이 공개해 프로덕션 완성도를 끌어올리고 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>alma-server</code> 사이드카 · Go 이식 계층 · E2E 암호화 릴레이
            </h3>
            <p>
              <code>yetone/alma</code>는 단일 코드베이스 안에서 점진적 네이티브 이식과 다중 기기 동기화를 구현한 독특한 하이브리드 구조를 취한다:
            </p>
            <ul>
              <li><strong>1) <code>desktop-native</code> + <code>server-go</code>/<code>alma-server</code> 이중 백엔드:</strong> Go로 짠 데스크톱 앱이 로컬 사이드카 서버(포트 23001+)를 기동한다. 기존 Node.js(SQLite Drizzle + AI SDK) 기반 <code>alma-server</code>를 <code>server-go</code>가 포트 소유권을 쥔 채 점진적으로 Go 네이티브로 포팅하며, 미이식 모듈만 자식 프로세스로 위임해 성능과 호환성을 동시에 잡았다.</li>
              <li><strong>2) <code>shared/</code> 스레드 원장(Thread Ledger) 규약:</strong> Claude Code, Codex, pi 에이전트의 상이한 세션 로그와 승인 상태가 <code>shared/</code>에 정의된 공통 스레드 원장 스펙으로 정규화된다. 12월 27일 커밋(<code>0.4.3151</code>)처럼 Codex 세션이 다른 프로젝트 채팅으로 섞이지 않도록 세션 격리까지 세밀하게 다듬고 있다.</li>
              <li><strong>3) <code>relay-server/</code> E2E 암호화 모바일 브리지:</strong> 데스크톱과 모바일(TestFlight/Android APK)은 종단간 암호화된 릴레이 서버를 통해 통신한다. 외부에 소스 코드나 프롬프트를 노출하지 않고도 푸시 알림으로 승인 요청을 받고 답장을 보낼 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Alma + herdr 5-플랫폼 멀티 에이전트 통합 &amp; E2E 릴레이 구조</span>
                <span class="schematic-badge">Go+Mygo · Swift 6 · Kotlin · E2E Relay</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Local Agent Fleet (herdr)</div>
                  <div class="schematic-desc">
                    <strong>Claude Code · Codex · pi · 자체 에이전트</strong><br>
                    <code>shared/</code> 스레드 원장 정규화<br>
                    스킬 · MCP · 내장 브라우저 · 로컬 메모리
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Native Host &amp; Sidecar</div>
                  <div class="schematic-desc">
                    <strong>desktop-native (Go+Mygo)</strong><br>
                    <code>server-go</code> + <code>alma-server</code>(SQLite)<br>
                    누가 인간 개입이 필요한지 실시간 감지
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. E2E Encrypted Mobile Control</div>
                  <div class="schematic-desc">
                    <strong>iOS Swift 6 &amp; Android Compose</strong><br>
                    <code>relay-server</code> 종단간 암호화 푸시<br>
                    이동 중 에이전트 승인·대화 원격 제어
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="smartphone" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 &amp; 멀티 에이전트 통합 워크스페이스 — alma.now</span>
              </div>
              <img src="../assets/images/demo_alma_dec28.png" alt="Alma cross-platform AI agent harness official portal alma.now" class="showcase-img">
              <p class="showcase-caption">
                ▲ alma.now 공식 포털 화면. macOS·Windows·Linux 설치 파일과 Android APK, iPhone TestFlight 베타를 모두 원클릭으로 배포하며, 여러 터미널 코딩 에이전트의 대화와 승인 대기를 단일 UI로 통합한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 산업 지형: '모바일 에이전트 락인'에 맞선 MIT 개방형 관제탑
            </h3>
            <p>
              최근 대형 AI 랩들이 자체 클라우드 코딩 에이전트 앱이나 유료 모바일 원격 세션을 폐쇄형 구독에 묶어 두려 할 때, <code>Alma</code>는 <strong>MIT 라이선스</strong> 아래 이기종 에이전트들을 하나의 개방형 관제탑으로 묶어 냈다.
            </p>
            <ul>
              <li><strong>벤더 종속 탈피:</strong> 사용자는 특정 AI 회사의 모바일 앱에 갇히지 않고, 이미 구독 중인 Claude Code, Codex, 오픈소스 pi 에이전트, 그리고 로컬 API 키 모델을 한 화면에서 섞어 운용할 수 있다.</li>
              <li><strong>자립형 오픈소스 지속 모델:</strong> 코드를 통째로 MIT로 개방하면서도, <code>README</code> 상단에 투명한 기업 스폰서 슬롯(Modelflare 등 6석 제한)을 배치해 오픈소스 개발자의 지속 가능성을 확보하는 깔끔한 수익 모델을 실험 중이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 코딩의 전장이 터미널에서 '주머니 속 지휘권'으로 옮겨가다
            </h3>
            <p>
              에이전트 시대의 개발자는 코드를 한 줄씩 타이핑하는 병사에서, 여러 자율 에이전트 분대에 목표를 하달하고 결정적 갈림길에서만 방향을 틀어주는 지휘관으로 변모하고 있다.
            </p>
            <p>
              <strong><code>Alma</code></strong>는 묻는다: 당신의 에이전트 군단이 밤새 일하게 두고 싶다면, 이제 터미널 창이 아니라 당신의 주머니 속부터 연결해야 하지 않겠는가?
            </p>

            <div class="project-links">
              <a href="https://alma.now" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> Alma 공식 사이트
              </a>
              <a href="https://www.youtube.com/results?search_query=yetone+alma+herdr+ai+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/yetone/alma" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
