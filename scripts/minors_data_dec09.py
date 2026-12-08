# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-09 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 8일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: browser-use/ui-harness -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 32개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.44 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;로그인된 Chrome부터 macOS 네이티브 앱·Apple Passwords 패스키 승인까지 MCP로 쥐어주다&quot; : ui-harness</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">browser-use/ui-harness — browser-harness를 Go로 전면 재작성해 Claude Code·Codex·Cursor에 맥 전체 제어권을 연결하는 MCP 하네스 (MIT)</span>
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
            <h3 class="minor-detail-headline">CDP 기반 Chrome 원격 디버깅과 macOS Accessibility Tree를 결합한 차세대 데스크톱·브라우저 MCP</h3>
            <div class="minor-detail-subheadline">MIT License · Go + macOS Mac Tools · Chrome CDP · Accessibility Tree · Passkey Confirmation</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  에이전트가 웹 브라우저 안에서 일하다가 OS 네이티브 인증 창이나 Apple Passwords·패스키 승인 시트 앞에서 멈춰 서는 문제가 잦았습니다. 5시간 전 <code>browser-use</code> 팀이 공개한 <strong><code>browser-use/ui-harness</code></strong>는 기존 <code>browser-harness</code>를 Go로 다시 쓰고 MCP(<code>ui-harness mcp</code>)로 노출해 어떤 CLI 코딩 에이전트에서든 Mac 전체와 로그인된 Chrome을 동시에 제어하게 만듭니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[통합 제어 경로]</strong> MCP 클라이언트(Claude Code·Codex CLI·Cursor) &rarr; <code>ui-harness</code> Go 서버 &rarr; Chrome CDP(<code>#remote-debugging</code>) + macOS Accessibility &amp; 패스키 시트
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  데스크톱 앱 전용으로 제한되던 Computer-Use 경험을 CLI 기반 에이전트에도 동일하게 열어주며, 브라우저와 네이티브 앱 간 경계 없이 이어지는 실전 자동화를 가능케 합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/browser-use/ui-harness" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: LF3551/awesome-agent-identity -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 35개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.90 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;이 AI 에이전트는 누구이며, 누구의 위임으로 어디까지 접근할 수 있는가?&quot; : Awesome Agent Identity</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">LF3551/awesome-agent-identity — AI 에이전트·비인간 신원(NHI)·IETF 표준 초안·클라우드 워크로드 인증 생태계 총정리 및 <code>entries.json</code> (MIT)</span>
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
            <h3 class="minor-detail-headline">IETF 진행 중 표준 추적기와 오픈소스 활동 지표를 함께 제공하는 비인간 신원(Non-Human Identity) 지도</h3>
            <div class="minor-detail-subheadline">MIT License · Live IETF Draft Tracker · OAuth / Workload Identity · Machine-Readable entries.json</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  메일을 읽고 DB를 쿼리하며 PR까지 여는 자율 에이전트가 늘어나면서, 정적 API 키 대신 단기 수명 자격증명·최소 권한 위임·책임자 추적(Accountability)·즉시 차단(Kill Switch) 체계가 핵심 보안 과제로 떠올랐습니다. 7.1시간 전 공개된 <strong><code>LF3551/awesome-agent-identity</code></strong>는 관련 표준·오픈소스·클라우드 정책을 한눈에 검색하고 GitHub 활성도 순으로 정렬할 수 있는 카탈로그를 내놓았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[에이전트 신원 스택]</strong> IETF 위임·토큰 표준 초안 &rarr; 클라우드 워크로드 인증 &amp; 시크릿 관리 &rarr; <strong>에이전트별 최소 권한·행위 감사·즉시 폐기</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  매주 자동 링크 검증이 돌며 전체 목록을 <code>entries.json</code> API 형태로도 내려받을 수 있어, 보안 아키텍트와 플랫폼 팀이 차세대 에이전트 IAM 스택을 설계할 때 즉시 참조할 레퍼런스로 각광받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://lf3551.github.io/awesome-agent-identity/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 인터랙티브 표준 트래커
              </a>
              <a href="https://github.com/LF3551/awesome-agent-identity" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: djgene01/ChipTuneStudio -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 9개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.27 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;NES·게임보이·SNES 14종 레트로 사운드 칩을 MCP로 열어 Claude가 칩튠을 작곡·믹싱하다&quot; : ChipTune Studio</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">djgene01/ChipTuneStudio — .NET 10 기반 14종 에뮬레이션 사운드 칩 + 폴리포닉 신스 + Python 스크립팅 &amp; 내장 MCP 서버 (MIT)</span>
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
            <h3 class="minor-detail-headline">에뮬레이터급 칩셋 오디오 엔진에 MCP와 Python 3.13 스크립팅을 결합한 AI 작곡 워크스테이션</h3>
            <div class="minor-detail-subheadline">MIT License · C# / .NET 10 · 14 Retro Sound Chips (2A03, SID, OPL3...) · Built-in MCP Server</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI에게 MIDI 노트를 짜달라고 해도 실제 레트로 게임기의 하드웨어 레지스터 질감을 살리기는 어렵습니다. 7.1시간 전 공개된 <strong><code>djgene01/ChipTuneStudio</code></strong>는 Ricoh 2A03(NES), Konami VRC6, Game Boy, C64 SID, Genesis FM, SNES, Amiga, AdLib/OPL3, X68000 등 14종 사운드 칩 에뮬레이션과 폴리포닉 신스를 내장하고, MCP 서버와 Python 스크립팅 인터페이스를 함께 제공합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[AI 칩튠 스튜디오 루프]</strong> Claude (MCP / Python 3.13 스크립트) &rarr; 노트·엔벨로프·채널 입력 &rarr; 14종 칩 에뮬레이터 실시간 재생 &amp; 믹스 측정 &rarr; <strong>WAV/MP3 렌더링</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  43MB 규모의 꽉 찬 실구현 저장소로, <code>chiptune-cli</code>를 통한 헤드리스 렌더링과 실시간 피아노 롤 UI를 모두 지원해 인디 게임 개발자와 오디오 해커들의 즉각적인 관심을 끌고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/djgene01/ChipTuneStudio" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: erkamyaman/sleepytoken -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 148개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 12.63 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;새벽 3시에 버려지는 구독 AI 토큰 40%, 자는 동안 사이드 프로젝트로 바꿔 놓다&quot; : sleepytoken</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">erkamyaman/sleepytoken — 사용자의 메모와 과거 에이전트 세션을 읽어 Codex·Claude가 밤사이 자동으로 아이디어를 구현하는 Rust 데몬 (MIT)</span>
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
            <h3 class="minor-detail-headline">리셋 직전 남은 AI 할당량을 자동 소진하며 스펙 정제·구현·핸드오프까지 수행하는 야간 에이전트 오케스트레이터</h3>
            <div class="minor-detail-subheadline">MIT License · Rust (crates.io / npm) · macOS / Linux / Windows · Multi-Agent Limit Handoff</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Claude Code나 Codex 같은 정액제 AI 구독을 쓰다 보면 주간·일일 토큰 할당량이 초기화되기 직전까지 30~40%가 그대로 증발하곤 합니다. 11.6시간 전 공개되어 148스타를 모은 Rust 프로젝트 <strong><code>erkamyaman/sleepytoken</code></strong>은 "당신은 자고, 에이전트는 일한다"는 콘셉트로 사용자의 노트와 미완성 아이디어를 골라 야간에 자동 구현합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[야간 토큰 연소 루프]</strong> 노트·과거 세션에서 아이디어 추출 &rarr; 3개 에이전트가 스펙 다듬기 &rarr; Codex 구현 중 한도 도달 시 상태 저장 후 <strong>타 에이전트로 자동 바통 터치</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  한 에이전트가 레이트 리밋에 걸리면 작업 상태를 보존한 채 다른 에이전트에게 넘기는 핸드오프와 안전 가드레일을 네이티브 바이너리(<code>crates.io</code>·<code>npm</code>)로 배포해 개발자 커뮤니티에서 폭발적인 공감을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/erkamyaman/sleepytoken" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: weightspacelabs/theta -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 121개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.24 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;텍스트나 이미지가 아니라 '신경망 가중치 자체'를 학습하는 파운데이션 모델&quot; : Theta</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">weightspacelabs/theta — 모델 가중치를 미분 가능한 잠재 공간으로 인코딩·디코딩해 작동하는 네트워크로 복원하는 조건부 VAE (MIT)</span>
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
            <h3 class="minor-detail-headline">200M·1B·3B 파라미터 체크포인트를 Hugging Face에 공개한 가중치 공간(Weight Space) 생성 모델</h3>
            <div class="minor-detail-subheadline">MIT License · PyPI (wsl-theta) · Conditional VAE · 200M / 1B / 3B Checkpoints on Hugging Face</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  지금까지의 딥러닝 모델이 텍스트·이미지·코드를 학습했다면, Weight Space Labs가 10.8시간 전 공개한 <strong><code>weightspacelabs/theta</code></strong>는 수많은 훈련된 신경망의 <strong>파라미터 가중치(Weights) 자체를 데이터셋으로 학습</strong>합니다. 최대 3B 파라미터 규모의 조건부 VAE 트랜스포머가 Hugging Face에 동시 공개되며 121스타를 단숨에 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[가중치 잠재 공간 파이프라인]</strong> 학습된 신경망 가중치 입력 &rarr; Theta 조건부 VAE 인코더(잠재 벡터 압축) &rarr; 잠재 공간 보간·편집 &rarr; <strong>실행 가능한 새 신경망 디코딩</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  경사하강법을 수천 스텝 돌리는 대신 미분 가능한 잠재 공간에서 모델 자체를 생성·합성·탐색하는 메타-학습의 새 지평을 열며 <code>pip install wsl-theta</code>로 바로 실험할 수 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://weightspacelabs.ai/theta/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 연구 블로그 &amp; 아키텍처
              </a>
              <a href="https://github.com/weightspacelabs/theta" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: LeZed97/OpenG3 -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 28개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.19 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;100% 복원 가능한 DJI Goggles 3 부트 영속 커스텀 테마·OSD·OBS 스튜디오 모딩 플랫폼&quot; : OpenG3</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">LeZed97/OpenG3 — DJI 순정 펌웨어 재배포 없이 Rust와 C로 구현한 FPV 고글 온디바이스 모드 &amp; 데스크톱 스위트 (AGPL-3.0)</span>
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
            <h3 class="minor-detail-headline">펌웨어 01.00.1600 환경에서 재부팅 후에도 유지되는 커스텀 오버레이와 1클릭 원복 안전성 구현</h3>
            <div class="minor-detail-subheadline">AGPL-3.0 License · Rust + C · DJI Goggles 3 (fw 01.00.1600) · 100% Reversible · Zero Proprietary Firmware</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  폐쇄형 FPV 드론 고글 생태계에서 사용자들은 기기 내부 테마, 커스텀 OSD, 스트리밍용 OBS 연동을 원해도 제조사 펌웨어 벽에 막혀 있었습니다. 12.8시간 전 공개된 <strong><code>LeZed97/OpenG3</code></strong>는 DJI 펌웨어 바이너리를 전혀 포함하지 않으면서도 Goggles 3에서 재부팅 후에도 유지되는 온디바이스 모드와 데스크톱 관리 툴을 제공합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[안전 모딩 구조]</strong> Windows 데스크톱 스위트 &rarr; 고글 3(<code>fw 01.00.1600</code>) 런타임 테마·OSD·오버레이 주입 &rarr; OBS 스트리밍 연동 &amp; <strong>100% 무손실 원복</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  법적·저작권 리스크를 피하는 클린 모딩 배포 방식과 하드웨어 브릭 위험을 없앤 가역적 설계로 FPV 하드웨어 해킹 커뮤니티의 주목을 받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/LeZed97/OpenG3" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: DominikScholz/walzer -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 426개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.79 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;오디오계의 Three.js: JS 몇 줄로 쓴 곡을 350KB Rust/WASM 스튜디오 엔진으로 즉시 연주하다&quot; : Walzer</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">DominikScholz/walzer — 촌스러운 MIDI 신스 대신 샘플 악기·리버브·사이드체인 믹싱을 초경량 텍스트 곡 파일로 구동하는 AI-First 음악 엔진 (MIT)</span>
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
            <h3 class="minor-detail-headline">대용량 MP3·WAV 없이 AI 에이전트가 작성한 코드 몇 줄로 앱 안에 스튜디오급 배경음악을 심는 엔진</h3>
            <div class="minor-detail-subheadline">MIT License · TypeScript Live Editor + ~350 KB Gzipped Rust/WASM · C Library / Rust Crate</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  웹 게임이나 앱에 음악을 넣으려면 수십 MB의 오디오 파일을 번들링하거나 맥빠진 General MIDI 신스에 만족해야 했습니다. 23.9시간 전 공개되어 하루 만에 426스타를 휩쓴 <strong><code>DominikScholz/walzer</code></strong>는 짧은 JavaScript DSL 텍스트만으로 곡을 서술하고, 약 350KB(gzip) 크기의 Rust/WASM(또는 네이티브 Rust/C) 렌더러가 샘플 악기와 필터·사이드체인을 실시간 합성합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[경량 코드-오디오 파이프라인]</strong> 인간/AI 에이전트 JS DSL 작성 &rarr; 브라우저 라이브 에디터 즉시 청음 &rarr; <strong>350KB Rust/WASM 런타임</strong>에서 샘플 악기·이펙트 실시간 렌더링
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  LLM이 코드를 통해 음악을 직접 작곡·수정하기 좋도록 'AI-first' 문법으로 설계되어, 1인 인디 게임·웹 데모·에이전트 창작 도구 생태계의 새로운 표준 후보로 떠올랐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://dominikscholz.github.io/walzer/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 브라우저 라이브 에디터
              </a>
              <a href="https://github.com/DominikScholz/walzer" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: computer-agent-labs/dew -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 119개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.60 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;인간과 에이전트가 나란히 한 탭을 쓰고, 내가 마우스를 잡으면 에이전트가 비켜서는 맥 브라우저&quot; : Dew</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">computer-agent-labs/dew — Swift 네이티브 워크스페이스·나란히 보기·사이트별 1회 승인 및 실시간 에이전트 포인터 제어 지원 (MPL-2.0)</span>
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
            <h3 class="minor-detail-headline">에이전트 제어권(<code>dew</code> CLI)과 인간의 직접 개입(Hand-back)을 충돌 없이 엮은 네이티브 macOS 브라우저</h3>
            <div class="minor-detail-subheadline">MPL-2.0 License · Swift Native macOS · Side-by-Side Split · Per-Site Permission &amp; Stop Panel</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  에이전트가 별도 브라우저에서 혼자 일하면 로그인이 풀려 있고, 내 브라우저를 통째로 넘기면 지금 어디를 클릭하는지 불안합니다. 25.9시간 전 공개된 Swift 기반 브라우저 <strong><code>computer-agent-labs/dew</code></strong>는 프로젝트별 워크스페이스와 좌우 분할 뷰를 제공하며, 'Let agents control Dew'를 켜면 Claude Code·Codex·Cursor가 <code>dew</code> CLI로 실제 탭·콘솔·네트워크를 다룹니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[협업 제어 모델]</strong> 사이트별 최초 1회 승인 &rarr; 전용 에이전트 포인터·마커 표시 &rarr; <strong>사용자 직접 조작 시 에이전트 즉시 대기</strong> + 메뉴바 Stop 버튼 1클릭 중단
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 에이전트가 브라우저를 '탈취'하는 대신 인간과 차례를 양보하며 협업하는 UX 모델을 네이티브 macOS 앱으로 구현해 큰 호응을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://dewbrowser.com" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 공식 홈페이지
              </a>
              <a href="https://github.com/computer-agent-labs/dew" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: htsecurity/movil-abuelos -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 119개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.51 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;할아버지·할머니가 절대 실수로 망가뜨릴 수 없는 초거대 버튼 폰 + 가족 원격 케어 앱&quot; : AbueloOS</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">htsecurity/movil-abuelos — 일반 안드로이드폰을 가족 얼굴 단축 버튼 UI로 바꾸고 자녀의 iOS·Android에서 원격 관리 (MIT)</span>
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
            <h3 class="minor-detail-headline">고령층의 스마트폰 설정 오조작 공포를 없애는 잠금 런처와 크로스플랫폼 가족 원격 설정 스위트</h3>
            <div class="minor-detail-subheadline">MIT License · Java (Android 9+) · iOS 17 / Android 8+ Family Companion · Remote Config</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  조부모님께 스마트폰을 쥐여드리면 작은 아이콘을 잘못 눌러 설정이 꼬이거나 광고 앱이 깔려 전화조차 못 받는 일이 반복됩니다. 26.4시간 전 공개된 <strong><code>htsecurity/movil-abuelos</code>(AbueloOS)</strong>는 일반 Android 9+ 기기를 상단 가족 얼굴 사진 버튼과 초대형 그림 버튼만 있는 단순 인터페이스로 탈바꿈시켜 119스타를 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[듀얼 디바이스 케어]</strong> 어르신용 Android(잠금 UI·대형 가족 사진 통화) &harr; 자녀용 <code>AbueloOS Familia</code>(iOS/Android)에서 <strong>상태 확인 및 설정 원격 수정</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  고가의 전용 효도폰을 사지 않고도 집에 남는 안드로이드폰을 100% 오픈소스(MIT)로 안전하고 따뜻한 가족 전용 단말기로 재탄생시키는 실용적 휴먼 테크 사례로 찬사를 받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/htsecurity/movil-abuelos" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 1: Nano Banana 3 -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 721점 (364댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 126.52 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;1클릭 투명 배경·실시간 독립 레이어 분리·멀티턴 일관성&quot; : 구글 차세대 이미지 모델 <code>Nano Banana 3</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Google Blog / HN — 정밀 타이포그래피·대화형 부분 편집·1K 장당 $0.034 API 단가 및 SynthID 워터마크 탑재 (<code>nano-banana-3-api</code> 파생 생태계 통합)</span>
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
            <h3 class="minor-detail-headline">단순 한 장 생성을 넘어 평면 이미지를 실시간 이동·회전 가능한 레이어로 쪼개는 크리에이티브 엔진</h3>
            <div class="minor-detail-subheadline">Google Gemini Models · Multi-Turn Consistency · Layer Splitting &amp; Alpha Transparency · $0.034/1K API</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  구글이 정밀 창작 제어를 앞세운 차세대 이미지 생성·편집 모델 <strong>Nano Banana 3</strong>를 공식 발표하며 HN(721점·126.52점/h)을 단숨에 장악했습니다. 평면 이미지를 1클릭으로 투명 배경 피사체와 독립 레이어로 분리해 크기·위치·회전을 실시간 조율한 뒤 다시 자연스럽게 합성해 주는 워크플로우가 핵심이며, 공개 직후 GitHub에서도 클라이언트 래퍼(<code>bunnymarcus/nano-banana-3-api</code> 등)들이 동반 급증했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[크리에이티브 제어 스택]</strong> 멀티턴 대화형 일관 편집 &rarr; 1클릭 알파 투명화 및 <strong>독립 레이어 분해</strong> &rarr; Google Pics·Docs·Slides 및 Gemini API(<strong>$0.034/1K</strong>·SynthID) 배포
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  프롬프트를 조금만 고쳐도 전체 구도가 무너지던 기존 확산 모델의 고질병을 멀티턴 일관성과 레이어 분해로 정면 돌파하며, 포토샵·캔바·피그마 워크플로우의 자동화 경계를 크게 넓혔습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Google 공식 발표 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50810966" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (364댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 2: EU Chat Control -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 516점 (237댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 89.44 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;유럽연합이 '뒷문'으로 클라이언트 측 전수 검열(Chat Control)을 다시 밀어 넣고 있다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Thomas Fazi / HN — 수차례 부결됐던 EU 종단간 암호화 우회·단말기 스캐닝 법안의 우회 재추진 폭로와 프라이버시 공방 (516점·237댓글)</span>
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
            <h3 class="minor-detail-headline">암호화 자체를 깨는 대신 단말기 화면·메시지 전송 직전을 스캔하려는 입법 우회 시도에 보안 커뮤니티 격앙</h3>
            <div class="minor-detail-subheadline">EU Policy / Privacy · End-to-End Encryption · Client-Side Scanning Debate · 516 Points / 237 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  그동안 시민사회와 보안 전문가들의 반대로 번번이 제동이 걸렸던 EU의 대규모 메신저 감시 법안(일명 Chat Control)이 다른 규제 조항과 비공개 협상 절차를 타고 우회 복귀하려 한다는 폭로 글이 HN에서 시간당 89.44점 속도로 치솟았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[기술적 쟁점]</strong> 종단간 암호화(E2EE) 유지 주장 &harr; 전송 직전 단말기 내 <strong>클라이언트 측 스캐닝(CSS) 의무화</strong> &rarr; 사실상 모든 스마트폰에 상시 감시 백도어 설치 논란
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  Signal·WhatsApp·오픈소스 암호화 메신저의 근간을 뒤흔드는 규제 움직임인 만큼, 개발자 커뮤니티에서는 오픈소스 클라이언트 무결성과 로컬 AI·암호화 기술의 방어권을 둘러싼 거센 토론이 이어지고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.thomasfazi.com/p/the-eu-is-sneaking-mass-surveillance" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> 원문 리포트 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50810882" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (237댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 3: HashiCorp HCSEC-2026-64 -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 735점 (322댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 74.93 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;HashiCorp CI 봇 계정 탈취로 Vault·Consul·Terraform 프로바이더 12개 저장소 시크릿 유출 (HCSEC-2026-64)&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">HashiCorp Discuss / HN — <code>hc-github-team-secure-vault-core</code>·<code>hibot-web</code> 봇 악용 악성 GitHub Actions 푸시로 릴리즈 서명키·Signore 토큰 탈취 정황 및 전 릴리즈 동결</span>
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
            <h3 class="minor-detail-headline">전 세계 클라우드 인프라의 심장부인 Terraform·Vault·Packer CI 파이프라인을 겨냥한 대형 공급망 보안 권고</h3>
            <div class="minor-detail-subheadline">HCSEC-2026-64 · GitHub Actions Secret Exfiltration · Vault / Consul / Terraform Providers · Release Freeze</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  보안 기업 HashiCorp가 12월 5일 탐지된 CI 시스템 무단 접근 사건에 대해 공식 보안 권고 <strong><code>HCSEC-2026-64</code></strong>를 발령하며 HN 735점·322댓글이 폭발했습니다. 공격자는 <code>hc-github-team-secure-vault-core</code>와 <code>hibot-web</code> 봇 계정을 이용해 Vault·Consul·Packer·AWS/GCP/Azure/HCP Terraform 프로바이더 등 약 12개 핵심 저장소에 시크릿 탈취용 GitHub Actions 워크플로우를 밀어 넣은 것으로 분석됐습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[공급망 침해 및 대응]</strong> CI 봇 계정 탈취 &rarr; 악성 Actions로 서명키·<code>Signore</code>·Artifactory 토큰 유출 &rarr; <strong>신규 릴리즈 전면 동결·전 자격증명 순환(Rotation)</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HashiCorp는 현재까지 공식 배포된 커뮤니티·엔터프라이즈 릴리즈 바이너리의 변조 증거는 없다고 밝혔으나, 서명키 노출 가능성에 따라 보안 업계는 신규 키 순환이 검증될 때까지 Terraform·Vault 자동 업그레이드를 일시 중지하고 기존 버전을 고정(Pin)할 것을 권고하고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="shield-alert"></i> HashiCorp 공식 보안 권고
              </a>
              <a href="https://news.ycombinator.com/item?id=50807594" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (322댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 4: Local LLM development is here? -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 184점 (216댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 16.67 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;로컬 LLM 개발의 시대가 진짜로 도래했는가?&quot; — 클라우드 보조금 버블과 오픈 가중치 코딩의 손익분기점</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Klabbet / HN — 소스코드 유출 리스크, API 구독 요금 인상 압박, 소비자 GPU·통합 메모리 맥에서 로컬 코딩 모델이 넘어야 할 마지막 문턱 (184점·216댓글)</span>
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
            <h3 class="minor-detail-headline">대형 클라우드 API의 가격 정상화 공포 속에서 개발자들이 로컬 Qwen·오픈 가중치 모델로 돌아가는 현실적 계산</h3>
            <div class="minor-detail-subheadline">Local LLM Engineering · API Economics vs Consumer Hardware · 184 Points / 216 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  최근 Claude와 OpenAI의 API 비용 구조와 기업 코드 외부 전송 규제에 지친 개발자들 사이에서 "이제 내 노트북이나 워크스테이션만으로 실전 코딩 에이전트를 돌릴 수 있는가?"를 따져본 Klabbet의 에세이가 216개의 치열한 댓글을 불러모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[클라우드 vs 로컬 분기점]</strong> VC 보조금 기반 API 종량제 불안 &amp; 코드 보안 우려 &harr; MoE 오프로드·양자화 모델의 <strong>실용 품질 임계점 돌파</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  댓글에서는 32B~35B급 MoE 로컬 모델이 리팩터링·단위 테스트 작성의 80%를 비용 0원으로 대체할 수 있다는 실전 후기와, 복잡한 아키텍처 추론에서는 여전히 프론티어 모델과의 하이브리드 라우팅이 유효하다는 현실적 조언이 팽팽히 맞섰습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="file-text"></i> 원문 에세이 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50806994" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (216댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 5: Gaussian Splat of a Blue Morpho Didius -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 154점 (24댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 15.45 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;웹브라우저에서 회전시키는 순간 날개의 푸른 구조색이 살아 움직인다&quot; : 몰포 나비 3D 가우시안 스플랫</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Show HN / SuperSplat — 각도에 따라 빛의 반사가 달라지는 Blue Morpho Didius 나비 표본을 브라우저 3D Gaussian Splatting으로 실시간 재현</span>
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
            <h3 class="minor-detail-headline">폴리곤 메시가 흉내 내지 못하던 비등방성 반사와 미세 인편의 광학 변화를 실시간 WebGL로 포착하다</h3>
            <div class="minor-detail-subheadline">Show HN · 3D Gaussian Splatting · View-Dependent Spherical Harmonics · Interactive WebGL Demo</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  남미 열대우림의 블루 몰포 나비(<em>Morpho didius</em>)는 색소가 아니라 날개 비늘의 미세 나노 구조가 빛을 간섭해 보는 각도마다 영롱한 청색과 금속성 광택이 바뀝니다. Show HN에 올라온 이 SuperSplat 데모는 그 까다로운 시점 의존적(View-dependent) 광학 특성을 3D 가우시안 스플래팅으로 완벽하게 포착해 154점을 받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[광학 스캔 재구성]</strong> 다각도 매크로 촬영 &rarr; 3D 가우시안 + 구면 조화 함수(Spherical Harmonics) 학습 &rarr; <strong>브라우저 60fps 실시간 시점 반사 렌더링</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  전통적인 텍스처 매핑 3D 스캔으로는 뭉개지기 쉬웠던 곤충 날개·보석·유리 같은 미세 구조색 표본을 별도 앱 설치 없이 웹 URL 한 줄로 공유할 수 있음을 보여준 인상적인 데모입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://superspl.at/scene/5a0f9818" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 인터랙티브 3D 스플랫 체험
              </a>
              <a href="https://news.ycombinator.com/item?id=50807506" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (24댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 6: Jeveration -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 153점 (25댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 14.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 10.30 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;디퓨전 반복 노이즈 제거 없이 단 1번의 순전파(78ms)로 512px 이미지를 생성하다&quot; : Jeveration</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">NUS / HN — 동결된 비전-언어 모델(VLM)을 System One 단일 병렬 결정 모델로 전환해 Janus-Pro-7B 대비 122배 빠른 이미지 생성·편집 달성</span>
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
            <h3 class="minor-detail-headline">반복 디노이징과 자기회귀 토큰 생성을 건너뛰고 단일 체크포인트·단일 패스로 T2I·I2I·밀집 예측까지 통합</h3>
            <div class="minor-detail-subheadline">National University of Singapore · System One Single Forward Pass · 78 ms on H200 · 0.74 GenEval</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  지금까지 이미지 생성 AI는 수십 스텝의 확산(Diffusion)이나 수천 개 시각 토큰의 자기회귀(Autoregressive) 생성을 거쳐야 했습니다. 싱가포르국립대(NUS) 연구진이 공개한 <strong>Jeveration</strong>은 Jev 계열의 System One 병렬 의사결정 패러다임을 이미지 생성에 이식해, 동결된 VLM이 단 한 번의 순전파로 512px 이미지 전체를 <strong>단 하나의 결정(One decision)</strong>처럼 뽑아냅니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[단일 패스 비전 생성]</strong> 동결 VLM 프롬프트 인코딩 &rarr; 병렬 System One 단일 순전파(디코딩 포함 <strong>78ms on H200</strong>) &rarr; <strong>0.74 GenEval (Janus-Pro-7B 대비 122× 가속)</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  하나의 체크포인트로 Text-to-Image·Image-to-Image·Dense Prediction까지 동시에 수행하면서도 0.08초 미만의 지연 시간을 달성해 실시간 인터랙티브 캔버스와 게임 생성 파이프라인의 패러다임 전환을 예고했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://carol-lyh.github.io/Jeveration/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 프로젝트 페이지 &amp; 데모
              </a>
              <a href="https://news.ycombinator.com/item?id=50805459" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (25댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 7: Alpöge ABC & Vojta Proofs -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 718점 (678댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 30.95 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;ABC·보이타(Vojta) 등 정수론 최대 난제들의 증명을 주장한 알푀게(Alpöge), 수학계와 AI 검증 논쟁 폭발&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">X / HN — 하버드 출신 수학자 레벤트 알푀게의 AI 보조 난제 증명 발표가 불러온 678개 댓글 격론 (<code>Beyond the Theorem Economy</code> 연계)</span>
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
            <h3 class="minor-detail-headline">대수기하·정수론의 최고봉 난제들과 AI 증명 하네스 결합 주장, 그리고 "원고·형식화 검증 공개" 요구</h3>
            <div class="minor-detail-subheadline">Number Theory · ABC &amp; Vojta Conjectures · AI Proof Harness Debate · 718 Points / 678 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  정수론에서 수많은 미해결 추측을 함의하는 '최정점 난제'로 꼽히는 ABC 추측과 보이타(Vojta) 추측 등에 대해 레벤트 알푀게(Levent Alpöge)가 증명을 확보했다고 밝히면서 HN(718점·678댓글)이 발칵 뒤집혔습니다. 동시대에 올라온 에세이 <em>Beyond the Theorem Economy</em>와 맞물려, AI 시대의 수학 증명 신뢰성과 공개 검증 기준이 도마 위에 올랐습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[수학×AI 검증 쟁점]</strong> AI 증명 하네스로 "올바른 정의" 탐색 주장 &harr; 동료 평가·Lean 형식 검증(Formal Verification) 없는 선언에 대한 <strong>학계의 날 선 검증 요구</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  모치즈키의 ABC 논문 논란 이후 수학계는 "증명을 선언하는 것"보다 "제3자와 컴퓨터(Lean)가 검증 가능하게 소통하는 것"을 훨씬 중시하게 됐습니다. AI 기반 이론 탐색 도구가 강력해질수록 투명한 형식화 코드 공개의 중요성이 커지고 있음을 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://twitter.com/__alpoge__/status/2130080183470411888" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="external-link"></i> 원문 발표 스레드
              </a>
              <a href="https://news.ycombinator.com/item?id=50802204" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (678댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 8: Dead Microsoft URL on a $3 Shirt -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 516점 (104댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 27.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.71 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;구제 옷가게 3달러짜리 마이크로소프트 티셔츠 뒷면의 죽은 URL을 내가 직접 등록해 되살렸다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Show HN / defyallchallenges.com — 2007년 Visual Studio 캠페인 티셔츠에서 발견한 만료 도메인을 인수해 웹 아카이브로 부활시킨 유쾌한 보안·웹 로어</span>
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
            <h3 class="minor-detail-headline">대기업이 버린 레거시 캠페인 도메인 방치(Link Rot)의 유쾌한 역설과 보안적 교훈</h3>
            <div class="minor-detail-subheadline">Show HN · Domain Lifecycle · 2007 Visual Studio Campaign · Security Lesson on Abandoned Domains</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  2007년 마이크로소프트가 Visual Studio 홍보 캠페인과 세컨드 라이프 가상 섬 행사에 쓰며 컨퍼런스 티셔츠 뒷면에 박아 넣었던 도메인 <code>defyallchallenges.com</code>. 한 개발자가 중고 옷가게에서 그 티셔츠를 3달러에 사 와 호기심에 주소를 쳐보니 도메인이 만료된 상태였고, 즉시 자신이 등록해 유쾌한 인터랙티브 사이트로 부활시켜 516점을 받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[도메인 생애주기 역전]</strong> 2007년 MS 캠페인 티셔츠 배포 &rarr; 도메인 갱신 만료 방치 &rarr; <strong>2026년 3달러 중고 티셔츠 발견자가 소유권 확보 및 복원</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  "수조 달러 기업이 내 웹사이트 굿즈를 미리 제작해 주었다"는 위트와 함께, HN 댓글에서는 과거 공식 문서·패키지·굿즈에 박힌 만료 도메인을 제3자가 재등록할 때 발생하는 'Dangling Domain' 피싱·공급망 리스크도 흥미롭게 다뤄졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://defyallchallenges.com/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 부활한 사이트 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50799160" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (104댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 9: Cohere Transcribe 2 + cohere-metal cluster -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 434점 (121댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 16.11 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;14개 언어 지원 Apache-2.0 오픈 가중치 음성인식 SOTA&quot; : <code>Cohere Transcribe 2</code> &amp; M5 Pro 397배속 <code>cohere-metal</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Cohere / HN — 2B·450M Nano 모델 공개 직후, PyTorch·MLX 없이 순수 Swift/Metal 커널로 1.77% WER·16.1ms 초저지연을 찍은 파생 구현(★87)까지 동시 폭발</span>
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
            <h3 class="minor-detail-headline">한국어 포함 14개 언어 Clean/Verbatim 모드를 지원하는 Cohere 신형 ASR과 1,000줄 수제 Metal 커널 가속기 통합</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · 2B &amp; 450M Nano · 14 Languages (incl. Korean) · Cluster: BradleyFarquharson/cohere-metal (397x RTFx, 1.77% WER)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Cohere가 상업용 배포까지 자유로운 Apache-2.0 라이선스의 차세대 오픈 웨이트 음성인식(ASR) 모델 <strong><code>Cohere Transcribe 2</code>(2B)</strong>와 경량 에지용 <strong><code>Nano</code>(450M)</strong>를 발표해 HN 434점을 기록했습니다. 발표 하루도 안 돼 GitHub에서는 브래들리 파콰르손이 PyTorch·MLX 없이 약 1,000줄의 수제 Metal 셰이더만으로 M5 Pro에서 <strong>실시간의 397배속(클립당 중앙값 16.1ms, WER 1.77%)</strong>을 달성한 파생 프로젝트 <strong><code>BradleyFarquharson/cohere-metal</code></strong>(★87)까지 터지며 로컬 음성 AI 열풍을 증명했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[모델 &amp; 엣지 가속 생태계]</strong> Cohere Transcribe 2 (2B/450M · 14개 언어 · 단어 타임스탬프 · Clean/Verbatim 모드) &rarr; <strong><code>cohere-metal</code> 수제 커널(MPS 대비 5.9× 가속 · 397x RTFx)</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  한국어·영어·일본어 등 14개 언어를 지원하고 간투사("음", "어")를 자동 제거하는 Clean 모드와 원문 그대로 기록하는 Verbatim 모드를 동시에 갖춰, 클라우드 STT API 없이 노트북과 스마트폰에서 실시간 받아쓰기·회의록 파이프라인을 구축할 완벽한 오픈소스 기반이 마련됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://cohere.com/blog/transcribe-2" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Cohere 공식 발표
              </a>
              <a href="https://github.com/BradleyFarquharson/cohere-metal" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> cohere-metal 저장소
              </a>
              <a href="https://news.ycombinator.com/item?id=50799662" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (121댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
