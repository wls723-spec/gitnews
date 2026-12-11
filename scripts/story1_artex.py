# -*- coding: utf-8 -*-
# Story 1: BaaRai/ARTEX (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] BaaRai/ARTEX : COVER STORY                        -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_artex.jpg" alt="BaaRai ARTEX Autonomous AI Penetration Testing Dual-Graph Sandbox Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★1,370 (총 ★38,014) · AGPL-3.0 · v0.7.1</span>
              <span class="platform-tag">GitHub Go #1 · HN 192점</span>
              <span class="platform-tag">BaaRai / ARTEX</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"말로만 보고하는 스캐너는 끝났다 — HTTP 증거 패킷까지 영수증으로 남긴다" : 자율형 AI 모의해킹 플랫폼 <code>ARTEX</code></span>
            </h2>

            <div class="article-subheadline">
              이중 지식 그래프(Asset + Exploration)와 1태스크 1읽기전용 샌드박스, MITM 트래픽 녹화를 단일 Go 바이너리에 담은 오픈소스 오펜시브 시큐리티 엔진
            </div>
            <p class="article-snippet">
              단순히 취약점 스캐너를 LLM 채팅창에 연결한 래퍼 도구가 아닙니다. 오늘 GitHub Go 트렌딩 1위(<strong>+1,370스타</strong>, 총 <strong>38,014스타</strong>·포크 <strong>13,715회</strong>)와 Hacker News(<strong>192점·75댓글</strong>)를 동시에 흔든 <strong><code>BaaRai/ARTEX</code></strong>(<code>v0.7.1</code>)는 목표를 쪼개는 플래너(Planner)와 Kali·HTTP 도구를 돌리는 워커(Worker)가 두 개의 연결된 그래프를 갱신하며, <strong>모든 발견(Finding)을 실제 요청·응답 트래픽 영수증에 결박</strong>합니다. 특히 <code>v0.7.1</code>부터 모든 워커를 읽기 전용 루트 파일시스템과 작업별 승인 이그레스 프록시(<code>artex-egress-proxy</code>) 안에 격리해 자율성과 통제력을 동시에 잡았습니다.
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
              <i data-lucide="flame"></i> 1. 리드: "원본 저장소를 이어받은 커뮤니티 포크가 3만 8천 스타의 괴물로 자라났다"
            </h3>
            <p>
              기업 보안팀이 AI에게 모의해킹(Penetration Testing)을 맡기려 할 때마다 부딪히는 악몽은 두 가지였다. 하나는 에이전트가 근거 없는 취약점을 지어내는 '환각(hallucination) 리포트'이고, 다른 하나는 허가된 테스트 범위를 벗어나 운영 서버에 위험한 명령을 쏘는 '통제 불능 자율성'이다. 게다가 초기 화제작이던 <code>Autumn-27/ARTEX</code> 생태계가 여러 갈래로 분화하면서, 실제로 프로덕션 수준의 격리·감사 기능을 갖춘 적통 오픈소스 버전이 어디인지에 개발자들의 시선이 쏠렸다.
            </p>
            <p>
              오늘 GitHub 트렌딩에서 원작자 계열인 <code>RuoJi6/ARTEX</code>(★3,723)와 나란히 부각되며 압도적 1위(<strong>★38,014</strong>)로 올라선 <strong><code>BaaRai/ARTEX</code></strong>는 그 해답을 코드로 제시했다. Next.js UI를 내장한 단일 Go 바이너리와 PostgreSQL, 그리고 <code>artex-worker</code>·<code>artex-egress-proxy</code> 도커 샌드박스로 구성된 이 시스템은 "채팅하지 않고 탐색하며, 영수증(증거 트래픽)을 반드시 챙긴다"는 철학 아래 자율 오펜시브 보안의 새 표준을 써 내려가고 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>이것은 스캐너 위의 챗봇 래퍼가 아니다.</strong> 플래너가 목표를 의도(intent)로 쪼개고, 워커가 실제 도구를 실행하며, 모든 취약점 발견은 그것을 증명하는 <strong>자산(asset)과 포획된 HTTP 트래픽</strong>에 영구 결합된다."
              </p>
              <small>— BaaRai/ARTEX 공식 아키텍처 선언 &amp; HN 토론(192점·75댓글) 핵심 논점</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '이중 그래프(Dual-Graph)'와 '승인 시점 스코프 동결'이 게임 체인저인가
            </h3>
            <p>
              일반적인 코딩 에이전트나 단일 LLM 레드팀 봇은 대화가 길어질수록 "내가 어떤 서브도메인의 어떤 엔드포인트를 이미 찔러봤는지" 기억을 잃고 같은 포트를 중복 스캔하거나, 에러 메시지 속 힌트를 흘려버린다. <code>ARTEX</code>는 상태 기억을 LLM의 컨텍스트 창에 맡기지 않고 <strong>두 개의 독립된 PostgreSQL 그래프</strong>로 영속화했다.
            </p>
            <p>
              공유 <strong>자산 그래프(Asset Graph)</strong>가 기업 전체의 <code>root_domain → subdomain → ip → service → app → endpoint</code> 실체를 단일 진실 원천(Single Source of Truth)으로 관리하는 동안, 작업별 <strong>탐색 그래프(Exploration Graph)</strong>는 <code>goal → intent → fact → finding</code> 계보 사슬을 기록한다. 여기에 최신 <code>v0.7.1</code>은 보안 통제를 극한까지 밀어붙였다. 운영자가 Task Scope를 승인하는 순간 <strong>이그레스 허용 목록이 동결(frozen)</strong>되므로, 이후 플래너가 새 자산을 발견해 목록에 넣더라도 운영자의 추가 승인 없이는 절대 외부 네트워크로 패킷이 나가지 못한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 이벤트 구동 폐쇄 루프, MITM 영수증 프록시, 그리고 다중 LLM 교대 회전
            </h3>
            <p>
              인젝션 발견 → 자격 증명 탈취 → 측면 이동으로 이어지는 다단계 공격 사슬을 멈추지 않고 완주하기 위해 <code>ARTEX</code> 내부에는 4개의 정교한 기어가 맞물려 돈다:
            </p>
            <ul>
              <li><strong>이벤트 구동 Dual-Graph 폐쇄 루프:</strong> <code>exploration_anchors(node_id, asset_id)</code>가 탐색 의도와 실물 자산을 연결한다. 그래프가 갱신될 때마다 디바운서(debounce)가 플래너를 깨워 미탐색 방향만 프론티어 큐(<code>frontier intent queue</code>)에 배차하고, 워커가 이를 <code>claimNext</code>로 집어 Kali·Bash·HTTP 도구를 실행한 뒤 결과를 다시 그래프에 써넣는다.</li>
              <li><strong>1태스크 1일회용 샌드박스 &amp; 이그레스 프록시 (<code>v0.7.1</code>):</strong> 모든 명령은 API 키도 데이터베이스도 없는 읽기 전용 루트 파일시스템의 <code>artex-worker</code> 컨테이너에서 돌며, 네트워크는 오직 해당 작업 전용 <code>artex-egress-proxy</code>와 MITM 녹화 프록시(<code>:8788</code>)를 통해서만 나간다. 샌드박스 모드에서는 패널이 stdio MCP 서버를 띄우지 않아 에이전트가 호스트 서버로 탈출할 경로도 차단했다.</li>
              <li><strong>교차 워커 트레이스 공유 &amp; 다중 LLM 순환(<code>llm_rotate</code>):</strong> 공식 사실(fact)로 승격되지 못한 사소한 에러 스니펫이나 숨겨진 파라미터도 다른 워커가 <code>search_all_worker_traces</code>로 재활용한다. 또한 동시 워커 수를 2개 이상으로 두면 <strong>LLM Config Chain</strong>을 통해 A·B 프로바이더 모델을 번갈아 배정하며 단일 모델 한도 고갈을 회피한다.</li>
              <li><strong>Go 제약 변조 훅(Tampering Hooks) &amp; 브라우저 확장:</strong> 로그인·캡차·OTP·2FA가 걸린 인증 영역은 Chrome/Edge 확장(<code>extension/</code>)으로 사람이 로그인 세션을 포획해 <code>/api/traffic/ingest</code>로 넘기면 워커가 그 위에서 곧바로 검증하고, 트래픽 훅 패널에서 버전 롤백과 HMAC 마스킹 기반 드라이런까지 수행한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">ARTEX v0.7.1 이중 지식 그래프 &amp; 읽기 전용 샌드박스 실행 파이프라인</span>
                <span class="schematic-badge">Go + Embedded Next.js · AGPL-3.0 · Egress Proxy</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Planner &amp; Dual Graphs</div>
                  <div class="schematic-desc">
                    <strong>Exploration Graph</strong> (goal → intent → finding)<br>
                    <strong>Asset Graph</strong> (domain → ip → endpoint)<br>
                    <code>exploration_anchors</code> 결합 &amp; 공격 todolist 유지
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Sandboxed Worker &amp; LLM</div>
                  <div class="schematic-desc">
                    읽기 전용 <strong><code>artex-worker</code></strong> (키·DB 접근 차단)<br>
                    <strong>Multi-LLM 회전</strong> (A → B → A) &amp; 워커 트레이스 검색<br>
                    휴먼 승인 게이트 · 토큰/턴 예산 · 노이즈 제어
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Egress Gate &amp; MITM Proof</div>
                  <div class="schematic-desc">
                    승인 시점 동결 <strong><code>artex-egress-proxy</code></strong> 통과<br>
                    <strong>MITM 프록시(<code>:8788</code>)</strong> + 브라우저 확장 세션 수집<br>
                    모든 Finding에 원문 HTTP 요청·응답 영수증 바인딩
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="shield-check" class="showcase-icon"></i>
                <span class="showcase-title">공식 멀티 에이전트 모의해킹 &amp; 탐색 그래프 실화면 — BaaRai/ARTEX</span>
              </div>
              <img src="../assets/images/demo_artex.png" alt="BaaRai ARTEX Tasks Findings and Exploration Graph Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ BaaRai/ARTEX 공식 저장소 스크린샷 쇼케이스 실화면. 작업별 탐색 진행률(Tasks), 증거 HTTP 트래픽이 결합된 취약점 발견 목록(Findings), 실시간 탐색 그래프 및 자산 커버리지를 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 수천만 원대 PTaaS 구독을 겨누는 AGPL-3.0 커뮤니티 계승전
            </h3>
            <p>
              <code>ARTEX</code> 열풍 뒤에는 사이버 보안 산업의 비즈니스 모델과 오픈소스 거버넌스를 뒤흔드는 두 가지 쟁점이 자리 잡고 있다:
            </p>
            <ul>
              <li><strong>연간 수만 달러 PTaaS 시장의 붕괴:</strong> XBOW·Horizon3 등 상용 자율 모의해킹(PTaaS) 플랫폼은 폐쇄형 클라우드와 고가의 연간 라이선스를 판매해 왔다. 반면 <code>ARTEX</code>는 자체 호스팅 Go 바이너리 + 로컬 Ollama/BYOK LLM만 연결하면 동시 워커 회전과 MITM 증거 녹화까지 무료로 굴린다. 오늘 HN 댓글에서 <em>"모든 보안팀이 이제 자사 엣지 인프라에 GLM-5.3을 물려 이 도구를 돌려봐야 한다"</em>는 반응이 터져 나온 이유다.</li>
              <li><strong><code>AGPL-3.0</code> 방패와 커뮤니티 포크의 윤리적 경계:</strong> <code>Autumn-27/ARTEX</code>에서 갈라져 나온 <code>BaaRai/ARTEX</code>와 <code>RuoJi6/ARTEX</code>는 모두 엄격한 <strong>AGPL-3.0</strong>을 채택했다. 이를 사내 보안 감사용으로 자체 호스팅하는 것은 자유롭지만, 수정본을 SaaS로 포장해 외부에 팔아먹으려면 소스를 의무 공개해야 한다. 동시에 누구나 3명령어 Docker Compose로 자율 공격 에이전트를 띄울 수 있게 된 만큼, 승인 시점 이그레스 스코프 동결과 인가되지 않은 대상에 대한 오남용 방지(<code>SECURITY.md</code>)가 오펜시브 오픈소스의 성패를 가르는 법적·윤리적 분기점이 되고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 공격자가 이미 AI 에이전트를 쓰기 시작한 날, 방어자도 스스로를 해킹해야 한다
            </h3>
            <p>
              AI가 취약점을 찾는 속도가 인간 보안 담당자의 패치 속도를 앞지르기 시작한 지금, 1년에 한 번 외주 업체에 맡기는 정적 모의해킹 보고서는 배포 다음 날이면 종잇조각이 된다.
            </p>
            <p>
              <strong><code>BaaRai/ARTEX</code></strong>는 모의해킹을 일회성 외주 이벤트가 아니라 <strong>승인된 범위 안에서 24시간 증거 영수증을 수집하는 지속적 엔지니어링 파이프라인</strong>으로 재정의했다. 결국 가장 안전한 방패는, 공격자보다 먼저 내 시스템을 끈질기게 두드려 주는 투명한 오픈소스 창을 손에 쥐는 데 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=BaaRai+ARTEX+autonomous+penetration+testing+AI" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/BaaRai/ARTEX" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
