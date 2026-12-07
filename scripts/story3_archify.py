# -*- coding: utf-8 -*-
# Story 3: tt-a1i/archify

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 3] tt-a1i/archify                                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_archify.jpg" alt="Archify Codebase to Interactive Visual Blueprint Editorial Illustration" class="article-thumb-img">
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★713 · 총 ★105,359 · skills.sh 200K+ 설치 · Apache-2.0</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">tt-a1i / archify</span>
            </div>

            <h2 class="article-headline">
              &quot;코드와 기획서를 한 줄 프롬프트로 10종 인터랙티브 아키텍처·진단 페이지로 빚어내다&quot; — 개발자 시각화 표준 <code>Archify</code>
            </h2>
            <p class="article-snippet">
              에이전트가 뱉어낸 수백 줄의 마크다운 텍스트와 깨진 Mermaid 다이어그램 대신, 커밋 해시와 원본 코드라인에 핀 고정된 검증형 HTML 시각화를 만들어 주는 <strong><code>tt-a1i/archify</code></strong>(오늘 ★713 · 총 ★105,359 · <code>v3.3.5</code>)가 화제입니다. 10종 다이어그램, 4가지 스타일 원페이지 리포트, PR/MR 코드 워크스루 및 1080p 영상 내보내기까지 단일 자립 HTML로 뽑아냅니다.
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
              <i data-lucide="flame"></i> 1. 리드: 텍스트 홍수 시대에 폭발한 "한 장으로 증명하는 시각적 이해"
            </h3>
            <p>
              코딩 에이전트가 코드를 짜는 속도가 빨라질수록, 정작 인간 팀원들이 치르는 대가는 커졌다. 2,000줄짜리 PR을 올리거나 장애 원인을 분석하라고 시키면 에이전트는 끝없는 불릿 리스트와 제멋대로 추측한 텍스트 요약을 쏟아낸다. 정작 아키텍처 다이어그램을 그려달라고 하면 화살표가 겹치고, 파일 경로가 틀리며, 존재하지 않는 함수 이름을 지어낸 Mermaid 박스 몇 개가 튀어나오기 일쑤다.
            </p>
            <p>
              오늘 GitHub 전체 트렌딩에서 하루 만에 <strong>713개의 스타</strong>를 추가하며 누적 <strong>105,359 스타</strong>·<code>skills.sh</code> 20만 설치를 넘긴 <strong><code>tt-a1i/archify</code></strong>(Apache-2.0 · <code>v3.3.5</code>)는 이 문제에 대해 "목업이 아닌 <strong>증거(Proof, not promises)</strong>"를 슬로건으로 내걸었다. Cursor, Claude Code, Codex CLI, OpenCode, GitHub Copilot에 <code>llms.txt</code> 한 줄만 읽히면, 에이전트가 실제 저장소를 판독해 버전 관리되는 JSON IR(중간 표현)을 생성하고 144가지 구조·레이아웃 무결성 검사를 통과한 <strong>단일 인터랙티브 HTML</strong>을 완성한다.
            </p>

            <div class="editorial-quote">
              <p>
                "아래의 모든 프레임은 목업이 아니라 살아있는 Archify 아티팩트다. 각각 <strong>버전 관리되는 JSON IR로부터 재생성되고, 구조적 무결성을 검증받으며, 그것을 만들어낸 정확한 소스 코드에 연결</strong>된다. 결론을 먼저 말하고, 단계별 설명이 시퀀스 다이어그램 옆에 나란히 붙어 읽는 순간 해당 노드에 불을 밝힌다."
              </p>
              <small>— tt-a1i / archify 공식 쇼케이스(archify.si/gallery.html) &amp; README (Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '단순 다이어그램'을 넘어 Explainer·PR 워크스루까지 집어삼켰나
            </h3>
            <p>
              Archify가 단순한 차트 생성기를 넘어 10만 스타급 생태계로 자리 잡은 이유는 <strong>질문에서 답변으로 이어지는 엔지니어의 사고 흐름 전체</strong>를 제품화했기 때문이다. 예를 들어 <em>"평균 응답시간은 그대로인데 API P99 지연시간이 80ms에서 600ms로 뛰었다. 원인과 조사 방법을 한 페이지로 답해줘"</em>라고 주문하면, Archify는 채팅창에 긴 글을 쓰는 대신 <strong>Explainer 페이지</strong>를 조립한다.
            </p>
            <p>
              맨 위에는 핵심 결론과 근거가 먼저 놓이고, 하위 패널마다 질문 하나씩과 표·차트·코드·다이어그램이 배치된다. 텍스트 스텝을 읽으면 옆에 붙은 시퀀스 다이어그램의 해당 화살표가 실시간으로 점등되고, 특정 주장이나 소스 인용은 실제 저장소의 <strong>커밋 해시(Commit Pin)와 파일 라인</strong>에 닻을 내려 거짓말(Hallucination)을 원천 차단한다. 완성된 파일은 단일 HTML이라 슬랙이나 브라우저로 그대로 공유하거나 PNG·WebP·JPG 장문 이미지, PDF, 심지어 PR/MR 1080p 스토리 영상으로 내보낼 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: JSON IR 중간 표현, 10종 다이어그램 엔진 &amp; 4모드 Explainer
            </h3>
            <p>
              Archify가 LLM에게 날것의 SVG/HTML을 매번 즉흥적으로 짜게 하지 않고 높은 렌더링 성공률을 유지하는 데는 명확한 컴파일러식 구조가 깔려 있다:
            </p>
            <ul>
              <li><strong>10종 다이어그램 &amp; JSON IR 분리 설계:</strong> Architecture, Workflow, Sequence, Data flow, Lifecycle, Entity-relationship, Class, Tree, Timeline, Waterfall 10가지 유형을 지원한다. 에이전트는 레이아웃 좌표 계산 대신 구조화된 JSON IR을 출력하고, Archify의 검증기(Structural Checker)가 노드 연결성과 겹침을 자동 검증한 뒤 HTML 뷰어로 구워낸다.</li>
              <li><strong>4가지 스타일의 원페이지 Explainer &amp; 트리거 제어:</strong> 4가지 테마 스타일과 라이트/다크 모드를 제공하며, <code>~/.claude/CLAUDE.md</code>나 <code>~/.codex/AGENTS.md</code>에 <code>[archify explainer: proactive]</code>, <code>always-on</code>, <code>on-demand</code> 플래그를 넣어 복잡한 진단·비교 질문 시 자동으로 한 페이지 리포트를 생성하게 제어할 수 있다.</li>
              <li><strong>아키텍처 진단 &amp; PR/MR 1080p 스토리 워크스루:</strong> 저장소 전체를 매핑해 병목·의존성 문제를 다이어그램 위에 직접 띄우거나(Architecture Diagnosis), 실제 Pull Request의 변경 흐름을 단계별 내레이션과 함께 1080p 비디오 워크스루로 출력한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Archify 소스 기반(Source-Backed) JSON IR → 인터랙티브 시각화 파이프라인</span>
                <span class="schematic-badge">10 Diagram Types · Commit-Pinned Evidence · Apache-2.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Codebase &amp; Intent Parsing</div>
                  <div class="schematic-desc">
                    저장소 코드·PR Diff·자연어 아이디어를 분석<br>
                    주장마다 <strong>커밋 해시 &amp; 소스 카드</strong> 자동 매핑<br>
                    Cursor·Claude·Codex·OpenCode <code>llms.txt</code> 연동
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Versioned JSON IR &amp; Check</div>
                  <div class="schematic-desc">
                    10종 다이어그램 표준 <strong>JSON IR</strong> 생성<br>
                    구조·레이아웃 무결성 자동 검증 게이트 통과<br>
                    대화형 수정("인증 추가", "캐시미스 강조") 지원
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Single HTML &amp; Multi-Export</div>
                  <div class="schematic-desc">
                    단계-다이어그램 동기 점등 <strong>Explainer HTML</strong><br>
                    4가지 스타일 + 라이트/다크 테마 즉시 전환<br>
                    PNG·WebP·PDF·<strong>1080p PR 스토리 영상</strong> 출력
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 갤러리 실화면 — archify.si/gallery.html 16종 소스 검증 아티팩트 및 10종 다이어그램 필터</span>
              </div>
              <img src="../assets/images/demo_archify.png" alt="Archify Official Interactive Diagram Gallery Showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ archify.si/gallery.html 실화면. "Proof, not promises"라는 선언 아래 Architecture·Workflow·Sequence·Data flow·Lifecycle·ER·Class·Tree·Timeline·Waterfall 10개 카테고리의 실제 생성 HTML 아티팩트(16개 시나리오, 144개 구조 체크 PASS)를 브라우저에서 바로 클릭해 탐색할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 산업 분기점: 정적 화이트보드 SaaS를 대체하는 '코드-동기화 아티팩트'
            </h3>
            <p>
              Archify의 폭발은 기존 협업 화이트보드 및 다이어그램 SaaS 시장에 묵직한 신호를 보낸다:
            </p>
            <ul>
              <li><strong>"그린 지 하루 만에 낡아버리는" 다이어그램의 종말:</strong> Miro나 Lucidchart, Excalidraw에 손으로 그린 시스템 구조도는 코드가 세 번만 커밋돼도 현실과 어긋난다. 반면 에이전트가 코드와 PR에서 직접 JSON IR을 뽑아내 커밋에 핀 고정하는 방식은 문서화와 설계 리뷰를 CI 워크플로우의 부산물로 만든다.</li>
              <li><strong>단일 파일 소유권과 오픈소스 경계:</strong> 외부 유료 클라우드 계정에 팀의 아키텍처 지식을 가두는 대신, 수정·재배포가 자유로운 단일 HTML과 버전 관리 가능한 JSON IR을 손에 쥐여 준다. 다만 에이전트가 뱉는 설명 자체의 정확도는 결국 원본 코드를 얼마나 깊이 읽었는지(Context Coverage)에 좌우되므로, 시각화가 화려할수록 커밋 핀과 소스 카드를 직접 눌러 확인하는 습관이 중요하다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 미래의 코드 리뷰는 Diff 텍스트가 아니라 '살아있는 한 페이지'에서 시작된다
            </h3>
            <p>
              긴 산문으로 시스템 장애나 PR 변경점을 설득하는 시대는 서서히 저물고 있다.
            </p>
            <p>
              <strong><code>tt-a1i/archify</code></strong>는 에이전트에게 코딩 능력뿐 아니라 <strong>'시각적 편집장'의 도구</strong>를 쥐여 주었다. 결론이 맨 앞에 놓이고, 근거가 커밋에 못 박히며, 다이어그램이 내 시선을 따라 불을 밝히는 한 페이지—그것이 2026년 말 개발자들이 문서를 읽는 새로운 표준이 되고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Archify+interactive+architecture+diagram+AI+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://archify.si" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 라이브 갤러리 (archify.si)
              </a>
              <a href="https://github.com/tt-a1i/archify" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
