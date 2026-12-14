# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-15 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 14일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: philschmidd/veyra-wallet -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 1,246개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 126.92 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;양자 내성 ML-DSA-65 서명과 AES-256 금고를 단일 오프라인 HTML 한 장에 담다&quot; : Veyra</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">philschmidd/veyra-wallet — 포스트-퀀텀 서명 검증과 암호화 스냅샷 백업을 지원하는 로컬 지갑 시뮬레이터 (TypeScript)</span>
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
            <h3 class="minor-detail-headline">외부 서버·API 키 없이 단일 HTML 파일만으로 양자 내성 서명·전송·영수증 검증을 시연하는 포스트-퀀텀 월렛</h3>
            <div class="minor-detail-subheadline">TypeScript · React · Vite · @noble/post-quantum (ML-DSA-65) · AES-256 Vault</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  공개 9.8시간 만에 1,246스타를 모은 <strong><code>philschmidd/veyra-wallet</code></strong>은 다가오는 양자컴퓨터 위협에 대비해 차세대 격자 기반 표준 서명 알고리즘인 <code>ML-DSA-65</code>를 브라우저 단에서 직접 체험·검증할 수 있도록 만든 로컬 지갑 시뮬레이터입니다. TypeScript·React와 <code>@noble/post-quantum</code> 라이브러리를 결합해, 빌드 후 생성되는 단일 휴대용 <code>dist/index.html</code>을 열면 계정이나 네트워크 없이도 6개 자산 포트폴리오, 스왑, 전송 서명과 영수증 서명 검증을 테스트할 수 있습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[포스트-퀀텀 로컬 금고 흐름]</strong> 모의 전송 작성 &rarr; <code>ML-DSA-65</code> 트랜잭션 서명 &rarr; 영수증 독립 검증 &rarr; <code>AES-256</code> 암호화 스냅샷 백업·잠금
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  비록 실제 온체인 자금을 다루지 않는 미감사(Unaudited) 프로토타입임을 명확히 경고하고 있지만, 서명·리플레이 방지·금액 규칙·암호화 백업 단위 테스트와 Playwright 모바일 E2E 테스트까지 완비되어 포스트-퀀텀 지갑 UX의 레퍼런스로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/philschmidd/veyra-wallet" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: soflomart/proof-of-humanity -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 233개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 45.82 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 슬롭과 크롤러가 지배한 인터넷 위에 인간 전용 웹4 레이어를 세우다&quot; : Web4 Proof of Humanity</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">soflomart/proof-of-humanity — 인간성 증명·창작 과정 증명(Proof-of-Process)·AI 크롤러 방어 게이트웨이 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">외부 런타임 의존성 0개의 엄격한 TypeScript로 인간 창작 과정 증명·봇 403 차단·2022년 이전 인간 웹 아카이브를 구현한 Web4 스택</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · TypeScript (Strict) · Node.js 22.18+ · Zero Runtime Dependencies · 40 Passing Tests</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  5.1시간 만에 233스타를 끌어모은 <strong><code>soflomart/proof-of-humanity</code></strong>는 생성형 AI 콘텐츠가 웹을 뒤덮는 상황에서 "진짜 인간이 만들고 인간만 접근하는 웹 계층(<code>web4/0.4</code>)"을 프로토콜 수준에서 구현하려는 시도입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Web4 인간 전용 레이어]</strong> Proof of Personhood(인격 증명) + Proof-of-Process(창작 과정 검증) &rarr; Agent Shield(AI 봇 <code>403</code> 차단) &rarr; Pre-2022 아카이브
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 캡차(CAPTCHA)를 넘어 결과물이 아닌 창작 과정을 증명하는 Proof-of-Process와 <code>agent-shield.ts</code> 게이트웨이 방어를 외부 런타임 의존성 0개(Zero Deps)로 깔끔하게 패키징해 AI 시대 웹 신뢰 인프라 논의에 불을 붙였습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/soflomart/proof-of-humanity" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: sumjainceo/bitcode -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 122개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.46 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;브리지 없이 비트코인 키로 솔라나 기밀 토큰 잔액을 암호화·정산하다&quot; : Bitcode</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">sumjainceo/bitcode — BIP-137 서명 발행·secp256k1 ElGamal 기밀 잔액·41바이트 BTC 앵커링 코어 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">솔라나 프로그램이 잔액 금액을 읽지 못한 채 동형 가감산을 수행하고 비트코인 공개키 보유자만 복호화하는 암호화 프로토콜</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Rust Core · Anchor Program · TypeScript SDK · secp256k1 ElGamal (66B)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  7시간 만에 122스타를 달성한 <strong><code>sumjainceo/bitcode</code></strong>는 새로운 시드 구문이나 중앙화 브리지 없이 솔라나(Solana) 위의 대체 가능 토큰을 비트코인 암호학에 세 지점으로 결속시킨 실험적 프로토콜입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[3중 비트코인 바인딩]</strong> BIP-137 비트코인 서명 발행 &rarr; <code>secp256k1</code> ElGamal(66B 암호문) 기밀 잔액 연산 &rarr; 에포크별 41바이트 비트코인 체인 앵커링
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  온체인 프로그램은 실제 토큰 수량을 보지 못한 채 암호문 상태에서 덧셈·뺄셈을 처리하며, 모든 토큰이 첫 거래부터 BTC 호가(BTC-quoted)로 가격을 형성하도록 설계되어 크로스체인 프라이버시와 비트코인 정산 결합의 정교한 수학적 구현체로 평가받습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/sumjainceo/bitcode" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: vanwayplus/open_solved_jepa -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 149개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.71 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;공식 코드 공개 전, X를 달군 'JEPA 완전 해결' 주장을 직접 재현·감사하다&quot; : open_solved_jepa</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">vanwayplus/open_solved_jepa — Platonic INTACT (`siglip_cka_delta_hybrid`) 비공식 독립 재현 및 스트레스 테스트 (MIT)</span>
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
            <h3 class="minor-detail-headline">유출된 플롯과 선행 SADL·INTACT-JEPA 프리미티브를 토대로 바이럴 멀티모달 가설을 검증한 제3자 경험적 감사</h3>
            <div class="minor-detail-subheadline">MIT · Python · SigLIP + CKA Delta Hybrid · Empirical Audit &amp; Benchmark JSONs</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  12월 13일 X에서 <em>"나는 JEPA를 완전히 해결했다. 새로운 멀티모달 시대가 온다"</em>는 포스트(<code>@DavidSunok47</code>)가 거센 화제를 모았지만 공식 코드와 논문이 아직 나오지 않은 상황에서, 커뮤니티 연구자가 10.1시간 전 공개한 비공식 재현 저장소 <strong><code>vanwayplus/open_solved_jepa</code></strong>가 순식간에 149스타를 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[독립 검증 파이프라인]</strong> 선행 오픈소스 <code>SADL</code> / <code>INTACT-JEPA</code> 프리미티브 + 공개 플롯 복원 &rarr; <code>siglip_cka_delta_hybrid</code> 스트레스 테스트 &rarr; JSON 벤치마크 공개
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  원저자의 공식 릴리스가 아님을 상단에 투명하게 명시하면서도, 기술 보고서·FAQ·실측 결과 JSON까지 일목요연하게 제공해 바이럴 AI 주장을 맹신하지 않고 코드로 직접 교차 검증하는 오픈 사이언스 문화를 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/vanwayplus/open_solved_jepa" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
              <a href="https://vanwayplus.github.io/open_solved_jepa/" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="globe"></i> 분석 블로그 보기
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: RitOnchain/awesome-free-fable -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 135개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.29 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Fable 5 코딩 트레이스를 증류한 Apache-2.0 로컬 모델을 내 컴퓨터에서 무료로 돌리다&quot; : awesome-free-fable</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">RitOnchain/awesome-free-fable — Qwen4-35B-A3B Fable-5 Distilled GGUF 로컬 llama.cpp 구동 가이드</span>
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
            <h3 class="minor-detail-headline">초고가 프론티어 모델의 추론 궤적을 증류한 MoE GGUF 모델로 API 과금 없는 로컬 코딩 어시스턴트 구축</h3>
            <div class="minor-detail-subheadline">Apache-2.0 Model · Qwen4-35B-A3B Fable-5 Coding Distilled GGUF · llama.cpp</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  프론티어 코딩 모델의 API 구독료와 사용량 제한이 치솟는 가운데, <code>Fable 5</code>의 코딩 트레이스를 증류해 공개된 Apache-2.0 가중치 모델(<code>Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF</code>)을 개인 PC에서 바로 띄울 수 있도록 정리한 <strong><code>RitOnchain/awesome-free-fable</code></strong>이 12시간 만에 135스타를 돌파했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[로컬 증류 코딩 스택]</strong> Fable-5 코딩 트레이스 증류 가중치(GGUF) &rarr; <code>llama.cpp</code> 로컬 서버 구동 &rarr; 에디터·CLI 에이전트 무과금 연결
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  활성 파라미터가 작은 A3B MoE 구조와 GGUF 양자화 조합 덕분에 소비자급 GPU·통합 메모리 환경에서도 실용적인 코딩 속도를 확보해, '폐쇄형 코딩 API 독립'을 원하는 개발자들의 높은 호응을 얻고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/RitOnchain/awesome-free-fable" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: DrHazemAli/well-architected -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 88개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 8.09 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;미션 크리티컬 시스템을 위한 137종 아키텍처 스킬과 결정론적 가드레일&quot; : Well Architected</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">DrHazemAli/well-architected — Agent Skills 규격 기반 설계 레퍼런스·결정론적 검증·CLI 프레임워크 (MIT)</span>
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
            <h3 class="minor-detail-headline">단순 프롬프트 요령을 넘어 엔터프라이즈 소프트웨어 아키텍처 원칙과 자동 검증 게이트를 코드화한 통합 키트</h3>
            <div class="minor-detail-subheadline">MIT · Agent Skills Specification · Node.js 22+ CLI · Deterministic Checks &amp; Guardrails</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 코딩 도구가 프로토타입을 5분 만에 만들어내지만 정작 장애 복구·보안 경계·데이터 일관성이 요구되는 핵심 업무 시스템에서는 아키텍처 부채가 순식간에 쌓입니다. Microsoft MVP Dr. Hazem Ali가 10.9시간 전 공개한 <strong><code>DrHazemAli/well-architected</code></strong>는 137개의 표준 <code>agentskills.io</code> 규격 스킬과 결정론적 검증 CLI를 묶어 이 간극을 메웁니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[미션 크리티컬 가드레일]</strong> 137종 아키텍처 스킬 &rarr; 설계 제약 &amp; 패턴 주입 &rarr; Node 22+ CLI 결정론적 정합성 검사 통과 후 반영
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  LLM의 확률적 추론에만 의존하지 않고 결정론적(Deterministic) 체크 스크립트를 스킬 옆에 강제 결합해, 규제 산업 및 엔터프라이즈 팀의 AI 코딩 도입 기준선을 한 단계 끌어올렸습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/DrHazemAli/well-architected" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: ardov/lumos-ar -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 182개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 20.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 9.03 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Meta Quest 3에서 스탠드의 보라색 빛을 손바닥에 쥐어 소파 위 조명으로 던지다&quot; : Lumos AR</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ardov/lumos-ar — OpenXR·C++·Java로 구현한 현실 램프 간 물리적 빛 이동 혼합현실 앱 (MIT)</span>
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
            <h3 class="minor-detail-headline">패스스루(Passthrough)와 핸드 트래킹만으로 현실 가전 조명의 색상·상태를 마법처럼 옮기는 공간 컴퓨팅 인터랙션</h3>
            <div class="minor-detail-subheadline">MIT · C++ · Java · OpenXR · Android NDK 27 · Meta Quest 3 Hand Tracking</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  스마트홈 앱을 열어 슬라이더를 문지르는 대신, 방 안의 물리적 램프에 손을 뻗어 빛을 손바닥에 뽑아낸 뒤 다른 램프로 툭 던질 수 있다면 어떨까요? 20.2시간 전 공개되어 182스타를 모은 <strong><code>ardov/lumos-ar</code></strong>는 Meta Quest 3의 패스스루와 핸드 트래킹을 활용해 그 마법 같은 인터랙션을 순수 OpenXR·C++로 구현했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Lumos AR 공간 인터랙션]</strong> 각 램프에 공간 마커 배치 &rarr; 왼손 팔레트 색상 선택·오른손으로 빛 당겨 잡기 &rarr; 타깃 램프로 던지기(커스텀 조명 프로바이더 연동)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  오프라인 시뮬레이션 모드뿐 아니라 실제 스마트 조명 프로바이더를 연결할 수 있는 인터페이스를 열어두어, 화면 메뉴를 복제하는 수준에 머물렀던 공간 컴퓨팅 UI가 물리 세계와 어떻게 결합해야 하는지 명쾌한 영감을 줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/ardov/lumos-ar" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: cth9191/cpp-motion-guide -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 117개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.05 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 비디오 크레딧을 태우기 전에 C++ Metal/DirectX로 카메라 동선부터 먼저 구워라&quot; : C++ Motion Guide</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">cth9191/cpp-motion-guide — AI 영상 생성용 1080p 프리비즈(Pre-vis) 모션 레퍼런스 MP4 생성 스타터 (MIT)</span>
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
            <h3 class="minor-detail-headline">Claude Code·Codex로 3D 카메라 워크와 컷 타이밍을 무음 1080p MP4로 먼저 뽑아 비디오 모델에 입력하는 실무 워크플로우</h3>
            <div class="minor-detail-subheadline">MIT · C++ · Apple Metal (macOS) · DirectX (Windows) · 1080p MP4 Motion Reference</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  비디오 생성 AI에게 텍스트만으로 복잡한 비행기 선회나 컷 전환을 시키면 매번 카메라 각도가 어긋나 막대한 크레딧을 낭비하게 됩니다. Chase AI가 공개한 <strong><code>cth9191/cpp-motion-guide</code></strong>(★117)는 먼저 코딩 에이전트와 함께 가벼운 C++ 3D 씬을 짜서 Mac(Metal)이나 Windows(DirectX) GPU로 1080p 모션 가이드 MP4를 순식간에 렌더링한 뒤, 그 타이밍 가이드와 스틸컷을 비디오 모델에 넘겨 완벽한 연출을 얻는 실전 기법입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[AI 영상 프리비즈 워크플로우]</strong> 코딩 에이전트로 <code>film.cpp</code> 카메라 궤적 작성 &rarr; Metal/DirectX 1080p 모션 MP4 출력 &rarr; AI 비디오 모델 타이밍 레퍼런스 투입
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 영상 제작에서 가장 제어하기 어려웠던 '물리적 카메라 동선과 컷 타이밍'을 고전적 3D 그래픽스 프로그래밍으로 결정론화하여, 생성형 AI와 네이티브 C++ 그래픽스의 영리한 분업을 제시했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/cth9191/cpp-motion-guide" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: gokayfem/first-song -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 65개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.93 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;비디오 파일 0바이트 — 오직 WebGL 2와 GLSL 코드로 혹등고래 모자의 30초 영화를 그리다&quot; : First Song</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">gokayfem/first-song — 고래·바닷물·햇빛·입자까지 100% 실시간 셰이더로 합성하는 브라우저 단편 영화</span>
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
            <h3 class="minor-detail-headline">사운드트랙 한 곡 외에는 모든 픽셀과 수중 광선, 고래의 유영 궤적을 수학 함수와 셰이더만으로 24fps 실시간 생성</h3>
            <div class="minor-detail-subheadline">GLSL · WebGL 2 · Procedural Geometry &amp; Underwater Lighting · 24fps Real-time Film</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  어미 혹등고래가 머리 위로 지나가고 눈동자에 바다가 비치며 곁에서 헤엄치는 새끼 고래를 비추는 30초짜리 수중 단편 영화 <strong><code>gokayfem/first-song</code></strong>에는 동영상 파일도, 외부 3D 메쉬 에셋도 없습니다. 오직 <code>score.mp3</code> 오디오와 순수 WebGL 2 + GLSL 셰이더 코드만으로 매 프레임을 실시간 계산해 그립니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[순수 셰이더 시네마]</strong> <code>camera.js</code>(7개 카메라 무빙) + <code>geometry.glsl</code>(고래 단면 절차적 생성) &rarr; 적응형 해상도 WebGL 2 24fps 실시간 렌더
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  부동소수점 텍스처와 적응형 해상도 스케일링을 결합해 음악 박자에 맞춰 흔들림 없이 24fps를 유지하는 고전 데모신(Demoscene) 정신의 정수로, 브라우저 한 탭에서 즉시 감상할 수 있어 개발자들에게 감탄을 안겼습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/gokayfem/first-song" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
              <a href="https://gokayfem.github.io/first-song/" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="globe"></i> 실시간 영화 감상하기
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Skydive -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 788점 · 758댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 211.76 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;기존 기업 소프트웨어 위를 그대로 뚫고 들어오는 초고속 에이전트?&quot; — OpenAI <code>Skydive</code> 공개와 758개 댓글 격론</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">openai.com/index/meet-skydive — 전사적 레거시 툴 통합 시연과 과장된 데모 연출을 둘러싼 찬반 격돌</span>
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
            <h3 class="minor-detail-headline">3.7시간 만에 788점을 돌파한 OpenAI 신작 Skydive: 압도적 응답 속도에 대한 경탄 vs 인위적 데모 연출 비판</h3>
            <div class="minor-detail-subheadline">Hacker News #1 Velocity (211.76 pts/h) · OpenAI · Enterprise Legacy Integration</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  OpenAI가 발표한 <strong><code>Skydive</code></strong>가 Hacker News 등록 3.7시간 만에 788점·758개 댓글을 폭발시켰습니다. 전체 기술 스택을 AI 네이티브로 갈아엎기 힘든 전통 기업 환경에서 기존 레거시 소프트웨어와 즉각 연동되어 작업을 처리하는 초고속 응답 구조가 공개되며 엔터프라이즈 시장 파급력에 이목이 집중됐습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[HN 758댓글 논쟁 구도]</strong> 극찬(초고속 의사결정 모델 추론 &amp; 레거시 기업 업무 대체 잠재력) vs 회의(거대한 창문 앞에서 날씨를 묻는 억지 홍보 영상 연출과 실환경 신뢰성 검증 요구)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  엔지니어들은 "내부적으로 경량 의사결정 모델(decision models)을 섞어 지연 시간을 극도로 줄였을 것"이라 추정하는 한편, 데모 영상의 작위적 시나리오를 꼬집으며 실제 사내 ERP·티켓팅 시스템에서의 오류 복구력을 냉정히 요구했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://openai.com/index/meet-skydive/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> OpenAI 공식 발표 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50895017" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (758댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: Arm Permission -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 590점 · 75댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 137.64 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Arm 본사로부터 계속 사이트를 운영해도 좋다는 공식 허락을 받았습니다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">arm.jonpalmisc.com — 커뮤니티 Arm 명령어·아키텍처 레퍼런스 사이트의 극적인 상생 합의</span>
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
            <h3 class="minor-detail-headline">가혹한 PDF 문서를 웹 탐색기로 바꿔준 개인 개발자의 노고를 Arm이 저작권 제재 대신 공식 승인으로 화답한 미담</h3>
            <div class="minor-detail-subheadline">ARM64 Architecture Reference · Developer Relations · Win-Win Trademark &amp; Docs Resolution</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  수천 페이지짜리 PDF 매뉴얼 대신 빠르고 깔끔하게 ARM 명령어셋과 시스템 레지스터를 검색할 수 있어 시스템 프로그래머들의 사랑을 받아온 <code>arm.jonpalmisc.com</code> 운영자가 Arm으로부터 사이트 지속 운영 공식 허가를 받아냈다는 소식이 4.3시간 만에 590점을 얻었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[생태계 상생 모델]</strong> 거대 칩 벤더의 공식 매뉴얼 &rarr; 개인 개발자의 초고속 웹 UI 재구성 &rarr; 법적 삭제(Takedown) 대신 유연한 존속 허가로 개발자 생태계 전체 이익 극대화
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  해커뉴스 이용자들은 "법무팀이 기계적으로 내용증명을 날리는 대신 커뮤니티가 만든 최고의 도구와 공존을 택한 Arm의 유연한 판단이 진정한 Win-Win"이라며 아낌없는 박수를 보냈습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://arm.jonpalmisc.com/?date=20261214" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 원문 사이트 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50894458" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (75댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: No ID Checks for Open Models -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 358점 · 66댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 57.48 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;오픈소스 AI 모델 가중치를 받으려면 신분증 검사를 받아라?&quot; — 미 의회 TRACE 법안 저지 운동 확산</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">osaidefense.org — 오픈 웨이트 모델 접근·배포에 신원 확인을 강제하려는 입법 시도에 대한 오픈 AI 진영 총력 반발</span>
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
            <h3 class="minor-detail-headline">국가안보 명분 뒤에서 폐쇄형 빅테크의 독점 해자를 법으로 굳히려 한다는 개발자·스타트업 진영의 경고</h3>
            <div class="minor-detail-subheadline">Open Source AI Defense · Stop the TRACE Act · Open Weights Policy &amp; Legal FUD</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  오픈 웨이트 AI 모델의 다운로드와 활용에 신원 확인(ID Checks) 및 추적 의무를 부과하려는 미국 의회 TRACE 법안에 맞서, <strong><code>osaidefense.org</code></strong>가 전개한 반대 캠페인이 6.2시간 만에 358점의 추천을 받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[법적 FUD 파급 경로]</strong> 오픈 모델 신원·추적 의무화 &rarr; 미러링·로컬 연구자 법적 불확실성 급증 &rarr; 기업의 오픈 웨이트 도입 위축 &amp; 폐쇄형 독점 API 반사이익
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN 토론에서는 "외국 위협을 막는다는 명분 아래 실제로는 폐쇄형 모델 기업들의 수익 모델을 위협하는 오픈소스 생태계에 법적 FUD(공포·불확실성·의심)와 과도한 컴플라이언스 비용을 덧씌우려는 로비의 산물"이라는 날카로운 비판이 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://osaidefense.org/campaigns/stop-the-trace-act/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 캠페인 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50892409" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (66댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: DeepSeek-v4.1-Flash-1214 (3-way Cluster) -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 1,732점 · 751댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 171.56 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;오픈 웨이트까지 동시 투하한 초가성비 괴물&quot; — <code>DeepSeek-V4.1-Flash-1214</code> 출시 (3건 클러스터)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">api-docs.deepseek.com — API 업데이트(1,732점) + Hugging Face 오픈 가중치 공개 + OpenRouter 1시간 실사용기 통합</span>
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
            <h3 class="minor-detail-headline">폐쇄형 빅테크의 가격 장벽을 정면 타격한 DeepSeek V4.1 Flash 연말 업데이트와 즉시 풀린 Hugging Face 가중치</h3>
            <div class="minor-detail-subheadline">DeepSeek-V4.1-Flash-1214 · Open Weights (HuggingFace) · OpenRouter Hands-on · 751 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  오늘 Hacker News를 뒤흔든 최대 화제작은 <strong><code>DeepSeek-v4.1-Flash-1214</code></strong> 릴리스입니다. 공식 API 업데이트 공지(1,732점·751댓글)와 함께 Hugging Face 오픈 가중치 공개(76점), 그리고 OpenRouter 1시간 집중 실사용 리뷰(157점)까지 총 3개 스레드가 동시에 상위권을 점령해 단일 대표 항목으로 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[DeepSeek 1214 동시 파급]</strong> 공식 API 체인지로그 공개 &rarr; Hugging Face <code>DeepSeek-V4.1-Flash-1214</code> 가중치 업로드 &rarr; OpenRouter 코딩·추론 실전 벤치마크 확산
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  개발자들은 "폐쇄형 프론티어 모델 진영이 가장 두려워하던 오픈 웨이트 생태계의 역습이 현실화됐다"며 극찬하는 한편, 초기 실사용 리포트에서는 증류(Distillation) 학습 소스 추정과 장문 에이전트 루프에서의 일관성을 두고 활발한 비교 테스트를 이어갔습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://api-docs.deepseek.com/zh-cn/updates/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> DeepSeek 업데이트 보기
              </a>
              <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="cpu"></i> Hugging Face 가중치
              </a>
              <a href="https://news.ycombinator.com/item?id=50889013" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (751댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: GitHub Sponsors not paying -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 1,607점 · 251댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 147.55 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;여론에 떠밀려 한 명만 풀어줬을 뿐, 여전히 수천 달러의 GitHub Sponsors 후원금이 묶여 있다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">tadhglewis.dev — 홍보성 선별 해결 뒤에 숨겨진 오픈소스 후원 정산 미지급 사태 재고발</span>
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
            <h3 class="minor-detail-headline">며칠 전 OpenFreeMap 사태만 수습한 GitHub 측이 정작 동일 티켓으로 호소하던 다른 개발자들의 정산은 방치했다는 폭로</h3>
            <div class="minor-detail-subheadline">GitHub Sponsors · Open Source Sustainability · Payout Backlog Controversy</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  지난주 OpenFreeMap 운영자의 후원금 미지급 논란이 2,800점 넘게 공론화된 직후 GitHub이 해당 건만 즉각 처리했으나, 정작 똑같은 지급 보류를 겪던 다른 오픈소스 개발자 <code>tadhglewis</code> 등의 수천 달러 정산은 여전히 풀리지 않고 있다는 폭로 글이 1,607점을 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[후원 신뢰 위기]</strong> 악성 여론 폭발 건만 선별 해결 &rarr; 동일 담당 조직이 다른 개발자 티켓은 장기 미응답 방치 &rarr; 오픈소스 생태계의 <code>Polar</code>·<code>Open Collective</code> 등 대안 이주 촉발
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  댓글란에서는 "윤리적인 오픈소스 후원 창구로 홍보해 왔지만 정산 장애에 대한 책임 있는 고객 지원조차 멈췄다"며, 플랫폼 단일 의존을 끊고 직접 결제·독립 재단 후원 링크를 병행해야 한다는 목소리가 거셌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://tadhglewis.dev/github-sponsors-not-paid/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 폭로 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50888574" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (251댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: Google Antigravity CLI 287GB write bug + antigravity-ssd-guard Cluster -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 456점 · 186댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 37.71 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;25MB 로그 파일 하나 쓰려고 SSD에 287GB를 덮어썼다?&quot; — Antigravity CLI <code>LogProgress</code> O(T²) 쓰기 증폭 버그 (2건 클러스터)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">antigravity-cli #1641 — 3.5시간 백그라운드 실행 중 SSD 수명을 깎아먹는 로그 버그 + 커뮤니티 가드 <code>antigravity-ssd-guard</code> 통합</span>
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
            <h3 class="minor-detail-headline">추가 쓰기(O_APPEND) 대신 매 진행 상황마다 파일 전체를 다시 덮어쓰는 구조로 NVMe TBW를 태우던 결함과 임시 방어 플러그인</h3>
            <div class="minor-detail-subheadline">google-antigravity/antigravity-cli #1641 · LogProgress O(T²) Write Amplification · Community Patch (eric-rolph/antigravity-ssd-guard)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  Google Antigravity CLI에서 약 3.5시간짜리 백그라운드 태스크를 돌렸더니 최종 크기 25MB에 불과한 로그를 남기면서 SSD에는 무려 <strong>287GB</strong>를 써버렸다는 이슈(#1641)가 456점을 기록했습니다. 동시에 이를 긴급 차단하는 GitHub 프로젝트 <strong><code>eric-rolph/antigravity-ssd-guard</code></strong>(★62, MIT)가 함께 부상해 동일 주제 클러스터로 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[쓰기 증폭 원인 &amp; 커뮤니티 방어]</strong> <code>LogProgress</code>의 매 틱 전체 파일 재작성($O(T^2)$) &rarr; NVMe TBW 급감 &rarr; <code>antigravity-ssd-guard</code> PreToolUse 훅·디스크 쓰기 감사기로 긴급 완화
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  개발자들은 "단순 <code>O_APPEND</code> 로그 추가 대신 전체 버퍼를 매번 플러시하는 고전적 <code>O(T²)</code> 실수가 고빈도 에이전트 루프와 만나 치명적 하드웨어 마모로 번졌다"며 <code>PreToolUse</code> 훅과 임시 패치 검증기 공유에 나섰습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/google-antigravity/antigravity-cli/issues/1641" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 이슈 #1641
              </a>
              <a href="https://github.com/eric-rolph/antigravity-ssd-guard" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="shield"></i> 커뮤니티 가드 (antigravity-ssd-guard)
              </a>
              <a href="https://news.ycombinator.com/item?id=50888073" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (186댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: Young viewers losing interest in AI-made content -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 563점 · 783댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 26.63 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Z·알파 세대 젊은 시청자들이 AI로 만든 영상 콘텐츠에 급격히 흥미를 잃고 있다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">kidscreen.com — 783개 댓글이 쏟아진 Gen Z·Alpha의 'AI 콘텐츠 피로감'과 제작자 주도형 vs 수용자 거부감 논쟁</span>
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
            <h3 class="minor-detail-headline">가장 디지털에 친숙한 젊은 세대가 역설적으로 기계적인 AI 영상물보다 인간 창작자의 서사에 손을 들어준다는 조사 보고</h3>
            <div class="minor-detail-subheadline">Gen Alpha &amp; Gen Z · AI Content Fatigue · Media Industry Reality Check · 783 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  미디어 제작사들이 제작비 절감을 이유로 AI 생성 애니메이션과 숏폼을 쏟아내는 가운데, 정작 주 타깃층인 Gen Alpha와 Gen Z 시청자들이 AI 제작 영화·TV 콘텐츠를 빠르게 외면하고 있다는 Kidscreen 리포트가 563점·783댓글의 폭발적 공감을 끌어냈습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[세대별 미디어 수용 역전]</strong> 제작사의 AI 자동화 공급 폭증 &rarr; 10대 시청자의 '어색한 합성 티·감정 결여' 즉각 감지 &rarr; AI 슬롭 이탈 및 인간 크리에이터 회귀
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN에서는 "단순 도파민용 숏폼 드라마를 보는 일부 사례도 있지만, 젊은 세대일수록 진정성과 사회적 유대감이 없는 합성 콘텐츠를 '싸구려 슬롭'으로 즉시 식별해 걸러낸다"는 분석이 지배적이었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 리포트 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50883914" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (783댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: Leaving Canonical for Namibia -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 594점 · 161댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 25.55 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;나는 Canonical을 떠나 나미비아의 오픈소스 소프트웨어를 키우러 갑니다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">vurt.org — Ubuntu 모기업 엔지니어·문서 리더가 아프리카 현장 오픈소스 교육·생태계 지원으로 향하는 회고록</span>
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
            <h3 class="minor-detail-headline">불만이 아니라 더 큰 소명을 따라 떠나는 오픈소스 베테랑의 결단과 아프리카 기술 자립에 대한 커뮤니티의 응원</h3>
            <div class="minor-detail-subheadline">Canonical · Open Source in Namibia · Technical Documentation &amp; Global Community</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  Ubuntu 개발사 Canonical을 떠나 나미비아 현지에서 오픈소스 소프트웨어 커뮤니티와 인프라를 지원하겠다고 밝힌 <strong><code>vurt.org</code></strong>의 퇴사 글이 594점·161댓글을 모으며 훈훈한 반향을 일으켰습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[지역 기반 오픈소스 확장]</strong> 글로벌 리눅스 배포판·문서화 노하우 축적 &rarr; 신흥국 현지 개발자 교육·기여 경로 개척 &rarr; 소프트웨어 주권과 지역 기술 생태계 자립
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN 독자들은 "기업을 비난하려고 쓰는 퇴사 글이 아니라, 자신이 평생 닦아온 엔지니어링·문서화 역량을 더 필요한 곳으로 옮기는 모습이 진정한 오픈소스 정신을 일깨운다"며 뜨거운 격려를 보냈습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://vurt.org/articles/leaving-canonical/" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="external-link"></i> 블로그 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50882876" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (161댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: CVE-2026-146431 Dropbear SSH Timing Leak -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 323점 · 111댓글</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.52 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;전 세계 라우터·임베디드 리눅스가 쓰는 Dropbear SSH에서 ECDSA 개인키가 새어 나온다&quot; : <code>CVE-2026-146431</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">nvd.nist.gov — 암호 연산 시간차(Timing Side-Channel)로 SSH 호스트/개인키 복원이 가능한 중대 보안 권고</span>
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
            <h3 class="minor-detail-headline">경량 임베디드 SSH 데몬의 대표주자 Dropbear에서 발견된 타이밍 누출과 Curve25519 vs NIST P-384 마이그레이션 논쟁</h3>
            <div class="minor-detail-subheadline">NVD CVE-2026-146431 · Dropbear SSH · ECDSA Timing Side-Channel · Embedded Linux &amp; Yocto</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  OpenWrt 라우터, Yocto 임베디드 리눅스, IoT 장비 및 Initramfs 환경에서 사실상 표준으로 쓰이는 경량 SSH 서버 <code>Dropbear</code>에서 타이밍 부채널 누출을 통해 ECDSA 개인키를 추출할 수 있는 <strong><code>CVE-2026-146431</code></strong>이 공개되어 323점을 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[타이밍 부채널 공격 경로]</strong> 반복 SSH 서명 요청 &rarr; ECDSA 서명 연산 미세 시간차 측정 &rarr; 상수 시간(Constant-Time) 미보장 구간 역산 &rarr; 개인키 복원 위험
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  보안 엔지니어들은 즉시 패치 버전 적용과 외부망 SSH 노출 차단을 권고하는 한편, "128비트 이상 보안을 위해 Curve25519에서 NIST P-384 기반 ECDSA로 성급히 옮겨가다 또다시 구현상 타이밍 취약점에 노출되는 현실"을 두고 Curve448 등 상수 시간 구현 친화적 곡선의 필요성을 논쟁했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://nvd.nist.gov/vuln/detail/cve-2026-146431" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="shield-alert"></i> NVD CVE 권고 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50883369" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (111댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
