# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-16 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 15일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: rfgplk/fibmalloc -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 87개 · HN 123점</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 15.95 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;피보나치 포레스트(Fibonacci Forest)로 TLSF 한계를 뚫은 초저지연 C++23 메모리 할당기&quot; : <code>fibmalloc</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">rfgplk/fibmalloc — 게임 엔진·서버·컴퓨트 워커용 헤더 온리 초고속 범용 <code>malloc</code> 구현 (C++23 · MIT)</span>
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
            <h3 class="minor-detail-headline">단일 헤더 C++23과 약한(Weak) C 심볼 후킹으로 기존 TLSF 기반 할당기를 대체하는 피보나치 숲 기반 초저지연 할당기</h3>
            <div class="minor-detail-subheadline">C++23 · Header-Only · Fibonacci Forest Allocator · MIT · Hacker News 123 pts 동시 화제</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  공개 5.5시간 만에 GitHub 87스타와 Hacker News 123점을 동시에 끌어모은 <strong><code>rfgplk/fibmalloc</code></strong>은 게임 엔진과 고빈도 서버 환경에서 예측 가능한 메모리 지연 시간을 보장하기 위해 설계된 범용 메모리 할당기입니다. 기존 <code>abcmalloc</code>의 TLSF(Two-Level Segregated Fit) 구조에서 한 걸음 더 나아가 피보나치 수열 기반 블록 분할·병합 트리를 적용해 단편화와 테일 레이턴시를 동시에 억제했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Fibonacci Forest 할당 구조]</strong> C <code>malloc</code> 약한 심볼 가로채기 &rarr; 크기 클래스별 피보나치 트리(Fibonacci Forest) O(1) 탐색 &rarr; Lock-free 워커 캐시 회수
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  복잡한 빌드 의존성 없이 독립 헤더 온리(Header-only)로 제공되며 기존 <code>abc</code> C++ API와 워커 부트 훅을 그대로 유지해, <code>mimalloc</code>·<code>jemalloc</code> 일색이던 시스템 할당기 시장에 신선한 수학적 대안을 제시했다는 평가를 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/rfgplk/fibmalloc" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50907779" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (123점)
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: os6/nocamera -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 121개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 13.34 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;카메라를 완전히 끈 채 맥북 화면에 물건을 갖다 대면 HEX 색상을 읽어낸다&quot; : <code>nocamera</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">os6/nocamera — True Tone 주변광 센서와 디스플레이 백/흑 플래시 반사광을 역이용한 Swift 초소형 스포이드 (MIT)</span>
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
            <h3 class="minor-detail-headline">웹캠 없이 True Tone 조도/색온도 센서의 반사 스펙트럼과 환경광 차분(Subtraction)으로 실물 컬러를 추출하는 하드웨어 해킹</h3>
            <div class="minor-detail-subheadline">Swift · macOS True Tone Ambient Light Sensor · Zero Camera Permission · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  9.1시간 만에 121스타를 돌파한 <strong><code>os6/nocamera</code></strong>는 맥북 웹캠 옆에 숨어 있는 작은 True Tone 주변광 센서(ALS)가 RGB/스펙트럼 데이터를 읽는다는 점에 착안한 재치 있는 Swift 유틸리티입니다. 화면을 램프처럼 켜서 물체에 빛을 쏜 뒤, 반사되어 들어오는 RGB 강도를 읽어 빨간 산타 모자를 <code>#D42E3F</code> 같은 정확한 색상 코드로 변환합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[무카메라 분광 측정]</strong> 디스플레이 흰색 램프 점등(반사광+실내광 측정) &rarr; 순식간에 검은 화면 전환(실내광만 측정) &rarr; 차분 연산으로 순수 물체 RGB 추출
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단 41KB 저장소 안에 담긴 발상의 전환이 빛을 발했습니다. 카메라 권한 팝업이나 렌즈 덮개 없이도 화면 밝기 50%와 흑백 교차 차분만으로 주변광 노이즈를 깔끔히 제거해, macOS 센서 API의 숨은 가능성을 보여준 대표적 하드웨어 해킹 사례로 찬사를 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/os6/nocamera" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: AustinAWay/Darian-Voice -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 50개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 8.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 5.96 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;파라미터 9.3만 개·RAM 1.88MiB로 30분짜리 음성을 5.13초 만에 합성하다&quot; : <code>Darian-Voice</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">AustinAWay/Darian-Voice — 엣지·IoT 기기용 초경량 오프라인 24kHz TTS 모델군 Pico/Nano/Clear (Python · MIT)</span>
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
            <h3 class="minor-detail-headline">GPU 없이 단일 CPU 스레드만으로 실시간 속도의 350배 이상으로 24kHz 모노 음성을 뽑아내는 엣지 TTS 아키텍처</h3>
            <div class="minor-detail-subheadline">Python · 93K~756K Parameters · 1.88 MiB Peak RAM · 24 kHz Offline TTS · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  수 기가바이트 VRAM을 요구하는 대형 음성 AI 흐름에 역행해 8.4시간 만에 50스타를 모은 <strong><code>AustinAWay/Darian-Voice</code></strong>는 파라미터 수가 고작 <strong>93,087개(Pico)</strong>·161,543개(Nano)·756,399개(Clear)에 불과한 극초경량 오프라인 영어 TTS 패밀리입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[극초경량 엣지 TTS]</strong> 텍스트 &rarr; 경량 발음 사전(<code>compact.lex</code> / <code>english.lex</code>) &rarr; 초소형 <code>pico.bin</code>(93K) 추론 &rarr; 1 CPU 스레드·1.88MiB RAM으로 30분 오디오 5.13초 생성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AMD EPYC 단일 스레드 벤치마크에서 피크 메모리 1.88 MiB만으로 30분 분량 음성을 5.13초에 합성해내며, 라즈베리 파이·임베디드 기기·오프라인 스크린 리더 및 게임 NPC 보이스 엔진에 즉시 내장 가능한 혁신적 대안으로 급부상했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/AustinAWay/Darian-Voice" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: geohot0199/JEPA -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 221개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.98 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;행동 탐색(Action Search) 없는 실시간 로봇 제어용 JEPA 월드 모델 코드 전격 공개&quot; : <code>INTACT</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">geohot0199/JEPA — 배포 시점 제어 질의에 직접 응답하도록 학습하는 동형 의도-행동(Intent-to-Action) 월드 모델 (Python · MIT)</span>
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
            <h3 class="minor-detail-headline">어제부터 SNS를 달군 'INTACT JEPA' 논쟁의 본체 — 광범위 플랜 서치 없이 목표 조건부 로봇 제어를 수행하는 엔드투엔드 구현체</h3>
            <div class="minor-detail-subheadline">Python · INTACT World Model · Search-Free Robot Control · Goal-Conditioned JEPA · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  공개 10.4시간 만에 221스타(시간당 20.98★)를 휩쓴 <strong><code>geohot0199/JEPA</code></strong>는 지난 이틀간 AI 커뮤니티에서 치열한 진위·재현 논쟁을 불렀던 <strong>INTACT(Isomorphic Intent-to-Action Learning)</strong> 월드 모델 저장소입니다. 배포 현장에서 수천 번의 시뮬레이션 롤아웃 탐색(CEM/MPC)을 돌리는 기존 월드 모델의 병목을 깨고, 처음부터 배포 시점의 제어 질의(Control Query)를 직접 풀도록 JEPA를 학습시킵니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[INTACT 무탐색 제어]</strong> 현재 관측 + 목표 상태 &rarr; 의도-행동 동형 잠재 공간 매핑 &rarr; 광범위 행동 탐색(Search) 없이 즉각 로봇 제어 명령 출력
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  독립 검증 리포지토리들이 먼저 생겨날 정도로 화제가 컸던 만큼 코드가 풀리자마자 로보틱스·자율주행 연구자들의 코드 리뷰와 벤치마크 재현 시도가 빗발치고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/geohot0199/JEPA" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: CharlieDreemur/Anyone3D -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 91개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 8.24 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;인물 사진 한 장을 <code>GPT-6.3 Astra</code> + 블렌더로 편집 가능한 3D 표정 리깅 헤드로 바꾸다&quot; : <code>Anyone3D</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">CharlieDreemur/Anyone3D — 표정 시트 생성부터 페이스 피팅·셰이프 키(Shape Keys) 리깅까지 자동화한 에이전트 스킬 (Python · MIT)</span>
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
            <h3 class="minor-detail-headline">뭉개진 가우시안 스플래팅 대신 실제 지오메트리와 Blender Shape Keys를 생성해 포즈·표정을 자유롭게 조종하는 3D 휴먼 파이프라인</h3>
            <div class="minor-detail-subheadline">Python · Blender · GPT-6.3 Astra · Editable Shape Keys &amp; Facial Rig · Agent Skill · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  10.9시간 만에 91스타를 모은 <strong><code>CharlieDreemur/Anyone3D</code></strong>는 오늘 HN B3에서도 화제가 된 <code>GPT-6.3 Astra</code>의 3D 모델링 역량을 Blender 실무 파이프라인과 결합한 에이전트 스킬입니다. 단순 정적 메쉬가 아니라 입을 벌리고 미소 짓는 등 연속적인 표정 제어가 가능한 실제 셰이프 키(Shape Keys)와 페이셜 리그를 만들어 줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Portrait → 3D Rig 파이프라인]</strong> 단일 인물 사진 &rarr; 다각도·표정 시트 생성 &rarr; 지오메트리 페이스 피팅 &rarr; Blender 편집 가능 셰이프 키(Shape Keys) 리그 완성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  디지털 휴먼 제작에서 가장 까다로운 '리깅 가능성(Editability)'을 코딩·3D 에이전트 스킬 형태로 패키징해, 1인 게임 개발자와 3D 아티스트가 Blender 안에서 곧바로 애니메이션에 투입할 수 있는 실용적 도약을 이뤄냈습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/CharlieDreemur/Anyone3D" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: 0xSero/obliterate-model -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 85개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.85 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;BF16·FP8·MXFP4 양자화 샤드를 풀지 않고도 LLM 거부 방향(Refusal Direction)을 직접 절제한다&quot; : <code>obliterate-model</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">0xSero/obliterate-model — 지능 손실 0%를 겨냥한 Grid-Aware 네이티브 양자화 모델 Abliteration 스킬 (Python · MIT)</span>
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
            <h3 class="minor-detail-headline">OBLITERATUS 연구를 MoE·MXFP4/NVFP4·추론 모델까지 확장하고 Hugging Face 무중단 퍼블리싱까지 묶은 로컬 연구자용 에이전트 스킬</h3>
            <div class="minor-detail-subheadline">Python · Native FP8/MXFP4/NVFP4 Grid-Aware Projection · MoE &amp; CoT · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  10.8시간 만에 85스타를 기록한 <strong><code>0xSero/obliterate-model</code></strong>은 거대 언어모델의 특정 거부 벡터(Refusal Direction)를 직교 투영으로 제거하는 'Abliteration' 기법을 <code>FP8</code>·<code>MXFP4</code>·<code>NVFP4</code>·MoE 및 추론(CoT) 체크포인트에 그대로 적용하도록 만든 에이전트 스킬입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Grid-Aware 네이티브 투영]</strong> 디퀀타이즈 복원 생략 &rarr; FP8/MXFP4 양자화 그리드 유지한 채 거부 방향 추출·투영 &rarr; 지능 저하 없이 가중치 샤드 직접 패치
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  수백 GB 초대형 모델을 BF16으로 풀었다 다시 양자화할 메모리 여유가 없는 로컬 AI 연구자들에게, 네이티브 샤드 포맷 위에서 곧바로 가중치 수술을 마치고 스톨 감시(Stall-Watchdog)로 Hugging Face에 배포하는 실전 도구를 제공해 큰 호응을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/0xSero/obliterate-model" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: IdentityCop/car-negotiation-skill -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 449개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.37 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;전시장에 4시간 앉아 흥정하는 대신, 12개 딜러사에 동시에 이메일 협상을 돌리는 Claude 스킬&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">IdentityCop/car-negotiation-skill — 실제 차량 구매 경험에서 추출한 리서치·견적 비교·역제안 자동화 스킬 (MIT)</span>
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
            <h3 class="minor-detail-headline">제조사 인센티브와 플로어플랜 마진 비대칭을 깨고, 이메일 병렬 경쟁 입찰로 딜러의 시간 끌기 전술을 무력화한 생활 밀착형 AI 스킬</h3>
            <div class="minor-detail-subheadline">Claude Skill · Multi-Dealer Email Bidding · Information Asymmetry Breaker · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  코드가 아닌 순수 협상 플레이북만으로 22시간 만에 무려 <strong>449스타</strong>를 쓸어 담은 <strong><code>IdentityCop/car-negotiation-skill</code></strong>은 저자가 실제 자동차를 구매하며 짰던 프로세스를 범용 Claude 스킬로 일반화한 저장소입니다. 딜러가 매장에 손님을 4시간씩 묶어두고 정보 비대칭을 이용하는 관행을 정면으로 뒤집습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[이메일 병렬 역경매]</strong> 인센티브·할인 한도 사전 리서치 &rarr; 12곳 딜러사 동시 Out-the-Door(총액) 견적 요청 &rarr; 최저가 교차 압박 이메일 협상
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  "당신이 협상을 잘할 필요는 없다. 그저 정보를 더 많이 알고 다른 곳에서 살 준비가 되어 있음을 분명히 보이면 된다"는 핵심 통찰이 비개발자와 개발자 모두의 열광을 끌어내며 '실생활 에이전트 스킬'의 새 영역을 열었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/IdentityCop/car-negotiation-skill" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: joranemla/hotd0g-files (Cluster with ResSet27) -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 313개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 13.20 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;탈옥 없이 iOS 15~27 전 앱 컨테이너와 캐시를 직접 열어 관리하다&quot; : <code>Hotd0g Files</code> (2건 클러스터)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">joranemla/hotd0g-files — <code>hotd0g</code>·<code>worse_query</code> 기반 무탈옥 파일 브라우저 + 해상도 변경 <code>ResSet27</code>(★45) 파생 통합</span>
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
            <h3 class="minor-detail-headline">iOS 27.3 베타2+ 샌드박스 탈출 연구가 공개되자마자 즉각 등장한 실전 파일 매니저 및 커스텀 디스플레이 해상도 유틸리티 파생 생태계</h3>
            <div class="minor-detail-subheadline">Objective-C · iOS 15~27.3b2+ · Non-Jailbreak Sandbox Escape Apps · GPL-3.0</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  23.7시간 만에 313스타를 모은 <strong><code>joranemla/hotd0g-files</code></strong>는 최근 공개된 무탈옥·무커널 익스플로잇 샌드박스 탈출 기법(<code>hotd0g</code> 및 iOS 26~27용 <code>worse_query</code>)을 활용해 아이폰 내부의 모든 앱 데이터 컨테이너와 앱 그룹, 캐시를 직접 탐색·정리할 수 있게 해주는 iOS 앱입니다. 같은 취약점 위에 구축된 iOS 27 커스텀 해상도 도구 <strong><code>Jond-ie/ResSet27</code></strong>(★45)까지 동일 파생 클러스터로 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[무탈옥 iOS 유틸리티 물결]</strong> <code>hotd0g</code> / <code>worse_query</code> 샌드박스 우회 &rarr; <code>Hotd0g Files</code> 앱 컨테이너·캐시 정리 + <code>ResSet27</code> 디스플레이 해상도 변경
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  커널 탈옥이 사실상 불가능해진 최신 iOS 27 환경에서도 XPC·파일 프로바이더 경계의 논리적 우회만으로 실용적인 파워유저 도구가 순식간에 생태계를 형성하는 모바일 보안·모딩 씬의 속도를 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/joranemla/hotd0g-files" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> Hotd0g Files (★313)
              </a>
              <a href="https://github.com/Jond-ie/ResSet27" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="smartphone"></i> ResSet27 (★45)
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: current/matter -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 214개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 10.01 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;내가 이미 돈 내고 쓰는 Claude Code·Codex를 어느 PC·스마트폰에서나 조종한다&quot; : <code>Matter</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">current/matter — 모든 코딩 에이전트를 하나로 묶는 초고속 네이티브 원격 워크스페이스 (TypeScript · MIT)</span>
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
            <h3 class="minor-detail-headline">기존 AI 구독 계정을 그대로 유지한 채 데스크톱과 모바일을 넘나들며 여러 코딩 에이전트 세션을 지휘하는 통합 컨트롤 룸</h3>
            <div class="minor-detail-subheadline">TypeScript · Native Coding Agent Workspace · Desktop &amp; Mobile Remote · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  21.4시간 만에 214스타를 모은 <strong><code>current/matter</code></strong>는 "개발자가 이미 결제하고 있는 Claude Code나 Codex 등의 에이전트들을 왜 터미널 창마다 따로 띄워놓고 책상에만 묶여 있어야 하는가"라는 질문에서 출발한 네이티브 통합 워크스페이스입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[크로스-디바이스 에이전트 브리지]</strong> 로컬/서버 Claude Code · Codex 세션 &rarr; <code>Matter</code> 통합 워크스페이스 &rarr; PC·모바일 원격 모니터링 및 작업 승인
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  별도의 API 과금을 새로 요구하는 중개 SaaS가 아니라 기존 CLI 에이전트를 그대로 얹어 빠릿한 네이티브 UX와 모바일 제어권을 제공한다는 점에서 1인 개발자·스타트업 팀의 열렬한 지지를 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/current/matter" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: OpenPilot 1.0 -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 411점 · 147댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 116.61 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;0.1 알파 출시 후 10년 만에 마침내 정식 1.0 선언&quot; — Comma.ai <code>openpilot 1.0</code> 출시</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.comma.ai — 1,000만 분(Minute)의 인간 주행 데이터로 학습한 단일 엔드투엔드 모델로 조향·가속·제동 통합</span>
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
            <h3 class="minor-detail-headline">기존 차고 속 일반 차량을 업그레이드해 온 오픈소스 주행 보조 시스템이 10년 역사상 처음으로 '1.0' 마일스톤을 찍다</h3>
            <div class="minor-detail-subheadline">comma.ai · openpilot 1.0 · End-to-End Driving Model · 10M Minutes Human Driving Data</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  <code>openpilot 0.1</code> 알파 공개 이후 꼭 10년 만에 발표된 <strong><code>openpilot 1.0</code></strong>이 등록 3.5시간 만에 411점(시간당 116.61점)을 돌파하며 HN 1위를 휩쓸었습니다. 사상 처음으로 조향(Steering)·가속(Gas)·제동(Brakes) 제어가 규칙 기반 모듈 혼합이 아닌, <strong>1,000만 분의 인간 주행 영상에서 엔드투엔드로 학습된 단일 주행 모델</strong>에서 통합 출력됩니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[openpilot 1.0 아키텍처 전환]</strong> 분리된 차선 인식+종/횡 제어 휴리스틱 폐기 &rarr; 1,000만 분 인간 주행 학습 단일 E2E 모델 &rarr; 조향·가감속 통합 추론
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  개발자들은 "폐쇄형 완성차 OTA 구독이 판치는 시대에, 운전자가 소유한 기존 차량 하드웨어 위에서 10년간 오픈소스로 E2E 자율주행을 현실화한 조지 호츠와 comma.ai 팀의 집념"에 경의를 표하며 지원 차종과 comma four 하드웨어 경험을 활발히 공유했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.comma.ai/openpilot1.0/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> comma.ai 공식 발표
              </a>
              <a href="https://news.ycombinator.com/item?id=50909348" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (147댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: CVS Health100 Privacy Policy -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 153점 · 44댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 78.23 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;처방전 앱(Health100) 개인정보 처리방침에 숨겨진 건강 정보 AI 학습 및 광고 판매 조항 논란&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">health100.com — CVS의 처방약 디지털 전환 과정에서 불거진 민감 의료 데이터 수익화·동의 강제 논란</span>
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
            <h3 class="minor-detail-headline">HIPAA 규제 사각지대를 파고든 소비자 헬스케어 앱 약관이 처방·건강 정보를 제3자 광고와 AI 모델 훈련에 활용할 수 있다는 비판</h3>
            <div class="minor-detail-subheadline">CVS Health100 · PHR Privacy Policy · Health Data AI Training &amp; Ad-Tech Controversy</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  미국 최대 약국 체인 CVS와 연계된 <code>Health100</code> 개인건강기록(PHR) 앱의 개인정보 처리방침이 2시간 만에 153점(78.23점/h)을 기록하며 뜨거운 공분을 샀습니다. 이용자가 처방전 관리를 위해 앱을 쓰도록 유도하면서 실제로는 수집된 건강 데이터를 AI 학습과 맞춤형 광고 판매에 활용할 수 있는 포괄적 조항을 넣었다는 지적입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[의료 데이터 프라이버시 함정]</strong> 오프라인 약국 픽업 경험의 앱 전환 유도 &rarr; PHR 약관 동의 &rarr; 병원 밖 앱 데이터(HIPAA 비적용)의 AI 학습·광고 타기팅 합법화 우려
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  댓글란에서는 "법적으로 전화 리필이 여전히 가능하지만 매장 키오스크·앱 사용을 강하게 압박해 결국 이용자 건강 정보를 광고 브로커와 AI 파이프라인으로 끌어들이는 다크 패턴"이라는 성토가 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.health100.com/phr_privacy_policy" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 약관 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50910525" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (44댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: Go Contributions in the LLM Era -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 265점 · 81댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 33.67 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;LLM 시대, 오픈소스 프로젝트가 AI 생성 기여(PR)를 어떻게 대해야 하는가&quot; — Go 공식 블로그 선언</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">go.dev — AI 슬롭 PR 폭주에 맞서 Go 코어 팀이 정립한 기여 원칙과 리뷰어 번아웃 방어 전략</span>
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
            <h3 class="minor-detail-headline">코드 생성 비용이 0에 수렴한 2026년, 핵심 오픈소스 메인테이너들이 요구하는 '기여자의 이해도와 책임감' 가이드라인</h3>
            <div class="minor-detail-subheadline">The Go Blog · LLM-Era Open Source Governance · Maintainer Review Burden · 81 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  2026년 들어 추론형 LLM이 실제 컴파일되는 Go 코드를 대량 쏟아내면서 오픈소스 저장소마다 "AI가 대신 짜준 저품질·맥락 불명 PR" 처리가 메인테이너의 최대 골칫거리로 떠올랐습니다. Go 공식 팀이 12월 14일 블로그를 통해 발표한 <strong>LLM 시대 Go 기여 정책</strong>은 7.9시간 만에 265점을 모으며 개발자 사회의 표준 논의로 번졌습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[오픈소스 리뷰 비대칭 해소]</strong> LLM 1초 코드 생성 &rarr; 리뷰어 수 시간 검증 부담 폭증 &rarr; 기여자의 코드 완전 이해·이슈 사전 합의·명시적 AI 사용 책임 원칙 확립
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN 독자들은 "코드를 만드는 데 드는 노력은 0이 됐지만 읽고 검증하는 데 드는 인지 비용은 그대로"라며, LLM을 금지하는 것이 아니라 '내가 직접 설명하고 유지보수할 수 있는 변경안만 올려야 한다'는 Go 팀의 균형 잡힌 접근에 깊이 공감했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://go.dev/blog/llm-era" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> Go 공식 블로그 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50905666" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (81댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: Principles of Loop Engineering -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 488점 · 323댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 43.68 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;프롬프트 엔지니어링의 시대는 끝났다, 이제는 '루프 엔지니어링(Loop Engineering)'이다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">jonathannen.com — AI가 스스로 결과를 평가하고 교정하며 자율 반복하게 만드는 피드백 루프 설계 원칙 (323댓글)</span>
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
            <h3 class="minor-detail-headline">일회성 프롬프트 깎기 대신 '측정 가능한 목표 + 자동 검증 오라클 + 자기 교정 루프'를 짜는 차세대 에이전트 공학론</h3>
            <div class="minor-detail-subheadline">Loop Engineering · Autonomous AI Feedback Loops · Observable Goals &amp; Verification · 323 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  에이전트가 1시간, 10시간씩 자율 작업을 수행할 때 성패를 가르는 것은 첫 줄 프롬프트가 아니라 '실패를 감지해 스스로 수정하게 만드는 루프 구조'입니다. <code>jonathannen.com</code>이 정리한 <strong>루프 엔지니어링 원칙</strong>은 11.2시간 만에 488점·323댓글을 기록하며 오늘 HN 최고의 아키텍처 토론을 촉발했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[자율 에이전트 피드백 루프]</strong> 측정·관측 가능한 목표(Goal) 정의 &rarr; 에이전트 실행 &rarr; 결정론적 테스트·메트릭 평가 &rarr; 오차 피드백 기반 자동 보정 반복
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  엔지니어들은 "결국 제어이론(Control Theory)의 피드백 루프와 테스트 주도 개발(TDD)이 AI 에이전트 공학으로 부활한 셈"이라며, 루프가 보상 해킹(Reward Hacking)이나 무한 헛돌기에 빠지지 않게 검증기(Verifier)를 분리하는 기법들을 집중 논의했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://jonathannen.com/principles-of-loop-engineering/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 에세이 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50903585" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (323댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: Beal's Conjecture Solved by OpenAI (2-way Cluster) -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 241점 · 180댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 14.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.09 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;OpenAI가 페르마의 마지막 정리를 특수 경우로 포함하는 '빌 추측(Beal's Conjecture)' 증명 프리프린트를 투하하다&quot; (2건 클러스터)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">github.com/openai/math — 2^57 이하 2.71억 개 후보 전수 검증 + 1/3 분량 증명 PDF 공개와 수학계 격론</span>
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
            <h3 class="minor-detail-headline">abc·샤누엘 추측 프리프린트 직후 이어진 <code>openai/math</code>의 100만 달러 상금 난제 도전과 하이브리드(이론+전수 탐색) 증명 논쟁</h3>
            <div class="minor-detail-subheadline">openai/math · Beal's Conjecture Preprint · 2^57 Bound &amp; 271M Candidate Enumeration · 2-Thread Cluster</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  그제 <code>openai/math</code> 저장소에 abc 추측과 샤누엘 추측 프리프린트를 올려 파문을 일으켰던 OpenAI가 이번에는 100만 달러 상금이 걸린 정수론 난제 <strong>빌 추측(Beal's Conjecture)</strong> 증명 PDF를 투하하며 HN 2개 스레드(<code>id=50902382</code> 155점 + <code>id=50905945</code> 86점, 합산 241점·180댓글)를 동시에 달궜습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[OpenAI 프리프린트 증명 구조]</strong> 정리 1.2(모든 반례는 <code>2^57</code> 미만에 존재함을 증명) &rarr; 보조정리 2.1(<code>271,433,350</code>개 후보 전수 탐색으로 반례 부재 확인)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN에서는 "기존 페르마의 마지막 정리 증명보다 3분의 1 길이로 더 일반적인 추측을 다뤘다"는 놀라움과 함께, "2.7억 개 후보의 컴퓨터 전수 검증과 정밀한 동료 심사·Lean 형식 검증 전 깃허브에 프리프린트부터 쏘아 올리는 행보가 학계 검증 문화를 시험하고 있다"는 논쟁이 뜨겁게 맞붙었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three.pdf" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="file-text"></i> 증명 프리프린트 PDF
              </a>
              <a href="https://news.ycombinator.com/item?id=50902382" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (134댓글)
              </a>
              <a href="https://news.ycombinator.com/item?id=50905945" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> 후속 스레드 (46댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: Jeff Geerling Xserve RAID Battery -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 91점 · 24댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.87 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;애플 엔터프라이즈 Xserve RAID 배터리 모듈을 뜯어봤더니 안에 iBook G3 노트북 배터리가 들어 있었다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">jeffgeerling.com — 2000년대 애플 서버 스토리지 캐시 보호 모듈의 기발한 하드웨어 부품 재활용 발굴기</span>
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
            <h3 class="minor-detail-headline">AI 홍수 속에서도 개발자들의 향수를 자극한 Jeff Geerling의 애플 레트로 서버 분해 포스트</h3>
            <div class="minor-detail-subheadline">Apple Xserve RAID · iBook G3 Battery Teardown · Hardware Engineering History</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  하드웨어 유튜버 겸 엔지니어 Jeff Geerling이 중고 장터에서 구한 애플 Xserve RAID의 쓰기 캐시 백업 배터리 모듈을 분해하던 중, 플라스틱 쉘 안쪽에 2000년대 초 소비자용 노트북인 <strong>iBook G3 배터리 셀 팩</strong>이 그대로 들어가 있던 사실을 발견해 91점을 받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[하드웨어 재사용의 미학]</strong> Xserve RAID 랙 서버 &rarr; 캐시 보존용 BBU 모듈 분해 &rarr; 기존 공급망 iBook G3 배터리 팩 + 커스텀 어댑터 보드 결합 발견
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  엔지니어들은 "새로운 배터리 금형과 인증을 바닥부터 밟는 대신 검증된 양산 부품을 영리하게 전용(Repurpose)한 애플 초기 엔터프라이즈 하드웨어 팀의 실용주의"와 함께, Xserve 서버 부활 프로젝트에 대한 추억을 나눴습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.jeffgeerling.com/blog/2026/xserve-raid-battery-module-ibook-battery/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 분해 포스트 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50903429" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (24댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: Simon Willison on GPT-6.3 Astra -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 894점 · 419댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 40.51 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;<code>GPT-6.3 Astra</code>는 비디오 생성과 3D 모델링 분야에서 괴물 같은 성능을 보여준다&quot; — Simon Willison 실사용기</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">simonwillison.net — 정식 출시 48시간 만에 입증된 코드 기반 3D 지오메트리·애니메이션 생성력과 419개 댓글 격론</span>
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
            <h3 class="minor-detail-headline">단순 픽셀 생성을 넘어 Three.js·Blender 코드와 공간 추론으로 3D 모델·영상 씬을 짜내는 차세대 모델의 첫 심층 해부</h3>
            <div class="minor-detail-subheadline">Simon Willison · GPT-6.3 Astra · 3D Modeling &amp; Video Creation · 419 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  AI 개발자 생태계의 대표적 실전 리뷰어 Simon Willison이 정식 공개 48시간 된 <strong><code>GPT-6.3 Astra</code></strong>를 테스트한 뒤 "비디오 제작과 3D 모델링에서 경이로운 도약을 이뤘다"고 평한 글이 894점·419댓글로 오늘 HN 전체 최상위권을 차지했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[시각-공간 코딩 도약]</strong> 텍스트/참고 이미지 입력 &rarr; 3D 공간 좌표·조명·카메라 동선 정밀 이해 &rarr; Three.js / Blender / 셰이더 씬 원샷 생성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  오늘 메인 Story 1(<code>Opensky</code>)과 GH B2(<code>Anyone3D</code>)가 모두 <code>GPT-6.3 Astra</code>를 기반으로 구축되었음이 입증하듯, 댓글란에서는 "텍스트 코딩의 병목이 걷히자 이제 공간·3D·멀티미디어 엔지니어링 영역이 본격적인 자동화 사정권에 들어왔다"는 실감이 쏟아졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://simonwillison.net/2026/Dec/13/astra-is-a-beast/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 리뷰 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50899404" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (419댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: Gemini Agent -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 619점 · 308댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 29.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.94 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;질문을 기다리지 않고 먼저 움직이는 선제적 AI 어시스턴트&quot; — 구글 <code>Gemini Agent</code> 공개</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">gemini.google — 수동적 챗봇에서 능동적 멀티스텝 실행 주체로 전환하는 Google Gemini의 에이전트 비전 (308댓글)</span>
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
            <h3 class="minor-detail-headline">Workspace·웹·모바일 생태계를 가로질러 사용자의 맥락을 파악하고 선제적으로 작업을 처리하는 Google Gemini Agent 발표</h3>
            <div class="minor-detail-subheadline">Google Gemini Agent · Proactive AI Assistant · Multi-Step Tool Execution · 308 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  구글이 공식 공개한 <strong><code>Gemini Agent</code></strong> 페이지가 619점·308댓글을 기록하며 큰 주목을 받았습니다. 사용자가 매번 창을 열어 프롬프트를 입력해야 반응하던 기존 수동 챗봇 패러다임을 넘어, 백그라운드 맥락과 도구를 연결해 복합 작업을 선제적으로(Proactive) 조율하고 제안하는 것이 핵심입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[수동 챗봇 → 선제 에이전트]</strong> 이벤트·컨텍스트 감지 &rarr; 다단계 도구 계획 수립 &rarr; 초안·일정·리서치 선제 실행 및 사용자 최종 승인 요청
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  토론에서는 구글 생태계(메일·캘린더·문서·브라우저)의 방대한 개인 컨텍스트가 결합될 때 발휘될 막강한 편의성과 동시에, "선제적 에이전트가 얼마나 사용자의 방해를 줄이고 프라이버시 경계를 지킬 수 있을지"에 대한 날카로운 검증 요구가 뒤따랐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://gemini.google/overview/agent/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> Gemini Agent 소개
              </a>
              <a href="https://news.ycombinator.com/item?id=50893169" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (308댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: No home. — Ethan Marcotte -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 538점 · 218댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.87 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;디자인 작업을 하던 중 화면 위에 파란 마이크가 켜진 AI 모달이 멋대로 튀어나왔다&quot; — Ethan Marcotte의 <code>No home.</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ethanmarcotte.com — 동의 없이 작업창을 침범하고 마이크를 활성화한 강제 AI UI에 대한 웹 디자인 선구자의 공포와 비판</span>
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
            <h3 class="minor-detail-headline">'반응형 웹 디자인'의 창시자가 폭로한, 사용자 동의 없는 AI 어시스턴트 팝업과 마이크 자동 활성화가 부른 신뢰 붕괴</h3>
            <div class="minor-detail-subheadline">Ethan Marcotte · Unsolicited AI UI · Microphone Consent Panic · 218 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  '반응형 웹 디자인(Responsive Web Design)'이라는 용어를 만든 유명 웹 디자이너 Ethan Marcotte가 클라이언트 웹사이트 작업을 하던 중, 툴이 사용자 허락도 없이 <strong>파란색 활성 마이크 아이콘이 빛나는 AI 어시스턴트 모달</strong>을 작업 화면 한가운데 띄워 공포에 휩싸였던 경험을 적어 538점·218댓글의 폭발적 공감을 얻었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[강제 AI UI의 신뢰 파괴]</strong> 비자발적 모달 팝업("카키 바지 입은 클리피") &rarr; 활성 마이크 아이콘 노출 &rarr; "녹음은 어디에 저장되는가?" 프라이버시 패닉 &amp; 도구 이탈
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  개발자와 디자이너들은 "마치 카키 바지와 플리스 조끼를 입은 현대판 클리피(Clippy) 같다"며, 소프트웨어 벤더들이 AI KPI를 채우려고 사용자의 집중과 프라이버시 경계를 침범할수록 오히려 '인간 통제형 오픈소스 도구'로의 대탈출만 가속화될 것이라고 입을 모았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://ethanmarcotte.com/wrote/no-home/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50894248" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (218댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
