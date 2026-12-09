# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-10 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

FULL_MINORS_SECTION = r"""
    <!-- ========================================================== -->
    <!-- [SECTION 9] 실시간 극초기 레이더 (마이너 브리핑 18선) -->
    <!-- ========================================================== -->
    <section class="minor-radar-section" id="minor-radar">
      <div class="minor-radar-header">
        <div class="minor-title-group">
          <span class="aggro-tag" style="background:#fef08a; border-color:#ca8a04; color:#854d0e;">⚡ 실시간 극초기 레이더</span>
          <h2 class="minor-section-title">갓 태어난 극초신성 &amp; 실시간 급상승 유망주 18선</h2>
        </div>
        <p class="minor-section-desc">
          직전 발행(12월 9일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: lxe/inference-optimization -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 47개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 15.67 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;성공 사례뿐 아니라 무엇이 왜 실패했는지까지 SQLite FTS5와 API로 정리한 LLM 추론 최적화 도감&quot; : Inference Techniques</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">lxe/inference-optimization — 커널·양자화·캐싱·추측 디코딩의 실측 조건과 실패 기록을 Markdown + FTS5 API로 제공 (CC0-1.0)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">에이전트가 <code>curl</code> 한 줄로 H200 워프 특화·추측 디코딩 트레이드오프를 조회하는 마크다운 퍼스트 지식 엔진</h3>
            <div class="minor-detail-subheadline">CC0-1.0 Public Domain · Markdown Source of Truth · SQLite FTS5 Index · Read-Only JSON API</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  vLLM·SGLang 커널 구현체와 논문마다 추론 최적화 기법이 쏟아지지만, 정작 "어떤 GPU와 배치 크기에서 실패했는가"에 대한 실전 데이터는 흩어져 있었습니다. 3시간 전 공개된 <strong><code>lxe/inference-optimization</code></strong>은 커널·양자화·KV 캐싱·추측 디코딩·서빙 스케줄링 기법과 실패 조건까지 마크다운 정본으로 묶어 <code>inference-optimization.lxe.co</code> 웹 브라우저와 읽기 전용 API로 즉시 개방했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[추론 지식 파이프라인]</strong> Markdown 기법·실측 조건 정본 &rarr; <strong>SQLite FTS5 인덱스</strong> 자동 빌드 &rarr; 하드웨어·모델·클래스별 <code>/api/techniques</code> 검색
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  CC0 퍼블릭 도메인으로 공개되어 커널 엔지니어는 물론 GPU 최적화 코딩 에이전트가 <code>AGENTS.md</code> 가이드에 따라 지식을 소비하고 PR로 환류할 수 있는 레퍼런스 역할을 하고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://inference-optimization.lxe.co/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 웹 라이브러리 탐색
              </a>
              <a href="https://github.com/lxe/inference-optimization" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: DeepNeuron/open-recursion -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 56개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 8.89 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;지배 없는 재귀적 지능 진화와 검증 가능한 과학적 협업 프로토콜&quot; : Open Recursion</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">DeepNeuron/open-recursion — 이기종 AI·인간 지능 간 과학적 무결성 검증 및 인식론적 주권을 탐구하는 오픈 리서치 프레임워크 (Apache-2.0)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">검증 가능한 재귀 자기개선과 인간-AI 공진화 거버넌스를 오픈 사이언스로 실험하는 이니셔티브</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Python · Verifiable Intelligence Evolution · Heterogeneous Agent Collaboration</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  자율 연구 에이전트가 가설을 세우고 스스로 아키텍처를 개선하는 '재귀적 자기개선'이 폐쇄형 랩 내부에서 논의되는 가운데, 6.3시간 전 공개된 <strong><code>DeepNeuron/open-recursion</code></strong>은 "지배와 배제 없는 재귀 지능(Yug-Cybera)"을 내걸고 이기종 에이전트 간 검증 가능한 과학적 협업과 아키텍처 탐색을 공개 프레임워크로 제안하며 빠르게 주목받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[검증형 진화 루프]</strong> 이기종 에이전트 가설·실험 생성 &rarr; <strong>부분 관측 편향 검증 &amp; 과학적 무결성 감사</strong> &rarr; 안전 경계 내 아키텍처 탐색
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순한 성능 벤치마크 자동화 스크립트를 넘어, 능력과 인센티브가 다른 다중 에이전트가 서로의 추론을 검증·감사하며 협력할 수 있는지 시험하는 오픈 사이언스 헌장 모델로 관심을 모으고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/DeepNeuron/open-recursion" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: 34306/LLM_TFT -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 74개 (포크 43)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.40 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;아이폰 A18 Pro GPU 위에서 게임을 동시에 돌리며 20~30 tok/s로 롤토체스 전술을 짜주는 610MB 경량 LLM&quot; : TFT-Qwen3-0.6B</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">34306/LLM_TFT — 프로 매치 40+판 데이터로 LoRA 파인튜닝해 라운드 JSON 전략을 출력하는 온디바이스 Qwen3-0.6B GGUF (Apache-2.0)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline"><code>&lt;think&gt;</code> 짧은 추론 후 150토큰 JSON으로 리롤·증강·배치 결정을 내리는 0.6B 실전 게임 코치</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Qwen3-0.6B LoRA / Q8_0 GGUF (610 MB) · llama.cpp On-Device · A18 Pro 40~50 tok/s</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  전략적 팀 전투(TFT) 세트 19의 실시간 준비 시간(약 30초) 동안 클라우드 거대 모델 API를 부르면 지연시간과 비용이 감당되지 않습니다. <strong><code>34306/LLM_TFT</code></strong>는 <code>Qwen3-0.6B</code>를 40판 이상의 프로 경기 기보로 LoRA 파인튜닝해 단 <strong>610MB</strong>짜리 <code>Q8_0 GGUF</code>로 경량화했고, 공개 10시간 만에 포크 43개와 74스타를 끌어모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[온디바이스 전술 루프]</strong> 라운드 상태 텍스트 입력 &rarr; <code>Qwen3-0.6B</code> <code>&lt;think&gt;</code> 추론 (A18 Pro 게임 병행 시 <strong>20~30 tok/s</strong>) &rarr; ~150토큰 <strong>JSON 전술 계획</strong> 출력
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  0.6B 초소형 모델도 도메인 특화 파인튜닝과 구조화 JSON 출력 계약을 결합하면 게임이 돌아가는 스마트폰 GPU 메모리 옆에서 실시간 의사결정 에이전트로 활약할 수 있음을 증명한 사례입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/34306/LLM_TFT" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: Misakago/langcore-live2d-studio -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 284개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 27.05 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;캐릭터 시트 1장을 Nano Banana 3로 47개 파츠 Live2D 리그로 쪼개 브라우저 WebGL2에서 바로 움직이다&quot; : LangCore Live2D Studio</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Misakago/langcore-live2d-studio — 상용 SDK 없는 WebGL2 Live2D · Physics3 물리 · 로컬 ARKit 52 얼굴 추적 및 Agent Skill 제공 (MIT)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">Cubism SDK 없이 순수 WebGL2와 AI 레이어 분해로 버튜버 리깅 장벽을 허문 오픈소스 스튜디오</h3>
            <div class="minor-detail-subheadline">TypeScript · Zero-SDK WebGL2 · 47-Part Nano Banana 3 Rig · Physics3 · Local ARKit 52 Tracking · Agent Skill</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Live2D 아바타를 만들려면 일러스트를 수십 개 파츠로 수작업 분리하고 상용 Cubism SDK 라이선스 제약 아래 리깅해야 했습니다. 10.5시간 전 등장한 <strong><code>Misakago/langcore-live2d-studio</code></strong>는 Nano Banana 3 기반 <strong>47파츠 픽셀 정렬 RGBA 분해</strong>와 SDK 없는 자체 WebGL2 렌더러, Physics3 물리 연산, 로컬 웹캠 ARKit 52 블렌드셰이프 추적을 브라우저에 올려 시간당 27스타 속도로 급상승했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[원시트 리깅 파이프라인]</strong> 캐릭터 시트 1장 &rarr; <strong>47개 RGBA 파츠</strong> 자동 정렬 분해 &rarr; Zero-SDK <strong>WebGL2 + Physics3</strong> &amp; 로컬 ARKit 52 트래킹
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>nb3-live2d-studio</code> 에이전트 스킬까지 저장소에 함께 담아, 코딩 에이전트나 크리에이터가 Cloudflare Workers 데모 환경과 동일한 파이프라인으로 자체 아바타를 5개 국어 UI에서 즉시 조립할 수 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://langcore-live2d-studio.togetherconsider.workers.dev" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 라이브 웹 데모
              </a>
              <a href="https://github.com/Misakago/langcore-live2d-studio" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: facebookresearch/universal-brain -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 332개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 13.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 24.59 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;EEG·MEG·iEEG·fMRI·fNIRS 5대 뇌신호 모달리티를 단일 파운데이션 모델로 통합한 Meta FAIR&quot; : Universal Brain Model</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">facebookresearch/universal-brain — 서로 다른 공간·시간 해상도의 뇌영상과 뇌파를 하나의 트랜스포머에 통합·오픈소스화 (MIT / Weights CC BY-NC)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">전기신호(EEG·MEG)와 혈류신호(fMRI·fNIRS)의 장벽을 허무는 Meta의 범용 뇌과학 파운데이션 모델</h3>
            <div class="minor-detail-subheadline">Meta FAIR · Code MIT / Weights CC BY-NC 4.0 · Hugging Face Weights · NeuralBench · Interactive Web Demo</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  지금까지 뇌과학 AI 모델은 밀리초 단위 뇌파(EEG)용 모델과 초 단위 3D 혈류 스캔(fMRI)용 모델이 완전히 따로 놀았습니다. Meta FAIR가 13.5시간 전 공개한 <strong><code>facebookresearch/universal-brain</code></strong>은 침습적 iEEG부터 비침습적 EEG·MEG·fMRI·fNIRS까지 5개 뇌 기록 모달리티를 단일 아키텍처로 통합 학습해 Hugging Face 가중치(<code>universal-brain-base</code>)와 <code>NeuralBench</code>를 전격 공개했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[통합 뇌신호 아키텍처]</strong> EEG · MEG · iEEG(고시간해상도) + fMRI · fNIRS(고공간해상도) &rarr; <strong>통합 시공간 토큰화</strong> &rarr; 단일 <code>Universal Brain Model</code> 추론
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  소규모 실험실 데이터만으로 고성능 모델을 학습하기 어려웠던 BCI(뇌-컴퓨터 인터페이스)와 신경과학 연구자들에게, 전이 학습 가능한 공통 뇌 표상 모델과 웹 데모(<code>aidemos.atmeta.com</code>)를 열었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://aidemos.atmeta.com/universal-brain/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Meta 공식 웹 데모
              </a>
              <a href="https://github.com/facebookresearch/universal-brain" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: marselnenaj/tachyon -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 207개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.29 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;JVM·OpenSearch 걷어내고 2MB Rust 바이너리 하나로 지구 전체 OSM 주소를 초당 3,250건 검색하다&quot; : Tachyon</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">marselnenaj/tachyon — 전 지구 9.57GiB mmap <code>.idx</code> 포맷으로 Photon API를 드롭인 대체하며 디스크 10.3배 절감·처리량 65배 폭증 (MIT)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">2GB RAM 초저사양 서버에서도 OOM 없이 초당 625건 지오코딩을 버티는 전용 <code>mmap</code> 검색 엔진</h3>
            <div class="minor-detail-subheadline">MIT License · 2 MB Single Rust Binary · Read-Only mmap .idx (9.57 GiB Planet) · Drop-in Photon API · 65x Throughput</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오픈소스 지오코더의 대명사 Photon이나 Pelias는 OpenSearch/Elasticsearch와 거대한 JVM 힙 메모리를 요구해 전 세계 데이터를 띄우려면 수십 GB RAM과 100GB 넘는 디스크가 필요했습니다. 10.2시간 전 공개된 <strong><code>marselnenaj/tachyon</code></strong>은 범용 역색인 대신 지오코딩 전용 읽기 전용 <code>mmap</code> 포맷을 설계해, 전 지구 OSM 데이터를 <strong>9.57 GiB</strong>로 압축하고 8GB RAM에서 초당 <strong>3,250 req/s</strong>(Photon 1.3.0 대비 65배 이상)를 찍어내며 단숨에 207스타를 돌파했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[초경량 지오코딩 엔진]</strong> OSM 국가별 <code>.idx</code> 읽기 전용 컴파일(9.57 GiB 전 지구) &rarr; JVM·DB 없는 <strong>2MB Rust 바이너리 <code>mmap</code></strong> &rarr; <strong>2GB RAM 625 req/s</strong> · Photon 드롭인 호환
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  오타, 악센트 누락, 다국어 혼합 입력, 역지오코딩까지 20,292건 품질 테스트에서 Photon을 앞질렀으며, 지도·물류 스타트업이 $10~20짜리 저가형 VPS 한 대로 전 세계 자체 주소 검색 API를 운영할 길을 열었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/marselnenaj/tachyon" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: larpcity/larpcity-neo (Xbox Series Compatibility Cluster) -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 196개 (+파생 3건)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.66 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;게임 파일 없이 사용자 보유 Xbox Series 타이틀을 PC·Mac에서 네이티브 실행&quot; : LarpCity Neo &amp; 호환 레이어 클러스터</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">larpcity/larpcity-neo — Rust 본진 <code>larpcity/larp</code>의 C++23 실험 재작성판 (Apple Silicon Metal 포팅 <code>WinMac</code>·CNF 빌드 통합, GPL-3.0)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">x86-64/D3D12 커널·시스템 서비스를 네이티브 API로 통역하는 콘솔 호환 레이어 생태계의 동시다발 확산</h3>
            <div class="minor-detail-subheadline">GPL-3.0 · C++23 + Rust · Windows D3D12 &amp; macOS Metal/Rosetta (<code>sahib453/WinMac</code> · <code>build-CNF-larp</code> 통합)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  사용자가 직접 보유한 Xbox Series 타이틀 파일을 Windows에서 네이티브로 실행하는 Rust 호환 레이어 <code>larpcity/larp</code>에 이어, 지난 26시간 사이 C++23 하이브리드 재작성판인 <strong><code>larpcity/larpcity-neo</code></strong>(★196)와 Apple Silicon Mac용 Metal/CrossOver Wine 백엔드 포팅 <strong><code>sahib453/WinMac</code></strong>(★26), 그리고 <code>build-CNF-larp/larp</code>·<code>larp-amd</code> 빌드가 동시다발로 부상했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[호환 레이어 클러스터]</strong> 사용자 정품 게임 이미지(저장소 미포함) &rarr; C++23/Rust 로더 &amp; HLE 시스템 서비스(커널·파일·입력) &rarr; <strong>Windows D3D12</strong>(<code>larpcity-neo</code>) / <strong>macOS Metal</strong>(<code>WinMac</code>)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  콘솔 에셋이나 바이너리를 전혀 재배포하지 않는 클린룸 로더·HLE(고수준 에뮬레이션) 아키텍처가 Rust에서 C++23 및 macOS Apple Silicon까지 빠르게 파생되며 시스템 호환성 연구 커뮤니티의 뜨거운 화두가 되었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/larpcity/larpcity-neo" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> LarpCity Neo 저장소
              </a>
              <a href="https://github.com/sahib453/WinMac" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> WinMac (Apple Silicon)
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: xikhar/playbanana3 -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 181개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.73 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;평면 그림 한 장을 브라우저 안에서 걸어 다니고, 조명 비추고, 농구공·페인트볼까지 던지는 3D 물리 공간으로&quot; : playbanana3</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">xikhar/playbanana3 — Nano Banana 3 깊이·노멀·세그멘테이션 맵만으로 서버 호출 없이 WebGL 3D 씬 구축 및 GLB 내보내기 (MIT)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">2D 이미지와 기하 맵을 레이마칭 그림자와 충돌 물리가 살아 숨 쉬는 클라이언트 3D 월드로 변환</h3>
            <div class="minor-detail-subheadline">MIT License · Pure Browser WebGL · Depth/Normal/Segment Maps · Ray-Marched Shadows · GLB Export</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Nano Banana 3가 깊이(Depth)·노멀(Normal)·세그멘테이션 맵 출력을 지원하자마자, <strong><code>xikhar/playbanana3</code></strong>는 이를 서버나 추가 AI 모델 호출 없이 순수 브라우저에서 궤도 회전(Orbit)·비행 탐색 가능한 3D 메시 및 포인트 클라우드로 즉시 재조립하는 인터랙티브 놀이터를 선보여 181스타를 확보했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[클라이언트 3D 재구성]</strong> 이미지 + Depth/Normal/Segment 드래그 &rarr; 브라우저 3D 표면/포인트 클라우드 &rarr; <strong>8개 컬러 조명 레이마칭 · 농구공/페인트볼 충돌 · GLB 저장</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  태양 각도 조절과 손전등(<code>F</code>), 재질 표면에서 튀어 오르는 농구공(<code>B</code>)·페인트볼(<code>P</code>) 물리 시뮬레이션은 물론 Blender용 바이너리 <code>.glb</code> 내보내기까지 지원해, 2D 생성 이미지를 3D 게임·영상 프리비즈 에셋으로 잇는 다리가 되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://xikhar.github.io/playbanana3/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 라이브 브라우저 데모
              </a>
              <a href="https://github.com/xikhar/playbanana3" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: stefanpenner/git-mq -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 50개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 29.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.71 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;코딩 에이전트 스웜을 위해 Git refs 안에 로컬 PR과 자동 이진 탐색 머지 큐를 심다&quot; : git-mq</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">stefanpenner/git-mq — 커밋당 37~106ms 오버헤드로 16개 브랜치 배치를 묶어 시간당 20,000+ 커밋을 검증·병합하는 Rust 엔진 (MIT)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">에이전트 수십 개가 동시에 코드를 쏟아낼 때 생기는 로컬 머지 충돌과 CI 병목을 <code>Git refs</code>로 해결</h3>
            <div class="minor-detail-subheadline">MIT License · Rust · Stacked Worktrees · Batch Bisect Merge Queue · 37~106ms Queue Overhead</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  로컬 워크트리에서 여러 코딩 에이전트를 병렬로 돌리면 테스트 통과 여부를 하나씩 직렬 검사하는 데 시간이 다 날아갑니다. Ember·Broccoli 생태계 거장 Stefan Penner가 공개한 <strong><code>stefanpenner/git-mq</code></strong>는 GitHub PR을 띄우기 전 <code>/repo/.git</code> 내부 refs에 로컬 PR과 스택 워크트리 머지 큐를 구축해 50스타를 모으며 에이전트 인프라 개발자들의 시선을 사로잡았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[배치 머지 파이프라인]</strong> 병렬 에이전트 워크트리 <code>submit</code> &rarr; 16-브랜치 배치 게이트 테스트(<strong>37~106ms</strong> 오버헤드) &rarr; 통과 시 <code>main</code> 푸시 / 실패 시 <strong>2KB 에러 카드로 자동 이진 탐색</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  실패한 배치에서는 자동으로 이진 탐색(auto-bisect)을 수행해 원인 브랜치에 2KB 이하의 정밀 에러 카드만 돌려주므로, RBE 원격 빌드 캐시와 결합 시 시간당 20,000+ 커밋까지 처리하는 차세대 에이전트용 CI/CD 모델로 평가받습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/stefanpenner/git-mq" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 1: The internet needs new locks. Don't let NSA pick them -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 543점 (168댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 121.07 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;인터넷에는 새로운 자물쇠가 필요하다. 단, NSA가 그 자물쇠를 고르게 두지 마라&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Christopher Soghoian / HN — 256비트 타원곡선 암호(ECC) 해독 의혹과 양자내성 표준(SLH-DSA 등) 독립성 방어 촉구 (543점·168댓글)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">Dual_EC_DRBG 트라우마의 재소환: 차세대 양자내성 암호 전환기에서 정보기관 배제를 요구하는 보안계 경고</h3>
            <div class="minor-detail-subheadline">Cryptography &amp; Standards · Post-Quantum Migration · NSA Influence Debate · 543 Points / 168 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI와 양자컴퓨팅이 256비트 타원곡선 암호(ECC)의 수명을 단축시킬 수 있다는 우려가 커지는 가운데, 보안 전문가 Christopher Soghoian이 "새로운 암호 표준(자물쇠)을 고를 때 과거 백도어 논란의 전력이 있는 미 국가안보국(NSA)에 주도권을 넘겨선 안 된다"고 역설한 글이 HN에서 시간당 121점 속도로 1위에 올랐습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[보안 표준 쟁점]</strong> 기존 ECC(P-256) 신뢰 약화 &rarr; 차세대 양자내성 서명(<strong>ML-DSA / SLH-DSA</strong>) 전환기 &rarr; 정보기관 배제한 <strong>투명한 국제 학계·오픈소스 표준 검증</strong> 요구
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HN 댓글창에서는 OpenSSH의 SLH-DSA 미지원 현황, 복합 서명 마이그레이션 실무, 그리고 표준 문서 작성 과정에서 학계 독립성을 지킬 구체적 대안에 대한 치열한 기술 토론이 벌어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://soghoian.net/blog/internet-needs-new-locks/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50826306" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (168댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 2: Windows 11 Solitaire Ads / $19.99/yr -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 484점 (333댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 94.65 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Windows 11 기본 솔리테어에 매트리스 광고가 뜨고, 광고 제거에 연 $19.99 구독을 요구한다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Windows Latest / HN — Windows 3.0~7의 무료 기본 카드 게임이 1PC 기준 연 $19.99 유료 구독과 유료 유저 광고 재노출로 엔시티피케이션 논란 (484점·333댓글)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">OS 기본 유틸리티마저 연 구독형 광고 인질극으로 전락시킨 마이크로소프트에 333개 성토 댓글 폭주</h3>
            <div class="minor-detail-subheadline">Windows 11 · Enshittification · $19.99/yr Ad Removal · 484 Points / 333 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Windows 3.0부터 Windows 7까지 수십 년간 마우스 조작 연습과 휴식의 상징이었던 기본 솔리테어가 Windows 11에서 매트리스 광고를 띄우고 광고 제거에 PC 1대당 연 <strong>$19.99</strong>를 청구하며, 심지어 돈을 낸 사용자에게까지 광고가 다시 나타났다는 보도가 HN을 강타했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[데스크톱 OS 신뢰 하락]</strong> Windows 3.0~7 무료 내장 게임 &rarr; Windows 11 광고 삽입 + 연 $19.99 구독화 &rarr; <strong>Linux·오픈소스 대안 이동 가속</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  같은 날 EU의 미국 테크 탈피로 인한 LibreOffice 다운로드 급증 소식(248점)과 맞물리며, OS 자체를 광고판과 구독 파이프라인으로 취급하는 빅테크의 행태가 사용자 이탈과 오픈소스 데스크톱(Linux·Haiku·BeOS 계열) 회귀를 부추기고 있다는 분석이 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.windowslatest.com/2026/12/09/solitaire-was-free-from-windows-3-0-to-windows-7-now-it-shows-mattress-ads-on-windows-11-and-wants-19-99-a-year-to-go-ad-free-on-one-pc-and-some-paying-players-say-ads-came-back/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> 원문 기사 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50825765" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (333댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 3: Anthropic CEO Approved Torrenting Pirated Books -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 374점 (174댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 92.71 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Anthropic CEO가 AI 학습을 위해 불법 복제 도서 토렌트 다운로드를 직접 승인했다는 법원 문건 파문&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Concord v. Anthropic 소장 / HN — 공개된 미 연방법원 소장에서 드러난 학습 데이터 수집 의사결정과 개인적·기업적 저작권 책임 논쟁 (374점·174댓글)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">'윤리적 안전 AI'를 표방해온 프론티어 기업 수장의 저작권 문건 폭로에 개발자 커뮤니티 격론</h3>
            <div class="minor-detail-subheadline">AI Copyright Litigation · Concord v. Anthropic · Training Data Provenance · 374 Points / 174 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  음악·출판 업계가 제기한 <em>Concord v. Anthropic</em> 수정 소장(<code>concord-anthropic-tac.pdf</code>) 내용이 확산되며, Anthropic CEO가 과거 AI 학습용 데이터 확보를 위해 불법 복제 도서 토렌트 사용을 직접 승인했다는 정황이 알려지자 4시간 만에 HN 374점·92.71점/h로 폭발했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[법적·윤리적 충돌]</strong> AI 학습 데이터 굶주림 &rarr; 저작권 도서 <strong>토렌트 수집 승인</strong> 정황(소장 기재) &rarr; "일반 개인과 빅테크 CEO의 <strong>법적 책임 형평성</strong>" 논란
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  같은 날 Anthropic의 정치 후원금 보도 및 암호해독 금지 정책 논란과 맞물리며, 빅테크 AI 랩이 주장하는 '안전과 규범'의 이중 잣대와 학습 데이터 출처(Provenance) 검증의 중요성을 부각시켰습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://twitter.com/i/trending/2130681329087906197" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> 관련 보도 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50826766" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (174댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 4: google/anneal -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 735점 (205댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 19.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 38.17 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;컴파일만 되면 안전하다는 Rust 신화가 닿지 못한 <code>unsafe Rust</code>까지 Lean 4로 수학 증명하다&quot; : Google Anneal</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">google/anneal — Rust 프로그램·명세·증명을 대조해 검증됨/가정됨/실패 영수증을 발급하는 Google 오픈소스 정형 검증기 (Apache-2.0, 735점)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">메모리 안전성을 넘어 비즈니스 로직과 <code>unsafe</code> 블록의 정확성까지 Lean 4 정리 증명기로 검증</h3>
            <div class="minor-detail-subheadline">Google Open Source (Apache-2.0) · Rust → Lean 4 Formal Verification · Verified Receipt Output · ★2,634</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Rust의 타입 시스템은 안전한 Rust 코드의 메모리 안전성을 보장하지만, 커널·드라이버·고성능 라이브러리의 필수 요소인 <code>unsafe</code> 블록이나 패닉 조건·기능 정확성까지는 막아주지 못합니다. Google이 공개한 <strong><code>google/anneal</code></strong>은 Lean 4 기반 정형 검증기를 Rust에 연결해 HN에서 무려 735점(GitHub ★2,634)을 기록하며 정형 검증 대중화의 신호탄을 쏘았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[3요소 검증 모델]</strong> Rust 프로그램 + 동작 명세(Specification) + 수학적 증명(Proof) &rarr; <strong>Anneal 교차 검증</strong> &rarr; <strong>증명됨 / 가정됨 / 오류 영수증(Receipt)</strong> 발급
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  아직 알파 단계("정확성 보증 오라클이라기보다 버그 탐지 오라클")임을 솔직히 밝히면서도, 기존 Aeneas 등과 비교되며 AI 시대에 에이전트가 짠 시스템 코드를 기계적으로 증명·검수하는 핵심 도구로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/google/anneal" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub (google/anneal)
              </a>
              <a href="https://news.ycombinator.com/item?id=50818064" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (205댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 5: Kodak Revives Microfilm -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 468점 (242댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 17.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 26.55 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;전기도 서버 마이그레이션도 없이 빛과 렌즈만으로 수백 년을 버틴다&quot; : Kodak, 장기 기록 보존용 마이크로필름 부활 선언</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Kodak Press Release / HN — 디지털 스토리지의 끊임없는 포맷 노후화와 비트 부패에 맞선 아날로그 은염 필름 아카이빙의 재평가 (468점·242댓글)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">AI 슬롭과 포맷 단절의 시대, 물리적 아날로그 기록 매체가 다시 엔지니어들의 마음을 훔친 이유</h3>
            <div class="minor-detail-subheadline">Kodak Archival Microfilm · Cold Storage Durability · Zero-Power Readability · 468 Points / 242 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  SSD 전하 누출과 하드디스크 수명, 클라우드 요금 인상, 파일 포맷 단절로 디지털 아카이브 유지 비용이 천문학적으로 늘어나는 가운데, Kodak이 장기 기록 보존용 마이크로필름 생산을 공식 부활시키며 HN에서 468점과 242개의 향수·실무 댓글을 이끌어냈습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[보존 패러다임 대비]</strong> 디지털 아카이브(상시 전력·주기적 드라이브/포맷 마이그레이션 필수) &harr; <strong>은염 마이크로필름</strong>(무전력 · 빛과 광학 뷰어만으로 <strong>수백 년 해독 가능</strong>)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  실제 미국 카운티 등기소 현직자들까지 등판해 기존 Kodak Archive Writer 스카시(SCSI) 장비와 필름 수급난 경험을 공유하며, 초장기 콜드 스토리지(WORM)에서 물리 광학 매체가 여전히 대체 불가한 위치임을 재확인했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.kodak.com/en/company/press-release/kodak-revives-microfilm-for-long-term-records-preservation/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> Kodak 공식 발표문
              </a>
              <a href="https://news.ycombinator.com/item?id=50818663" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (242댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 6: Quantum attacks on ECC within block times (Cluster) -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 126점 (+파생 108점)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 12.36 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;대부분의 암호화폐 블록 생성 시간 내에 타원곡선 암호(ECC)를 깨는 양자 공격&quot; — 비트코인 양자 위기론 클러스터</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">arXiv:2612.13694 / HN — 1,450큐비트 양자컴퓨터 13대의 21초 키 해독 시나리오(76점) 및 Cloudflare CEO 발언 역풍(32점) 통합</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">이론적 위협에서 '트랜잭션 멤풀 체류 시간 내 탈취'라는 실전 시간축으로 내려온 양자 ECC 공격</h3>
            <div class="minor-detail-subheadline">arXiv:2612.13694 · Shor's Algorithm &amp; Block Time · Google Quantum 1450 Qubits · Crypto Migration Cluster</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  블록체인에서 공개키가 한 번 트랜잭션에 노출된 뒤 다음 블록에 확정되기까지의 짧은 시간(블록 타임) 안에 ECC 개인키를 역산해 자금을 가로채는 양자 공격 가능성을 다룬 논문(<code>arXiv:2612.13694</code>)이 HN에 오르며, 같은 날 보도된 "1,450큐비트 양자컴퓨터 13대로 21초 만에 비트코인 키 해독"(76점) 및 Cloudflare CEO의 양자 경고에 대한 암호화폐 업계의 반발(32점)과 함께 거대한 논쟁 클러스터를 형성했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[양자 탈취 레이스]</strong> 사용자 트랜잭션 멤풀 전파(공개키 노출) &rarr; 양자 공격자 <strong>블록 타임(~수초~10분) 내 ECC 개인키 추출</strong> &rarr; 고수수료 대체 트랜잭션 선점 위험
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  아직 물리적 오류정정 큐비트 상용화 시점에는 이견이 분분하지만, 기존 체인의 양자내성 서명(PQC) 하드포크와 미사용 주소(UTXO) 마이그레이션 타임라인을 지금 당장 확정해야 한다는 위기감이 보안·블록체인 엔지니어들을 압박하고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://arxiv.org/abs/2612.13694" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> arXiv 논문 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50821821" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (110댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 7: Senators at Jensen Huang's Hearing $1.2M Anthropic Donations -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 587점 (340댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.52 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;젠슨 황 상원 청문회 위원들이 Anthropic 관련 인사들로부터 120만 달러 정치 후원금을 받았다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">IBTimes UK / HN — 미 상원 은행위원회 AI 칩·규제 청문회를 둘러싼 자금 흐름 폭로와 '개인 임직원 기부 vs 기업 로비' 통계 검증 논쟁 (587점·340댓글)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">워싱턴 AI 반도체·수출 통제 청문회 이면의 정치 자금 지도와 기사 데이터 해석 공방</h3>
            <div class="minor-detail-subheadline">AI Policy &amp; Lobbying · US Senate Banking Committee · Campaign Finance Scrutiny · 587 Points / 340 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Nvidia CEO 젠슨 황이 출석한 미 상원 청문회에 참여한 상원의원들이 경쟁 진영에 속한 Anthropic 관련 후원자들로부터 총 120만 달러의 기부금을 받았다는 IBTimes 보도가 HN에서 587점·340댓글의 뜨거운 논쟁을 일으켰습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[워싱턴 AI 역학]</strong> 반도체 공급사(Nvidia) &harr; 프론티어 AI 랩(Anthropic)·수출 통제 규제파 &rarr; <strong>의회 정치 자금 집계 투명성</strong> 논쟁
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HN 독자들은 원문 주장의 대조군(청문회 불참 상원의원의 평균 후원금과 비교했는가, 회사 로비 자금과 임직원 개인 기부를 합산한 것은 아닌가)을 날카롭게 검증하며, AI 규제 입법 과정의 이해충돌 투명성을 요구했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.ibtimes.co.uk/anthropic-linked-contributions-senate-banking-committee-1837380" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> 원문 기사 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50812001" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (340댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 8: OpenRouter State of AI, 2026 -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 607점 (195댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 29.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.40 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;기업 57%가 토큰 사용량을 대폭 늘렸는데도 1/3은 오히려 AI 지출이 줄었다&quot; : OpenRouter State of AI, 2026</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">OpenRouter / HN — 글로벌 API 게이트웨이 실측 트래픽으로 본 2026년 추론 단가 급락, 오픈 모델 점유율, 그리고 에이전트 워크로드 폭증 (607점·195댓글)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">제번스의 역설이 현실화된 2026년 LLM 시장: 토큰은 폭증하고 단가는 붕괴하는 현장의 실측 보고서</h3>
            <div class="minor-detail-subheadline">OpenRouter 2026 Report · Inference Price Deflation · Enterprise Token Volume · 607 Points / 195 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  수십만 개발자와 기업 트래픽을 중계하는 OpenRouter가 발표한 연례 리포트 <strong><code>State of AI, 2026</code></strong>가 HN 607점을 기록했습니다. 핵심 지표 중 하나인 "기업 57%가 6월 대비 11월 토큰 소비량을 늘렸지만, 동시에 거의 1/3은 총지출이 오히려 감소했다"는 통계는 모델 라우팅과 경량 오픈 모델 경쟁이 가져온 극적인 디플레이션을 보여줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[2026 LLM 시장 지표]</strong> 에이전트 반복 호출로 <strong>토큰 수요 급증(57%↑)</strong> &harr; 저가·고성능 모델 경쟁과 동적 라우팅 &rarr; <strong>기업 약 1/3 비용 순감소</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HN에서는 OpenRouter 사용자 표본의 편향 가능성을 짚으면서도, Ramp AI 지수 등 다른 기업 지출 데이터에서도 동일한 추론 단가 하락과 오픈 웨이트 전환 흐름이 확인된다는 실무 경험담이 공유되었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://openrouter.ai/state-of-ai/2026" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="bar-chart-2"></i> OpenRouter 리포트 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50810899" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (195댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 9: Un cri de Cœur chiffré (Anthropic Cryptanalysis Restriction Cluster) -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 489점 (+파생 541점)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.24 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;암호학 연구에 LLM 사용을 금지하는 것은 최악의 자충수다&quot; — Anthropic Claude 암호해독 차단 정책 역풍 클러스터</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">U-Mich Paul Grubbs / HN — Anthropic 사이버 안전장치·AUP 개정(282점), BBC·뉴스 보도(193점), NSA 우려(57점) 등 6개 동시 화제 통합 (총 1,030점)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">선량한 방어자·암호학자의 손발만 묶는 클라우드 AI 차단 정책 vs 오픈 웨이트 보안 연구의 필연성</h3>
            <div class="minor-detail-subheadline">Anthropic Usage Policy · Cryptanalysis Safeguards · Academic Security Research · 6-Story Cluster (1,030 Total Points)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Anthropic이 Claude 이용약관(AUP)을 개정해 암호 해독(Cryptanalysis)과 보안 시스템 공격 관련 연구를 차단하기로 발표하자(<code>Updates to our Usage Policy</code> 227점 · <code>AUP</code> 55점 · BBC 보도 193점 · NSA 우려 NYT 보도 57점), 미시간대 암호학자 Paul Grubbs 교수가 "정상적인 암호학자의 취약점 검증과 방어 연구를 막는 것은 위험한 착각"이라고 정면 반박한 글이 489점을 기록하며 오늘 HN 최대 이슈 클러스터(합산 1,030점)로 비화했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[보안 거버넌스 딜레마]</strong> 프론티어 모델의 악용 차단 시도(AUP 암호해독 금지) &rarr; 합법 학계 연구만 차단 &harr; <strong>로컬·오픈 웨이트 모델 및 인증 연구자 화이트리스트</strong> 논쟁
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  공격자는 이미 제약을 우회하거나 로컬 모델을 쓰는 반면 선량한 방어자만 클라우드 필터에 막히는 역설을 두고, 향후 오픈소스 보안 도구와 대학 연구실이 왜 상용 클라우드 API에 의존해선 안 되는지 뼈아픈 교훈을 남겼습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://web.eecs.umich.edu/~paulgrub/essay.html" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> Paul Grubbs 교수 반박문
              </a>
              <a href="https://news.ycombinator.com/item?id=50813672" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (193댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
