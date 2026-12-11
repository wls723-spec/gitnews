# -*- coding: utf-8 -*-
# Story 3: anomalyco/tear

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] anomalyco/tear                                    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_tear.jpg" alt="Anomaly Tear Deterministic Simulation and Model-Based Testing Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="bug" style="width:12px;height:12px;fill:#fff;"></i> ROCKET #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 공개 6.6시간 만에 ★699 폭발 (106.4★/h) · MIT</span>
              <span class="platform-tag">Deterministic Simulation</span>
              <span class="platform-tag">anomalyco / tear</span>
            </div>

            <h2 class="article-headline">
              "당신의 단위 테스트는 통과했지만 프로덕션 레이스 컨디션은 못 막았다" — <code>anomalyco</code>가 공개한 결정론적 시뮬레이션 &amp; 모델 테스팅 엔진 <code>Tear</code>
            </h2>

            <div class="article-subheadline">
              TypeScript·Rust·Swift를 단일 엔진으로 관통하며 실제 앱의 비동기 스케줄링과 네트워크·MySQL 순서를 제어해 <code>tpbt1_</code> 리플레이 토큰으로 버그를 박제하다
            </div>
            <p class="article-snippet">
              단위 테스트와 모킹(Mock)은 우리가 이미 상상한 실패만 검증할 뿐, 비동기 태스크가 엇갈리며 발생하는 이중 결제·데이터 손실·상태 머신 붕괴를 잡아내지 못합니다. 공개 단 <strong>6.6시간</strong> 만에 시간당 <strong>106.4스타</strong>를 기록하며 <strong>★699</strong>를 돌파한 <strong><code>anomalyco/tear</code></strong>(<code>v0.3.1</code>)는 FoundationDB·Antithesis 스타일의 결정론적 시뮬레이션(DST)과 속성 기반 테스팅(PBT)을 TypeScript·Rust·Swift 일상 테스트 러너 안으로 끌어내렸습니다.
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
              <i data-lucide="flame"></i> 1. 리드: "내 로컬에선 안 터지던데"를 영구 추방하는 1줄의 리플레이 토큰
            </h3>
            <p>
              분산 시스템이나 결제 API, 멀티 에이전트 백엔드를 운영하는 팀이라면 누구나 한밤중에 이런 악몽을 겪는다. 두 명의 유저가 동시에 같은 쿠폰을 청구하거나, 웹소켓 재연결 타이밍이 DB 트랜잭션 커밋과 1밀리초 차이로 엇갈려 재고가 마이너스로 떨어지는 '하이젠버그(Heisenbug)'다. 테스트 스위트에는 1,000개의 테스트가 초록불을 켜고 있지만, 정작 그 1,000개는 비동기의 순서가 고정된 해피 패스만 돌았기 때문이다.
            </p>
            <p>
              오늘 새벽 <code>anomalyco</code>(OpenCode/SST 팀)가 전격 공개한 <strong><code>anomalyco/tear</code></strong>는 이 고질적인 비결정성의 늪에 정밀 메스를 들이댄다. <code>npx tear test shop/shop.tear.ts --plant-bug</code>를 치면 엔진이 수천 가지 액션 조합과 비동기 인터리빙을 실제 코드에 쏘아 넣고, 버그가 터지는 즉시 실패 시퀀스를 최소 단계로 축소(Shrinking)한 뒤 어느 머신에서도 100% 동일하게 재현되는 <code>tpbt1_...</code> 토큰을 토해낸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>목(Mock) 없이 실제 앱을 굴려라.</strong> <code>tear</code>는 액션들을 동시에 실행하고 비동기 태스크 순서를 의도적으로 비틀어, check-then-act 경쟁 상태와 유실된 업데이트를 프로덕션이 아닌 테스트에서 터뜨린다."
              </p>
              <small>— anomalyco / tear 공식 README &amp; Determinism Boundary 명세</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: AI가 코드를 짜는 시대, '테스트 검증'이 병목이 되었다
            </h3>
            <p>
              AI 코딩 에이전트가 하루에 수천 줄의 비동기 TypeScript·Rust 백엔드 코드를 쏟아내는 지금, 소프트웨어 공학의 병목은 코드 생성에서 <strong>상태 공간(State Space) 검증</strong>으로 이동했다. 에이전트가 작성한 코드가 문법과 기본 단위 테스트는 통과하더라도, 동시 요청이 몰렸을 때 불변식(Invariant)이 깨지는지 인간이 일일이 추론할 수는 없다.
            </p>
            <p>
              <code>Tear</code>는 처음부터 <strong>"에이전트 네이티브 검증 도구"</strong>로 설계되었다. 저장소에 내장된 <code>skills/tear/SKILL.md</code> 스킬을 코딩 에이전트에게 읽히면, 에이전트가 직접 시스템의 모델 테스트를 작성하고 <code>--plant-bug</code>로 일부러 심은 결함이 실제로 잡히는지 증명한 뒤, 실제 코드에서 찾아낸 버그의 <code>tpbt1_</code> 리플레이 커맨드까지 개발자에게 건네준다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 단일 코어 엔진, Ring 0~3 결정론 경계, 그리고 <code>tear view</code>
            </h3>
            <p>
              <code>anomalyco/tear</code>가 TypeScript(Bun/Vitest/Jest/<code>node:test</code>), Rust(<code>cargo test</code> + <code>tear-host</code>), Swift(Swift Testing/XCTest + <code>TearHost</code>)를 아우르며 결정론적 버그 사냥을 수행하는 핵심 구조는 다음과 같다:
            </p>
            <ul>
              <li><strong>실제 시스템 대상 모델 기반 테스팅(MBT) &amp; 인터리빙 스케줄러:</strong> 외부 LLM이나 결제 게이트웨이만 대역으로 세우고, 실제 앱 프로세스·브라우저 컴포넌트·클라이언트-서버·Cloudflare Workers/Durable Objects를 직접 구동한다. 심지어 실제 MySQL 서버를 상대로 구문 실행 순서를 <code>tear</code>가 통제해 교착·경쟁 조건을 끄집어낸다.</li>
              <li><strong>결정론적 시간·네트워크·스케줄러 &amp; <code>tpbt1_</code> 토큰:</strong> <code>tear</code>가 네트워크 패킷, 가상 시계, 비동기 태스크 큐의 스케줄러 역할을 맡아 모든 실행 경로를 시드 기반으로 결정론화한다. 실패가 발견되면 델타 디버깅(Shrinking)으로 50단계의 복잡한 시나리오를 단 3~4개의 핵심 액션으로 압축하고 <code>tpbt1_</code> 토큰으로 박제한다.</li>
              <li><strong><code>tear view --explore</code> 인터랙티브 리플레이 뷰어:</strong> 실패 기록을 <code>--record</code>로 남기면, <code>tear view</code>로 각 액션·응답·상태 스냅샷을 타임트래블하듯 한 단계씩 밟아 볼 수 있다. <code>--explore</code> 옵션은 어떤 분기가 탐색되었고 어떤 경로가 미답지인지 실시간으로 시각화한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Tear 결정론적 시뮬레이션 &amp; 모델 기반 테스팅 파이프라인 (TS / Rust / Swift)</span>
                <span class="schematic-badge">MIT · Deterministic Scheduler · Exact Replay tpbt1_</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Lang Host &amp; Skill</div>
                  <div class="schematic-desc">
                    TS(<code>@anomaly/tear/mbt</code>) · Rust · Swift 호스트<br>
                    실제 앱/Workers/MySQL 연결 + <strong>불변식(assert)</strong><br>
                    <code>SKILL.md</code>로 에이전트가 모델·결함 탐지 자동화
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Deterministic Scheduler</div>
                  <div class="schematic-desc">
                    시계·네트워크·비동기 태스크 순서 <strong>전면 통제</strong><br>
                    수천 가지 동시 인터리빙으로 Race Condition 유도<br>
                    실패 시 <strong>자동 Shrinking</strong>으로 최소 반례 도출
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Replay Token &amp; Viewer</div>
                  <div class="schematic-desc">
                    어디서나 100% 재현되는 <code>tpbt1_...</code> 토큰 발급<br>
                    <code>tear view</code>로 액션·응답·스냅샷 타임트래블<br>
                    종료코드 <code>0(Pass) / 1(Fail) / 2(Bounded) / 3(Infra)</code>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 및 결정론적 MBT CLI 명세 실화면 — anomalyco/tear</span>
              </div>
              <img src="../assets/images/demo_tear.png" alt="anomalyco tear Deterministic Simulation and MBT Repository" class="showcase-img">
              <p class="showcase-caption">
                ▲ 공개 6.6시간 만에 GitHub 스타 699개를 돌파한 anomalyco/tear 저장소 실화면. 실제 애플리케이션 프로세스와 분산 시스템을 결정론적 스케줄러 아래에서 구동해 동시성 버그를 축소·재현하는 워크플로우를 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 산업적 파장: 수억 원짜리 Antithesis의 대중화
            </h3>
            <p>
              결정론적 시뮬레이션 테스팅(DST)은 원래 FoundationDB와 TigerBeetle 같은 소수의 초고신뢰성 DB 팀과, 수억 원대 엔터프라이즈 과금을 받는 Antithesis 같은 하이퍼바이저 기반 상용 플랫폼의 전유물이었다:
            </p>
            <ul>
              <li><strong>하이퍼바이저 대신 링(Ring) 기반 실용주의:</strong> <code>Tear</code>는 커스텀 리눅스 커널이나 전가상화 하이퍼바이저를 요구하지 않고, 기존 <code>npm</code>·<code>cargo</code>·<code>SwiftPM</code> 테스트 파이프라인에 곧장 꽂히는 단일 네이티브 바이너리 엔진(MIT)을 선택했다. 이 낮은 진입 장벽 덕분에 소규모 스타트업이나 개인 오픈소스 프로젝트도 수분 만에 분산 동시성 시뮬레이션을 CI에 붙일 수 있다.</li>
              <li><strong>AI 생성 코드의 '형식 검증 가드레일':</strong> 코딩 에이전트가 코드를 대량 생산할수록, "에이전트가 짠 코드 + 에이전트가 짠 Tear 모델"의 이중 검증 구조가 차세대 소프트웨어 품질 보증의 표준으로 부상할 가능성이 높다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 버그가 무서운 이유는 재현할 수 없기 때문이다
            </h3>
            <p>
              개발자를 새벽 3시까지 붙잡아 두는 것은 고치기 어려운 버그가 아니라, <strong>두 번 다시 똑같이 터뜨릴 수 없는 버그</strong>다.
            </p>
            <p>
              <strong><code>anomalyco/tear</code></strong>는 우연과 타이밍의 영역에 방치되어 있던 분산·비동기 버그를 단 한 줄의 <code>tpbt1_</code> 토큰으로 박제한다. 이제 프로덕션에서 고객이 먼저 찾아내던 레이스 컨디션은, 코드가 머지되기 전 에이전트가 돌리는 <code>tear test</code>의 냉혹한 시뮬레이터 안에서 먼저 무릎을 꿇는다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=anomalyco+tear+deterministic+simulation+testing" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/anomalyco/tear" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
