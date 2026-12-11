# -*- coding: utf-8 -*-
# Story 2: usemoss/moss

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] usemoss/moss                                      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_moss.jpg" alt="Moss Co-Located Low-Latency LLM Inference and Sub-10ms Retrieval Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 오늘 ★516 (총 ★4,560) · CALLM 벤치마크 1위 (242ms)</span>
              <span class="platform-tag">Voice &amp; Agent Infra</span>
              <span class="platform-tag">usemoss / moss</span>
            </div>

            <h2 class="article-headline">
              "벡터 DB 네트워크 왕복을 없앴더니 음성 AI 응답이 242ms로 줄었다" — 추론 엔진과 10ms 검색을 같은 머신에 합친 <code>Moss</code>
            </h2>

            <div class="article-subheadline">
              인프로세스 하이브리드 시맨틱 검색과 <code>moss/fastlane-1</code>을 동일 노드에 결합해 CALLM 31개 모델 1위·iOS/Android SDK 동시 출격
            </div>
            <p class="article-snippet">
              음성 AI 에이전트가 전화 통화에서 가장 어색한 순간은 모델이 지식을 찾는 동안 침묵하는 1초 남짓의 지연(Latency)입니다. YC가 투자한 InferEdge의 <strong><code>usemoss/moss</code></strong>는 어제(12월 11일) iOS SDK <code>v0.18.0</code>과 Android SDK <code>v0.34.0</code>을 잇달아 공개하며 오늘 GitHub Python 트렌딩에서 <strong>+516스타</strong>(총 <strong>4,560스타</strong>, 포크 <strong>1,761회</strong>)를 쓸어 담았습니다. 검색 인덱스를 앱 프로세스 내부 또는 추론 GPU와 같은 물리 머신에 붙여버린 설계로, Bluejay Labs CALLM 벤치마크 31개 모델 중 <strong>pass^5 64.5%·지연 242ms</strong>로 1위를 석권했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 음성 통화의 '마의 500ms'를 깬 동시 배치(Co-location) 역발상
            </h3>
            <p>
              기존 RAG(검색 증강 생성) 기반 음성 에이전트 아키텍처는 언제나 다단계 네트워크 홉의 늪에 빠져 있었다. 고객이 "캐나다 배송은 며칠 걸리나요?"라고 묻는 순간, 음성 서버는 임베딩 API를 호출하고, 외부 벡터 DB 클러스터에 질의해 문서를 받아온 뒤, 다시 별도의 LLM 추론 API로 프롬프트를 날린다. 매 턴마다 누적되는 수백 밀리초의 왕복 지연과 도구 호출 실패는 실시간 전화 상담에서 치명적인 정적(dead air)을 만들어냈다.
            </p>
            <p>
              <strong><code>usemoss/moss</code></strong>는 바로 이 '검색과 추론의 물리적 분리'를 정면으로 부정한다. <code>moss.dev</code> 게이트웨이는 전용 저지연 모델 <code>moss/fastlane-1</code>과 하이브리드 시맨틱 인덱스를 <strong>같은 물리 머신</strong>에 나란히 배치한다. 게다가 클라우드 추론 없이 검색만 필요한 앱을 위해서는 Python·TypeScript·Elixir·Go·Swift·WebAssembly 프로세스 내부로 인덱스를 통째로 불러와 <strong>10ms 미만</strong>에 질의하는 온디바이스 검색 런타임까지 단일 SDK로 묶어냈다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>핫 패스(hot path) 위에는 네트워크 홉이 없다. 튜닝할 클러스터도 없다.</strong> <code>moss/fastlane-1</code>은 검색 인덱스와 같은 머신 위에서 실행되며, 12월 1일 CALLM 31개 모델 비교에서 <strong>pass^5 64.5%·pass@1 78.1%·중간 TTFT 242ms</strong>로 2위 모델을 10.6%p 차이로 따돌렸다."
              </p>
              <small>— usemoss/moss 공식 아키텍처 문서 &amp; Bluejay Labs CALLM 벤치마크 리포트</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: <code>pass@1</code>의 착시를 깨고 <code>pass^5</code>와 <code>zeroDataRetention</code>을 정조준하다
            </h3>
            <p>
              프로덕션 음성·고객지원 에이전트가 무너지는 지점은 한 번 운 좋게 정답을 맞히는 <code>pass@1</code>이 아니라, <strong>다섯 번 연속 통화에서도 도구 호출·부서 전환·최종 DB 상태가 한 번도 깨지지 않는 <code>pass^5</code></strong> 일관성이다. Bluejay Labs가 의료·법률·고객지원 180개 시나리오를 시뮬레이션 전화선 위에서 결정론적 검증기로 채점한 CALLM 리더보드에서 <code>Claude Haiku 5.5</code>가 TTFT <code>1.06s</code>(<code>pass^5 53.3%</code>), Retell AI의 <code>Tell-1</code>이 <code>358ms</code>(<code>53.9%</code>)를 기록한 반면, Moss <code>fastlane-1</code>은 <strong><code>242ms</code></strong> 속도로 <code>64.5%</code>를 달성했다.
            </p>
            <p>
              여기에 어제(12월 11일) 동시 출격한 Android SDK <code>v0.34.0</code>과 iOS SDK <code>v0.18.0</code>은 모바일·엔터프라이즈 시장이 요구하던 마지막 퍼즐까지 채웠다. Playwright 사전 스크립트를 결합한 클라우드 브라우저 자동화(<code>POST /v1/tasks</code>)에 <strong><code>zeroDataRetention</code></strong> 옵션을 신설해, 작업 종료 약 1시간 후 게이트웨이에 트레이스·스크린샷·파일을 전혀 남기지 않고 콘텐츠를 자동 소각하도록 설계했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 단일 <code>indexes</code> 파라미터로 여는 3단계 Co-located 파이프라인
            </h3>
            <p>
              <code>Moss</code>는 기존 OpenAI SDK 사용자가 <code>base_url</code>과 인증 키(<code>MOSS_PROJECT_ID:MOSS_PROJECT_KEY</code>)만 바꿔 끼우면 즉시 작동하도록 설계되었다:
            </p>
            <ul>
              <li><strong>Co-located Inference Gateway (<code>/v1/responses</code>):</strong> 요청 본문에 <code>indexes=["moss-inference-demo-faq"]</code>처럼 인덱스 이름만 넘기면 게이트웨이가 모델 호출 직전 동일 머신 내에서 즉시 시맨틱+키워드 하이브리드 검색을 수행해 컨텍스트를 주입하고 응답 캐시까지 자동 적용한다.</li>
              <li><strong>In-Process Semantic Runtime (Sub-10ms):</strong> 별도 추론 없이 검색만 수행할 때는 <code>client.load_index()</code>로 인덱스를 앱 메모리/Wasm에 직접 적재해 네트워크 지연 0으로 메타데이터 필터링과 내장 임베딩(포르투갈어 특화 <code>moss-minilm-pt</code> 등)을 실행한다.</li>
              <li><strong>Voice + Browser Multi-Runtime:</strong> LiveKit·Pipecat·Vapi·ElevenLabs·Retell 레시피가 기본 탑재되며, <code>MossInference.scripts</code>로 Playwright 사전 스크립트를 저장해 에이전트가 로그인·탐색 직전 단계까지 자동 진입한 뒤 <code>responses.create</code>로 핸드오프한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Moss 초저지연 에이전트 아키텍처 (Zero-Hop Retrieval + Co-located LLM)</span>
                <span class="schematic-badge">242ms TTFT · Sub-10ms Index · Zero Data Retention</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Client &amp; Voice Edge</div>
                  <div class="schematic-desc">
                    Python · TS · Go · Elixir · <strong>iOS v0.18 / Android v0.34</strong><br>
                    LiveKit · Pipecat · Vapi · OpenAI SDK 드롭인 호환<br>
                    인프로세스 <strong>10ms 미만</strong> 로컬/Wasm 검색 병행
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Co-located Gateway</div>
                  <div class="schematic-desc">
                    <code>inference.moss.dev/v1/responses</code><br>
                    동일 물리 머신 내 <strong>시맨틱+키워드 하이브리드 검색</strong><br>
                    응답 캐시 &amp; <code>zeroDataRetention</code> 자동 파기
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Fastlane-1 &amp; Browser</div>
                  <div class="schematic-desc">
                    <strong><code>moss/fastlane-1</code></strong> (CALLM pass^5 64.5%)<br>
                    Playwright <code>scripts</code> + <code>POST /v1/tasks</code> 연동<br>
                    도구 호출·핸드오프 일관성 결정론적 검증 통과
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="activity" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 및 초저지연 음성·검색 인프라 화면 — Moss (moss.dev)</span>
              </div>
              <img src="../assets/images/demo_moss.png" alt="Moss Official Platform and Low-Latency Inference Showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ usemoss/moss 공식 포털(moss.dev) 실화면. 동일 노드 동시 배치 검색과 fastlane-1 저지연 추론, 그리고 Python/TS/iOS/Android 멀티 SDK 아키텍처를 통합 제공한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: <code>BSD-2-Clause</code>와 <code>PolyForm Shield 1.0</code>의 교묘한 이원화
            </h3>
            <p>
              <code>usemoss/moss</code>의 저장소를 깊이 들여다보면 현대 오픈소스 AI 인프라 스타트업(InferEdge Inc., YC 지원)이 채택한 전형적인 <strong>오픈코어 방어선</strong>이 선명하게 드러난다:
            </p>
            <ul>
              <li><strong>SDK 소스와 바이너리의 라이선스 이중 분할:</strong> 저장소 루트의 예제와 Go SDK 등은 개방적인 <strong>BSD 2-Clause</strong> 라이선스를 유지하지만, 실제 코어 엔진이 담긴 <code>sdks/</code>(Python·JS·Elixir·Swift)와 릴리스 바이너리(<code>Moss.xcframework.zip</code>, <code>libmoss</code> C 아카이브, Android AAR)에는 경쟁 상용 호스팅 서비스로의 무단 재활용을 금지하는 <strong>PolyForm Shield License 1.0.0</strong>을 적용했다. 게이트웨이와 <code>fastlane-1</code> 모델 가중치는 클라우드 호스팅 API로 남긴 전형적인 "클라이언트 개방·런타임 보호·게이트웨이 과금" 해자다.</li>
              <li><strong>호환성으로 갈아타기 비용 제로화:</strong> 기존 OpenAI 클라이언트 코드에서 단 두 줄(<code>base_url</code>과 키)만 바꾸면 즉시 마이그레이션할 수 있게 설계해, Retell·ElevenLabs·Pinecone으로 파편화돼 있던 음성 AI 스택 예산을 단일 청구서로 흡수하려 한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 검색과 추론을 떼어놓던 시대가 저물고 있다
            </h3>
            <p>
              지난 3년간 AI 엔지니어링의 상식은 "벡터 DB는 벡터 DB 회사에, 추론은 GPU 클라우드에, 오케스트레이션은 앱 서버에" 쪼개 놓는 것이었다. 하지만 242ms 안에 사람이 눈치채지 못할 속도로 답해야 하는 실시간 음성·브라우저 에이전트 앞에서는 그 네트워크 경계 자체가 병목이 된다.
            </p>
            <p>
              <strong><code>usemoss/moss</code></strong>는 검색 인덱스를 GPU 옆, 심지어 스마트폰 앱 메모리 안으로 직접 밀어 넣으며 차세대 에이전트 인프라의 승부처가 <strong>모델 크기가 아니라 '물리적 홉 제거'</strong>에 있음을 증명했다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=usemoss+moss+inference+voice+ai+latency" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://moss.dev/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (moss.dev)
              </a>
              <a href="https://github.com/usemoss/moss" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
