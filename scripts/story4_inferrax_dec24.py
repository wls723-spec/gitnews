# -*- coding: utf-8 -*-
# Story 4: erfanzar/inferrax (Pure Rust + Metal 4.1 95B MoE Engine on Apple Silicon)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 4] erfanzar/inferrax : RUST + METAL 4.1 LLM ENGINE  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_inferrax_dec24.jpg" alt="Inferrax Rust Metal 4.1 Selective MoE Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> APPLE SILICON #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 공개 23.5h · ★313 (13.34★/h · MIT) + Show HN 287점</span>
              <span class="platform-tag">Rust + Metal 4.1 NAX / MoE Inference</span>
              <span class="platform-tag">erfanzar / inferrax</span>
            </div>

            <h2 class="article-headline">
              "Python도 MLX도 `llama.cpp`도 버렸다" : 23 GiB 맥북 RAM 위에서 95B MoE 모델을 91 tok/s로 돌리는 순수 Rust + Metal 4.1 엔진 <code>Inferrax</code>
            </h2>
            <p class="article-snippet">
              46.55 GiB짜리 <code>Mistral Large 5 95B-A7B</code> 모델을 Apple MLX로 올리면 42.6 GiB RAM을 먹어치우고 5.2 GiB 스왑까지 터지지만, 오늘 공개 23.5시간 만에 GitHub <strong>★313</strong>과 Hacker News <strong>287점</strong>을 동시 석권한 <strong><code>erfanzar/inferrax</code></strong>는 매 토큰마다 실제 활성되는 10/512개 전문가(1.95%)만 SSD에서 선택 스트리밍해 <strong>23.19 GiB RAM(스왑 0 B)</strong>에 <strong>91.1 tok/s</strong>(MLX 대비 1.55배), <code>Qwen4-35B-A3B</code>는 DFlash2 적용 시 <strong>274.9 tok/s</strong>를 찍어냈습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 36 GiB M5 Pro 맥북이 95B 모델 앞에서 멈춰 서지 않는 날이 오다
            </h3>
            <p>
              애플 실리콘 맥북으로 거대 MoE(Mixture-of-Experts) 모델을 돌려 본 엔지니어라면 누구나 같은 좌절을 겪는다. 디스크 용량이 46.55 GiB인 <code>Mistral-Large-5-95B-A7B</code> 같은 모델을 기존 Apple MLX(<code>mlx 0.32.5</code>)로 불러오면, 전체 가중치가 통합 메모리에 걸리며 순식간에 <strong>42.62 GiB</strong>를 점유한다. 64 GiB M5 Max에서도 macOS 스왑 <strong>5.20 GiB</strong>가 발생하며 속도가 58.8 tok/s로 주저앉고, 32~36 GiB M5 Pro에서는 아예 GPU 유선 메모리 한계(~27 GiB)를 넘어 OOM으로 뻗어 버린다.
            </p>
            <p>
              오늘 Hacker News(<code>Show HN</code> 287점·81댓글)와 GitHub 신규 급상승 차트를 동시에 뒤흔든 <strong><code>erfanzar/inferrax</code></strong>(v0.1.0, MIT)는 그 통념을 단숨에 부쉈다. Python 인터프리터도, Apple MLX 런타임도, <code>llama.cpp</code>도 없이 순수 <strong>Rust + 네이티브 Metal Shading Language(Metal 4.1 NAX <code>tensor_ops::matmul2d</code>) + 얇은 Objective-C 브리지</strong>만으로 MLX SafeTensors 체크포인트를 읽기 전용 <code>mmap</code>으로 직접 읽어, <strong>36 GiB 맥북 프로의 안전선 안쪽인 23.19 GiB RAM</strong>에 95B 모델을 올리고도 오히려 <strong>1.55배 더 빠른 91.1 tok/s</strong>를 뿜어낸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>95B-A7B MoE 모델은 512개 전문가 중 매 토큰 고작 10개(1.95%)만 활성화된다. 실제 세션에서는 가중치의 절반 이상이 SSD를 떠날 필요조차 없다. Inferrax는 Python과 MLX 런타임 없이 순수 Rust와 Metal 4.1로 0 B 스왑을 달성했다.</strong>"
              </p>
              <small>— erfanzar/inferrax 공식 벤치마크 및 Show HN 저자 코멘트</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "왜 남들이 42.6 GiB를 쓸 때 23.19 GiB로 1.55배 빨라지는가"
            </h3>
            <p>
              기존 로컬 추론 런타임들은 SafeTensors를 메모리에 통째로 올리거나 OS 페이지 폴트(mmap fault)에 무작정 의존해 왔다. 문제는 OS 커널이 어떤 전문가(Expert)가 다음 토큰에 쓰일지 모르기 때문에 GPU 메모리 압박 시 엉뚱한 페이지를 스왑아웃(Swap thrashing)시킨다는 점이다.
            </p>
            <p>
              <code>inferrax</code>가 Apple M5 Max(40코어 GPU, macOS 27.3, Metal 4.1)에서 공개한 <code>BENCHMARKS.md</code> 수치는 하드웨어 친화적 설계가 얼마나 큰 격차를 만드는지 증명한다. <code>Mistral 5 95B-A7B</code> 기준 19 GiB 슬랩 상한 프로필에서 총 물리 메모리 <strong>23.19 GiB(스왑 0.00 GiB)</strong>로 <strong>91.1 tok/s</strong>를 찍었고, 28 GiB 풀 웜 프로필에서는 <strong>160.1 tok/s</strong>(MLX 대비 <strong>2.72배</strong>)를 기록했다. <code>Qwen4-35B-A3B</code>(4-bit MoE)에서는 일반 그리디 디코딩만으로 <strong>182.8 tok/s</strong>(MLX 81.5 tok/s 대비 2.2배), MXFP4 <code>DFlash2</code> 추측 디코딩 결합 시 <strong>274.9 tok/s</strong>(LM Studio Splash 대비도 앞선 3.37배 속도)와 비트 단위 100% 일치 패리티를 검증했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 라우트-온리 프리필 · SLRU GPU 슬랩 풀 · Metal 4.1 NAX + DFlash2
            </h3>
            <p>
              <code>inferrax</code>가 스왑 제로와 압도적 처리량을 동시에 잡아낸 4단계 엔진 파이프라인은 다음과 같다:
            </p>
            <ul>
              <li><strong>1) 비공유 라우터 프리필 &amp; 중첩 스토리지 I/O:</strong> 라우팅되지 않는 공유 가중치만 로드 시점에 <code>MXFP4</code>/<code>NVFP4</code>로 재양자화해 RAM 점유를 <code>4.31 GiB &rarr; 2.27 GiB</code>로 절반 가까이 줄인다. 프리필 단계에서 ~0.8ms 만에 Metal 라우터가 필요한 <code>top_k</code> 전문가 ID만 먼저 뽑아내면, GPU 어텐션과 공유 FFN이 연산되는 동안 백그라운드 스레드가 빠진 전문가만 SSD에서 병렬로 읽어 들인다.</li>
              <li><strong>2) 하드 바운드 SLRU GPU 슬랩 풀:</strong> 고정 크기 Metal 슬랩(<code>src/experts.rs</code>) 위에 SLRU(Segmented LRU) 캐시를 올려, 자주 호출되는 핫 전문가는 GPU에 고정하고 일회성 프리필 스캔 데이터는 스왑을 건드리지 않고 깔끔히 퇴거시킨다. 12 GiB 극한 상한(<code>16.08 GiB</code> 총 RAM @ 25.5 tok/s)에서도 OOM 없이 우아하게 감속한다.</li>
              <li><strong>3) Metal 4.1 NAX &amp; 단일 커맨드 버퍼 + 추측 디코딩:</strong> M5에서는 <code>quant_nax_hyb_128x64</code> NAX <code>tensor_ops::matmul2d</code> 커널을 자동 활성화하고(M3/M4에서는 Metal 3 <code>simdgroup_matrix</code>로 폴백), 4-row SIMD <code>quant_simt_q512</code> 디코드와 <code>DFlash2</code>(적응형 Dinkelbach 깊이 조절) 또는 네이티브 <code>MTP</code> 검증을 단일 커맨드 버퍼에 묶어 연산 간 동기화 지연을 제거했다.</li>
              <li><strong>4) 무의존 OpenAI/Anthropic 서버 &amp; 점자 HUD:</strong> <code>ANTHROPIC_BASE_URL=http://127.0.0.1:8085 claude</code> 명령 한 줄로 Claude Code를 직결할 수 있는 <code>/v1/messages</code> 및 <code>/v1/chat/completions</code> SSE 서버, 롤링 프리픽스 캐시, 24비트 TrueColor 점자(Braille) 터미널 텔레메트리 HUD까지 단일 Rust 바이너리에 내장했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Inferrax 선택적 MoE 슬랩 상주 &amp; Metal 4.1 NAX 추론 파이프라인</span>
                <span class="schematic-badge">Zero-Python · mmap SafeTensors · SLRU Slab Pool · DFlash2/MTP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Zero-Copy mmap &amp; Router</div>
                  <div class="schematic-desc">
                    <strong>SafeTensors 읽기 전용 매핑</strong><br>
                    공유 가중치 MXFP4 온로드 압축<br>
                    0.8ms 라우터로 활성 1.95% 전문가 선별
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Bounded SLRU &amp; Metal 4.1</div>
                  <div class="schematic-desc">
                    <strong>스왑 0 B 하드 바운드 GPU 슬랩</strong><br>
                    어텐션 연산과 누락 전문가 SSD I/O 중첩<br>
                    NAX <code>matmul2d</code> &amp; 4-row SIMD 디코드
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. DFlash2 &amp; Local API Deck</div>
                  <div class="schematic-desc">
                    <strong>무대기 롤백 추측 검증 (275 tok/s)</strong><br>
                    <code>/v1/messages</code> Claude Code 직결<br>
                    실시간 TrueColor 점자 텔레메트리 HUD
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="terminal" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 실구동 HUD — github.com/erfanzar/inferrax</span>
              </div>
              <img src="../assets/images/demo_inferrax_dec24.png" alt="Inferrax Rust Metal 4.1 live terminal telemetry HUD and benchmark showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/erfanzar/inferrax 공식 저장소에 공개된 <code>inferrax serve</code> 실시간 점자(Braille) 신경망 텔레메트리 HUD 화면. 처리량 파형(tok/s), 통합 메모리 점유율, SLRU 슬랩 캐시 히트율, 스트리밍 요청 상태를 터미널에서 즉시 모니터링한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 분기점: 128GB 맥 스튜디오 강제 구매 시대의 균열
            </h3>
            <p>
              지금까지 70B~100B급 오픈웨이트 MoE 모델을 로컬에서 쾌적하게 돌리려면 96GB~192GB RAM을 탑재한 고가의 Mac Studio나 M Max 최고 사양 기종으로 강제 업그레이드해야만 했다. 애플의 메모리 증설 가격 구조를 감안하면, MoE 모델의 희소성(Sparsity)을 살리지 못하는 풀-로드 방식은 사용자에게 수백만 원의 추가 하드웨어 비용을 전가해 온 셈이다.
            </p>
            <ul>
              <li><strong>32~36 GiB 노트북의 프론티어 해방:</strong> <code>inferrax</code>는 100B급 MoE 모델을 일반 개발자의 36 GiB M Pro 노트북 메모리 안쪽으로 끌어내림으로써, "로컬 코딩 에이전트(Claude Code 호환 API 포함)를 돌리기 위해 클라우드 API 종량제를 내거나 128GB 데스크톱을 사야 했던" 양자택일을 깨뜨렸다.</li>
              <li><strong>의존성 제로 단일 바이너리:</strong> 거대한 Conda/Python 가상환경이나 C++ 툴체인 충돌 없이 <code>cargo build --release --locked</code> 하나로 끝나는 점 역시 macOS 개발자 도구 생태계에서 강력한 확산 동력이 된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 쓰지도 않을 98%의 뉴런을 왜 RAM에 올려두고 있었는가
            </h3>
            <p>
              MoE 아키텍처의 본질은 "거대한 지식을 디스크에 두되, 매 순간 꼭 필요한 2%의 전문가만 깨워 계산한다"는 효율에 있다. 그럼에도 우리는 오랫동안 100%를 메모리에 올려놓고 RAM 부족을 탓해 왔다.
            </p>
            <p>
              오늘 첫 공개(<code>v0.1.0</code>)와 동시에 Apple MLX의 속도와 메모리 한계를 모두 앞질러 버린 <strong><code>Inferrax</code></strong>는 로컬 LLM 시대의 진짜 병목이 '모델 크기'가 아니라 '런타임의 게으름'이었음을 증명하고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=inferrax+Rust+Metal+Apple+Silicon+LLM" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/erfanzar/inferrax" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
