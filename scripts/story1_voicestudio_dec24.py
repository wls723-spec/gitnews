# -*- coding: utf-8 -*-
# Story 1: debpalash/VoiceStudio (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] debpalash/VoiceStudio : COVER STORY               -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_voicestudio_dec24.jpg" alt="VoiceStudio Local AI Audio Workstation Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★587 (총 ★134,701 · AGPL-3.0) · v0.6.3-beta.2</span>
              <span class="platform-tag">Python + MLX/CUDA/ROCm / Local Voice AI</span>
              <span class="platform-tag">debpalash / VoiceStudio</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"일레븐랩스 API 키를 지워라" : 646개 언어를 내 PC와 폰에서 로컬 구동하는 올인원 음성 스튜디오 <code>VoiceStudio</code></span>
            </h2>

            <div class="article-subheadline">
              보이스 클로닝·음성 디자인·영상 더빙·실시간 받아쓰기·오디오북·ACE Music 작곡까지 — <code>OmniVoice</code> 기본 탑재·모바일 복구·MCP 자동화를 품은 완전 로컬 오디오 데스크톱
            </div>
            <p class="article-snippet">
              영상 크리에이터와 개발자들이 다국어 더빙이나 오디오북 한 편을 뽑기 위해 매달 클라우드 음성 API에 수십만 원의 크레딧을 태우는 시대에 정면 도전하는 오픈소스 프로젝트 <strong><code>debpalash/VoiceStudio</code></strong>가 오늘 다시 <strong>+587스타</strong>(누적 <strong>★134,701</strong>)를 쓸어 담았습니다. 어제 막 배포된 <code>v0.6.3-beta.2</code>는 모바일 연결이 끊겨도 로컬 테이크를 보존하는 복구 로직과 <code>k2-fsa/OmniVoice</code> 엔진, LAN/Tailscale MCP 서버까지 결합해 "내 GPU와 맥북 위에서 돌아가는 완전한 일레븐랩스 대체제"를 현실로 만들었습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 크레딧 잔액 0원 경고창 대신, 내 그래픽카드 팬이 돌아가기 시작했다
            </h3>
            <p>
              팟캐스트 편집실이나 인디 게임 스튜디오에서 AI 음성을 다루는 풍경은 그동안 늘 비슷했다. 브라우저 탭을 열고 상용 음성 합성 SaaS에 로그인한 뒤, 30초짜리 성우 샘플을 업로드하고, 문장 하나를 고칠 때마다 1,000자 단위 크레딧이 깎여 나가는 숫자를 초조하게 바라보는 일이었다. 특히 1시간짜리 다국어 비디오 더빙이나 오디오북을 만들다 보면 API 요금 청구서만 수백 달러를 훌쩍 넘기기 일쑤였고, 미공개 대본과 목소리 원판 데이터가 외부 클라우드 서버에 고스란히 쌓인다는 찜찜함도 지울 수 없었다.
            </p>
            <p>
              오늘 GitHub 트렌딩에서 다시 폭발적인 관심을 모으며 누적 <strong>134,701스타</strong>를 넘어선 <strong><code>debpalash/VoiceStudio</code></strong>는 그 브라우저 탭을 닫아 버린다. 맥북의 Apple Silicon(MLX), 윈도우/리눅스의 NVIDIA CUDA 및 AMD ROCm(RX 6000 <code>gfx1030~1032</code> 포함) 위에서 직접 돌아가는 이 데스크톱·모바일 앱은, <strong>646개 언어</strong>의 보이스 클로닝·음성 디자인·영상 타임라인 더빙·실시간 플로팅 받아쓰기·오디오북 배치 렌더링은 물론 <code>ACE Music</code> 기반 로컬 배경음악 생성까지 계정 가입 없이 내 하드웨어로 끌어내렸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신의 기기 위에서 돌아가는 AI 보이스 스튜디오. 클로닝, 디자인, 더빙, 받아쓰기, 전사, 내레이션까지 모두 무료이며 당신의 하드웨어에서 실행된다. 계정도, 클라우드 대기열도 필요 없다.</strong>"
              </p>
              <small>— debpalash/VoiceStudio 공식 프로젝트 선언 및 <code>v0.6.3-beta.2</code> 아키텍처</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 개발자 13만 명이 클라우드 대신 <code>v0.6.3-beta.2</code> 로컬 스튜디오에 열광하는가
            </h3>
            <p>
              오픈소스 TTS 저장소는 매일같이 쏟아지지만 대부분은 Gradio 웹 데모 한 페이지와 <code>requirements.txt</code>만 던져 두고 끝난다. 실제 프로덕션에서 영상과 음성 타임라인을 맞추고, 긴 오디오북 챕터를 큐에 넣고, 아이폰에서 녹음한 레퍼런스를 데스크톱 GPU로 넘기는 '작업 흐름'을 갖춘 도구는 거의 없었다.
            </p>
            <p>
              <code>VoiceStudio</code>가 <strong>단순 모델 래퍼를 넘어 완결된 크리에이티브 DAW(디지털 오디오 워크스테이션)</strong>로 자리 잡은 비결이 바로 여기에 있다. 어제(12월 23일) 연달아 릴리스된 <code>v0.6.3-beta.1</code>·<code>v0.6.3-beta.2</code>와 최신 PR(#4956, #4957)만 봐도 이 프로젝트의 집요함이 드러난다. 모바일 녹음 중 와이파이가 끊어져도 폰의 테이크를 잃지 않고 재연결하며, 클라이언트가 취소한 렌더 요청은 서버 GPU에서 즉시 중단해 VRAM 낭비를 막는다. Windows, macOS(Apple 공증 완료 DMG), Linux(AppImage/deb), Android(서명 APK), iOS까지 전 플랫폼을 단일 워크스페이스로 묶어낸 것이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>OmniVoice</code> 다중 엔진 허브 · GPU 백엔드 분기 · LAN/Tailscale MCP 자동화
            </h3>
            <p>
              <code>VoiceStudio</code>의 내부는 단순 TTS 호출기가 아니라 <strong>모델 매니저</strong>, <strong>이종 GPU 추론 엔진</strong>, <strong>레시피·MCP 자동화 계층</strong>이 맞물린 정교한 로컬 오디오 파이프라인이다:
            </p>
            <ul>
              <li><strong>1) 다중 음성·음악 엔진 추상화:</strong> <code>k2-fsa/OmniVoice</code>를 기본 엔진으로 삼아 646개 언어를 지원하며, 모델 매니저에서 필요한 음성 클로닝·디자인·STT·<code>ACE Music</code>(인스트루멘탈/노래) 엔진만 골라 로컬에 내려받는다.</li>
              <li><strong>2) 이기종 하드웨어 최적화:</strong> Apple Silicon에서는 MLX 가속을, Windows/Linux에서는 CUDA를 타며, AMD RDNA 2 GPU를 위해 업스트림 소스에서 직접 해시 고정 빌드한 <code>gfx1031</code> 네이티브 <code>CTranslate2</code> 커널과 ROCm Torch 경로까지 품었다.</li>
              <li><strong>3) Watch Folder &amp; PIN 보호 MCP 서버:</strong> 로컬 REST API와 재사용 가능한 레시피(Recipe), 감시 폴더(Watch Folder)는 물론, <em>Settings &rarr; Sharing &amp; Remote Access</em>에서 PIN으로 보호된 LAN 공유(기본 활성)와 Tailscale Serve(선택 활성)를 분리해 AI 코딩 에이전트나 외부 기기에서 안전하게 음성 파이프라인을 MCP로 호출할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">VoiceStudio 완전 로컬 멀티모달 음성·더빙·자동화 아키텍처</span>
                <span class="schematic-badge">OmniVoice (646 Langs) · MLX/CUDA/ROCm · LAN/Tailscale MCP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Studio Workspace &amp; Capture</div>
                  <div class="schematic-desc">
                    <strong>6대 핵심 워크플로우 통합</strong><br>
                    보이스 클로닝 · 텍스트 기반 음성 디자인<br>
                    모바일 단절 복구 녹음 · 플로팅 받아쓰기
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Local Multi-Engine Runtime</div>
                  <div class="schematic-desc">
                    <strong>OmniVoice · CTranslate2 · ACE Music</strong><br>
                    CUDA / Apple MLX / AMD ROCm 가속<br>
                    취소 요청 즉시 GPU 점유 해제(#4956)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Dubbing · Batch · MCP Bridge</div>
                  <div class="schematic-desc">
                    <strong>타임라인 동기화 더빙 &amp; 오디오북 큐</strong><br>
                    Watch Folder · PIN 보호 LAN/Tailscale<br>
                    로컬 API &amp; 에이전트 MCP 원격 제어
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="mic" class="showcase-icon"></i>
                <span class="showcase-title">공식 프로젝트 포털 &amp; 워크스페이스 — voicestudio.sh</span>
              </div>
              <img src="../assets/images/demo_voicestudio_dec24.png" alt="VoiceStudio official website voicestudio.sh workspace preview" class="showcase-img">
              <p class="showcase-caption">
                ▲ voicestudio.sh 공식 사이트 및 데스크톱 워크스페이스 화면. 단일 로컬 앱 안에서 보이스 클로닝, 텍스트 설명 기반 음성 생성(Voice Design), 원어 발화 타이밍을 맞추는 비디오 더빙, 오디오북 배치 렌더링까지 계정 없이 실행할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 라이선스 분기점: AGPL-3.0 코어 + 상용 Pro/Cloud의 듀얼 전략
            </h3>
            <p>
              일레븐랩스(ElevenLabs)를 비롯한 상용 음성 AI 기업들의 핵심 해자는 "최신 오픈웨이트 모델을 일반인이 설치하기 어렵다는 진입장벽"과 "종량제 API 과금"에 있었다. <code>VoiceStudio</code>는 이 마찰을 제로로 만들면서도, 지속 가능한 오픈소스 비즈니스 모델을 매우 투명하게 분리했다.
            </p>
            <ul>
              <li><strong>AGPL-3.0 오픈소스 + 상용 Pro/Cloud 경계선:</strong> 로컬 데스크톱 앱과 코드는 AGPL-3.0으로 완전 무료(조항 준수 시 상업적 사용 포함)로 유지하되, 클라이언트 프로젝트에서 코드를 비공개로 쓰거나 다중 GPU 노드(최대 3대)로 작업을 분산하려는 프로 스튜디오에는 유료 <code>VoiceStudio Pro</code>를, GPU 없는 사용자를 위해서는 <code>VoiceStudio Cloud</code>를 제공한다.</li>
              <li><strong>모델 가중치 라이선스 명시:</strong> 특히 앱 코드 라이선스와 별개로 기본 탑재된 <code>OmniVoice</code> 가중치는 비상업용(<code>CC-BY-NC</code>)임을 모델 매니저와 문서에 명확히 고지해, 상업 크리에이터가 저작권 함정에 빠지지 않도록 설계했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 목소리의 주권이 클라우드 요금제에서 내 책상 위로 돌아오다
            </h3>
            <p>
              불과 2년 전만 해도 자연스러운 감정 표현이 담긴 다국어 성우 목소리는 거대 클라우드 데이터센터의 전유물이었다. 그러나 이제는 공증된 macOS 앱과 로컬 GPU 한 장만 있으면 646개 언어의 목소리가 오프라인 SSD 위에서 숨을 쉰다.
            </p>
            <p>
              <strong><code>VoiceStudio</code></strong>는 묻고 있다: 목소리 한 줄을 생성할 때마다 클라우드 서버에 대본을 바치고 크레딧을 깎여야 했던 시절로, 과연 다시 돌아가고 싶은가?
            </p>

            <div class="project-links">
              <a href="https://voicestudio.sh" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> VoiceStudio 공식 사이트
              </a>
              <a href="https://www.youtube.com/results?search_query=VoiceStudio+open+source+ElevenLabs+alternative" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/debpalash/VoiceStudio" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
