# -*- coding: utf-8 -*-
# Story 5: quanliew28/baremetal.llm (Early Rocket - Rust no_std Kernel Booting a Phone Straight into an LLM)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 5] quanliew28/baremetal.llm : EARLY ROCKET          -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_baremetal_llm_dec23.jpg" alt="baremetal.llm Rust no_std Phone LLM Kernel Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="rocket" style="width:12px;height:12px;fill:#fff;"></i> EARLY ROCKET #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 공개 18.8시간 · ★36 (Apache-2.0) · 26.5 tok/s 실기기 검증</span>
              <span class="platform-tag">Rust (no_std) + AArch64 NEON / Bare-Metal Kernel</span>
              <span class="platform-tag">quanliew28 / baremetal.llm</span>
            </div>

            <h2 class="article-headline">
              "운영체제를 통째로 지워도 스마트폰은 생각한다" : 안드로이드·리눅스 없이 Rust <code>no_std</code> 커널로 폰에서 LLM을 직구동한 <code>baremetal.llm</code>
            </h2>
            <p class="article-snippet">
              스마트폰에서 로컬 AI 모델이 첫 단어를 내뱉기 전에 기기는 수천만 줄짜리 안드로이드와 리눅스 커널, 백그라운드 서비스라는 거대한 짐을 먼저 짊어져야 합니다. 공개 18.8시간 만에 화제를 모은 <strong><code>quanliew28/baremetal.llm</code></strong>(<code>0.1.0-alpha.1</code>)은 운영체제와 <code>libc</code>를 아예 없애고 USB를 통해 RAM으로 부팅하는 순수 Rust <code>no_std</code> 커널을 깎아, 실제 POCO F3 8코어에서 <strong>Qwen3.5 0.8B를 26.5 tok/s(최고 65.5°C, 10분간 오답 토큰 0건)</strong>로 돌려 버렸습니다.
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
              <i data-lucide="flame"></i> 1. 리드: Android를 건드리지 않고 RAM 위로 올라탄 '생각만 하는 커널'
            </h3>
            <p>
              USB-C 케이블로 PC와 연결된 샤오미 POCO F3(스냅드래곤 870, 코드명 <code>alioth</code>)의 전원이 켜진다. 하지만 화면에 나타나는 것은 안드로이드 로고도, 리눅스 펭귄도 아니다. 1차 부트 진단 컬러 바가 스쳐 지나간 직후, 에메랄드빛 인광(Phosphor Green) 터미널 채팅 화면과 가상 키보드가 부트로더의 프레임버퍼 위에 직접 그려진다. 리눅스도, 안드로이드도, 심지어 C 표준 라이브러리(<code>libc</code>)조차 존재하지 않는 상태에서 CPU 8개 코어가 전부 깨어나 <code>Qwen3.5 0.8B</code> 모델을 돌리기 시작한 것이다.
            </p>
            <p>
              더 놀라운 점은 안전성이다. <strong><code>quanliew28/baremetal.llm</code></strong>은 스마트폰 내장 스토리지에 단 1바이트도 쓰지 않고 오직 <code>fastboot boot</code> 명령으로 RAM 위에만 커널을 얹는다. 전원 버튼을 길게 누르면 커널은 흔적도 없이 증발하고 원래 쓰던 안드로이드가 그대로 돌아온다. 12월 22일 공개된 지 <strong>18.8시간</strong> 만에 극초기 알파(<code>0.1.0-alpha.1</code>)임에도 시스템 해커들의 시선을 단숨에 사로잡은 이유는, "만약 운영체제라는 중간층을 완전히 떼어내면 실리콘이 무엇을 할 수 있는가"라는 근원적 질문을 실제 폰 실측 데이터로 증명했기 때문이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신의 폰은 AI 모델이 단 한 마디를 내뱉기도 전에 거대한 운영체제 전체를 먼저 실행한다. 우리는 그 전부를 걷어내면 무슨 일이 벌어지는지 알고 싶었다. 그래서 단 하나의 임무—'생각하는 것(think)'—만 수행하는 Rust 커널을 만들었다.</strong>"
              </p>
              <small>— quanliew28/baremetal.llm 프로젝트 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: <code>llama.cpp</code>를 추월한 응답 생성 속도와 투명한 10분 과열 테스트
            </h3>
            <p>
              보통 베어메탈 프로젝트들은 "부팅에 성공했다" 수준에서 끝나기 쉽지만, <code>baremetal.llm</code>은 공학적 엄밀함이 남다르다. 이 프로젝트는 단일 추론 코어(<code>crates/inference-core</code>)와 휴대 가능한 스칼라·AArch64 NEON/dot-product 커널(<code>backends/</code>)을 <strong>베어메탈 커널</strong>, <strong>Android JNI 앱</strong>, <strong>QEMU 에뮬레이터</strong>, <strong>호스트 CLI(<code>bmllm</code>)</strong> 4곳에서 똑같이 공유하며, 양자화 커널의 출력이 스칼라 레퍼런스와 비트 단위로(bit-identical) 일치하도록 테스트한다.
            </p>
            <p>
              2026년 12월 20일 POCO F3 실기기 측정 결과는 그 성능을 실증한다. 안드로이드 4스레드(512토큰 프롬프트) 동일 조건 비교에서 <code>Qwen3.5 0.8B Q4_K_M</code> 응답 생성(Decode) 속도는 <strong><code>35.7 tok/s</code></strong>로 같은 폰에서 빌드한 <code>llama.cpp</code>(커밋 <code>5f5aa6d</code>, <code>33.5 tok/s</code>)를 소폭 앞질렀고(프롬프트 읽기는 <code>144.7 tok/s</code> vs <code>156.4 tok/s</code>), <code>SmolLM2 135M Q8_0</code> 프롬프트 처리 속도는 <strong><code>752.5 tok/s</code></strong>를 찍었다. OS 없는 순수 베어메탈 모드에서 8코어 고정 클럭과 온도 상한을 걸고 돌린 <strong>10분 연속 구동</strong>에서도 평균 <strong><code>26.5 tok/s</code></strong>, 최고 온도 <strong><code>65.5 °C</code></strong>, <strong>오답 토큰 0건</strong>을 완주했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 4계층 크로스 타깃 엔진 · 3중 안전장치(Watchdog) · GGUF 직독
            </h3>
            <p>
              <code>baremetal.llm</code>은 OS 서비스 없이 하드웨어 위에서 직접 LLM을 돌리기 위해 다음 3가지 저수준 메커니즘을 구축했다:
            </p>
            <ul>
              <li><strong>1) <code>no_std</code> Rust 추론 코어 &amp; NEON 커널:</strong> 동적 할당과 표준 OS API 없이 순수 Rust <code>crates/inference-core</code>가 GGUF 파싱, 토크나이저, 하이브리드 DeltaNet+Attention(<code>Qwen3.5 0.8B</code>) 및 Llama 계열(<code>SmolLM2 135M</code>, <code>TinyLlama 1.1B</code>, <code>TinyStories 15M/260K</code>)을 직접 실행하며, ARMv8.2 dot-product NEON 명령어로 행렬 곱을 가속한다.</li>
              <li><strong>2) 3중 락업 방지 페일세이프 (Failsafe):</strong> OS가 없기 때문에 무한 루프나 과열 시 폰이 멈출 위험을 막으려 이미지 빌더가 <code>bmllm.failsafe=reset</code>, <code>bmllm.deadline</code>, <code>bmllm.wdt=on</code>(하드웨어 워치독) 3종 안전장치를 필수 강제한다. 실제로 패닉·무한루프·행(Hang) 훈련 시 사람의 개입 없이 기기가 자동 리셋되어 안드로이드로 안전 복귀함을 실기기 검증했다.</li>
              <li><strong>3) 4중 실행 타깃 &amp; QEMU 검증:</strong> <code>fastboot boot</code>를 통한 실기기 RAM 부팅 외에, 폰이 없는 개발자도 <code>tools/qemu-infer.sh</code> 명령 한 줄이면 <code>qemu-system-aarch64</code> 위에서 동일한 베어메탈 커널과 가상 입력(virtio input)을 즉시 부팅해 볼 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">baremetal.llm 무(無)운영체제 추론 커널 &amp; 4-Target 공유 아키텍처</span>
                <span class="schematic-badge">fastboot RAM Boot · Rust no_std + AArch64 NEON · Hardware Watchdog</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. RAM Boot &amp; Failsafe</div>
                  <div class="schematic-desc">
                    <strong>스토리지 무접촉 RAM 로딩</strong><br>
                    <code>fastboot boot</code>로 부팅 이미지 주입<br>
                    하드웨어 WDT·열 폭주 차단기 내장
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Rust <code>no_std</code> + NEON</div>
                  <div class="schematic-desc">
                    <strong>8코어 직결 GGUF 추론 엔진</strong><br>
                    OS·libc 없이 Qwen3.5·SmolLM2 구동<br>
                    스칼라 대비 비트 일치 NEON 커널
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Framebuffer UI / 4 Targets</div>
                  <div class="schematic-desc">
                    <strong>부트로더 화면 직접 렌더링</strong><br>
                    USB 시리얼/터치 · Phosphor 채팅 UI<br>
                    동일 코어로 Android·CLI·QEMU 공용
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="smartphone" class="showcase-icon"></i>
                <span class="showcase-title">실제 화면 비교 — 베어메탈 커널 프레임버퍼 UI(좌) &amp; 동일 엔진 Android 앱(우)</span>
              </div>
              <img src="../assets/images/demo_baremetal_llm_dec23.png" alt="baremetal.llm bare-metal kernel framebuffer chat UI and Android app screenshot" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/quanliew28/baremetal.llm에 공개된 UI 스크린샷. 왼쪽은 OS 없이 부트로더 프레임버퍼 위에 직접 그린 인광 그린(Phosphor Green) 베어메탈 채팅·성능 모니터 화면, 오른쪽은 동일한 Rust <code>inference-core</code>를 JNI로 감싼 안드로이드 앱 화면이다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 산업적 함의 &amp; 한계: "AI 칩을 위한 전용 미니멀 하이퍼바이저의 맹아"
            </h3>
            <p>
              저자 역시 과장을 철저히 경계한다. 현재 베어메탈 모드는 부트로더가 잠금 해제된 POCO F3(<code>alioth</code>) 단 1개 기종만 공식 지원하며, GPU/NPU 가속 없이 CPU 전용으로 동작하고 터치 드라이버도 변경 후 재검증이 필요한 <code>alpha</code> 연구 프로젝트임을 솔직히 밝히고 있다.
            </p>
            <ul>
              <li><strong>"AI 어플레이언스(Appliance)"라는 미래:</strong> 그럼에도 이 실험이 전 세계 커널·AI 엔지니어들에게 강렬한 전율을 준 이유는 분명하다. 낡은 스마트폰이나 엣지 보드가 수십 GB의 범용 OS 업데이트에 치이는 대신, 부팅 1초 만에 특정 언어·비전 모델 하나만 전담 실행하는 <strong>단일 목적 추론 커널(Inference Unikernel)</strong>의 가능성을 실측으로 증명했기 때문이다.</li>
              <li><strong>투명한 검증 문화:</strong> 파일 라벨링 버그까지 <code>EVIDENCE-ERRATA.md</code>에 스스로 기록하고, 모든 수치마다 "실기기/에뮬레이터/호스트 중 어디서 쟀는가"를 명시한 태도는 AI 벤치마크 인플레 시대에 귀감이 된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 소프트웨어가 가벼워질수록 실리콘의 본질은 선명해진다
            </h3>
            <p>
              우리는 오랫동안 컴퓨터가 느려지면 더 비싼 칩을 사야 한다고 믿어 왔지만, 때로는 칩 위에 쌓아 올린 거대한 소프트웨어 층을 한 겹 걷어내는 것만으로도 완전히 다른 기계가 태어난다.
            </p>
            <p>
              운영체제의 무덤 위에서 26.5 tok/s의 속도로 깨어난 <strong><code>baremetal.llm</code></strong>은, 미래의 온디바이스 AI가 거대한 OS의 부속 앱이 아니라 실리콘과 직접 대화하는 순수한 커널 그 자체가 될 수도 있음을 보여준 대담한 신호탄이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=baremetal.llm+Rust+no_std+smartphone+LLM" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/quanliew28/baremetal.llm" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
