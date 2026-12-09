# -*- coding: utf-8 -*-
# Story 5: jamiepine/voicebox

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] jamiepine/voicebox                                -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_voicebox.jpg" alt="Voicebox Local Open Source AI Voice Studio Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="mic" style="width:12px;height:12px;"></i> LOCAL VOICE I/O</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub Python 트렌딩 · 오늘 ★277 (총 ★62,375) · v0.7.2</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">jamiepine / voicebox</span>
            </div>

            <h2 class="article-headline">
              "ElevenLabs와 WisprFlow를 내 PC 한 곳에 가뒀다" — 9대 TTS 엔진·음성 복제·MCP 에이전트 발화를 통합한 <code>Voicebox</code>
            </h2>
            <p class="article-snippet">
              음성 합성(출력)은 ElevenLabs에 매달 결제하고, 음성 받아쓰기(입력)는 WisprFlow에 내 목소리와 화면 문맥을 통째로 넘기던 분리된 시장을 정조준한 <strong><code>jamiepine/voicebox</code></strong>(<code>v0.7.2</code>, 누적 ★<strong>62,375</strong>)가 Python 트렌딩을 달구고 있습니다. Qwen3-TTS·VoiceDesign·Kokoro·OmniVoice 등 9개 엔진과 Whisper 받아쓰기, 그리고 <code>voicebox_speak</code> MCP 서버까지 100% 로컬 머신에서 완결합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 내 목소리 데이터도, 받아쓰기 텍스트도 클라우드로 보내지 않는 방음 스튜디오
            </h3>
            <p>
              AI 음성 생태계는 오랫동안 두 개의 유료 클라우드 성벽으로 양분되어 있었다. 한쪽에는 단 몇 초의 샘플만으로 목소리를 복제해 주는 출력 제왕 <strong>ElevenLabs</strong>가 있고, 반대편에는 어떤 앱에서든 단축키로 음성을 텍스트로 꽂아주는 입력 강자 <strong>WisprFlow</strong>가 자리 잡았다. 사용자는 매달 양쪽에 구독료를 내면서도 "내 육성 샘플과 사적인 받아쓰기 내용, 심지어 AI 코딩 에이전트에게 건네는 음성 대화까지 외부 서버에 저장된다"는 찜찜함을 감수해야 했다.
            </p>
            <p>
              누적 별 <strong>62,375개</strong>(오늘 ★277 추가)를 기록 중인 <strong><code>jamiepine/voicebox</code></strong>는 이 두 시장을 단일 로컬 데스크톱 스튜디오로 통합했다. 최신 <code>v0.7.x</code> 시리즈에 이르러서는 말로 성우 특성을 묘사해 새 목소리를 빚어내는 <strong>Voice Design</strong>, 23개 언어를 아우르는 9번째 엔진 <strong>OmniVoice</strong>, 그리고 OpenAI 호환 <code>/v1/audio/speech</code> 엔드포인트까지 품으며 사실상 오픈소스 음성 I/O 풀스택의 표준으로 자리매김했다.
            </p>

            <div class="editorial-quote">
              <p>
                "두 클라우드 강자 ElevenLabs(출력)와 WisprFlow(입력)는 음성 I/O 루프의 정반대 편에 앉아 있다. <strong><code>Voicebox</code>는 그 둘을 모두 수행할 뿐만 아니라, 내장 로컬 LLM으로 둘을 연결해 당신의 머신 위에서 전 과정을 완결한다.</strong>"
              </p>
              <small>— jamiepine / voicebox 공식 아키텍처 &amp; v0.7.2 릴리스 노트 (MIT / GPL-3.0 Backend)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "단순 TTS 툴"이 아닌 "에이전트와 인간을 잇는 양방향 음성 OS"
            </h3>
            <p>
              단순히 텍스트를 MP3로 읽어주는 오픈소스 TTS 모델은 깃허브에 넘쳐난다. 하지만 정작 실무에 쓰려고 하면 모델마다 파이썬 환경이 다르고, 긴 대본을 자르면 문장 경계가 뚝 끊기며, 여러 화자가 주고받는 팟캐스트나 에이전트의 실시간 음성 응답으로 연결할 도구가 마땅치 않다.
            </p>
            <p>
              <strong><code>Voicebox</code></strong>가 6만 명이 넘는 개발자·크리에이터의 선택을 받은 이유는 모델 9종을 데스크톱 타임라인 DAW(Stories Editor)와 전역 받아쓰기 핫키, 그리고 <strong>MCP(Model Context Protocol)</strong> 서버로 엮어냈기 때문이다. Claude Code나 Cursor가 긴 작업을 마쳤을 때, 개발자가 복제해 둔 목소리로 <code>voicebox_speak</code> 툴을 호출해 직접 말로 보고하는 경험은 텍스트 터미널의 패러다임을 바꾼다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 9대 로컬 엔진 오케스트레이션 × Whisper/LLM 받아쓰기 × OpenAI·MCP 브릿지
            </h3>
            <p>
              <code>Voicebox v0.7.2</code> 내부의 로컬 풀스택 음성 파이프라인은 3개의 정교한 축으로 동작한다:
            </p>
            <ul>
              <li><strong>9종 멀티 엔진 오케스트레이션 &amp; 프롬프트 기반 Voice Design:</strong> <code>Qwen3-TTS</code>, <code>Qwen CustomVoice</code>, <code>Qwen VoiceDesign</code>, <code>LuxTTS</code>, <code>Chatterbox Multilingual</code>, <code>Chatterbox Turbo</code>(<code>[laugh]</code>·<code>[sigh]</code>·<code>[gasp]</code> 등 비언어적 감정 태그 지원), <code>HumeAI TADA</code>, <code>Kokoro</code>(50+ 프리셋), 그리고 <code>OmniVoice</code>까지 23개 언어를 단일 UI에서 즉시 전환한다. <code>v0.7</code>의 VoiceDesign은 참조 오디오 없이 "느린 스코틀랜드 억양의 따뜻하고 거친 노인 목소리"처럼 자연어 묘사만으로 즉석에서 새 성우 프로필을 합성한다.</li>
              <li><strong>Stories 멀티트랙 타임라인, 무제한 자동 청킹 &amp; 후처리 이펙터:</strong> 긴 스크립트나 소설 챕터를 자동으로 분할·크로스페이드 합성해 M4B 챕터 오디오북이나 MP3로 내보낼 수 있으며, 피치 시프트·리버브·딜레이·코러스·컴프레션 등 오디오 후처리 파이프라인을 내장했다. Linux CUDA·AMD ROCm(<code>v0.7.2</code> 드라이버 탐지 개선)·4GB GPU용 Qwen 0.6B 자동 시작·Intel Arc까지 네이티브 GPU 백엔드를 자동 구성한다.</li>
              <li><strong>양방향 받아쓰기(Whisper + 로컬 LLM 페르소나) &amp; <code>/v1/audio/speech</code> · MCP 통합:</strong> Push-to-Talk/토글 전역 핫키로 OS 어느 텍스트 입력창에나 받아쓰기를 꽂아주며(macOS Accessibility 검증 자동 붙여넣기 지원), 내장 Qwen3 또는 사용자 지정 OpenAI 호환 LLM(BYO LLM)을 거쳐 문맥을 다듬는다. 동시에 <code>POST /v1/audio/speech</code>와 내장 MCP 서버를 노출해 외부 앱과 코딩 에이전트가 베이스 URL만 바꿔 즉시 음성 출력과 페르소나 응답을 호출할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Voicebox 로컬 퍼스트 양방향 음성 I/O 풀스택 (v0.7.2)</span>
                <span class="schematic-badge">MIT + GPL-3.0 Backend · 9 TTS Engines · 23 Languages</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Voice Input &amp; Persona LLM</div>
                  <div class="schematic-desc">
                    전역 핫키 Whisper STT 받아쓰기<br>
                    내장 Qwen3 또는 <strong>BYO OpenAI 호환 LLM</strong><br>
                    음성 프로필별 페르소나 Compose·Rewrite
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. 9-Engine Synthesis &amp; DAW</div>
                  <div class="schematic-desc">
                    Qwen3·VoiceDesign·Kokoro·Chatterbox·OmniVoice<br>
                    <strong>자동 청킹 크로스페이드</strong> &amp; 감정 태그(<code>[laugh]</code>)<br>
                    멀티트랙 Stories · 리버브/컴프레서 · M4B 출력
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Agent MCP &amp; OpenAI API</div>
                  <div class="schematic-desc">
                    <code>voicebox_speak</code> MCP (Claude Code·Cursor)<br>
                    <strong><code>POST /v1/audio/speech</code></strong> 드롭인 호환<br>
                    Linux CUDA/ROCm 네이티브 바이너리 · DNS 보안 강화
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="audio-waveform" class="showcase-icon"></i>
                <span class="showcase-title">로컬 음성 스튜디오 및 Stories 멀티트랙 타임라인 실화면 — Voicebox</span>
              </div>
              <img src="../assets/images/demo_voicebox.png" alt="Voicebox Desktop App Screenshot with Voice Profiles and Stories Timeline" class="showcase-img">
              <p class="showcase-caption">
                ▲ GitHub 공식 저장소에 공개된 Voicebox 데스크톱 앱 실화면. 좌측의 복제된 성우 프로필 그리드와 Qwen3-TTS 1.7B 엔진 선택기, 하단 실시간 오디오 파형 플레이어, 그리고 아래쪽의 멀티트랙 Stories 대화 편집기까지 완전 오프라인 로컬 환경에서 구동된다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 라이선스 투명성: 클라우드 음성 API 종속 탈출과 상업적 경계
            </h3>
            <p>
              <code>Voicebox</code>의 급성장은 클라우드 음성 스타트업의 수익 모델과 오픈소스 생태계의 라이선스 감각을 동시에 비춘다:
            </p>
            <ul>
              <li><strong>"음성 복제 SaaS"의 해자 붕괴:</strong> ElevenLabs나 WisprFlow의 핵심 가치는 초저지연 모델 서빙과 미려한 스튜디오 UX였다. Apple Silicon 통합 메모리와 Linux CUDA/ROCm 소비자 GPU가 1~2B급 고품질 TTS와 Whisper를 실시간 이상으로 돌리게 되면서, Voicebox 같은 MIT 오픈소스 클라이언트가 "내 하드웨어에서 무료 무제한 생성 + OpenAI API 드롭인 대체"를 제공하자 클라우드 유료 전환율은 거센 압박을 받고 있다.</li>
              <li><strong>라이선스 이중 구조 및 로컬 API 보안 주의점:</strong> Voicebox 앱 소스는 <strong>MIT</strong>이지만, 배포 인스톨러와 백엔드 아카이브는 <code>v0.7.2</code>부터 GPL-3.0 전문과 소스 제공 고지를 포함하며, 9번째 엔진 <code>OmniVoice</code> 가중치는 비상업용(non-commercial)이다. 또한 <code>v0.7</code>부터 로컬 API의 DNS 리바인딩·교차 출처 공격 방어가 강화되어 LAN 역프록시 환경에서는 보안 설정 확인이 필요하다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 내 목소리의 소유권은 클라우드 약관이 아니라 내 SSD 위에 있어야 한다
            </h3>
            <p>
              음성은 가장 생체적이고 사적인 인터페이스다. AI 에이전트에게 "내 귀에 대고 말할 권리"와 "내 입술의 말을 받아 적을 권리"를 주는 순간, 그 파이프라인이 제3자 서버를 거친다면 프라이버시는 구조적으로 성립할 수 없다.
            </p>
            <p>
              <strong><code>jamiepine/voicebox</code></strong>는 9개의 최신 오픈 웨이트 엔진과 Whisper, 그리고 MCP를 단 하나의 로컬 데스크톱 앱으로 엮어 <strong>클라우드 구독료 0원의 개인용 AI 성우·받아쓰기·에이전트 보이스 스튜디오</strong>를 완성했다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Voicebox+open+source+AI+voice+studio+Qwen+TTS" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://voicebox.sh" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (voicebox.sh)
              </a>
              <a href="https://github.com/jamiepine/voicebox" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
