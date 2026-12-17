# -*- coding: utf-8 -*-
# Story 4: xzx34/PaperDraw (EARLY ROCKET B3 #1)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] xzx34/PaperDraw : EARLY ROCKET                    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_paperdraw.jpg" alt="PaperDraw Multi-Agent Scientific Figure Drawing Harness Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="rocket" style="width:12px;height:12px;fill:#fff;"></i> EARLY ROCKET</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 24.9시간 만에 ★606 (24.31★/h · 포크 36) · Apache-2.0</span>
              <span class="platform-tag">Python / Claude Code · Codex</span>
              <span class="platform-tag">xzx34 / PaperDraw</span>
            </div>

            <h2 class="main-headline article-headline">
              "AI 화가 4명이 동시에 논문 Figure 1을 그리고, 인간 편집장이 고른다" : 학술 도표 작화 하네스 <code>PaperDraw</code>
            </h2>

            <div class="article-subheadline">
              LaTeX 원고 본문을 읽고 아키텍처 도식·실험 그래프·표·부록까지 병렬 작화 — <em>Attention Is All You Need</em> Figure 1을 소스에서 직접 재현하며 증명한 인간-에이전트 협업 미학
            </div>
            <p class="article-snippet">
              논문 마감 직전, 저자들의 영혼을 가장 크게 갉아먹는 작업은 수식이 아니라 Illustrator와 TikZ를 붙잡고 씨름하는 'Figure 1' 아키텍처 도식입니다. 공개 <strong>24.9시간 만에 606스타</strong>(시간당 <strong>24.31★/h</strong>)를 돌파한 <strong><code>xzx34/PaperDraw</code></strong>는 Claude Code와 Codex가 논문 도표와 표를 그리도록 설계된 전용 에이전트 하네스입니다. 핵심 비결은 단일 모델에 맡기지 않고 <strong>4명의 독립 에이전트 화가가 컨텍스트를 비운 채 각기 다른 구도와 색감으로 초안을 그린 뒤</strong>, 인간 저자가 최선안을 고르고 사실 교정(Proofread)을 거쳐 LaTeX 본문에 자동 탑재하는 경합 파이프라인입니다.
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
              <i data-lucide="flame"></i> 1. 리드: 논문 저자의 밤을 새우게 하던 'Figure 1 지옥'에 던져진 4개의 펜
            </h3>
            <p>
              머신러닝 학회(NeurIPS, ICML, ICLR) 심사위원들이 논문을 열었을 때 가장 먼저 시선이 꽂히는 곳은 초록이 아니라 1페이지 혹은 2페이지 상단을 차지하는 'Figure 1' 개요도다. 아무리 참신한 아이디어를 내도 도표가 조악하거나 텍스트와 수치가 엇나가면 첫인상에서 치명타를 입는다. 반면 일반 이미지 생성 AI에 논문 그림을 맡기면 존재하지 않는 글자를 지어내거나(Gibberish), 텐서 차원 화살표가 허공을 가리키는 참사가 벌어진다.
            </p>
            <p>
              <strong><code>xzx34/PaperDraw</code></strong>는 이 오래된 난제를 "한 번에 완벽한 그림을 뽑으려 하지 말자"는 역발상으로 정면 돌파했다. Python 3.10+ 기반의 이 하네스는 Claude Code·Codex와 결합해 논문 LaTeX 소스를 직접 읽고, <strong>4명의 이종 AI 아티스트가 각기 독립된 가벼운 컨텍스트로 Figure 1을 병렬 작화</strong>한다. 심지어 저장소 대문에 내걸린 예제는 딥러닝의 성전 <em>Attention Is All You Need</em>의 LaTeX 원문에서 Figure 1을 새로 그려낸 결과물인데, 단 4개 초안 중 1개를 고르고 한 번의 기술 교정과 미세 수정만 거쳐 출판급 품질에 도달했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>메인 대화창은 오직 총괄 편집자 역할만 맡아 저자와 소통하고, 실제 작화·교정·설치는 모두 깨끗하게 격리된 독립 호출로 분산한다.</strong> 미학적 판단의 최종 권한은 언제나 4개의 시안을 나란히 펼쳐놓고 고르는 인간 저자에게 있다."
              </p>
              <small>— xzx34/PaperDraw Core Design 원칙 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '단일 대화창 프롬프트'보다 '역할 분리형 경합 하네스'가 압도적인가
            </h3>
            <p>
              오늘날 학술 AI 도구 시장은 두 갈래로 나뉜다. 상용 노코드 도구들은 템플릿 박스에 억지로 구겨 넣은 듯한 천편일률적 다이어그램을 뽑아내 연구자들 사이에서 금세 "AI로 그린 티 나는 그림(AI Slop)"이라는 낙인이 찍혔다. PaperDraw가 하루 만에 600명이 넘는 연구자와 엔지니어의 별표를 쓸어 담은 이유는, <strong>'피해야 할 AI 습관'과 저자 고유의 색감·서체·정보 밀도 취향을 지침(Instructions)과 레퍼런스 이미지로 구조화</strong>했기 때문이다.
            </p>
            <p>
              여기에 실험 그래프와 표는 본문 전체를 훑는 통합 기획 단계에서 차트 유형과 컬럼 폭, 컬러 팔레트가 겹치지 않도록 한꺼번에 조율한 뒤 병렬 렌더링한다. 말로 설명하기 힘든 "인쇄 크기 기준의 시각적 밀도와 여백 감각"을 레퍼런스 도표로 직접 주입하고, 서로 다른 모델 계열(Claude + Codex)을 경쟁시켜 창작의 다양성을 확보하는 발상은 향후 멀티에이전트 디자인 하네스의 표준 교과서가 될 만하다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 컨텍스트 오염을 차단하는 4단계 격리 작화 및 교정 루프
            </h3>
            <p>
              PaperDraw는 도표 하나를 수십 번 고치다 에이전트가 초기 요구사항을 망각하는 현상을 막기 위해 <strong>오케스트레이터와 아티스트의 완전한 컨텍스트 분리</strong>를 구현했다:
            </p>
            <ul>
              <li><strong>1) 슬림 오케스트레이션(Lean Main Conversation):</strong> 메인 에이전트는 저자의 피드백을 원문 의도 그대로 전달하고 완성 그림을 나란히 띄워주는 데만 집중한다. 저자의 추상적 코멘트를 경직된 수치 규칙으로 억지 변환하지 않아 아티스트의 전체 구도 판단을 보존한다.</li>
              <li><strong>2) 4-Artist 병렬 작화 &amp; 인쇄 크기 검수:</strong> 4개 병렬 호출이 각각 논문 본문·Figure 1 가이드·레퍼런스 도표만 건네받아 최종 인쇄(Printed Size) 해상도로 직접 그리며, 결과 이미지를 시각적으로 확인해 글자 겹침과 여백을 스스로 반복 수정한다.</li>
              <li><strong>3) 팩트체크 교정(Technical Proofreading) &amp; LaTeX 설치:</strong> 인간 저자가 4개 시안 중 1개를 픽(Pick)하면, 별도의 교정 에이전트가 논문 본문 수치·수식 기호와 그림 안의 텍스트가 100% 일치하는지 교차 검증한 뒤 LaTeX <code>\includegraphics</code> 및 캡션까지 깔끔히 삽입한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">PaperDraw 다중 아티스트 경합 &amp; 인간 선별 학술 도표 파이프라인</span>
                <span class="schematic-badge">4 Parallel Artists · Lean Context · Proofread · LaTeX Install</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Parallel 4-Artist Draft</div>
                  <div class="schematic-desc">
                    <strong>독립 컨텍스트 4종 동시 작화</strong><br>
                    본문 + 레퍼런스 + 미학 가이드 주입<br>
                    이종 모델로 구도·색감 다양성 극대화
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Human Pick &amp; Revision</div>
                  <div class="schematic-desc">
                    <strong>인간 편집장의 나란히 비교 선별</strong><br>
                    최선안 채택 후 저자 원문 피드백 전달<br>
                    인쇄 크기 기준 세밀한 레이아웃 조율
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Fact Proofread &amp; LaTeX</div>
                  <div class="schematic-desc">
                    <strong>독립 기술 교정 &amp; 논문 통합</strong><br>
                    기호·수치·화살표 오탈자 전수 대조<br>
                    실험 그래프/표 세트와 함께 본문 탑재
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="file-text" class="showcase-icon"></i>
                <span class="showcase-title">실제 산출물 — PaperDraw가 Attention Is All You Need LaTeX 소스에서 재작화한 Figure 1</span>
              </div>
              <img src="../assets/images/demo_paperdraw.png" alt="Figure 1 of Attention Is All You Need redrawn with PaperDraw" class="showcase-img">
              <p class="showcase-caption">
                ▲ xzx34/PaperDraw 공식 저장소에 공개된 실전 작화 결과. Transformer 아키텍처의 Scaled Dot-Product Attention, Multi-Head Attention, Encoder-Decoder 스택과 수식·벤치마크 수치(BLEU 28.4/41.8, F1 92.7)까지 4개의 초안 중 선별 및 1회 교정을 거쳐 완성한 화면.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 학술 출판과 디자인 외주 시장의 구조 재편
            </h3>
            <p>
              그동안 학술 도표 전문 일러스트레이터나 고가의 바이오·공학 다이어그램 SaaS(BioRender 등)는 연구자들이 직접 구현하기 버거운 시각적 일관성과 정밀도를 해자로 삼아 왔다. 하지만 PaperDraw처럼 Apache-2.0 라이선스로 완전 개방된 하네스가 등장하면서 상황은 급변하고 있다.
            </p>
            <ul>
              <li><strong>재현성과 연구 진실성의 새 기준:</strong> PaperDraw는 단순한 그림 쪼가리가 아니라 코드·스크립트로 도표와 실험 표를 생성하고 별도 교정 패스(Proofread)를 거치기 때문에, 논문 수치 데이터와 도표 사이의 불일치나 조작 의심을 원천적으로 줄여준다.</li>
              <li><strong>유연한 미학 레시피의 자산화가 경쟁력:</strong> 앞으로 연구실(Lab)의 브랜드 아이덴티티는 특정 상용 툴 구독이 아니라, 그 연구실만이 축적한 <code>PaperDraw</code> 레퍼런스 피규어 세트와 스타일 가이드 문서로 남게 된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 좋은 도표는 논문의 장식이 아니라, 생각의 가장 선명한 건축물이다
            </h3>
            <p>
              <em>"AI는 그릴 수 있지만, 무엇이 아름다운지는 인간이 결정한다."</em> <code>PaperDraw</code>가 24시간 만에 600명이 넘는 개발자와 연구자의 마음을 훔친 이유는 AI에게 예술적 전권을 넘기지 않고, 인간이 최고의 선택을 내릴 수 있도록 가장 효율적인 '다중 시안 제작팀'을 책상 위에 세워주었기 때문이다.
            </p>
            <p>
              다가오는 학회 마감일, 밤새 벡터 박스를 1픽셀씩 밀고 당기는 대신 4명의 AI 화가가 내놓은 시안을 커피 한 잔과 함께 품평해 보는 것은 어떨까?
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=PaperDraw+research+paper+figures+claude+code+codex" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/xzx34/PaperDraw" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
