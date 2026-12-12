# -*- coding: utf-8 -*-
# Story 3: weave-os/router

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] weave-os/router                                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_weave_router.jpg" alt="Weave Router HMM Policy Coding Agent Model Switchyard Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="git-branch" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 오늘 ★293 (총 ★6,273) · Apache-2.0 · Go</span>
              <span class="platform-tag">Agentic Model Router</span>
              <span class="platform-tag">weave-os / router</span>
            </div>

            <h2 class="article-headline">
              "간단한 파일 목록 조회까지 최상위 추론 모델에 태우지 마라 — 50ms HMM 분류기로 코딩 에이전트 비용을 반 토막 내다" : <code>Weave Router</code>
            </h2>

            <div class="article-subheadline">
              Claude Code·Codex·Copilot·OpenCode·Cursor·Devin Desktop의 매 턴을 가로채 가장 싸고 정확한 모델로 실시간 배차하는 오픈소스 Go 라우터
            </div>
            <p class="article-snippet">
              자율 코딩 에이전트가 <code>ls</code>나 간단한 타입 수정 같은 단순 턴 수십 번에도 매번 최고가 플래그십 모델을 호출하면서 팀의 API 청구서가 폭주하고 있습니다. 오늘 GitHub Go 트렌딩 상위권(<strong>+293스타</strong>, 총 <strong>6,273스타</strong>)에 오른 <strong><code>weave-os/router</code></strong>는 은닉 마르코프 모델(HMM) 기반 정책 분류기로 매 프롬프트를 <strong>50ms 미만</strong>에 판별해 최적 모델로 배차합니다. <code>Terminal-Bench 4.0</code>과 <code>SWE-Atlas</code>에서 <strong>62.1%</strong> 해결률을 유지하며 시행당 비용을 약 절반(40~70% 절감)·속도는 <strong>2.2~2.5배</strong> 끌어올렸습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 50턴짜리 에이전트 루프에 숨겨진 거대한 토큰 낭비
            </h3>
            <p>
              코딩 에이전트 세션 한 번을 열어놓고 작업 흐름을 뜯어보면 기묘한 비효율이 눈에 띈다. 에이전트가 아키텍처 설계나 미묘한 동시성 버그를 추론해야 하는 결정적 턴은 전체의 15~20% 남짓이다. 나머지 80%는 <code>"주문 테이블 읽는 파일만 찾아줘"</code>, 로그 포맷 정리, 단순 테스트 실행 결과 확인 같은 기계적 루프다. 그럼에도 기존 CLI 하네스들은 세션 시작 시 고른 최고가 프론티어 모델에 모든 턴을 일괄 고정해 버린다.
            </p>
            <p>
              어제·오늘(12월 11~12일) <code>devin-desktop</code> 일등 시민 지원과 <code>&lt;available_skills&gt;</code> 지시문 파싱 패치(<code>#3230</code>)까지 잇달아 머지하며 주목받은 <strong><code>weave-os/router</code></strong>는 이 '단일 모델 고정병'을 정면으로 해체한다. <code>npx @weave-os/router --claude</code>나 <code>--codex</code> 한 줄만 치면 기존 코딩 도구의 API 엔드포인트 앞단에 조용히 끼어들어, 매 턴의 난이도와 문맥을 읽고 가장 저렴하면서도 정답을 맞히는 모델로 실시간 환승시킨다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>Weave는 당신의 에이전트가 밟는 매 턴을 읽고, 그것을 정확히 해결할 가장 저렴한 모델로 보낸다.</strong> 프론티어 모델은 정말 결정적인 순간을 위해 아껴두고, <strong>시행당 속도는 2.2~2.5배 빠르게, 비용은 약 절반으로</strong> 줄인다."
              </p>
              <small>— weaveos.com/products/router 공식 벤치마크(Terminal-Bench 4.0 · SWE-Atlas 62.1% solved)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '단순 단가 절감'이 아니라 '실패 재시도까지 계산한 조정 절감률'
            </h3>
            <p>
              시중의 수많은 LLM 라우터가 <em>"싼 모델로 돌리니 토큰 단가가 90% 싸졌다"</em>고 선전하지만, 현업 엔지니어들은 곧 함정에 빠진다. 멍청한 모델에 넘긴 탓에 에이전트가 길을 잃고 5턴을 헛돌며 재시도하면 결국 토큰을 더 쓰고 작업마저 실패하기 때문이다. <code>weave-os/router</code>가 주목받는 이유는 저장소 내 <code>bench/token-efficiency/</code>에 <strong>재현 가능한 조정 비용(adjusted savings) 검증 키트</strong>까지 통째로 공개한 투명성에 있다.
            </p>
            <p>
              Weave 팀은 <code>Terminal-Bench 4.0</code>과 <code>SWE-Atlas Codebase QnA</code>에서 Codex CLI를 단일 고정 모델(<code>GPT-6.2 Sol</code>, <code>DeepSeek V4.1 Flash</code>, <code>Haiku 5.5</code>, <code>Opus 5.5</code>, <code>GLM 5.3 Flash</code> 등)이나 OpenRouter <code>auto-beta</code> 메타라우터와 직접 맞붙여, <strong>해결률(62.1%) 손실 없이 실제 태스크 완료 기준 비용을 40~70% 낮춘다</strong>는 실증 데이터를 코드로 열어두었다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Go 멀티 프로토콜 프록시 + 동결 HMM 사이드카 + 컴팩트 라우팅 계약
            </h3>
            <p>
              어떻게 에이전트의 스트리밍, 툴 콜(Tool Call), 프롬프트 캐시(Prompt Caching)를 깨뜨리지 않고 50ms 이내에 모델을 갈아치울까? 아키텍처는 4개의 정교한 레이어로 맞물린다:
            </p>
            <ul>
              <li><strong>3대 AI 프로토콜 통합 게이트웨이 (<code>:8080</code>):</strong> Go로 작성된 코어 라우터가 Anthropic Messages(<code>/v1/messages</code>), OpenAI Chat Completions(<code>/v1/chat/completions</code>) 및 Responses(<code>/v1/responses</code>), Gemini(<code>/v1beta/models/:action</code>) 요청을 모두 단일 진입점으로 수용하며 스트리밍·비전·툴 콜 변환 호환성을 처리한다.</li>
              <li><strong>HMM(은닉 마르코프 모델) 정책 사이드카 (<code>:8093</code>):</strong> 단순한 단일 프롬프트 길이 휴리스틱이 아니라, 3072차원 임베딩(<code>google/gemini-embedding-2</code>)과 PCA·HMM·XGBoost 아티팩트(릴리스 <code>hmm-model-v1</code>, SHA-256 무결성 검증)를 조합해 대화 세션의 '상태 전이'를 추적한다. 셀프호스팅 시 <code>HMM_PACKAGE_REGISTRY</code>에 최대 8개 정책 아티팩트를 다이제스트 핀(<code>x-weave-policy-pin</code>)으로 묶어 실패 시 폴백 없이 엄격히 차단(fail-closed)할 수 있다.</li>
              <li><strong>실시간 절감액 원장 &amp; 컴팩트 결정 API (<code>/v1/route</code>):</strong> 매 요청마다 모델이 실제 과금한 비용(<code>actual_cost_usd_micros</code>)과 클라이언트가 원래 요청했던 모델 기준 비용(<code>requested_cost_usd_micros</code>)을 마이크로 달러 단위로 Postgres에 기록한다. Codex 상태 훅은 <code>GET /v1/sessions/{session_id}/cost</code>를 읽어 터미널 제목줄에 <code>saved $X.XX</code>를 실시간 띄우며, 외부 게이트웨이는 <code>POST /v1/route</code>로 상류 호출 없이 라우팅 결정(모델·effort·thinking)만 받아갈 수도 있다.</li>
              <li><strong>원커맨드 하네스 인젝션 &amp; OTLP 관측:</strong> <code>npx @weave-os/router</code>가 Claude Code, Codex, Copilot(<code>copilot --model weave/auto</code>), OpenCode, Pi, FreeHand, Devin Desktop의 설정을 안전하게 백업·전환하며 <code>off</code> / <code>on</code> / <code>--uninstall</code>로 즉시 원복하고, 모든 라우팅 스팬은 OpenTelemetry로 Honeycomb·Datadog·Grafana에 전송된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Weave Router &lt;50ms 에이전트 모델 라우팅 &amp; HMM 정책 파이프라인</span>
                <span class="schematic-badge">Apache-2.0 · Go 1.26 · HMM Policy Sidecar · Postgres + OTLP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Coding Harnesses</div>
                  <div class="schematic-desc">
                    Claude Code · Codex · Copilot · <strong>Devin Desktop</strong><br>
                    Cursor · OpenCode · Pi · FreeHand (<code>rk_...</code> 키)<br>
                    <code>/v1/messages</code> · <code>/v1/responses</code> · <code>/v1beta</code> 통합 수신
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Go Router &amp; HMM (:8093)</div>
                  <div class="schematic-desc">
                    <strong>3072-dim 임베딩 + PCA/HMM/XGBoost</strong> 상태 분류<br>
                    <strong>50ms 미만</strong>에 모델·effort·thinking 결정<br>
                    SHA-256 핀 검증(<code>hmm-model-v1</code>) · <code>/v1/route</code> 분리 지원
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Multi-Provider &amp; Cost Ledger</div>
                  <div class="schematic-desc">
                    Anthropic · OpenAI · Gemini · OpenRouter 동적 배차<br>
                    <strong>Postgres</strong>에 BYOK 암호화 키 &amp; 마이크로달러 절감액 기록<br>
                    <strong>OTLP</strong> 트레이스 내보내기 &amp; <code>saved $X.XX</code> 훅 표시
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="activity" class="showcase-icon"></i>
                <span class="showcase-title">공식 Weave Router 실시간 모델 배차 시각화 &amp; 벤치마크 — weaveos.com</span>
              </div>
              <img src="../assets/images/demo_weave_router.png" alt="Weave Router Official Model Routing Interface and Benchmark" class="showcase-img">
              <p class="showcase-caption">
                ▲ weaveos.com/products/router 공식 포털 실화면. 에이전트의 각 턴("List what reads orders" 등)을 Haiku 5.5, GPT-6.2 Sol, DeepSeek V4.1 Flash, Opus 5.5, GLM 5.3 Flash 사이에서 실시간으로 판별·배차해 Terminal-Bench 4.0과 SWE-Atlas에서 62.1% 해결률을 유지하며 비용을 절반으로 절감하는 구조를 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: <code>Apache-2.0</code> 개방과 '온라인 학습 정책'의 상업적 경계
            </h3>
            <p>
              <code>weave-os/router</code>는 AI 인프라 스타트업이 오픈소스 신뢰와 상용 SaaS 수익화를 어떻게 결합하는지 보여주는 교과서적 사례다:
            </p>
            <ul>
              <li><strong><code>router-v0.2.24</code> 이후 <code>Apache-2.0</code> 전면 개방:</strong> 초기 버전의 제한적 라이선스를 벗고 <code>router-v0.2.24</code> 라인부터 코어 Go 라우터, API 번역 계층, 벤치마크 재현 하네스, 심지어 동결된 HMM 사이드카(<code>hmm-model-v1</code>)까지 모두 기업 친화적인 <strong>Apache-2.0</strong>으로 개방했다. 덕분에 기업은 BYOK 키를 암호화해 온프레미스 환경에서 직접 감사·운영할 수 있다.</li>
              <li><strong>동결 모델 vs 온라인 학습 정책의 해자:</strong> 대신 셀프호스팅 사이드카에는 학습 파이프라인·온라인 러닝·WorkWeave 레지스트리를 제외한 '동결(frozen) 아티팩트'만 제공하고, 최신 모델 출시에 맞춰 매주 재학습되는 호스팅 라우터(<code>router.weaveos.com</code>)와 월 10달러 오픈소스 모델 최적화 상품(<code>Weave Max</code>), 그리고 엔터프라이즈 SOC 2 Type II / HIPAA 관측 플랫폼으로 수익을 창출한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 모델 전쟁의 승자는 가장 똑똑한 모델이 아니라, 가장 영리한 배차원일지 모른다
            </h3>
            <p>
              프론티어 모델의 단가와 속도가 양극단으로 갈라질수록, 모든 프롬프트를 단일 모델에 몰아주는 방식은 곧 경쟁력 상실로 직결된다.
            </p>
            <p>
              <strong><code>weave-os/router</code></strong>는 코딩 에이전트 스택에서 모델 선택권을 '사용자의 수동 드롭다운'에서 <strong>'50ms짜리 자동 기어 변속기'</strong>로 끌어내렸다. 어쩌면 개발팀의 AI 예산을 2배로 늘리는 가장 빠른 방법은 예산을 더 타내는 것이 아니라, 이미 쓰고 있는 에이전트 앞단에 이 Go 프록시 하나를 세우는 일일지도 모른다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Weave+Router+open+source+LLM+router+coding+agents" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://weaveos.com/products/router" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (weaveos.com)
              </a>
              <a href="https://github.com/weave-os/router" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
