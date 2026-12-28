# -*- coding: utf-8 -*-
# Story 1: Panniantong/Agent-Reach (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] Panniantong/Agent-Reach : COVER STORY             -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_agent_reach_dec29.jpg" alt="Agent-Reach AI Agent Universal Web Eyes Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 일간 1위 +2,228★ (누적 ★128,556 · MIT)</span>
              <span class="platform-tag">Python 3.10+ / Local Browser Session + Cloud MCP</span>
              <span class="platform-tag">Panniantong / Agent-Reach</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"API 요금제와 로그인 장벽을 넘어, AI 에이전트에게 진짜 인터넷의 눈을 달아주다" : 14개 플랫폼 무료 직결 CLI <code>Agent Reach</code></span>
            </h2>

            <div class="article-subheadline">
              YouTube 자막·음성부터 Reddit 전체 스레드, X, 샤오홍슈, 빌리빌리, V2EX, GitHub 이슈까지 — 단 한 줄 설치 프롬프트로 Claude Code·Codex·Cursor·OpenClaw에 웹 시각을 꽂는 오픈소스 표준
            </div>
            <p class="article-snippet">
              오늘 GitHub Trending 전체 1위(하루 <strong>+2,228스타</strong>, 누적 <strong>128,556스타</strong>)를 석권한 <strong><code>Panniantong/Agent-Reach</code></strong>는 AI 비서가 번번이 막히던 '로그인 벽'과 '동적 렌더링 사각지대'를 정면 돌파합니다. 일반 웹 검색이 스니펫 몇 줄만 주워 오는 사이, <code>Agent Reach</code>는 사용자의 로컬 Chrome 세션 쿠키를 격리 복제해 14개 플랫폼의 본문·댓글·영상 자막을 API 수수료 0원으로 읽어 들이고, 웹/모바일 에이전트를 위한 원격 MCP 클라우드까지 열어 젖혔습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 검색창은 열려 있지만 '진짜 대화' 앞에서는 장님이었던 AI 에이전트
            </h3>
            <p>
              오늘날 거의 모든 AI 코딩 에이전트와 챗봇이 '웹 검색(Web Search)' 도구를 기본 탑재하고 있지만, 현업 개발자나 리서처가 조금만 깊이 들어가면 어김없이 거대한 유리벽에 부딪힌다. Reddit 스레드의 핵심은 본문이 아니라 수백 개의 중첩 댓글에 있고, YouTube 기술 강연의 알맹이는 영상 설명란이 아니라 40분짜리 자막·음성 트랙에 들어 있으며, 샤오홍슈(RedNote)·빌리빌리·V2EX·링크드인 채용 공고는 로그인과 안티봇 장벽 뒤에서 일반 검색 크롤러를 돌려세운다.
            </p>
            <p>
              이 간극을 메우려다 보면 개발자는 순식간에 API 비용 지옥에 빠진다. X(트위터) 엔터프라이즈 API, 레딧 상용 쿼리, 유튜브 트랜스크립트 프록시, 2차 스크래핑 대행 서비스까지 매달 구독료를 얹어야 에이전트가 겨우 인터넷을 읽는다. 오늘 GitHub 일간 트렌딩 1위에 오른 MIT 라이선스 프로젝트 <strong><code>Panniantong/Agent-Reach</code></strong>는 바로 그 지점에 칼을 댔다. 사용자는 복잡한 CLI 플래그를 외울 필요조차 없다. Claude Code, Codex, Cursor, OpenClaw, WorkBuddy에 <code>docs/install.md</code> URL 한 줄을 던져 주면, 에이전트가 스스로 환경을 점검해 <code>~/.agent-reach/</code> 디렉터리 하나에 14개 채널의 눈을 장착한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>대부분의 AI 비서는 웹 검색을 갖고 있지만, 로그인 뒤에 숨은 커뮤니티 스레드와 영상 자막·댓글 앞에서는 여전히 멈춰 선다. Agent Reach는 읽기 전용(Read-Only) 원칙 아래 로컬 로그인 상태를 안전하게 분리해 AI에게 온전한 인터넷 문맥을 건넨다.</strong>"
              </p>
              <small>— Panniantong/Agent-Reach 공식 아키텍처 가이드 및 보안 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 12만 8천 명의 개발자가 '또 하나의 스크래퍼'가 아니라 여기에 몰렸는가
            </h3>
            <p>
              오픈소스 생태계에는 이미 수많은 웹 스크래퍼와 MCP 서버가 존재한다. 그러나 대부분은 타깃 사이트 하나가 DOM 구조를 바꾸거나 쿠키가 만료되면 즉시 깨지고, 계정 비밀번호를 환경변수에 평문으로 적어 넣으라고 요구해 보안 사고의 불씨가 되곤 했다.
            </p>
            <p>
              <code>Agent Reach</code>가 폭발적인 신뢰를 얻은 이유는 <strong>"철저한 읽기 전용(Read-Only) + 비침습적 세션 격리"</strong>라는 운영 철학에 있다. 기본 채널(Bilibili, V2EX, GitHub 이슈/PR, YouTube 자막·Groq/OpenAI STT, 일반 웹)은 설치 즉시 무인증으로 작동하고, 로그인이 필요한 선택 채널(Reddit, 샤오홍슈, Xueqiu 열토론, LinkedIn)은 사용자의 비밀번호 관리자나 메인 Chrome을 건드리지 않는다. 대신 <strong>독립된 백그라운드 전용 브라우저</strong>를 띄워 해당 사이트의 쿠키만 단발성으로 복사해 로컬에만 보관하며, 글 작성·좋아요·댓글·DM 같은 쓰기 동작은 원천 차단한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>~/.agent-reach/</code> 단일 루트와 로컬-클라우드 이원화 MCP 아키텍처
            </h3>
            <p>
              <code>Agent Reach</code>는 AI 에이전트가 스스로 설치·진단·업그레이드·채널 추가를 수행하는 '에이전트 네이티브(Agent-Native) CLI' 구조로 설계되었다:
            </p>
            <ul>
              <li><strong>1) 제로-설정 에이전트 온보딩 &amp; 단일 디렉터리 격리:</strong> 관리자 권한 없이 <code>uv</code>로 의존성을 격리 설치하며, 모든 바이너리·채널 어댑터·쿠키 상태를 <code>~/.agent-reach/</code> 한곳에 가둔다. 에이전트에게 "Agent Reach 상태 확인해 줘" 혹은 "샤오홍슈 채널 추가해 줘"라고 자연어로 말하면 내부 진단기가 깨진 어댑터를 스스로 찾아 복구한다.</li>
              <li><strong>2) 14개 채널 어댑터 &amp; 멀티모달 트랜스크립트 파이프라인:</strong> <code>agent-reach read &lt;URL&gt;</code> 명령 하나로 URL 도메인을 자동 판별해 GitHub PR 댓글 트리, V2EX 전체 답글, Bilibili/YouTube 자막을 마크다운 컨텍스트로 정제한다. 자막이 없는 영상이나 팟캐스트(XiaoYuZhou 등)는 오디오 스트림만 추출해 Whisper/Groq API로 텍스트화한다.</li>
              <li><strong>3) 웹·모바일 에이전트를 위한 원격 MCP 브리지 (<code>agent-reach.ai/mcp/</code>):</strong> 로컬 터미널 실행이 불가능한 ChatGPT·Claude 웹/모바일 앱, Grok Bot, Manus, Perplexity Computer 사용자를 위해 OAuth 기반 원격 MCP 서버를 병행 제공한다. 클라우드 버전은 로컬 계정과 완전히 분리되어 틱톡·더우인·위챗 공중계정 등 60개 이상의 소스를 24시간 캐시 무료 재사용과 종량제 모델로 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Agent Reach 하이브리드 웹 인텔리전스 &amp; 세션 격리 파이프라인</span>
                <span class="schematic-badge">MIT Open Source · 14 Local Channels · 60+ Cloud MCP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent Intent &amp; Router</div>
                  <div class="schematic-desc">
                    <strong>Claude Code · Codex · OpenClaw</strong><br>
                    자연어 질의 &rarr; <code>agent-reach read/search</code><br>
                    URL·플랫폼 자동 라우팅
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Isolated Local Adapter</div>
                  <div class="schematic-desc">
                    <strong>~/.agent-reach/ + 전용 백그라운드 브라우저</strong><br>
                    단일 사이트 쿠키만 복제 · 암호 저장소 미접근<br>
                    YouTube/Bilibili 자막 + Groq STT 추출
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Clean Context or Cloud MCP</div>
                  <div class="schematic-desc">
                    <strong>Read-Only 정제 마크다운 반환</strong><br>
                    쓰기/좋아요/댓글 차단 (계정 보호)<br>
                    모바일·웹은 <code>agent-reach.ai/mcp/</code> OAuth 연동
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout" class="showcase-icon"></i>
                <span class="showcase-title">공식 웹 &amp; 원격 MCP 포털 화면 — agent-reach.ai</span>
              </div>
              <img src="../assets/images/demo_agent_reach_dec29.png" alt="Agent Reach official website and MCP integration overview" class="showcase-img">
              <p class="showcase-caption">
                ▲ agent-reach.ai 공식 인터페이스. 로컬 오픈소스 CLI(14개 채널 무료)와 ChatGPT·Claude 웹/모바일용 원격 OAuth MCP 커넥터를 나란히 제공해, 환경에 관계없이 에이전트에게 플랫폼 간 교차 리서치 역량을 부여한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 데이터 개방성: "API 유료 장벽과 검색 엔진 독점의 균열"
            </h3>
            <p>
              지난 몇 년간 Reddit과 X(트위터), 대형 콘텐츠 플랫폼들은 AI 학습과 에이전트 트래픽을 막겠다며 무료 API를 폐쇄하고 천문학적인 데이터 라이선스 요금을 부과해 왔다. 반면 Google과 Bing 검색 API는 플랫폼 내부의 깊이 있는 댓글 생태계와 비영어권 버티컬 커뮤니티를 색인하는 데 한계를 드러냈다.
            </p>
            <ul>
              <li><strong>오픈 코어 + 호스팅 프록시 모델:</strong> <code>Agent Reach</code>는 오픈소스 코어(MIT)로 전 세계 개인 개발자의 로컬 머신을 장악한 뒤, 로컬 브라우저나 부계정 관리를 번거로워하는 웹·모바일 에이전트 유저에게 종량제 크레딧 기반의 <code>Agent Reach Cloud</code>를 제안하는 영리한 오픈 코어 비즈니스 모델을 구축했다.</li>
              <li><strong>실전 보안 경계와 PyPI 사칭 주의:</strong> 개발팀은 공식 README를 통해 "PyPI에 올라온 동명의 <code>agent-reach</code> 패키지는 본 프로젝트가 아니므로 절대 설치하지 말라"고 경고하며, 로그인 기반 실험 채널(X·Facebook·Instagram)에서는 반자동 탐지를 피하기 위해 반드시 보조 계정을 사용할 것을 권고하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 검색 결과 10줄을 읽던 AI에서 '커뮤니티 맥락 전체'를 읽는 AI로
            </h3>
            <p>
              에이전트가 똑똑해질수록 병목은 모델의 추론 능력이 아니라 <strong>'에이전트가 실제로 볼 수 있는 현실 데이터의 해상도'</strong>로 이동한다. 요약된 블로그 글 세 줄이 아니라, Reddit 개발자들의 날 선 반박 댓글과 YouTube 영상 27분 지점의 라이브 데모 자막, 그리고 아시아권 커뮤니티의 생생한 현장 반응을 동시에 횡단할 수 있을 때 비로소 에이전트는 검색 도구를 넘어선 리서처가 된다.
            </p>
            <p>
              <strong><code>Agent Reach</code></strong>가 하루 만에 2,200개 넘는 스타를 끌어모은 이유는 단순하다. 거대 플랫폼들이 각자의 담장을 높이 쌓아 올릴 때, 오픈소스 개발자들은 언제나 그 담장 너머를 잇는 가장 얇고 실용적인 사다리를 먼저 만들어 내기 때문이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Agent-Reach+Panniantong+MCP+AI+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://agent-reach.ai" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 Cloud MCP 포털
              </a>
              <a href="https://github.com/Panniantong/Agent-Reach" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
