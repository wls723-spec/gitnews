# -*- coding: utf-8 -*-
# Story 1: stablyai/orca (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] stablyai/orca : COVER STORY                       -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_orca_dec21.jpg" alt="Orca Multi-Bot Agent IDE Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 주간 ★19,157 (총 ★198,754 · 포크 12,864) · MIT</span>
              <span class="platform-tag">TypeScript / Agent IDE</span>
              <span class="platform-tag">stablyai / orca</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"20만 스타가 선택한 에이전트 함대 사령부" : 구독 계정을 묶어 원격·모바일로 지휘하는 오픈소스 IDE <code>Orca</code></span>
            </h2>

            <div class="article-subheadline">
              <code>v1.4.316</code>(12월 20일 출시) — Slack·Linear·GitHub·모바일에서 지시하면 내 Claude Code와 Codex가 <code>SOUL.md</code>·<code>MEMORY.md</code>를 읽고 병렬 Worktree에서 PR까지 완주하는 개인 봇 군단
            </div>
            <p class="article-snippet">
              코딩 에이전트가 하나둘 늘어나면서 개발자의 하루는 터미널 창 열 개를 오가며 승인을 눌러주는 관제 업무로 변했습니다. 이번 주 GitHub 전체 주간 트렌딩 1위(<strong>+19,157스타</strong>)와 누적 <strong>198,754스타</strong>를 기록한 <strong><code>stablyai/orca</code></strong>는 "이미 결제한 Claude Code·Codex·Grok·Antigravity·Gemini 등 어떤 CLI 에이전트든 그대로 들고 와 봇 함대로 편성한다(Bring your own everything)"는 해법으로 개발자 워크플로우를 통째로 재편하고 있습니다. 노트북을 덮어도 원격 SSH·클라우드 VM에서 작업이 이어지고, 도움이 필요할 때만 아이폰·안드로이드 알림 한 번으로 개입할 수 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 새벽 체크아웃 버그를 WebKit에서 재현하고, 결재 질문 하나만 남겨둔 봇
            </h3>
            <p>
              어제 배포 직후 결제 화면에서 사파리(Safari 18) 첫 탭이 먹통이 됐다는 고객 제보 14건이 쏟아졌다고 가정해 보자. 예전 같으면 출근길 지하철에서 식은땀을 흘리며 노트북을 폈을 상황이다. 하지만 Orca 사용자의 Slack <code>#eng</code> 채널에서는 이미 <code>Scout</code> 봇이 48초 만에 WebKit 환경에서 버그를 재현해 "결제사 장애가 아니라 우리 코드 문제"임을 판명하고 Linear 이슈(<code>ENG-482</code>)를 생성했다. 이어 워커 봇 두 대가 격리된 워크트리(Worktree)에서 패치와 테스트를 마친 뒤 풀 리퀘스트를 연결하고, 오직 마지막 의사결정 질문 하나만 <strong>"Needs you"</strong> 탭에 띄워 둔 채 대기한다.
            </p>
            <p>
              <strong><code>stablyai/orca</code></strong>가 누적 <strong>198,754스타</strong>(포크 12,864개)라는 경이로운 궤도에 오른 이유는 비싼 전용 토큰 API를 새로 팔지 않기 때문이다. 이미 개발자 개인이나 팀이 구독 중인 Claude Code, Codex, Grok, Cursor, OpenCode, Antigravity, Pi, Hermes Agent 등 터미널에서 도는 <strong>30종 이상의 CLI 에이전트를 그대로 봇 엔진으로 묶고</strong>, macOS·Windows·Linux 데스크톱과 iOS·Android 모바일 앱, 원격 SSH·WSL 호스트를 하나의 사령부로 통합했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>Slack이나 Linear, 또는 폰에서 봇에게 버그 수정을 지시하고, 테스트를 통과한 Pull Request를 받아보라. 모든 것은 당신 자신의 Claude Code와 Codex 위에서 돌아가며, 당신의 개입이 필요할 때는 단 한 번의 탭으로 이어받는다.</strong>"
              </p>
              <small>— stablyai/orca (Orca Bots) 공식 아키텍처 선언 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 에이전트 시대의 진짜 전쟁터는 '모델'이 아니라 '관제탑'인가
            </h3>
            <p>
              2026년 말 오픈소스 진영의 화두는 분명하다. 모델 성능이 상향 평준화되면서, 이제 승부는 "얼마나 똑똑한 단일 모델을 쓰느냐"가 아니라 <strong>"여러 에이전트에게 어떻게 충돌 없이 일감을 쪼개 주고, 어디서든 맥락을 잃지 않고 리뷰·승인하느냐"</strong>로 옮겨갔다. <code>Claude Code</code>, <code>Codex</code>, <code>OpenCode</code> 같은 터미널 에이전트가 폭발했지만, 각자 별도의 터미널 창과 로그에 갇혀 있으면 개발자가 곧 병목이 된다.
            </p>
            <p>
              Orca는 이 병목을 네 가지 축으로 부쉈다. 첫째, <strong>Chat UI와 Raw CLI의 무손실 왕복</strong>(대화 맥락을 잃지 않고 채팅 화면과 터미널을 전환). 둘째, <strong>Markdown 기반 투명한 봇 기억</strong>(<code>SOUL.md</code>와 <code>MEMORY.md</code>에 봇의 성격과 기억을 평문으로 보관해 사람이 직접 감사·수정 가능). 셋째, 어제(12월 20일) 출시된 <code>v1.4.316</code>에서 완성된 <strong>봇 폴더 정리, WSL 자동 재연결, 일시 정지된 비디오 마크업 피드백, 다중 계정 사용량 추적</strong>까지 개발자가 매일 부딪히는 마찰을 집요하게 깎아냈다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Git Worktree 격리와 원격 서버·모바일 핸드오프 구조
            </h3>
            <p>
              Orca가 여러 봇을 동시에 돌리면서도 파일 충돌이나 컨텍스트 유실 없이 데스크톱과 모바일을 잇는 내부 구조는 <strong>3단계 오케스트레이션 파이프라인</strong>으로 작동한다:
            </p>
            <ul>
              <li><strong>1) 이벤트 트리거 &amp; <code>orca</code> CLI 오케스트레이터:</strong> Slack 멘션, Linear 이슈 할당, GitHub PR 코멘트·실패 체크, 또는 평일 오전 9시 같은 크론 스케줄(Automations)이 들어오면 코디네이터가 <code>orca worktree create</code>로 작업별 격리 Git 워크트리를 생성하고 워커 에이전트들을 병렬 배치한다.</li>
              <li><strong>2) 로컬/원격 실행 평면 (Remote Orca Server &amp; Cloud VM):</strong> 각 워크트리는 로컬 머신뿐 아니라 SSH 호스트, WSL, 혹은 전용 클라우드 VM에 배정할 수 있어 노트북 덮개를 닫고 잠들어도 봇 함대의 테스트와 빌드는 멈추지 않는다.</li>
              <li><strong>3) Human-in-the-Loop 리뷰 &amp; 모바일 컴패니언:</strong> 봇이 막히거나 확인이 필요할 때만 푸시 알림을 보내며, 데스크톱에서는 브라우저 요소 클릭으로 HTML·스타일·셀렉터를 복사하는 <strong>Design Mode</strong>, Diff 특정 줄에 코멘트를 달아 바로 에이전트에게 되돌려보내는 <strong>Diff Annotate</strong>, 멈춘 영상에 펜으로 표시해 전달하는 기능까지 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Orca v1.4.316 멀티 봇 오케스트레이션 &amp; 원격 관제 아키텍처</span>
                <span class="schematic-badge">BYO CLI Agents · Git Worktrees · SOUL.md / MEMORY.md · Mobile Sync</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Triggers &amp; Memory</div>
                  <div class="schematic-desc">
                    <strong>Slack · Linear · GitHub · Cron</strong><br>
                    평문 <code>SOUL.md</code> · <code>MEMORY.md</code> 로드<br>
                    보유 CLI 에이전트 구독 계정 연동
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Isolated Execution</div>
                  <div class="schematic-desc">
                    <strong>병렬 Git Worktree &amp; 원격 VM</strong><br>
                    Local · SSH · WSL · Cloud 호스트<br>
                    Chat UI ↔ Raw Terminal 무손실 전환
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. "Needs You" Review</div>
                  <div class="schematic-desc">
                    <strong>Diff 줄 단위 주석 &amp; 모바일 승인</strong><br>
                    iOS/Android 푸시로 즉시 맥락 개입<br>
                    테스트 검증된 Pull Request 최종 병합
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout-dashboard" class="showcase-icon"></i>
                <span class="showcase-title">공식 라이브 제품 화면 — orca.dev/bots 에이전트 관제 대시보드 및 모바일 연동</span>
              </div>
              <img src="../assets/images/demo_orca_dec21.png" alt="Orca Bots Live Dashboard showing Scout, CI Watch, Review buddy and Needs you queue" class="showcase-img">
              <p class="showcase-caption">
                ▲ orca.dev/bots 공식 사이트의 실제 Orca Bots 인터페이스 화면. 좌측 사이드바에서 'Needs you' 상태의 봇과 작업 중인 워커('Review buddy', 'CI Watch', 'Scout')를 구분해 관리하고, Linear 이슈 연동 및 Slack·WebKit 재현 결과를 단일 타임라인에서 검토하는 모습.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 벤더 종속 클라우드 IDE에 던진 MIT 라이선스의 승부수
            </h3>
            <p>
              오늘날 AI 코딩 도구 시장의 거대 기업들은 자사 클라우드 샌드박스 안에 개발자의 코드와 워크플로우, 심지어 월 200달러짜리 에이전트 구독료까지 통째로 가두려 한다. 반대로 <strong><code>stablyai/orca</code></strong>는 완벽한 <strong>MIT 오픈소스 라이선스</strong>를 택하고, "어떤 벤더의 CLI 에이전트든, 어떤 클라우드/로컬 머신이든 사용자가 직접 꽂아 쓴다"는 개방형 허브 전략으로 무려 20만 스타에 육박하는 커뮤니티를 결집했다.
            </p>
            <ul>
              <li><strong>구독 토큰 경제학의 재편:</strong> API 종량제 과금 대신 이미 결제된 정액제 구독(Claude Code, Codex 등)과 다중 계정 스위칭, 로컬 모델, 무료 티어를 한 지붕 아래에서 효율적으로 소진하게 해 주면서 개인·스타트업의 AI 운영 비용 구조를 극적으로 낮췄다.</li>
              <li><strong>투명성과 감사 가능성(Auditability):</strong> 봇의 기억과 페르소나를 불투명한 클라우드 DB가 아닌 저장소·로컬 내 평문 Markdown(<code>SOUL.md</code>, <code>MEMORY.md</code>)으로 노출함으로써, 기업 보안팀과 개발자가 에이전트의 행동 규칙을 Git으로 직접 감사할 수 있는 표준을 제시했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 개발자는 '코드 한 줄을 치는 사람'이 아니라 '함대를 지휘하는 선장'이다
            </h3>
            <p>
              컴퓨터 역사에서 IDE는 늘 '코드 편집기 + 디버거'의 동의어였다. 하지만 <code>Orca</code>가 20만 명의 개발자에게 보여준 새로운 IDE의 정의는 다르다. 에이전트들이 각자의 워크트리와 원격 서버에서 코드를 짜고 브라우저·모바일 에뮬레이터를 눌러 테스트하는 동안, 인간 엔지니어는 전체 함대의 항로를 조율하고 붉은 신호등이 켜진 교차로에서만 키를 잡는다.
            </p>
            <p>
              오늘 밤 퇴근길에 노트북을 닫기 전, 당신의 터미널 속에 잠들어 있는 CLI 에이전트들에게 첫 번째 야간 당직 명령을 내려보는 것은 어떨까?
            </p>

            <div class="project-links">
              <a href="https://orca.dev/bots" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> Orca 공식 페이지 &amp; 봇 체험
              </a>
              <a href="https://www.youtube.com/results?search_query=stablyai+orca+agent+ide+bots" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/stablyai/orca" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
