# -*- coding: utf-8 -*-
# Story 4: naklecha/caramel-2 (EARLY ROCKET - 1.1B Offline Human-like Voice Model on Apple Silicon)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] naklecha/caramel-2                                -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_caramel_2.jpg" alt="Caramel-2 Offline Apple Silicon Human-Sounding Voice Model Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="mic" style="width:12px;height:12px;fill:#fff;"></i> EARLY ROCKET</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 공개 21시간 만에 ★422 (19.9★/h) · 1.1B · Apache-2.0</span>
              <span class="platform-tag">Local Voice AI</span>
              <span class="platform-tag">naklecha / caramel-2</span>
            </div>

            <h2>맥북 한 대로 0.2초 만에 숨 쉬고 웃으며 말하는 1.1B 인간형 음성 모델 : <code>Caramel-2</code></h2>

            <div class="article-subheadline">
              인터넷 연결 0% · MLX 기반 48kHz 오프라인 생성 · "um," 머뭇거림·말더듬·웃음소리·6가지 감정 톤까지 무료 상업용 Apache-2.0 개방
            </div>
            <p class="article-snippet">
              ElevenLabs 같은 유료 클라우드 TTS API의 종량제 과금과 매끈하지만 영혼 없는 '아나운서 톤'을 깨는 충격적인 오픈소스 음성 모델이 등장했습니다. 공개 불과 <strong>21시간 만에 422스타</strong>(포크 32)를 돌파한 <strong><code>naklecha/caramel-2</code></strong>는 단 <strong>1.1B 파라미터(약 2.4GB 가중치)</strong>로 맥북 Apple Silicon 위에서 완전 오프라인으로 작동하는 48kHz TTS 모델입니다. <code>"um,"</code>이나 <code>"I... I think so"</code>를 적으면 실제 사람처럼 망설이고, 문맥에 따라 자연스럽게 웃음과 숨소리를 섞으며, Python 스트리밍 기준 M3 Pro에서 <strong>0.2초 만에 첫 소리</strong>를 냅니다.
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
              <i data-lucide="flame"></i> 1. 리드: "완벽하게 또박또박 읽는 AI 목소리는 왜 가짜처럼 들리는가?"
            </h3>
            <p>
              기존 음성 합성(TTS) 기술의 목표는 언제나 '아나운서처럼 틀리지 않고 깔끔하게 문장을 읽는 것'이었다. 하지만 실제 사람이 친구와 통화하거나 팟캐스트에서 대화할 때는 그렇게 말하지 않는다. 중간에 "음..." 하고 뜸을 들이고, 생각에 잠겨 말을 살짝 더듬고, 문장 사이 0.5초의 정적 뒤에 픽 하고 웃음을 터뜨리며 숨을 고른다. 비싼 클라우드 TTS 서비스들이 <code>[laugh]</code> 같은 인위적 감정 태그를 끼워 넣어도 여전히 어색한 '연기 톤'을 벗어나지 못했던 이유다.
            </p>
            <p>
              오늘 GitHub 극초기 레이더를 강타하며 21시간 만에 <strong>422스타</strong>를 모은 <strong><code>naklecha/caramel-2</code></strong>는 정반대의 철학에서 출발했다. 태그 없이 텍스트의 문맥과 <code>"I... I think so"</code> 같은 구어체 표기만 보고도 모델이 스스로 웃음과 호흡을 결정해 <strong>48kHz 고음질 WAV</strong>로 뱉어낸다. 게다가 이 모든 과정이 GPU 서버 클러스터가 아니라 일반 맥북(Apple Silicon, 메모리 최대 5.3GB 사용) 안에서 인터넷 선을 뽑은 채 돌아간다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>웃음과 숨소리를 억지로 지정하는 태그는 없다.</strong> 문장이 그것을 요구할 때 모델이 스스로 꺼내 놓는다. 당신이 해야 할 일은 실제 사람이 말하는 것처럼 글자를 적는 것뿐이다."
              </p>
              <small>— naklecha/caramel-2 공식 아키텍처 가이드 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 90개 지문·2만 단어 실측과 '에이전트 셀프 세팅' 문화
            </h3>
            <p>
              <code>Caramel-2</code>가 단순한 데모용 토이 프로젝트와 궤를 달리하는 지점은 <strong>투명한 자체 정량 평가와 솔직한 한계 공개</strong>에 있다. 제작자는 남녀 두 화자(<code>caramel-2-female</code>, <code>caramel-2-male</code>)로 총 90개 지문(약 2만 단어)을 재시도 없이 첫 생성본만으로 ASR 역인식 테스트와 UTMOS 자연스러움 평가를 돌렸다. 결과는 <strong>평균 단어 오류율(WER) 3.60%</strong>(일상 통화 1.6%, 대본 통화 1.5%·UTMOS 4.08), <strong>평균 UTMOS 3.74/5.0</strong>, 분당 206단어 속도다.
            </p>
            <p>
              반면 긴 답변(오류율 8.5%, 전체 오류의 59% 차지)과 숫자·알파벳 나열(10.2% 오류), 영어 전용 지원이라는 약점까지 숨기지 않고 명시했다. 흥미로운 풍경도 눈에 띈다. README 상단에는 사람이 직접 `pip install`을 따라 치는 대신 <strong>Claude Code·Codex·Cursor에 통째로 붙여 넣는 설치 프롬프트</strong>가 먼저 자리 잡고 있다. 사용자가 만들고 싶은 오디오 아이디어를 말하면 에이전트가 맥북 사양을 검사해 MLX 환경을 깔고 두 목소리의 대화 녹음본을 ffmpeg로 합쳐 들려주며, 리눅스/NVIDIA GPU 사용자에게는 <code>mlx[cuda]</code>나 PyTorch 포팅까지 제안한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 1.1B MLX 추론 · Best-of-4 자동 선별 · 0.2초 스트리밍
            </h3>
            <p>
              작은 1.1B 파라미터 모델로 이토록 생생한 인간 음성을 뽑아내는 <code>Caramel-2</code>의 파이프라인은 정교한 추론 엔지니어링에 기반한다:
            </p>
            <ul>
              <li><strong>1) 6대 감정 톤 &amp; 비언어적 힌트 제어:</strong> <code>normal</code>, <code>thinking</code>, <code>happy</code>, <code>excited</code>, <code>serious</code>, <code>shout</code> 등 6가지 톤을 선택하고 텍스트 중간에 <code>&lt;p:200&gt;</code>, <code>&lt;p:500&gt;</code>, <code>&lt;p:900&gt;</code> 같은 휴지(Pause) 힌트를 섞어 호흡을 조율한다.</li>
              <li><strong>2) <code>Best-of-4</code> 다중 시드 선별 vs <code>0.2초</code> 실시간 스트리밍:</strong> 기본 모드(<code>caramel.py</code>)는 같은 문장을 4번(4 takes) 생성해 가장 깨끗한 테이크를 자동 선택한다(M3 Pro 기준 14단어 7.7초). 반면 <code>--best-of 1</code>(3.5초)이나 Python <code>CaramelEngine.stream()</code>을 쓰면 <strong>첫 오디오 청크가 0.2초 만에 튀어나오며 재생 속도의 약 2배 속도로 실시간 스트리밍</strong>된다.</li>
              <li><strong>3) <code>safetensors</code> + 로컬 Gradio/웹 스튜디오:</strong> Hugging Face에 공개된 2.4GB 가중치(<code>model.safetensors</code>, <code>vocoder.safetensors</code>, <code>voices.safetensors</code>)를 내려받으면 <code>web.py</code>(127.0.0.1:7860) 로컬 웹 UI와 Python SDK를 즉시 구동할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">naklecha/caramel-2 1.1B Apple Silicon 오프라인 음성 합성 파이프라인</span>
                <span class="schematic-badge">MLX · 2.4GB Weights · 0.2s First-Audio · 48kHz WAV · Apache-2.0</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Conversational Prompting</div>
                  <div class="schematic-desc">
                    <strong>6가지 톤 + 구어체 머뭇거림</strong><br>
                    <code>"um,"</code> · <code>"I... I think"</code> 자연 호흡<br>
                    <code>&lt;p:200/500/900&gt;</code> 휴지 힌트
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. 1.1B MLX Acoustic Engine</div>
                  <div class="schematic-desc">
                    <strong>Apple Silicon 온디바이스 추론</strong><br>
                    기본 4-Take 자동 선별 (WER 3.60%)<br>
                    <code>stream()</code> 0.2초 첫 소리 · 5.3GB RAM
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. 48kHz Dual-Voice Output</div>
                  <div class="schematic-desc">
                    <strong><code>caramel-2-female</code> / <code>male</code></strong><br>
                    48kHz 무손실 WAV &amp; 실시간 청크<br>
                    로컬 웹 UI(<code>:7860</code>) &amp; 상업용 Apache-2.0
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="volume-2" class="showcase-icon"></i>
                <span class="showcase-title">공식 오디오 샘플 쇼케이스 — Caramel-2 (cloudy.so/caramel)</span>
              </div>
              <img src="../assets/images/demo_caramel_2.png" alt="Caramel-2 Official Audio Clips Showcase Page" class="showcase-img">
              <p class="showcase-caption">
                ▲ Caramel-2 공식 쇼케이스 페이지(cloudy.so/caramel) 및 16종 실전 음성 샘플. 통화 대화, 망설임, 웃음, 외침 등 다양한 감정 톤의 48kHz 오프라인 생성 음성을 브라우저에서 즉시 비교 청취할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: ElevenLabs의 문자당 과금 해자 vs 로컬 Apache-2.0의 파상공세
            </h3>
            <p>
              수억 달러 기업가치를 자랑하는 상용 음성 AI 플랫폼들의 핵심 해자는 "로컬에서는 도저히 자연스러운 대화형 목소리를 실시간으로 못 돌린다"는 기술 격차였다. 게임 개발사, AI 음성 비서 스타트업, 오디오북 제작자들은 1,000자당 요금을 내며 클라우드 레이턴시와 API 검열, 그리고 목소리 데이터 외부 전송 리스크를 감수해야 했다.
            </p>
            <ul>
              <li><strong>완전한 상업적 자유(Apache-2.0):</strong> <code>Caramel-2</code>는 비상업적 연구용 라이선스(NC)나 AGPL 족쇄를 달지 않았다. Apache-2.0으로 가중치와 코드 모두 개방되어 있어 인디 게임 NPC 대화, 오프라인 음성 에이전트, 기업 사내 전화 봇에 무료로 내장해 판매할 수 있다.</li>
              <li><strong>"AI로 만든 AI 모델"의 생태계 전환:</strong> <code>Caramel-2</code>가 코딩 에이전트 플랫폼 Cloudy 위에서 구축되고, 설치조차 코딩 에이전트 프롬프트로 배포되는 모습은 앞으로 오픈소스 AI 모델의 개발과 유통 방식 자체가 어떻게 바뀔지 보여주는 선명한 이정표다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 내 노트북 안의 에이전트가 '사람처럼 숨 쉬는 목소리'까지 얻었다
            </h3>
            <p>
              불과 며칠 전 오픈소스 진영이 화면을 보고 마우스를 움직이는 눈과 손을 되찾았다면, 오늘 <code>Caramel-2</code>는 로컬 하드웨어에 <strong>진짜 사람처럼 망설이고 웃을 줄 아는 성대</strong>를 달아주었다.
            </p>
            <p>
              0.2초의 지연 시간과 0원의 API 비용, 그리고 문장 속에 자연스럽게 배어 나오는 숨소리. 클라우드 음성 API에 매달 청구서를 내던 시대의 막이 또 한 겹 조용히 걷히고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Caramel-2+voice+model+Apple+Silicon+TTS" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://cloudy.so/caramel" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="headphones"></i> 오디오 데모 듣기 (cloudy.so/caramel)
              </a>
              <a href="https://github.com/naklecha/caramel-2" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
