# -*- coding: utf-8 -*-
# Story 4: CopilotKit/OpenBot

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] CopilotKit/OpenBot                                -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_openbot.jpg" alt="CopilotKit OpenBot Self-Hostable Enterprise AI Coworker Workspace Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="layers" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🏢 오늘 ★223 (총 ★15,509) · MIT · v1.2.18</span>
              <span class="platform-tag">Enterprise AI Workspace</span>
              <span class="platform-tag">CopilotKit / OpenBot</span>
            </div>

            <h2 class="article-headline">
              "Grok Bot과 폐쇄형 클라우드 비서 시대는 끝났다 — AG-UI와 쿠버네티스로 내 인프라 위에 세우는 AI 동료 워크스페이스" : <code>OpenBot</code>
            </h2>

            <div class="article-subheadline">
              Claude Agent SDK·LangGraph·Google ADK·Pydantic AI 등 14종 에이전트 어댑터와 사내 SSO·승인 게이트·모바일/Slack 채널을 하나로 묶은 CopilotKit의 MIT 플랫폼
            </div>
            <p class="article-snippet">
              빅테크들이 폐쇄형 클라우드 에이전트 워크스페이스에 기업 데이터를 가두려 할 때, Fortune 500 다수 기업이 프로덕션에서 쓰는 CopilotKit이 <strong><code>CopilotKit/OpenBot</code></strong>(<code>v1.2.18</code>)으로 정면 승부를 걸었습니다. 오늘 GitHub TypeScript 트렌딩에서 <strong>+223스타</strong>(총 <strong>15,509스타</strong>)를 기록한 OpenBot은 브라우저·터미널을 쓰는 AI 동료에게 작업을 맡기고 <strong>전송 직전 사람의 승인(Approval)을 거치는 통합 워크스페이스</strong>를 맥·윈도우·iOS·안드로이드·Kubernetes 헬름 차트로 통째로 자가 호스팅할 수 있게 해줍니다.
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
              <i data-lucide="flame"></i> 1. 리드: "당신의 에이전트가 이미 다른 플랫폼에서 돌고 있어도 좋다"
            </h3>
            <p>
              2026년 기업 IT 팀이 AI 에이전트를 도입하려 할 때 겪는 가장 큰 골칫거리는 '사일로(Silo)'다. 개발팀은 Anthropic Claude Agent SDK나 LangGraph로 봇을 짜고, 데이터팀은 Google ADK나 AWS Strands를 쓰며, 보안팀은 사내 SSO와 감사 로그 없는 외부 SaaS AI 봇을 결사반대한다. 결국 잘 만든 사내 에이전트들이 Slack 한쪽이나 칙칙한 CLI 뒤에 갇혀 일반 현업 직원들에게 닿지 못했다.
            </p>
            <p>
              개방형 에이전트-UI 통신 규약 <strong>AG-UI</strong>를 창시한 CopilotKit이 내놓은 <strong><code>CopilotKit/OpenBot</code></strong>은 바로 이 단절을 잇는 '엔터프라이즈 AI 동료(Coworker) OS'다. 어제(12월 11일) 무중단 DB 마이그레이션(<code>0263_proactive_item_news</code>)이 담긴 <code>v1.2.18</code>을 릴리스한 데 이어 오늘까지 <code>v1.2.19</code> 릴리스 정책 커밋이 쉴 새 없이 올라오며 GitHub 트렌딩 3위권에 안착했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>모델을 고르고, 당신이 만든 에이전트를 데려오고, 인프라를 직접 소유하라.</strong> 봇이 브라우저와 도구를 사용해 인터랙티브 결과를 보고하고, <strong>발송하기 전 당신의 승인을 기다렸다가 필요할 때 제어권을 넘겨받는</strong> 하나의 워크스페이스."
              </p>
              <small>— CopilotKit/OpenBot 공식 아키텍처 선언(open.bot)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '프레임워크 종속' 대신 'BYOA(Bring Your Own Agent)'인가
            </h3>
            <p>
              Grok Bot이나 ChatGPT Enterprise 같은 폐쇄형 AI 워크스페이스는 모델도, 실행 환경도, 도구 권한도 벤더의 블랙박스 안에 묶어둔다. 반면 <code>OpenBot</code>은 프론트엔드 워크스페이스(Tauri/웹/모바일), 백엔드 API·거버넌스 서버, 그리고 에이전트 지능(Intelligence)을 세 개의 느슨한 계층으로 깔끔하게 쪼갰다.
            </p>
            <p>
              덕분에 기업은 기존에 Amazon Bedrock AgentCore, Claude Managed Agents, Google Agent Platform, Microsoft Foundry Agent Service, 혹은 사내 LangGraph 클러스터에서 이미 돌리고 있던 에이전트들을 버릴 필요 없이 <strong>AG-UI 엔드포인트</strong>로 OpenBot에 꽂기만 하면 된다. 서로 다른 프레임워크로 만든 여러 에이전트가 같은 사내 워크스페이스 안에서 동일한 기업 SSO, 도구 권한, 감사 로그 통제 아래 협업한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 14종 AG-UI 어댑터, 단일 주소 WebSocket 프록시, 그리고 2단 Helm 배포
            </h3>
            <p>
              <code>OpenBot</code> 저장소 루트를 열어보면 프로덕션 엔터프라이즈 배포를 겨냥한 치밀한 모듈 구조가 드러난다:
            </p>
            <ul>
              <li><strong>14종 이상의 네이티브 프레임워크 어댑터 내장:</strong> 저장소 안에 <code>agent-claude-sdk</code>, <code>agent-langgraph-agui</code>, <code>agent-adk</code>, <code>agent-pydantic-ai</code>, <code>agent-mastra</code>, <code>agent-strands</code>, <code>agent-crewai</code>, <code>agent-openai-agents</code>, <code>agent-microsoft</code>, <code>agent-llamaindex</code> 등 주요 에이전트 런타임 어댑터가 기본 탑재되어 있어 즉시 연결할 수 있다.</li>
              <li><strong>단일 주소 게이트웨이 프록시 (<code>INTELLIGENCE_GATEWAY_PROXY=on</code>):</strong> <code>docs/configuration.md</code>에 명시된 설계 철학에 따라 브라우저는 제2의 호스트·포트를 별도로 뚫지 않고 OpenBot 서버의 <code>/api/intelligence/client</code> 경로로 실시간 WebSocket 소켓을 연다. 저장된 외부 자격 증명은 32바이트 <code>KEY_ENCRYPTION_KEY</code>로 암호화해 PostgreSQL에 보관한다.</li>
              <li><strong>노트북 1-클릭 앱부터 Kubernetes 2단 Helm 차트까지:</strong> 개인용은 macOS(Apple Silicon/Intel)·Windows 서명 설치 파일 안에 프론트엔드와 Docker 기반 백엔드를 한 번에 묶어 터미널 없이 띄우고, 기업 인프라는 <code>openbot-bundle</code>(통합 설치) 또는 <code>openbot</code>(기존 Intelligence 연동) Helm 차트로 AWS·Azure·GCP 쿠버네티스 클러스터에 무중단 롤링 배포한다.</li>
              <li><strong>휴먼 인 더 루프(HITL) 승인 게이트 &amp; 테이크오버:</strong> 에이전트가 웹 브라우저 조작이나 이메일·메시지 전송, <code>management-agent</code> 작업을 실행하기 직전 인터랙티브 승인 카드를 띄워 인간의 결재를 기다리며, 사용자가 원할 때 브라우저/작업 제어권을 즉시 넘겨받는다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OpenBot v1.2.18 모듈형 엔터프라이즈 AI 워크스페이스 아키텍처</span>
                <span class="schematic-badge">MIT · AG-UI + MCP · K8s Helm · SSO &amp; Audit</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Surface Workspace</div>
                  <div class="schematic-desc">
                    Web · Mac(ARM/x64) · Windows · <strong>iOS · Android</strong><br>
                    Slack · Microsoft Teams 연동 및 화이트라벨 UI<br>
                    실시간 브라우저/도구 진행 관측 &amp; <strong>인간 승인 게이트</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Governance &amp; Proxy API</div>
                  <div class="schematic-desc">
                    회사 SSO · 역할 기반(RBAC) 도구 권한 · 감사 로그<br>
                    <code>/api/intelligence/client</code> 단일 주소 WS 프록시<br>
                    <strong>PostgreSQL</strong> + AES-256 자격 증명 암호화 저장
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. AG-UI &amp; MCP Runtime</div>
                  <div class="schematic-desc">
                    <strong>14+ 어댑터</strong> (Claude SDK · ADK · LangGraph · Strands)<br>
                    OpenAI/Claude/Gemini/로컬 모델 &amp; <strong>MCP 도구</strong> 연결<br>
                    Bedrock AgentCore · Foundry 또는 <strong>자체 K8s</strong> 실행
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 멀티 에이전트 워크스페이스 실화면 — CopilotKit/OpenBot (open.bot)</span>
              </div>
              <img src="../assets/images/demo_openbot.png" alt="CopilotKit OpenBot Enterprise AI Coworker Workspace Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ open.bot 공식 페이지의 OpenBot 데스크톱 워크스페이스 실화면. 좌측 사이드바의 작업별 봇(Operations, Expense review, Research desk)이 실시간으로 업무를 처리하며, 중앙 뷰에서 추론 상태와 인터랙티브 결과물·승인 단계를 직관적으로 추적한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: <code>MIT</code> 화이트라벨 자유와 'AG-UI 프로토콜 패권'
            </h3>
            <p>
              <code>OpenBot</code>이 상용 경쟁 제품과 결정적으로 갈라지는 지점은 라이선스와 프로토콜 전략에 있다:
            </p>
            <ul>
              <li><strong>화이트라벨까지 허용하는 <code>MIT</code> 템플릿 전략:</strong> CopilotKit은 OpenBot 전체를 <strong>MIT 라이선스</strong>로 풀어 기업이 이를 그대로 쓰거나, 사내 로고를 입혀 화이트라벨링하거나, 프론트·백엔드를 제각각 포크해 고도화하는 것까지 전부 허용했다. 대신 대기업을 위한 <code>OpenBot for Business</code>(엔터프라이즈 SSO, 감사, AWS/Azure/GCP/K8s 구축 지원 및 커스터마이징 엔지니어링 서비스)로 B2B 계약을 맺는다.</li>
              <li><strong>MCP와 짝을 이루는 AG-UI 표준 선점:</strong> 도구는 <code>MCP</code>로 표준화되었지만, "에이전트가 사용자 화면에 인터랙티브 UI와 승인 카드를 어떻게 스트리밍할 것인가"라는 계층은 아직 춘추전국시대다. OpenBot은 모든 메이저 클라우드 에이전트 플랫폼을 <strong>AG-UI 프로토콜</strong> 위에서 연결하는 레퍼런스 워크스페이스 역할을 자임하며 생태계 표준 패권을 굳히고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 기업은 '또 하나의 SaaS 챗봇'이 아니라 '통제 가능한 AI 동료의 사옥'을 원한다
            </h3>
            <p>
              직원 한 명당 월 수십 달러씩 지불하며 회사 기밀 문서를 외부 폐쇄형 SaaS 봇에 업로드하던 실험기는 끝나가고 있다.
            </p>
            <p>
              <strong><code>CopilotKit/OpenBot</code></strong>은 모델·에이전트 프레임워크·클라우드 인프라에 대한 선택권을 기업에게 돌려주면서도, 최종 사용자에게는 맥과 아이폰에서 매끄럽게 열리는 세련된 협업 UI와 <strong>인간 승인 안전장치</strong>를 동시에 쥐여주었다. 오픈소스 진영이 내놓은 가장 완성도 높은 "엔터프라이즈 AI 본부"다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=CopilotKit+OpenBot+AG-UI+enterprise+AI+workspace" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://open.bot/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (open.bot)
              </a>
              <a href="https://github.com/CopilotKit/OpenBot" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
