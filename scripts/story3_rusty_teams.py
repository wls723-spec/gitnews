# -*- coding: utf-8 -*-
# Story 3: danieldaeschle/rusty-teams (Native Rust/GPUI Microsoft Teams Client)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] danieldaeschle/rusty-teams                        -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_rusty_teams.jpg" alt="Rusty Teams Native Rust GPUI Client Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★616 (총 ★1,815 · 포크 216) · MIT · v0.10.0</span>
              <span class="platform-tag">Rust · GPUI</span>
              <span class="platform-tag">danieldaeschle / rusty-teams</span>
            </div>

            <h2>일렉트론(Electron)·WebView2 2GB RAM의 악몽을 끝내다 : Rust 네이티브 팀즈 <code>Rusty Teams</code></h2>

            <div class="article-subheadline">
              몇 시간 전 <code>v0.10.0</code> 정식 배포 — 로컬 캐시 즉시 기동·실시간 소켓 동기화·화상 회의·<code>Ctrl+K</code> 스위처·내장 MCP 에이전트 서버까지 단일 네이티브 바이너리에 담다
            </div>
            <p class="article-snippet">
              직장인들의 노트북 팬을 굉음으로 몰아넣던 메신저의 대명사 Microsoft Teams에 가장 과격하고 통쾌한 오픈소스 반란이 일어났습니다. Rust 2024 에디션과 Zed의 GPU 가속 프레임워크 <strong>GPUI</strong>로 처음부터 새로 짠 네이티브 클라이언트 <strong><code>danieldaeschle/rusty-teams</code></strong>가 몇 시간 전 <code>v0.10.0</code>을 출시하며 오늘 하루에만 <strong>+616스타</strong>(총 <strong>1,815스타</strong>)를 휩쓸었습니다. 회사 테넌트 계정 그대로 로그인해 채널·스레드·화상 회의·화면 공유·Google 캘린더 통합은 물론, Claude Code·Cursor가 읽고 답장을 제안(전송은 인간 승인)하는 로컬 MCP 서버까지 품었습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 채팅 메시지 하나 보자고 크롬 엔진 두 개를 띄워야 하는가
            </h3>
            <p>
              전 세계 수억 명의 직장인이 매일 아침 겪는 풍경은 똑같다. 노트북을 열자마자 Microsoft Teams가 기가바이트 단위의 메모리를 삼키고, 채널을 전환할 때마다 웹 번들이 버벅이며, Linux 데스크톱에서는 공식 네이티브 클라이언트 지원조차 끊겨 웹 브라우저 탭에 갇혀 살아야 한다. "고작 텍스트 채팅과 화상 통화 앱이 왜 게임 엔진보다 무거워야 하는가?"라는 분노는 10년 묵은 개발자 커뮤니티의 숙원이었다.
            </p>
            <p>
              <strong><code>danieldaeschle/rusty-teams</code></strong>는 불평 대신 GPU 가속 Rust 코드로 답을 내놓았다. 오늘 새벽(UTC) <code>v0.10.0</code>과 나이틀리 빌드를 연달아 밀어 올린 이 프로젝트는 단순한 "텍스트만 읽는 TUI 토이 앱"이 아니다. 채팅·채널 스레드·Adaptive Cards·GIF·예약 전송(<code>Ctrl+Shift+Enter</code>)·오프라인 전문 검색은 물론이고, 1:1 및 그룹 통화, 배경 흐림(Blur), Wayland ScreenCast 포털 화면 공유, 발표자 제어까지 공식 앱이 하던 거의 모든 기능을 네이티브 속도로 구현해버렸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>별도의 앱 등록이나 관리자 승인이 필요 없다.</strong> 회사 테넌트 계정으로 그냥 로그인하면 로컬 캐시에서 즉시 부팅된 뒤 Teams 실시간 소켓으로 동기화된다. <strong>심지어 당신의 비밀번호는 단 한 번도 Rusty Teams를 거치지 않는다.</strong>"
              </p>
              <small>— Rusty Teams 보안 및 아키텍처 설계 원칙 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '비공식 클라이언트'의 보안 벽을 정면 돌파한 영리한 토큰 아키텍처
            </h3>
            <p>
              사내 메신저 비공식 클라이언트가 늘 실패했던 이유는 두 가지였다. 첫째는 기업 테넌트의 까다로운 SSO·MFA 인증(Azure AD/Entra ID)을 통과하지 못하는 문제였고, 둘째는 서드파티 앱에 비밀번호나 토큰 권한을 넘길 수 없다는 보안 거부감이었다.
            </p>
            <p>
              <code>Rusty Teams</code>는 이 문제를 극도로 영리하게 풀었다. macOS와 Linux에서는 사용자의 기존 Chromium/Firefox 프로필이나 헤드리스 브라우저 세션(Windows는 내장 WebView2)을 통해 공식 Teams 웹 페이지 로그인만 수행한 뒤, 그 페이지가 합법적으로 발급받은 세션 토큰을 빌려 API와 실시간 웹소켓을 구동한다. 별도의 Azure 앱 등록도 필요 없고, 비밀번호는 오직 마이크로소프트 공식 로그인 창에만 머물며, Google 캘린더 통합용 리프레시 토큰은 OS 키링(Keyring)에 격리 저장된다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: GPUI 네이티브 렌더링 + 로컬 캐시 + 읽기 전용 MCP 게이트
            </h3>
            <p>
              오늘 배포된 <code>v0.10.0</code>과 후속 PR들을 보면 <code>Rusty Teams</code>가 왜 단순 경량화를 넘어 차세대 업무 허브로 각광받는지 명확히 드러난다:
            </p>
            <ul>
              <li><strong>로컬 캐시 우선 기동 &amp; 오프라인 전문 검색:</strong> 앱을 켜면 서버 응답을 기다리며 하얀 로딩 화면을 띄우는 대신, 디스크의 로컬 캐시에서 대화 목록과 메시지를 0초 만에 렌더링한 뒤 백그라운드 소켓으로 델타 동기화를 붙인다. <code>Ctrl+K</code> 스위처와 오프라인 전문 검색(FTS)이 즉각 반응한다.</li>
              <li><strong>Rust 2024 + GPUI 크로스 플랫폼 GPU UI:</strong> Windows(<code>.exe</code> x64/ARM64), Linux(<code>.tar.gz</code>, AppImage, deb, rpm, Arch, Flatpak, Wayland ScreenCast + StatusNotifierItem 트레이), macOS(Apple Silicon <code>.app</code>) 전 플랫폼을 단일 GPU 가속 코드베이스로 커버한다.</li>
              <li><strong>에이전트 시대를 위한 '인간 승인형' 로컬 MCP 서버:</strong> 설정(Settings &gt; MCP)에서 켤 수 있는 내장 MCP 서버는 Claude Code, Codex CLI, Copilot CLI, VS Code, Cursor를 원클릭으로 연결한다. 핵심은 <strong>"에이전트는 허용된 채팅을 읽고 답장이나 리액션 초안을 제안할 뿐, 실제 전송 버튼은 절대 누르지 못한다"</strong>는 엄격한 권한 경계다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Rusty Teams v0.10.0 네이티브 메신저 &amp; 보안 세션 브리지 구조</span>
                <span class="schematic-badge">Rust 2024 · GPUI · Zero-Password Auth · Local MCP · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Zero-Trust Auth Bridge</div>
                  <div class="schematic-desc">
                    <strong>브라우저 프로필 / WebView2</strong><br>
                    기업 SSO·MFA 공식 창 로그인<br>
                    세션 토큰 대여 · OS Keyring 격리
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. GPUI + Local Cache Engine</div>
                  <div class="schematic-desc">
                    <strong>GPU 가속 120fps 렌더링</strong><br>
                    로컬 캐시 즉시 부팅 · 오프라인 FTS<br>
                    Teams 실시간 웹소켓 &amp; Wayland 통화
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Human-Gated MCP Integration</div>
                  <div class="schematic-desc">
                    <strong>Claude · Codex · Cursor 연동</strong><br>
                    메시지 읽기·답장 초안 제안만 허용<br>
                    실제 발송은 인간 최종 클릭 필수
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="message-square" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 쇼케이스 — danieldaeschle/rusty-teams</span>
              </div>
              <img src="../assets/images/demo_rusty_teams.png" alt="Rusty Teams Official Site and Native UI Showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ Rusty Teams 공식 사이트(danieldaeschle.github.io/rusty-teams) 화면. Windows·Linux·macOS 전 플랫폼에서 Electron 없이 네이티브 GPUI로 구동되는 Microsoft Teams 대체 클라이언트의 인터페이스와 아키텍처를 소개한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 빅테크 '웹 래퍼' 독점에 대한 Rust 데스크톱의 역습
            </h3>
            <p>
              마이크로소프트가 공식 Teams를 Electron에서 Edge WebView2 기반 'Teams 2.0'으로 옮기며 어느 정도 개선을 이뤘지만, 여전히 Linux 데스크톱을 버렸고 무거운 웹 런타임의 한계를 벗어나지 못했다. 특히 기업용 메신저에 코딩 에이전트(MCP)를 안전하게 붙이려 해도 폐쇄형 공식 클라이언트 안에서는 사용자가 원하는 로컬 LLM이나 CLI 도구를 연결할 길이 막혀 있다.
            </p>
            <ul>
              <li><strong>API 변경 리스크와 프로토콜 호환성:</strong> 프로젝트 스스로도 "마이크로소프트 공식 제휴 앱이 아니며 Teams 웹 API를 사용하므로 언제든 API가 바뀔 수 있다"고 명시한다. 과거 써드파티 메신저 클라이언트(Pidgin, 각종 비공식 Slack/Teams 앱)들이 겪었던 벤더 차단·약관 분쟁 리스크는 늘 상존한다.</li>
              <li><strong>그럼에도 멈추지 않는 '네이티브 탈환' 흐름:</strong> 다만 기업 테넌트의 정상 웹 세션을 그대로 활용하고 텔레메트리·비밀번호 탈취 없이 MIT 오픈소스로 공개된 구조 덕분에, 개발자들은 비대한 웹 앱을 내 PC에서 몰아낼 수 있는 현실적 대안에 열광하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 크롬 탭 하나를 덜어내는 코드가 곧 최고의 생산성 도구다
            </h3>
            <p>
              오늘 <code>Rusty Teams</code>가 +616스타를 기록하며 폭발적으로 퍼진 이유는 화려한 AI 마케팅 때문이 아니다. 매일 8시간씩 켜두어야 하는 업무용 메신저가 버벅이지 않고, 리눅스에서도 매끄럽게 화상 회의와 화면 공유를 돌리며, 내 로컬 코딩 에이전트와 안전하게 대화할 수 있다는 지극히 실용적인 해방감 덕분이다.
            </p>
            <p>
              그리고 바로 다음 기사에서 살펴볼 <code>longbridge/gpui-kit</code> <code>v1.0.0</code>의 출격이 증명하듯, <code>Rusty Teams</code>는 거대한 <strong>'Rust 네이티브 데스크톱 르네상스'</strong>의 신호탄일 뿐이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/watch?v=TbThfI_MqEI" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 공식 투어 영상 보기 (YouTube)
              </a>
              <a href="https://danieldaeschle.github.io/rusty-teams/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 방문
              </a>
              <a href="https://github.com/danieldaeschle/rusty-teams" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
