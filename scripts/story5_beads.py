# -*- coding: utf-8 -*-
# Story 5: gastownhall/beads (bd)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] gastownhall/beads : Dolt-Backed Agent Memory      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_beads.jpg" alt="Beads Dolt-Powered Dependency Graph Memory for AI Agents Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="git-branch" style="width:12px;height:12px;fill:#fff;"></i> STORY #5 · AGENT MEMORY</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🧠 +40★/d (★29,203) · Dolt 기반 AI 에이전트 영구 의존성 그래프 메모리</span>
              <span class="platform-tag">GitHub Trending (Go) &amp; Coding Agents</span>
              <span class="platform-tag">gastownhall / beads</span>
            </div>

            <h2 class="article-headline">
              "마크다운 TODO 목록은 에이전트가 컨텍스트를 압축하는 순간 쓰레기가 된다" — Git 버전 관리 DB 'Dolt'로 AI 코딩 에이전트의 장기 기억을 지키는 'Beads'
            </h2>

            <div class="article-subheadline">
              세션이 길어질수록 길을 잃고 중복 작업을 반복하는 코딩 에이전트의 '기억 상실증'을 해결하기 위해, 해시 기반 ID(<code>bd-a1b2</code>)와 셀 단위 병합을 지원하는 Dolt SQL 그래프 트래커로 Claude Code·Codex·Cursor의 작업 메모리를 구조화 (MIT)
            </div>
            <p class="article-snippet">
              대형 프로젝트에서 AI 코딩 에이전트에게 며칠짜리 리팩토링을 맡겨본 개발자라면 누구나 겪는 악몽이 있습니다. 컨텍스트 창이 압축(Compaction)되거나 새 세션이 열리면, 에이전트는 방금 전 <code>PLAN.md</code>에 적어둔 체크리스트를 까맣게 잊거나 멀티 브랜치에서 똑같은 ID를 덮어쓰며 충돌을 냅니다. Go와 버전 관리 SQL 엔진 <strong>Dolt</strong>로 구축된 <strong><code>gastownhall/beads</code></strong>(<code>bd</code>)는 휘발성 마크다운 계획을 폐기하고, 선후행 의존성 그래프와 원자적 작업 선점(<code>--claim</code>), 프로젝트 통찰 기억(<code>bd remember</code>)을 코드 저장소 옆에 영구히 심어줍니다(★<strong>29,203</strong>·MIT).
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
              <i data-lucide="flame"></i> 1. 리드: 300번째 턴을 넘기며 기억을 잃어버린 코딩 에이전트의 참사
            </h3>
            <p>
              "어제 네가 끝냈다고 했던 인증 모듈 테스트가 왜 다시 미완료로 돌아가 있지?" AI 코딩 에이전트와 일주일 이상 호흡을 맞춰본 엔지니어라면 한 번쯤 터미널을 향해 내뱉어 봤을 질문이다. 에이전트에게 복잡한 기능을 시키면 처음에는 그럴듯한 <code>TODO.md</code>를 써 내려가지만, 파일 수십 개를 읽고 컨텍스트 요약(Compaction)을 두세 번 거치는 순간 에이전트는 지금 어떤 선행 작업이 끝났는지, 어떤 하위 작업이 블로킹되어 있는지 맥락을 완전히 놓쳐버린다.
            </p>
            <p>
              더 심각한 문제는 여러 에이전트가 동시에 <code>git worktree</code>를 파고 들어가 작업할 때 벌어진다. 순차 번호(<code>#1</code>, <code>#2</code>)나 평면 마크다운 파일을 쓰는 순간 병합 충돌(Merge Conflict)이 터지고, Jira나 GitHub Issues 같은 외부 웹 트래커는 에이전트가 오프라인·로컬 브랜치 단위로 1밀리초마다 읽고 쓰기엔 너무 무겁고 느리다. <strong><code>gastownhall/beads</code></strong>(CLI 명칭 <code>bd</code>, v1.3.4)는 바로 이 "AI 에이전트 전용 로컬·분산 이슈 그래프"라는 빈자리를 정확히 찔러 2만 9천여 개의 별을 끌어모았다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 텍스트 파일이 아니라 'Dolt 기반 그래프 데이터베이스'여야 했는가
            </h3>
            <p>
              <code>Beads</code>의 핵심 통찰은 간단하다. <strong>에이전트의 작업 계획은 선형 목록이 아니라 방향성 의존 그래프(DAG)이며, 그 그래프 자체도 소스코드처럼 브랜치·푸시·병합이 가능해야 한다</strong>는 것이다. 이를 위해 Beads는 Git처럼 커밋·브랜치·디프가 가능한 SQL 데이터베이스인 <strong>Dolt</strong>를 내부 저장소 엔진으로 채택했다.
            </p>

            <div class="editorial-quote">
              <p>
                "Beads는 코딩 에이전트에게 영구적이고 구조화된 기억을 제공합니다. 지저분한 마크다운 계획을 의존성 인지 그래프로 대체해 에이전트가 장기 작업에서도 맥락을 잃지 않게 합니다. <strong>Dolt 기반의 셀 단위 병합(Cell-level Merge)과 해시 ID(<code>bd-a1b2</code>)는 여러 에이전트·브랜치가 동시에 일해도 충돌을 원천 차단합니다.</strong>"
              </p>
              <small>— gastownhall/beads (bd v1.3.4) 공식 아키텍처 문서 (MIT · ★29,203)</small>
            </div>

            <p>
              에이전트는 매 세션 시작 시 <code>bd prime</code> 한 번으로 현재 그래프 상태와 프로젝트 핵심 규칙을 재주입받고, <code>bd ready</code>를 호출해 "선행 블로커가 모두 풀려 지금 당장 착수 가능한 일감"만 JSON으로 깔끔하게 받아 간다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 해시 ID, 원자적 선점(Claim), 그리고 계층적 스텔스 메모리
            </h3>
            <p>
              <code>bd</code>가 1인 개발자부터 다중 에이전트 오케스트레이션 파이프라인까지 매끄럽게 녹아드는 기술적 장치들은 에이전트의 행동 패턴을 철저히 역산해 설계되었다:
            </p>
            <ul>
              <li><strong>해시 기반 계층 ID &amp; 무충돌 병합:</strong> 모든 작업(Bead)에는 순번 대신 <code>bd-a3f8</code>(에픽) &rarr; <code>bd-a3f8.1</code>(태스크) &rarr; <code>bd-a3f8.1.1</code>(서브태스크) 식의 해시 기반 계층 ID가 부여된다. 서로 다른 브랜치에서 두 에이전트가 동시에 일감을 만들어도 ID가 겹치지 않으며, Dolt의 셀 단위 병합과 <code>bd dolt push/pull</code>로 다른 머신·에이전트와 그래프 상태를 즉시 동기화한다.</li>
              <li><strong>의존성 게이트 &amp; 원자적 <code>--claim</code>:</strong> <code>bd dep add &lt;child&gt; &lt;parent&gt;</code>로 블로킹·부모자식·관련 링크를 걸면 선행 작업이 <code>bd close</code>되기 전까지 하위 작업은 <code>bd ready</code> 목록에 아예 나타나지 않는다. 부모 에픽을 <code>bd defer --until</code>로 미루면 직계 자식까지 자동으로 숨겨졌다가 날짜가 되면 일제히 깨어난다. 에이전트가 작업을 집을 때는 <code>bd update &lt;id&gt; --claim</code>으로 담당자 지정과 진행 상태 전환을 원자적으로 처리해 중복 착수를 막는다.</li>
              <li><strong>장기 통찰 기억(<code>bd remember</code>) &amp; 스텔스 모드:</strong> <code>bd remember "API v2 인증 주의사항"</code>으로 저장한 프로젝트 통찰은 향후 컨텍스트가 초기화되어도 <code>bd prime</code> 실행 시 자동 주입된다. 또한 공유 오픈소스 저장소에 개인용 <code>.beads</code> 커밋을 남기기 싫은 개발자를 위해 <code>bd init --stealth</code>(로컬 전용)와 <code>bd init --contributor</code>(별도 계획 저장소 라우팅)를 제공하며, <code>bd setup claude</code>·<code>codex</code>·<code>cursor</code>로 훅과 <code>AGENTS.md</code>까지 자동 설치한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Beads (bd) + Dolt 에이전트 영구 그래프 메모리 &amp; 다중 에이전트 동기화 흐름</span>
                <span class="schematic-badge">Go CLI · Dolt Versioned SQL · Hash IDs (bd-a1b2)</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box">
                  <div class="schematic-box-title">1. Agent Context &amp; Discovery</div>
                  <div class="schematic-desc">
                    <code>bd prime</code>으로 규칙·장기 통찰(<code>bd remember</code>) 주입<br>
                    <code>bd ready</code>가 블로커 없는 착수 가능 작업만 필터링<br>
                    Claude Code · Codex · Cursor 네이티브 훅/<code>AGENTS.md</code>
                  </div>
                </div>
                <div class="schematic-box accent">
                  <div class="schematic-box-title">2. Atomic Claim &amp; DAG Gates</div>
                  <div class="schematic-desc">
                    <code>bd update &lt;id&gt; --claim</code> 원자적 작업 선점<br>
                    계층 해시 ID(<code>bd-a3f8.1.1</code>) &amp; <code>blocks/relates-to</code><br>
                    <code>bd close</code> 시 후속 차단 해제(Unblock) 자동 연쇄
                  </div>
                </div>
                <div class="schematic-box">
                  <div class="schematic-box-title">3. Dolt Cell-Level Sync</div>
                  <div class="schematic-desc">
                    <code>bd dolt push / pull</code>로 멀티 머신·에이전트 동기화<br>
                    Git 브랜치·워크트리 병행 시에도 셀 단위 무충돌 병합<br>
                    <code>--stealth</code> / <code>--contributor</code> 모드로 업스트림 오염 0
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal" class="showcase-icon"></i>
                <span class="showcase-title">beads.gascity.com 공식 문서 &amp; 아키텍처 포털 — v1.3.4 Dolt 기반 그래프 트래커 명세</span>
              </div>
              <img src="../assets/images/demo_beads.png" alt="Beads Official Documentation Portal on GasCity" class="showcase-img">
              <p class="showcase-caption">
                ▲ beads.gascity.com 실화면: 컨텍스트 손실(Context Loss)을 생존하는 AI 코딩 에이전트 전용 Dolt 기반 의존성 그래프 트래커 설계 철학.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 &amp; 도구 생태계 분기점: 이슈 트래커의 주인이 '인간 PM'에서 'AI 에이전트'로 이동하다
            </h3>
            <p>
              지난 20년간 Jira와 Linear는 '인간 프로젝트 매니저가 주간 스프린트를 보고 칸반 보드를 드래그하기 좋게' 진화해 왔다. 그러나 하루에 수백 개의 하위 작업을 생성하고 쪼개고 닫아대는 AI 에이전트 스웜(Swarm) 시대에 웹 UI 중심의 트래커는 병목 그 자체다.
            </p>
            <ul>
              <li><strong>'기억 계층'의 코드화(Memory-as-Code):</strong> <code>Beads</code>가 증명한 것은 에이전트의 작업 상태가 프롬프트 히스토리나 일회성 채팅 로그 안에 갇혀 있어서는 안 된다는 사실이다. 작업 그래프가 Git 저장소 및 Dolt와 나란히 버전 관리될 때 비로소 오늘 멈춘 리팩토링을 내일 다른 모델(예: Claude에서 Codex나 로컬 모델)에게 그대로 넘겨 이어 달리게 할 수 있다.</li>
              <li><strong>멀티 에이전트 오케스트레이션의 표준 버스:</strong> 단독 에이전트 1명이 일할 때보다 4~8명의 에이전트가 동시에 PR을 쏟아낼 때 <code>bd</code>의 가치는 기하급수적으로 커진다. 에이전트들이 서로의 진행 상황을 <code>bd ready</code>와 <code>--claim</code>으로 조율하는 구조는 향후 엔터프라이즈 AI 개발 플랫폼의 핵심 미들웨어로 자리 잡을 가능성이 높다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 똑똑한 모델보다 무서운 것은 '어제 한 일을 잊지 않는' 에이전트다
            </h3>
            <p>
              모델 벤치마크 점수가 몇 퍼센트 오르는 것보다 실무 엔지니어가 더 절실히 바라는 것은, 어제 내린 아키텍처 결정과 아직 남은 버그 세 개를 오늘 아침에도 정확히 기억하는 동료다.
            </p>
            <p>
              <code>Beads</code>는 화려한 자율성 대신 '망각하지 않는 자료구조'라는 가장 정직한 엔지니어링 해법을 택했다. 흩어지는 마크다운 줄글 대신 버전 관리되는 그래프의 구슬(Beads)을 꿰기 시작한 순간, 코딩 에이전트는 단발성 챗봇을 넘어 비로소 장기 프로젝트를 완주할 수 있는 기억력을 손에 넣었다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=beads+bd+ai+agent+memory+dolt" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://beads.gascity.com/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="external-link"></i> Beads 공식 문서 포털
              </a>
              <a href="https://github.com/gastownhall/beads" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
