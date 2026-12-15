# -*- coding: utf-8 -*-
# Story 5: beenuar/AiSOC (Open-Source Self-Hostable AI Security Operations Center)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] beenuar/AiSOC                                     -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_aisoc.jpg" alt="AiSOC Self-Hosted AI Security Operations Center Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-check" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 오늘 ★175 (총 ★9,002 · 포크 996) · AGPL-3.0 · v24.4.0</span>
              <span class="platform-tag">AI SecOps · MCP</span>
              <span class="platform-tag">beenuar / AiSOC</span>
            </div>

            <h2>API 키도, 블랙박스 자동 차단도 없다 : 모든 에이전트 추론을 감사 원장에 기록하는 AI 보안관제 <code>AiSOC</code></h2>

            <div class="article-subheadline">
              7,409개 탐지 룰(3,027개 실행 규칙)·MITRE ATT&amp;CK 자동 조사·과거 로그 위협 인텔 재스캔·인간 승인형 대응·Claude/Cursor용 MCP 서버까지 담은 셀프호스팅 보안 관제 센터
            </div>
            <p class="article-snippet">
              보안 관제 센터(SOC)에 AI를 도입할 때 가장 무서운 것은 "AI가 왜 그런 판단을 내렸는지 모른 채 방화벽 차단 버튼을 눌러버리는 블랙박스 사고"입니다. 오늘 <strong>+175스타</strong>를 더하며 누적 <strong>9,002스타</strong>에 올라선 AGPL-3.0 오픈소스 <strong><code>beenuar/AiSOC</code></strong>(<code>v24.4.0</code>)는 정반대의 철학으로 승부합니다. 외부 API 키 없이 번들 로컬 모델(~2GB)과 Docker Compose만으로 구동되며, <strong>7,409개 룰 라이브러리</strong>로 경보를 융합한 뒤 AI 에이전트의 모든 프롬프트·도구 호출을 <strong>재현 가능한 결정 원장(Decision Ledger)</strong>에 박제하고 최종 대응은 반드시 인간 승인을 거칩니다.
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
              <i data-lucide="flame"></i> 1. 리드: 하루 만 건씩 쏟아지는 경보 홍수 속에서, 보안팀은 '블랙박스 AI'도 믿을 수 없다
            </h3>
            <p>
              현대 기업의 보안 관제 센터(SOC)는 양극단의 고통에 시달린다. 한쪽에서는 SentinelOne, 클라우드 방화벽, EDR, ID 공급자에서 하루 수만 건의 텔레메트리가 쏟아져 분석가들이 경보 피로(Alert Fatigue)로 쓰러져가고, 다른 한쪽에서는 상용 AI SecOps 벤더들이 "클라우드로 민감한 사내 보안 로그를 전부 보내면 우리가 알아서 AI로 막아주겠다"며 천문학적인 연간 라이선스를 요구한다.
            </p>
            <p>
              <strong><code>beenuar/AiSOC</code></strong>는 그 두 가지 족쇄를 동시에 끊어낸다. 오늘까지도 SentinelOne 중첩 위협 테크닉 리프팅(#2356), Orca 커넥터 보강(#2355) 같은 실전 커넥터 패치가 시간 단위로 쏟아지고 있는 이 프로젝트는, 보안 로그 한 줄도 사외로 내보내지 않고 Docker(8GB RAM)나 <code>pip install aisoc-sandbox</code>만으로 즉시 돌아가는 <strong>완전 자립형 오픈소스 SOC 플랫폼</strong>이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>에이전트의 모든 프롬프트와 도구 호출은 기록되며, 새로운 위협 인텔리전스가 들어오면 이미 수집한 과거 이력을 자동으로 다시 훑는다.</strong> 그리고 어떤 조치도 <strong>인간의 승인 없이는 벤더 장비에 닿지 않는다.</strong>"
              </p>
              <small>— AiSOC 아키텍처 및 감사 원칙 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "무엇이 진짜 작동하는가"까지 문서로 공개하는 극단적 투명성
            </h3>
            <p>
              AI 보안 프로젝트 중 상당수는 화려한 대시보드 목업(Mockup)만 띄워놓고 실제 엔진은 빈 껍데기인 경우가 허다하다. <code>AiSOC</code>가 9,000개가 넘는 스타와 OpenSSF Scorecard, CodeQL, 28페이지 기술 백서까지 갖추며 보안 엔지니어들의 신뢰를 얻은 이유는 <strong>극단적인 솔직함과 감사 가능성</strong> 덕분이다.
            </p>
            <p>
              저장소 안에 아예 <code>REPOSITORY_REALITY.md</code>("무엇이 실제로 작동하는가") 문서를 별도로 유지하고, 90초짜리 실제 풀 스택 투어 영상도 시딩 데이터 없이 실제 CISA KEV(알려진 악용 취약점) 카탈로그가 부팅 직후 API 키 없이 자동 적재되는 장면을 그대로 촬영해 공개했다. 무엇보다 에이전트가 경보를 오탐(False Positive)으로 닫거나 위험으로 판정할 때, 추론 근거(Rationale)·신뢰도·실행한 쿼리가 <strong>불변 원장(Replayable Decision Ledger)</strong>에 남아 추후 감사와 재실행이 가능하다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 7,409개 룰 융합 + Neo4j 공격 그래프 + 로컬 모델 트리아지
            </h3>
            <p>
              <code>AiSOC</code>는 거대 클라우드 LLM에 원시 로그를 통째로 던지는 무모한 방식 대신, 결정론적 보안 엔지니어링과 로컬 에이전트 추론을 정밀하게 결합했다:
            </p>
            <ul>
              <li><strong>정규화 &amp; 7,409개 룰 기반 경보 융합(Alert Fusion):</strong> 이기종 보안 장비에서 들어온 텔레메트리를 공통 엔벨로프로 정규화한 뒤, 7,409개 룰 라이브러리(3,027개 즉시 실행 규칙)를 돌려 개별 경보를 '엔티티(호스트·계정·IP) 단위 인시던트'로 압축한다.</li>
              <li><strong>번들 로컬 LLM 조사 레일 &amp; Neo4j 공격 그래프:</strong> <code>make up</code> 시 최초 1회 ~2GB 로컬 모델을 내려받아 API 키 없이도 MITRE ATT&amp;CK 전술·기법 매핑과 자동 트리아지 판정문을 생성하며, Neo4j 풀 프로파일에서는 엔티티 간 횡적 이동(Lateral Movement)을 공격 그래프로 시각화한다.</li>
              <li><strong>MCP 서버 연동 &amp; 과거 이력 재스캔(Retro-Sweep):</strong> 신규 CISA KEV나 위협 인텔리전스가 들어오면 이미 쌓아둔 과거 로그를 자동으로 다시 훑어 숨어 있던 침해 흔적을 건져 올린다. 또한 Claude·Cursor·Continue용 MCP 서버를 내장해 분석가가 평소 쓰던 AI IDE에서도 인시던트를 직접 질의할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">AiSOC v24.4.0 셀프호스팅 보안 관제 및 감사 원장 파이프라인</span>
                <span class="schematic-badge">7,409 Rules · Local LLM (~2GB) · Neo4j · Decision Ledger · AGPL-3.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Ingest &amp; Rule Fusion</div>
                  <div class="schematic-desc">
                    <strong>SentinelOne · Orca · CISA KEV</strong><br>
                    텔레메트리 정규화 &amp; ATT&amp;CK 태깅<br>
                    3,027개 실행 규칙으로 엔티티별 압축
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Auditable AI Investigation</div>
                  <div class="schematic-desc">
                    <strong>무키(No-API-Key) 로컬 추론</strong><br>
                    프롬프트·도구 호출 전수 원장 기록<br>
                    신규 TI 기반 과거 로그 재스캔(Retro-Sweep)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Human Gate &amp; MCP Workbench</div>
                  <div class="schematic-desc">
                    <strong>대응안 제안 &amp; 인간 최종 승인</strong><br>
                    Neo4j 공격 그래프 &amp; 16종 볼트 시크릿<br>
                    Claude · Cursor · Continue MCP 연결
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="radar" class="showcase-icon"></i>
                <span class="showcase-title">공식 보안 관제 플랫폼 — beenuar/AiSOC (beenuar.github.io/AiSOC)</span>
              </div>
              <img src="../assets/images/demo_aisoc.png" alt="AiSOC Official Security Operations Center Documentation and Workbench" class="showcase-img">
              <p class="showcase-caption">
                ▲ AiSOC 공식 웹 문서 및 아키텍처 포털(beenuar.github.io/AiSOC) 화면. 로컬 Docker 스택 및 pip 오프라인 샌드박스를 통해 경보 융합·CISA KEV 위협 인텔·AI 조사 레일·인간 승인 워크플로우를 구축하는 전체 구조를 안내한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: AGPL-3.0이 지키는 보안 데이터 주권
            </h3>
            <p>
              수억 원대 연간 구독료를 받는 상용 SIEM·SOAR·AI SOC 벤더들의 가장 강력한 무기는 '룰셋 유지보수'와 '위협 인텔리전스 연동'이었다. <code>AiSOC</code>가 7,409개 룰과 CISA KEV·SentinelOne·Orca 커넥터, 그리고 16종 암호화 볼트 시크릿 자동 생성 스크립트까지 전부 <code>AGPL-3.0</code>으로 공개한 것은 중소·중견 보안팀에게 게임 체인저다.
            </p>
            <ul>
              <li><strong>AGPL-3.0 라이선스의 방패:</strong> <code>AGPL-3.0</code>을 택함으로써 거대 클라우드 기업이 코드만 가져다 자사 폐쇄형 SaaS로 포장해 팔아먹는 무임승차를 원천 차단하는 한편, 자체 인프라에 직접 구축해 쓰는 기업 보안팀은 무료로 완전한 통제권과 감사 가능성을 확보한다.</li>
              <li><strong>규제 감사(SOC 2 / ISO 27001 / 침해사고 조사) 대응력:</strong> 사고 발생 후 "AI 에이전트가 알아서 처리했다"는 말은 법정이나 감사에서 통하지 않는다. 모든 프롬프트와 도구 실행을 원장에 남기고 인간 승인 서명을 강제하는 구조는 향후 AI 보안 규제의 표준 레퍼런스가 될 조건을 갖췄다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 보안 AI의 기준은 '얼마나 똑똑한가'가 아니라 '어디까지 증명할 수 있는가'다
            </h3>
            <p>
              화려한 추론 능력보다 중요한 것은 "왜 이 경보를 무시했는지 6개월 뒤에도 똑같이 재현할 수 있는가", 그리고 "우리 회사의 침해 로그가 외부 클라우드 학습 서버로 새어 나가지 않는가"라는 지극히 보수적인 질문이다.
            </p>
            <p>
              오늘 9천 스타를 돌파한 <strong><code>beenuar/AiSOC</code></strong>는 AI가 보안 분석가를 대체하는 것이 아니라, 분석가의 판단 근거를 100% 감사 가능한 기록으로 남기며 야근을 끝내주는 가장 정직한 오픈소스 동반자가 어떻게 생겼는지 정확히 보여주고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=AiSOC+open+source+AI+Security+Operations+Center" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://beenuar.github.io/AiSOC/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 문서 사이트 (AiSOC)
              </a>
              <a href="https://github.com/beenuar/AiSOC" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
