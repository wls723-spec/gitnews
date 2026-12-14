# -*- coding: utf-8 -*-
# Story 1: paperclipai/paperclip (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] paperclipai/paperclip : COVER STORY               -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_paperclip.jpg" alt="Paperclip AI Agent Company Orchestration Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★352 (총 ★121,919 · 포크 20,374) · MIT · v2026.1214.0</span>
              <span class="platform-tag">Agent Company OS</span>
              <span class="platform-tag">paperclipai / paperclip</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"OpenClaw가 직원 한 명이라면, Paperclip은 회사 전체다" : 12만 스타 <code>Paperclip</code>, AI 에이전트 군단에 조직도·예산·거버넌스를 씌우다</span>
            </h2>

            <div class="article-subheadline">
              Claude Code·Codex·Cursor·Hermes·OpenClaw를 CEO·CTO·엔지니어 조직도로 묶고 <code>v2026.1214.0</code>과 헤드리스 <code>pc</code> CLI·임대형 작업 큐까지 통합한 오픈소스 에이전트 경영 오케스트레이터
            </div>
            <p class="article-snippet">
              터미널 창 20개를 띄워놓고 코딩 에이전트들에게 일일이 프롬프트를 복붙하던 시대가 저물고 있습니다. 누적 <strong>121,919스타</strong>(오늘 <strong>+352스타</strong>)를 기록한 MIT 오픈소스 <strong><code>paperclipai/paperclip</code></strong>은 "PR이 아니라 비즈니스 목표를 관리하라"는 선언 아래, 서로 다른 모델과 하네스(OpenClaw·Claude Code·Codex·Cursor·Gemini CLI·Hermes)를 조직도·예산 한도·승인 게이트로 엮어 24시간 회사를 돌립니다. 몇 시간 전 배포된 <strong><code>v2026.1214.0</code></strong>은 대규모 에이전트 조직에서도 지연 없이 동작하는 보드 페이징과 원격 하트비트 인증 재시도까지 완성하며 '1인 AI 회사'의 표준 컨트롤 플레인으로 부상했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 터미널 20개를 열어둔 개발자는 결국 '비서실장'으로 전락했다
            </h3>
            <p>
              2026년 코딩 에이전트 혁명이 가져온 역설은 기묘했다. 개발자들은 코드를 직접 짜는 노동에서는 해방됐지만, 대신 노트북 화면 가득 띄워놓은 20개의 <code>Claude Code</code>·<code>Codex</code>·<code>OpenClaw</code> 세션을 오가며 "너는 어디까지 했니?", "API 한도 넘지 마", "저쪽 에이전트가 만든 스키마 보고 다시 짜"라고 중계하는 인간 라우터가 되어 버렸다. 에이전트 한 마리는 눈부시게 똑똑해졌지만, 열 마리가 모이면 목표는 흩어지고 토큰 청구서는 폭발하며 누가 어떤 파일과 비밀키를 만졌는지조차 추적할 수 없는 무법지대가 펼쳐졌다.
            </p>
            <p>
              <strong><code>paperclipai/paperclip</code></strong>은 바로 그 통제 불능의 멀티 에이전트 난장판에 '기업의 문법'을 이식했다. 겉보기에는 깔끔한 태스크 매니저처럼 보이지만, 속을 열어보면 정교한 조직도(Org Chart), 부서별 비용 예산, 권한 경계, 목표 정렬(Goal Alignment), 그리고 주기적 하트비트(Heartbeat) 스케줄러가 맞물려 돌아간다. 인간 창업자는 목표("노트 앱을 ARR 100만 달러까지 키워라")와 예산 상한선만 승인하면, CEO 에이전트가 전략을 쪼개 CTO·디자이너·엔지니어 에이전트에게 위임하고 산출물 디프와 스크린샷을 승인 게이트 위로 올려보낸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>OpenClaw가 유능한 직원 한 명이라면, Paperclip은 그 직원들이 일하는 회사 자체다.</strong> 이제 당신이 관리해야 할 것은 낱개의 풀 리퀘스트가 아니라, <strong>조직도와 예산과 목표가 정렬된 자율 조직 전체다.</strong>"
              </p>
              <small>— Paperclip 아키텍처 선언문 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 <code>v2026.1207.0</code>과 <code>v2026.1214.0</code>에서 완성형 '회사 OS'로 진화했는가
            </h3>
            <p>
              초기 멀티에이전트 프레임워크들이 단일 Python 프로세스 안에서 프롬프트 역할극을 돌리는 장난감에 머물렀다면, Paperclip은 Node.js 서버와 React 웹 UI, 데이터베이스 마이그레이션, 그리고 12월 들어 연달아 쏟아진 대규모 릴리스를 통해 실전 운영 체제로 도약했다. 12월 2일 1,222개 커밋을 실은 <code>v2026.1202.0</code>이 실행 중단 시 마지막 저장 지점부터 새 런으로 자동 이어받는 내결함성(Fault Tolerance)을 구축했고, 12월 8일 <code>v2026.1207.0</code>(465커밋)은 GUI 없이 보드를 굴리는 <strong><code>pc</code> CLI</strong>와 <strong><code>paperclipai/sdk</code></strong>, 임대(Lease) 기반 선점형 작업 큐, CAS(Compare-And-Swap) 레이블, 버전별 결과 스키마를 전격 도입했다.
            </p>
            <p>
              그리고 어젯밤(12월 14일 UTC) 정식 승격된 <strong><code>v2026.1214.0</code></strong>(376커밋)은 수십 명의 AI 직원이 동시에 돌아가는 대형 워크스페이스에서도 작업 보드가 100행 제한 없이 전체 페이징으로 즉각 반응하도록 속도를 끌어올리고, 크로스 브라우저 최근 기록 동기화와 원격 프로젝트 하트비트 인증 재시도까지 다듬었다. 에이전트를 "한 번 돌리고 버리는 스크립트"가 아니라 "출근해서 티켓을 클레임하고 리뷰를 받는 상주 직원"으로 다루는 산업 패러다임의 전환점이 눈앞에 놓인 것이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 4대 기둥(Four Pillars)과 하네스 불문 어댑터 아키텍처
            </h3>
            <p>
              Paperclip이 특정 모델 벤더에 종속되지 않고 12만 개가 넘는 스타와 2만 개 이상의 포크를 모은 비결은 철저히 분리된 4대 기둥 설계에 있다:
            </p>
            <ul>
              <li><strong>Agentic Task Manager &amp; 임대형 큐(Lease Queue):</strong> 의도(Intent)를 이슈와 루틴으로 선언하면 에이전트들이 <code>pc</code> CLI나 SDK를 통해 임대(Lease) 락을 걸고 작업을 선점한다. CAS 레이블 충돌 방지와 버전별 결과 스키마 검증을 거친 뒤, 인간은 코드 디프·스크린샷·테스트 결과를 검토해 승인 게이트만 눌러주면 된다.</li>
              <li><strong>인간+에이전트 통합 조직도 &amp; 거버넌스:</strong> 조직도 위계에 따라 위임 권한과 책임자(Responsible User)가 명시되며, 회사·부서 단위로 스코프가 격리된 비밀키(Scoped Secrets)와 토큰 예산 상한선이 강제된다. 권한 밖의 배포나 예산 초과 호출은 게이트웨이 단에서 즉시 차단된다.</li>
              <li><strong>이기종 하네스 어댑터 매트릭스:</strong> OpenClaw, Claude Code, Codex, Cursor(+Cloud), Gemini CLI, OpenCode, Pi, Hermes(+Gateway), Grok Build, Kimi Code 등 시장의 거의 모든 코딩 에이전트를 동일한 조직원 인터페이스로 연결한다. 직무에 따라 CEO는 추론력이 높은 모델로, 반복 QA는 경량 모델로 섞어 채용할 수 있다.</li>
              <li><strong>Agent Employee Training (Skill Studio):</strong> 조직 전체가 공유하는 스킬 스튜디오와 평가셋(Evals), 저장된 테스트 런, 능동적 학습 루프를 내장해 에이전트 직원의 실무 품질을 지속 측정·훈련한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Paperclip v2026.1214.0 멀티 에이전트 컴퍼니 오케스트레이션 구조</span>
                <span class="schematic-badge">Node.js · React · pc CLI &amp; SDK · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Governance &amp; Org Chart</div>
                  <div class="schematic-desc">
                    <strong>비즈니스 목표 &amp; 예산 경계</strong><br>
                    인간-에이전트 혼합 조직도<br>
                    Scoped Secrets · 승인 게이트
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Headless Queue &amp; Heartbeat</div>
                  <div class="schematic-desc">
                    <strong><code>pc</code> CLI + <code>paperclipai/sdk</code></strong><br>
                    Lease 선점 큐 · CAS 레이블<br>
                    중단 복구 재개 · 원격 인증 재시도
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Heterogeneous Agent Workforce</div>
                  <div class="schematic-desc">
                    <strong>Claude · Codex · OpenClaw · Hermes</strong><br>
                    Skill Studio 평가 · 디프/스크린샷 검증<br>
                    24/7 자율 실행 &amp; 모바일 모니터링
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="briefcase" class="showcase-icon"></i>
                <span class="showcase-title">공식 플랫폼 인터페이스 — paperclipai/paperclip (paperclip.ing)</span>
              </div>
              <img src="../assets/images/demo_paperclip.png" alt="Paperclip Official Platform Landing Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ Paperclip 공식 웹 플랫폼(paperclip.ing) 화면. 어떤 벤더의 코딩 에이전트든 하나의 회사 조직도로 묶어 목표·예산·권한·승인 게이트를 통합 관리하는 MIT 오픈소스 컨트롤 플레인의 구조를 소개한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 에이전트 오케스트레이션의 주도권은 모델 회사가 가져가지 못한다
            </h3>
            <p>
              빅테크 모델 기업들은 자사 모델만 쓰는 폐쇄형 에이전트 매니저와 클라우드 워크스페이스에 기업 고객을 가두려 한다. 하지만 기업의 현실은 다르다. 코딩은 Claude나 Codex가 잘하고, 리서치는 Gemini가 빠르며, 사내 보안 규정 때문에 로컬 Ollama나 Hermes 게이트웨이를 섞어 써야 한다. 특정 모델 벤더의 SaaS 안에서는 이런 이기종 조합과 엄격한 사내 예산·비밀키 거버넌스를 동시에 구현할 수 없다.
            </p>
            <ul>
              <li><strong>MIT 라이선스가 열어젖힌 기업 내재화:</strong> <code>paperclipai/paperclip</code>은 핵심 서버·UI·SDK·CLI 전부를 <code>MIT</code>로 공개해 스타트업부터 대기업까지 사내 VPC에 자유롭게 배포하고 커스텀 어댑터를 붙일 수 있게 했다.</li>
              <li><strong>클라우드 대기자 명단과 오픈 코어 전략:</strong> 프로젝트는 오픈소스로 로컬·셀프호스팅 표준을 장악하는 동시에, 별도 호스팅 편의를 원하는 조직을 위해 Paperclip Cloud 대기자 명단을 운영하며 GitLab·Supabase식 상용화 경로를 밟고 있다. 단, 에이전트들이 조직 단위로 24시간 코드와 API를 만지는 만큼, 향후 사고 발생 시 '승인 게이트를 누른 인간 책임자(Responsible User)'의 법적·감사 추적 기록(Audit Trail)이 엔터프라이즈 컴플라이언스의 핵심 기준이 될 전망이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 다음 시대의 스타트업은 코드가 아니라 '조직도 파일'을 커밋한다
            </h3>
            <p>
              불과 2년 전만 해도 개발자의 경쟁력은 프롬프트를 얼마나 정교하게 쓰느냐에 달려 있었다. 이제 프롬프트는 하부 직원의 업무 매뉴얼로 내려갔고, 승부는 어떤 AI 직원들을 어떤 예산과 권한 구조 아래 배치하느냐로 옮겨갔다.
            </p>
            <p>
              <strong><code>paperclipai/paperclip</code></strong>이 12만 개가 넘는 스타를 끌어모으며 오늘 다시 폭발적으로 주목받는 이유는 명확하다. 에이전트 시대의 진정한 1인 기업은 혼자 코딩을 다 하는 슈퍼맨이 아니라, AI 직원들로 구성된 회사의 조직도를 가장 날카롭게 설계하는 아키텍트이기 때문이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Paperclip+AI+agents+company+orchestration+open+source" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://paperclip.ing/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (paperclip.ing)
              </a>
              <a href="https://github.com/paperclipai/paperclip" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
