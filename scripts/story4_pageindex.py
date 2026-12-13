# -*- coding: utf-8 -*-
# Story 4: VectifyAI/PageIndex

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] VectifyAI/PageIndex                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_pageindex.jpg" alt="VectifyAI PageIndex Vectorless Reasoning RAG Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="book-open" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">📑 오늘 ★204 (총 ★41,228 · 포크 3,533) · MIT · v0.8.11</span>
              <span class="platform-tag">Vectorless RAG</span>
              <span class="platform-tag">VectifyAI / PageIndex</span>
            </div>

            <h2 class="article-headline">
              "벡터 DB도, 청킹도, OCR도 버렸다" — 인간처럼 목차 트리를 추론해 98.7% 정확도를 찍은 <code>PageIndex v0.8.11</code>
            </h2>

            <div class="article-subheadline">
              의미 유사도가 아닌 계층형 트리 추론으로 문서를 탐색해 420페이지 PDF 질의 비용을 16.6배 낮추고, API 키 없이 Claude 구독만으로도 로컬 구동되는 오픈소스 RAG 엔진
            </div>
            <p class="article-snippet">
              수백 페이지짜리 사업보고서(10-K)나 법률 계약서를 512토큰씩 난도질해 벡터 DB에 욱여넣는 기존 RAG는 '유사하지만 관련 없는' 문장만 건져 올리기 일쑤였습니다. 오늘 Python 트렌딩 상위권(<strong>+204스타</strong>, 총 <strong>41,228스타</strong>)에 오른 <strong><code>VectifyAI/PageIndex</code></strong>는 AlphaGo의 트리 탐색에서 착안해 벡터 DB·청킹·OCR을 모두 제거하고 문서 레이아웃 기반의 <strong>계층적 목차 트리 인덱스</strong> 위를 LLM이 직접 추론하며 찾아가는 방식을 제시합니다. 최근 <code>v0.8.10~0.8.11</code>에서 멀티코어 고속 인덱싱(Flash)과 커스텀 <code>base_url</code> 지원까지 더해지며 로컬·클라우드 통합 SDK로 급부상했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 50% 정확도에 갇힌 벡터 RAG의 한계, "인간 전문가는 책을 500자씩 잘라 읽지 않는다"
            </h3>
            <p>
              지난 3년간 AI 엔지니어링의 공식은 거의 신앙에 가까웠다. PDF가 들어오면 OCR로 글자를 뜯고, 고정 길이 청크(Chunk)로 토막 낸 뒤, 임베딩 모델로 벡터를 구워 Pinecone이나 pgvector에 집어넣는 파이프라인. 하지만 금융 애널리스트나 변호사가 1,000페이지짜리 연차보고서를 읽을 때 하는 행동은 그와 정반대다. 인간은 먼저 목차와 섹션 계층을 훑고, "영업이익률 변동은 3장 재무제표 주석 어딘가에 있겠군" 하고 페이지를 펼쳐 맥락을 따라간다.
            </p>
            <p>
              <strong><code>VectifyAI/PageIndex</code></strong>는 바로 그 '유사성(Similarity) ≠ 관련성(Relevance)'의 균열을 파고들었다. 10-K 재무보고서 QA 벤치마크인 FinanceBench에서 기존 벡터 기반 RAG가 50% 안팎의 정확도에 머문 반면, PageIndex는 무려 <strong>98.7%의 최고 기록(SOTA)</strong>을 세웠다. 무엇보다 개발자들이 환호하는 대목은 설치의 가벼움이다. <code>pip install -U pageindex</code> 한 줄이면 벡터 DB 서버도, 임베딩 파이프라인도 없이 <code>./.pageindex</code> 로컬 폴더 하나만으로 즉시 문서를 인덱싱하고 질의한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>벡터 검색이 내놓는 것은 불투명한 '감각적 검색(vibe retrieval)'에 불과하다.</strong> 전문 문서가 요구하는 것은 의미 유사도가 아니라 관련성(Relevance)이며, <strong>관련성은 오직 문서의 트리 구조 위를 인간처럼 오르내리는 LLM 추론(Reasoning)을 통해서만 도달할 수 있다.</strong>"
              </p>
              <small>— VectifyAI/PageIndex 프레임워크 선언 및 FinanceBench 분석 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: <code>v0.8.11</code>과 'OCR 퇴출' 선언이 바꾼 에이전트 문서 계층의 판도
            </h3>
            <p>
              <code>PageIndex</code>가 4만 1천 스타를 넘어 오늘 다시 트렌딩을 탄 배경에는 지난 한 달간 쏟아진 급진적 업데이트와 12월 10~11일 연속 릴리스된 <strong><code>v0.8.10</code>·<code>v0.8.11</code></strong>이 있다. VectifyAI는 11월 "우리는 여전히 OCR이 필요한가?"라는 글을 통해 자사 모든 제품에서 OCR 단계를 제거하고 원본 페이지를 시각·레이아웃 수준에서 직접 읽도록 전환해 정확도와 비용을 동시에 잡았다고 선언했다.
            </p>
            <p>
              이어 12월 공개된 <strong>Page Split·Outline·Classify API</strong>(PoliTax-Split 1위)와 로컬 SDK <code>v0.8.10~11</code> 업데이트는 실전 성능을 극한까지 끌어올렸다. 5페이지 이상 문서부터 가용한 모든 CPU 코어 워커 프로세스를 동원하는 <strong>고속 Flash 레이아웃 클러스터링</strong>으로 9페이지~1,098페이지 PDF 로컬 인덱싱을 단 <strong>13초~4.5분</strong>(페이지당 약 <strong>$0.0011</strong>, 1,000쪽 교재 1달러 수준)에 끝낸다. 심지어 OpenAI·Anthropic·OpenRouter API 키가 없어도 <code>pip install "pageindex[claude]"</code>를 설치하고 <code>claude-code/haiku</code>·<code>claude-code/opus</code>를 지정하면 <strong>기존 Claude Code 구독 플랜 그대로 로컬 RAG를 무과금 구동</strong>할 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 레이아웃 통계 기반 트리 생성과 에이전트 트리 탐색
            </h3>
            <p>
              벡터 임베딩 없이 어떻게 수천 페이지 문서에서 수 초 만에 정확한 근거 페이지와 좌표 박스까지 찾아낼까? PageIndex는 인덱싱과 검색의 비용 구조를 완전히 분리해 설계했다:
            </p>
            <ul>
              <li><strong>LLM 비용을 아끼는 레이아웃 통계 트리 추출:</strong> <code>submit_document("report.pdf")</code>는 문서의 계층 트리(<code>title</code>, <code>node_id</code>, <code>start_index</code>, <code>end_index</code>, <code>nodes</code>)를 LLM이 아니라 <strong>PDF 자체의 레이아웃 통계에서 1차로 고속 추출</strong>한다. 가벼운 <code>index=</code> 모델(<code>gpt-6-luna</code>, <code>claude-code/haiku</code> 등)은 각 노드의 요약문과 계층 정제만 담당하므로 1회 인덱싱 비용이 페이지당 $0.001 수준에 불과하다.</li>
              <li><strong>에이전트 추론 기반 트리 탐색(<code>chat()</code> &amp; <code>citations=True</code>):</strong> 질의가 들어오면 고성능 <code>chat=</code> 추론 모델이 루트 목차 트리에서 시작해 관련 있는 서브트리만 점진적으로 펼쳐 <code>get_page_content(doc_id, "5-7")</code>로 원문을 읽는다. <code>citations=True</code> 옵션은 각 주장마다 <code>&lt;cite doc="..." page="71" box="0.055,0.145,..."/&gt;</code> 형태의 페이지·바운딩박스 태그를 붙여 근거를 100% 추적 가능하게 만든다.</li>
              <li><strong>네이티브 PDF 통째 입력 대비 16.6배 비용 절감:</strong> 질문할 때마다 PDF 전체를 프롬프트에 밀어 넣는 방식과 비교해, 동일 정답 기준으로 52페이지 문서에서는 <strong>2.1배</strong>, 420페이지 문서에서는 <strong>16.6배</strong> 낮은 토큰 비용을 기록했고, 컨텍스트 윈도우를 아예 초과하는 805페이지 문서도 거뜬히 처리했다.</li>
              <li><strong>멀티 프레임워크 통합 에이전트 어댑터:</strong> OpenAI Agents SDK(<code>as_openai_tools()</code>), Anthropic SDK(<code>as_anthropic_tools()</code>), Claude Agent SDK MCP 서버(<code>as_claude_mcp()</code>), LangChain/PydanticAI용 일반 Python 도구(<code>agent_tools()</code>)를 기본 내장하고, <code>v0.8.11</code>에서 모든 클라이언트가 자체 호스팅 게이트웨이용 <code>base_url</code>을 직접 받도록 확장됐다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">PageIndex v0.8.11 Vectorless Reasoning RAG 동작 파이프라인</span>
                <span class="schematic-badge">No Vector DB · No Chunking · No OCR · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Layout-First Tree Indexing</div>
                  <div class="schematic-desc">
                    PDF 레이아웃 통계 + 멀티코어 Flash 클러스터링<br>
                    계층형 JSON 목차 트리 생성 (<code>./.pageindex</code>)<br>
                    <strong>~$0.001/페이지</strong> · 1,098페이지 <strong>4.5분</strong> 완료
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Agentic Tree Search</div>
                  <div class="schematic-desc">
                    <strong><code>chat=</code></strong> 모델이 목차 요약만 보고 분기 선택<br>
                    유사도 검색 대신 다단계 추론으로 해당 노드 진입<br>
                    420p 문서 기준 통째 입력 대비 <strong>16.6배 비용 절감</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Verifiable Box Citations &amp; MCP</div>
                  <div class="schematic-desc">
                    페이지 번호·바운딩박스(<code>box="..."</code>) 정밀 인용<br>
                    Claude 구독(<code>claude-code/</code>) 무과금 로컬 연동<br>
                    OpenAI·Anthropic·Claude MCP 원클릭 도구 노출
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layers" class="showcase-icon"></i>
                <span class="showcase-title">공식 플랫폼 및 벤치마크 — pageindex.ai (VectifyAI)</span>
              </div>
              <img src="../assets/images/demo_pageindex.png" alt="PageIndex Official Platform and Benchmark Overview" class="showcase-img">
              <p class="showcase-caption">
                ▲ PageIndex 공식 플랫폼(pageindex.ai) 초기화면. "No OCR, no embeddings, no vector database" 철학 아래 Page Search·Outline·Extract·Split·Classify API와 RAG 에이전트 계층, ExtractBench·PoliTax-Split 1위 및 기존 임베딩 대비 +42% 정확도 벤치마크를 제시한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 벡터 DB 제국의 균열과 로컬/클라우드 하이브리드 전략
            </h3>
            <p>
              수십억 달러 밸류에이션을 받던 전용 벡터 데이터베이스와 임베딩 API 생태계에게 <code>PageIndex</code>의 부상은 불편한 질문을 던진다. 만약 수만 개 문서의 '다량 고속 검색'이 아니라 <strong>"긴 전문 문서 한두 권에서 오답이 절대 용납되지 않는 금융·법률·규제 감사 질의"</strong>라면, 애초에 벡터 DB라는 인프라 자체가 과잉 설계였을 가능성이 크기 때문이다.
            </p>
            <ul>
              <li><strong>MIT 오픈소스 로컬 코어 vs. 비전·OCR-free 클라우드 해자:</strong> 텍스트 기반 PDF를 로컬에서 처리하는 Python SDK는 <code>MIT</code>로 완전 개방하고, 스캔 문서·표·도표가 뒤섞인 고난도 멀티모달 문서와 시각적 바운딩박스 인용(<code>ExtractBench</code> 1위), 컬렉션·폴더·VPC 온프레미스 배포를 <code>PageIndex Cloud</code>($0.03/page 표준 Extract API 등)로 수익화하는 정교한 오픈 코어 모델을 구축했다.</li>
              <li><strong>데이터 감사 추적성(Auditability)과 규제 적합성:</strong> 금융감독원·SEC 공시(10-K)나 의료·법률 문서에 AI를 도입할 때 가장 큰 법적 걸림돌은 "왜 이 답변이 나왔는지 근거를 댈 수 없는 블랙박스"다. PageIndex는 에이전트가 밟아 내려간 트리 노드 경로와 원문 페이지 바운딩박스를 그대로 증거로 남기므로, 향후 AI 규제 준수(Compliance) 문서 파이프라인에서 결정적 우위를 갖는다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 검색은 끝났고, 이제 문서를 '읽는' 에이전트만 남았다
            </h3>
            <p>
              임베딩 벡터 공간에서의 코사인 거리는 결국 단어의 표면적 이웃을 찾을 뿐, 논리의 인과관계를 쫓지 못한다.
            </p>
            <p>
              <strong><code>VectifyAI/PageIndex</code></strong>가 4만 1천 스타를 끌어모으며 증명한 것은 단순하다. <strong>모델의 추론 능력이 충분히 똑똑해진 시대에는, 문서를 토막 내어 수학 공간에 흩뿌리는 대신 인간이 만든 목차와 페이지 구조를 그대로 건네주는 편이 훨씬 싸고 정확하다.</strong>
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=PageIndex+VectifyAI+Vectorless+RAG" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://pageindex.ai/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 사이트 (pageindex.ai)
              </a>
              <a href="https://github.com/VectifyAI/PageIndex" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
