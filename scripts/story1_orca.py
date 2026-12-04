# -*- coding: utf-8 -*-
# Story 1: stablyai/orca (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] stablyai/orca : COVER STORY                       -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_orca.jpg" alt="Orca Multi-Agent IDE & Remote Bot Fleet Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 GitHub 트렌딩 1위 · 오늘 ★2,417 급등(총 ★156,388) · MIT 완전 오픈소스</span>
              <span class="platform-tag">GitHub Trending #1</span>
              <span class="platform-tag">stablyai / orca</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"이미 내고 있는 Claude·Codex·Copilot 구독을 봇 군단으로 묶다" — 멀티에이전트 오케스트레이션 IDE <code>Orca</code></span>
            </h2>

            <div class="article-subheadline">
              Slack·Linear·GitHub 이슈를 물고 들어와 워커 에이전트들을 Git 워크트리·SSH·클라우드 VM에 병렬 파견하고, 스마트폰 앱 푸시로 사람에게 1탭 승인만 받는 '에이전트 시대의 관제탑'
            </div>
            <p class="article-snippet">
              코딩 에이전트가 하나둘 늘어나면서 개발자의 병목은 '타이핑 속도'가 아니라 '터미널 탭 열 개를 오가며 컨텍스트를 수습하는 관리 피로'로 이동했습니다. 오늘 하루에만 별 <strong>2,417개</strong>가 새로 꽂히며 GitHub 트렌딩 1위를 휩쓴 MIT 오픈소스 <strong><code>stablyai/orca</code></strong>는 Claude Code·Codex·GitHub Copilot·Antigravity·DeepSeek·Grok까지 개발자가 이미 구독 중인 CLI/에이전트들을 하나의 데스크톱·모바일 관제판으로 통합합니다. 채팅 UI와 원본 터미널 세션을 잃어버리지 않고 넘나드는 구조 위에, Slack이나 폰에서 던진 버그 리포트를 코디네이터가 워커 워크트리로 쪼개 PR까지 올리는 'Orca Bots'가 본격 가동되면서 폭발적 반응을 얻고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 노트북 덮고 퇴근하는 순간까지 일하는 '내 구독 기반' 봇 함대
            </h3>
            <p>
              금요일 오후 Slack <code>#eng</code> 채널에 "iOS/macOS Safari 18에서만 결제 버튼 첫 번째 탭이 무시된다"는 고객 버그가 올라온다. 예전 같으면 담당 엔지니어가 노트북을 열고 브랜치를 딴 뒤 재현 테스트를 짜느라 저녁 약속을 취소했겠지만, 오늘 GitHub 트렌딩을 점령한 <strong><code>stablyai/orca</code></strong> 환경에서는 정반대의 장면이 펼쳐진다.
            </p>
            <p>
              Slack이나 Linear에서 호출된 <code>Orca Bot</code>이 WebKit 환경에서 버그를 재현하는 워커(<code>safari-pay-click</code>)와 회귀 테스트 워커(<code>webkit-repro-test</code>)를 별도 Git 워크트리에 병렬로 띄운다. 코디네이터가 원인을 찾아 38개 테스트를 통과시킨 뒤 Pull Request를 연결하고, 인간 개발자에게는 오직 <em>"이 구조 변경으로 진행할까요?"</em>라는 한 줄의 결정권만 모바일 앱 푸시(<code>Needs you</code>)로 보낸다. 2026년 12월 4일 <code>v1.4.288</code>~<code>v1.4.290</code> 릴리스 직후 하루 만에 <strong>★2,417(총 ★156,388)</strong>이 쏟아진 이유는 분명하다. 새로운 클라우드 토큰 과금이나 독점 모델 가입을 강요하지 않고, <strong>"Bring your own everything"</strong>—개발자가 이미 결제한 Claude Code, Codex, Copilot CLI, Antigravity, DeepSeek 구독과 자기 머신을 그대로 봇 군단으로 엮어주었기 때문이다.
            </p>

            <div class="editorial-quote">
              <p>
                "새로운 봇 플랫폼을 배우거나 토큰 크레딧을 또 살 필요가 없다. <strong>Slack·Linear·GitHub·Sentry에서 호출한 봇이 당신 소유의 Claude Code나 Codex 구독 위에서 병렬 워크트리 작업을 마친 뒤</strong>, 판단이 필요한 단 한 순간에만 당신의 데스크톱 탭과 스마트폰 알림창을 두드린다."
              </p>
              <small>— Orca (stablyai/orca · v1.4.290) 공식 아키텍처 &amp; MIT 오픈소스 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 에이전트 전쟁의 승부처가 '모델'에서 '하네스·워크스페이스'로 옮겨간 이유
            </h3>
            <p>
              2026년 말 개발 현장은 춘추전국시대다. 어떤 작업은 Claude Code가 낫고, 어떤 리팩터링은 Codex가 빠르며, GitHub Copilot CLI·Antigravity·DeepSeek Reasonix까지 CLI 기반 코딩 에이전트들이 저마다의 강점을 뽐낸다. 문제는 이 에이전트들이 전부 <strong>각자의 터미널 세션, 각자의 사용량 한도(Quota), 각자의 로컬 디렉토리 잠금</strong>에 갇혀 있다는 점이다.
            </p>
            <p>
              <code>Orca</code>가 겨냥한 공백이 바로 이 지점이다. 로컬 노트북뿐 아니라 <strong>Standalone Remote Orca Server, 임의의 SSH 호스트, 워크트리별 클라우드 VM</strong>을 하나의 워크스페이스 카드 아래 묶어 노트북이 잠들어도 에이전트가 멈추지 않게 만든다. 최근 <code>v1.4.287</code>~<code>v1.4.290</code> 업데이트에서는 GitHub Copilot 네이티브 채팅 연속 실행(Build/Plan 모드 전환 및 크레딧 상태바), 메시지 큐 일괄 전송(Send all), DeepSeek 잔액·Reasonix 추적, 그리고 PR 중심/미니멀 워크트리 카드 전환까지 탑재하며 'IDE를 넘어선 멀티에이전트 OS'로 진화했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Chat ↔ Terminal 무손실 전환 × Worktree 격리 × <code>Needs you</code> 루프
            </h3>
            <p>
              <code>Orca</code>는 단순한 터미널 멀티플렉서(tmux 래퍼)나 챗봇 GUI가 아니라, 세 개의 정교한 실행 레이어가 맞물린 오케스트레이션 엔진이다:
            </p>
            <ul>
              <li><strong>Chat ↔ Raw CLI 양방향 무손실 브리지:</strong> Copilot CLI, Claude Code, Codex 등 어떤 에이전트를 실행하든 깔끔한 리치 채팅 UI와 원본 터미널 PTY 사이를 세션 컨텍스트 손실 없이 즉시 전환할 수 있다. 자동 승인(<code>Approve for me</code>)과 Plan/Build 모드 제어도 네이티브 UI에 통합된다.</li>
              <li><strong>코디네이터-워커 워크트리 격리:</strong> 거대한 작업을 한 에이전트에 던지면 코디네이터가 하위 태스크를 분할해 전용 <code>git worktree</code>마다 독립 워커를 스폰한다. 작업이 끝난 봇 전용 워크트리는 PR 병합 상태에 맞춰 자동 정리되어 디스크 파편화를 막는다.</li>
              <li><strong>멀티 채널 트리거 &amp; 모바일 <code>Needs you</code> 인박스:</strong> Slack, Linear, GitHub, Gmail, Google Calendar, Sentry, Vercel, Notion, Webhooks 커넥터가 이벤트를 받으면 백그라운드 봇이 돌고, iOS·Android 동반 앱이 '승인 대기(Needs you)' 상태만 추려 알림을 띄운다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Orca 멀티에이전트 오케스트레이션 &amp; 원격 봇 파이프라인</span>
                <span class="schematic-badge">BYO Agents (Claude/Codex/Copilot) · Worktree Isolation · Mobile Handoff</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Event &amp; Trigger Layer</div>
                  <div class="schematic-desc">
                    Slack·Linear·GitHub·Sentry 웹훅<br>
                    정기 스케줄(주간/모닝 버그 다이제스트)<br>
                    모바일 앱·데스크톱 <strong>원격 작업 지시</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Isolated Execution Fleet</div>
                  <div class="schematic-desc">
                    코디네이터가 <code>git worktree</code>별 워커 분산<br>
                    로컬·SSH 호스트·독립 클라우드 VM 실행<br>
                    Chat UI ↔ Raw CLI <strong>무손실 세션 전환</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Human-in-the-Loop PR</div>
                  <div class="schematic-desc">
                    테스트 통과 &amp; Pull Request 자동 연결<br>
                    <code>Needs you</code> 인박스로 의사결정만 요청<br>
                    iOS·Android 1탭 응답 후 <strong>워크트리 자동 정리</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 제품 실화면 — Orca Bots 멀티에이전트 워크스페이스 · 커넥터 · 모바일 승인 인박스</span>
              </div>
              <img src="../assets/images/demo_orca.png" alt="Orca Bots Official Product Interface and Multi-Agent Workspace" class="showcase-img">
              <p class="showcase-caption">
                ▲ Orca 공식 웹(orca.dev/bots)에 공개된 실제 봇 관제 인터페이스. Slack·Linear·GitHub·Sentry 커넥터를 통해 버그를 접수한 코디네이터가 두 개의 워커를 띄워 WebKit 테스트 38건을 통과시키고 PR(#1287)을 연결한 뒤, 인간 개발자의 확인이 필요한 항목만 'Needs you' 상태로 대기시키는 흐름을 한눈에 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 산업 분기점: 벤더 종속을 깨는 'MIT 오픈소스 관제탑'의 역습
            </h3>
            <p>
              2026년 에이전트 IDE 시장은 주요 AI 랩들이 자사 클라우드 구독과 자체 클라우드 샌드박스(백그라운드 에이전트 유료 티어)로 개발자를 가두려는 '수직 통합 전쟁'이 한창이다. 반면 <code>Orca</code>는 정반대의 <strong>수평 개방 전략</strong>을 택했다.
            </p>
            <ul>
              <li><strong>구독 다변화와 벤더 중립성:</strong> 기업과 개인 개발자 모두 특정 모델 벤더의 백그라운드 에이전트 요금제에 묶이길 거부한다. Orca는 MIT 라이선스 데스크톱·CLI·원격 서버를 무료로 풀고, 조직 단위의 보안·감사·SAML 수요를 엔터프라이즈 옵션으로 연결하는 전형적인 '오픈코어 인프라 해자'를 구축했다.</li>
              <li><strong>리소스 관리의 현실적 과제:</strong> 수십 개의 워크트리와 봇이 동시에 돌면 로컬 RAM/CPU 고갈과 API 레이트 리밋 충돌이 발생하기 쉽다. Orca가 최근 릴리스에서 봇 전용 워크트리 자동 청소, 원격 SSH/독립 VM 분산, 그리고 각 CLI 구독별 잔여 크레딧 미터기를 정교화하는 이유가 여기에 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 코딩 에이전트의 시대, 당신의 진짜 IDE는 '메신저와 승인 버튼'이 된다
            </h3>
            <p>
              불과 2년 전만 해도 개발자의 생산성은 에디터 창 안에서 자동완성을 얼마나 빠르게 수락하느냐에 달려 있었다.
            </p>
            <p>
              <code>stablyai/orca</code>의 15만 스타가 증명하는 오늘의 현실은 다르다. 이제 코드를 직접 두드리는 손은 SSH 너머의 워커 에이전트들에게 넘어가고, 인간 엔지니어는 지하철 안에서 스마트폰으로 <code>Needs you</code> 알림을 눌러 PR 방향을 승인하는 <strong>'소프트웨어 함대의 함장'</strong>으로 재정의되고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Orca+stablyai+agent+IDE+bots" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://orca.dev/bots" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 Orca Bots 페이지
              </a>
              <a href="https://github.com/stablyai/orca" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
