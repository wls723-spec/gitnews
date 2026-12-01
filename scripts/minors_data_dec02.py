# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-02 (Dynamic Window: 52.8h -> 0~17.6h / 17.6~35.2h / 35.2~52.8h)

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
          직전 발행(11월 30일) 이후 동적 탐색 윈도우(52.8시간)를 균등 3분할(0~17.6h, 17.6~35.2h, 35.2~52.8h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~17.6h) ==================== -->
        <!-- [GH 0~17.6h] Item 1: vladduucckk/shadow-agent -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~17.6h</span>
                <span class="minor-metric">⭐ 35개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 5.60 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;프로덕션 에이전트를 건드리지 않고 섀도우 모드로 새 프롬프트·스킬의 행동 드리프트를 계측한다&quot; : Shadow Agent</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">vladduucckk/shadow-agent — 실운영 에이전트 옆에서 후보 프리셋을 무부작용 드라이런해 툴 호출 차이를 지도화하는 Python 프레임워크 (MIT)</span>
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
            <h3 class="minor-detail-headline">AI 에이전트 프롬프트·모델 교체 시 발생하는 예측 불가한 행동 편차를 배포 전에 잡아내는 섀도우 드라이런 하네스</h3>
            <div class="minor-detail-subheadline">MIT · Python · Shadow Dry-Run Comparison · Behavioral Drift Mapping</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 에이전트의 시스템 프롬프트나 스킬 한 줄만 수정해도 실제 운영 트래픽에서 예상치 못한 도구 호출 폭주나 권한 이탈이 발생하곤 합니다. <strong><code>vladduucckk/shadow-agent</code></strong>는 기존 운영 에이전트가 실제 응답·액션을 수행하는 동안 동일한 입력 스트림을 복제해 후보(Candidate) 프리셋을 사이드 이펙트 없는 드라이런으로 병렬 실행하고, 두 경로 사이의 <strong>행동 드리프트(Behavioral Drift)</strong>를 정량적으로 비교해 줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Shadow Diff 루프]</strong> Live Input &rarr; Production Agent (Acts) &parallel; Candidate Preset (Dry-Run) &rarr; Tool-Call &amp; Latency Drift Map
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  정적 벤치마크가 잡지 못하는 실전 엣지 케이스를 운영 장애 없이 사전 검증할 수 있어 에이전트 CI/CD 게이트로 빠르게 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/vladduucckk/shadow-agent" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~17.6h] Item 2: Spemakqy10k/Schemagate -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~17.6h</span>
                <span class="minor-metric">⭐ 38개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 5.12 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Text-to-SQL LLM에게 호출자가 읽을 수 있는 테이블 스키마만 깎아서 넘긴다&quot; : Schemagate</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Spemakqy10k/Schemagate — 권한 기반 테이블·컬럼 필터링으로 SQL 환각과 프롬프트 토큰을 동시에 줄이는 Python 접근제어 레이어 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">수백 개 DB 테이블을 통째로 컨텍스트에 욱여넣던 Text-to-SQL의 보안·비용 문제를 해결하는 권한 인식 스키마 라우터</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Python (PyPI) · Text-to-SQL Access Control &amp; Token Pruning</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  사내 DB에 수백 개의 테이블이 있을 때 전체 DDL을 LLM 프롬프트에 넣으면 토큰 낭비는 물론이고 일반 직원이 열람해서는 안 되는 급여·민감 테이블 이름까지 모델 추론에 노출됩니다. <strong><code>Spemakqy10k/Schemagate</code></strong>는 사용자의 역할(Role)과 질의 의도를 교차 분석해 허가된 최소 테이블 스키마만 선택적으로 LLM에 전달합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[RBAC 스키마 게이트]</strong> User Query + Caller Role &rarr; Permitted Table Pruning &rarr; Minimal DDL Prompt &rarr; Verified SQL
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  PyPI 패키지로 즉시 통합 가능하며, 보안 경계(Access Control)와 LLM 컨텍스트 다이어트를 단일 단계로 통합한 실무형 설계가 돋보입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Spemakqy10k/Schemagate" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~17.6h] Item 3: wesleygrimes/nails -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~17.6h</span>
                <span class="minor-metric">⭐ 31개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.54 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Rails의 생산성과 관례를 Rust 타입 안전성 위로 그대로 옮겼다&quot; : Nails</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">wesleygrimes/nails — 코드 제너레이터·Active Record 스타일 모델·마이그레이션·백그라운드 잡을 통합한 Rust 풀스택 프레임워크 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">설정 지옥과 보일러플레이트로 악명 높던 Rust 웹 개발에 Convention over Configuration을 이식</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Rust · Generators · Active-Record Style Models · Migrations &amp; Jobs</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Rust 웹 생태계는 Actix·Axum 등 뛰어난 마이크로 라우터는 많지만, Ruby on Rails나 Laravel처럼 모델·마이그레이션·잡 큐·라우트를 하나로 묶는 풀스택 관례가 부족했습니다. <strong><code>wesleygrimes/nails</code></strong>는 Rails식 CLI 제너레이터와 Active Record 패턴, Postgres 문장 캐시 경계까지 Rust 네이티브로 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Batteries-Included Rust]</strong> <code>nails generate</code> &rarr; Active-Record Models + SQL Migrations + Background Jobs &rarr; Single Native Binary
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  코딩 에이전트와 1인 개발자가 Rust로 SaaS 백엔드를 시작할 때 반복적으로 짜야 했던 보일러플레이트를 표준 규칙 하나로 압축했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/wesleygrimes/nails" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (17.6~35.2h) ==================== -->
        <!-- [GH 17.6~35.2h] Item 4: Wangdev0/ebti -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 17.6~35.2h</span>
                <span class="minor-metric">⭐ 1,160개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 30.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 37.96 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Solana 스왑, 로빈후드 체인 민팅, 증권사 CSV 거래를 변조 불가능한 한 줄의 문장으로 통일한다&quot; : Ebti</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Wangdev0/ebti — 온체인 트랜잭션과 오프체인 금융 파일을 암호학적 증명이 붙은 단일 표준 이벤트 로그로 정규화하는 TS 엔진 (MIT)</span>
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
            <h3 class="minor-detail-headline">제각각인 온체인 RPC와 전통 금융 스프레드시트를 결정론적 인간 가독 원장(Proof-Linked Log)으로 통합</h3>
            <div class="minor-detail-subheadline">MIT · TypeScript (Node &gt;= 22) · Solana · Robinhood Chain · Verifiable Event Proofs</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  크립토 온체인 거래와 기존 증권사·브로커리지 CSV 내역은 스키마가 완전히 달라 감사·세무·AI 에이전트 포트폴리오 분석이 극도로 번거로웠습니다. <strong><code>Wangdev0/ebti</code></strong>는 이기종 시장 데이터를 단일 문장 원장(예: <code>7EqQ…F6nL on Solana swapped 2 SOL for 250 USDC</code>)으로 정규화하고, 각 줄마다 원본 데이터와 연결되는 암호학적 증명(Proof)을 부여해 사후 위변조를 즉시 탐지합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[통합 이벤트 정규화]</strong> Solana + Robinhood Chain + Brokerage CSV &rarr; Deterministic Sentence Log + Cryptographic Integrity Proof
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  공개 30시간 만에 1,160스타를 모으며 멀티체인·전통금융 하이브리드 원장 표준에 대한 개발자들의 폭발적 수요를 입증했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Wangdev0/ebti" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 17.6~35.2h] Item 5: xintu1314/screenbench -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 17.6~35.2h</span>
                <span class="minor-metric">⭐ 116개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 31.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.65 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI가 만든 보라색 그라데이션 복붙 템플릿은 그만 — 코딩 에이전트를 위한 멀티 스크린 비주얼 MCP 워크벤치&quot; : ScreenBench</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">xintu1314/screenbench — Claude Code·Cursor·Codex·Antigravity에 일관된 멀티 스크린 디자인 시스템 캔버스를 제공하는 로컬 도구 (MIT)</span>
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
            <h3 class="minor-detail-headline">에이전트가 생성한 다중 화면 UI의 일관성과 디자인 토큰을 로컬 캔버스에서 실시간 조율</h3>
            <div class="minor-detail-subheadline">MIT · Local MCP Visual Workbench · Multi-Screen UI Design Systems</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 코딩 에이전트로 여러 화면이 얽힌 앱을 만들면 화면마다 간격·명암·다크모드 대비가 제각각인 'AI 슬롭 UI'가 나오기 쉽습니다. <strong><code>xintu1314/screenbench</code></strong>는 로컬 MCP 서버와 비주얼 캔버스를 결합해 에이전트가 여러 스크린의 레이아웃·디자인 시스템을 한 화면 위에서 동기화하며 수정하도록 돕습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[비주얼 에이전트 루프]</strong> Coding Agent (Claude/Cursor/Antigravity) &harr; ScreenBench Local MCP &harr; Multi-Screen Design Canvas
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  외부 유료 디자인 SaaS 없이 로컬 환경에서 에이전트에게 '눈'과 '피그마식 멀티 보드'를 쥐여주는 경량 워크벤치로 호응을 얻고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/xintu1314/screenbench" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 17.6~35.2h] Item 6: ymgaq/ruxla -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 17.6~35.2h</span>
                <span class="minor-metric">⭐ 12개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 0.64 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;파이썬 오버헤드 없이 JAX와 Rust 강화학습 시뮬레이터를 XLA 네이티브 속도로 직결한다&quot; : ruxla</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ymgaq/ruxla — JAX JIT 그래프 내부에서 Rust RL 환경을 제로 오버헤드 XLA 커스텀 콜로 실행하는 가속 브리지 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">자율주행·게임·로보틱스 RL 학습에서 Python FFI 병목을 제거하는 Rust↔XLA 컴파일 파이프라인</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Rust + JAX/XLA · Native-Speed Reinforcement Learning Environments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  GPU 위에서 돌아가는 JAX 강화학습 루프가 아무리 빨라도, 환경(Environment) 시뮬레이터가 파이썬이나 외부 프로세스 경계를 넘나들면 <code>jit</code> 컴파일 이득이 크게 깎입니다. <strong><code>ymgaq/ruxla</code></strong>는 Rust로 짠 고성능 시뮬레이터(Waymax 등 포함)를 JAX의 XLA 런타임 내부로 직접 컴파일·연결해 네이티브 속도로 스텝을 밟습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[JAX ↔ Rust 직결]</strong> JAX <code>jax.jit</code> Training Loop &harr; XLA FFI Bridge &harr; Compiled Rust RL Environment
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  복잡한 물리·경로탐색 시뮬레이션을 순수 JAX 배열 연산으로 억지 포팅하지 않고도 Rust의 안전성과 XLA 가속을 동시에 취할 수 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://ymgaq.github.io/ruxla/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 공식 문서 사이트
              </a>
              <a href="https://github.com/ymgaq/ruxla" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (35.2~52.8h) ==================== -->
        <!-- [GH 35.2~52.8h] Item 7: EchoStretch/kstuff-ng -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 35.2~52.8h</span>
                <span class="minor-metric">⭐ 852개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 44.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.98 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;PS5 펌웨어 13.60 DevKit·TestKit까지 포괄한 차세대 순수 C 커널 페이로드&quot; : kstuff-ng</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">EchoStretch/kstuff-ng — fpkg·kelf·uelf·gdb_stub을 모듈화해 PS5 슬립 복귀 보안 플래그와 SELF 물리 매핑 오류를 정제한 오픈소스 커널 계층 (GPL-3.0)</span>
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
            <h3 class="minor-detail-headline">어셈블리 일변도였던 기존 PS5 커널 훅을 C 기반 모듈 구조로 재정비하며 최신 13.60 프로필까지 확장</h3>
            <div class="minor-detail-subheadline">GPL-3.0 · C &amp; x86-64 Assembly · PS5 Kernel fpkg/SELF Research</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  콘솔 보안 연구 생태계에서 PS5 홈브루 및 커널 계층 훅킹(<code>kstuff</code>)은 그동안 단일 바이너리 덩어리로 유지보수 난도가 높았습니다. EchoStretch가 공개한 <strong><code>EchoStretch/kstuff-ng</code></strong>는 <code>core</code>·<code>fpkg</code>·<code>ldr</code>·<code>kelf.asm</code>·<code>uelf</code>·<code>gdb_stub</code>으로 구조를 분리하고, 펌웨어 <code>13.60</code>의 DevKit/TestKit 프로필과 서스펜드 시 보안 플래그(<code>0x04</code>) 및 오래된 SELF 물리 매핑 버그까지 정리하며 45시간 만에 852스타를 넘겼습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[모듈형 커널 계층]</strong> <code>ldr</code> + <code>r0run.asm</code> &rarr; <code>kelf</code>/<code>uelf</code> Hooks &amp; <code>fpkg</code> + <code>gdb_stub</code> (FW up to 13.60)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  가독성 높은 C 코어와 GDB 디버깅 스텁 통합으로 최신 펌웨어 연구 포팅 속도가 비약적으로 빨라졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/EchoStretch/kstuff-ng" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 35.2~52.8h] Item 8: antfu/img-auto-parallax -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 35.2~52.8h</span>
                <span class="minor-metric">⭐ 557개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 38.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.34 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;&lt;img&gt; 태그를 &lt;img-auto-parallax&gt;로 바꾸면 브라우저 WebGPU가 온디바이스로 3D 깊이감과 시차 효과를 입힌다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">antfu/img-auto-parallax — 서버 연산 없이 클라이언트 GPU(vgpu)만으로 평면 사진에 입체 패럴랙스를 주는 웹 컴포넌트 (MIT)</span>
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
            <h3 class="minor-detail-headline">Anthony Fu가 Vercel vgpu를 활용해 공개한 드롭인 HTML 3D 패럴랙스 컴포넌트</h3>
            <div class="minor-detail-subheadline">MIT · TypeScript · WebComponent · WebGPU (vgpu) · Mobile Gyroscope Support</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Vite·Nuxt 코어 멤버 Anthony Fu가 공개한 <strong><code>antfu/img-auto-parallax</code></strong>는 기존 HTML의 <code>&lt;img src=&quot;...&quot;&gt;</code>를 <code>&lt;img-auto-parallax&gt;</code> 태그로 치환하기만 하면, 브라우저 내 WebGPU(<code>vgpu.sh</code>)가 사용자 기기에서 직접 깊이 맵을 추론해 마우스 이동이나 iOS/안드로이드 자이로스코프 기울기에 반응하는 부드러운 3D 시차(Parallax)를 구현합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Zero-Backend 3D]</strong> Plain 2D Photo &rarr; On-Device WebGPU Depth Estimation (<code>vgpu</code>) &rarr; Interactive Mouse/Gyro Parallax
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HTTPS 미지원 환경이나 구형 브라우저에서는 원본 평면 이미지로 우아하게 폴백(Graceful Degradation)되어 실무 포트폴리오·블로그 도입 장벽이 거의 없습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://img-auto-parallax.vercel.app" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 라이브 플레이그라운드 체험
              </a>
              <a href="https://github.com/antfu/img-auto-parallax" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 35.2~52.8h] Item 9: wespreadjam/openaeo -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 35.2~52.8h</span>
                <span class="minor-metric">⭐ 619개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 51.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 12.01 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;구글 SEO의 시대는 갔다 — ChatGPT·Claude·Perplexity가 내 제품을 추천하게 만드는 오픈소스 AEO 감사 스킬&quot; : OpenAEO</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">wespreadjam/openaeo — 유료 대시보드나 API 키 없이 코딩 에이전트가 무료 도구로 제품의 AI 답변 추천도를 진단하는 MIT 플레이북</span>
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
            <h3 class="minor-detail-headline">불투명한 고가 AEO SaaS를 대신해 에이전트 스킬과 실전 감사 지식베이스를 완전 공개</h3>
            <div class="minor-detail-subheadline">MIT · Claude/Agent Skill + Audit Knowledge Base · Zero API Keys</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  개발자와 스타트업 고객이 검색창 대신 ChatGPT·Claude·Gemini·Perplexity에 "어떤 도구를 쓸까"를 묻는 시대가 되면서 AEO(Answer Engine Optimization) 마케팅 SaaS가 우후죽순 생겼습니다. <strong><code>wespreadjam/openaeo</code></strong>는 수백만 원짜리 대시보드 대신 코딩 에이전트에 설치하는 오픈소스 감사 스킬과 실제 창업자 대상 감사 사례집을 공개해 순위표에 오른 개선 목록을 무료로 뽑아줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[에이전트 AEO 감사]</strong> Product Docs &amp; Positioning &rarr; OpenAEO Agent Skill Audit &rarr; Ranked Citation &amp; Recommendation Fixes
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  마케팅 분석 영역마저 폐쇄형 SaaS에서 개발자의 코딩 에이전트 스킬 파일(Markdown 워크플로우)로 흡수되고 있음을 보여주는 대표 사례입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/wespreadjam/openaeo" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~17.6h) ==================== -->
        <!-- [HN 0~17.6h] Item 10: Amazon Ergo (Clustered) -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~17.6h</span>
                <span class="minor-metric">🔺 699점 (306댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 142.95 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;아마존의 첫 프론티어 오픈웨이트 코딩·에이전트 추론 모델 전격 공개&quot; : Amazon Ergo</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">aboutamazon.com — DeepSWE 74.2%·AutomationBench-AA 70.0%로 Opus 5.5·GPT-6 Astra를 넘어서며 미국 오픈웨이트 7대 코딩 벤치마크 1위 석권 (TechCrunch 173점 통합)</span>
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
            <h3 class="minor-detail-headline">폐쇄형 모델 춘추전국시대 속에서 AWS가 던진 초저비용·고속 오픈웨이트 에이전트 승부수</h3>
            <div class="minor-detail-subheadline">Amazon Frontier Model Research · Open Weights · DeepSWE 74.2 · AutomationBench-AA 70.0</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  그동안 자체 폐쇄형 Nova 라인업에 머물렀던 아마존이 12월 1일, 소프트웨어 엔지니어링과 자율 에이전트 워크플로우에 특화된 첫 프론티어 오픈웨이트 모델 <strong>Amazon Ergo</strong>를 공개하며 HN 4.9시간 만에 699점(파생 TechCrunch 보도 173점 통합)을 돌파했습니다. 공개된 <code>DeepSWE</code> pass@1 점수 <strong>74.2%</strong>(Kimi K3.1 Pro 77.9에 이은 2위, Opus 5.5 71.3·GPT-6 Astra 71.2 추월)와 <code>AutomationBench-AA</code> 70.0% 기록이 업계의 판도를 흔들고 있습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[오픈웨이트 판도 변화]</strong> Amazon FMR Open-Weights (Ergo) &rarr; Self-Hosted / Custom Silicon &rarr; DeepSWE 74.2% (US #1)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  자체 하드웨어 파인튜닝과 사내 데이터 통제를 원하는 기업들이 클로즈드 프론티어 API와 대등한 성능의 미국산 오픈웨이트 선택지를 손에 쥐게 됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.aboutamazon.com/amazon-ergo" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 아마존 공식 발표 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50718402" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (306댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~17.6h] Item 11: GTA 6 and the Weaponization of Copyright -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~17.6h</span>
                <span class="minor-metric">🔺 103점 (94댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 1.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 59.09 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;게임 파일 0바이트였는데도 Take-Two DMCA 철퇴 한 방에 GitHub 포크 1,000개가 사라졌다&quot; : 저작권의 무기화</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.dera.page — 호환 레이어 VIctory 파생 저장소 ~1,000개 일괄 차단 사태가 드러낸 GitHub DMCA 자동 집행의 구조적 결함</span>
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
            <h3 class="minor-detail-headline">합법적 클린룸 호환 레이어 포크까지 '예방적 일괄 삭제' 대상이 된 오픈소스 보존의 위기</h3>
            <div class="minor-detail-subheadline">Mubelotix · Take-Two Interactive Mass DMCA (Dec 1, 2026) · Clean-Room Recompilation Law</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  12월 1일, Take-Two Interactive의 대량 DMCA 삭제 통지 한 통으로 에셋이 전혀 포함되지 않았던 Xbox Series 호환 레이어 프로젝트(<code>VIctory</code>) 및 포크 약 1,000개가 GitHub에서 일괄 비활성화됐습니다. 저자는 "단 한 줄의 게임 에셋도 없이 순수 연구 목적으로 포크했을 뿐"이라며, 거대 퍼블리셔의 자동화된 DMCA 남용 앞에 <code>Sega v. Accolade</code>가 보장한 클린룸 호환성 구현의 자유가 GitHub 플랫폼 레벨에서 무력화되고 있음을 고발했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[플랫폼 DMCA 비대칭]</strong> Zero-Asset Clean-Room Repo &rarr; Blanket Publisher DMCA &rarr; ~1,000 Forks Disabled Without Judicial Review
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  반대 소명(Counter-Notice)을 내면 개발자 실명·주소가 대기업 법무팀에 그대로 노출되는 DMCA 구조 때문에 독립 개발자와 소프트웨어 보존 프로젝트들의 탈GitHub·자체 포지 이주 흐름이 한층 가팔라지고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.dera.page/posts/gta-6-weaponization-of-copyright/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50720975" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (94댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~17.6h] Item 12: Claude 5-minute prompt cache vs GPT 30-minute cache -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~17.6h</span>
                <span class="minor-metric">🔺 301점 (130댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 47.79 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;커피 한 잔 마시고 돌아온 6분 사이, Claude의 5분 프롬프트 캐시 만료가 청구서의 23%를 태워버린다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">requesty.ai — 30일 실트래픽 분석: 5~30분 휴식 구간에서 Claude 캐시 만료 손실 15.2% vs GPT(30분 TTL) 0.8% 격차 해부</span>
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
            <h3 class="minor-detail-headline">API 단가표에 적히지 않은 '프롬프트 캐시 TTL(5분 vs 30분)'이 코딩 에이전트 실비용을 최대 34배 벌리는 원리</h3>
            <div class="minor-detail-subheadline">Daniel Van den Berghe (Requesty) · Prompt Cache Economics · 30-Day Coding Agent Traffic</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  개발자가 코딩 에이전트와 일할 때 코드 리뷰·빌드 확인·커피 타임 등으로 5~10분간 입력이 멈추는 일은 다반사입니다. Requesty가 30일간 실트래픽을 계측한 결과, 기본 프롬프트 캐시 유효시간(TTL)이 5분인 Claude는 전체 청구액의 15.2%(최대 23%)를 5~30분 대기 후 캐시 재구축 비용으로 날린 반면, 30분 TTL을 쓰는 GPT는 손실이 0.8%에 그쳤습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[캐시 절벽(Cache Cliff)]</strong> 6-min Pause &rarr; Claude 5m TTL Expired (Full Context Re-Write) vs GPT 30m TTL Hit (10% Cost)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  동일한 백만 토큰당 $2 가격표 모델이라도 작업 패턴에 따라 실제 비용이 극단적으로 갈리므로, 에이전트 하네스 설계 시 1시간 캐시 옵션 또는 경량 킵얼라이브 전략이 핵심 변수로 떠올랐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.requesty.ai/blog/claude-5-minute-prompt-cache" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 데이터 분석 글 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50717029" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (130댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (17.6~35.2h) ==================== -->
        <!-- [HN 17.6~35.2h] Item 13: CIRG Initial Assessment of Anthropic's Lattice Cryptography -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 17.6~35.2h</span>
                <span class="minor-metric">🔺 797점 (436댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 33.43 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;은하계 규모의 양자 연산이 필요하지만, NIST 구조화 격자(Module-LWE)의 점근적 안전성 전제는 흔들렸다&quot; : CIRG 공식 평가</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">cirg.org — 암호학 사고검토그룹(CIRG)이 공개한 Anthropic 양자내성암호(PQC) 공격 논문 정밀 검증 성명 (논문 유출 555점·후속 646점 통합)</span>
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
            <h3 class="minor-detail-headline">구조화 격자(ML-KEM·ML-DSA)에 대한 준다항시간 양자 공격 vs 비구조화 격자 방어력 강화의 진실</h3>
            <div class="minor-detail-subheadline">Cryptography Incident Review Group (CIRG) · Nov 30, 2026 · PQC Security Assessment</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Anthropic이 11월 16일 암호학계에 비공개 공유했던 격자 암호 연구 결과를 두고 루머가 확산되자, 암호학 사고검토그룹(CIRG)이 11월 30일 공식 초기 평가 성명서를 발표했습니다(관련 HN 유출 논문 555점 및 트윗 646점 통합 클러스터). Anthropic은 Ring/Module-LWE 기반 구조화 격자에 대한 양자 준다항시간(Quasi-polynomial) 공격 알고리즘을 제시했으나, 현재의 NIST 표준(ML-KEM·ML-DSA)에 적용하려면 기존 공격보다 훨씬 방대한 "은하계 규모(Galactic)"의 대규모 양자 컴퓨터가 필요해 당장 실용적 위협은 아니라고 선을 그었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[CIRG 기술 판정]</strong> Structured Lattices (Asymptotic Quantum Break, Impractical Scale) vs Unstructured Lattices (Theoretical Security Strengthened)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  당장 ML-KEM/ML-DSA 배포를 중단할 이유는 없지만, 장기적인 PQC 표준 다변화 과정에서 비구조화 격자와 코드 기반 암호의 위상이 재평가되는 분수령이 됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://cirg.org/statements/1/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> CIRG 공식 성명서 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50707834" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (436댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 17.6~35.2h] Item 14: CrowdGPT -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 17.6~35.2h</span>
                <span class="minor-metric">🔺 584점 (234댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 27.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.66 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;데이터센터 없이 전 세계 유휴 게이밍 GPU가 10MB 청크를 나눠 학습하는 0원짜리 공동 소유 AI&quot; : CrowdGPT</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">crowdgpt.net — CUDA·ROCm·MPS·XPU·CPU 클라이언트로 개인 PC 유휴 GPU를 연결해 모두에게 귀속되는 오픈 모델을 훈련</span>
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
            <h3 class="minor-detail-headline">대기업의 수만 개 H100 데이터센터 독점에 맞선 SETI@home식 분산 LLM 사전학습 실험</h3>
            <div class="minor-detail-subheadline">CrowdGPT · Datacenterless Collaborative AI · Windows/macOS/Linux Desktop &amp; Headless</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 학습 인프라 비용이 천문학적으로 치솟으면서 프론티어 모델이 소수 빅테크의 전유물이 되자, 시민들의 유휴 RTX·Apple Silicon·AMD GPU 연산력을 모으자는 <strong>CrowdGPT</strong>가 HN 584점을 기록했습니다. 데스크톱 앱이나 헤드리스 워커를 실행하면 HuggingFace의 공개 데이터셋에서 10MB 청크를 스트리밍받아 로컬 파일 접근 없이 그래디언트 기여를 수행하고 결과 모델을 커뮤니티에 완전 공개합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[분산 풀링]</strong> Public 10MB HF Chunks &rarr; Consumer GPUs (CUDA/ROCm/MPS) &rarr; Collaborative Open Checkpoints
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HN 댓글 창에서는 비잔틴 내결함성(악의적 그래디언트 포이즈닝 방어)과 소비자 인터넷 업로드 대역폭 한계를 어떻게 넘을지를 두고 치열한 분산학습 아키텍처 토론이 벌어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.crowdgpt.net/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> CrowdGPT 공식 사이트
              </a>
              <a href="https://news.ycombinator.com/item?id=50705136" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (234댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 17.6~35.2h] Item 15: Weights-as-Code -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 17.6~35.2h</span>
                <span class="minor-metric">🔺 528점 (183댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 33.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 15.64 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;경사하강법 0스텝 — LLM이 직접 짠 컴파일러 코드로 언어모델 가중치의 97%를 채워 넣었다&quot; : Weights-as-Code</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">weights-as-code.pages.dev — 31.8B 토큰 코퍼스 통계를 7.96 GiB 희소 테이블로 컴파일하고 103M 네트워크만 학습해 퍼플렉시티 11% 개선</span>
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
            <h3 class="minor-detail-headline">가중치 공간 프로그래밍(WSP)과 Engram 테이블을 결합해 재학습 없는 지식 업데이트까지 구현한 독립 연구</h3>
            <div class="minor-detail-subheadline">Youngseong Kim · Weight-Space Compiler (97% Frozen Tables + 103M Trained Net) · PPL 46.4 vs 52.1</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  트랜스포머의 수십억 개 가중치 중 상당 부분은 사실상 거대한 사실·n-gram 기억 저장소 역할에 소모됩니다. 독립 연구자 김영성(Youngseong Kim)은 LLM이 직접 작성한 컴파일러 <code>P</code>로 31.8B 토큰 코퍼스 <code>D</code>를 <strong>7.96 GiB 규모의 동결 희소 테이블(모델 전체 바이트의 97%)</strong>로 역전파 없이 컴파일한 뒤, 그 위에 103M 파라미터 네트워크만 단일 GPU에서 10B 토큰으로 학습시키는 아키텍처를 공개해 HN 528점을 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[WSP + Engram]</strong> LLM Compiler <code>P(D)</code> &rarr; 7.96 GiB Sparse Tables (97% Bytes, 0 Grad) + 103M Transformer &amp; Training-Free Edit Layer
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  FineWeb-Edu 평가에서 동급 파라미터 모델(PPL 52.1) 대비 단어 퍼플렉시티를 11% 낮춘 46.4를 달성했고, 사전학습 후에도 외부 편집 레이어만으로 재훈련 없이 새로운 사실을 주입할 수 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://weights-as-code.pages.dev/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 프로젝트·논문 페이지 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50699217" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (183댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (35.2~52.8h) ==================== -->
        <!-- [HN 35.2~52.8h] Item 16: Banned from Google? -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 35.2~52.8h</span>
                <span class="minor-metric">🔺 980점 (455댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 47.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.53 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;구글 계정 정지 이의신청은 연속성 계획이 아니다&quot; — 19개 구글 의존성 탈출 실전 매뉴얼</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">bannedfromgoogle.com — Authenticator·Gmail·패스워드·사진 등 단일 빅테크 계정 폐쇄에 대비한 단계별 마이그레이션 가이드</span>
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
            <h3 class="minor-detail-headline">하루아침에 디지털 신분·2FA·도메인·클라우드 사진까지 잃지 않기 위한 3단계 분산 백업 플레이북</h3>
            <div class="minor-detail-subheadline">bannedfromgoogle.com · 19 Google Service Replacement Guides · Identity Continuity</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  자동화된 스팸·정책 탐지 오작동으로 수십 년간 쓴 Google 계정이 예고 없이 영구 정지되고, 사람 상담원에게 닿을 길조차 없는 사례가 누적되면서 <strong>bannedfromgoogle.com</strong>이 HN 980점·455댓글의 거대한 공감을 얻었습니다. 사이트는 이미 잠긴 사람과 사전에 대비하려는 사람을 나눠 1순위 신원(Google Authenticator 2FA, Gmail, Google Sign-In OAuth)부터 대체 서비스로 분리하는 절차를 안내합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[디지털 주권 회복]</strong> Tier 1 Identity (2FA·Mail·OAuth) &rarr; Custom Domain + Open Password Vault &rarr; Zero Single-Vendor Lockout
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  개발자들 사이에서 "이메일은 반드시 개인 도메인으로, 2FA 시드와 패스키는 하드웨어 키·오픈소스 금고(Bitwarden/KeePassXC)로 독립시켜야 한다"는 원칙이 재확인됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://bannedfromgoogle.com/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 19개 서비스 탈출 가이드 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50693315" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (455댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 35.2~52.8h] Item 17: Ask HN: Apple suspended my dev account 69 days ago -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 35.2~52.8h</span>
                <span class="minor-metric">🔺 699점 (227댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 37.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.75 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;애플이 내 개발자 계정을 정지한 지 69일째, 단 한 명의 인간 담당자도 응답하지 않는다&quot; : Ask HN 공분</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">news.ycombinator.com — 정당한 앱 배포마저 플랫폼 게이트키퍼의 자동화 블랙박스 앞에서 무력화되는 App Store 생태계 구조 비판</span>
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
            <h3 class="minor-detail-headline">모호한 DPLA 조항 인용 후 두 달 넘게 이어진 자동 응답 봇 루프와 1인 개발자 생계 위협</h3>
            <div class="minor-detail-subheadline">Ask HN · Apple Developer Account Suspension · Platform Gatekeeper Accountability</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  합법적으로 앱을 운영하던 개발자가 애플로부터 구체적 사유 없는 개발자 계정 정지 통보를 받은 뒤, 69일 동안 오직 기계적 템플릿 회신만 받으며 생업이 멈춘 사연이 HN 699점·227댓글을 기록했습니다. 앞선 Google 계정 정지 가이드와 맞물려, 앱 스토어·클라우드 양대 플랫폼의 비가역적 '알고리즘 추방' 문제가 개발자 사회의 핵심 의제로 부상했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[게이트키퍼 블랙박스]</strong> Opaque Account Flag &rarr; Automated Template Loop (69+ Days) &rarr; Zero Human Escalation SLA
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  모바일 앱 개발자들 사이에서 네이티브 스토어 단일 의존도를 낮추고 웹/PWA·크로스플랫폼 대안 채널을 병행해야 한다는 경각심이 커지고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://news.ycombinator.com/item?id=50697631" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> Ask HN 원문 &amp; 토론 (227댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 35.2~52.8h] Item 18: Claude and I found a dwarf planet candidate -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 35.2~52.8h</span>
                <span class="minor-metric">🔺 529점 (200댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 47.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.23 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;루빈 천문대 2025 관측 데이터와 Claude의 버그 포착으로 태양계 50번째 규모 왜소행성 후보를 찾았다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">joshuawolk.com — 빽빽한 은하수 배경 속 미지 천체 궤적을 추적하고 과거 서베이 교차검증 파이프라인의 코드 결함을 AI와 함께 풀어낸 천문학 르포</span>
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
            <h3 class="minor-detail-headline">시민 과학자와 LLM의 협업이 역대 최대 카메라(Vera C. Rubin Observatory) 데이터에서 거대 태양계 천체를 건져 올리다</h3>
            <div class="minor-detail-subheadline">Joshua Wolk · Rubin Observatory 2025 Survey · ~27th Largest Minor Planet Candidate</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  칠레 루빈 천문대(Rubin Observatory)의 2025년 공개 데이터 중 별이 극도로 밀집한 은하수 띠에서 새로운 왜소행성 후보(태양·행성·위성 포함 태양계 전체 약 50위, 소행성·왜소행성 중 약 27위 크기)를 발견한 실화가 HN 529점을 모았습니다. 저자는 일주일간 과거 관측 서베이에서 동일 천체가 보이지 않아 좌절하던 중, 분석 파이프라인의 좌표/필터링 버그를 Claude가 정확히 집어내면서 과거 궤도 증거까지 연결할 수 있었다고 밝혔습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[AI 과학 발견 루프]</strong> Rubin Milky Way Crowded Field &rarr; Candidate Track &rarr; LLM Spots Cross-Match Pipeline Bug &rarr; Archival Confirmation
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  거대 천문학 데이터셋에서 AI가 '마법의 오라클'이 아니라 <strong>연구자의 데이터 분석·디버깅 파이프라인을 가속하는 정밀 현미경</strong>으로 작동한 모범 사례로 주목받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 발견 기록 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50693649" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (200댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
