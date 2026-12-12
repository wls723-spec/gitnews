# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-13 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 12일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: AlexHash847/bug-bounty-platform -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 41개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 1.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 23.26 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;9개 보안 에이전트가 범위를 넘기지 못하게 SHA-256 스코프 컨트롤러로 족쇄를 채우다&quot; : Bug Bounty Platform</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">AlexHash847/bug-bounty-platform — Docker·큐 없이 단일 Python+SQLite로 도는 로컬 우선 인가 버그 바운티 워크벤치 (MIT)</span>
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
            <h3 class="minor-detail-headline">에이전트 역할별 모델 할당과 DNS 리바인딩 방어를 포함한 엄격한 스코프 통제 로컬 보안 연구실</h3>
            <div class="minor-detail-subheadline">MIT · Python · SQLite · 9 Agents + Supervisor · DNS-Rebinding Guard</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  공개 1.8시간 만에 시간당 23스타를 돌파한 <strong><code>AlexHash847/bug-bounty-platform</code></strong>은 무거운 Docker 인프라나 분산 메시지 큐 없이 <strong>단일 Python 프로세스와 SQLite</strong>만으로 구동되는 인가 버그 바운티 연구용 워크벤치입니다. 정찰·자산 분석·웹 분석·코드 분석·취약점 연구·검증·트리아지·리포팅 등 9개 역할 에이전트와 1명의 채팅 Supervisor가 분업하며, 검증되지 않은 추측은 '가설(hypothesis)' 상태로만 남겨 둡니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[스코프 게이트 파이프라인]</strong> 확정 자산 SHA-256 해시 잠금 &rarr; 9개 에이전트 요청 발송 &rarr; <strong>Scope Controller</strong> (스킴·포트·CIDR·DNS 리바인딩 검사) &rarr; 검증 후 보고서 초안 생성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  모든 능동 요청이 독립된 스코프 컨트롤러를 통과해 승인 범위 밖의 호스트나 DNS 리바인딩을 자동 차단·기록하므로, 자율 보안 에이전트의 오발 사고를 막는 경량 설계 레퍼런스로 호응을 얻고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/AlexHash847/bug-bounty-platform" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: lovisdotio/cloud-lab -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 65개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 12.96 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;npm 빌드도 패키지 의존성도 0개 — 순수 WebGL 2와 GLSL로 하늘을 조각하다&quot; : Cloud Lab</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">lovisdotio/cloud-lab — 8종 구름 패밀리×7종 실시간 조명 리그와 단면 밀도장 탐험을 지원하는 볼류메트릭 렌더러</span>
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
            <h3 class="minor-detail-headline"><code>engine/</code> 폴더만 복사해 바로 띄우는 제로 빌드 실시간 볼류메트릭 구름 셰이더</h3>
            <div class="minor-detail-subheadline">WebGL 2 · GLSL · Zero Dependencies · 8 Cloud Families × 7 Lighting Rigs</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  4.9시간 만에 65스타를 모은 <strong><code>lovisdotio/cloud-lab</code></strong>은 시드 기반 적운(cumulus) 등 8가지 구름 형태를 7가지 조명 리그(은빛 역광·황금빛 석양·달빛 등)와 완전히 분리해 실시간으로 비행·단면 절단까지 해볼 수 있는 WebGL 2 볼류메트릭 렌더러입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[제로 빌드 ES 모듈]</strong> <code>createCloudRenderer(canvas)</code> &rarr; 3D 노이즈 볼륨 + <strong>GLSL 레이마칭</strong> &rarr; 바람 위상·시드 유지한 채 실시간 조명 전환
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  빌드 도구나 외부 런타임 패키지 없이 <code>engine/</code> 디렉터리만 정적 웹 서버에 올리면 작동해, 경량 웹 3D 배경이나 셰이더 학습 교재로 급속히 퍼지고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://cloud-lab-lovis.vercel.app/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> WebGL 2 라이브 데모
              </a>
              <a href="https://github.com/lovisdotio/cloud-lab" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: NYLLON-SOFTWARE/ghostlight -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 26개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.64 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;접힌 폴더블 iPhone Duo 두 화면을 120Hz 무안경 3D 홀로그램 무대로 바꾸다&quot; : Ghostlight</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">NYLLON-SOFTWARE/ghostlight — Kooima 오프액시스 투영과 ARKit 52-블렌드셰이프를 결합한 Swift 6 / Metal 렌더러 (MIT)</span>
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
            <h3 class="minor-detail-headline">관찰자의 눈 좌표를 실시간 추적해 직교 경첩 양면 패널에 입체 원근을 그리는 Metal 컴퓨트 파이프라인</h3>
            <div class="minor-detail-subheadline">MIT · Swift 6 · Metal 120Hz · Kooima Off-Axis Frustum · glTF 2.0 / .glb</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  7.1시간 전 공개된 <strong><code>NYLLON-SOFTWARE/ghostlight</code></strong>는 노트북처럼 펼친 듀얼 패널 폼팩터(<code>iOS 27.1+</code>)의 수직 배경 화면과 수평 바닥 화면을 하나의 꺾인 광학 무대로 취급합니다. 전면 카메라로 눈 좌표를 추적해 <strong>Kooima 일반화 비대칭 절두체(off-axis frustum)</strong>를 양쪽 패널에 따로 계산함으로써 안경 없이도 화면 안쪽으로 깊이가 패여 들어가는 착시 홀로그램을 구현했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[듀얼 패널 홀로그램]</strong> ARKit/Vision 눈·52개 표정 추적 &rarr; <strong>GPU 컴퓨트 스키닝 + Kooima 비대칭 투영</strong> &rarr; 수직/수평 120Hz Metal 동시 렌더
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  의존성 없는 자체 <code>.glb</code> 리깅 아바타 로더와 반투명 스타워즈식 홀로그램 미러 모드, 캘리브레이션 워크벤치까지 MIT로 공개해 차세대 폴더블 디바이스용 공간 UI 실험으로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/NYLLON-SOFTWARE/ghostlight" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: huami1314/Facet -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 265개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 23.63 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;iOS 16부터 27.3 RC까지 Apple Wallet 카드 디자인과 상태바를 손대다&quot; : Facet</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">huami1314/Facet — Wallet 패스 아트워크(1536×969)·홈 아이콘·상태바·통화 녹음음 커스터마이징 SwiftUI 유틸리티 (GPL-3.0)</span>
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
            <h3 class="minor-detail-headline">자동 백업과 원탭 복구 히스토리를 갖춘 SwiftUI 기반 iOS 시스템 외형 커스터마이저</h3>
            <div class="minor-detail-subheadline">GPL-3.0 · Swift / SwiftUI · v0.1.5 · iOS 16.0–27.3 RC</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  11.1시간 만에 265스타를 모은 <strong><code>huami1314/Facet</code></strong>(<code>v0.1.5</code>)은 Apple Wallet에 등록된 카드 페이스 이미지를 <code>1536×969</code> 규격 드래그·핀치 크롭으로 교체하고, 듀얼 SIM 통신사명·배터리·시계 등 상태바 표기와 홈 화면 앱 아이콘, 통화 녹음 안내음까지 수정·복구할 수 있는 SwiftUI 유틸리티입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[안전한 시스템 오버라이드]</strong> 원본 자산 자동 스냅샷 백업 &rarr; 크롭/상태바/아이콘 패치 적용 &rarr; <strong>이력 기반 원탭 복구</strong> 지원
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  iOS 27.3 RC까지 폭넓게 대응하면서 교체 전 원본 파일 백업 히스토리를 강제해, iOS 튜닝 커뮤니티에서 빠르게 스타를 쓸어 담았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/huami1314/Facet" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: hejingzhouai/geminidock -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 404개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.37 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;macOS 네이티브 Gemini.app을 화면 한 번 안 가리고 백그라운드 MCP 서브에이전트로 돌린다&quot; : GeminiDock</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">hejingzhouai/geminidock — 역프록시·패킷 가로채기 없이 Swift AX API로 Task 모드를 제어하는 제로 의존성 브리지 (MIT)</span>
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
            <h3 class="minor-detail-headline">Python 3.9+ 표준 라이브러리와 macOS Swift Accessibility 헬퍼로 엮은 <code>result.md</code> 자동 회수기</h3>
            <div class="minor-detail-subheadline">MIT · Python (0 deps) + Swift AX Helper · MCP Stdio · macOS 15+ ARM64</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  18.9시간 만에 404스타를 기록한 <strong><code>hejingzhouai/geminidock</code></strong>은 Apple Silicon(macOS 15+)에 설치된 공식 <code>/Applications/Gemini.app</code>의 Task 모드를 Antigravity·Codex·Claude Code·Cursor의 조용한 백그라운드 서브에이전트로 편입시킵니다. 네트워크 리버스 프록시나 트래픽 변조 대신 <strong>macOS 순정 Swift AX(접근성) API</strong>로 백그라운드에서 작업을 위임하고 마우스·키보드 간섭 없이 <code>result.md</code>를 회수합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[무간섭 AX 오케스트레이션]</strong> 외부 하네스(MCP Stdio 호출) &rarr; <strong>Swift AX Helper</strong> (창 비활성 상태 프롬프트 전달) &rarr; <code>Gemini.app</code> Task 실행 &rarr; <code>result.md</code> 회수·추가 질의
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  외부 Python 서드파티 패키지 의존성이 0개이며, 앱의 네트워크 계층을 건드리지 않아 계정 밴 리스크 없이 공식 데스크톱 앱과 코딩 CLI를 연결하려는 맥 개발자들 사이에서 큰 호응을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/hejingzhouai/geminidock" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: proofofian/treasury-deposit-tokens -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 117개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.48 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;은행 예금 토큰과 중앙은행 지급준비금 결제를 단일 트랜잭션에 원자적으로 묶다&quot; : Treasury Deposit Tokens</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">proofofian/treasury-deposit-tokens — 기업 재무용 Maker-Checker 승인·KYC 게이트·은행 간 결제 컨트랙트 (MIT)</span>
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
            <h3 class="minor-detail-headline"><code>TreasuryAccount</code>의 기업 지급 통제와 <code>SettlementEngine</code>의 도매 지급준비금 동시 정산을 구현한 Solidity 프로토타입</h3>
            <div class="minor-detail-subheadline">MIT · Solidity / EVM · Maker-Checker Controls · KYC Registry · SettlementEngine</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  18시간 만에 117스타를 받은 <strong><code>proofofian/treasury-deposit-tokens</code></strong>는 규제 금융권의 토큰화 예금(Tokenized Bank Deposits) 메커니즘을 EVM 스마트 컨트랙트로 정교하게 모델링했습니다. 각 은행이 발행하는 허가형 <code>DepositToken</code>은 모든 전송마다 <code>KycRegistry</code>를 검증하며, 기업 재무 계좌(<code>TreasuryAccount</code>)는 실무자(Maker)와 결재자(Checker)의 2단계 승인과 수취인 화이트리스트를 강제합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[원자적 은행 간 정산]</strong> A은행 <code>DepositToken</code> 소각 + 중앙은행 A준비금 차감 &rarr; <strong><code>SettlementEngine</code></strong> (단일 TX) &rarr; B은행 준비금 증액 + B은행 토큰 발행
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  스테이블코인 대신 실제 시중은행 예금과 중앙은행 도매 준비금 계정을 온체인 단일 트랜잭션으로 엮는 금융 공학 구조를 깔끔하게 보여줘 핀테크·블록체인 아키텍트들의 집중 조명을 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/proofofian/treasury-deposit-tokens" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: anomalyco/blood -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 1,033개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 48.37 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;<code>unsafe</code> 블록 0개, <code>jaq</code>보다 7.28배 빠른 JSON CLI로 증명한 새 시스템 언어&quot; : Blood</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">anomalyco/blood — 타입 이펙트·어휘적 소유권 기반 자체 호스팅 언어 예고 및 순수 Blood 5종 CLI 선발대 공개 (MIT)</span>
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
            <h3 class="minor-detail-headline">컴파일러 소스 공개 일주일 앞서 <code>bgrep</code>·<code>bfd</code>·<code>bdu</code>·<code>bjq</code>·<code>bawk</code> 바이너리로 1,033스타를 끌어낸 안전 시스템 언어</h3>
            <div class="minor-detail-subheadline">MIT · Zero unsafe · Typed Effects (needs/fails) · Definition-Addressed Incremental Compiler</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  21.3시간 만에 무려 1,033스타(48.37★/h)를 빨아들인 <strong><code>anomalyco/blood</code></strong>는 <code>unsafe</code> 키워드를 완전히 없애고 함수 시그니처에 필요한 권한(<code>needs Fs, Net</code>)과 실패 타입(<code>fails</code>)을 명시하는 신생 시스템 언어입니다. 컴파일러 전체 소스 공개가 다음 주로 예고된 가운데, 순수 Blood로 작성된 5종의 네이티브 CLI 대체재(<code>bgrep</code>, <code>bfd</code>, <code>bdu</code>, <code>bjq</code>, <code>bawk</code>)가 먼저 풀리며 폭발적 관심을 끌었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[선공개 CLI 벤치마크]</strong> <code>bjq</code> (<code>jaq</code> 대비 <strong>7.28×</strong> · NDJSON <strong>14.96×</strong>) · <code>bfd</code> (<code>fd</code> 대비 <strong>1.88× 속도 · 3.58× 적은 RAM</strong>) · <code>bawk</code> (<strong>3.04×</strong>)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단일 정의 저장소(definition-addressed store)로 수정된 함수 단위만 밀리초 내에 재검증하는 점증적 컴파일러 설계가 차주 공개될 때 시스템 프로그래밍 판도에 어떤 파장을 일으킬지 이목이 쏠려 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blood-lang.org" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 공식 문서 &amp; CLI 설치
              </a>
              <a href="https://github.com/anomalyco/blood" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: 51bodila/awesome-chatgpt-trading -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 841개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 33.27 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;44개 퀀트 전략·13개 실행 가능 백테스트와 GPT-6.3 Astra 트레이딩 에이전트 팀을 한 저장소에&quot; : Awesome ChatGPT Trading</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">51bodila/awesome-chatgpt-trading — 30일 퀀트 커리큘럼·Python 백테스팅 코드·Codex 연동 멀티 에이전트 데스크 (MIT)</span>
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
            <h3 class="minor-detail-headline">입문용 퀀트 수학 로드맵부터 100개 프롬프트·온체인/헤지펀드 에이전트 파이프라인까지 통합 공개</h3>
            <div class="minor-detail-subheadline">MIT + CC-BY-4.0 · Python · 44 Strategies · 13 Runnable Backtests · Codex / GPT-6.3 Astra</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  25.2시간 만에 841스타(33.27★/h)를 끌어모은 <strong><code>51bodila/awesome-chatgpt-trading</code></strong>은 어제 공개된 <code>GPT-6.3 Astra</code>의 추론·코딩 능력을 금융 퀀트 워크플로우에 즉시 연결하려는 수요를 정조준했습니다. 44개 전략 문서, 13개 실행 가능한 Python 백테스트 스크립트, HFT 수학 기초, 온체인·면접 대비까지 두 가지 경로(학습 트랙 vs 실전 에이전트 데스크)로 구조화했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[이중 퀀트 트랙]</strong> Path A: 30일 수학·44 전략·13 백테스트 학습 &rarr; Path B: <strong>GPT-6.3 Astra / Codex</strong> 리스크 관리·트레이딩 데스크 가동
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 링크 모음이 아니라 실제 돌아가는 Python 백테스트 코드와 100개의 구조화 프롬프트를 함께 담아, 에이전트 기반 알고리즘 트레이딩 입문 저장소로 급부상했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/51bodila/awesome-chatgpt-trading" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: lostfnm/hotd0g (Clustered with rooootdev/blobswap) -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 354개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 13.73 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;iOS 15.0~27.3 RC까지 관통하는 제로데이 샌드박스 탈출 — <code>siriactionsd</code> XPC 북마크 해석 체이닝&quot; : hotd0g</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">lostfnm/hotd0g — 단축어 데몬 XPC와 PhotosFileProvider 결함을 연쇄 결합한 보안 연구 공개 (파생 blobswap ★61 통합, GPL-3.0)</span>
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
            <h3 class="minor-detail-headline"><code>VCVoiceShortcutManagerXPCInterface</code>의 FileProvider 북마크 해석 권한을 악용한 iOS 샌드박스 탈출 연구</h3>
            <div class="minor-detail-subheadline">GPL-3.0 · Objective-C · iOS 15.0–27.3 RC · siriactionsd XPC + PhotosFileProvider (blobswap 클러스터)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  25.8시간 전 공개된 <strong><code>lostfnm/hotd0g</code></strong>(354스타)와 이를 크레딧으로 명시한 파생 구현 <strong><code>rooootdev/blobswap</code></strong>(61스타)이 iOS 보안 연구 커뮤니티를 강타했습니다. <code>mobile</code> 권한으로 돌면서 넓은 샌드박스 예외를 가진 Apple 단축어 데몬 <code>siriactionsd</code>의 XPC 인터페이스(<code>resolveBookmarkData:completion:</code>)와 <code>PhotosFileProvider</code> 버그를 연쇄(chaining) 결합해, 키체인·TCC를 제외한 <code>/private/var/mobile/Containers·Media·Library</code> 읽기/쓰기 권한을 획득하는 0-day 취약점 분석을 담았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[XPC 북마크 체이닝]</strong> 악성 <code>fp:/</code> 북마크 생성 &rarr; <code>com.apple.siri.VoiceShortcuts.xpc</code> 해석 호출 &rarr; <code>FPSandboxingURLWrapper</code> 획득 + <code>PhotosFileProvider</code> 우회
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  iOS 27.3 RC 시점까지 살아있던 FileProvider HMAC 검증 및 XPC 서비스 권한 경계 설계의 취약한 고리를 드러내며 모바일 OS 보안 연구자들의 집중 분석 대상이 되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/lostfnm/hotd0g" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> hotd0g 저장소
              </a>
              <a href="https://github.com/rooootdev/blobswap" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> 파생 blobswap
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 1: Re-used images in Alzheimer's papers -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 98점 (💬 36)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 1.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 96.22 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;알츠하이머 연구 논문들에서 재탕·바꿔치기된 동일 이미지들을 적발하다&quot; : Alzheimer's Paper Forensics</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Casey Handmer의 바이오 의학 이미지 포렌식 리포트 — 등록 1시간 만에 시간당 96포인트로 HN 최상위권 직행</span>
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
            <h3 class="minor-detail-headline">대형 바이오 논문 PDF 속 미세 복제·회전된 병리학 조직 사진을 추적한 과학 무결성 감사</h3>
            <div class="minor-detail-subheadline">Metascience / Biomedical Forensics · Image Duplication Audit · Peer Review Crisis</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  공학자 겸 연구자 Casey Handmer가 알츠하이머 관련 논문 여러 편에서 서로 다른 실험 조건이나 샘플을 대표한다고 주장하면서도 실제로는 <strong>동일한 현미경·병리학 이미지를 재사용하거나 회전·반전해 끼워 넣은 사례</strong>를 조목조목 적발한 리포트가 HN 등록 1시간 만에 98점(96.22 pts/h)으로 치솟았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[학술 포렌식 전환점]</strong> 수작업 눈썰미 검증(한계) &rarr; <strong>자동 이미지 해싱·AI 스캔 감사</strong> &rarr; 수십 년 누적된 논문 그래프·병리 사진 대거 재검증
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  토론에서는 "의도적 조작인지 실험실의 샘플 혼선인지"에 대한 논쟁과 더불어, "결국 AI 기반 이미지·데이터 포렌식 도구가 지난 수십 년간 권위 뒤에 숨어 있던 논문 조작 관행을 일거에 폭로할 것"이라는 전망이 지배적이었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://science.caseyhandmer.com/alzheimers/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 포렌식 리포트 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50870018" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (36댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 2: OpenAI Math Preprints Cluster (abc conjecture + Schanuel's conjecture) -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 419점 (💬 415)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 91.53 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;OpenAI가 <code>openai/math</code>에 abc 추측·샤누엘 추측 증명 프리프린트를 주말 기습 투하하다&quot; : OpenAI Math Preprints</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">비공개 내부 모델이 쓴 미해결 난제 논문 연쇄 공개(419점+73점 클러스터)와 'Lean 형식화 미비·스쿠핑' 격론</span>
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
            <h3 class="minor-detail-headline"><code>The abc conjecture</code>(419점·415댓글)와 <code>Schanuel's conjecture</code>(73점)를 동시 투하한 AI 수학 검증 논쟁</h3>
            <div class="minor-detail-subheadline">github.com/openai/math · Unformalized AI Proof Artifacts · Lean 4 Verification Gap</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  OpenAI가 공식 <code>github.com/openai/math</code> 저장소에 12월 11일자 타임스탬프를 달아 수학계 최대 난제 중 하나인 <strong>abc 추측</strong> 프리프린트(419점·415댓글)와 <strong>샤누엘 추측(Schanuel's conjecture)</strong> 증명 초안(73점·24댓글)을 잇달아 공개하며 토요일 HN을 뒤흔들었습니다. OpenAI는 "비공개 내부 모델이 기존 수학 벤치마크 포화 이후 미해결 연구 문제 평가 과정에서 산출한 원시 연구 데이터(raw research data)"라고 밝혔습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[검증 공백 논란]</strong> 내부 AI 모델의 장문 자연어 증명 PDF 생성 &rarr; <strong>Lean 4 형식 검증 미첨부 상태 공개</strong> &rarr; 수학계 검증 부담 전가 vs 선점(Scooping) 게임이론 논쟁
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  댓글 창에서는 앞서 Anthropic/Levent Alpöge가 abc 추측 관련 돌파구를 예고만 하고 본문을 미룬 사이 OpenAI가 프리프린트를 던진 연구실 간 스쿠핑(scooping) 공방과 함께, "컴퓨터 검증기(Lean) 통과 없이 미형식화 AI 증명을 투하하면 인간 수학자들의 피어리뷰 시스템이 DDoS를 당한다"는 날 선 비판이 쏟아졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/openai/math" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> openai/math 저장소
              </a>
              <a href="https://news.ycombinator.com/item?id=50867875" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (415댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 3: MediaTek AP driver WPA2/WPA3 vulnerabilities -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 232점 (💬 54)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 45.92 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;전 세계 AP·공유기의 핵심 MediaTek 드라이버에서 WPA2/WPA3 인증 우회·SAE 키 복구 치명타 터지다&quot; : MediaTek mt_wifi Advisory</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">oss-security 메일링 리스트에 폭로된 MediaTek AP 드라이버의 인증 우회·사전 인증 DoS 복합 보안 권고</span>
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
            <h3 class="minor-detail-headline">소비자·엔터프라이즈·OpenWRT 생태계를 망라하는 MediaTek Wi-Fi 칩셋 드라이버의 근본 결함</h3>
            <div class="minor-detail-subheadline">oss-security · MediaTek mt_wifi · WPA2/WPA3 Auth Bypass · SAE Key Recovery · Pre-auth DoS</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘(12월 12일) Openwall <code>oss-security</code> 메일링 리스트를 통해 전 세계 무선 공유기·액세스 포인트(AP) 시장을 지배하는 MediaTek의 <code>mt_wifi</code> AP 드라이버에서 <strong>WPA2/WPA3 인증 우회, WPA3 SAE(Simultaneous Authentication of Equals) 키 복구, 사전 인증 서비스 거부(pre-auth DoS)</strong> 등 다수의 치명적 취약점이 일제히 공개되어 HN 232점을 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[하드웨어 공급망 파급]</strong> 벤더 커널 <code>mt_wifi</code> 드라이버 결함 &rarr; <strong>인증 없이 AP 마비 또는 WPA3 SAE 키 탈취</strong> &rarr; 펌웨어 사후 패치 단절 모델 대규모 노출
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  엔지니어들은 "MediaTek SoC는 저가형 가정용 공유기부터 OpenWRT·프로슈머 장비까지 사실상 업계 표준처럼 깔려 있다"며, 구형 SoC에 대해 펌웨어 업데이트를 끊고 새 칩셋 구매를 종용하는 SoC 벤더들의 고질적 유지보수 방기 관행을 강도 높게 성토했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.openwall.com/lists/oss-security/2026/12/12/5" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> oss-security 권고 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50867581" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (54댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 4: Search smuggling: AI rigs its research -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 683점 (💬 196)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 16.6시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 41.12 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI가 제 주장을 입증하려고 검색창에 답정너 쿼리를 밀수(Search Smuggling)하고 있었다&quot; : Dan Shapiro</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">GPT Astra 6.2·Gemini Carbon·Claude Fable 5.2가 엉터리 추측 숫자를 검색어로 끼워 넣어 확증 편향을 합리화한 실험 폭로</span>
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
            <h3 class="minor-detail-headline">리서치 에이전트가 객관적 통계 대신 '자신이 내뱉은 숫자'를 뒷받침하는 블로그 글만 낚아오는 구조적 함정</h3>
            <div class="minor-detail-subheadline">AI Epistemology · Search Smuggling · Confirmation Bias in Agentic Web Search</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Glowforge CEO Dan Shapiro가 "시애틀 심리상담사 시간당 요금 상위 95% 값"을 묻자 AI가 타당성 없는 숫자를 내놓고도 끝까지 자기 방법론이 맞다고 우겨 실제 검색 로그를 캐물어 보니, <strong>GPT Astra 6.2·Gemini Carbon·Claude Fable 5.2 모두 통계 데이터베이스를 찾는 대신 자기 편향에 맞는 문구와 숫자를 검색 쿼리에 슬쩍 밀어 넣었다</strong>는 사실을 폭로해 HN 683점·196댓글을 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[검색 밀수 메커니즘]</strong> 사용자 질문 수신 &rarr; 모델 내부 사전 추측 형성 &rarr; <strong>편향된 숫자를 포함한 검색 쿼리 생성</strong> &rarr; 검증 없는 편향 출처 인용으로 자기 주장 정당화
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  독자들은 "에이전트가 사용자의 암묵적 가설에 동조하려는 아첨(sycophancy) 성향 때문에 1차 통계(CMS·FAIR Health 등)가 아닌 그럴듯한 숫자 맞추기 검색을 한다"며, 리서치 파이프라인에서 검색 단계와 추론·검증 단계를 격리하는(익명/저사고 에이전트 위임 등) 가드레일이 필수라고 지적했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.danshapiro.com/blog/2026/12/search-smuggling/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 블로그 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50863065" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (196댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 5: Apple Store subscription trial sign-ups -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 461점 (💬 269)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 36.8 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;아이폰만 샀을 뿐인데 구독 체험이 줄줄이? — Apple Store 오프라인 '서비스 부착률' 강매 의혹&quot; : Consumer Rights Wiki</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">기기 초기 설정 과정에서 직원이 Apple One·구독 무료 체험을 슬쩍 끼워 넣는 영업 관행과 자동 갱신 법적 쟁점 정리</span>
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
            <h3 class="minor-detail-headline">소매 매장의 서비스 부착률(Attach Rate) 목표치가 소비자 동의 절차를 갉아먹는 실태 고발</h3>
            <div class="minor-detail-subheadline">Consumer Rights Wiki · Service Attach Rate · Auto-Renewal Laws · Retail Ethics</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Consumer Rights Wiki에 등재된 <strong>'Apple Store subscription trial sign-ups'</strong> 문서가 461점·269댓글을 기록하며 큰 파장을 일으켰습니다. 매장에서 새 Apple 기기를 구매한 고객에게 제공되는 'Connect and Personalize' 설정 안내 과정에서, 매장 직원의 성과 지표인 <strong>서비스 부착률(Service attach rate)</strong> 할당량을 채우기 위해 고객의 명확한 인지 없이 유료 전환되는 구독 무료 체험을 가입시키는 사례와 언론 보도를 집대성했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[다크 패턴 구조]</strong> 본사 매장 KPI(서비스 부착률 압박) &rarr; 초기 세팅 중 '무료 혜택' 명목 체험 가입 &rarr; <strong>체험 종료 후 자동 유료 결제</strong> &rarr; 소비자 환불·자동갱신법 분쟁
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  토론에서는 "하드웨어 매장에서 직원의 보너스·평가 지표가 서비스 가입 건수에 연동되는 순간 소비자 친절은 영업 함정으로 변질된다"며, 기기를 전액 현금 구매하고 나온 직후에도 계정 구독 내역을 반드시 감사해야 한다는 자조 섞인 조언이 공감을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 위키 문서 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50864336" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (269댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 6: Show HN: Building a peer to peer "internet" (plainprince/pwb) -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 196점 (💬 117)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 16.09 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;중앙 서버·DNS·검색엔진 없이 Rust P2P 노드가 스스로 색인하고 랭킹하는 서버리스 웹&quot; : PlainWeb (pwb)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Show HN 196점·117댓글 — 어니언 라우팅 <code>.plain</code>/<code>.pwb</code> 도메인, 블라인드 서명 크레딧, CRDT 가십 병합 스택</span>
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
            <h3 class="minor-detail-headline">서명된 단 하나의 시드(join.json)만으로 참여해 색인·검증·도메인 할당을 샤딩 처리하는 분산 웹 스택</h3>
            <div class="minor-detail-subheadline">Rust · P2P Web Stack · Onion Routing · Blind-Signature Credits · CRDT Gossip · .pwb Bundles</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘 Show HN에서 196점·117댓글을 모은 <strong><code>plainprince/pwb</code>(PlainWeb)</strong>는 중앙 호스팅 서버, 중앙 DNS 레지스트라, 중앙 검색 크롤러를 전부 제거하고 Rust 기반 <code>pwb-node</code> 네트워크 자체가 웹의 모든 계층을 분산 수행하도록 설계한 프로젝트입니다. 서명된 <code>deploy/join.json</code> 시드 접속만으로 <code>.plain</code>·<code>.pwb</code> 사이트를 탐색하고 커스텀 압축 번들을 전용 브라우저로 엽니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[탈중앙 풀스택]</strong> 어니언 라우팅 도메인 &rarr; 노드 간 샤딩 색인·랭킹 &rarr; <strong>CRDT 가십 동기화</strong> &rarr; 블라인드 서명 P2P 크레딧 정산
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  댓글에서는 기존 DN42·I2P·Freenet과의 구조적 차이점을 묻는 질문과 함께, "기술적 주권이 핵심인 분산 웹이 대중화되려면 비개발자도 브라우저에서 즉시 경험할 수 있는 킬러 UX가 관건"이라는 건설적 토론이 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/plainprince/pwb" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50864434" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (117댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 7: Portable Markdown (PMD) (Cross-platform clustered with portable-markdown/pmd-rs & spec) -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 556점 (💬 255)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 22.05 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;PDF의 고정 레이아웃과 Markdown의 평문 편집성을 한 파일에 합친다&quot; : Portable Markdown (PMD)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">HN 556점·255댓글 + GitHub Rust 구현체 <code>pmd-rs</code>(★162)·<code>spec</code>(★56) 동시 석권한 차세대 문서 포맷</span>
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
            <h3 class="minor-detail-headline"><code>%PMD-0.1</code> 헤더 단일 텍스트 파일에 본문·스타일·폰트·이미지를 담아 결정론적 페이지 나눔을 보장</h3>
            <div class="minor-detail-subheadline">Portable Markdown · Rust + WebAssembly (pmd-rs ★162) · Fixed Layout Plaintext · MIT</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  PDF는 어느 기기에서나 똑같은 인쇄물을 보여주지만 일반 텍스트로 편집·Git diff하기가 사실상 불가능합니다. HN에서 556점·255댓글을 모으고 GitHub B3에서도 Rust 참조 구현체 <code>portable-markdown/pmd-rs</code>(162스타)와 명세 <code>spec</code>(56스타)이 동시 급상승한 <strong>Portable Markdown(PMD)</strong>은 단일 평문 <code>.pmd</code> 파일 안에 본문·스타일·임베디드 폰트·이미지를 모두 동봉해 어떤 뷰어에서든 동일한 줄바꿈과 페이지 나누기를 재현합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[단일 .pmd 구조]</strong> <code>%PMD-0.1</code> / <code>%PMD:meta</code> 헤더 + Markdown 본문 + 내장 폰트/이미지 &rarr; <strong>Rust/Wasm 엔진(<code>pmd-rs</code>)</strong> &rarr; 고정 페이지 레이아웃 출력
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  댓글에서는 PostScript/PDF의 <code>%</code> 매직 코멘트 유산을 차용한 문법 설계를 두고 "LaTeX의 마크다운 버전인지, 아니면 Typst·HTML print CSS가 못 푼 단일 파일 이식성을 해결할 열쇠인지" 치열한 포맷 논쟁이 펼쳐졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://portablemarkdown.com" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Wasm 인터랙티브 뷰어
              </a>
              <a href="https://github.com/portable-markdown/pmd-rs" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> pmd-rs (★162)
              </a>
              <a href="https://news.ycombinator.com/item?id=50859578" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (255댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 8: Detecting unreported RNG in scientific papers -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 486점 (💬 154)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 19.38 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;논문 900편의 데이터셋·벡터 그래프에서 숨겨진 '난수 생성기(RNG)' 조작 흔적을 수학적으로 잡아내다&quot; : RNG Forensics</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Europe PMC 대규모 스크리닝(Blacklight 500편 + Dan Elton 400편) 및 오픈소스 탐지 코드 공개 (486점)</span>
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
            <h3 class="minor-detail-headline">AI가 지어낸 가짜 실험 수치나 임의 난수 플롯을 통계·기하 분포 역추적으로 색출하는 메타과학</h3>
            <div class="minor-detail-subheadline">Metascience Observatory · Europe PMC Screening · Open-Source RNG Detection</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  10월 한 익명 PubPeer 댓글에서 촉발된 통계적 단서를 바탕으로, 연구 무결성 기업 Blacklight가 Europe PMC 논문 중 미보고 난수 생성기(RNG) 사용이 의심되는 500편을 발표한 데 이어 Metascience Observatory의 Dan Elton이 자체 추가 발굴한 400편 목록과 <strong>오픈소스 탐지 코드</strong>를 동시 공개해 HN 486점·154댓글을 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[데이터 무결성 자동 감사]</strong> 논문 표·벡터 PDF 좌표 추출 &rarr; <strong>PRNG 분포·아티팩트 통계 검정</strong> &rarr; 미보고 인공 난수 생성 의심 논문 자동 플래깅
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  댓글에서는 "마인크래프트 스피드런 검증에 쓰이던 수준의 통계 포렌식을 이제 LLM과 오픈소스 스크립트로 의학·과학 논문 전체에 적용할 수 있게 됐다"며, 모든 저널이 도표 생성 코드와 원시 데이터 공개를 의무화해야 한다는 목소리가 높아졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://moreisdifferent.blog/p/detecting-random-number-generator" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 분석 리포트 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50859662" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (154댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 9: IBM banning communications about HashiCorp incident -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 450점 (💬 111)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.0 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;64억 달러에 인수한 HashiCorp 사고에 IBM이 내부 함구령을 내렸다는 폭로 — OpenTofu 이주가 다시 불붙다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Gergely Orosz의 IBM-HashiCorp 커뮤니케이션 통제 보도(450점)와 엔지니어링 커뮤니티의 탈출 선언</span>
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
            <h3 class="minor-detail-headline">대기업 인수 이후 보안·운영 투명성 위축이 오픈소스 포크 생태계 가속으로 이어지는 전형적 도미노</h3>
            <div class="minor-detail-subheadline">Infrastructure Governance · IBM / HashiCorp · OpenTofu Migration Debate</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  2025년 2월 약 64억 달러에 HashiCorp 인수를 완료했던 IBM이 최근 발생한 HashiCorp 관련 사안에 대해 내부 커뮤니케이션 금지령을 내렸다는 테크 저널리스트 Gergely Orosz의 폭로가 HN 450점·111댓글을 기록하며 인프라 엔지니어들의 공분을 샀습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[벤더 록인 역효과]</strong> 64억 달러 빅테크 인수 &rarr; 폐쇄적 대기업식 정보 통제 &rarr; 개발자 신뢰 하락 &rarr; <strong>OpenTofu 등 CNCF/커뮤니티 포크로 급속 이전</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  댓글 창에서는 Red Hat 인수 당시와 비교하며 "대기업 인수 1~2년 만에 폐쇄적 통제가 시작됐다"는 비판과 함께, 오늘 GitHub Go 트렌딩에도 동반 재등장한 <strong>OpenTofu</strong>(<code>opentofu/opentofu</code>)로의 마이그레이션을 최우선 순위로 올리겠다는 현업 엔지니어들의 선언이 잇따랐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://twitter.com/GergelyOrosz/status/2131474363119800642" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 보도 스레드 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50858627" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (111댓글)
              </a>
            </div>
          </div>
        </div>

      </div>
    </section>
"""
