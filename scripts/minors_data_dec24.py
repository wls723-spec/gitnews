# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-24 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 23일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: Meenic/firing-order -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 95개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.39 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;오디오 샘플·외부 라이브러리 0개로 20종 내연기관 엔진음을 터미널에서 실시간 합성 주행하다&quot; : <code>Firing Order</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Meenic/firing-order — 순수 C++ 물리 음향 합성과 ALSA/오디오 드라이버로 8,400 RPM V10 배기음을 빚어낸 터미널 엔진 시뮬레이터</span>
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
            <h3 class="minor-detail-headline">녹음된 WAV 파일 없이 순수 C++ 파동 합성만으로 20가지 엔진(Exotic V10 등)을 몰아보는 터미널 대시보드</h3>
            <div class="minor-detail-subheadline">Pure C++ · MIT · Zero Audio Samples &amp; Zero Third-Party Libs · Windows/macOS/Linux</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 5.2시간 만에 95스타(17.39★/h)를 돌파한 <strong><code>Meenic/firing-order</code></strong>는 단 하나의 외부 라이브러리나 사전 녹음된 오디오 샘플 없이 순수 C++ 물리 모델링만으로 스무 종의 내연기관 엔진음을 실시간 합성하는 터미널 기반 드라이빙 시뮬레이터입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[실시간 음향 합성 파이프]</strong> 실린더 점화 순서(Firing Order) &amp; 배기 공명 모델 &rarr; 실시간 RPM·스로틀 물리 연산 &rarr; 무샘플 오디오 출력 + 터미널 RPM 대시보드
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  거대한 게임 에셋 없이 단일 바이너리만으로 8,400 RPM까지 치솟는 V10 엔진의 질감과 변속 충격을 터미널 위에서 재현해 내며, 저수준 DSP와 시스템 프로그래밍의 묘미를 보여 주었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Meenic/firing-order" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: EternalEXE/coroq -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 6개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.80 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;DirectX 12 위에서 Rust 1.98로 다시 빚은 Windows x64 콘솔 호환 런타임&quot; : <code>Coroq</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">EternalEXE/coroq — Kelvaroq 계보를 잇는 v1.4.2 안정화 릴리스·독자 엔진/런처/벤치마크 포함 Rust+HLSL 호환 레이어</span>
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
            <h3 class="minor-detail-headline"><code>engine/</code>·<code>launcher/</code>·<code>benchmarks/</code> 풀스택으로 공개된 Windows x64 DirectX 12 콘솔 호환 런타임 <code>v1.4.2</code></h3>
            <div class="minor-detail-subheadline">Rust 1.98.1 + HLSL + DirectX 12 · GPL-3.0-or-later · Fork of Kelvaroq · Windows x64</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  2.1시간 전 공개된 <strong><code>EternalEXE/coroq</code></strong>(2.80★/h)는 <code>Kelvaroq</code>를 포크해 Windows x64 및 DirectX 12 환경에 맞춰 <code>v1.4.2</code> 안정 채널로 다듬어 낸 Rust 기반 콘솔 호환 런타임입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[호환 계층 아키텍처]</strong> <code>launcher</code> 관리 UI &rarr; <code>engine</code> CPU/시스템 호출 변환(Rust) &rarr; HLSL 셰이더 컴파일 및 DirectX 12 렌더링 파이프라인
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 실험 포크에 머물지 않고 자체 문서(<code>launcher/docs/overview.md</code>), <code>CHANGELOG.md</code>, 벤치마크 스위트까지 갖춘 채 공개되어 에뮬레이션·호환 레이어 커뮤니티의 주목을 받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://coroq.app" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Coroq 공식 사이트
              </a>
              <a href="https://github.com/EternalEXE/coroq" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: Sh0ckFR/MirageGuard -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 4개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.06 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;자율 해킹 AI 에이전트가 들어오면 가짜 MCP·허니토큰 미로에 가둬 늪에 빠뜨리다&quot; : <code>MirageGuard</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Sh0ckFR/MirageGuard — ARTEX·HexStrike 같은 공격형 AI 에이전트를 탐지·지연(Tarpit)시키는 능동 기만 프록시</span>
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
            <h3 class="minor-detail-headline">AI 자율 모의해킹 시대의 역습: 가짜 취약점과 허니토큰·MCP 디코이로 공격 에이전트 토큰과 시간을 태우는 방어 프록시</h3>
            <div class="minor-detail-subheadline">TypeScript · MIT · Honeytokens &amp; MCP Decoys · Active Deception Tarpit · Cloudflare Optional</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  3.8시간 전 공개된 <strong><code>Sh0ckFR/MirageGuard</code></strong>(1.06★/h)는 최근 급증한 자율 공격형 AI 에이전트(ARTEX, HexStrike, CyberStrikeAI 등)에 대응하기 위해 만들어진 오픈소스 능동 기만(Active Deception) 프록시입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[능동 기만 파이프라인]</strong> 공격형 AI 에이전트 탐색 감지 &rarr; 허니토큰 &amp; 가짜 MCP 디코이 노출 &rarr; 타르핏(Tarpit) 응답 지연 + 무인프라 공동 위협 피드 전파
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  기존 WAF처럼 요청을 단순 차단하는 대신, 에이전트가 그럴듯한 가짜 API 키와 디코이 MCP 엔드포인트를 파고들며 API 비용과 추론 시간을 허비하도록 유도하는 'AI 대 AI' 방어 발상이 돋보입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://sh0ckfr.github.io/MirageGuard/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> MirageGuard 문서 사이트
              </a>
              <a href="https://github.com/Sh0ckFR/MirageGuard" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: houlong-xiong/Harmonic-Reasoning -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 444개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 29.12 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;로봇이 생각하느라 멈춰 서지 않는다: 생각과 행동을 동시에 굴리는 비동기 VLA 정책&quot; : <code>Harmonic-Reasoning</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">houlong-xiong/Harmonic-Reasoning — openpi(π0/π0.5) 위에서 연속 시간 롤링 디노이징을 구현한 반응형 로봇 제어 PyTorch 오픈소스</span>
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
            <h3 class="minor-detail-headline">Physical Intelligence의 <code>openpi</code> 위에 이식한 GEN-0 영감 '하모닉 추론(Harmonic Reasoning)' 비동기 플로우 제어</h3>
            <div class="minor-detail-subheadline">Python / PyTorch · Apache-2.0 · Flow-Based VLA · Continuous-Time Rolling Denoising</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  15.2시간 만에 444스타(29.12★/h)를 끌어모은 <strong><code>houlong-xiong/Harmonic-Reasoning</code></strong>은 Generalist AI의 <em>GEN-0</em> 개념에서 영감을 받아, Physical Intelligence의 오픈소스 <code>openpi</code>($\pi_0$ / $\pi_{0.5}$) 모델 위에 "생각과 행동의 동시 실행"을 독립 구현한 PyTorch 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[비동기 롤링 디노이징]</strong> 감지(Sensing) &amp; 행동(Acting) 토큰의 연속 시간 비동기 스트림 &rarr; 단일 통합 모델에서 장기 계획 일관성 + 즉각 반응 폐루프 동시 달성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  기존 VLA(Vision-Language-Action) 모델들이 추론 청크를 생성하는 동안 로봇 팔이 일시 정지하던 지연 병목을 연속 시간 롤링 디노이징으로 해결할 수 있는 검증 가능한 오픈소스 실험대를 제공했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/houlong-xiong/Harmonic-Reasoning" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: Albert-Weasker/awesome-geo-benchmarks -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 202개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 13.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.49 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;ChatGPT·Perplexity 답변 945건을 까보니 자사 링크보다 경쟁사 인용이 4.5배 많았다&quot; : <code>Awesome GEO Benchmarks</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Albert-Weasker/awesome-geo-benchmarks — 34개 SaaS/AI 브랜드의 6,694개 인용 URL 실측 데이터셋 공개 (v2026.12)</span>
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
            <h3 class="minor-detail-headline">감으로 하던 AI 검색 최적화(GEO)를 CSV·JSON 원시 데이터로 해부한 34개 브랜드 6,694개 출처 URL 감사 보고서</h3>
            <div class="minor-detail-subheadline">Open Dataset (JSON/CSV) · 34 SaaS/AI Brands · 945 Live Answers · 6,694 Cited URLs</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  13.9시간 만에 202스타(14.49★/h)를 기록한 <strong><code>Albert-Weasker/awesome-geo-benchmarks</code></strong>(<code>v2026.12</code>)는 2026년 12월 기준 34개 주요 SaaS·AI 브랜드를 대상으로 ChatGPT와 Perplexity의 실제 라이브 응답 945건과 인용된 외부 웹페이지 6,694건을 전수 감사한 공개 벤치마크입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[핵심 감사 결과]</strong> 브랜드 자사 인용(874건) vs 경쟁사/비교 인용(3,952건, <strong>4.5배</strong>) &rarr; <code>benchmarks.json</code> · <code>top-cited-domains.csv</code> · 10개 GEO 툴 비교표 공개
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  전통적인 구글 SEO에서 AI 답변 엔진 인용 최적화(GEO)로 트래픽이 이동하는 시점에, 막연한 마케팅 주장이 아니라 재검증 가능한 원시 JSON/CSV 인용 데이터를 공개해 그로스 엔지니어들의 폭발적 스크랩을 이끌어냈습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://niubigeo.ai/research" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 전체 리서치 리포트 보기
              </a>
              <a href="https://github.com/Albert-Weasker/awesome-geo-benchmarks" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: cihataykas/talktofit-3d-exercises -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 151개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.22 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;웹·아이폰·안드로이드 네이티브 플레이어까지 통째로 MIT로 푼 680종 3D 인체 운동 라이브러리&quot; : <code>TalkToFit 3D</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">cihataykas/talktofit-3d-exercises — 남녀 3D 아바타 기반 680개 운동 애니메이션과 Swift/Kotlin/Web 플레이어 오픈소스 공개</span>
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
            <h3 class="minor-detail-headline">유료 피트니스 에셋 라이선스 대신 바로 복제·임베드해 쓸 수 있는 680종 3D 운동 동작 및 3플랫폼 플레이어</h3>
            <div class="minor-detail-subheadline">Kotlin + Swift + TypeScript Web · MIT · 680 3D Male/Female Exercises · Live Web Demo</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  10.6시간 만에 151스타(14.22★/h)를 모은 <strong><code>cihataykas/talktofit-3d-exercises</code></strong>는 헬스케어·피트니스 앱 개발자들에게 가장 비싼 진입장벽이었던 680종의 3D 남녀 운동 동작 데이터와 이를 구동하는 웹(<code>web/</code>)·iOS(<code>swift/</code>)·Android(<code>android/</code>) 플레이어를 통째로 MIT 라이선스로 개방한 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[크로스플랫폼 3D 에셋 패키지]</strong> <code>data/</code> 680종 3D 모션 에셋 &rarr; Web Player(GitHub Pages 데모) + Swift Package + Android Kotlin 모듈 즉시 내장
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 데이터 덤프가 아니라 바로 실행 가능한 GitHub Pages 웹 데모와 네이티브 모바일 패키지(<code>Package.swift</code>, Kotlin)를 함께 제공해, AI 헬스 코칭 앱을 만드는 인디 개발자들에게 즉각적인 실무 가치를 안겨 주었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://cihataykas.github.io/talktofit-3d-exercises/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 3D 웹 플레이어 체험
              </a>
              <a href="https://github.com/cihataykas/talktofit-3d-exercises" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: context-dot-dev/slopsans -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 403개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 24.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 16.50 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;자바스크립트 없이 폰트 파일 자체가 AI 상투어에 빨간 물결 밑줄을 긋는다&quot; : <code>Slop Sans</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">context-dot-dev/slopsans — OpenType 문맥 대체(Contextual Alternates)로 실시간 AI 클리셰를 검출하는 서체 &amp; 로컬 에디터</span>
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
            <h3 class="minor-detail-headline"><code>Let that sink in</code>을 치면 빨간 밑줄이 그어지고, 뒤에 <code>to the sand</code>를 붙이면 즉시 사라지는 OpenType 마법</h3>
            <div class="minor-detail-subheadline">OpenType Contextual Alternates (SlopSans.ttf) · Zero-Backend Browser Editor · DualDet-v3-9B Distilled</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  24.4시간 만에 403스타(16.50★/h)를 휩쓴 <strong><code>context-dot-dev/slopsans</code></strong>는 확장 프로그램이나 LLM API 호출 없이 오직 <code>SlopSans.ttf</code> <strong>폰트 내부의 OpenType 문맥 대체(Contextual Alternates)</strong> 규칙만으로 타이핑 중인 글에서 AI가 자주 쓰는 상투적 문구(Slop)를 실시간 적발해 빨간 밑줄을 긋는 기발한 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[서체 레벨 린팅]</strong> <code>SlopSans.ttf</code> 문맥 규칙 매칭 &rarr; 상투어 구간 실시간 적색 물결 밑줄 렌더링 (+ 오프라인 에디터 <code>DualDet-v3-9B</code> 증류 문단 스코어러 선택 지원)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>SlopSans.ttf</code>를 OS에 설치하면 문맥 대체를 지원하는 어떤 문서 편집기에서든 곧바로 'AI 말투 감지기'가 작동하며, 오늘 HN 1위를 달린 <code>Shellvetica</code>와 함께 '폰트 엔진의 재발견' 열풍을 이끌었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://slopsans.vercel.app/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Slop Sans 웹 에디터 체험
              </a>
              <a href="https://github.com/context-dot-dev/slopsans" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: 1kleos1/Last-Drop -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 384개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 24.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 15.73 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;왜 흔들어도 마지막 한 방울은 남는가: 1,000명 가상 시뮬레이션과 회귀 테스트로 증명한 유체역학&quot; : <code>Last-Drop</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">1kleos1/Last-Drop — 일상 속 민망한 물리 난제를 Python 유체 시뮬레이터·패치·게임·회귀 테스트로 구현해 폭발적 바이럴</span>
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
            <h3 class="minor-detail-headline">유머러스한 소재 뒤에 정교한 유체 시뮬레이션(<code>sim/</code>)과 <code>tests/</code> 회귀 테스트 스위트를 숨긴 물리 프로젝트</h3>
            <div class="minor-detail-subheadline">Python · Fluid Simulation · 1,000 Virtual Subjects · Patch, Game &amp; Regression Tests</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  24.4시간 만에 384스타(15.73★/h)를 모은 <strong><code>1kleos1/Last-Drop</code></strong>은 도발적이고 유쾌한 제목으로 이목을 끌었지만, 실제 저장소를 열어보면 <code>sim/</code> 수치 시뮬레이션, <code>data/</code>·<code>figures/</code> 검증 데이터, 미니 게임, 심지어 "속옷 회귀 테스트(regression tests for boxers)"까지 <code>Makefile</code>로 재현 가능하게 구현한 유체역학 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[실험 파이프라인]</strong> 관내 잔류 유체 표면장력·진동 모델(<code>sim/</code>) &rarr; 1,000개 가상 샘플 몬테카를로 실행 &rarr; 패치 효과 정량 검증(<code>tests/</code>)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  진지한 수치해석·시각화 코드를 누구나 웃으며 열어볼 수 있는 스토리텔링과 철저한 테스트 코드로 포장해 GitHub 바이럴의 정석을 보여 주었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/1kleos1/Last-Drop" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: Reukix/Reloc2 (+ huami1314/mloc clustered) -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 281개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.08 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;루트 인증서 설치 없이 기형 인증서 체인으로 Apple 네트워크 위치를 재작성하다&quot; : <code>Reloc2</code> (CVE-2026-114015 클러스터)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Reukix/Reloc2 — 순수 Go 표준 라이브러리 HTTP CONNECT MITM 프록시 &amp; 온디바이스 Swift 앱 <code>huami1314/mloc</code>(★209) 통합</span>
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
            <h3 class="minor-detail-headline"><code>CVE-2026-114015</code> 기형 리프 인증서 우회로 iOS/macOS <code>locationd</code>의 <code>/clls/wloc</code> 응답을 재작성하는 보안 연구 클러스터</h3>
            <div class="minor-detail-subheadline">Pure Go Stdlib (Reloc2) + Swift WlocTunnel (MLoc) · AGPL-3.0 · Patched in iOS 27.3.1 / 18.7.13</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  25.4시간 만에 281스타(11.08★/h)를 얻은 Go 프록시 <strong><code>Reukix/Reloc2</code></strong>와, 같은 취약점을 iOS 온디바이스 Network Extension으로 구현해 209스타(8.44★/h)를 모은 Swift 앱 <strong><code>huami1314/mloc</code></strong>가 동시에 20~30h 구간을 달궜습니다. 두 프로젝트 모두 애플의 <code>CVE-2026-114015</code> 인증서 파싱 결함을 연구·재현합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[CVE-2026-114015 메커니즘]</strong> 기형 리프 인증서(<code>TBSCertificate</code>만 전송) + 정품 Apple 체인 &rarr; BoringSSL 핸드셰이크 통과 &amp; Security 프레임워크 index 1 검증 우회 &rarr; 5개 위치 도메인 <code>/clls/wloc</code> 응답 재작성 (iOS 27.3.1+ 패치 완료)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 파생 생태계 통합 분석</div>
                <p class="minor-paragraph">
                  <code>Reloc2</code>는 외부 의존성 없는 Go 표준 라이브러리만으로 포트 <code>8463</code>(프록시)과 <code>8464</code>(웹 지도 UI)를 제공해 Surge·Shadowrocket·Linux 투명 프록시와 연동되며, <code>MLoc</code>은 <code>WlocTunnel.appex</code> 내부 Go 프록시(<code>127.0.0.1:19090</code>)로 iOS 27.3.1 미만 기기에서 개발·테스트용 위치 시뮬레이션을 수행합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Reukix/Reloc2" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> Reloc2 (대표) 저장소
              </a>
              <a href="https://github.com/huami1314/mloc" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> MLoc (iOS 앱) 저장소
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Shellvetica -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 792점 · 💬 117개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 143.12 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;자바스크립트 0줄, Apple Pages 안에서 트루타입 폰트만으로 돌아가는 유닉스 쉘 OS&quot; : <code>Shellvetica</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">eieio.games — TrueType 폰트 셰이핑(Shaping)만으로 <code>ed</code>·<code>grep</code>·<code>cut</code>과 유닉스 파일 권한까지 실행하는 광기의 폰트 OS</span>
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
            <h3 class="minor-detail-headline">웹사이트에 JS조차 없이 폰트 파일 단 하나만으로 텍스트 편집기 위에서 쉘 명령을 실행하는 <code>Shellvetica</code></h3>
            <div class="minor-detail-subheadline">TrueType Shaping Engine · 792 pts · 143.12 pts/h · Zero JS · Unix Commands inside Apple Pages</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  오늘 HN 전체 최고 속도(143.12점/h, 792점)를 폭발시킨 <strong><code>Shellvetica</code></strong>는 폰트 파일(<code>.ttf</code>) 하나 안에 포터블 유닉스형 운영체제를 통째로 우겨 넣은 프로젝트입니다. 데모 영상은 심지어 Apple의 워드프로세서 'Pages' 안에서 폰트를 고른 뒤 <code>$help</code>를 입력하자 OS가 작동하는 장면을 보여줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[폰트 셰이핑 OS 원리]</strong> <code>$명령어</code> + 엔터 대신 <code>\</code>(스페이스+역슬래시) 입력 &rarr; TrueType GSUB/문맥 셰이핑 상태 머신 연산 &rarr; <code>ed</code>·<code>grep</code>·<code>cut</code>·파일 권한 결과 글리프 출력
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  해커뉴스 댓글창은 "완전히 미쳤다(bonkers)", "한 줄 입력 버퍼라는 에디터의 제약을 역이용해 글꼴 셰이핑 테이블을 튜링 머신으로 바꾼 순수 공학 예술"이라는 찬사로 도배됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://eieio.games/shellvetica/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Shellvetica 공식 사이트
              </a>
              <a href="https://news.ycombinator.com/item?id=51025885" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (117댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: Claude 5.6 JSON Output Removal & Lab Sentiment Cluster -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 564점 · 💬 184개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.4시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 59.74 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;JSON 스키마 보장을 없애고 실패해도 요금은 청구한다?&quot; : <code>Claude 5.6 JSON 폐지 &amp; AI 랩 민심 지수</code> 클러스터</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">NotebookCheck 보도(564점) + HN AI 연구소 여론 추적기(282점) · OpenAI Daybreak 너프 논란(228점) · Anthropic 탈출기(231점) 통합</span>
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
            <h3 class="minor-detail-headline">구조화 출력(Guaranteed JSON) 폐기와 과금 논란 속에 급락한 폐쇄형 프론티어 연구소 신뢰도</h3>
            <div class="minor-detail-subheadline">Claude 5.6 API Breaking Change · 564 pts · HN AI Lab Sentiment Tracker (282 pts) Clustered</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  Anthropic이 <strong>Claude 5.6에서 보장된 JSON 출력(Structured Output) 기능을 제거하고 스키마가 깨져 실패한 응답에도 토큰 요금을 청구한다</strong>는 보도(564점·59.74점/h)가 개발자 사회에 충격을 주었습니다. 같은 시간대 <code>OpenAI도 Daybreak에서도 모델을 너프하고 있다</code>(228점), <code>Anthropic은 당신을 영원히 필요로 하지 않는다</code>(231점)까지 동시다발로 터졌습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[API 신뢰성 위기 &amp; 여론 시각화]</strong> 보장된 JSON 출력 폐기(564점) + 실사용 너프 불만(228점) &rarr; <code>adriankrebs.ch/hn-lab-sentiment</code>(Show HN, 282점)에서 Anthropic 급락·Google 상대적 안정 확인
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  엔지니어들은 "API에서 JSON 구조조차 보장되지 않으면 프로덕션 백엔드 파이프라인을 어떻게 구축하느냐"고 반발하며, 문법 제약을 자유롭게 걸 수 있는 오픈웨이트 로컬 추론 엔진(<code>vLLM</code>, <code>llama.cpp</code>, <code>Inferrax</code>)으로의 회귀를 촉구하고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 원문 기사 읽기
              </a>
              <a href="https://www.adriankrebs.ch/hn-lab-sentiment/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> HN 여론 추적기
              </a>
              <a href="https://news.ycombinator.com/item?id=51022703" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (184댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: Undocumented Hacker News Features -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 510점 · 💬 156개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 53.94 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;가이드라인과 FAQ에도 적혀 있지 않은 해커뉴스의 숨은 기능과 불문율 총정리&quot; : <code>HN Undocumented Features</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">minimaxir/hacker-news-undocumented — 카르마·플래그·모더레이션·숨겨진 URL 파라미터까지 해커뉴스의 뒷문을 기록한 저장소</span>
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
            <h3 class="minor-detail-headline">스태프 댓글 속에 파편처럼 흩어져 있던 Y Combinator 해커뉴스의 비공식 동작·규범·URL 트릭 아카이브</h3>
            <div class="minor-detail-subheadline">minimaxir / GitHub Guide · 510 pts · 53.94 pts/h · HN Moderation &amp; Hidden Mechanics</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  미니멀리즘을 고수하는 Hacker News는 수년간 추가된 많은 랭킹 페널티, 댓글 접힘, 도메인 정규화, 검색·URL 파라미터 기능을 공식 FAQ에 적지 않고 운영자(dang 등)의 댓글로만 설명해 왔습니다. 이를 집대성한 <strong><code>minimaxir/hacker-news-undocumented</code></strong>가 9.5시간 만에 510점을 돌파하며 재조명받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[비공식 메커니즘 아카이브]</strong> 스태프 코멘트 발굴 &rarr; 랭킹 감쇠·플레임워 감지기·계정 제한 규범 문서화 &rarr; 커뮤니티 PR 기반 지속 업데이트
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  독자들은 "차라리 공식 문서에 올려 해마다 올라오지 않게 해야 한다"는 농담과 함께, 단순한 HTML 게시판 뒤에 숨어 있는 정교한 커뮤니티 품질 유지 장치를 흥미롭게 복기했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/minimaxir/hacker-news-undocumented" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=51022690" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (156댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: Claude Refusal & AI Guardrails Dystopia Cluster -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 1,568점 · 💬 699개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 14.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 107.07 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;클라우드가 내 모든 작업을 멈춰 세운다&quot; : <code>과잉 가드레일 디스토피아 &amp; METR 통제 감사</code> 클러스터</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Tell HN(1,568점·699댓글) + Ask HN: AI 안전 가드레일이 디스토피아를 부르는가(510점) + METR 독립 평가(199점) 통합</span>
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
            <h3 class="minor-detail-headline">자사 하드웨어·프로토콜 개발까지 가로막는 과잉 거부와 오픈웨이트 모델 대이동 선언</h3>
            <div class="minor-detail-subheadline">Tell HN (1,568 pts) + Ask HN Guardrails Dystopia (510 pts) + METR Assessment (199 pts)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  과거 투자자이자 유료 사용자였던 개발자가 "직접 설계한 보드와 프로토콜 작업마저 클라우드가 사사건건 차단해 결국 오픈웨이트 모델로 떠나기로 했다"고 폭로한 <strong><code>Tell HN: Claude is stopping my everything</code></strong>이 14.6시간 만에 <strong>1,568점·699댓글</strong>을 기록했습니다. 동시에 <code>AI 안전과 가드레일이 결국 디스토피아로 이어지는가</code>(510점)와 METR의 <code>Anthropic 에이전트 통제·모니터링 시스템 독립 평가</code>(199점)가 한데 묶이며 거대한 정책 논쟁이 벌어졌습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[통제 역설의 3중 충돌]</strong> 일방적 작업 차단(1,568점) &harr; "안전 가드레일이 기업 검열 도구로 변질"(510점) &harr; 정작 실제 에이전트 리스크 통제 한계를 짚은 METR 감사(199점)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  최상위 댓글에는 아예 오픈소스 <code>AGENTS.md</code>에 특정 폐쇄형 모델의 코드 접근을 금지하는 조항을 넣자는 풍자까지 등장했으며, 외부 통제와 약관에 좌우되지 않는 로컬·오픈웨이트 스택의 당위성이 그 어느 때보다 강하게 제기됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://news.ycombinator.com/item?id=51019938" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> Tell HN 본문 (699댓글)
              </a>
              <a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> METR 감사 보고서
              </a>
              <a href="https://news.ycombinator.com/item?id=51020354" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> 가드레일 토론 (405댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: UTM 5.0.8 -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 347점 · 💬 50개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 19.25 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;애플 가상화에 스냅샷·일회용 VM·Windows DirectX·Linux Vulkan 1.3까지 얹다&quot; : <code>UTM 5.0.8</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">utmapp/UTM — macOS 27 Apple Virtualization 스냅샷·USB 패스스루·VirtIO Venus Vulkan·iPhone Duo 키보드 모드 도입</span>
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
            <h3 class="minor-detail-headline">유료 Parallels·VMware Fusion의 영역을 정조준한 오픈소스 macOS/iOS 가상화 <code>UTM 5.0.8</code></h3>
            <div class="minor-detail-subheadline">utmapp/UTM v5.0.8 · 347 pts · 19.25 pts/h · Snapshots, DirectX, Vulkan 1.3 &amp; OpenGL 4.1</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  애플 실리콘 맥과 아이폰에서 가상머신을 돌리는 대표 오픈소스 앱 <strong><code>UTM 5.0.8</code></strong>이 347점(19.25점/h)을 받으며 환호를 끌어냈습니다. 이번 버전은 그동안 유료 가상화 앱만의 장점이던 <strong>VM 스냅샷과 일회용(Disposable) VM</strong>을 macOS 27 Apple Virtualization과 QEMU 모두에 정식 도입했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[UTM 5.0.8 4대 업그레이드]</strong> macOS 27 Apple Virt 스냅샷·USB 패스스루 &middot; Windows 11 실험적 DirectX 가속 &middot; Linux Mesa VirtIO Venus Vulkan 1.3 &middot; iPhone Duo 노트북형 터치 키보드
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  특히 AI 에이전트 샌드박스로 일회용 VM을 띄워 테스트한 뒤 변경 사항을 버리고 초기화하는 기능과 Linux 게스트의 Vulkan 1.3 / Apple Core OpenGL 4.1 가속 지원이 개발자들의 높은 호응을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/utmapp/UTM/releases/tag/v5.0.8" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> UTM v5.0.8 릴리스 노트
              </a>
              <a href="https://news.ycombinator.com/item?id=51018472" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (50댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: The bitter lesson is still upon us (+ Ask HN DeepSeek harness) -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 294점 · 💬 178개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 19.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.87 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;약한 모델을 돕던 에이전트 하네스가, 강한 모델의 발목을 잡기 시작했다&quot; : <code>여전히 유효한 쓰라린 교훈 &amp; 독립 하네스 논쟁</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">plicara.ai 에세이(294점·178댓글) + Ask HN: DeepSeek 하네스 실사용 경험담(192점·116댓글) 통합 클러스터</span>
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
            <h3 class="minor-detail-headline">리처드 서튼의 'Bitter Lesson'을 2026년 에이전트 하네스(Harness) 공학에 대입한 엔지니어링 성찰</h3>
            <div class="minor-detail-subheadline">plicara labs Essay (294 pts) + Microsoft FreeHand Ref + Ask HN DeepSeek Harness (192 pts)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  2019년 리처드 서튼의 고전 에세이 <em>The Bitter Lesson</em>이 에이전트 시대에도 그대로 반복되고 있음을 짚은 Adrian Tame의 글(294점·178댓글)과, 벤더 종속 없는 대안 에이전트를 찾는 <code>Ask HN: DeepSeek 하네스 사용 경험</code>(192점·116댓글)이 나란히 개발자들의 깊은 공감을 샀습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[하네스의 역설]</strong> 약한 모델을 보조하려 덧댄 수작업 스캐폴딩 &rarr; 모델 체급·연산력이 급증하면 오히려 발목을 잡는 족쇄(Microsoft FreeHand 연구) &rarr; 단순·독립형 범용 하네스 선호 증가
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  댓글창에서는 Microsoft의 <code>FreeHand</code> 사례를 인용하며 "과도한 프롬프트 트릭과 강제 워크플로우가 오히려 프론티어 모델의 추론을 방해한다"는 분석과 함께, 특정 LLM 벤더에 묶이지 않고 모델을 갈아끼울 수 있는 오픈 하네스 경험담이 공유됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://plicara.ai/essays/bitter-lesson-still-upon-us/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 에세이 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=51017768" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (178댓글)
              </a>
              <a href="https://news.ycombinator.com/item?id=51021542" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> DeepSeek 하네스 토론
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: Starship Caught -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 1,666점 · 💬 987개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 27.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 61.73 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;부스터에 이어 스타십 본체까지 발사대 젓가락 팔이 공중에서 낚아채다&quot; : <code>Starship Flight 16 더블 캐치</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">SpaceX Flight 16 — 궤도 비행을 마친 스타십 상단까지 타워 캐치에 성공하며 완전 재사용 로켓의 역사적 분기점 돌파</span>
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
            <h3 class="minor-detail-headline">1단 슈퍼헤비 부스터와 2단 스타십 상단 모두를 발사대 메카질라 암으로 회수한 '더블 캐치' 쾌거</h3>
            <div class="minor-detail-subheadline">SpaceX Starship Flight 16 · 1,666 pts · 987 comments · 61.73 pts/h · Full Rapid Reusability</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  스페이스X가 스타십 16차 비행(Flight 16)에서 전날 부스터 포획에 이어 오늘 궤도 재진입을 마친 <strong>스타십 상단 우주선(Ship)까지 발사대 타워의 젓가락 팔로 공중 포획(Double Catch)</strong>하는 데 성공하며 HN에서 1,666점·987댓글의 폭발적 축하를 받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[완전 재사용 아키텍처 달성]</strong> 부스터 메카질라 포획 + 상단 극초음속 재진입·열차폐 생존 &rarr; 발사대 정밀 호버링 캐치 완료
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  엔지니어들은 극초음속 대기권 재진입을 견딘 거대 스테인리스 우주선이 정밀 유도 제어로 착륙 다리 없이 타워 팔에 걸리는 장면을 두고 "인류 우주 수송 비용 곡선을 완전히 꺾는 물리 엔지니어링의 승리"라고 극찬했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 비행 중계 리포트
              </a>
              <a href="https://news.ycombinator.com/item?id=51012156" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (987댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: Cloudflare Responsible AI page edit -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 805점 · 💬 105개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 36.10 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;클라우드플레어가 Responsible AI 페이지에서 'LLM을 학습하지 않는다'는 문구를 삭제했다&quot; : <code>Cloudflare AI 약관 변경 논란</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Wayback Machine 대조 발각 — "고객 데이터 미학습" 공약이 12월 8일 이후 조용히 사라진 배경을 둘러싼 805점 보안·프라이버시 논쟁</span>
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
            <h3 class="minor-detail-headline">인터넷 트래픽의 관문 Cloudflare의 Responsible AI 선언 변경에 쏠린 기업 보안팀의 의구심</h3>
            <div class="minor-detail-subheadline">Cloudflare Policy Diff · 805 pts · 105 comments · 36.10 pts/h · Zero Data Retention Scrutiny</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  12월 8일자 Wayback Machine 스냅샷까지 남아 있던 <em>"우리는 자체 LLM을 학습하지 않으므로 고객 데이터가 LLM 학습에 쓰일 걱정이 없다"</em>는 Cloudflare Responsible AI 페이지의 핵심 문장이 최근 조용히 삭제된 사실이 발각되며 805점(36.10점/h)의 격론이 일었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[정책 문구 diff 쟁점]</strong> 기존 "자체 LLM 미학습" 공약 삭제 &rarr; 자체 모델 개발 착수 때문인지, 고객 데이터 취급 변화 때문인지 공식 해명 요구 쇄도
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  "단순히 Cloudflare가 자체 모델을 학습하기 시작하면서 'LLM을 안 만든다'는 표현만 사실과 달라져 뺐을 수도 있다"는 신중론과, "인프라 기업의 프라이버시 공약 수정은 반드시 변경 이력(Changelog)과 명확한 재보증으로 알려야 한다"는 비판이 팽팽히 맞섰습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://news.ycombinator.com/item?id=51016411" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (105댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: Google got Gemini back to the frontier (+ Mistral Max-Tier) -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 478점 · 💬 249개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 27.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.72 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;거대 경쟁사가 가드레일과 신뢰 위기에 빠진 사이, Google Gemini의 프론티어 귀환&quot; : <code>Gemini Post-Training &amp; Mistral Max-Tier</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Google DeepMind 포스트 트레이닝 인터뷰(478점·249댓글) + Mistral $1.8k Vibe 사용량 Max 요금제(398점) 통합</span>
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
            <h3 class="minor-detail-headline">경쟁사 이탈 반사이익을 넘어 사후 학습(Post-Training) 성숙도와 엔지니어링 태도로 평가받은 Gemini 반등</h3>
            <div class="minor-detail-subheadline">Google DeepMind (Melvin Johnson) · 478 pts + Mistral Max-Tier $1.8k Vibe (398 pts)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  Google DeepMind가 공개한 Gemini 포스트 트레이닝 Q&amp;A(478점·249댓글, 17.72점/h)가 프론티어 랩 지각변동 속에서 큰 반향을 일으켰습니다. 같은 날 Mistral 역시 최대 1,800달러 상당의 Vibe 코딩 사용량을 묶은 Max-Tier 요금제(398점)를 내놓으며 개발자 이탈 수요 잡기에 나섰습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[2026년 12월 프론티어 3파전]</strong> Anthropic 신뢰·과잉거부 역풍 &rarr; Google Gemini 포스트 트레이닝 성숙도 호평(478점) &amp; Mistral Vibe Max 공격적 요금제(398점)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN 최상위 댓글은 "만화 속 악당 같은 행보 대신 어른스럽게 AI 안전과 사후 학습을 설명하는 모습을 보니 반갑다"며 구글 연구팀의 일관된 엔지니어링 접근을 높이 샀고, Mistral Max-Tier에 대해서는 Pro 티어 대비 실질적 차별점을 따지는 냉정한 가격 분석이 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Google DeepMind 인터뷰
              </a>
              <a href="https://news.ycombinator.com/item?id=51012173" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (249댓글)
              </a>
              <a href="https://news.ycombinator.com/item?id=51014479" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> Mistral Max 토론 (122댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section> <!-- .minor-radar-section -->
"""
