# -*- coding: utf-8 -*-
# Story 3: PurpleDoubleD/locally-uncensored

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] PurpleDoubleD/locally-uncensored                  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_locally_uncensored.jpg" alt="Locally Uncensored All-in-One Desktop AI Studio Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;"></i> LOCAL AI STUDIO</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 전체·TS 트렌딩 동시 진입 · 오늘 ★463 (총 ★6,256) · AGPL-3.0</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">PurpleDoubleD / locally-uncensored</span>
            </div>

            <h2 class="article-headline">
              "도커도 터미널도 설정 파일도 버렸다" — 채팅·이미지·비디오·코딩 에이전트를 데스크톱 앱 하나로 묶은 <code>Locally Uncensored</code>
            </h2>
            <p class="article-snippet">
              로컬 AI를 돌리려다 Ollama 터미널, ComfyUI 노드 거미줄, Python 가상환경 충돌에 질려 다시 클라우드 유료 구독으로 돌아간 적이 있나요? 오늘 하루 별 <strong>463개</strong>를 모은 <strong><code>PurpleDoubleD/locally-uncensored</code></strong>(<code>v3.1.6</code>, AGPL-3.0)는 Windows·macOS Apple Silicon(애플 공증 완료)·Linux·Android까지 단일 설치 파일로 채팅, <code>Qwen 4</code>, Scene-to-Video, 그리고 Hunk 단위 Diff 검수 코딩 에이전트까지 한 창에 통합했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 4개의 터미널과 3개의 브라우저 탭을 닫고 설치 파일 하나를 더블클릭하다
            </h3>
            <p>
              불과 얼마 전까지만 해도 "내 PC에서 내 AI를 직접 돌린다"는 말은 일종의 풀스택 시스템 엔지니어링 통과의례를 뜻했다. 텍스트 챗봇을 위해 Ollama나 LM Studio를 띄우고, 이미지를 뽑으려고 별도 포트로 ComfyUI를 켠 뒤 거미줄 같은 JSON 워크플로우를 연결해야 했으며, 코딩 에이전트와 음성 받아쓰기는 또 다른 CLI와 Python 환경을 요구했다.
            </p>
            <p>
              오늘 GitHub 일반·TypeScript 트렌딩을 동시에 흔든 <strong><code>PurpleDoubleD/locally-uncensored</code></strong>(<code>v3.1.6</code>, 총 ★6,256)는 이 모든 파편화를 <strong>"설치하고, 모델 고르고, 바로 실행(Install it, pick a model, go)"</strong>이라는 단 한 줄의 원칙으로 부숴버렸다. Windows <code>.exe/.msi</code>, Linux <code>.AppImage/.deb/.rpm</code>, Apple Silicon 공증 <code>.dmg</code>, 심지어 Android <code>.apk</code>까지 네이티브 패키지로 배포되며, 첫 실행 마법사가 로컬 추론 엔진과 ComfyUI 백엔드를 원클릭으로 자동 탐색·구성한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>로컬 모드에서는 모든 것이 당신의 기계 위에서만 돌아간다.</strong> 도커도, 터미널도, 설정 파일도 필요 없다. 채팅, 이미지·비디오 생성, 그리고 코드를 건드리기 전에 Diff부터 보여주는 코딩 에이전트까지 단 하나의 앱에 담았다."
              </p>
              <small>— PurpleDoubleD / locally-uncensored 공식 아키텍처 &amp; v3.1.6 릴리스 노트 (AGPL-3.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "개발자 전용 CLI"에서 "일반 대중의 로컬 AI 워크스테이션"으로
            </h3>
            <p>
              왜 지금 로컬 멀티모달 통합 앱이 폭발적 지지를 얻고 있을까? 프론티어 클라우드 서비스들이 검열 정책 강화, 갑작스러운 단가 인상, 데이터 학습 활용 논란에 휩싸일 때마다 "내 GPU 위에서 제한 없이 창작하고 코딩하고 싶다"는 수요가 급증하지만, 진입 장벽이 언제나 발목을 잡았기 때문이다.
            </p>
            <p>
              <strong><code>Locally Uncensored</code></strong>는 채팅용 8GB RAM 환경부터 6~8GB VRAM 이미지 생성, 12GB+ VRAM 비디오 모델까지 하드웨어 스펙에 맞춰 로컬 실행을 자동 조율한다. 최신 <code>v3.1.6</code>에서는 Qwen 4 모델 로딩과 Mac 이미지 모델 설치 경로를 다듬었고, <code>v3.1.5</code>에서는 한 장면에 학습된 캐릭터 2~3명을 동시 배치하고 작업 종료 시 그래픽카드 VRAM을 스스로 비워주는 지능적 메모리 관리까지 완성했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Chat · Create(2D/3D/Video) · Hunk-Review Coding Agent · 로컬 VRAM 자동 해제
            </h3>
            <p>
              <code>Locally Uncensored</code>가 단일 데스크톱 앱 안에서 4대 AI 워크플로우를 충돌 없이 엮어내는 구조는 3개 레이어로 구성된다:
            </p>
            <ul>
              <li><strong>통합 멀티모달 창작(Create) &amp; Scene-to-Video 파이프라인:</strong> 대화창 안에서 이미지를 바로 그리는 것은 물론, 전용 Create 갤러리에서 ComfyUI 기반 이미지·3D 모델·장면 기반 장편 비디오(Scene to Video)를 생성한다. 사용자가 학습시킨 캐릭터들을 한 곳에 모아 한 프레임에 2~3명을 함께 합성할 수 있으며, 작업 사이마다 GPU 메모리를 자동 해제해 OOM(메모리 부족) 충돌을 막는다.</li>
              <li><strong>안전 우선 코딩 에이전트(Hunk-by-Hunk Diff &amp; Rewind) + 스케줄 워처:</strong> <code>v3.1.0</code>에서 전면 재설계된 내장 코딩 에이전트는 코드를 무작정 덮어쓰지 않고 <strong>Hunk(변경 조각) 단위 Diff 검토 화면</strong>을 먼저 띄워 승인받는다. 실행 중인 태스크의 방향을 실시간으로 꺾거나(Steer), 어떤 메시지 이전 시점으로든 작업 상태를 되감기(Rewind)할 수 있으며, 주기적 작업을 돌리는 스케줄 워처(Watchers)와 <code>Whisper + Parakeet</code> 음성 받아쓰기까지 내장했다.</li>
              <li><strong>모바일 <code>APK</code> 연동 &amp; 선택적 하이브리드 LU Cloud 스위치:</strong> Android <code>LU-3.1.6-Android.apk</code>는 폰 자체 온디바이스 모델로 오프라인 채팅·문서 Q&amp;A를 수행할 뿐 아니라, 집 Wi-Fi를 통해 내 데스크톱 PC의 고성능 로컬 모델에 직접 붙어 원격 채팅하는 홈 허브로 동작한다. GPU가 부족한 순간에만 앱 내 Cloud 스위치를 켜 구독 없는 €15 크레딧 팩이나 €19/월 호스팅 GPU를 선택적으로 빌릴 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Locally Uncensored 올인원 로컬 AI 스튜디오 아키텍처 (v3.1.6)</span>
                <span class="schematic-badge">AGPL-3.0 · Win/Mac/Linux/Android · Zero-Docker</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Zero-Config Auto Bootstrap</div>
                  <div class="schematic-desc">
                    단일 설치 마법사(NSIS·DMG·AppImage·APK)<br>
                    로컬 LLM 엔진 &amp; <strong>ComfyUI 원클릭 자동 탐색</strong><br>
                    실행 전후 <strong>GPU VRAM 자동 할당·해제</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. 4-in-1 Local Cockpit</div>
                  <div class="schematic-desc">
                    Chat(Qwen 4) + 웹 검색 소스 인용<br>
                    Create: 이미지·<strong>3D·Scene-to-Video</strong> 다중 캐릭터<br>
                    Coding Agent: <strong>Hunk Diff 검수 · Rewind</strong> · Watchers
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Home Wi-Fi &amp; Optional Cloud</div>
                  <div class="schematic-desc">
                    Android 앱서 <strong>집 PC 로컬 모델</strong> 원격 접속<br>
                    Whisper + Parakeet 로컬 음성 받아쓰기<br>
                    고사양 작업 시만 선택적 LU Cloud 스위치
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout-grid" class="showcase-icon"></i>
                <span class="showcase-title">데스크톱 4대 모드 실구동 화면 — Locally Uncensored v3.1.6</span>
              </div>
              <img src="../assets/images/demo_locally_uncensored.png" alt="Locally Uncensored Desktop App 4-Panel UI Screenshots" class="showcase-img">
              <p class="showcase-caption">
                ▲ 공식 저장소에 공개된 Locally Uncensored 실구동 화면 4종. 좌상단 채팅 내 로컬 이미지 생성, 우상단 Create 갤러리, 좌하단 Hunk 단위 Diff를 먼저 제시하는 코딩 에이전트, 우하단 자율 에이전트 모드가 단일 다크 UI 안에서 매끄럽게 전환된다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 신뢰 검증: 오픈소스 투명성 vs 서명·신뢰 비용
            </h3>
            <p>
              강력한 바이너리 설치형 로컬 AI 앱이 대중화되기 위해 넘어야 할 현실적 장벽도 뚜렷하다:
            </p>
            <ul>
              <li><strong>AGPL-3.0 공개 소스 &amp; SignPath·Apple 공증으로 구축한 보안 신뢰:</strong> 다른 바이너리를 내려받는 로컬 설치 프로그램은 종종 Windows Defender SmartScreen이나 백신 오탐에 시달린다. <code>PurpleDoubleD</code>는 이 불신을 정면 돌파하기 위해 GitHub Actions 공개 빌드 + Minisign 서명 업데이트 채널 + OpenSSF Scorecard·CodeQL 검사를 상시 유지하고, macOS <code>.dmg</code>는 Apple Developer ID 공증을 마쳤으며 Windows는 SignPath Foundation 무료 코드 서명 인증서 적용을 승인받았다.</li>
              <li><strong>구독형 멀티모달 SaaS의 해자 잠식:</strong> OpenAI Plus, Midjourney, Runway, Cursor를 따로 구독하면 월 수십만 원이 빠져나간다. 로컬 하드웨어 사양이 받쳐주는 크리에이터와 개발자에게 <code>Locally Uncensored</code>는 월 구독료 0원의 단일 대안을 제시하며, 개발팀은 자체 서버 비용이 드는 클라우드 GPU 모드(LU Cloud)에서만 선택적 과금을 받는 깔끔한 하이브리드 구조를 정착시켰다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "터미널을 열어보세요"라는 문장이 사라질 때 비로소 로컬 AI가 시작된다
            </h3>
            <p>
              훌륭한 오픈소스 모델이 매일 쏟아져도, Docker Compose와 CUDA 버전 충돌 앞에서 일반 창작자는 결국 월 20달러짜리 클라우드 결제 버튼을 누르게 된다.
            </p>
            <p>
              <strong><code>PurpleDoubleD/locally-uncensored</code></strong>는 그 장벽을 데스크톱 아이콘 하나 뒤로 숨겼다. <strong>네트워크 케이블을 뽑아도 채팅하고 그림을 그리고 영상을 만들고 코드를 고칠 수 있는 완성형 AI 스튜디오</strong>가 드디어 '클릭 한 번'의 영역으로 들어왔다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Locally+Uncensored+local+AI+studio+desktop" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://locallyuncensored.com" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (locallyuncensored.com)
              </a>
              <a href="https://github.com/PurpleDoubleD/locally-uncensored" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
