# -*- coding: utf-8 -*-
# Story 2: the-shop/mitnc (TRENDING & HN EXPLOSION #2)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] the-shop/mitnc : TRENDING #2                      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_mitnc_dec21.jpg" alt="MITNC-1.0 Open Source License Revolt Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-ban" style="width:12px;height:12px;fill:#fff;"></i> TECH REVOLT #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 33.4시간 만에 ★11,821 (354.38★/h) · HN 2,071점</span>
              <span class="platform-tag">LicenseRef-MITNC-1.0</span>
              <span class="platform-tag">the-shop / mitnc</span>
            </div>

            <h2 class="main-headline article-headline">
              "당신들만 연구를 막고 사다리를 걷어찬다면, 우리 코드도 당신들만 빼고 쓴다" : AI 연구 통제에 맞선 라이선스 반란 <code>MITNC-1.0</code>
            </h2>

            <div class="article-subheadline">
              Anthropic의 12월 18일 'LLM 사전학습 R&amp;D 제한' 발표 직후 폭발한 개발자 역공 — <code>MIT + NO CLAUDE</code> 조항과 EU DSM 제4조(3) TDM 옵트아웃 결합으로 33시간 만에 1.18만 스타 돌파
            </div>
            <p class="article-snippet">
              이번 주말 실리콘밸리와 오픈소스 생태계를 뒤흔든 최대 사건은 새로운 모델 출시가 아니라 <strong>라이선스 파일 하나</strong>였습니다. 12월 18일 Anthropic이 "차기 Opus 모델부터 외부 사용자의 LLM 사전학습·아키텍처·스케일링 연구를 차단하되 자사 내부 모델에는 제한을 두지 않겠다"고 발표하자, 하루 만에 등장한 <strong><code>the-shop/mitnc</code></strong>(<code>MIT + NO CLAUDE License</code>)가 GitHub <strong>11,821스타</strong>(시간당 354★)와 Hacker News <strong>2,071점</strong>을 쓸어 담았습니다. 관련 항의 스레드와 Opus 5.5 과잉 차단 고발까지 합산하면 HN에서만 <strong>7,500점 이상</strong>이 터져 나온 초유의 오픈소스 반발입니다.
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
              <i data-lucide="flame"></i> 1. 리드: 12월 18일 금요일의 블로그 글 하나가 주말 인터넷을 불태웠다
            </h3>
            <p>
              2026년 12월 18일 금요일, Anthropic이 공식 블로그에 올린 <em>"Expanding our safeguards on AI research"</em>(809점·818댓글) 선언문은 개발자 커뮤니티의 역린을 정면으로 건드렸다. 요지는 명확했다. 차기 Opus 모델부터 외부 연구자와 일반 사용자가 LLM 사전학습 데이터·토크나이저·모델 아키텍처·옵티마이저·스케일링 법칙에 관한 AI R&amp;D를 수행하지 못하도록 차단하고 성능을 제한하되, <strong>Anthropic 내부 연구용 모델은 아무런 제한 없이 그대로 유지한다</strong>는 것이었다.
            </p>
            <p>
              반응은 즉각적이고 격렬했다. 토요일 오전 X와 Hacker News에서는 <em>"Anthropic이 과학적 자유의 최대 위협이 되고 있다"</em>(<strong>2,843점</strong>·934댓글)는 비판과 함께 <em>"Opus 5.5가 생물학 인접 코드 작성을 일괄 거부한다"</em>(<strong>1,800점</strong>·538댓글)는 성토가 빗발쳤고, 조지 호츠(geohot)까지 <em>"이미 늦었다(It's already too late)"</em>며 사다리 걷어차기를 정면 비판했다. 그리고 그 분노가 구체적인 법적·기술적 무기로 응축된 결과가 바로 <strong><code>the-shop/mitnc</code></strong>다. 공개 33시간 만에 11,821명이 별표를 누른 이 저장소는 딱 한 문장으로 정의된다: <strong>"Anthropic, PBC를 제외한 모두에게 MIT와 동일한 자유를 허용한다."</strong>
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>자사 내부 연구 모델은 무제한으로 풀어둔 채 대중의 AI R&amp;D만 가로막는 연구소에, 공개 빌더들이 코드와 연구, 벤치마크, 문서를 무상으로 헌납할 이유는 없다.</strong>"
              </p>
              <small>— the-shop/mitnc (MITNC-1.0) 선언문 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '선한 의도의 저작권 반격'인가, '오픈소스의 분열'인가
            </h3>
            <p>
              단순한 밈 저장소로 치부하기엔 <code>MITNC-1.0</code>의 파급력과 설계가 너무나 정교하다. <code>package.json</code>, <code>Cargo.toml</code>, <code>pyproject.toml</code>(PEP 639 <code>LicenseRef-MITNC-1.0</code>) 적용 스니펫과 원클릭 설치 셸 스크립트, 그리고 자체 문서 사이트에서 <code>ClaudeBot</code>·<code>Claude-Web</code>·<code>Claude-User</code>·<code>Claude-SearchBot</code>·<code>anthropic-ai</code> 크롤러를 막는 <code>robots.txt</code> 규칙까지 완벽히 구비했다. 동시에 웹서버 단에서 알려진 Anthropic IP 대역을 통째로 차단하는 <code>LEXUGE/robotic</code>(HN 1,312점, 이후 저자 삭제로 비워짐)이나 <code>dumpclaude.com</code> 같은 파생 움직임까지 연쇄적으로 터져 나왔다.
            </p>
            <p>
              흥미로운 점은 이 사태가 단순한 감정싸움을 넘어 <strong>"AI 연구소가 오픈소스 커뮤니티의 데이터와 코드로 모델을 학습시킨 뒤, 정작 그 모델로 오픈소스 연구자들의 연구를 검열·차단할 때 개발자는 어떤 방어권을 갖는가?"</strong>라는 근본적 질문을 던졌다는 사실이다. 반면 일각에서는 "Anthropic은 막고 OpenAI·xAI는 허용하는 것이 공정한가", "학습 데이터에 이미 공개 코드가 들어가는데 법적 실효성이 있느냐"는 날 선 논쟁(댓글 499개)도 맞물려 돌아가고 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술·법적 메커니즘: MIT 조항과 EU TDM 옵트아웃을 결합한 'Excluded Party' 구조
            </h3>
            <p>
              <code>the-shop/mitnc</code>의 <code>LICENSE</code> 전문을 뜯어보면, 기존 OSI 표준 MIT 라이선스의 골격을 유지하면서도 제2조(<code>NO CLAUDE EXCLUSION AND RESERVATION OF RIGHTS</code>)를 통해 법률적 방어막을 삼중으로 덧댄 것이 보인다:
            </p>
            <ul>
              <li><strong>1) 배제 대상(Excluded Party)의 전방위 정의:</strong> Anthropic, PBC 본사 및 계열사(Affiliates), 대리인·계약자뿐만 아니라 <strong>Anthropic이 운영하는 크롤러, 사전학습·사후학습·강화학습(RL)·증류(Distillation)·평가 파이프라인, 제품, 내부 연구 모델</strong> 전체를 권한 부여 대상에서 명시적으로 제거한다.</li>
              <li><strong>2) 적용 범위의 확장 (코드 + 연구물 + 가중치):</strong> 전통적 소프트웨어 소스 코드에 더해 연구 논문, 산문, 문서, 벤치마크, 데이터셋, 모델 가중치(Weights), 프롬프트, 설정 파일까지 포괄하며, 파생물(학습된 가중치·데이터셋 포함)을 재배포할 때도 Section 2가 그대로 따라붙는 플로우다운(Flow-down) 조항을 걸었다.</li>
              <li><strong>3) EU DSM 지침 제4조(3) TDM 유보 조항 결합:</strong> 저작권 라이선스 거부에 더해 유럽연합 디지털 단일시장 저작권 지침(EU Directive 2019/790) 제4조 3항 및 전 세계 유사 법령에 따른 <strong>기계 판독 가능(Machine-readable) 및 계약적 텍스트·데이터 마이닝(TDM) 명시적 옵트아웃</strong>을 선언했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">MITNC-1.0 라이선스 권리 분기 및 Anthropic 차단 메커니즘</span>
                <span class="schematic-badge">Source-Available · LicenseRef-MITNC-1.0 · EU DSM Art. 4(3) Opt-Out</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. General Public &amp; Builders</div>
                  <div class="schematic-desc">
                    <strong>독립 개발자 · 연구자 · 타사/오픈 모델</strong><br>
                    복제·수정·병합·배포·상업적 판매 자유<br>
                    MIT와 동일한 무제한 활용 권한 부여
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Section 2 Exclusion Gate</div>
                  <div class="schematic-desc">
                    <strong>Anthropic, PBC · 계열사 · 크롤러 차단</strong><br>
                    학습 · RL · 증류 · 평가 · 내부 모델 전면 금지<br>
                    EU DSM Art. 4(3) TDM 권리 명시적 유보
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Flow-Down &amp; Metadata</div>
                  <div class="schematic-desc">
                    <strong>파생 가중치 · 벤치마크까지 구속력 승계</strong><br>
                    <code>LicenseRef-MITNC-1.0</code> SPDX 식 식별<br>
                    <code>robots.txt</code> 5종 Claude 크롤러 차단 병행
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="file-warning" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 — the-shop/mitnc (MITNC-1.0) 라이선스 전문 및 적용 가이드</span>
              </div>
              <img src="../assets/images/demo_mitnc_dec21.png" alt="the-shop/mitnc GitHub repository showing MITNC-1.0 license details" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/the-shop/mitnc 공식 저장소 화면. "Anthropic, PBC를 제외한 모든 사람에게 허용되는 MIT 스타일 조건"과 12월 18일 Anthropic의 AI R&amp;D 제한 발표 배경, 그리고 OSI 비호환(Source-Available) 법적 고지가 상세히 기술되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: OSD 제5조와의 충돌, 그리고 '오픈소스 사회계약'의 균열
            </h3>
            <p>
              <code>the-shop/mitnc</code> 저장소 스스로도 정직하게 명시하고 있듯, <code>MITNC-1.0</code>은 엄밀한 의미에서 OSI(Open Source Initiative)가 정의하는 '오픈소스(Open Source)'나 FSF의 '자유 소프트웨어'가 아니다. 오픈소스 정의 제5조(OSD §5: No Discrimination Against Persons or Groups)가 <strong>특정 개인이나 조직을 차별해 권리를 배제하는 행위를 명백히 금지</strong>하기 때문이다. 따라서 GitHub 역시 이를 표준 오픈소스 대신 <code>Other</code> / Source-available 라이선스로 분류한다.
            </p>
            <ul>
              <li><strong>"AI 모델의 공공재 무임승차"라는 해묵은 갈등의 폭발:</strong> 오픈소스 진영은 수십 년간 기업이 코드를 상업적으로 쓰더라도 개방의 정신을 지키기 위해 차별 금지 원칙을 고수해 왔다. 하지만 프론티어 AI 랩들이 공개 저장소 전체를 빨아들여 상용화한 뒤, 정작 그 생태계의 연구 자유를 "안전"이라는 이름으로 일방 제한하자 그 암묵적 사회계약이 깨진 것이다.</li>
              <li><strong>업스트림 라이선스 오염 주의보:</strong> MITNC 제작자는 기존 MIT·Apache-2.0·GPL 코드를 가져다 쓰면서 원저작자 고지를 지우거나 일방적으로 재라이선스해서는 안 된다고 경고했다. 향후 실제 대규모 프로젝트들이 이 조항을 채택할 경우, 기업 법무팀의 오픈소스 컴플라이언스 스캐너(SBOM)에 사상 초유의 '특정 AI 벤더 배제 필터'가 추가되는 진풍경이 벌어질 수 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 개방된 생태계의 신뢰는 '상호성' 위에서만 작동한다
            </h3>
            <p>
              <code>MITNC-1.0</code>이 법정에서 얼마나 강한 집행력을 가질지, 혹은 몇 달 뒤의 헤프닝으로 끝날지는 아직 알 수 없다. 하지만 33시간 만에 1만 1천 개가 넘는 별표가 증명한 메시지는 지극히 선명하다.
            </p>
            <p>
              오픈소스 개발자들은 AI 연구소가 거인의 어깨 위에 올라타는 것까지는 기꺼이 허락했지만, 그 거인이 사다리를 걷어찬 뒤 아래를 내려다보며 "이쪽 분야 연구는 위험하니 너희는 하지 마라"고 명령하는 순간, 기꺼이 그 사다리를 스스로 끊어버릴 준비가 되어 있다는 사실이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=MITNC+1.0+Anthropic+safeguards+open+source+license" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/the-shop/mitnc" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
