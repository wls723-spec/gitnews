# -*- coding: utf-8 -*-
# Story 2: debpalash/VoiceStudio (Local AI Voice Studio - 646 Languages)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] debpalash/VoiceStudio                             -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_voicestudio_dec07.jpg" alt="VoiceStudio Local 646-Language AI Voice Cloning and Dubbing Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="mic" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · LOCAL VOICE AI</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 트렌딩 · 오늘 ★736 급등(총 ★124,466) · AGPL-3.0 오픈소스</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">debpalash / VoiceStudio</span>
            </div>

            <h2 class="article-headline">
              "문자당 과금과 목소리 클라우드 반출을 끝내다" — 646개 언어를 내 노트북에서 복제·더빙하는 로컬 오디오 스튜디오 <code>VoiceStudio</code>
            </h2>

            <div class="article-subheadline">
              <code>OmniVoice</code>·<code>CosyVoice GGUF</code>·<code>CTranslate2</code>·Vulkan 가속을 단일 데스크톱 앱으로 묶어 음성 복제·보이스 디자인·영상 더빙·오디오북·MCP 자동화까지 오프라인으로 완결하는 일레븐랩스(ElevenLabs) 대항마
            </div>
            <p class="article-snippet">
              유튜브 더빙이나 내레이션, 받아쓰기 에이전트를 붙일 때마다 매달 수십만 원씩 빠져나가던 상용 음성 합성 SaaS의 독점이 무너지고 있습니다. 오늘 하루에만 별 <strong>736개</strong>가 추가되며 총 <strong>★124,466</strong>(포크 13,978회)에 도달한 <strong><code>debpalash/VoiceStudio</code></strong>(최신 <code>v0.5.9-beta.12</code>)는 계정 로그인도 GPU 클라우드 결제도 없이, 내 PC의 NVIDIA·AMD ROCm·Intel·Apple Silicon 위에서 <strong>646개 언어의 음성 복제·보이스 디자인·영상 더빙·실시간 받아쓰기·일괄 오디오북 제작</strong>을 무료로 실행합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 목소리 파일 하나를 클라우드에 올릴 때마다 따라붙던 두 개의 청구서
            </h3>
            <p>
              팟캐스트 편집자와 인디 게임 스튜디오, 1인 유튜브 크리에이터들에게 AI 음성 합성은 오랫동안 '양날의 검'이었다. ElevenLabs 같은 상용 API에 30초짜리 샘플을 업로드하면 놀라운 억양으로 다국어 더빙을 뽑아주지만, 두 가지 대가가 뒤따랐다. 첫째는 영상 길이가 길어질수록 눈덩이처럼 불어나는 종량제 문자 과금이고, 둘째는 배우나 화자의 생체 음성 데이터와 미공개 스크립트가 외부 서버를 거쳐간다는 프라이버시·계약 리스크다.
            </p>
            <p>
              오늘 GitHub 트렌딩 최상위권에서 다시 폭발적 상승세(오늘 ★736 · 총 ★124,466)를 기록한 <strong><code>debpalash/VoiceStudio</code></strong>는 이 시장의 판도를 "내 책상 위 데스크톱 앱"으로 끌어내렸다. 기본 내장된 <code>k2-fsa/OmniVoice</code> 엔진을 필두로 수십 종의 오픈소스 음성·전사(ASR) 모델을 통합한 이 앱은, 646개 언어를 지원하면서도 클라우드 API 키 한 줄을 요구하지 않는다.
            </p>

            <div class="editorial-quote">
              <p>
                "AI 음성 스튜디오, 온전히 당신의 기기 위에서. <strong>646개 언어로 복제하고, 디자인하고, 더빙하고, 받아쓰고, 전사하며 오디오북을 만들어라.</strong> 계정 없이 내 하드웨어에서 전부 무료로 돌아간다."
              </p>
              <small>— debpalash / VoiceStudio (v0.5.9-beta.12 · AGPL-3.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '단일 음성 모델'이 아니라 '로컬 오디오 통합 DAW'가 이기는가
            </h3>
            <p>
              오픈소스 TTS(Text-to-Speech) 모델이 쏟아진 지는 오래됐지만, 일반 크리에이터와 개발자가 파이썬 가상환경 충돌과 CUDA·ROCm 라이브러리 지옥을 뚫고 여러 모델을 번갈아 쓰기는 불가능에 가까웠다. 더빙 하나를 하려 해도 <em>음성 분리 → 전사(Whisper/CTranslate2) → 번역 → 화자 복제 합성 → 립/타임라인 싱크</em>라는 다섯 개의 서로 다른 도구를 이어 붙여야 했기 때문이다.
            </p>
            <p>
              <code>VoiceStudio</code>가 12만 스타를 넘기며 사실상 로컬 음성 AI의 표준 워크스테이션으로 자리잡은 결정적 이유는 <strong>멀티 엔진 모델 매니저와 통합 작업 파이프라인</strong>에 있다. 영상 더빙, 플로팅 받아쓰기 위젯, 오디오북 배치 큐, 감시 폴더(Watch Folder), 그리고 로컬 REST API 및 <strong>MCP(Model Context Protocol)</strong> 서버까지 한 덩어리로 묶어, 이제 코딩 에이전트조차 로컬 MCP를 통해 사람의 목소리를 직접 생성·편집할 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: GGUF Vulkan·ROCm 해시 핀과 콜드 엔진 격리 설계
            </h3>
            <p>
              <code>VoiceStudio</code>의 코드베이스(최근 커밋 <code>#4679</code>·<code>#4681</code>·<code>#4670</code>)를 들여다보면, 단순한 일렉트론 래퍼가 아니라 이종 하드웨어 환경에서 메모리가 터지지 않도록 극도로 세심하게 설계된 로컬 오디오 런타임임을 알 수 있다:
            </p>
            <ul>
              <li><strong>벤더 장벽을 허문 GGUF + Vulkan / ROCm 가속:</strong> NVIDIA CUDA만 편애하던 기존 파이썬 스택과 달리, <code>OmniVoice GGUF</code>와 <code>CosyVoice GGUF</code> 네이티브 엔진은 AMD·Intel·NVIDIA GPU 전반에서 <strong>Vulkan 가속</strong>을 자동 탐색하고 모델 크기를 기기 사양에 맞춰 선택한다. 심지어 Windows ROCm(RDNA 2 RX 6000 시리즈 `gfx1030`/`gfx1031`/`gfx1032`) 환경을 위해 업스트림 소스에서 네이티브 <code>gfx1031</code> 커널을 해시 고정 빌드한 <code>CTranslate2</code>까지 통합했다.</li>
              <li><strong>콜드 엔진 프로브 &amp; VRAM 자동 회수:</strong> 사용자가 설정 프리셋을 바꿀 때 오프라인 자식 프로세스(Child Process)에서 먼저 엔진 기동을 검증해 실패 시 안전하게 폴백하며, 전사(ASR) 작업이 끝나 언로드될 때는 <code>CTranslate2</code> 모델 점유 메모리를 즉시 해제(<code>#4679</code>)해 8GB VRAM 노트북에서도 생성 모델과 전사 모델이 충돌하지 않도록 설계했다.</li>
              <li><strong>전방위 오디오 스튜디오 기능:</strong> 짧은 참조 오디오로 음색을 추출하는 <em>Voice Cloning</em>, 텍스트 프롬프트만으로 세상에 없던 화자를 빚어내는 <em>Voice Design</em>, 원본 영상의 대사를 다국어로 바꿔 입히는 <em>Video Dubbing</em>, 그리고 챕터별 대량 나레이션 큐까지 완비했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">VoiceStudio 로컬 오디오 AI 엔진 &amp; 하드웨어 추상화 파이프라인</span>
                <span class="schematic-badge">646 Languages · OmniVoice / CosyVoice GGUF · Local MCP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Studio Workspace &amp; MCP</div>
                  <div class="schematic-desc">
                    Voice Cloning · Voice Design · Dubbing<br>
                    플로팅 받아쓰기 · 오디오북 배치 큐<br>
                    <strong>로컬 API / MCP / 감시 폴더</strong> 자동화
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Isolated Engine Manager</div>
                  <div class="schematic-desc">
                    <code>OmniVoice</code>·<code>CosyVoice</code>·<code>Whisper</code><br>
                    자식 프로세스 사전 프로브 &amp; 안전 폴백<br>
                    언로드 시 <strong>CTranslate2 VRAM 즉시 반환</strong>
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Cross-Vendor Native Compute</div>
                  <div class="schematic-desc">
                    GGUF 네이티브 <strong>Vulkan 가속</strong>(AMD/Intel/NV)<br>
                    Windows ROCm(<code>gfx1031</code>) &amp; Apple Silicon<br>
                    <strong>클라우드 전송 0B</strong> · 646개 언어 완결
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 웹 &amp; 데스크톱 스튜디오 실화면 — VoiceStudio 로컬 음성 복제·디자인·더빙 워크스페이스</span>
              </div>
              <img src="../assets/images/demo_voicestudio_dec07.png" alt="VoiceStudio Official Site and Desktop App Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ VoiceStudio(voicestudio.sh) 공식 스튜디오 및 로컬 앱 소개 화면. 음성 복제, 텍스트 기반 보이스 디자인, 영상 더빙, 646개 언어 전사·오디오북 제작, 모델 매니저까지 외부 서버 의존 없이 단일 워크스페이스에서 제어하는 구성을 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 라이선스 분기점: AGPL-3.0 오픈코어와 모델 가중치(CC-BY-NC)의 경계
            </h3>
            <p>
              <code>VoiceStudio</code>는 오픈소스 오디오 생태계의 지속가능한 수익 모델과 법적 투명성 측면에서도 매우 흥미로운 이중 구조를 취한다:
            </p>
            <ul>
              <li><strong>AGPL-3.0 무료 앱 vs Pro·Cloud 선택적 상용화:</strong> 로컬 데스크톱 앱 전체는 AGPL-3.0으로 무료 공개되어 개인과 기업 모두 AGPL 조건 하에 자유롭게 쓸 수 있다. 반면 여러 대의 사내 GPU로 작업을 분산하거나 AGPL 소스 공개 의무 없이 클라이언트 상용 납품에 쓰고 싶은 프로덕션 팀을 위해 <em>VoiceStudio Pro</em>(최대 3대 기기·로컬 유지 상용 라이선스)와 클라우드 호스팅 API(<em>VoiceStudio Cloud</em>)를 선택 옵션으로 분리했다.</li>
              <li><strong>앱 라이선스와 모델 가중치(Weights) 라이선스의 엄격한 분리:</strong> <code>VoiceStudio</code>가 특히 돋보이는 지점은 README에서 스스로 경고하는 법적 정직함이다. 기본 탑재된 <code>OmniVoice</code> 가중치는 비상업용(<code>CC-BY-NC</code>)이므로, 상업용 클라이언트 작업에 쓸 때는 앱 내부 <strong>Model Manager</strong>에서 각 엔진 모델의 개별 라이선스(Apache-2.0/MIT 모델 등)를 반드시 확인·교체하라고 명시해 저작권 분쟁 지뢰를 사전에 차단한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 목소리 주권은 데이터센터가 아니라 크리에이터의 책상 위로 돌아왔다
            </h3>
            <p>
              불과 2년 전만 해도 자연스러운 다국어 음성 복제와 영상 더빙은 거대 클라우드 GPU 클러스터를 임대하는 소수 기업만의 전유물이었다.
            </p>
            <p>
              GGUF Vulkan 양자화와 경량 ASR, 그리고 <strong><code>VoiceStudio</code></strong> 같은 정교한 로컬 DAW가 결합한 2026년 말, 이제 내 노트북의 팬 소리 너머에서 646개 언어의 목소리가 태어난다. 청구서도, 동의 없는 클라우드 저장도 없이 말이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=VoiceStudio+open+source+ElevenLabs+alternative" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://voicestudio.sh" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 voicestudio.sh 사이트
              </a>
              <a href="https://github.com/debpalash/VoiceStudio" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
