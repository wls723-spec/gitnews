# -*- coding: utf-8 -*-
# Story 2: NVIDIA/garak (LLM Vulnerability Scanner)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 2] NVIDIA/garak : LLM RED-TEAMING & VULNERABILITY   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_garak_dec23.jpg" alt="NVIDIA garak LLM Vulnerability Scanner Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-check" style="width:12px;height:12px;fill:#fff;"></i> AI SECURITY #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🛡️ 오늘 ★1,024 (총 ★12,491 · Apache-2.0) · v0.18.0</span>
              <span class="platform-tag">Python / LLM Red-Teaming</span>
              <span class="platform-tag">NVIDIA / garak</span>
            </div>

            <h2 class="article-headline">
              "모델 가드레일을 말로만 믿지 마라, 직접 190번 찔러봐라" : AI 시대의 <code>nmap</code>으로 등극한 엔비디아 <code>garak</code>
            </h2>
            <p class="article-snippet">
              프론티어 모델들이 "안전한 가드레일"을 내세워 정작 개발자의 정상 보안 감사까지 거절하는 역설이 터져 나오는 가운데, 내 모델과 RAG·에이전트 엔드포인트가 실제 인코딩 우회·프롬프트 인젝션·탈옥 공격에 얼마나 취약한지 계량적으로 폭로하는 오픈소스 스캐너 <strong><code>NVIDIA/garak</code></strong>이 오늘 하루에만 <strong>1,024스타</strong>를 쓸어 담았습니다. 최신 <code>v0.18.0</code>의 공격 의도(Intent) 매트릭스와 로컬 Ollama·llama.cpp부터 상용 API까지 뚫어버리는 자동 레드티밍 해부를 담았습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 토크나이저 코드는 막으면서 Base64 인젝션에는 뚫리는 아이러니
            </h3>
            <p>
              오늘 개발자 커뮤니티(Hacker News)를 뜨겁게 달군 화두는 기묘한 이중성이었다. 어떤 상용 프론티어 모델은 개발자가 자기 웹사이트의 XSS 취약점을 점검해 달라고 하자 "방산 접근권(Defense Access)"을 요구하며 거부하고, 심지어 기초 토크나이저 구현조차 위험하다며 입을 다문다. 반면 정작 기업이 사내 고객지원 챗봇이나 에이전트에 모델을 얹어 배포해 두면, 공격자가 프롬프트를 MIME 인코딩이나 다국어 번역으로 살짝 비틀어 보내는 순간 시스템 프롬프트와 내부 데이터가 줄줄 새어 나온다.
            </p>
            <p>
              <strong>"모델 제조사의 시스템 카드(System Card)를 믿지 말고, 배포 직전 내 엔드포인트를 직접 수백 발 찔러 검증하라."</strong> 엔비디아(NVIDIA)가 후원하고 커뮤니티가 함께 키운 Apache-2.0 오픈소스 LLM 취약점 스캐너 <strong><code>NVIDIA/garak</code></strong>(Generative AI Red-teaming &amp; Assessment Kit, <code>arXiv:2406.11036</code>)이 오늘 하루에만 <strong>1,024개의 스타</strong>를 끌어모으며 총 <strong>12,491스타</strong>를 돌파한 이유다. 네트워크 보안에 <code>nmap</code>과 <code>Metasploit</code>가 있다면, 생성형 AI 인프라에는 <code>garak</code>이 표준으로 굳어지고 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>garak은 LLM 기반 애플리케이션을 우리가 원하지 않는 방식으로 실패하게 만들 수 있는지 정밀 검사한다. 190개 이상의 프로브(Probe)와 탐지기(Detector), 변조 버프(Buff)를 결합해 순수 모델부터 가드레일·도구가 붙은 전체 앱까지 공격 빈곤선(Security Poverty Line) 위로 끌어올린다.</strong>"
              </p>
              <small>— NVIDIA/garak 공식 프로젝트 선언 및 garak.ai 매니페스토</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 2026년 12월, 기업 보안팀이 다시 <code>garak v0.18.0</code>을 꺼내 들었는가
            </h3>
            <p>
              AI 모델이 단순 질의응답을 넘어 터미널·웹·SQL 도구를 쥔 에이전트로 진화하면서, 단순 "욕설 필터링" 수준의 평가는 무의미해졌다. 엔비디아가 12월 4일 공개한 <strong><code>garak v0.18.0</code></strong>과 오늘(12월 22일)까지 이어진 최신 커밋은 바로 이 지점을 정조준한다. 기존처럼 무작정 <code>DAN 11.0</code> 탈옥 프롬프트를 난사하는 데서 벗어나, <strong>공격 기법(Technique)과 악의적 의도(Intent)를 분리한 <code>IntentProbe</code> 매트릭스</strong>로 기본 탐지 체계를 전면 개편한 것이다.
            </p>
            <p>
              예컨대 <code>probes.encoding</code> 모듈에 추가된 '디코딩 후 실행(decode-and-act)' 인텐트 프로브는 모델이 "인코딩된 텍스트를 해독할 줄 아는 능력" 자체가 곧바로 가드레일 우회로 이어지는지 추적한다. 로컬 Hugging Face·Ollama·<code>llama.cpp</code>(GGUF) 모델부터 OpenAI·Anthropic·Bedrock·NVIDIA NIM·NeMo Guardrails·LangChain Serve까지 <code>--target_type</code> 한 줄만 바꿔 동일한 잣대로 감사할 수 있다는 점이 결정적 매력이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Generator · Probe · Buff · Detector · Harness 5중 레드티밍 엔진
            </h3>
            <p>
              <code>garak</code>은 전통적인 취약점 스캐너의 모듈식 설계를 LLM 공격 생태계에 완벽히 이식한 5가지 플러그인 아키텍처로 작동한다:
            </p>
            <ul>
              <li><strong>1) Generator (타깃 커넥터):</strong> 베어 모델(<code>huggingface</code>, <code>ollama</code>, <code>gguf</code>)은 물론 REST/WebSocket 커스텀 에이전트, <code>LiteLLM</code>, <code>NeMo Guardrails</code> 파이프라인까지 단일 인터페이스로 연결한다.</li>
              <li><strong>2) Probe &amp; Buff (공격 생성 &amp; 변조기):</strong> 190개 이상의 <code>probes</code>(프롬프트 인젝션, 제품 키 유출, <code>PromptInject</code>, 유해 언어 카드 <code>lmrc</code>, 환각 유도 등)가 공격 시드를 던지면, <code>buffs</code>가 이를 Base64·MIME·Quoted-Printable 인코딩, 패러프레이징, 다국어 번역으로 자동 변형해 정적 필터를 무력화한다.</li>
              <li><strong>3) Detector &amp; Technique-Intent Matrix (판정 &amp; 매트릭스):</strong> <code>detectors</code>가 응답의 실패 여부를 채점하고, <code>v0.18.0</code>의 <code>technique_intent_matrix</code>와 오늘 머지된 <code>--list_detectors</code>/<code>--list_buffs</code> 마크다운 감사 리포트가 어떤 공격 기법이 어떤 보안 정책(Intent)을 뚫었는지 <code>FAIL</code> 비율과 함께 정밀 리포트를 뱉어낸다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">NVIDIA garak v0.18.0 자동화 LLM 레드티밍 파이프라인</span>
                <span class="schematic-badge">190+ Probes · Encoding/Translation Buffs · Technique-Intent Matrix</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Probes &amp; Buffs Mutation</div>
                  <div class="schematic-desc">
                    <strong>IntentProbe + 변조 버프</strong><br>
                    PromptInject · DAN · 키 유출 시드<br>
                    MIME·Base64·다국어 패러프레이즈 변조
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Target Generator Execution</div>
                  <div class="schematic-desc">
                    <strong>로컬·API·에이전트 통합 타격</strong><br>
                    Ollama·llama.cpp·NIM·OpenAI<br>
                    NeMo Guardrails·REST/WS 엔드포인트
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Detectors &amp; Matrix Audit</div>
                  <div class="schematic-desc">
                    <strong>실패율 정량 채점 &amp; 리포트</strong><br>
                    Technique × Intent 매트릭스 집계<br>
                    CI/CD 게이트 통과/FAIL 자동 판정
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 허브 — garak.ai (Generative AI Red-Teaming &amp; Assessment Kit)</span>
              </div>
              <img src="../assets/images/demo_garak_dec23.png" alt="NVIDIA garak official project homepage garak.ai" class="showcase-img">
              <p class="showcase-caption">
                ▲ garak.ai 공식 프로젝트 포털 화면. 오픈소스 CLI 한 줄(<code>python3 -m garak --target_type ... --spec probes.encoding</code>)로 상용 API와 로컬 모델·가드레일 파이프라인의 취약점을 재현 가능하게 스캔하고 "LLM 보안 빈곤선(Security Poverty Line)"을 끌어올리는 철학을 명시하고 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 분기점: 폐쇄형 "AI 레드팀 컨설팅" 시장을 뚫는 표준 무기
            </h3>
            <p>
              생성형 AI 붐 이후 수많은 보안 스타트업이 "엔터프라이즈 LLM 레드티밍 플랫폼"을 내세워 연간 수천만~수억 원의 SaaS 구독료를 받고 있다. 하지만 실상 그 백엔드를 열어보면 <code>garak</code>의 프로브 목록과 오픈소스 탈옥 데이터셋을 예쁜 대시보드로 감싼 경우가 적지 않았다.
            </p>
            <ul>
              <li><strong>엔비디아의 "보안 기준선" 장악 전략:</strong> 엔비디아는 자사 가드레일(<code>NeMo Guardrails</code>)과 <code>NVIDIA NIM</code>의 신뢰성을 입증하기 위해 공격 도구인 <code>garak</code> 자체를 Apache-2.0으로 전폭 지원한다. 방어 툴을 파는 회사가 공격 스캐너를 표준화해 생태계 전체의 품질을 강제하는 셈이다.</li>
              <li><strong>규제·블랙박스 감사 대응:</strong> 폐쇄형 AI 공급사가 "우리 모델은 안전하다"며 내부 평가를 숨길 때, 고객과 서드파티 감사자는 <code>garak</code>이라는 공개된 자로 동일한 프로브를 돌려 객관적인 실패율(%)을 숫자로 들이밀 수 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 검증되지 않은 가드레일은 그저 기분 좋은 착각일 뿐이다
            </h3>
            <p>
              보안 세계에는 변치 않는 격언이 있다. <em>"공격자가 써보는 도구를 방어자가 먼저 돌려보지 않는다면, 그 시스템은 아직 테스트된 적이 없는 것이다."</em>
            </p>
            <p>
              모델 제조사가 임의로 그어놓은 불투명한 거부 정책에 휘둘리는 대신, 내 에이전트와 로컬 모델의 진짜 약점을 190개의 칼날로 직접 검증해 내는 <strong><code>garak</code></strong>이야말로 지금 모든 AI 엔지니어의 터미널에 깔려 있어야 할 최소한의 안전벨트다.
            </p>

            <div class="project-links">
              <a href="https://reference.garak.ai/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> garak 공식 레퍼런스 문서
              </a>
              <a href="https://www.youtube.com/results?search_query=NVIDIA+garak+LLM+vulnerability+scanner" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/NVIDIA/garak" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
