# -*- coding: utf-8 -*-
# Story 4: antirez/ds4 (TRENDING GENERAL DAILY)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] antirez/ds4 : TRENDING GENERAL DAILY              -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_ds4_dec21.jpg" alt="DwarfStar antirez/ds4 Pure C Local LLM Inference Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> SYSTEMS LEGEND</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 오늘 ★202 (총 ★25,036 · 포크 2,458) · MIT</span>
              <span class="platform-tag">Pure C / Metal · CUDA · ROCm</span>
              <span class="platform-tag">antirez / ds4</span>
            </div>

            <h2 class="main-headline article-headline">
              "Redis의 창시자가 다시 순수 C를 잡았다" : 맥북과 SSD 스트리밍으로 프론티어 모델 굴리는 로컬 엔진 <code>DwarfStar</code>
            </h2>

            <div class="article-subheadline">
              범용성을 버리고 <code>DeepSeek V4·V4.1 Flash</code>·<code>Mistral 5</code>·<code>GLM 5.3</code>·<code>Qwen4-35B</code>에만 극한 최적화 — RDMA 2대 병렬, Ada L40S 8카드 126 t/s, 자체 네이티브 코딩 에이전트 <code>ds4-agent</code>까지 단일 C 코드베이스에 통합
            </div>
            <p class="article-snippet">
              Redis를 만든 전설적 시스템 프로그래머 살바토레 산필리포(<code>antirez</code>)가 이번엔 로컬 LLM 추론 엔진의 정석을 새로 쓰고 있습니다. 오늘 GitHub 종합 트렌딩(<strong>+202스타</strong>, 총 <strong>25,036스타</strong>)에 오른 <strong><code>antirez/ds4</code>(DwarfStar)</strong>는 모든 모델을 다 돌리려는 범용성을 의도적으로 버리고, 개인이 실제로 소유할 수 있는 맥북·DGX Spark·Strix Halo·멀티 CUDA 머신에서 <strong>DeepSeek V4.1 Flash, Mistral 5 Nano/Flash, GLM 5.3, Qwen3.8 Flash Next</strong>를 최고 속도로 굴리는 순수 C 엔진입니다. 램이 부족해도 NVMe SSD 스트리밍으로 초대형 모델을 실행하는 실전 지향 설계로 열광적인 지지를 얻고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: "사람들이 실제로 소유할 수 있는 하드웨어에서, 진짜 쓸 만한 모델을 최고 속도로"
            </h3>
            <p>
              수백 개의 모델을 지원하는 범용 추론 프레임워크들은 편리하지만, 새로운 MoE(전문가 혼합) 아키텍처나 초거대 n-gram·Engram 테이블을 갖춘 신형 모델이 나올 때마다 추상화 계층의 무게 때문에 제 성능을 뽑아내기까지 오랜 시간이 걸린다. 그 틈을 뚫고 Redis의 창시자 살바토레 산필리포(<code>antirez</code>)가 정반대의 철학으로 무장한 <strong><code>DwarfStar (ds4)</code></strong>를 밀어붙이고 있다.
            </p>
            <p>
              그의 원칙은 Redis 시절과 똑같이 냉철하고 실용적이다: <strong>"의도적으로 좁게(Deliberately narrow), 그러나 끝까지 통합된 형태로."</strong> <code>ds4.c</code>는 무거운 GGML 라이브러리에 링크하지 않는 독립 C 코드베이스로, <strong>Apple Metal</strong>(64~128GB 맥북), <strong>NVIDIA CUDA</strong>(DGX Spark 및 Ada Lovelace L40S 멀티 GPU), <strong>AMD ROCm</strong>(Framework Desktop 등 Strix Halo) 위에서 DeepSeek V4/V4.1 Flash(비전 포함), Mistral 5 Nano/Flash, GLM 5.2/5.3, Qwen3.8 Flash Next, Qwen4-35B-A3B 같은 최정상 오픈웨이트 모델만 핀셋처럼 골라 한계까지 가속한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>이 소프트웨어는 AI 코딩 에이전트의 강력한 도움과 인간이 주도하는 아이디어·테스트·디버깅으로 개발되었다.</strong> 특정 하드웨어 구성을 가진 사용자라면 코딩 에이전트에게 직접 이 좁고 명확한 C 코드를 열어 최대 프리필과 생성 속도를 뽑아내라고 지시할 수 있다."
              </p>
              <small>— Salvatore Sanfilippo (antirez), DwarfStar README 'AI full disclosure' 및 설계 철학 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 137GB 모델의 95GB n-gram 테이블을 램이 아닌 SSD에 둔 채 79 tok/s를 뽑는 발상
            </h3>
            <p>
              지난주 <code>Mistral 5 Nano &amp; Flash</code>와 <code>DeepSeek V4.1 Flash</code>가 연달아 공개되면서, 이제 로컬 개발자들의 최대 관심사는 "수십 조 원짜리 클라우드 API가 아니라 내 책상 위 맥 스튜디오나 128GB 노트북, RTX 서버에서 이 괴물 모델들을 어떻게 실용 속도로 돌리는가"로 쏠렸다.
            </p>
            <p>
              <code>DwarfStar</code>의 답변은 <strong>라우팅 전문가(Routed Expert)의 공격적 양자화와 거대 n-gram/Engram 테이블의 SSD 직접 스트리밍</strong>이다. 예컨대 <code>Qwen3.8 Flash Next</code>(Q2)는 본체 가중치 <code>41.73 GiB</code>만 64GB Mac 메모리에 올리고, 나머지 <code>95.37 GiB</code>의 BF16 n-gram 테이블은 빠른 로컬 SSD에서 직접 읽어 들인다. <code>Qwen4-35B-A3B</code> Q4 버전 역시 62 GiB 중 38 GiB n-gram을 SSD에 둔 상태에서 투기적 디코딩(<code>--mtp</code>)을 켜면 <strong>M5 Max(40코어)에서 초당 79.3 토큰(C 코드 프롬프트는 105 tok/s)</strong>, DGX Spark에서 40.5 tok/s를 찍는다. 8장의 L40S CUDA 서버에서는 16개 동시 세션 합산 <strong>126 tok/s</strong>를 달성했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 추론 엔진·디스크 KV 캐시·네이티브 코딩 에이전트의 수직 통합
            </h3>
            <p>
              DwarfStar가 단순히 모델 추론기(<code>./ds4</code>) 하나만 던져주는 대신 전체 스택을 한 묶음으로 테스트·배포하는 이유는 다음과 같다:
            </p>
            <ul>
              <li><strong>1) 모델 로드·프롬프트·KV 상태·HTTP 서버·코딩 에이전트 일체형 검증:</strong> <code>ds4</code> CLI, <code>ds4-server</code>(OpenAI 호환 API로 Pi·OpenCode·Codex·Claude Code 연결), 자체 에이전트 <code>ds4-agent</code>, 회귀 평가기 <code>ds4-eval</code>이 하나의 리포지토리에서 통합 테스트된다. 특히 <code>ds4-agent</code>는 HTTP 서버를 거치지 않고 토큰 히스토리와 라이브 KV 상태를 직접 쥐고 돌아가며 <code>~/.ds4/kvcache</code>에 스냅샷을 저장(<code>/save</code>·<code>/switch</code>)해 프리필 재계산 없이 대화를 재개한다.</li>
              <li><strong>2) SSD 스트리밍 &amp; RDMA 2대 텐서 병렬(TP):</strong> RAM이 넉넉하지 않은 머신은 SSD 스트리밍으로 GLM 5.x나 DeepSeek V4.1 Q2/Q4를 구동하고, 128GB Mac 두 대를 RDMA 케이블로 직결하거나 파이프라인 병렬로 엮어 합산 RAM으로 4비트 DeepSeek Flash를 돌린다.</li>
              <li><strong>3) 추론 깊이 제어·활성 스티어링·자동 챗 로그 검색:</strong> DeepSeek V4.1용 <code>--think-level 0~100</code>(추론 예산 미세 제어), FFN 스티어링 벡터 강도를 32토큰에 걸쳐 서서히 끄는 <code>--dir-steering-fade 32</code>, 대화 압축 뒤에도 원본 라인을 <code>grep</code>으로 되찾는 <code>~/.ds4/chatlogs/</code> 설계까지 엔지니어 특유의 디테일이 빛난다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">DwarfStar (antirez/ds4) 순수 C 로컬 프론티어 추론 &amp; 에이전트 스택</span>
                <span class="schematic-badge">Pure C · Metal / CUDA / ROCm · SSD Streaming · RDMA TP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Hybrid Memory &amp; SSD Tier</div>
                  <div class="schematic-desc">
                    <strong>고빈도 가중치(VRAM/RAM) + NVMe</strong><br>
                    95GB n-gram · Engram 테이블 SSD 직독<br>
                    공격적 전문가 양자화 + 압축 KV 캐시
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Native Multi-Backend Kernel</div>
                  <div class="schematic-desc">
                    <strong>Metal · DGX Spark CUDA · Strix ROCm</strong><br>
                    <code>--mtp</code> 투기적 디코딩 (최대 105 tok/s)<br>
                    2대 Mac RDMA 텐서 병렬 &amp; Ada L40S 지원
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Integrated Agent &amp; QA</div>
                  <div class="schematic-desc">
                    <strong><code>ds4-agent</code> + <code>ds4-server</code> + <code>ds4-eval</code></strong><br>
                    <code>~/.ds4/kvcache</code> 상태 스냅샷 즉시 복구<br>
                    <code>--think-level</code> · FFN 스티어링 내장
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="gauge" class="showcase-icon"></i>
                <span class="showcase-title">공식 벤치마크 — Apple M5 Max (128GB RAM) 환경 DeepSeek V4 Flash Q2 처리량 측정</span>
              </div>
              <img src="../assets/images/demo_ds4_dec21.png" alt="DwarfStar M5 Max DeepSeek V4 Flash Q2 throughput benchmark chart" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/antirez/ds4 공식 저장소의 M5 Max 128GB 환경 DeepSeek V4 Flash Q2 스루풋 스윕(2048토큰 연속 프리필 · 128토큰 생성 기준) 및 프로젝트 문서 화면.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: "소프트웨어는 이제 에이전트가 고쳐 쓰는 레일(Rail)이다"
            </h3>
            <p>
              <code>antirez</code>는 README 한가운데에 개발자 사회에 묵직한 화두를 던지는 선언을 적어 놓았다. 오늘날 소프트웨어 배포 방식 자체가 AI로 인해 근본적으로 바뀌었다는 것이다. 이제 프로젝트가 세상 모든 하드웨어와 엣지 케이스를 미리 다 지원하려 애쓸 필요가 없다.
            </p>
            <ul>
              <li><strong>레일(Rail)로서의 오픈소스 코드:</strong> 명확하고 간결한 C 코드베이스로 텐서 병렬과 커널의 훌륭한 기준 구현만 보여주면, 특정 GPU 조합이나 새 모델을 원하는 사용자가 직접 코딩 에이전트에게 "내 장비에 맞게 프리필·생성 속도를 한계까지 올리고 QA를 돌려라"고 시켜 개인화된 최적화 버전을 만들어 낼 수 있다는 철학이다.</li>
              <li><strong>AI 개발 투명성과 GGML 생태계에 대한 경의:</strong> 산필리포는 DwarfStar가 AI 코딩 에이전트의 적극적 보조로 작성되었음을 숨기지 않고 명시하는 한편, <code>llama.cpp</code>와 게오르기 게르가노프(Georgi Gerganov) 등 GGML 기여자들이 닦아놓은 양자화 레이아웃과 커널 지식에 깊은 감사를 표하고 MIT 저작권 고지를 온전히 보존했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 거대한 클라우드 요금서 대신, 책상 위 실리콘이 내뿜는 조용한 열기
            </h3>
            <p>
              메모리 용량의 벽에 부딪혀 좌절할 때마다 시스템 엔지니어들은 디스크와 캐시, 그리고 불필요한 추상화를 덜어낸 C 코드에서 탈출구를 찾아왔다. <code>DwarfStar</code>는 Redis가 인메모리 데이터 시대를 열었던 것처럼, 개인의 노트북과 워크스테이션이 다시 AI 주권의 본거지로 돌아올 수 있음을 증명하고 있다.
            </p>
            <p>
              오늘 당신의 Mac이나 로컬 GPU 머신 위에서, API 키도 검열도 없이 오직 당신만의 속도로 숨 쉬는 <code>ds4-agent</code>를 한 번 깨워보는 것은 어떨까?
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=antirez+ds4+DwarfStar+local+LLM+inference" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/antirez/ds4" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
