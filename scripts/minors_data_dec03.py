# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-03 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 2일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: Janiecc/chat-memory-refinery -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 11개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 8.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.27 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;ChatGPT 대화 내보내기에서 검증 가능한 장기 기억만 2단계 에이전트로 정제한다&quot; : Chat Memory Refinery</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Janiecc/chat-memory-refinery — Router와 Extractor 파이프라인으로 원문 근거를 대조해 감사 가능한 장기 기억 후보를 추출하는 로컬 툴킷 (MIT)</span>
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
            <h3 class="minor-detail-headline">AI 대화 기록을 통째로 RAG에 붓지 않고 근거 스니펫·검토 상태를 붙여 정제하는 오프라인 메모리 정련기</h3>
            <div class="minor-detail-subheadline">MIT · Python · Two-Stage Router &amp; Extractor Pipeline · Auditable Memory</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  사용자가 ChatGPT나 Claude 대화 내보내기(JSON/ZIP)를 개인 에이전트 메모리로 옮길 때, 잡담과 환각까지 그대로 장기 기억에 박혀 후속 추론을 오염시키는 문제가 잦습니다. <strong><code>Janiecc/chat-memory-refinery</code></strong>는 저비용 Router/Classifier로 가치 있는 대화 분기만 걸러낸 뒤, Extractor 에이전트와 로컬 검증 레이어로 원문 근거(Evidence Snippet)와 <code>tentative/pending</code> 검토 상태를 부착합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[2단계 메모리 정련]</strong> ChatGPT JSON/ZIP &rarr; Router Agent 필터링 &rarr; Extractor Agent 추출 &rarr; Evidence Check &rarr; Structured Sink
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  에이전트 메모리 벤더 종속 없이 추출기와 저장소(Sink)를 교체 가능한 인터페이스로 분리해 로컬 개인화 파이프라인의 표준 레퍼런스로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Janiecc/chat-memory-refinery" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: mrmike/md2kindle -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 2개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 0.95 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;외부 패키지 0개·Python 표준 라이브러리만으로 마크다운을 Kindle 전자책으로 굽는다&quot; : md2kindle</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">mrmike/md2kindle — Antigravity·Claude Code·Codex·Gemini 등 다양한 에이전트에서 공용으로 쓰는 무의존성 Kindle 변환 스킬 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">Calibre나 Pandoc 설치 없이 Python 3.9+ 표준 라이브러리만으로 전자책 문서를 조판하는 Agent Skills 호환 도구</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Python 3.9+ stdlib · Zero Dependencies · Agent Skills Open Standard</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 코딩 에이전트가 작성한 긴 기술 분석 리포트를 출퇴근길 Kindle Paperwhite에서 읽으려면 무거운 LaTeX·Pandoc·Calibre 도구를 깔아야 했습니다. <strong><code>mrmike/md2kindle</code></strong>는 단 하나의 외부 라이브러리도 설치하지 않고 순수 Python 표준 라이브러리만으로 마크다운 문서를 Kindle 호환 포맷으로 변환하는 크로스 에이전트 스킬·플러그인을 제공합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[제로 의존성 조판]</strong> Markdown 리포트 &rarr; Pure Python 3.9+ Stdlib 파서 &rarr; Kindle 레이아웃 패키징 &rarr; E-Ink 기기 전송
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  Agent Skills 오픈 표준을 따르므로 Claude Code·Codex·Antigravity·Gemini CLI·Cursor 등 어떤 호스트 샌드박스에서도 즉시 동작하는 경량 유틸리티 설계가 강점입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/mrmike/md2kindle" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: 3bdulrahmanOthman/design-director -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 3개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 0.92 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 에이전트에게 천편일률적 UI 템플릿 대신 크리에이티브 디렉터의 안목을 이식한다&quot; : Design Director</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">3bdulrahmanOthman/design-director — 제품 의도를 리서치·아트 디렉션·비평 리뷰까지 거친 디자인 결과물로 전환하는 프로바이더 중립 스킬 (MIT)</span>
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
            <h3 class="minor-detail-headline">모두 똑같아 보이는 'AI 생성 보라색 그라데이션 UI'를 벗어나 아트 디렉션 판단 체계를 강제하는 에이전트 스킬</h3>
            <div class="minor-detail-subheadline">MIT · Provider-Neutral Agent Skill · Art Direction &amp; Visual Critique</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  LLM에게 웹·앱 디자인을 시키면 매번 비슷비슷한 카드 레이아웃과 뻔한 컴포넌트만 쏟아내는 문제가 고질적입니다. <strong><code>3bdulrahmanOthman/design-director</code></strong>는 단순 컴포넌트 프롬프트가 아니라, 도메인 리서치 → 시각적 콘셉트 수립 → 타이포그래피·색채 규율 → 자체 비평(Critique) 리뷰 루프를 강제하는 크리에이티브 디렉션 스킬입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[아트 디렉션 루프]</strong> Product Intent &rarr; Visual Research &rarr; Art Direction Spec &rarr; Reviewed Deliverable
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  특정 모델 벤더에 묶이지 않는 프로바이더 중립 구조로 설계되어 에이전트 기반 프론트엔드 디자인 품질을 한 단계 끌어올리는 워크플로우 자산으로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/3bdulrahmanOthman/design-director" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: Shrey-55/3b1b-explainer -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 103개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 13.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.78 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;논문을 넣으면 Manim 애니메이션·레이아웃 감사·Kokoro 음성까지 3Blue1Brown 스타일 해설 영상을 뽑는다&quot; : 3b1b-explainer</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Shrey-55/3b1b-explainer — Muon·Shampoo·LoRA 해설 영상 예제와 함께 공개된 로컬 Manim CE + Kokoro-82M 영상 제작 파이프라인 (MIT)</span>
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
            <h3 class="minor-detail-headline">AI가 생성한 수학 애니메이션에서 수식 겹침을 자동 검수하고 로컬 82M TTS로 더빙까지 끝내는 교육 영상 엔진</h3>
            <div class="minor-detail-subheadline">MIT · Python · Manim CE + Layout Auditor + Kokoro-82M Voiceover</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  LLM에게 Manim 애니메이션 코드를 짜달라고 하면 텍스트와 그래프가 화면 밖으로 튀어나가거나 서로 겹치는 문제가 잦습니다. <strong><code>Shrey-55/3b1b-explainer</code></strong>는 Manim CE 렌더링 후 프레임별 겹침·여백을 잡아내는 <strong>자동 레이아웃 감사기(Layout Auditor)</strong>와 로컬 <code>Kokoro-82M</code> 내레이션을 결합해 Muon(5분)·Shampoo(6분)·LoRA(7분) 풀 영상 예제를 통째로 공개했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[3b1b 영상 파이프라인]</strong> Paper/Concept &rarr; Manim CE Scene &rarr; Auto Layout Auditor &rarr; Kokoro-82M TTS &rarr; Synced Video
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  클라우드 유료 TTS API 없이 100% 로컬 환경에서 시각적 완결성과 교육적 내러티브를 갖춘 기술 해설 영상을 양산할 수 있어 13시간 만에 103스타를 넘겼습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Shrey-55/3b1b-explainer" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: ricky5932TW/market-terminal -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 87개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.04 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;4개 AI 모델·몬테카를로 분위수 예측과 다중 시장 포지션 원장을 통합한 크로스 에셋 터미널&quot; : Market Terminal</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ricky5932TW/market-terminal — K선 차트 위에서 다중 AI 앙상블·몬테카를로 시나리오 예측과 시장별 독립 회계를 돌리는 Python 워크벤치 (MIT)</span>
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
            <h3 class="minor-detail-headline">단일 포인트 가격 예측 대신 몬테카를로 분위수 분포로 리스크 범위를 시각화하는 오픈소스 퀀트 터미널</h3>
            <div class="minor-detail-subheadline">MIT · Python · 4-Model AI Ensemble · Monte Carlo Quantile Forecasting</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  개인 트레이더와 소규모 퀀트 팀은 주식·암호화폐·원자재 자산을 서로 다른 스프레드시트와 차트 앱에 흩어두고 관리하곤 합니다. <strong><code>ricky5932TW/market-terminal</code></strong>은 K선 차트 위에 4종의 AI 예측 모델과 <strong>몬테카를로 분위수(Quantile) 확률 팬</strong>을 겹쳐 보여주고, 시장별 독립 원장으로 포지션 비중 결정을 돕습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[퀀트 의사결정 루프]</strong> Multi-Asset OHLCV &rarr; 4 AI Models + Monte Carlo Quantiles &rarr; Independent Market Ledger &amp; Sizing
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  확률 분포 기반 리스크 관리와 다중 시장 원장 회계를 MIT 오픈소스 데스크톱 터미널로 묶어 아시아권 퀀트 개발자들 사이에서 빠르게 확산 중입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/ricky5932TW/market-terminal" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: NandhaKishorM/sthiti -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 90개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 5.91 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;사전 파인튜닝을 넘어, 배포 후 실제 사용 중 매 변화마다 스스로 학습을 이어가는 모델&quot; : Sthiti</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">NandhaKishorM/sthiti — 고정된 추론 가중치의 한계를 깨고 런타임 환경 변화에 맞춰 지속 적응하는 연속 학습 프레임워크 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">오프라인 파인튜닝이 끝난 뒤에도 실사용 피드백을 통해 망각 없이 가중치를 갱신하는 지속 학습 아키텍처</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Python · Continual In-Use Learning Beyond Fine-Tuning</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘날 대부분의 AI 모델은 배포되는 순간 지식이 동결되며, 새 도메인이나 사용자 습관에 맞추려면 매번 고비용의 재학습이나 임시방편 프롬프트 패치에 의존해야 합니다. <strong><code>NandhaKishorM/sthiti</code></strong>는 모델이 실제로 사용되는 과정 속에서 접하는 모든 변화와 신호를 즉각 학습 루프로 흡수하는 'Beyond Fine-Tuning' 패러다임을 구현했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[지속 적응 루프]</strong> Live Deployment Input &rarr; Context/Outcome Shift &rarr; Online Weight Adaptation &rarr; Retained Base Knowledge
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  Apache-2.0 오픈소스 코드로 공개되어 에이전트의 '영구 메모리' 문제를 컨텍스트 창이 아닌 모델 가중치 레벨의 지속 학습으로 풀려는 연구자들의 관심을 모으고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/NandhaKishorM/sthiti" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: matheusmongarde/zapflow -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 242개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.52 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;월 구독료 없이 내 PC·VPS에서 WhatsApp을 칸반·Pix 결제·AI 에이전트 CRM으로 바꾼다&quot; : ZapFlow OS</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">matheusmongarde/zapflow — Node 22·React 19 기반으로 메신저 상담·영업 퍼널·자동 결제·AI 응대를 통합한 셀프호스팅 CRM (MIT)</span>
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
            <h3 class="minor-detail-headline">고가의 SaaS 메신저 CRM 종속을 끊어낸 로컬·VPS 셀프호스팅 올인원 고객 응대 플랫폼</h3>
            <div class="minor-detail-subheadline">MIT · Node.js 22 / React 19 · WhatsApp CRM + Kanban + AI Agents</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  남미와 글로벌 중소상공인 생태계에서는 거의 모든 상거래가 WhatsApp 채팅창에서 이뤄지지만, 상용 CRM SaaS는 좌석당 월 구독료와 메시지 마진이 무겁습니다. <strong><code>matheusmongarde/zapflow</code></strong>는 고객 응대, 칸반 영업 퍼널, Pix 즉시 결제, 일정 예약, AI 챗봇 에이전트를 MIT 오픈소스 단일 패키지로 묶어 21시간 만에 242스타를 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[셀프호스팅 CRM]</strong> WhatsApp Stream &rarr; AI Agent Triage &rarr; Kanban Deal Pipeline &rarr; Schedule &amp; Pix Settlement
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  메신저 중심 상거래 시장에서 비싼 클라우드 CRM을 로컬 VPS 한 대로 대체하는 실전형 AI 에이전트 비즈니스 소프트웨어의 확산 사례입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/matheusmongarde/zapflow" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: SandBar-developer/VIctory-SandBar (Cluster Representative) -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 297개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.25 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;ReBar 통합 메모리로 Xbox Series 실행 파일을 윈도우 D3D12 네이티브로 돌린다&quot; : VIctory-SandBar (+콘솔 GDK 호환 클러스터)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">SandBar-developer/VIctory-SandBar — 매 프레임 VRAM 복사 대신 Resizable BAR에 메모리를 직접 올리는 Rust 호환 레이어 (GPL-3.0 · 파생 생태계 4종 통합)</span>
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
            <h3 class="minor-detail-headline">DMCA 칼바람 이후 Rust ReBar·Apple Metal·Win64 D3D12로 재분화한 차세대 콘솔 클린룸 호환 레이어 군단</h3>
            <div class="minor-detail-subheadline">GPL-3.0 · Rust · Resizable BAR Unified Memory · Clustered Ecosystem (4 Repos)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  <code>VIctory</code> 프로젝트에 대한 대량 DMCA 차단 이후, 같은 20~30시간대 깃허브에 게임 에셋 없이 바이너리 호환 계층만 새로 짠 파생 프로젝트들이 동시다발적으로 급부상했습니다. 대표격인 <strong><code>SandBar-developer/VIctory-SandBar</code></strong>는 콘솔의 통합 메모리 구조를 PC에서 재현하기 위해 매 프레임 GPU로 복사하던 병목을 없애고 <strong>Resizable BAR(ReBar)</strong> 위로 GPU 메모리를 직접 배치해 Direct3D 12로 번역합니다(Windows 11 24H2+ · RTX 30+).
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[통합된 콘솔 호환 클러스터]</strong> VIctory-SandBar(Win11 ReBar·★297) &parallel; macbox-gdk(macOS Metal·★178) &parallel; RAZDA4A-ENGINE(★100) &parallel; blackbebec(★64)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 파생 생태계 &amp; 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  동일 이슈에서 파생된 Apple Metal 백엔드 <code>0xjohnnydev/macbox-gdk</code>(★178), <code>crossducking/RAZDA4A-ENGINE</code>(★100), 정적 재컴파일 번역기 <code>fxceless/blackbebec</code>(★64)까지 모두 하나의 클러스터로 묶일 만큼, 콘솔 GPU API의 클린룸 Rust 재구현 실험이 빠르게 다각화되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/SandBar-developer/VIctory-SandBar" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: oliverbhull/silent-dictation -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 153개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.04 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;소리 내지 않고 AirPods 모션 센서만으로 발화 단어를 인식한다&quot; : Silent Dictation</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">oliverbhull/silent-dictation — macOS 14+ 환경에서 AirPods IMU 모션 스트림을 수집·학습해 무성 발화(Silent Speech)를 판별하는 Swift 프로토타입</span>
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
            <h3 class="minor-detail-headline">별도 특수 하드웨어 없이 기존 에어팟의 미세 머리·턱 진동 모션 센서로 무성 명령어를 해독하는 macOS 실험작</h3>
            <div class="minor-detail-subheadline">Swift · macOS 14+ · AirPods Motion &amp; Fitness Stream · Silent Speech Interface</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  도서관이나 오픈 오피스에서 AI 에이전트에게 음성 명령을 내리기는 민망하지만, 입 모양이나 미세 발성 시 턱과 두개골에 전달되는 진동은 에어팟의 모션 센서에 고스란히 잡힙니다. <strong><code>oliverbhull/silent-dictation</code></strong>은 macOS Motion &amp; Fitness 스트림과 초기 마이크 기준 데이터를 짝지어 소규모 어휘를 모션 신호만으로 분류하는 네이티브 Swift 앱입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[AirPods 무성 입력]</strong> AirPods IMU Motion Stream &rarr; 로컬 데이터셋 캘리브레이션 &rarr; 소규모 어휘 무성 발화 분류
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  모든 데이터셋과 모델을 사용자 로컬 <code>Application Support</code>에 저장하는 완전 온디바이스 구현으로, 웨어러블 IMU 기반 차세대 저소음 HCI 입력 방식의 가능성을 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/oliverbhull/silent-dictation" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Anthropic and OpenAI should release their secret internal models -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 331점 (168댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 144.80 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;아모데이 CEO여, 투명성과 속도를 원한다면 그 비밀 내부 모델의 장벽을 허물라&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">dwarkesh.com — 드와르케시 파텔이 Anthropic과 OpenAI를 향해 공개 모델과 비공개 내부 모델 간의 격차 해소를 촉구한 에세이</span>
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
            <h3 class="minor-detail-headline">대중이 쓰지 못하는 초거대 내부 모델이 촉발하는 규제 포획과 AI 안전 검증의 비대칭성 논란</h3>
            <div class="minor-detail-subheadline">Dwarkesh Patel · Frontier AI Transparency &amp; Internal-External Gap</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Anthropic의 다리오 아모데이 CEO가 '속도 조절(Pacing)'과 입법 필요성을 역설하는 에세이를 내자, 팟캐스터 드와르케시 파텔이 로널드 레이건의 연설을 패러디한 직격탄을 날렸습니다. 정작 프론티어 연구소들이 외부에는 풀지 않은 강력한 내부 모델을 보유한 채 막연한 위험과 규제를 논하면, 외부 연구자와 사회 전체가 실제 역량을 검증할 길이 막힌다는 비판입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[정보 비대칭 딜레마]</strong> 비공개 내부 프론티어 모델 &rarr; 외부 검증 불가 &rarr; 일방적 규제 요구 &rarr; 'No Internal-External Gap' 촉구
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  등록 2.3시간 만에 331점을 돌파하며, AI 안전성 논쟁의 핵심이 '모델을 멈출 것인가'에서 '비공개 특권 모델의 투명성 검증을 어떻게 강제할 것인가'로 옮겨가고 있음을 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.dwarkesh.com/p/no-internal-external-gap" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 에세이 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50735572" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (168댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: Objections to "AI" -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 459점 (672댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 8.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 56.04 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;마스토돈 창시자 오이겐 로흐코가 LLM을 'AI'라 부르기를 거부하며 정리한 기술적·사회적 반론&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">eugenrochko.com/robots — 672개 댓글이 쏟아지며 엔지니어링 윤리, 신뢰성, 저작권, 노동 대체 논쟁으로 번진 살아있는 선언문</span>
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
            <h3 class="minor-detail-headline">대형 언어모델의 마케팅 프레임을 해체하고 오픈웹 개발자의 거부 원칙을 정리한 Mastodon 창시자의 글</h3>
            <div class="minor-detail-subheadline">Eugen Rochko · Mastodon Founder · Critical Essay on LLMs (672 Comments)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  분산 소셜 네트워크 Mastodon의 창시자 오이겐 로흐코가 대형 언어모델(LLM) 사용과 소비를 거부하는 이유를 조목조목 정리한 문서 <em>Objections to "AI"</em>가 해커 뉴스에서 무려 <strong>672개 댓글</strong>의 격론을 촉발했습니다. 그는 "AI"라는 단어 자체가 LLM 기업의 마케팅 포장지라고 규정하며, 신뢰 불가능한 확률적 출력과 크롤링 무단 학습, 소프트웨어 품질 저하를 정면으로 비판했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[HN 672댓글 격론 구도]</strong> LLM 거부론(저작권·환각·인간 소통 훼손) &harr; 실용주의 엔지니어링(생산성·도구적 활용)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  오픈소스 커뮤니티 내부에서도 AI 코드 기여 금지 정책(Godot·GameMaker 등)과 전면 도입 진영 사이의 철학적 단층선이 점점 더 선명해지고 있음을 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://eugenrochko.com/robots" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 선언문 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50729515" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (672댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: The end of freelance web development -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 252점 (229댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 52.98 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;17년 차 프리랜서 웹 개발자가 고백한 '토큰 경제' 앞에서의 사업 종료 선언&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">marcarea.com — 고객이 몇 개의 토큰과 극소수 비용만으로 더 나은 웹사이트를 뽑아내는 시대에 프리랜서 시장의 구조적 종말을 진단한 글</span>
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
            <h3 class="minor-detail-headline">단순 구현 외주 시장이 사라지고 '코딩 에이전트 매니지먼트'로 재편되는 소프트웨어 자영업의 현주소</h3>
            <div class="minor-detail-subheadline">MarcArea · 17-Year Freelancer Perspective · Coding Agents vs Web Agencies</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  17년간 프리랜서 웹 개발자로 일해온 저자가 불과 몇 달 사이에 자신의 비즈니스가 지속 불가능해졌음을 담담히 고백한 글이 252점·229댓글을 모았습니다. 고객이 직접 저렴한 LLM 토큰을 소비해 웹 결과물을 얻는 시대에, 기존의 시간당 개발·중소기업 사이트 구축 모델은 단위 경제성이 완전히 무너졌다는 진단입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[웹 외주 시장 재편]</strong> 수작업 PHP/JS 외주 단가 &rarr; 저비용 토큰+코딩 에이전트 대체 &rarr; 비즈니스 설계·에이전트 감독으로 이동
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  댓글에서는 단순 랜딩 페이지 외주는 소멸했지만, 레거시 통합·보안 감사·도메인 책임이 걸린 엔지니어링 컨설팅의 가치는 오히려 높아졌다는 반론과 해법이 교차했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://marcarea.com/weblog/2026/11/04/ai-and-me" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50732864" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (229댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: Don't Trust People Who Talk Like This -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 860점 (395댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 84.77 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;이런 말투를 쓰는 사람들을 믿지 마라&quot; — 테드 지오이아의 테크·기업 과장 수사 해부</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">honest-broker.com — 공허한 유행어와 조작된 낙관론으로 기술 실패와 책임을 가리는 현대 테크 업계의 화법을 고발한 860점 화제작</span>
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
            <h3 class="minor-detail-headline">현실의 문제를 직시하지 않고 완곡어법과 마케팅 은어로 사고를 마비시키는 실리콘밸리 언어에 대한 경고</h3>
            <div class="minor-detail-subheadline">Ted Gioia · The Honest Broker · Language, Accountability &amp; Tech Hype</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  문화 비평가 테드 지오이아가 기업의 발표문과 테크 리더들의 연설에서 반복되는 기만적 언어 패턴을 정밀 해부한 칼럼이 HN <strong>860점·395댓글</strong>을 기록했습니다. 구체적인 숫자와 인과관계 대신 모호한 미래 시제와 과장된 유행어로 실질적 결함을 덮으려는 화법을 포착하는 기준을 제시하며 엔지니어들의 뜨거운 공감을 얻었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[언어 감별 프레임]</strong> 모호한 추상화·면피성 수동태 탐지 &rarr; 검증 가능한 사실·수치 요구 &rarr; 홍보 거품 필터링
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  LLM이 쏟아내는 유창한 기업형 미사여구가 넘쳐나는 시대에, '명확하고 검증 가능한 기술 문서'와 '공허한 설득용 텍스트'를 구분하는 문해력의 중요성을 환기했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 칼럼 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50728302" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (395댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: The bitter lesson ate your AI factory -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 331점 (264댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 30.37 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;리치 서튼의 '쓴 교훈(Bitter Lesson)'이 당신이 정성껏 짠 AI 팩토리와 하네스를 삼켜버렸다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">zmievsa.org — 프롬프트 엔지니어링, 스펙 주도 개발, 복잡한 루프 오케스트레이션이 차세대 모델 한 방에 무용지물이 되는 냉혹한 현실 분석</span>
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
            <h3 class="minor-detail-headline">인간의 도메인 휴리스틱을 덧씌운 복잡한 에이전트 파이프라인이 왜 다음 세대 모델 앞에서 매번 폐기되는가</h3>
            <div class="minor-detail-subheadline">Stanislav Zmiev · Rich Sutton's Bitter Lesson Applied to Agentic Harnesses</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 코드 자동완성에서 프롬프트 엔지니어링, 하네스 엔지니어링, 스펙 주도 개발(SDD), 다크 팩토리까지 엔지니어들이 땀 흘려 구축한 워크플로우가 새로운 프론티어 모델이 나올 때마다 한꺼번에 무용지물이 되는 현상을 정면으로 다뤘습니다. 저자는 그 원인이 체스·바둑에서 입증된 리치 서튼의 '쓴 교훈'—즉 <strong>인간의 지식을 욱여넣은 복잡한 규칙은 결국 더 큰 연산과 일반 학습에 패배한다</strong>는 법칙에 있다고 분석합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Bitter Lesson 순환]</strong> 수작업 하네스·루프 설계 &rarr; 차세대 모델의 내재화 &rarr; 하네스 삭제 및 단순 루프 회귀
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HN 264개 댓글에서는 "과잉 하네스는 버려야 하지만, 샌드박스·테스트·검증 인터페이스는 모델이 커져도 영원히 남는다"는 실무 합의가 도출됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 블로그 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50727922" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (264댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: OpenMono -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 350점 (107댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 19.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.56 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;90종 스타일·9가지 굵기·55개 합자·3,527글자를 갖춘 완전 무료 오픈소스 코딩 폰트&quot; : OpenMono</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">openmono.com — OpenCode 코딩 에이전트를 위해 Anomaly가 Iosevka 기반으로 전면 재설계해 공개한 고정폭 서체</span>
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
            <h3 class="minor-detail-headline">터미널 코딩 에이전트부터 IDE·데스크톱·웹까지 일관된 가독성을 제공하는 90스타일 오픈소스 모노스페이스 서체</h3>
            <div class="minor-detail-subheadline">OpenMono by Anomaly (for OpenCode) · 9 Weights · 5 Widths · 3,527 Glyphs</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  터미널·데스크톱·웹 기반 오픈소스 코딩 에이전트 <code>OpenCode</code>를 만드는 Anomaly 팀이 자체 제작해 전 세계에 100% 무료로 공개한 고정폭(Monospace) 서체입니다. 검증된 <code>Iosevka</code>를 토대로 Thin(100)부터 Black(900)까지 9가지 굵기를 개별 작도했으며, 5가지 자폭과 55종 코딩 합자(Ligatures), 3,527개 글리프를 포함해 총 90개 스타일 패밀리를 제공합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[서체 스펙]</strong> Iosevka 기반 · 9 Weights(100~900) × 5 Widths · 55 Ligatures · 3,527 Characters
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 에이전트 시대의 터미널 대시보드와 디프(Diff) 뷰를 장시간 응시하는 개발자들에게 상용 유료 코딩 폰트 못지않은 고해상도 타이포그래피 대안으로 호평받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://openmono.com/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> OpenMono 공식 사이트
              </a>
              <a href="https://news.ycombinator.com/item?id=50724381" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (107댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: Code-driven AI illustrations -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 442점 (197댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 20.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.22 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;전용 이미지 모델의 그림보다 LLM이 짠 SVG·코드 기반 일러스트레이션이 훨씬 실용적이다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">simonwillison.net — 사이먼 윌리슨이 2026년 프론티어 텍스트 모델의 2D/3D 코드 생성 시각 추론 능력을 분석한 기록</span>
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
            <h3 class="minor-detail-headline">픽셀 확산 모델의 환각 오타 대신 수정 가능하고 선명한 벡터 SVG·HTML 다이어그램을 직접 코딩하는 LLM</h3>
            <div class="minor-detail-subheadline">Simon Willison · Visual Reasoning in Frontier Text LLMs · Editable Vector Diagrams</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  사이먼 윌리슨은 최근 프론티어 텍스트 LLM들이 확산 기반 이미지 생성 모델과 달리 정확한 텍스트 라벨, 기하학적 정렬, 그리고 사후 수정이 가능한 SVG·HTML/CSS·3D 코드를 직접 출력하는 능력이 비약적으로 향상됐다고 짚었습니다. 기술 문서나 아키텍처 도해에서는 흐릿한 래스터 그림보다 <strong>코드로 생성된 벡터 도해</strong>가 압도적으로 유용하다는 통찰이 HN 442점을 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[래스터 vs 코드 일러스트]</strong> 확산 모델(수정 불가·오타 위험) &rarr; 텍스트 LLM(SVG/CSS 코드·100% 정밀 편집 가능)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  오늘 커버 스토리 1위인 Rust CAD 엔진 <code>Forma</code>와도 정확히 맞닿는 흐름으로, AI의 시각 표현이 '픽셀 생성'에서 '구조화된 기하 코드 생성'으로 진화 중임을 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 포스트 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50724017" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (197댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: Can we stop with the vulnerability FUD -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 325점 (250댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.84 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI가 찾은 모든 취약점을 '역대급 재앙'으로 포장하는 공포 마케팅(FUD) 좀 멈춥시다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">shubs.io — Assetnote 공동창립자 슈브함 샤가 AI 취약점 발굴 시대 보안 업계의 과장 홍보와 피로감을 정면 비판한 글</span>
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
            <h3 class="minor-detail-headline">프론티어 모델이 난해한 버그를 쏟아내는 시대, 과장된 '세계 멸망급' 공포가 정작 진짜 위기를 가린다</h3>
            <div class="minor-detail-subheadline">Shubham Shah (Assetnote) · AI Vulnerability Discovery vs Security FUD</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 에이전트가 하루에도 수십 건씩 기괴한 보안 취약점을 찾아내기 시작하자, 일부 보안 연구자와 기업들이 실질적 악용 가능성이 희박한 버그까지도 화려한 로고와 묵시록적 보도자료로 부풀리는 현상이 만연했습니다. Assetnote 공동창립자 <code>shubs</code>는 이런 절제 없는 공포·불확실성·의심(FUD) 조장이 보안 담당자들의 경보 피로(Alert Fatigue)를 유발한다고 지적해 325점·250댓글을 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[보안 FUD 부작용]</strong> AI 대량 버그 발굴 &rarr; 과장된 마케팅·미디어 과열 &rarr; 보안팀 경보 피로 &rarr; 실제 치명적 위협 대응 지연
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 자동화 시대의 보안 공개(Disclosure) 윤리는 '발견 건수 자랑'이 아니라 '실제 위협도와 패치 우선순위를 냉정히 가려내는 절제'에 있음을 일깨웠습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50723511" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (250댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: ATProto's private data protocol (Spaces) -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 402점 (160댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 27.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.54 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;공개 광장을 넘어 가족·그룹·비공개 커뮤니티까지 품는다&quot; — AT Protocol <code>Spaces</code> 퍼블릭 베타</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">atproto.com — 24시간 만에 1,300개+ PDS 호스트가 지원을 켠, AT 프로토콜 출범 이래 최대 규모의 비공개 그룹 데이터 프로토콜</span>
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
            <h3 class="minor-detail-headline">Bluesky를 넘어 개인 북마크·비공개 그룹 채팅·폐쇄 커뮤니티 앱을 상호운용 PDS 위에 구축하는 차세대 소셜 스펙</h3>
            <div class="minor-detail-subheadline">AT Protocol · TypeScript &amp; Go SDKs · 1,300+ PDS Hosts Enabled</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  지금까지 AT Protocol은 Bluesky처럼 전 세계에 공개되는 피드 중심 구조였습니다. 이번에 퍼블릭 베타로 전환된 <strong><code>atproto spaces</code></strong>는 개인 PDS(Personal Data Server) 저장 구조와 렉시콘(Lexicon) 상호운용성은 그대로 유지하면서, <strong>허가된 특정 개인·가족·커뮤니티 그룹만 접근 가능한 경계(Boundary)</strong>를 정의합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[ATProto 확장]</strong> Global Public Feed &rarr; Personal PDS + Access-Controlled Space &rarr; TS/Go SDK &amp; Jetstream Sync
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  출시 24시간 만에 Bluesky·Eurosky·Self Hosted Social 등 1,300개 이상의 PDS 호스트가 지원을 활성화했고 TypeScript·Go 공식 SDK와 Jetstream 유틸리티가 함께 풀려, 빅테크 메신저·커뮤니티 앱 독점에 맞설 개방형 대안으로 402점을 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://atproto.com/blog/the-spaces-public-beta-is-now-live" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 공식 발표 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50719485" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (160댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
