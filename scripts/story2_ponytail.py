# -*- coding: utf-8 -*-
# Story 2: DietrichGebert/ponytail

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] DietrichGebert/ponytail                           -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_ponytail.jpg" alt="Ponytail Lazy Senior Dev AI Agent Ruleset Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 오늘 ★1,323 (총 ★211,858 · 포크 12,754) · v5.4.0</span>
              <span class="platform-tag">Agent Discipline</span>
              <span class="platform-tag">DietrichGebert / ponytail</span>
            </div>

            <h2 class="article-headline">
              "코드 53% 줄이고 테스트는 98% 챙긴 '게으른 시니어' 에이전트" — 21만 스타 <code>Ponytail v5.4</code>, 10라운드 자동 리뷰 PR까지 열다
            </h2>

            <div class="article-subheadline">
              티켓 하나 주면 격리된 워크트리에서 PR을 만들고 신선한 리뷰 에이전트가 결함 0건이 될 때까지 최대 10라운드 검증을 돌리는 <code>/ponytail-task-to-pr</code> 탑재
            </div>
            <p class="article-snippet">
              코딩 에이전트에게 날짜 선택기 하나를 부탁하면 외부 패키지 3개와 335줄짜리 커스텀 달력을 짜 와서 리뷰어를 질식시키곤 합니다. 누적 <strong>211,858스타</strong>라는 대기록을 세운 <strong><code>DietrichGebert/ponytail</code></strong>(오늘 <strong>+1,323스타</strong>)은 이 과잉 엔지니어링의 역병을 '브라우저 기본 input 재사용 10줄'로 쳐내는 시니어 개발자 사고방식 스킬셋입니다. 12월 12일 출시된 <strong><code>v5.4.0</code></strong>은 티켓을 받아 브랜치·테스트·PR 생성 후 맥락이 단절된 새 리뷰어와 최대 10라운드 교차 검증을 도는 <code>/ponytail-task-to-pr</code>까지 추가하며 오늘 다시 트렌딩 최상단에 올랐습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 50줄짜리 PR을 말없이 1줄로 지워버리던 그 사수가 에이전트 안으로 들어왔다
            </h3>
            <p>
              어느 회사에나 버전 관리 시스템보다 오래 살아남은 시니어 개발자가 한 명씩 있다. 둥근 안경 너머로 50줄짜리 추상화 클래스를 말없이 훑어보더니 기존 유틸리티 한 줄로 바꿔놓고 자리로 돌아가는 사람. AI 코딩 에이전트 시대 들어 개발자들이 가장 그리워한 것도 바로 그 '게으른 천재 사수'의 감각이었다. 최신 모델들은 의욕이 너무 넘쳐서 10줄이면 끝날 수정에도 팩토리 패턴과 캐시 레이어, 중복 헬퍼 300줄을 쉼 없이 토해냈다.
            </p>
            <p>
              <strong><code>DietrichGebert/ponytail</code></strong>은 단 하나의 핵심 프롬프트(<code>SKILL.md</code> 및 경량 <code>AGENTS.md</code>)와 20종 에이전트 호스트 어댑터로 그 시니어의 뇌를 Claude Code·Codex·Cursor·OpenCode·Gemini CLI·Antigravity에 통째로 이식한다. "가벼운 한 줄짜리 트릭"이 아니라, Opus 5.5 기준 39개 실제 과제(FastAPI+React 저장소 포함)를 5회 반복 벤치마크한 결과 <strong>코드량 53% 감소, 소요 시간 41% 단축, 비용 26% 절감, 출력 토큰 45% 절감</strong>을 기록하면서도 위험 로직에 테스트가 동반되는 비율은 <strong>68%에서 98%로</strong> 오히려 치솟았다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>규칙은 단 한 번도 '토큰을 최소로 쓰라'가 아니었다.</strong> '작업에 꼭 필요한 것만 쓰되 검증·예외 처리·보안·접근성은 절대 깎지 마라.' <strong>코드는 억지로 압축해서가 아니라, 불필요한 가정이 사라져서 작아지는 것이다.</strong>"
              </p>
              <small>— DietrichGebert/ponytail v5 벤치마크 및 설계 원칙 문서 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: <code>v5.4.0</code>과 12월 13일 보드 업데이트가 열어젖힌 자율 PR 루프
            </h3>
            <p>
              <code>Ponytail</code>이 21만 스타를 넘기고도 오늘 다시 +1,323스타를 쓸어 담은 기폭제는 12월 12일 릴리스된 <strong><code>v5.4.0</code></strong>과 13일 후속 커밋이다. 기존 <code>v5.3</code>이 Claude Code 프롬프트 상단에 실시간 비용·토큰·재사용률·테스트 통과 여부를 띄우는 <code>The Band</code>와 로컬 대시보드(<code>Board</code>)를 도입해 가시성을 확보했다면, <code>v5.4.0</code>은 아예 <strong>티켓에서 리뷰 완료 PR까지 완주하는 <code>/ponytail-task-to-pr</code> 파이프라인</strong>을 꺼내 들었다.
            </p>
            <p>
              개발자가 이슈나 요구사항을 던지면 에이전트는 먼저 계획을 복창해 승인('go')을 받은 뒤, 독립된 Git <code>worktree</code>와 브랜치를 파서 여러 작업을 동시에 병렬 처리한다. 구현과 테스트 작성, GitHub PR 오픈이 끝나면 <strong>직전 대화 이력을 전혀 모르는 완전히 새로운 <code>ponytail-review</code> 에이전트</strong>가 투입되어 PR 전체를 읽고 인라인 코멘트를 단다. 작성 에이전트는 각 지적을 판단해 수정·답변·해결(resolve)하고, 거절한 지적은 사유를 붙여 다음 라운드 리뷰어에게 넘긴다. 이 루프는 리뷰어가 "결함 없음"을 선언할 때까지 <strong>최대 10라운드</strong> 자동 회전하며, 최종 머지 버튼만큼은 끝까지 인간에게 남겨 둔다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 7단계 의사결정 사다리와 적대적 교차 리뷰 아키텍처
            </h3>
            <p>
              어떻게 코드를 절반 이하로 줄이면서도 6개 보안 과제(SQL 인젝션·경로 탐색·위조 토큰·레이트 리미팅·기형 CSV·캐싱) 30회 실행을 전부 통과하고, 심지어 심어둔 버그 탐지율을 46%에서 66%로 끌어올렸을까? 핵심은 코드를 쓰기 전에 강제 통과하는 '사다리(The Ladder)'와 diff 밖을 추적하는 리뷰 구조다:
            </p>
            <ul>
              <li><strong>7단계 최소 개입 사다리 (The Ladder):</strong> 문제를 완전히 읽고 호출 흐름을 추적한 뒤에만 사다리를 탄다. ① 이게 존재해야 하는가 → ② 저장소에 이미 있는가(Before/After 사례: 335줄 달력 대신 기존 <code>Input</code>에 <code>type="date"</code> 적용해 10줄 완료) → ③ 표준 라이브러리에 있는가 → ④ OS/브라우저 네이티브 기능인가 → ⑤ 이미 설치된 패키지인가 → ⑥ 한 줄로 끝나는가 → ⑦ 그제야 최소 구현 + 분기·루프·파서·결제·보안 로직용 소형 테스트 1개 추가.</li>
              <li><strong>Diff 밖 크래시까지 잡는 <code>/ponytail-review</code> &amp; <code>/ponytail-audit</code>:</strong> 기존 린터나 단순 리뷰어는 변경된 diff 줄만 본다. Ponytail 리뷰어는 필드를 개명했을 때 수정되지 않은 <code>src/routes/feed.js</code> Atom 피드가 전 요청에서 터지는 문제까지 호출 그래프를 따라 100% 잡아낸다(미적용 시 78%).</li>
              <li><strong>로컬 세션 계보 추적 (<code>Band</code> + <code>Board</code> + PowerShell 훅):</strong> <code>v5.4.0</code>에서는 Windows PowerShell·<code>cmd.exe</code> 훅과 포크 세션·워크트리 복사본·서브에이전트 시간까지 빠짐없이 집계하며, 12월 13일 커밋(<code>#1652</code>)으로 채팅 단위 활동 그룹화와 관련 실행 사이드바 뷰까지 보강했다.</li>
              <li><strong><code>shortcut:</code> 부채 원장 (<code>/ponytail-debt</code>):</strong> 불가피하게 타협한 임시 코드는 <code>shortcut:</code> 마커와 재방문 조건을 남기게 하고, <code>/ponytail-debt</code> 명령으로 사내 기술 부채 장부로 자동 수확한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Ponytail v5.4.0 7단계 코드 절제 사다리 &amp; 10라운드 Task-to-PR 루프</span>
                <span class="schematic-badge">20+ Agents · Claude Code / Codex / Cursor · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Codebase-First Ladder</div>
                  <div class="schematic-desc">
                    기존 코드·표준 라이브러리·네이티브 API 우선 탐색<br>
                    보안·유효성·접근성 타협 없이 <strong>코드 53% 절감</strong><br>
                    분기·결제·보안 로직마다 <strong>소형 테스트 98% 동반</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Isolated Worktree &amp; Band</div>
                  <div class="schematic-desc">
                    <strong><code>/ponytail-task-to-pr</code></strong> worktree 격리 구현<br>
                    비용·토큰·재사용률·테스트 상태 실시간 Band 표시<br>
                    채팅 계보·서브에이전트 비용 <strong>Board 로컬 CSV 집계</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Fresh Reviewer Loop (≤10)</div>
                  <div class="schematic-desc">
                    대화 이력 0인 신규 <strong><code>ponytail-review</code></strong> 인라인 지적<br>
                    수정·답변·기각 사유 전달 후 차기 라운드 재검증<br>
                    지적 0건 달성 시 대기 (<strong>최종 머지는 인간만 실행</strong>)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="scissors" class="showcase-icon"></i>
                <span class="showcase-title">공식 사이트 및 v5.4 벤치마크 인터페이스 — ponytail.dev</span>
              </div>
              <img src="../assets/images/demo_ponytail.png" alt="Ponytail 5.4 Half the code And yet better Official Showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ Ponytail 5.4 공식 웹사이트(ponytail.dev) 메인 화면. AI가 작성한 과잉 달력 컴포넌트(배경 코드)에서 불필요한 90%를 잘라내고 브라우저 네이티브 date 입력 10줄로 대체해 코드 -53%·속도 +41%·비용 -26%를 달성한 핵심 철학과 `Task-to-PR` 워크플로우를 제시한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: "바이브 코딩의 기술 부채" 시장을 겨냥한 MIT 규율 레이어
            </h3>
            <p>
              2026년 엔터프라이즈 엔지니어링 팀들이 겪는 최대 고통은 "AI가 코드를 못 짜는 것"이 아니라 <strong>"AI가 유지보수 불가능한 중복 코드를 너무 빨리 쏟아내 리뷰어와 CI 비용이 폭발하는 것"</strong>이다. 수많은 상용 AI 코드 리뷰 SaaS가 PR당 과금을 내세우며 진입하고 있지만, Ponytail은 정반대의 위치에서 시장을 흔들고 있다.
            </p>
            <ul>
              <li><strong>벤더 종속 없는 <code>MIT</code> 크로스 호스트 규율:</strong> 특정 IDE나 클라우드 리뷰 SaaS를 강제하지 않고 Claude Code, Codex CLI, Devin CLI, OpenCode, Gemini, Cursor, Windsurf, Cline, Hermes Agent 등 20개 이상의 에이전트 호스트를 단일 저장소로 묶었다.</li>
              <li><strong>토큰 경제학과 신뢰 검증의 결합:</strong> 생성 단계에서 출력 토큰을 45%, 총 API 비용을 26% 깎아주는 동시에, 보안상 공급망 변조 우려를 차단하기 위해 제작자 스스로 "절대 <code>.exe</code>나 <code>.dll</code>을 배포하지 않는다"는 무결성 원칙을 명시했다. PR 생성은 자동화하되 최종 머지는 인간 권한으로 못 박은 점은 규제 산업 팀들이 자율 에이전트를 도입할 때의 표준 안전선(Human-in-the-loop)으로 부합한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 작성하지 않은 코드가 가장 완벽하게 확장된다
            </h3>
            <p>
              작성자가 FAQ에 남긴 농담 섞인 문장, <em>"확장성은 어떤가요? 당신이 절대 작성하지 않은 코드는 버그 0개, CVE 0개, 영구 가동률 100%로 무한히 확장됩니다"</em>는 AI 시대의 가장 묵직한 엔지니어링 경구다.
            </p>
            <p>
              <strong><code>DietrichGebert/ponytail</code></strong> <code>v5.4.0</code>은 AI에게 더 빨리 타자를 치게 채찍질하는 대신, 손가락을 키보드에서 떼고 저장소를 먼저 읽게 만든 뒤 스스로 10라운드 리뷰까지 견디게 한다. 더 똑똑한 모델이 나올수록 오히려 역설적으로, '덜 쓰는 규율'의 가치는 더 비싸지고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Ponytail+AI+coding+agent+skill+task+to+pr" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://ponytail.dev/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 사이트 방문 (ponytail.dev)
              </a>
              <a href="https://github.com/DietrichGebert/ponytail" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
