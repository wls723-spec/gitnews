# -*- coding: utf-8 -*-
# Story 4: Graphify-Labs/graphify

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] Graphify-Labs/graphify                            -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_graphify.jpg" alt="Graphify AST Knowledge Graph for Coding Agents Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="network" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★453 (총 ★159,529) · Apache-2.0 · v0.9.129</span>
              <span class="platform-tag">Knowledge Graph</span>
              <span class="platform-tag">Graphify-Labs / graphify</span>
            </div>

            <h2 class="article-headline">
              "코드베이스를 무식하게 <code>grep</code>하는 시대는 끝났다" — Tree-sitter AST로 코드·PDF·SQL 스키마를 질의형 지식 그래프로 엮는 <code>Graphify</code>
            </h2>

            <div class="article-subheadline">
              임베딩·벡터 DB 없이 로컬 AST 결정론적 파싱과 <code>EXTRACTED</code>/<code>INFERRED</code> 신뢰도 태그로 코딩 에이전트의 아키텍처 추론력을 재정의하다
            </div>
            <p class="article-snippet">
              수천 개 파일로 얽힌 모노레포에 코딩 에이전트를 투입하면, 에이전트는 <code>grep</code>과 파일 읽기를 수십 번 반복하느라 컨텍스트 창과 토큰 비용을 순식간에 태워버립니다. 누적 스타 <strong>159,529개</strong>(오늘 <strong>+453개</strong>, 포크 <strong>15,375회</strong>)를 기록한 <strong><code>Graphify-Labs/graphify</code></strong>는 터미널에서 <code>/graphify .</code> 한 줄로 코드·문서·SQL 스키마·PDF·이미지까지 탐색 가능한 실제 지식 그래프(<code>graph.html</code>)로 직조해 에이전트에게 아키텍처의 조감도를 쥐여줍니다.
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
              <i data-lucide="flame"></i> 1. 리드: 백터 검색(RAG)이 놓친 코드의 '구조적 맥락'을 100% 로컬 그래프로 복원하다
            </h3>
            <p>
              LLM 코딩 어시스턴트가 거대한 레거시 저장소에서 가장 자주 저지르는 실수는 "이름만 비슷한 엉뚱한 함수"를 수정하는 것이다. 청크 단위로 코드를 쪼개 벡터 DB에 구겨 넣는 기존 RAG 방식은 의미론적 유사도(cosine similarity)는 찾을지언정, <em>"이 엔드포인트에서 저 SQL 테이블까지 실제로 어떤 미들웨어와 의존성 경로(Path)를 타고 흐르는가"</em>라는 구조적 인과관계를 뭉개버린다.
            </p>
            <p>
              YC S26 선정 및 ROSS Index Q3 2026에서 가장 빠르게 성장한 오픈소스 스타트업 2위에 오른 <strong><code>Graphify-Labs/graphify</code></strong>는 이 문제를 정반대의 제1원리로 풀었다. <code>uv tool install graphifyy</code> 설치 후 Claude Code·Cursor·Codex 등 20여 개 어시스턴트 안에서 <code>/graphify .</code>를 입력하면, 30초 만에 프로젝트 전체를 순회 가능한 지식 그래프로 빌드하고 브라우저에서 클릭·필터링할 수 있는 인터랙티브 <code>graphify-out/graph.html</code>을 토해낸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>벡터 인덱스가 아니다. 임베딩도, 벡터 스토어도 없다.</strong> 코드는 <code>tree-sitter</code> AST로 100% 로컬에서 결정론적으로 파싱되며 LLM 호출도 외부 유출도 없다. 모든 엣지는 소스 명시(<code>EXTRACTED</code>)인지 추론(<code>INFERRED</code>)인지 꼬리표를 단다."
              </p>
              <small>— Graphify-Labs / graphify 공식 아키텍처 명세 (v0.9.129)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '추측하는 AI'에서 '근거 태그를 검증하며 순회하는 AI'로
            </h3>
            <p>
              대규모 코드베이스에서 가장 위험한 환각은 AI가 "아마 이 함수가 저 모듈을 부를 것"이라고 단정 짓는 순간 발생한다. <code>Graphify</code>가 개발자들에게 열광적인 지지를 받는 이유는 그래프의 모든 연결선(Edge)에 <strong>인식론적 투명성</strong>을 강제했기 때문이다.
            </p>
            <p>
              예컨대 <code>graphify path "FastAPI" "ModelField"</code>를 실행하면, AST에서 직접 확인된 호출·임포트 관계는 <code>[EXTRACTED]</code>로, 문서나 아키텍처 서술에서 의미론적으로 연결된 관계는 <code>[INFERRED]</code>로 구분해 3홉 최단 경로를 제시한다. 덕분에 인간 개발자든 코딩 에이전트든 "실제 컴파일러가 본 사실"과 "문서에서 추론된 맥락"을 명확히 가려가며 리팩토링 범위를 산정할 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Tree-sitter AST 결정론 파서 × 멀티모달 시맨틱 패스
            </h3>
            <p>
              <code>Graphify</code>가 코드와 비정형 문서(PDF, 이미지, 비디오)를 단일 그래프로 융합하는 하이브리드 파이프라인은 3단계로 작동한다:
            </p>
            <ul>
              <li><strong>무비용·무전송 Tree-sitter AST 코드 매핑:</strong> 소스 코드는 LLM 토큰을 단 1개도 쓰지 않고 로컬 <code>tree-sitter</code> 파서로 함수·클래스·메서드·SQL 스키마·임포트 심볼을 결정론적으로 추출해 <code>[EXTRACTED]</code> 노드를 세운다. 폐쇄망이나 보안이 엄격한 사내 코드도 외부 API로 나가지 않는다.</li>
              <li><strong>문서·PDF·멀티모달 시맨틱 패스:</strong> 아키텍처 설계 PDF, 마크다운 문서, 다이어그램 이미지 등은 사용자의 기존 어시스턴트 모델이나 설정된 API 키를 거쳐 개념 노드를 추출하고 코드 노드와 <code>[INFERRED]</code> 엣지로 연결한다.</li>
              <li><strong>서브시스템 자동 클러스터링 &amp; 3종 산출물(<code>graphify-out/</code>):</strong> 그래프 커뮤니티 탐지로 핵심 서브시스템을 색상별로 자동 군집화하고, 사람이 탐색하는 <code>graph.html</code>과 에이전트가 즉시 질의(<code>graphify path</code> 등)해 세션 간 재사용하는 구조화 그래프 파일을 출력한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Graphify 코드·문서 통합 지식 그래프 파이프라인 (/graphify .)</span>
                <span class="schematic-badge">Apache-2.0 · Tree-sitter AST · Zero Vector DB</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Hybrid Parsing Layer</div>
                  <div class="schematic-desc">
                    코드·SQL·설정 → <strong>로컬 tree-sitter AST</strong> (LLM 0)<br>
                    Docs·PDF·이미지·비디오 → 어시스턴트 시맨틱 패스<br>
                    보안 코드의 외부 유출 없는 <strong>1차 구조 추출</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Confidence-Tagged Graph</div>
                  <div class="schematic-desc">
                    실제 구문 연결 → <code>[EXTRACTED]</code> 태그 부여<br>
                    문서/의미 연결 → <code>[INFERRED]</code> 태그 분리<br>
                    서브시스템 군집화 · 임베딩 없는 <strong>순수 그래프 DB</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Agent &amp; Human Query</div>
                  <div class="schematic-desc">
                    <code>graphify path "A" "B"</code> 최단 인과 경로 추적<br>
                    <code>graphify-out/graph.html</code> 브라우저 인터랙티브 뷰<br>
                    Claude Code · Cursor · Codex <strong>세션 간 맥락 재사용</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="share-2" class="showcase-icon"></i>
                <span class="showcase-title">FastAPI 코드베이스 지식 그래프 실구동 화면 — Graphify (graph.html)</span>
              </div>
              <img src="../assets/images/demo_graphify.png" alt="Graphify Interactive Knowledge Graph of FastAPI Codebase" class="showcase-img">
              <p class="showcase-caption">
                ▲ Graphify-Labs/graphify가 FastAPI 코드베이스를 분석해 생성한 인터랙티브 지식 그래프(graph.html) 실화면. 색상별로 자동 군집화된 서브시스템과 클릭 가능한 개념 노드·의존성 엣지를 한눈에 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 오픈 코어 전략: 로컬 CLI에서 엔터프라이즈 SDLC 그래프로
            </h3>
            <p>
              <code>Graphify</code>는 16만 스타에 육박하는 거대한 오픈소스 커뮤니티 위에서 매우 영리한 오픈 코어(Open-Core) 확장을 밟고 있다:
            </p>
            <ul>
              <li><strong>Apache-2.0 로컬 엔진 + 상용 SDLC 클라우드:</strong> 단일 저장소를 분석하는 로컬 CLI와 20+ 코딩 에이전트 통합은 Apache-2.0 오픈소스로 완전히 개방해 개발자 저변을 쓸어 담았다. 반면 유료 상용 제품(<code>app.graphify.com</code>)은 모노레포·멀티레포 횡단 동기화, 정형 검증, Sentry 장애 로그·Jira 티켓 커넥터를 결합해 "장애와 티켓과 코드가 한 그래프 위에 놓이는 상시 SDLC 두뇌"를 수익 모델로 삼는다.</li>
              <li><strong>grep·RAG 인프라 대체 압력:</strong> 단순 텍스트 임베딩 기반 코드 인덱싱 툴들에게, "결정론적 AST + 그래프 순회"를 무기로 내세운 <code>Graphify</code>의 부상은 정확도와 비용 양면에서 정면 도전장을 내밀고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 1,000줄을 읽어 추측하는 에이전트보다, 3홉의 지도를 보는 에이전트가 이긴다
            </h3>
            <p>
              인간 시니어 엔지니어가 신입보다 빠른 이유는 타자 속도가 아니라, 머릿속에 프로젝트 전체의 지형도와 의존성 그래프를 품고 있기 때문이다.
            </p>
            <p>
              <strong><code>Graphify-Labs/graphify</code></strong>는 코딩 에이전트에게 바로 그 <strong>엔지니어링 지도</strong>를 쥐여주는 도구다. 맹목적인 문자열 검색(<code>grep</code>)의 안개를 걷어내고 <code>EXTRACTED</code>와 <code>INFERRED</code>로 선명히 그어진 그래프 위를 걷기 시작할 때, AI는 비로소 파일 조각이 아닌 시스템 전체를 이해하기 시작한다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=graphify+knowledge+graph+coding+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://graphify.com/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (graphify.com)
              </a>
              <a href="https://github.com/Graphify-Labs/graphify" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
