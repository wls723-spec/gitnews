# -*- coding: utf-8 -*-
# Story 5: langbot-app/LangBot

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 5] langbot-app/LangBot                              -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_langbot.jpg" alt="LangBot Production Agentic IM Platform Editorial Illustration" class="article-thumb-img">
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★301 (총 ★20,073) · v4.12.1 12/8 긴급 릴리즈 · Apache-2.0</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">langbot-app / LangBot</span>
            </div>

            <h2 class="article-headline">
              &quot;대화 한 줄로 봇과 워크플로우를 짜고, 10대 메신저에 동시 출근시키다&quot; — 프로덕션 에이전틱 IM 플랫폼 <code>LangBot v4.12.1</code>
            </h2>
            <p class="article-snippet">
              Slack·Discord·Telegram·LINE·WeChat·Lark·DingTalk마다 따로 봇 서버를 짜고 RAG와 웹훅을 연결하던 노가다를 끝내기 위해, 어제(12월 8일) <code>v4.12.1</code>을 출시하며 오늘 하루 <strong>301스타</strong>(총 ★20,073)가 몰린 <strong><code>langbot-app/LangBot</code></strong>(Apache-2.0)은 시각적 워크플로우 캔버스(Beta)·예약 작업·MCP·Dify/n8n/OpenClaw/Hermes 연동을 한 대시보드에 통합했습니다. 심지어 워크스페이스 어시스턴트에게 파일과 이미지를 던져 한 문장으로 지시하면 캔버스 위에서 봇을 직접 조립하고 테스트까지 마쳐줍니다.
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
              <i data-lucide="flame"></i> 1. 리드: 메신저 플랫폼 10개를 잇느라 정작 'AI 두뇌'를 못 만들던 팀들
            </h3>
            <p>
              사내 슬랙(Slack)이나 디스코드(Discord) 커뮤니티, 혹은 텔레그램·라인·위챗(WeChat)·딩톡(DingTalk)·라크(Lark) 고객 채널에 실전용 AI 에이전트를 심어본 팀이라면 악몽 같은 배관(Plumbing) 작업을 기억한다. 메신저마다 웹훅 서명 규격, 멀티모달 파일 업로드, 스트리밍 갱신, 레이트 리밋, 금칙어 필터가 전부 달라서 정작 LLM 프롬프트나 지식베이스(RAG)를 다듬을 시간이 사라진다.
            </p>
            <p>
              어제(<code>2026-12-08</code>) <code>v4.12.1</code>을 전격 배포하며 오늘 GitHub 트렌딩 2만 스타 고지(오늘 ★301 · 총 ★20,073 · Apache-2.0)를 돌파한 <strong><code>langbot-app/LangBot</code></strong>은 그 반복 노동을 아예 플랫폼 레이어로 끌어올렸다. YAML 설정 파일을 손으로 뜯어고치는 대신 웹 관리 콘솔 하나에서 10종 이상의 글로벌·아시아권 메신저를 동시에 물리고, 그 뒤에 OpenAI·Claude·Gemini·DeepSeek·Ollama 로컬 모델부터 Dify·n8n·Coze·Langflow·Deerflow·OpenClaw·Hermes Agent까지 원하는 두뇌를 자유롭게 갈아 끼운다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>고정된 반복 업무는 시각적 워크플로우에 맡겨라.</strong> 메시지·명령어·스케줄·웹훅으로 시작하는 흐름을 한 문장으로 설명하면, <strong>워크스페이스 어시스턴트가 파일과 이미지를 읽어 캔버스 위에 직접 워크플로우를 조립하고 자가 테스트한 뒤 가동해 준다.</strong>"
              </p>
              <small>— langbot-app / LangBot v4.12.0–v4.12.1 릴리즈 노트 &amp; 공식 아키텍처 (Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '단순 챗봇 래퍼'에서 '메신저 상주형 자율 운영체제'로의 진화
            </h3>
            <p>
              12월 4일 <code>v4.12.0</code>과 12월 8일 <code>v4.12.1</code> 연타 릴리즈가 던지는 메시지는 분명하다. 이제 메신저 봇은 누군가 <code>/ask</code>를 쳐야만 한 마디 대답하는 수동적 Q&amp;A 창구가 아니다. <strong>예약 작업(Scheduled Tasks)</strong>으로 매일 아침 리포트를 쏘고, 플랫폼 이벤트나 외부 웹훅을 받아 장애 알림을 요약하며, 복잡한 고객 문의는 플러그인을 통해 인간 상담원에게 이관(Handoff)하는 프로덕션 업무 노드다.
            </p>
            <p>
              특히 이번 <code>v4.12.0–v4.12.1</code>에서 대대적인 DB 마이그레이션(<code>0054~0067</code>)을 단행하며 봇별로 독립된 메시지 정책과 명령어 프리픽스(<code>!</code> 또는 <code>/</code>)를 분리하고, 워크스페이스 어시스턴트에 파일·이미지 첨부 이해 능력과 플러그인 웹훅/명령 응답 실시간 모니터링을 추가한 점은 엔터프라이즈 실전 운영자들의 요구를 정면으로 반영한 결과다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 멀티 파이프라인 오케스트레이션 × 비주얼 워크플로우 × MCP 플러그인 마켓
            </h3>
            <p>
              LangBot이 10개 이상의 이질적인 메신저 프로토콜을 단일 코드베이스(Python 3.11~3.14)로 통합 운영하는 구조는 3계층으로 나뉜다:
            </p>
            <ul>
              <li><strong>유니버설 IM 어댑터 &amp; 봇 단위 거버넌스:</strong> Discord·Telegram·Slack·LINE·WeChat·WeCom·Lark·DingTalk·QQ·KOOK·Matrix를 어댑터 계층에서 정규화된 이벤트 스트림으로 변환한다. 각 봇은 독립된 접근 제어, 레이트 리밋, 민감어 필터링, 명령어 규칙을 갖고 별도 파이프라인을 탄다.</li>
              <li><strong>비주얼 워크플로우 캔버스(Beta) &amp; 워크스페이스 어시스턴트:</strong> 메시지·명령·정기 스케줄·웹훅 트리거에서 출발해 분류→모델/에이전트 호출→외부 API/데이터 저장→메신저 응답까지 노드 그래프로 엮는다. <code>v4.12.1</code>에서는 첨부된 문서·이미지를 어시스턴트가 직접 읽어 워크플로우를 자동 생성·검증하고, 추론 과정 제거 여부까지 Runner 설정에 통합한다.</li>
              <li><strong>내장 RAG + 외부 에이전트 러너(Runner) + MCP 생태계:</strong> 내장 지식베이스(RAG)는 물론 Dify·Coze·n8n·Langflow·OpenClaw·Hermes Agent를 Runner로 꽂고, MCP(Model Context Protocol) 서버와 이벤트 기반 플러그인 마켓(<code>space.langbot.app</code>)으로 툴 호출을 무한 확장한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">LangBot v4.12.1 멀티 메신저 에이전틱 파이프라인 &amp; 비주얼 워크플로우 구조</span>
                <span class="schematic-badge">Python 3.11~3.14 · 10+ IM Channels · MCP · Apache-2.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Omnichannel IM Adapters</div>
                  <div class="schematic-desc">
                    Slack·Discord·Telegram·LINE·WeChat·Lark<br>
                    메시지·스케줄·웹훅·플랫폼 이벤트 수집<br>
                    봇별 독립 <strong>접근제어·레이트리밋·금칙어 필터</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Visual Workflow &amp; Runners</div>
                  <div class="schematic-desc">
                    어시스턴트가 파일·이미지 읽고 <strong>캔버스 자동 구축</strong><br>
                    OpenAI·Claude·DeepSeek·Ollama + 내장 RAG<br>
                    <strong>Dify·n8n·OpenClaw·Hermes</strong> 멀티 파이프라인
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. MCP Tools &amp; Live Monitor</div>
                  <div class="schematic-desc">
                    MCP 프로토콜 + 수백 종 플러그인 마켓 연동<br>
                    플러그인 웹훅·토큰·명령 응답 <strong>실시간 관제</strong><br>
                    복잡한 문의 시 인간 상담원 즉시 이관
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout-dashboard" class="showcase-icon"></i>
                <span class="showcase-title">웹 관리 콘솔 및 라이브 디버그 챗 실화면 — langbot-app/LangBot</span>
              </div>
              <img src="../assets/images/demo_langbot.png" alt="LangBot Web Dashboard and Live Debug Chat UI" class="showcase-img">
              <p class="showcase-caption">
                ▲ GitHub 공식 저장소에 공개된 LangBot 통합 웹 대시보드 실화면. 좌측 네비게이션에서 모델·플러그인·지식베이스·파이프라인을 관리하고 우측 라이브 디버그 채팅으로 즉시 응답과 실행 로그를 검증할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 운영 유의점: 폐쇄형 SaaS 봇 빌더와 셀프호스팅의 분기점
            </h3>
            <p>
              LangBot의 성장세는 기업과 커뮤니티가 왜 폐쇄형 챗봇 SaaS 대신 오픈소스 플랫폼으로 회귀하는지 잘 보여준다:
            </p>
            <ul>
              <li><strong>데이터 주권과 벤더 락인 탈출:</strong> 고객 대화 로그와 사내 문서 RAG, API 키를 서드파티 챗봇 SaaS에 맡기지 않고 자사 서버나 Docker·PostgreSQL 환경에 완전 셀프호스팅(또는 LangBot Cloud 선택)할 수 있으며, 봇을 새로 만들 때마다 채널별 개발을 반복하지 않아도 된다.</li>
              <li><strong>대규모 스키마 전환기 운영 주의점:</strong> 공식 <code>v4.12.0–v4.12.1</code> 릴리즈 노트에서도 강조하듯, 파이프라인 단위 설정이 봇 단위 정책으로 이관되며 DB 마이그레이션 <code>0054~0067</code>이 한꺼번에 적용된다. 기존 운영 인스턴스를 업그레이드할 때는 <code>data/</code> 디렉토리와 PostgreSQL 백업을 먼저 확보하고, 베타 상태인 워크플로우 캔버스의 엣지 케이스를 스테이징에서 검증하는 신중함이 요구된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 사용자를 새 앱으로 부르지 마라, AI가 지금 있는 대화방으로 걸어 들어가라
            </h3>
            <p>
              아무리 뛰어난 AI 에이전트를 만들어도 사용자가 별도 웹페이지에 로그인해 프롬프트를 복붙해야 한다면 조직에 뿌리내리지 못한다.
            </p>
            <p>
              <strong><code>langbot-app/LangBot</code></strong>은 그 마지막 마찰을 없앤다. <strong>팀과 고객이 이미 하루 종일 켜두고 있는 슬랙·디스코드·텔레그램·위챗 대화방 안으로 RAG와 워크플로우, MCP 에이전트를 통째로 출근시키는 순간</strong>, AI는 데모가 아니라 진짜 동료가 된다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=LangBot+open+source+AI+IM+bot+platform" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://langbot.app/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지 &amp; 클라우드
              </a>
              <a href="https://github.com/langbot-app/LangBot" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
