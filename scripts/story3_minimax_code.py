# -*- coding: utf-8 -*-
# Story 3: MiniMax-AI/minimax-code

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] MiniMax-AI/minimax-code                           -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_minimax_code.jpg" alt="MiniMax Code QuickJS Wasm PTC and Bunny Coordinator Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 오늘 ★413 (총 ★3,315) · MIT · arXiv 2612.13801</span>
              <span class="platform-tag">Agentic Harness</span>
              <span class="platform-tag">MiniMax-AI / minimax-code</span>
            </div>

            <h2 class="article-headline">
              "똑같은 모델인데 토큰은 절반 이하로 썼다" — QuickJS Wasm 배치 실행으로 Claude Code 대비 토큰 57% 절감한 <code>MiniMax Code</code>
            </h2>

            <div class="article-subheadline">
              도구 호출마다 왕복하던 2차(Quadratic) 컨텍스트 낭비를 샌드박스 JS 일괄 실행(PTC)과 SQLite 기반 Bunny AI 총괄 런타임으로 돌파
            </div>
            <p class="article-snippet">
              코딩 에이전트가 느리고 비싼 이유는 모델 지능이 모자라서가 아니라, 파일 하나 읽을 때마다 전체 대화 이력을 다시 태워 보내는 '하네스 낭비' 때문입니다. 오늘 GitHub TypeScript·전체 트렌딩을 동시에 달군 <strong><code>MiniMax-AI/minimax-code</code></strong>(<code>v0.8.5</code>, MIT)는 230개 벤치마크 태스크에서 8대 코딩 하네스를 정면 비교한 논문(<code>arXiv:2612.13801</code>)과 함께, <strong>Claude Code와 대등한 품질을 유지하면서도 토큰 비용을 57% 줄인</strong> QuickJS WebAssembly 기반 프로그램적 도구 호출(PTC) 및 멀티 워크라인 총괄 <code>Bunny</code> 런타임을 전면 오픈소스화했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: "모델이 아니라 하네스가 토큰 청구서를 3배 부풀리고 있었다"
            </h3>
            <p>
              개발자가 터미널 에이전트에게 "인증 모듈에서 세션을 읽는 모든 곳을 찾아 고쳐줘"라고 지시하면, 흔한 에이전트 하네스는 <code>glob</code> 1턴, <code>grep</code> 1턴, 파일 10개를 하나씩 <code>read</code>하느라 10턴을 소비한다. 매 턴마다 누적된 컨텍스트가 다시 모델 입력으로 들어가니, 토큰 소비량은 작업 길이의 제곱(Quadratic)으로 폭발하고 개발자는 5개의 터미널 탭을 오가며 승인 버튼을 누르는 '인간 주의력 세금(Attention Tax)'을 떠안는다.
            </p>
            <p>
              MiniMax가 공개한 <strong><code>MiniMax-AI/minimax-code</code></strong>(<code>mcode v0.8.5</code>)는 "하네스는 단순한 얇은 래퍼에 불과하다"는 업계의 통념을 수치로 뒤집는다. 동일한 MiniMax M4 체크포인트를 8개 주요 코딩 하네스에 넣고 230개 실전 과제를 돌린 결과, <strong>상위권 정답률은 수렴했지만 과제당 토큰 비용은 최대 3배 가까이 벌어졌다</strong>. MiniMax는 그 차이를 만든 3계층 효율화 엔진과 멀티 워크라인 코디네이터 <code>Bunny</code>의 소스를 MIT 라이선스로 통째로 풀었다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>컴퓨팅 비용을 아끼겠다며 사용자를 지치게 하는 에이전트는 청구서를 '인간 주의력 세금'으로 떠넘길 뿐이다.</strong> 토큰·주의력·레버리지 3계층 효율화를 모두 설계한 MiniMax Code는 230개 과제 파레토 프론티어에서 <strong>Claude Code 대비 토큰을 57% 덜 쓰면서도</strong> 동등한 프론티어 품질을 달성했다."
              </p>
              <small>— MiniMax Code Technical Report (arXiv:2612.13801) 요약</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 토큰 효율·주의력 효율·레버리지 효율의 3단 콤보
            </h3>
            <p>
              <code>MiniMax Code</code> 논문이 제시한 <strong>전시스템 효율성(Whole-System Efficiency)</strong> 프레임워크는 에이전트 엔지니어링의 초점을 '프롬프트 깎기'에서 '런타임 아키텍처'로 끌어올린다:
            </p>
            <p>
              첫째, <strong>Token Efficiency</strong>는 기본 활성화되는 QuickJS Wasm 샌드박스(<code>run_code</code>)로 에이전트가 <code>read</code>·<code>grep</code>·<code>glob</code>·<code>web_fetch</code>를 자바스크립트 코드 한 편으로 묶어 병렬 실행하고 로컬에서 필터링한 정제 결과만 컨텍스트로 돌려보내 왕복 턴을 없앤다. 둘째, <strong>Attention Efficiency</strong>는 SQLite 작업 상태 원장(<code>working-state ledger</code>) 위에 세운 <strong><code>Bunny</code></strong> 코디네이터가 장기 작업 공간(<code>/space</code>)과 위임 과제(<code>Assignments</code>), 산출물 서랍(<code>/library</code>)을 비대칭 모델 협업으로 관리하고, 메인 턴이 도는 중에도 대화를 오염시키지 않고 곁가지 질문을 던지는 <code>/btw</code>와 최대 24시간(<code>86,400,000 ms</code>) 백그라운드 실행을 지원한다. 셋째, <strong>Leverage Efficiency</strong>는 검증된 워크플로우를 Plugin V1과 재사용 스크립트(<code>beta.ptcScripts</code>)로 굳혀 다음 과제의 복리 레버리지로 전환한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: QuickJS Wasm PTC와 4-프로토콜 오픈 런타임
            </h3>
            <p>
              단순한 터미널 TUI를 넘어 CLI·SDK·에디터 프로토콜을 하나로 관통하는 <code>mcode</code>의 내부 구조는 다음과 같다:
            </p>
            <ul>
              <li><strong>QuickJS WebAssembly PTC (<code>run_code</code>):</strong> 모델이 단일 도구 호출을 반복하는 대신 격리된 QuickJS Wasm 워커 안에서 병렬 파일 탐색·정규식 필터링·데이터 집계를 직접 스크립트로 실행한다. 세션 단위 <code>store</code>/<code>load</code>(<code>beta.ptcStore</code>)로 중간 상태를 프롬프트 밖에 보관해 컨텍스트 창을 깨끗하게 유지한다.</li>
              <li><strong>캐시 친화적 자동 압축 &amp; <code>/btw</code> 사이드 채널:</strong> <code>compactionTriggerAt</code> 임계값에 도달하면 전용 경량 모델(<code>compaction.model</code>)이 실행 가능한 커맨드와 이미 배제된 막다른 길(dead ends)만 살려 요약하되, BYOK 프롬프트 캐시 접두사를 재사용해 비용을 아낀다. TUI와 ACP 양쪽 모두에서 턴 중단 없이 <code>/btw</code>로 보조 질문을 처리한다.</li>
              <li><strong>4대 프로토콜 BYOK + ACP + SDK:</strong> MiniMax 계정 외에도 <code>anthropic-messages</code>, <code>openai-completions</code>, <code>openai-responses</code>, 네이티브 <code>google-generative-ai</code>(Gemini) 엔드포인트를 다중 키 로테이션(<code>options.apiKeys</code>)으로 연결하며, 64개 초과 MCP 도구는 <code>tool_search</code>로 지연 로딩한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">MiniMax Code 3계층 효율화 &amp; Bunny 멀티 워크라인 아키텍처</span>
                <span class="schematic-badge">MIT · QuickJS Wasm PTC · -57% Tokens · ACP / SDK</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Surface Entry</div>
                  <div class="schematic-desc">
                    <code>mcode</code> TUI · <code>mcode exec</code> CI 러너<br>
                    TS SDK (<code>@minimax-ai/code-sdk</code>) · Python SDK<br>
                    <strong>ACP</strong> (Zed · JetBrains · Neovim) &amp; <code>/btw</code>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. QuickJS PTC &amp; Context</div>
                  <div class="schematic-desc">
                    <strong><code>run_code</code></strong> Wasm 샌드박스 병렬 배치 호출<br>
                    <code>store/load</code>로 프롬프트 외부 상태 저장<br>
                    캐시 보존 자동 압축 &amp; 64+ MCP <code>tool_search</code>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Bunny &amp; 4-Protocol BYOK</div>
                  <div class="schematic-desc">
                    SQLite 원장 기반 <strong>Bunny</strong> (<code>/space</code> · <code>/library</code>)<br>
                    OpenAI · Anthropic · Gemini · MiniMax 로테이션<br>
                    24h 백그라운드 &amp; OS 샌드박스(<code>sandbox-runtime</code>)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="bar-chart-3" class="showcase-icon"></i>
                <span class="showcase-title">공식 8대 코딩 하네스 파레토 프론티어 &amp; 3계층 아키텍처 — MiniMax Code</span>
              </div>
              <img src="../assets/images/demo_minimax_code.png" alt="MiniMax Code Technical Report Pareto Frontier Overview" class="showcase-img">
              <p class="showcase-caption">
                ▲ MiniMax-AI/minimax-code 공식 테크니컬 리포트(arXiv:2612.13801)에 수록된 230개 태스크 8대 하네스 파레토 프론티어 및 3계층 효율화 도표 실화면.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 하네스의 MIT 완전 개방이 노리는 '토큰 플랜' 표준화
            </h3>
            <p>
              모델 개발사가 자사 최상위 코딩 하네스의 내부 아키텍처와 벤치마크 노하우를 <strong>MIT 라이선스</strong>로 통째로 공개한 전략 뒤에는 정교한 산업적 계산이 깔려 있다:
            </p>
            <ul>
              <li><strong>프론티어 폐쇄형 하네스에 대한 정면 견제:</strong> Claude Code 등 경쟁사 CLI가 자사 모델·자사 구독과의 결합으로 개발자 워크플로우를 독점하는 가운데, MiniMax는 아예 Anthropic·OpenAI·Gemini 키까지 다 받는 MIT 하네스를 표준으로 깔아 "하네스 종속"을 해체하려 한다. 특히 <code>LICENSE-STATUS.md</code>를 통해 퍼스트파티 기본 MIT 라이선스와 서드파티 샌드박스 런타임(<code>third_party/sandbox-runtime</code>) 경계를 명확히 분리해 기업 도입 장벽을 낮췄다.</li>
              <li><strong>토큰 효율 역설의 승부수:</strong> 아이러니하게도 MiniMax는 "우리 하네스를 쓰면 토큰이 57% 덜 든다"고 홍보한다. 단위 과제당 과금 단가가 낮아지면 개발자는 더 크고 빈번한 24시간 백그라운드 작업과 <code>Bunny</code> 다중 워크라인을 돌리게 되고, 결과적으로 MiniMax Token Plan과 M4/후속 오픈 모델의 총 소비량과 생태계 점유율이 커지는 볼륨 전략이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 코딩 에이전트 경쟁의 2막은 '모델 IQ'가 아니라 '하네스 경제학'이다
            </h3>
            <p>
              모든 프론티어 모델이 벤치마크 상단에서 소수점 싸움을 벌이는 지금, 실제 엔지니어링 팀의 성패를 가르는 것은 에이전트가 파일 100개를 뒤지는 데 30만 토큰을 태우느냐 12만 토큰으로 끝내느냐, 그리고 개발자가 터미널 앞에서 기다리다 지치느냐 다른 일을 보며 <code>Bunny</code>에게 맡기느냐의 차이다.
            </p>
            <p>
              <strong><code>MiniMax-AI/minimax-code</code></strong>는 에이전트 하네스가 단순 UI가 아니라 컴파일러·스케줄러에 가까운 시스템 공학 영역임을 230개 과제 데이터와 QuickJS Wasm 코드로 입증해 보였다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=minimax+code+mcode+harness+efficiency" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://code.minimax.cn/about" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 페이지 (code.minimax.cn)
              </a>
              <a href="https://github.com/MiniMax-AI/minimax-code" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
