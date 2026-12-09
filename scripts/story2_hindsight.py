# -*- coding: utf-8 -*-
# Story 2: hindsightai/hindsight

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] hindsightai/hindsight                             -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_hindsight.jpg" alt="Hindsight Agent Memory Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="brain" style="width:12px;height:12px;"></i> AGENT MEMORY</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 전체 트렌딩 1위권 · 오늘 ★1,563 (총 ★68,313) · MIT</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">hindsightai / hindsight</span>
            </div>

            <h2 class="article-headline">
              "단순 RAG 검색을 넘어 경험을 반추해 멘탈 모델을 스스로 학습하는 AI 기억 엔진" — <code>Hindsight AI</code>로 독립 진화한 에이전트 메모리
            </h2>
            <p class="article-snippet">
              기존 벡터 RAG와 지식 그래프가 40~60%대 정확도에서 정체될 때, LongMemEval 벤치마크를 돌파하며 버지니아 공대·워싱턴포스트의 독립 재현 검증을 받은 <strong><code>hindsightai/hindsight</code></strong>(<code>v1.3.1</code>, MIT)가 하루 ★<strong>1,563개</strong>를 끌어모으며 폭주 중입니다. Vectorize에서 Hindsight AI로 사명과 GitHub 조직을 전면 통합하고 <strong>Knowledge Banks</strong>와 Obsidian·Hermes 연동까지 품으며 차세대 에이전트 장기 기억의 표준으로 굳어졌습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 1,000번째 대화에서도 어제 실수를 똑같이 반복하는 AI의 금붕어 기억력
            </h3>
            <p>
              수만 달러짜리 프론티어 모델에 코딩이나 고객 응대 에이전트를 맡겨봐도, 대화가 며칠만 이어지면 개발자들은 똑같은 벽에 부딪힌다. 어제 고친 배포 규칙을 오늘 까먹고, 지난주에 폐기한 API 엔드포인트를 자랑스럽게 제안하며, "단순 유사도 벡터 검색(Vector RAG)"으로 과거 대화 조각 5개를 긁어와서는 시간 순서와 인과관계를 뒤죽박죽 섞어버린다.
            </p>
            <p>
              오늘 Python 및 전체 트렌딩에서 하루 만에 별 <strong>1,563개</strong>를 추가하며 누적 ★<strong>68,313개</strong>를 돌파한 <strong><code>hindsightai/hindsight</code></strong>는 이 문제를 "더 큰 컨텍스트 창"이 아닌 <strong>"기억을 저장·회상·성찰해 학습하는 구조"</strong>로 정면 돌파했다. 프로젝트의 모회사 Vectorize가 최근 아예 회사 이름과 GitHub 조직까지 <strong>Hindsight AI</strong>(<code>hindsight.ai</code>)로 리브랜딩하고 <code>v1.3.1</code>과 Knowledge Banks를 연달아 투하하면서, 포춘 500대 기업 프로덕션까지 빠르게 장악하는 중이다.
            </p>

            <div class="editorial-quote">
              <p>
                "대부분의 에이전트 메모리 시스템은 과거 대화 이력을 단순 회상(recalling)하는 데 그친다. <strong><code>Hindsight</code>는 에이전트가 단순히 기억하는 것을 넘어, 시간이 지남에 따라 스스로 학습(learn)하도록 설계되었다.</strong>"
              </p>
              <small>— hindsightai / hindsight 공식 아키텍처 &amp; LongMemEval 벤치마크 (arXiv:2512.12818)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 벡터 DB 하나만으로는 '시간·맥락·성향'을 이해하지 못하는가
            </h3>
            <p>
              기존 RAG는 문서를 고정 청크로 잘라 임베딩 공간에 던져 넣는다. "앨리스가 1월에 Google에 입사했다"와 "앨리스가 11월에 스타트업으로 이직했다"가 벡터 코사인 유사도에서는 똑같이 높은 점수를 받기 때문에, AI는 두 사실을 동시에 참으로 착각하거나 모순을 해결하지 못한다.
            </p>
            <p>
              <strong><code>Hindsight</code></strong>의 성능 데이터는 벤더의 일방적 주장이 아니라 버지니아 공대 Sanghani Center와 워싱턴포스트 연구진에 의해 독립 재현(LongMemEval 벤치마크)되며 업계의 신뢰를 얻었다. 공식 비교 차트 기준 Hindsight는 <strong>94.6%</strong>의 종합 정확도를 기록하며 <code>SuperMemory</code>(85.92%), <code>Zep</code>(71.2%), 일반 <code>GPT-4o</code>(60.2%)를 큰 격차로 따돌렸다. 비결은 인간의 해마와 신피질처럼 <strong>단순 사실(World), 자기 경험(Bank Experience), 성향·관찰(Observations)</strong>을 분리하고, 질의 시점에 다중 경로 검색 후 비동기 성찰 루프로 지식을 압축·갱신하는 데 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Retain · Recall · Reflect 3단 루프 × Knowledge Banks × 25+ 프로바이더 연동
            </h3>
            <p>
              <code>hindsightai/hindsight</code>(<code>v1.3.1</code>)가 에이전트에게 진짜 '경험치'를 부여하는 3대 핵심 메커니즘은 다음과 같다:
            </p>
            <ul>
              <li><strong><code>Retain</code> · <code>Recall</code> · <code>Reflect</code> 인지 파이프라인:</strong> <code>retain()</code>은 대화와 문서를 그대로 덤프하는 대신 시간축·엔티티·관계망을 추출해 메모리 뱅크(<code>bank_id</code>)에 구조화한다. <code>recall()</code>은 시맨틱 벡터·키워드(BM25)·그래프·시간 감쇠(Temporal) 신호를 융합해 필요한 기억을 정밀 인출한다. 마지막으로 <code>reflect()</code>는 축적된 기억과 에이전트 고유의 성향(Disposition)을 교차 반추해 상위 수준의 멘탈 모델과 의사결정 모델을 합성한다.</li>
              <li><strong>Knowledge Banks &amp; Obsidian · Hermes Agent 통합 (<code>v1.3.1</code>):</strong> 최근 도입된 <strong>Knowledge Banks</strong>와 <code>v1.3.1</code> 패치는 팀 단위 지식 저장소와 개인 워크플로우를 완벽히 연결한다. Obsidian 볼트 통합은 프론트매터 태그 기반으로 특정 노트를 건너뛰고 볼트/노트별 <code>retain</code> 전략을 선택하며, Hermes Agent 통합은 여러 메모리 뱅크에 걸쳐 <code>recall_max_tokens</code> 예산을 지능적으로 분할 배분한다.</li>
              <li><strong>무서버 임베디드(<code>pg0</code>)부터 쿠버네티스·기존 구독 CLI까지 초광폭 호환:</strong> <code>pip install hindsight-all</code> 한 줄로 외부 DB 없이 내장 PostgreSQL(<code>pg0</code>) 기반 로컬 메모리를 띄울 수 있고, Docker·Helm·Oracle AI DB 확장도 지원한다. 또한 OpenAI·Anthropic·Gemini·Ollama·vLLM 등 25+ LLM 프로바이더는 물론, <code>claude-code</code>(Claude Pro/Max), <code>openai-codex</code>(ChatGPT Plus/Pro), <code>cursor</code> 등 기존 정액제 구독까지 API 키 없이 백엔드 추론 모델로 연결한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Hindsight 3-Stage Cognitive Memory Loop (Retain → Recall → Reflect)</span>
                <span class="schematic-badge">MIT License · LongMemEval SOTA · Embedded pg0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Retain (구조적 기억 각인)</div>
                  <div class="schematic-desc">
                    대화·Obsidian·문서 스트림 입력<br>
                    <strong>엔티티·시간축·관계</strong> 자동 추출<br>
                    뱅크별 전략 및 <strong>Knowledge Banks</strong> 적재
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Recall (다중 경로 정밀 인출)</div>
                  <div class="schematic-desc">
                    시맨틱 벡터 + 그래프 + 시간 감쇠 융합<br>
                    <strong>뱅크 간 토큰 예산</strong>(<code>recall_max_tokens</code>) 분배<br>
                    모순·시점 변화 반영한 사실 필터링
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Reflect (성찰 및 멘탈 모델 학습)</div>
                  <div class="schematic-desc">
                    사실들을 종합해 <strong>관찰(Observations)</strong> 승격<br>
                    성향(Disposition) 기반 의사결정 모델 갱신<br>
                    Python·TS·Go·MCP로 <strong>25+ LLM</strong>에 주입
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="bar-chart-2" class="showcase-icon"></i>
                <span class="showcase-title">LongMemEval 실측 벤치마크 비교 — Hindsight AI 공식 리포트</span>
              </div>
              <img src="../assets/images/demo_hindsight.png" alt="Hindsight LongMemEval Benchmark Comparison" class="showcase-img">
              <p class="showcase-caption">
                ▲ GitHub 저장소 및 benchmarks.hindsight.ai에 공개된 LongMemEval 정확도 비교 지표. Virginia Tech 연구진과 워싱턴포스트의 독립 재현 검증을 거친 Hindsight 파이프라인이 기존 풀 컨텍스트 및 범용 RAG/그래프 메모리 대비 압도적 격차를 기록하고 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 재편: "모두가 메모리를 파는 시대"의 승자 독식과 코어 개방
            </h3>
            <p>
              AI 모델 자체의 지능 격차가 좁혀질수록 빅테크와 스타트업의 진짜 전쟁터는 "누가 사용자의 장기 맥락을 독점하느냐"로 이동했다:
            </p>
            <ul>
              <li><strong>빅테크 폐쇄형 메모리에 맞선 MIT 오픈코어 방파제:</strong> ChatGPT Memory나 Claude Projects는 편리하지만 플랫폼 종속(Vendor Lock-in)이 치명적이다. 모델을 갈아타면 수개월치 업무 맥락이 증발한다. <code>hindsightai/hindsight</code>는 핵심 엔진 전체를 <strong>MIT 라이선스</strong>로 개방한 채 클라우드(<code>api.hindsight.ai</code>)와 엔터프라이즈 SLA로 수익화하는 전형적인 오픈코어 전략을 택해, 개발자들이 자기 인프라 안에 영구적인 '뇌'를 소유할 수 있게 만들었다.</li>
              <li><strong>추론 비용 및 지연시간(Latency)과의 균형 숙제:</strong> <code>retain</code>과 <code>reflect</code> 단계에서 엔티티를 추출하고 관찰 노트를 합성하려면 백그라운드 LLM 호출이 수반된다. 대량 로그를 쏟아부을 때 발생하는 토큰 비용과 임베디드 DB 운영 복잡도를 얼마나 가볍게 제어하느냐가 중소 팀 도입의 핵심 관건이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 모델은 교체되는 소모품이고, 진짜 자산은 축적된 기억이다
            </h3>
            <p>
              매달 더 똑똑하고 더 싼 파운데이션 모델이 쏟아져 나오는 세상에서, 특정 모델 회사 서버에 갇힌 기억만큼 취약한 것은 없다.
            </p>
            <p>
              <strong><code>hindsightai/hindsight</code></strong>는 에이전트의 두뇌(LLM)와 기억(Memory)을 완전히 분리한다. <strong>오늘 쓰는 모델을 내일 오픈 웨이트 로컬 모델로 갈아끼워도 어제까지의 경험과 멘탈 모델이 온전히 살아남는 구조</strong>—그것이 하루 1,500명이 넘는 개발자가 이 기억 엔진에 별을 누른 진짜 이유다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Hindsight+AI+agent+memory+LongMemEval" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://hindsight.ai/oss" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 문서 &amp; 벤치마크
              </a>
              <a href="https://github.com/hindsightai/hindsight" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
