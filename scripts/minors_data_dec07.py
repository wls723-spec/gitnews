# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-07 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 6일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: chingswy/unrender -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 34개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.59 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;사진 한 장을 넣으면 Blender Cycles 파이썬 코드로 3D 장면을 통째로 재건축하다&quot; : Unrender</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">chingswy/unrender — L0 카메라부터 L5 노출·노이즈까지 단계별 렌더링·시각 비교를 반복해 실사 3D 장면을 복원하는 에이전트 스킬 (MIT)</span>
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
            <h3 class="minor-detail-headline">블랙박스 3D 메쉬 생성 대신 수정·재조명이 가능한 순수 Blender Python 코드로 현실 장면을 역설계하는 스킬</h3>
            <div class="minor-detail-subheadline">MIT License · Python · Blender Cycles · L0~L5 Layered Reconstruction · Agent Skill</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  기존 이미지-투-3D 모델은 사물의 뒷면이 뭉개지거나 텍스처가 들러붙은 통짜 메쉬를 뱉어 실무 편집이 불가능했습니다. 9.5시간 전 공개된 <strong><code>chingswy/unrender</code></strong>는 메인 에이전트가 계획을 세우고 단계별 Codex 세션이 <strong>순수 Blender Python 코드</strong>를 고쳐 Cycles로 렌더링한 뒤 원본 사진과 대조해 반복 보정하는 역렌더링 스킬을 제시해 빠르게 34스타를 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[6단계 시각 검증 루프]</strong> L0 카메라·렌즈 추정 &rarr; L1 박스 배치 &rarr; L2 화이트 모델 지오메트리 &rarr; L3~L4 재질·태양광 &rarr; <strong>L5 카메라 톤·노이즈 &amp; 다각도 궤도 검증</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  사진의 원점 카메라 뷰뿐만 아니라 사진에 찍히지 않은 측면·후면 시점까지 렌더링해 깊이 오류와 누락된 뒷면을 스스로 찾아내며, 최종 산출물이 순수 Blender 스크립트여서 모든 사물을 마음대로 옮기고 재조명할 수 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/chingswy/unrender" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: raoufb3n/claude-code-wrapped -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 7개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.75 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;올 한 해 Claude Code로 태운 토큰과 최장 스트릭을 스포티파이 랩드 카드로 뽑다&quot; : Claude Code Wrapped</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">raoufb3n/claude-code-wrapped — 서버 업로드 없이 로컬 세션 로그를 집계해 1080×1920 스토리·피드 카드를 생성하는 CLI &amp; 플러그인 (MIT)</span>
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
            <h3 class="minor-detail-headline"><code>~/.claude/projects/**/*.jsonl</code>을 로컬 파싱해 4종 Spotify Wrapped 스타일 2026 연말 결산 이미지 생성</h3>
            <div class="minor-detail-subheadline">MIT License · JavaScript (Node.js 18+) · Local JSONL Analytics · Claude Code Plugin</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  연말 시즌을 맞아 개발자들 사이에서 "내가 올해 AI 코딩 에이전트에 토큰을 얼마나 태웠을까"를 공유하는 문화가 번지는 가운데, 외부 서버 전송 우려 없이 <code>npx @raoufb3n/claude-code-wrapped</code> 한 줄로 즉시 연말 리캡 카드를 렌더링하는 도구가 등장했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[완전 로컬 결산]</strong> <code>~/.claude/projects/**/*.jsonl</code> 스캔 &rarr; 토큰·연속일수·피크 시간·주력 모델 집계 &rarr; <strong><code>glow</code>·<code>glow-streak</code>·<code>model-twin</code>·<code>top-artist</code> 카드 출력</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  비밀 프로젝트명을 감추는 <code>--hide-projects</code> 옵션과 샘플 체험용 <code>--demo</code> 플래그, 그리고 Claude Code 내부에서 회고글까지 작성해 주는 슬래시 커맨드(<code>/tokens-wrapped:wrapped</code>)를 지원해 개발자 커뮤니티 바이럴 도구로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/raoufb3n/claude-code-wrapped" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: balzaNeli/Siphon -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 2개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 0.83 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;파일 끝자락 멈춤과 서명 URL 만료를 워크 스틸링으로 돌파하는 Rust 다운로드 매니저&quot; : Siphon</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">balzaNeli/Siphon — Rust 멀티 커넥션 전송 엔진과 Tauri 2·React 19 UI로 청크 가로채기·ETag 재개·만료 링크 교체를 구현 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">유휴 커넥션이 느린 꼬리 청크를 동적 분할 인수하고 ETag 검증·SHA-256 무결성 검사를 수행하는 데스크톱 다운로더</h3>
            <div class="minor-detail-subheadline">Apache-2.0 License · Rust · Tauri 2 · React 19 · Dynamic Work-Stealing · Windows &amp; Linux</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  수십 GB짜리 GGUF 모델 가중치나 ISO 이미지를 받을 때 99% 지점에서 한 커넥션만 느려져 전체가 멈추거나, S3 서명 URL이 만료되어 처음부터 다시 받아야 하는 고질적 문제를 해결하기 위해 Rust + Tauri 2 기반의 <strong><code>balzaNeli/Siphon</code></strong>이 공개되었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Rust 전송 엔진]</strong> 다중 HTTP 범위 요청 &rarr; 유휴 스레드가 느린 청크 <strong>Dynamic Work-Stealing</strong> &rarr; <code>ETag</code>/<code>If-Range</code> 검증 재개 &rarr; 만료 URL 교체 복구
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  이어받기 시 서버 파일이 변경되었으면 손상 파일로 이어 붙이는 대신 즉시 거부하며, 다운로드 완료 후 자동 SHA-256/MD5 체크섬 검증과 클립보드 URL 감지까지 제공해 IDM·aria2 대안을 찾는 Windows/Linux 사용자들에게 깔끔한 선택지를 제시합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/balzaNeli/Siphon" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: HKUDS/Game-Anything -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 592개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 17.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 33.72 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;배우고 싶은 모든 주제를 AI 에이전트가 인터랙티브 게임으로 변환한다&quot; : Game-Anything (AGX)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">HKUDS/Game-Anything — 홍콩대 데이터지능 연구실이 공개한 에이전트 네이티브 게이밍 학습 플랫폼 및 오픈 GameHub (MIT)</span>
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
            <h3 class="minor-detail-headline">단순 퀴즈나 슬라이드 대신 실제 플레이 가능한 미니게임과 AI 연습 모드를 자동 생성하는 오픈소스 에듀테크 엔진</h3>
            <div class="minor-detail-subheadline">MIT License · JavaScript / Python · Node.js 20.10+ · AGX (agx.cool) · GameHub PR Ecosystem</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  <code>LightRAG</code>·<code>nanobot</code> 등으로 유명한 홍콩대학교 데이터지능 연구실(HKUDS)이 "놀이 속에서 배운다(Play Games. Learn Anything)"를 기치로 <strong><code>Game-Anything</code></strong>을 MIT로 공개하자, 17시간 만에 무려 592스타(시간당 33.7개)가 몰리며 10~20시간 구간 압도적 1위에 올랐습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[AGX 학습 파이프라인]</strong> 학습 주제 입력 &rarr; 에이전트가 인터랙티브 게임 메커닉 생성 &rarr; 로컬 플레이 + AI 연습 코칭 &rarr; <strong>GameHub PR로 전 세계 공유</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  지루한 텍스트 요약을 억지로 읽는 대신 알고리즘·언어·과학 개념을 즉시 조작 가능한 웹 게임으로 빚어내고, 완성된 학습 게임을 GitHub PR만으로 공식 GameHub(agx.cool)에 기고·공유할 수 있는 개방형 생태계를 갖췄습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://agx.cool/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> AGX GameHub 사이트
              </a>
              <a href="https://github.com/HKUDS/Game-Anything" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: huami1314/WCLab -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 134개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 13.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 9.78 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;탈옥도 코드 인젝션도 없이 iPhone 위챗의 숨겨진 A/B 실험 기능을 직접 켜고 끄다&quot; : WCLab</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">huami1314/WCLab — 바이너리 재서명 없이 앱 그룹 로컬 실험 캐시(Key-Value)를 안전하게 수정·백업·잠금 처리하는 SwiftUI 앱 (GPL-3.0)</span>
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
            <h3 class="minor-detail-headline"><code>worse_query</code> 기반 App Group 컨테이너 접근으로 비탈옥 iOS 기기에서 점진적 배포(ABTest) 플래그를 제어하는 연구 도구</h3>
            <div class="minor-detail-subheadline">GPL-3.0 License · Swift / SwiftUI · iOS 26 / 27 · App Group Cache Lock · SideStore / AltStore Ready</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  대형 모바일 앱들은 리퀴드 글래스 UI나 신규 검색·앨범 기능을 서버측 A/B 플래그(Gray Release)로 소수 계정에게만 열어줍니다. 기존엔 이를 켜려고 앱 바이너리를 개조·재서명(Inject/Resign)해 계정 정지 위험을 감수해야 했으나, <strong><code>huami1314/WCLab</code></strong>은 순정 위챗 바이너리를 전혀 건드리지 않고 로컬 캐시만 제어해 하루 만에 134스타를 넘겼습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[비침투 플래그 제어]</strong> <code>worse_query</code> App Group 자가진단 &rarr; 수정 전 자동 백업(최대 15개) &rarr; 원격 <code>WCLabFeatures.json</code> 그룹 일괄 기록 &rarr; <strong>캐시 잠금(Lock)으로 서버 덮어쓰기 차단</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  하나의 기능이 여러 실험 키 조합으로 얽혀 있을 때도 원자적으로 일괄 기록·원복하며, 앱 구동 시 서버 동기화로 설정이 지워지지 않게 '기록 후 캐시 잠금'까지 구현해 모바일 A/B 테스트 캐시 구조 연구의 훌륭한 레퍼런스가 되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/huami1314/WCLab" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: d3xvn/pawn -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 103개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 8.50 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;트리 탐색도 수읽기도 없이 단 94만 파라미터 순전파 한 번으로 2100 엘로 체스를 두다&quot; : Pawn</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">d3xvn/pawn — 맥북 M4 Pro 한 대로 10시간 학습시켜 DeepMind 1만 체스 퍼즐의 74.6%를 푼 초소형 무탐색 트랜스포머 (MIT)</span>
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
            <h3 class="minor-detail-headline">DeepMind 9M 모델(85.5%)의 1/10 크기로 Lichess Stockfish 평가 DB를 증류해 단일 추론으로 2109 Elo를 달성한 실험</h3>
            <div class="minor-detail-subheadline">MIT License · Python · 0.94M Parameters · Searchless Chess Transformer · M4 Pro 10h Training</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  거대 GPU 클러스터 없이 개인 맥북 한 대(M4 Pro)에서 단 10시간 만에 학습시킨 <strong>0.94M(94만) 파라미터</strong> 체스 트랜스포머 <strong><code>d3xvn/pawn</code></strong>이 공개 12시간 만에 103스타를 돌파했습니다. 미래 수읽기(Lookahead)나 MCTS 트리 탐색을 전혀 쓰지 않고 보드 상태 입력에 대한 단 한 번의 Forward Pass만으로 수를 결정합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[초경량 직관 추론]</strong> Lichess Stockfish 평가 DB 학습(퍼즐 포지션 완전 배제) &rarr; 0.94M 모델 단일 Forward Pass &rarr; <strong>DeepMind 1만 퍼즐 74.6% 정답 &amp; Stockfish 19 600판 대전 ~2109 Elo</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  홀드아웃 국면에서 Stockfish 최선수와 53.9% 일치하고 800~1199 레이팅 퍼즐은 94.1%를 풀어내며, "수백만 개가 채 안 되는 초소형 신경망 안에 얼마나 깊은 전술적 패턴 직관을 압축할 수 있는가"를 재현 가능한 학습 로그와 함께 증명했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/d3xvn/pawn" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: atomsprout/vphone-windows -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 517개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 20.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 25.66 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;WSL도 리눅스 VM도 없이 x86-64 윈도우 창 하나에서 완전한 iOS 27 가상 아이폰을 띄우다&quot; : vphone-windows</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">atomsprout/vphone-windows — 네이티브 MSYS2/Clang QEMU-vphone과 metal2vulkan 파이프라인으로 호스트 GPU 렌더링 구현 (v0.3.1)</span>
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
            <h3 class="minor-detail-headline"><code>vphone-linux</code> 스택을 순수 Windows x64 네이티브로 이식해 P-코어 고정 JIT와 Vulkan GPU 가속을 연결한 초기 실증기</h3>
            <div class="minor-detail-subheadline">v0.3.1 Proof of Feasibility · PowerShell / C · qemu-vphone TCG JIT · reims-vgpu · metal2vulkan</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  윈도우 PC에서 iOS 앱을 부팅해 보려면 맥을 빌리거나 무거운 리눅스 VM을 이중으로 거쳐야 했습니다. <code>vphone-linux</code> 스택을 WSL조차 거치지 않는 100% 네이티브 Windows 포트로 이식해 홈 화면·설정·사파리까지 실제 창으로 띄워 보인 <strong><code>atomsprout/vphone-windows</code></strong>가 20시간 만에 517스타를 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Windows 네이티브 가상 iPhone]</strong> ARM64→x86-64 TCG JIT(P-core 자동 배치) + <code>apple-gfx</code> &rarr; <code>reims-vgpu</code> &rarr; <strong><code>metal2vulkan</code></strong> &rarr; 호스트 Windows Vulkan 드라이버
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  아직 속도가 느리고 사용자가 폰 이미지를 직접 준비해야 하는 <code>0.3.1</code> 단계이지만, 게스트 RAM 공유 섹션 처리와 Metal-to-Vulkan 브릿지의 Windows 호스트 메모리 뷰 이식에 성공하며 Apple 실리콘 밖에서의 iOS 가상화 연구 지평을 넓혔습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://atomsprout.com/vphone-windows/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> 공식 문서 사이트
              </a>
              <a href="https://github.com/atomsprout/vphone-windows" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: agnogad/ohmyrust -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 168개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.40 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;코딩 에이전트가 Rust를 짜며 ./target을 비대화하고 .unwrap()을 남발하지 못하게 막다&quot; : ohmyrust</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">agnogad/ohmyrust — 빌드 캐싱·엄격한 Clippy·불변 규율·7종 무의존 CLI 스크립트를 묶은 6대 에이전트용 Rust 스킬 킷 (MIT)</span>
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
            <h3 class="minor-detail-headline">충돌하는 <code>RUSTC_WRAPPER</code>와 무분별한 <code>.clone()</code> 남용을 결정론적 CLI 툴킷 5계층으로 제어하는 스킬</h3>
            <div class="minor-detail-subheadline">MIT License · JavaScript / Shell · Zero Dependencies · 7 CLI Scripts · 7 Reference Guides</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 에이전트에게 Rust 프로젝트를 맡기면 컴파일은 통과시키지만, 대여 검사기(Borrow Checker)를 피해 <code>.clone()</code>을 도배하고 프로덕션 코드에 <code>.unwrap()</code>을 심으며 <code>./target</code> 디스크를 수십 GB씩 불려놓곤 합니다. 이를 막기 위한 <strong><code>agnogad/ohmyrust</code></strong>가 26시간 만에 168스타를 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[5계층 Rust 규율]</strong> 프로젝트 스캐폴드 &rarr; 결정론적 <code>sccache</code> 캐싱 정리 &rarr; 엄격 Clippy·<code>unwrap</code> 금지 불변 검증 &rarr; <strong>7개 제로 의존 CLI로 6대 에이전트 지원</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 없이 사람이 단독 CLI 도구로만 써도 <code>./target</code> 비대화 방지와 빠른 반복 빌드에 유용하며, 에이전트에게는 7종의 레퍼런스 가이드를 통해 안전하고 관용적인 Rust 코드 작성 규율을 강제합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://agnogad.github.io/ohmyrust/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="book-open" class="minor-icon"></i> 공식 Live Docs
              </a>
              <a href="https://github.com/agnogad/ohmyrust" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: antonarhipov/frex -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 110개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 24.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.57 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;에이전트가 일하는 터미널 탭을 떠나지 않고 Cmd+Shift+E로 IntelliJ식 Git 트리와 디프를 열다&quot; : frex</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">antonarhipov/frex — Rex 터미널 내부에 브랜치 변경 트리·<code>+/-</code> 라인 수·디프 뷰어·즉석 편집 창을 여닫는 초경량 패널 (MIT)</span>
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
            <h3 class="minor-detail-headline">에이전트를 감시하기 위해 무거운 IDE를 켜는 대신, 볼 때만 살짝 열리는 터미널 네이티브 프로젝트 창</h3>
            <div class="minor-detail-subheadline">MIT License · Python · Rex Terminal Companion · Git-Colored Tree · Diff &amp; Inline Editor</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  개발자들의 작업 방식이 "직접 코딩"에서 "터미널 탭 여러 개에 코딩 에이전트를 띄워놓고 변경 내역 검수"로 이동하면서, 에이전트가 지금 어떤 파일을 건드렸는지 훑어보려 무거운 IDE까지 오가는 컨텍스트 스위칭이 부담으로 떠올랐습니다. 이를 해결한 <strong><code>antonarhipov/frex</code></strong>가 하루 만에 110스타를 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Rex 탭 내 즉석 검수]</strong> <code>Cmd+Shift+E</code> 패널 토글 &rarr; IntelliJ식 Git 색상 트리 + <code>b</code> 키로 브랜치 변경분만 필터링 &rarr; <strong>뷰어·디프·<code>e</code> 키 즉석 수정 후 패널 닫기</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  터미널을 IDE로 둔갑시키는 대신 "에이전트가 멈추지 않는 상태에서 내가 볼 때만 열리는 프로젝트 창"이라는 절제된 UX를 구현했으며, 거터 변경 표시, 마크다운 렌더링, 인라인 이미지 미리보기까지 지원해 에이전트 시대의 새로운 터미널 워크플로우를 제시합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/antonarhipov/frex" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Tencent HY-Math / Hy4 / HyProver -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 687점 (268댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 102.69 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;미해결 수학 문제 140개로 벤치맥싱을 걷어내고, 416개의 실패·추론 로그까지 통째로 공개하다&quot; — Tencent HY-Math</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">hy.tencent.ai/research/hymath — 오픈 가중치 Hy4(52문제 해결)·HyProver(총 65문제 해결) 및 Apache-2.0 검증 아카이브 공개 (687점)</span>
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
            <h3 class="minor-detail-headline">거짓 증명을 꾸며내지 않고 95.7%의 실패 지점을 정직하게 고백하는 수학 연구 조수 <code>Hy4</code> &amp; <code>HyProver</code></h3>
            <div class="minor-detail-subheadline">Tencent Hunyuan · HYM140 Benchmark · Hy4 + HyProver (Apache-2.0) · 416 Raw CoT Traces</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오픈 가중치 모델들이 오염된 수학 벤치마크 점수 올리기(Benchmaxxing)에 매몰되었다는 비판이 커지는 가운데, 텐센트 훈위안(Tencent Hunyuan) 팀이 <strong>데이터 오염이 원천 불가능한 140개의 실제 미해결 수학 난제(<code>HYM140</code>)</strong> 연구 리포트를 공개해 HN에서 687점·102.69/h의 폭발적 호응을 얻었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[오픈 수학 검증 체계]</strong> 140개 미해결 난제(HYM140) &rarr; <code>Hy4</code> 단독 52문제 해결(거짓 증명률 ~9.5%, 실패 시 95.7% 한계 인정) &rarr; <strong><code>HyProver</code> 결합 총 65문제 &amp; 416개 원본 CoT 추적 공개</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순히 "우리 모델이 맞혔다"고 주장하는 대신 가중치(Hugging Face)와 <code>HyProver</code> 코드(<code>Tencent-Hunyuan/Hyra-results</code>, Apache-2.0), 그리고 막다른 길과 실패 흔적이 담긴 416개 원본 추론 트레이스를 전부 감사 가능하게 열어 "프론티어 연구실 중 드문 정직함"이라는 찬사를 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://hy.tencent.ai/research/hymath?langVersion=en" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> Tencent HY-Math 리포트
              </a>
              <a href="https://news.ycombinator.com/item?id=50784883" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (268댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: LLM UI smells and how to avoid them -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 564점 (256댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 61.54 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;동기 없는 카메라 움직임처럼, AI가 뱉어내는 빛나는 보라색 구체와 의미 없는 펄스 점들을 도려내라&quot; — LLM UI Smells</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">gist.github.com/birep — AI 생성 인터페이스 특유의 '악취'를 영화 연출 이론(The Motivated Move)으로 해부하고 제거 규칙을 정리한 개발자 바이블 (564점)</span>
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
            <h3 class="minor-detail-headline">스크롤 패럴랙스·블러 글래스모피즘·그라데이션 테두리 등 AI 슬롭의 대표 증상과 인간 수준 UI를 위한 절제 원칙</h3>
            <div class="minor-detail-subheadline">GitHub Gist (327+ Stars) · The Motivated Move · Anti-AI-Slop UI Engineering Guide</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘 메인 기사 1위(<code>icm-architect</code>)와 4위(<code>ui-ux-pro-max-skill</code>)가 툴링으로 에이전트 UI 품질을 끌어올리는 사이, Hacker News에서는 <strong>"도대체 왜 LLM이 만든 화면은 한눈에 싸구려 티가 나는가"</strong>를 정면으로 해부한 Gist 문서 <strong><code>LLM UI Smells &amp; How to Avoid Them</code></strong>이 564점·256댓글을 모으며 격렬한 공감을 이끌어냈습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[The Motivated Move 원칙]</strong> "이 시각 효과가 상태 변화나 핵심 액션을 안내하는가?" &rarr; NO면 즉시 삭제 (<strong>보라색 글로우·불필요한 펄스 점·고정 모노스페이스 눈썹 라벨 퇴출</strong>)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  영화에서 인물 동선과 무관한 카메라 줌인이 감독의 자기도취이듯, 상태 전달 없이 "현대적 소프트웨어처럼 보이려고" 덧댄 모든 글래스모피즘과 애니메이션을 금지하는 이 가이드라인은 <code>AGENTS.md</code> 프롬프트에 그대로 복붙해 쓰는 프론트엔드 가드레일로 급속히 퍼지고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="file-text" class="minor-icon"></i> Gist 원문 전문
              </a>
              <a href="https://news.ycombinator.com/item?id=50783703" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (256댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: Cracking the cryptogram in a Zürich law firm's window -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 350점 (63댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.4시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 54.48 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;취리히 트램 정류장 앞 법률사무소 창문의 기괴한 기호를 구글 스트리트 뷰로 해독하다&quot; — Zürich Cryptogram</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">dogatekin.com/blog/zurich-cryptogram — 거리 창문에 새겨진 정체불명의 치환 암호를 단서 추론으로 풀어 원문과 작가를 밝혀낸 탐사기 (350점)</span>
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
            <h3 class="minor-detail-headline">구글 스트리트 뷰 사진 속 반복 패턴과 문장부호 단서만으로 도심 건축 암호문을 푼 엔지니어의 야생 해독기</h3>
            <div class="minor-detail-subheadline">Doga Tekin Blog · Real-World Cryptanalysis · Google Street View Forensics · Zürich Höschgasse</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 암호해독 공포 뉴스들이 쏟아지는 가운데, 한 엔지니어가 스위스 취리히 Höschgasse 트램 정류장 옆 건물 창문에 놓인 기묘한 기호들을 <strong>구글 스트리트 뷰</strong>로 포착해 단어 단위 군집, 빈도 반복, 문장부호 패턴을 분석하며 암호문을 직접 해독해 낸 블로그 글이 HN 350점을 받으며 훈훈한 호기심을 자극했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[오프라인 크립토그램 해독]</strong> 스트리트 뷰 고해상도 채증 &rarr; 단어 경계·반복 기호·구두점 추출 &rarr; 빈도·문맥 대입 추론 &rarr; <strong>원문 텍스트 및 설치 예술가 정체 규명</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  화려한 GPU 없이도 순수한 관찰력과 패턴 분석, 가설 검증이라는 고전적 엔지니어링 호기심이 일상 속 수수께끼를 어떻게 풀어내는지 보여주며 독자들의 폭발적인 호평을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.dogatekin.com/blog/zurich-cryptogram/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> Doga Tekin 해독기 전문
              </a>
              <a href="https://news.ycombinator.com/item?id=50785014" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (63댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: Local models are good enough now -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 463점 (391댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 45.30 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;클로드 구독을 끊은 뒤 Qwen3.8-27B와 Inkling 2 Mini로 넘어와 깨달은 로컬 모델의 임계점&quot; — Local Models Are Good Enough Now</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">potluria.com — 오픈 가중치 모델이 내 사적 벤치마크의 실전 과업 대부분을 통과하며 클라우드 종속을 끝낸 개발자 실전기 (463점)</span>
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
            <h3 class="minor-detail-headline">대중 벤치마크(Benchmaxxing)가 아닌 개인 실전 과업 기준으로 증명된 로컬 오픈 가중치 모델의 실용성</h3>
            <div class="minor-detail-subheadline">Alec Potluri · Qwen3.8-27B · Inkling 2 Mini · Local Inference Sovereignty · 391 HN Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘 5대 메인 기사의 <code>Unsloth Desktop</code> 흐름과 맞물려, 수개월 전 Claude 구독을 해지하고 <code>Qwen3.8-27B</code>, 최근에는 <code>Inkling 2 Mini</code>까지 자체 비공개 벤치마크로 검증하며 <strong>"이제 로컬 모델만으로 실무 대부분이 충분하다"</strong>고 선언한 에세이가 HN 463점·391댓글의 대토론을 촉발했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[클라우드 이탈 임계점]</strong> 상용 모델(Claude 등)의 비용·검열·컴퓨트 종속 &rarr; <code>Qwen3.8-27B</code>·<code>Inkling 2 Mini</code>·<code>Qwen4</code> 로컬 검증 &rarr; <strong>프라이버시·고정비 0원 개발 환경 안착</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  프론티어 폐쇄형 모델이 1%의 극한 추론에서 앞서더라도 일상적 코딩·요약·리팩터링의 90% 이상을 27B~35B급 로컬 MoE/밀집 모델이 완수하는 순간, 개발자의 컴퓨트 선택권은 빅테크 API에서 내 책상 위 하드웨어로 영구 이동한다는 점을 생생히 증언합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.potluria.com/blog/local-models-are-good-enough-now" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 블로그 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50783316" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (391댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: OpenSSH adds support for composite ML-DSA 87 / ECDSA p384 (+ ECC/NSA Cluster) -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 400점 (152댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 17.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 23.33 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;OpenSSH가 양자내성 합성 서명 <code>ssh-mldsa87-p384</code> 커밋을 전격 병합하다&quot; — OpenSSH Composite ML-DSA 87 / P-384 (NSA·ECDLP 클러스터)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">openssh-portable 커밋 fc6f265 — <code>draft-ietf-sshm-composite-sigs-01</code> 구현과 로이터 NSA AI 암호 제한 검토·<code>ecdlp.live</code> 타원곡선 카나리아 확산 통합 (400점)</span>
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
            <h3 class="minor-detail-headline">P-256 붕괴론과 NSA 규제 논의가 달아오르는 가운데 실제 코드베이스로 상륙한 하이브리드 포스트양자 SSH 서명</h3>
            <div class="minor-detail-subheadline">OpenSSH Portable Commit fc6f265 · ssh-mldsa87-p384-cert · Cluster: ecdlp.live / Reuters NSA AI Crypto / P-256 Sunset</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 기반 암호 해독 위기론이 2일 차로 접어들며 로이터의 <em>NSA AI 암호 연구 제한 검토(51점)</em>, 타원곡선 해독 실시간 카나리아 <em>ecdlp.live(186점)</em>, <em>P-256 종말론 분석(400점)</em>, <em>크롬 P-256 서명키 긴급 교체(60점)</em>가 잇따라 터지는 와중에, <strong>OpenSSH가 <code>ML-DSA 87</code>과 <code>ECDSA P-384</code>를 결합한 하이브리드 서명(<code>ssh-mldsa87-p384</code> 및 인증서 타입)을 업스트림에 실제 커밋(<code>fc6f265</code>)</strong>해 HN 400점을 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[이중 방어 하이브리드 서명]</strong> <code>ML-DSA 87</code>(격자 기반 양자·AI 내성) + <code>ECDSA P-384</code>(고전 타원곡선) 합성 &rarr; <strong>어느 한쪽이 뚫려도 서명 위조 불가 (IETF draft-01 준수)</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  아직 기본값으로 활성화되진 않았으나(<code>Not yet enabled by default</code>), 전 세계 서버 접속과 Git 인증을 지탱하는 OpenSSH가 단일 P-256/Ed25519 시대를 넘어 P-384와 양자내성 ML-DSA 87의 이중 안전장치로 넘어가는 결정적 코드 마일스톤을 세웠습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> OpenSSH 커밋 보기
              </a>
              <a href="https://ecdlp.live/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="activity" class="minor-icon"></i> ecdlp.live 카나리아
              </a>
              <a href="https://news.ycombinator.com/item?id=50781297" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (152댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: MAI Transcribe 2.5 -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 399점 (121댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.33 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;1시간 오디오를 6초 만에 전사하고 시간당 0.10달러·1만 개 사내 용어 바이어싱까지&quot; — Microsoft MAI Transcribe 2.5</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">microsoft.ai — 65개 언어·FLEURS 평균 WER 4.5%·코드 스위칭·화자 분리를 지원하는 마이크로소프트 자체 차세대 음성 인식 모델 (399점)</span>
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
            <h3 class="minor-detail-headline">파인튜닝 없이 요청당 최대 10,000개 고유명사 바이어싱과 Verbatim/Clean 출력 모드를 제공하는 초고속 STT API</h3>
            <div class="minor-detail-subheadline">Microsoft AI · 65 Languages · 4.5% FLEURS WER · $0.10/hr · &lt;6s for 1h Audio</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Microsoft AI 팀이 전작 대비 공유 언어 기준 단어 오류율(WER)을 23% 더 낮춰 <strong>64개 언어 FLEURS 벤치마크 평균 4.5% WER</strong>을 달성한 <strong><code>MAI-Transcribe-2.5</code></strong>를 공개했습니다. 오디오 1시간당 단 <strong>$0.10</strong>라는 공격적 가격과 Azure·OpenRouter·Vercel 동시 지원이 맞물려 HN 399점을 돌파했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[엔터프라이즈 STT 혁신]</strong> 1시간 오디오 &lt;6초 배치 처리 &rarr; 문장 내 다국어 <strong>코드 스위칭</strong> 자동 인식 &rarr; 최대 <strong>10,000개 커스텀 키워드 바이어싱</strong> &amp; 단어 단위 화자 분리
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  음성 모델 파인튜닝 없이도 사내 제품명·의료·법률 전문 용어를 1만 개까지 즉석 주입할 수 있고, 추임새까지 살리는 감사(Audit)용 <em>Verbatim</em> 모드와 자막·회의록용 <em>Clean</em> 모드를 토글할 수 있어 받아쓰기 앱과 B2B 회의록 시장에서 즉각적인 채택이 이어지고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://microsoft.ai/news/mai-transcribe-2-5/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> Microsoft AI 공식 발표
              </a>
              <a href="https://news.ycombinator.com/item?id=50780836" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (121댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: The bitter lesson for agent memory -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 529점 (167댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 23.34 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;복잡한 메모리 그래프와 '꿈꾸기' 압축을 버리고 에이전트가 원본 이벤트 로그를 직접 검색하게 하니 전 종목 SOTA를 찍었다&quot; — Agent Memory Bitter Lesson</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">hatchery.build — 사전 요약·엔티티 추출 대신 질의 시점(Query-time)까지 압축을 미루고 에이전트 검색에 맡겼을 때 모델 지능과 함께 정직하게 스케일링됨을 입증 (529점)</span>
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
            <h3 class="minor-detail-headline">메모리 엔지니어링의 '쓴 교훈' — 미리 정보를 깎아내리는 특수 파이프라인이 강한 모델의 발목을 잡는다</h3>
            <div class="minor-detail-subheadline">Hatchery · Arjun Kumar · Deferring Compression Until Query Time · Agentic Log Search SOTA</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  에이전트 메모리 분야에서는 매주 새로운 지식 그래프·요약 에이전트·야간 꿈꾸기(Dreaming) 통합 기법이 쏟아져 나왔습니다. 그러나 <strong>Hatchery의 실험 리포트</strong>가 <em>"아무런 특수 가공 없이 에이전트가 자신의 원본 이벤트 로그(Event Logs)를 도구로 직접 검색하게 두는 편이 모든 주요 메모리 벤치마크에서 SOTA를 기록했다"</em>고 밝혀 HN 529점을 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[질의 시점 지연 압축]</strong> 원본 이벤트 로그 무손실 보존 &rarr; 사전 요약·Dreaming 배제 &rarr; <strong>에이전트가 필요한 순간 직접 탐색·검색 (기반 모델 지능 상승과 1:1 비례 향상)</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  어제 화제가 된 MSRA <code>FreeHand</code>에 이어 리치 서튼의 '쓴 교훈(The Bitter Lesson)'이 메모리 계층에서도 증명되었으며, 오늘 1위 기사 <code>icm-architect</code>의 평문 파일 기반 컨텍스트 철학과도 완벽히 맞닿아 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://hatchery.build/blog/the-bitter-lesson-for-agent-memory" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> Hatchery 연구 아티클
              </a>
              <a href="https://news.ycombinator.com/item?id=50779419" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (167댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: OpenBridge, a modern standard for industrial UIs -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 499점 (117댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 19.77 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;선박 조타실과 산업 현장의 생명을 지키는 오픈소스 HMI 디자인 표준&quot; — OpenBridge</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">openbridge.no — 웹 컴포넌트 코드 라이브러리·산업용 특화 아이콘·주야간 시인성 규격을 모두 개방한 해양·산업용 UI 표준 시스템 (499점)</span>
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
            <h3 class="minor-detail-headline">소비자용 웹 앱 유행을 넘어 극한 조도·고신뢰 산업 제어실(HMI)을 위해 설계된 오픈소스 디자인 시스템</h3>
            <div class="minor-detail-subheadline">OpenBridge · Web Components · Figma Toolkit · Maritime &amp; Industrial HMI Iconography</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI가 찍어내는 화려한 SaaS 화면에 피로감을 느낀 엔지니어들 사이에서, 실제 선박 브리지와 발전소·공장 제어 화면을 위해 수년간 다듬어진 오픈소스 산업용 UI 표준 <strong><code>OpenBridge</code></strong>가 "진짜 기능적 디자인의 극치"로 재발견되며 HN 499점을 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[미션 크리티컬 HMI 표준]</strong> 주간/야간/야간적색 등 조도별 대비 규격 &rarr; 표준 Web Components &amp; Figma 툴킷 &rarr; <strong>해양·산업 안전 전용 시맨틱 아이콘 세트 무료 제공</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  제조사마다 제각각이라 운용자가 실수하기 쉬웠던 계기판과 경보 인터페이스를 오픈 Web Components로 통일했으며, 오늘 화제가 된 <code>DESIGN.md</code>나 계측 대시보드 제작 시에도 '절제와 명료성'의 교과서로 급부상했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.openbridge.no" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> OpenBridge 공식 포털
              </a>
              <a href="https://news.ycombinator.com/item?id=50778049" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (117댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: The need for at least a third mobile OS option -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 440점 (419댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 27.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 16.14 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;디구글(Degoogled) Android 커스텀 롬으로는 충분하지 않다, 우리에겐 진짜 제3의 모바일 OS가 필요하다&quot; — Third Mobile OS Option</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.ovalerio.net — LineageOS·GrapheneOS의 한계를 넘어 1시간 만에 Ubuntu Touch로 이주하며 리눅스 폰 생태계를 파고든 실체험 에세이 (440점·419댓글)</span>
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
            <h3 class="minor-detail-headline">iOS·Android 양강 독점과 Play Integrity 폐쇄망 아래서 다시 소환된 Ubuntu Touch 등 리눅스 모바일 OS의 필요성</h3>
            <div class="minor-detail-subheadline">Gonçalo Valério · Ubuntu Touch Migration · Beyond Android Custom ROMs · 419 HN Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  구글 서비스를 걷어낸 Android 커스텀 롬(LineageOS·GrapheneOS)마저 결국 Google의 생태계 규칙과 하드웨어 무결성 API 통제권 안에서 맴도는 현실을 직시한 개발자가 실제 주력 폰을 1시간 만에 <strong>Ubuntu Touch</strong>로 밀어 교체한 경험을 공유하며 HN에서 440점과 무려 419개의 댓글 논쟁을 불러일으켰습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[모바일 주권 3지선다]</strong> Android(AOSP) 기반 커스텀 롬의 구조적 한계 돌파 &rarr; <strong>Ubuntu Touch·postmarketOS 등 순수 Linux 모바일 OS 생태계 재조명</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  금융·행정 앱의 강제 인증 독점이라는 현실적 장벽에도 불구하고, 데스크톱 리눅스 수준의 통제권과 사생활 보호를 모바일 하드웨어에서 되찾기 위한 제3의 개방형 모바일 플랫폼 투자가 왜 시급한지 개발자 사회에 묵직한 화두를 던졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.ovalerio.net/archives/3359" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50776982" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (419댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
