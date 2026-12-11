# -*- coding: utf-8 -*-
# Story 5: mksglu/context-mode

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] mksglu/context-mode                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_context_mode.jpg" alt="Context Mode SQLite FTS5 Local Sandbox Context Saving Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="scissors" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★438 (총 ★35,843) · npm 1.1M+ 다운로드</span>
              <span class="platform-tag">Context Engineering</span>
              <span class="platform-tag">mksglu / context-mode</span>
            </div>

            <h2 class="article-headline">
              "281KB 디버깅 로그를 단 3.2KB로 압축해 컨텍스트 창을 구원하다" — 에이전트 도구 출력을 99.4% 절감하는 로컬 샌드박스 <code>Context Mode</code>
            </h2>

            <div class="article-subheadline">
              Claude Code·Codex·Gemini CLI 등 11개 코딩 에이전트의 <code>PreToolUse</code> 훅을 가로채 로컬 SQLite FTS5에 색인하고 필요한 1.6ms 검색 결과만 돌려주다
            </div>
            <p class="article-snippet">
              코딩 에이전트가 테스트 로그 한 번 실행하고 <code>curl</code>이나 문서 페이지를 몇 번 긁어오는 순간, 200K 컨텍스트 윈도우는 순식간에 쓰레기 텍스트로 포화되어 컴팩션(Compaction)과 지능 저하('Context Rot')에 빠집니다. 누적 스타 <strong>35,843개</strong>(오늘 <strong>+438개</strong>)와 npm <strong>110만+ 다운로드</strong>를 돌파한 <strong><code>mksglu/context-mode</code></strong>(<code>v2.2.12</code>)는 모든 대용량 도구 출력을 로컬 샌드박스와 프로젝트별 SQLite(<code>context.db</code>) FTS5 인덱스에 가둬, 에이전트 컨텍스트 유입 바이트를 중간값 기준 <strong>99.4%</strong> 덜어냈습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 44만 바이트짜리 세션이 단 2KB 스냅샷으로 부활하는 마법
            </h3>
            <p>
              오후 내내 느린 테스트 하나를 디버깅하는 코딩 에이전트를 지켜본 개발자라면 그 참담한 결말을 안다. 에이전트가 <code>npm test</code> 로그와 방대한 JSON API 응답, 스펙 문서를 연달아 컨텍스트 윈도우에 집어넣다가 결국 한계치에 도달한다. 호스트가 긴급히 컨텍스트를 요약·압축(Compaction)하는 순간, 1시간 전 에러 스택과 핵심 파일 경로가 증발하면서 에이전트는 방금 고친 버그를 다시 망가뜨리는 치매 현상을 보인다.
            </p>
            <p>
              <strong><code>mksglu/context-mode</code></strong>는 이 '컨텍스트 비만'을 원천 봉쇄하는 로컬 플러그인이다. Claude Code, Codex, Gemini CLI, Qwen Code, OpenCode, Pi, VS Code 등 <strong>11개 주요 코딩 에이전트</strong>에 꽂히는 이 플러그인은 텔레메트리 제로·완전 오프라인 로컬 프로세스로 동작하며, 실제 벤치마크(2026-11-01)에서 <strong>281,261B의 전체 디버깅 세션을 컨텍스트 내 단 3,266B(약 70K → 817 토큰)</strong>로 눌러 담았다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>10KB 이상 36개 벤치마크 케이스에서 출력 바이트의 99.4%(중간값)를 컨텍스트 밖으로 격리했다.</strong> 전체 출력은 내 PC의 <code>context.db</code>에 남고, 에이전트는 자기가 요청한 조각만 받는다."
              </p>
              <small>— mksglu / context-mode 공식 벤치마크 및 README (v2.2.12)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '긴 컨텍스트 모델'을 기다리는 대신 '도구 출력 경계'를 재설계하다
            </h3>
            <p>
              모델 벤더들은 1M·2M 토큰 컨텍스트를 경쟁적으로 외치지만, 현실의 개발자들은 안다. 컨텍스트 창이 커질수록 토큰 비용과 응답 지연은 폭증하고, 중간 위치의 세부 정보를 놓치는 'Lost in the Middle' 현상 때문에 추론 정확도는 오히려 곤두박질친다.
            </p>
            <p>
              <code>Context Mode</code>의 통찰은 명쾌하다. <strong>에이전트에게 필요한 것은 600KB짜리 원본 로그 전체가 아니라, 그 로그를 실행하고 질의할 수 있는 로컬 실행기다.</strong> 데이터는 디스크의 SQLite에 머물고, 컨텍스트 윈도우에는 오직 '실행 스크립트의 표준출력'과 'FTS5 검색으로 건진 핵심 라인'만 올라가야 한다는 것이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>PreToolUse</code> 훅 납치, Code Mode 샌드박스, 그리고 SQLite FTS5
            </h3>
            <p>
              9개의 MCP 도구와 호스트 훅(Hook)으로 구성된 <code>Context Mode</code>의 7.5~12.3ms 초저지연 파이프라인은 세 축으로 움직인다:
            </p>
            <ul>
              <li><strong><code>PreToolUse</code> 훅 리다이렉트 (99.8% 절감):</strong> 에이전트가 <code>Read</code>, <code>curl</code>, <code>WebFetch</code>나 대용량 쉘 출력을 호출하려 할 때 훅이 이를 가로채 <code>ctx_execute</code> 또는 <code>ctx_index</code>로 우회시킨다. 상한을 넘긴 호스트 도구 출력은 자동으로 외부화(Externalize)되어 666KB 로그도 컨텍스트엔 3.3KB만 남는다.</li>
              <li><strong>Code Mode 로컬 샌드박스 (<code>ctx_execute</code> / <code>ctx_batch</code>):</strong> 에이전트가 방대한 파일을 통째로 읽는 대신, 데이터를 파싱·집계하는 짧은 스크립트를 작성해 로컬 샌드박스에서 돌린다. 컨텍스트에는 그 스크립트가 <code>print</code>한 최종 결과만 도달한다(99.5% 절감).</li>
              <li><strong>프로젝트별 SQLite FTS5 &amp; 컴팩션 생존(<code>ctx_resume</code>):</strong> 모든 원본 출력은 <code>~/.context-mode/context.db</code>에 150ms/MB 속도로 인덱싱되며, <code>ctx_search</code>는 8개 파일 기준 중간값 <strong>1.62ms</strong> 만에 키워드를 찾아낸다. 세션이 컴팩션될 때는 최대 2,048B짜리 상태 스냅샷을 남겨, 442,893B짜리 장기 세션도 2,019B 블록과 <code>ctx_resume</code>으로 완벽히 맥락을 되살린다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Context Mode 99.4% 컨텍스트 절감 및 컴팩션 복원 아키텍처</span>
                <span class="schematic-badge">ELv2 · Node 24.15+ · Local SQLite FTS5 · 11 Agents</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. PreToolUse Hook Intercept</div>
                  <div class="schematic-desc">
                    Claude · Codex · Gemini 등 <strong>11개 에이전트</strong> 훅 연결<br>
                    대용량 Read / WebFetch / Shell 호출 가로채기<br>
                    훅 오버헤드 <strong>7.5~12.3ms</strong> 초고속 라우팅
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Sandbox &amp; SQLite FTS5</div>
                  <div class="schematic-desc">
                    <code>ctx_execute</code> Code Mode로 로컬 스크립트 필터링<br>
                    원본은 <code>~/.context-mode/context.db</code> 저장<br>
                    <strong>1.62ms</strong> FTS5 검색으로 필요한 라인만 추출
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Tiny Context &amp; Resume</div>
                  <div class="schematic-desc">
                    컨텍스트 유입량 <strong>중간값 99.4% 절감</strong> (281KB→3.2KB)<br>
                    컴팩션 시 <strong>≤2,048B 스냅샷</strong> 자동 보존<br>
                    <code>ctx_resume</code> + <code>ctx_search</code>로 무손실 작업 재개
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="bar-chart-3" class="showcase-icon"></i>
                <span class="showcase-title">카테고리별 컨텍스트 절감 벤치마크 실측 차트 — mksglu/context-mode</span>
              </div>
              <img src="../assets/images/demo_context_mode.png" alt="Context Mode Benchmarks Chart Showing 99.4% Output Bytes Saved" class="showcase-img">
              <p class="showcase-caption">
                ▲ mksglu/context-mode 공식 저장소의 실측 벤치마크 차트 실화면. Sandbox(99.5%), Batch(93.1%), Externalize(98.3%), Hook redirect(99.8%), Session total(98.8%) 등 전 구간에서 압도적인 바이트 절감률을 입증하고 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 라이선스 구도: ELv2 로컬 무료 플러그인 + Gateway 메모리 수익화
            </h3>
            <p>
              <code>Context Mode</code> 역시 오픈소스 생태계의 지속 가능성을 위해 명확한 제품 경계선과 라이선스 모델을 세웠다:
            </p>
            <ul>
              <li><strong>Elastic License 2.0(ELv2) 소스 공개 전략:</strong> 로컬 플러그인은 개인과 기업 모두에게 영구 무료이며 소스 코드가 공개되어 있고, 텔레메트리 없이 완전 오프라인으로 돈다. 단, ELv2를 채택함으로써 제3자 클라우드 사업자가 이를 그대로 호스팅 SaaS로 repackaging해 파는 것을 법적으로 차단했다.</li>
              <li><strong>Context Mode Gateway 상용 확장:</strong> 로컬 <code>context.db</code>가 단일 프로젝트·단일 도구 출력에 집중한다면, 별도 유료 호스팅 서비스인 <code>Context Mode Gateway</code>는 전체 대화 이력 검색(Gateway Recall)과 여러 에이전트·세션 간 학습 공유(Gateway Memory)로 팀 단위 엔터프라이즈 시장을 공략한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 똑똑한 에이전트는 모든 것을 기억하는 놈이 아니라, 필요한 것만 꺼내 보는 놈이다
            </h3>
            <p>
              수백만 원짜리 API 크레딧을 불태우며 10만 줄짜리 로그를 프롬프트에 통째로 밀어 넣던 초기 에이전트 워크플로우는 이제 원시 시대의 유물이 되어가고 있다.
            </p>
            <p>
              <strong><code>mksglu/context-mode</code></strong>는 모델 파라미터를 1개도 바꾸지 않고도, 단지 도구 출력과 컨텍스트 사이에 <strong>로컬 SQLite와 샌드박스라는 얇은 관문</strong> 하나를 세워 에이전트의 수명과 지능을 몇 배로 늘렸다. 컨텍스트 윈도우는 창고(Storage)가 아니라 작업대(RAM)여야 한다는 진리를 110만 다운로드가 증명하고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=context-mode+mksglu+claude+code+MCP" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://contextmode.ai/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (contextmode.ai)
              </a>
              <a href="https://github.com/mksglu/context-mode" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
