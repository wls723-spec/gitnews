# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-04 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 3일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: EL4CTEO/rust-blender-mcp -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 11개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.12 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;무작위 Python 스크립팅 대신 26개 타입 도구·트랜잭션 롤백으로 블렌더 MCP를 20배 가속하다&quot; : rust-blender-mcp</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">EL4CTEO/rust-blender-mcp — 모델링·UV·베이킹·렌더링을 단일 실행 취소 트랜잭션과 씬 디프로 제어하는 Rust MCP 서버 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">Blender 4.2+ 환경에서 LLM 에이전트의 도구 호출 지연시간을 20배 줄이고 실패 연산을 즉시 롤백하는 Rust 브릿지</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Rust · crates.io &amp; npm · 26 Typed Tools · Transactional Undo</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 에이전트가 Blender를 다룰 때 매번 긴 Python <code>bpy</code> 스크립트를 생성해 실행하면 파싱 오류와 되돌릴 수 없는 씬 오염이 빈번했습니다. <strong><code>EL4CTEO/rust-blender-mcp</code></strong>는 Rust 바이너리 위에서 모델링·머티리얼·UV·애니메이션·렌더링·내보내기용 <strong>26개 타입화(Typed) 도구</strong>를 제공하여 도구 호출 지연을 기존 대비 <strong>20배</strong> 줄였습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[트랜잭션 3D MCP]</strong> Agent Tool Call &rarr; Rust Typed MCP(26종) &rarr; Blender 4.2+ 씬 변경 &rarr; Scene Diff 응답 / 실패 시 1-Undo 롤백
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  어제 1.2 MB 순수 Rust B-rep 커널 <code>Forma</code>에 이어 기존 Blender 생태계 내부에서도 Rust 기반 트랜잭션·씬 디프 MCP로 에이전트 제어권을 재정비하는 흐름이 <code>crates.io</code>와 <code>npm</code> 동시 배포로 빠르게 확산 중입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/EL4CTEO/rust-blender-mcp" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: zerbiniandrea/domus -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 3개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.18 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;심볼릭 링크 지옥 없이 Arch Linux 시스템을 3-Way 비교 모듈로 선언형 관리한다&quot; : domus</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">zerbiniandrea/domus — pacman·AUR·Flatpak·systemd 유닛과 설정 파일을 실제 파일 양방향 동기화로 통합하는 Rust 매니저 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">GNU Stow 심볼릭 링크를 대체해 실제 파일 복사·3방향 충돌 감지·모듈별 역추적을 제공하는 Arch 선언형 도구</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Rust · Arch Linux (pacman / AUR / Flatpak) · 3-Way Sync</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  NixOS로 전체 OS를 갈아엎기는 부담스럽지만 <code>stow</code>의 깨진 심볼릭 링크와 흩어진 설치 스크립트에는 지친 Arch Linux 사용자를 겨냥해 등장했습니다. <strong><code>zerbiniandrea/domus</code></strong>는 <code>kitty</code>·<code>docker</code>처럼 목적별 모듈 폴더(<code>module.toml</code>) 단위로 패키지·설정·systemd 유닛을 선언합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[양방향 선언형 동기화]</strong> <code>domus adopt</code>(Stow 해제) &rarr; <code>domus plan</code>(Diff 예고) &rarr; 3-Way 충돌 검사 &rarr; <code>domus apply</code>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>domus why</code> 명령 하나로 특정 파일이나 유닛을 어느 모듈이 소유하고 있는지 즉시 역추적할 수 있고, 라이브 파일을 수정해도 3-way 비교가 덮어쓰기 사고를 막아 주어 모듈형 리눅스 환경 관리의 깔끔한 해법을 제시합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/zerbiniandrea/domus" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: Shadow-ssh/RustFx -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 2개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 1.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.06 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;PipeWire 위에 제로 할당 Rust DSP 파이프라인을 얹은 리눅스 시스템 전역 오디오 이퀄라이저&quot; : RustFx</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Shadow-ssh/RustFx — 가상 PipeWire 싱크와 31밴드 파라메트릭 EQ·실시간 스펙트럼 분석기를 결합한 네이티브 DSP (GPL-3.0)</span>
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
            <h3 class="minor-detail-headline">데스크톱 오디오 전체를 무할당(Zero-Allocation) 실시간 DSP로 처리해 출력 장치로 전달하는 PipeWire 네이티브 앱</h3>
            <div class="minor-detail-subheadline">GPL-3.0 · Rust 1.88+ · PipeWire &gt;= 0.3.49 · Zero-Allocation DSP</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  리눅스 데스크톱에서 시스템 전역 음향 보정을 하려면 복잡한 JACK 그래프나 무거운 C++ 플러그인 체인에 의존해야 했습니다. <strong><code>Shadow-ssh/RustFx</code></strong>는 가상 PipeWire 싱크(<code>RustFx</code>)를 생성해 모든 앱의 소리를 가로챈 뒤 힙 할당 없는 실시간 Rust DSP를 거쳐 원하는 물리 스피커·헤드폰으로 넘겨줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[실시간 오디오 체인]</strong> Desktop Audio &rarr; Virtual PipeWire Sink &rarr; Zero-Alloc Rust DSP (5~31-Band EQ·Bass·Clarity) &rarr; Physical Output
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  5·10·15·20·31밴드 파라메트릭 EQ(Filter Q·주파수 응답 곡선 실시간 표시)와 베이스 부스트·서라운드·리버브·다이내믹 이펙트를 네이티브 UI로 묶어, 리눅스 오디오 스택의 Rust 네이티브 전환을 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Shadow-ssh/RustFx" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: ra2k1o2pewvd/Agent-Git -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 46개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.07 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;코드는 헐값이 됐으니 이제 에이전트와 나눈 대화를 버전 관리하라&quot; : Agent-Git (<code>agit</code>)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ra2k1o2pewvd/Agent-Git — Claude Code·Codex·Antigravity CLI·Cursor 세션을 손실 없이 스냅샷·포크·공유하는 Rust VCS (MIT)</span>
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
            <h3 class="minor-detail-headline">컴팩션과 덮어쓰기로 날아가던 JSONL 에이전트 세션을 Git처럼 <code>commit</code>·<code>log</code>·<code>push</code>·<code>fork</code>하는 Rust CLI</h3>
            <div class="minor-detail-subheadline">MIT · Rust · Claude Code / Codex / Antigravity CLI (agy) / OpenCode / Cursor</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 코딩 에이전트로 버그를 해결하고 나면 정작 코드 변경 이력만 Git에 남고, 그 결정을 이끌어낸 프롬프트와 추론 맥락이 담긴 디스크 상의 JSONL 세션 파일은 컴팩션·정리로 금세 증발합니다. <strong><code>ra2k1o2pewvd/Agent-Git</code></strong>(<code>agit</code>)은 주요 5대 코딩 에이전트 런타임의 세션을 손실 없이 채택(<code>agit import</code>)해 영구 스냅샷으로 관리합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[세션 Git 워크플로우]</strong> Agent JSONL Log &rarr; <code>agit import</code> &rarr; <code>agit commit</code> (턴 스냅샷) &rarr; <code>agit push/share</code> &rarr; 팀원 <code>agit run</code> 포크
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>agit run owner/repo@ref</code> 한 줄로 동료가 지난주 수요일 버그를 잡았던 정확한 대화 시점으로 돌아가 세션을 포크·재개할 수 있어, '코드 리뷰'가 '에이전트 추론 궤적 리뷰'로 확장되는 흐름을 정확히 포착했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/ra2k1o2pewvd/Agent-Git" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: contrastdata/lakeserve -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 38개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 16.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.31 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;JVM과 무거운 Spark 클러스터 없이 Rust로 Apache Iceberg를 실시간 SQL 쿼리한다&quot; : Lakeserve</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">contrastdata/lakeserve — Spark Connect 프로토콜을 호환하면서 단일 노트북·서버에서 초고속 구동되는 Rust Iceberg SQL 엔진 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">무거운 Spark JVM 오케스트레이션을 Rust 네이티브 서버로 대체하는 Spark Connect 호환 Iceberg 쿼리 엔진</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Rust · Apache Iceberg · Spark Connect Compatible</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  데이터 레이크하우스 표준으로 <code>Apache Iceberg</code>가 자리 잡았지만, 정작 가벼운 탐색적 쿼리나 실시간 분석을 돌리려 해도 무거운 JVM 기반 Spark 클러스터와 막대한 콜드 스타트 비용이 발목을 잡았습니다. <strong><code>contrastdata/lakeserve</code></strong>는 서버 없는 셸 쿼리부터 다중 테라바이트 분산 실행까지 순수 Rust로 처리합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Rust 레이크하우스 엔진]</strong> PySpark / Spark Connect Client &rarr; Lakeserve Rust SQL Server &rarr; Parquet/Iceberg 메타데이터 직접 스캔
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  기존 Spark Connect 클라이언트 코드 수정 없이 백엔드 엔진만 Rust로 갈아끼울 수 있어, 데이터 엔지니어링 인프라의 '탈JVM·저지연' 전환을 가속하고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://contrastdb.com/lakeserve" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 공식 사이트
              </a>
              <a href="https://github.com/contrastdata/lakeserve" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: ethanplusai/designtaste -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 32개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 14.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.27 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 코딩 에이전트의 뻔한 보라색 그라데이션 UI 병을 고치는 무인증 MCP 디자인 레퍼런스&quot; : DesignTaste</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ethanplusai/designtaste — 엄선된 274개+ 웹사이트 레퍼런스 갤러리와 무드보드 ID를 Streamable HTTP MCP로 즉시 제공하는 오픈소스 (MIT)</span>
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
            <h3 class="minor-detail-headline">Cursor·Claude Code·Codex가 UI를 짤 때 API 키 없이 즉시 연결해 시각 레퍼런스를 조회하는 <code>designtaste.wtf</code> MCP</h3>
            <div class="minor-detail-subheadline">MIT · JavaScript (Node 22+) · Streamable HTTP MCP (No Auth) · 274+ Curated Sites</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI에게 랜딩 페이지를 시키면 매번 똑같은 'AI 슬롭' 레이아웃과 카드 UI를 찍어냅니다. <strong><code>ethanplusai/designtaste</code></strong>는 사람이 직접 고른 274개 이상의 웹사이트 레퍼런스를 다크 스튜디오 갤러리로 구축하고, 에이전트가 실시간으로 시각 참조와 무드보드 ID를 꺼내 쓸 수 있는 <strong>무인증(Zero-Auth) Streamable HTTP MCP</strong>를 함께 열었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[에이전트 미학 주입]</strong> Cursor / Claude Code &rarr; <code>designtaste.wtf/mcp/</code> (No Auth) &rarr; 무드보드 ID &amp; 레이아웃 레퍼런스 조회 &rarr; 프론트엔드 생성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  텍스트 프롬프트로 디자인 톤을 구구절절 묘사하는 대신 실제 검증된 사이트 무드보드 ID 하나를 MCP로 넘기는 실무 패턴이 빠르게 확산되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://designtaste.wtf" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 라이브 갤러리 &amp; MCP
              </a>
              <a href="https://github.com/ethanplusai/designtaste" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: VRonGitHub/RustCord -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 87개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.99 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;1 GB 먹는 일렉트론을 버리고 순수 Rust와 OpenGL(egui)로 다시 쓴 네이티브 Discord 클라이언트&quot; : RustCord</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">VRonGitHub/RustCord — 브라우저 엔진 없이 Windows·Linux·macOS에서 즉각 반응하는 초경량 비공식 Rust 클라이언트 (PolyForm Noncommercial)</span>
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
            <h3 class="minor-detail-headline">Chromium 번들 없이 단일 <code>egui</code>·OpenGL 렌더링으로 채팅·음성 채널을 구현한 데스크톱 탈(脫)Electron 프로젝트</h3>
            <div class="minor-detail-subheadline">PolyForm Noncommercial · Rust 1.88+ · egui / OpenGL · Windows / Linux / macOS</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  게임이나 IDE를 돌리는 동안 백그라운드의 Electron 기반 Discord가 수백 MB~1 GB RAM을 점유하는 문제는 오랜 불만거리였습니다. <strong><code>VRonGitHub/RustCord</code></strong>는 웹뷰와 Chromium을 완전히 제거하고 Rust <code>egui</code>와 OpenGL 즉시 모드 GUI 위에서 서버·채널·채팅 UI를 네이티브로 재작성했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[탈Electron 메신저]</strong> Electron/Chromium 제거 &rarr; Rust 비동기 게이트웨이 &rarr; <code>egui</code> + OpenGL 네이티브 렌더링 &rarr; Rencord 확장 지원
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  비공식 클라이언트이므로 Discord 약관 및 상업적 제약(PolyForm Noncommercial) 주의가 필요하지만, 저사양 노트북·게이밍 환경에서 메모리 풋프린트를 극단적으로 줄이려는 수요 덕분에 하루 만에 87스타를 모았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/VRonGitHub/RustCord" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: Ivancastl/opsec-lens -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 72개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.69 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;브라우저 탭마다 C2·쿠키 탈취·난독화 JS·피싱 위험 점수를 로컬에서 실시간 감사한다&quot; : OPSEC Lens</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Ivancastl/opsec-lens — 21종 일관 지문 프리셋·CT 서브도메인·ThreatFox·CVE 매칭을 로컬 실행하는 Chrome MV3 보안 확장 (MIT)</span>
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
            <h3 class="minor-detail-headline">WebRTC IP 유출 차단과 웹셸·지갑 드레이너·<code>document.cookie</code> 도청 감지를 한데 묶은 올인원 OSINT/OPSEC 렌즈</h3>
            <div class="minor-detail-subheadline">MIT · Chrome Manifest V3 · 100% Local Processing · ThreatFox &amp; CIRCL CVE</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  보안 분석가나 OSINT 조사자가 의심 사이트에 접속할 때 핑거프린트 스푸핑, 기술 스택/CVE 조회, 피싱·드레이너 탐지 도구를 따로 띄우는 번거로움을 없앴습니다. <strong><code>Ivancastl/opsec-lens</code></strong>는 21가지 일관 브라우저 지문 프리셋과 WebRTC 유출 방어, <code>ransomware.live</code>·<code>ThreatFox</code>·<code>crt.sh</code> 조회를 사용자가 켠 API에 한해 100% 로컬에서 수행합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[로컬 OPSEC 감시]</strong> 21 Fingerprint Presets + WebRTC Block &rarr; DOM/JS 난독화·쿠키 탈취 스캔 &rarr; CT/CVE/ThreatFox 대조 &rarr; 0~100 위험 점수
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  외부 텔레메트리 수집 없이 텔레그램/디스코드 웹훅 유출, <code>ngrok/cloudflared</code> 터널, LOLbin, 지갑 드레이너까지 탭 배지 하나로 즉시 경고해 보안 연구자들 사이에서 빠르게 공유되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Ivancastl/opsec-lens" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: ArtificialAnalysis/Tokedex -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 56개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.16 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;전 세계 LLM 벤치마크 기관 Artificial Analysis가 직접 내놓은 오픈소스 토큰 라우터&quot; : Tokedex</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ArtificialAnalysis/Tokedex — 모든 모델과 추론 공급자 벤치마크 데이터를 녹여 토큰 비용·지연시간을 최적화하는 통합 게이트웨이 (MIT)</span>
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
            <h3 class="minor-detail-headline">PyPI·crates.io·npm·Docker Hub 전 플랫폼에 동시 배포된 코딩 에이전트 및 멀티 공급자 LLM 통합 라우터</h3>
            <div class="minor-detail-subheadline">MIT · TypeScript / Rust / Python · tokedex.artificialanalysis.ai</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  모델과 API 호스팅 공급자가 수십 곳으로 쪼개지면서, 팀마다 어떤 엔드포인트가 지금 가장 싸고 빠른지 추적하느라 막대한 토큰을 낭비합니다. 독립 벤치마크 표준으로 자리 잡은 Artificial Analysis가 직접 <strong><code>ArtificialAnalysis/Tokedex</code></strong>를 MIT 오픈소스로 공개해 코딩 에이전트와 앱에 단일 인터페이스를 제공합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[벤치마크 기반 라우팅]</strong> Coding Agents / Apps &rarr; Tokedex Gateway (Rust/TS/Py) &rarr; 최적 추론 공급자 자동 분배 &amp; 토큰 계측
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  속도·단가 벤치마크를 가장 많이 축적한 기관이 직접 게이트웨이 코드를 오픈했다는 점에서, 상용 폐쇄형 LLM 프록시 시장의 투명성을 한 단계 끌어올릴 인프라로 주목받습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://tokedex.artificialanalysis.ai" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 공식 문서 보기
              </a>
              <a href="https://github.com/ArtificialAnalysis/Tokedex" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Rex is now available to everyone -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 525점 (200댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.4시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 96.93 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;tmux를 넘어, 에이전트와 인간이 SSH·Tailscale 너머 세션을 로컬처럼 공유하는 차세대 터미널&quot; : <code>Rex</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">superlogical.com — macOS·iOS 네이티브 앱과 Linux/FreeBSD/Windows 서버로 공개 전환(일반 출시 62점 통합)</span>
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
            <h3 class="minor-detail-headline"><code>rex run</code>·<code>rex wait</code>·<code>rex capture</code>와 Lua 스크립팅으로 코딩 에이전트가 원격 터미널을 직접 제어하는 멀티플렉서</h3>
            <div class="minor-detail-subheadline">Superlogical · macOS/iOS Client + Linux/FreeBSD/Windows Server · Agent-Driven CLI</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  원격 서버에서 코딩 에이전트 6개를 동시에 띄워놓고 모바일이나 노트북을 오가면 <code>tmux</code> 세션 관리와 스크롤백 캡처, 알림 연결이 번거롭기 짝이 없습니다. 무료 공개로 전환된 <strong><code>Rex</code></strong>(관련 공지 62점 통합)는 연결이 끊기거나 서버가 재부팅돼도 에이전트 세션을 보존하고, 프로그램이 '작업 중/입력 대기/완료' 상태를 오픈 프로토콜로 직접 알립니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[에이전트 네이티브 멀티플렉서]</strong> macOS/iOS Client &harr; SSH/Tailscale &harr; Rex Server (<code>rex run/wait/capture</code> + 상태 알림 API)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  한 기기에서 텍스트·이미지를 복사해 다른 서버에 붙여넣는 통합 클립보드와 압도적 UX로 525점·200댓글의 호평을 받았으며, 댓글창에서는 "향후 오픈소스 전환과 안드로이드·네이티브 리눅스 클라이언트 출시를 기다린다"는 목소리가 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.superlogical.com/updates/rex-available-to-everyone" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 공식 발표 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50749139" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (200댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: NixOS 26.11 "Zokor" (+ Nixorium) -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 259점 (103댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.4시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 77.20 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;3,348명 기여·73,910 커밋·8,486개 신규 패키지를 실은 선언형 OS의 진격&quot; — NixOS 26.11 <code>Zokor</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">nixos.org — GCC 16·GNOME 51·135개 신규 모듈 탑재 및 오프라인 넷부트 관리 도구 <code>Nixorium</code>(109점) 동반 화제</span>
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
            <h3 class="minor-detail-headline">2027년 6월 말까지 보안 지원을 제공하는 NixOS 26.11 정식 릴리스와 실습실 넷부트 플릿 매니저 <code>Nixorium</code></h3>
            <div class="minor-detail-subheadline">NixOS 26.11 "Zokor" · 73,910 Commits · GCC 16 · GNOME 51 · Nixorium Ecosystem</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  <code>NixOS 26.11 "Zokor"</code>가 3,348명 기여자의 73,910개 커밋을 모아 공개됐습니다. 이번 릴리스에서 Nixpkgs는 <strong>8,486개 신규 패키지</strong>를 추가하고 23,965개 패키지를 갱신했으며, NixOS 자체적으로 135개 모듈·2,276개 설정 옵션과 <strong>GCC 16 · GNOME 51 "A Coruña"</strong>를 품었습니다. 동시에 인터넷 없는 학교 실습실 PC 군집을 넷부트(Netboot)로 관리하는 Go 기반 Show HN <strong><code>giovantenne/nixorium</code></strong>(109점·★181)도 함께 각광받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Nix 생태계 확장]</strong> NixOS 26.11 (+8,486 pkgs · GCC 16) + <code>Nixorium</code> (오프라인 Netboot 실습실 플릿 제어)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 에이전트가 호스트 환경을 망가뜨리기 쉬운 시대에 재현 가능한 OS 상태와 무결점 롤백을 보장하는 NixOS의 위상이 단일 워크스테이션에서 다중 연구실·서버 플릿으로 넓어지고 있습니다. (구 26.05 "Yarara"는 12월 31일 EOL)
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://nixos.org/blog/announcements/2026/nixos-2611/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> NixOS 26.11 발표
              </a>
              <a href="https://github.com/giovantenne/nixorium" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> Nixorium 저장소
              </a>
              <a href="https://news.ycombinator.com/item?id=50751083" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (103댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: How Far Behind Are Open-Weight Models? -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 435점 (354댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.4시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 68.16 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;오픈웨이트 모델은 폐쇄형 프론티어 모델보다 정확히 몇 개월 뒤처져 있는가?&quot; — 세바스찬 라슈카의 2026 결산</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">sebastianraschka.com — 354개 댓글이 증류(Distillation) 방어 기술과 '충분히 좋은 로컬 모델' 임계점을 두고 격돌한 심층 분석</span>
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
            <h3 class="minor-detail-headline">미국·중국 오픈웨이트 리더와 상용 프론티어 간의 3개월 격차, 그리고 증류(Distillation) 공방전 해부</h3>
            <div class="minor-detail-subheadline">Sebastian Raschka · Open-Weight vs Proprietary Frontier Gap · 354 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 연구자 세바스찬 라슈카(Sebastian Raschka)가 2026년 말 기준 공개 가중치 모델과 폐쇄형 선두 모델의 실력 차이를 정량 추적해 공개했습니다. 중국·미국 오픈웨이트 진영이 약 3개월 안팎의 시차로 맹추격하는 가운데, 오늘 공개된 <code>MiniMax-M4</code>와 <code>Prelude 9B</code> 이슈와 맞물려 354개의 뜨거운 댓글이 달렸습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[오픈 vs 폐쇄 역학]</strong> 폐쇄형 프론티어 &rarr; 반증류(Anti-Distillation) 방어벽 vs 오픈웨이트 &rarr; MoE·RL 자체 스케일링 (3개월 격차)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  독자들은 11월부터 본격화된 연구소들의 반증류(Anti-Distillation) 기법이 향후 추격 속도를 늦출 수 있는지, 그리고 "이미 평생 쓸 만큼 충분히 똑똑한 저렴한 오픈 모델 시대가 왔는가"를 두고 열띤 논쟁을 벌였습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 분석 글 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50748168" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (354댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 4: Cloudflare Project Quantum Leap 2027 (+ Day-2 PQC Wave) -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 705점 (392댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 68.31 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;2027년까지 인터넷을 양자내성암호(PQC)로 전면 전환한다&quot; — Cloudflare·OpenAI·Anthropic·Tailscale 동시 집결</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.cloudflare.com — OpenAI·Anthropic 8개사 공동 성명(458점)·Tailscale v1.106 PQC(226점)·OpenSSH PQC(271점)·17년 휴면 비트코인 이동(47점) 일괄 통합</span>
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
            <h3 class="minor-detail-headline">NSA 긴급 권고 24시간 만에 빅테크 8개사 공동 PQC 전환 성명과 Tailscale·OpenSSH·비트코인 생태계까지 뒤흔든 '2일 차 PQC 대이동'</h3>
            <div class="minor-detail-subheadline">Cloudflare Project Quantum Leap · Tailscale v1.106 · OpenSSH PQC · 8-Lab Joint Statement</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  어제 NSA·CISA의 긴급 PQC 권고 직후 24시간 동안 인터넷 인프라 전체가 일제히 움직였습니다. <strong>Cloudflare</strong>는 2027년 100% PQC 전환 로드맵(705점)을 발표했고, <strong>Amazon·Anthropic·Apple·Cloudflare·Google·Microsoft·OpenAI·Oracle 8개사</strong>는 NIST PQC 표준 조기 전환을 지지하는 공동 성명(458점+61점)을 냈습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[PQC 2일 차 연쇄 파장]</strong> NSA 경고 &rarr; Cloudflare 2027 로드맵 + 빅테크 8사 공동 성명 + Tailscale v1.106 PQC(226점) + OpenSSH PQC(271점)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  같은 날 <strong>Tailscale v1.106</strong>은 Noise 핸드셰이크에 PQC 키 교환(226점)을 전격 도입했고, <strong>OpenSSH</strong> PQC 문서(271점)와 17년간 잠들어 있던 사토시 시대 비트코인 지갑 4개가 각 50 BTC를 이동한 소식(47점)까지 겹쳤습니다. 한편 HN에서는 매튜 프린스 CEO의 X 경고와 Cloudflare 주가 +11% 급등을 두고 "공포 마케팅 vs Y2K급 실질 전환" 공방(392댓글)이 벌어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.cloudflare.com/project-quantum-leap/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> Cloudflare 로드맵
              </a>
              <a href="https://tailscale.com/blog/pqc-key-exchange" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> Tailscale v1.106
              </a>
              <a href="https://news.ycombinator.com/item?id=50744609" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (392댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 5: Agent Harnesses Need Their eBPF -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 280점 (81댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.87 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;리눅스 커널에 eBPF가 있듯, AI 에이전트 하네스에도 안전한 프로그래밍 가능 훅 계층이 필요하다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ut-infraai.github.io — 정적 셸 스크립트 훅을 넘어 하네스 내부 상태를 안전하게 검증·확장하는 <code>ext</code> 레이어 제안</span>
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
            <h3 class="minor-detail-headline">에이전트가 스스로 작업 하네스의 가드레일·검증 로직을 안전하게 확장하게 만드는 <code>ext</code> 런타임 개념</h3>
            <div class="minor-detail-subheadline">InfraAI &amp; LDOS · Agent Harness Extensibility · Sandboxed Policy Hooks</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘날 코딩 에이전트 하네스를 제어할 때는 주로 느리고 취성 높은 JSON/셸 스크립트 훅이나 거대한 프롬프트 규칙에 의존합니다. 텍사스대(UT) InfraAI &amp; LDOS 연구진은 리눅스 커널을 안전하게 확장한 <code>eBPF</code>의 철학을 에이전트 루프에 이식한 <strong><code>ext</code></strong> 레이어를 제안했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[하네스 커널화]</strong> Agent Loop (Tool/Context) &rarr; Verifier 검증 <code>ext</code> Hook &rarr; 정책 위반 차단·메트릭 수집
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  댓글창에서는 "고전 계획(Classical Planning)과 SMT 제약 검증을 프로덕션 하네스에 이미 2년째 쓰고 있다"거나 "폐쇄형 클로드를 연구 대상으로 삼기보다 오픈 하네스 위에 구현해야 한다"는 날카로운 피드백이 오가며 하네스 공학의 표준화 논의를 촉발했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 논문·블로그 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50740535" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (81댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 6: Show HN: HyScribe (Rust drop-in for WordPress) -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 88점 (74댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 8.55 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;PHP 런타임 없이 기존 워드프레스 DB·<code>wp-content</code>를 그대로 띄우는 Rust 드롭인 대체재&quot; : HyScribe</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">hyscaler/HyScribe — PHP2Shell 취약점 사태 이후 스키마 마이그레이션 없이 안전 교체·되돌리기 가능한 단일 Rust 바이너리 (AGPL-3.0)</span>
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
            <h3 class="minor-detail-headline">기존 WordPress 데이터베이스와 URL 구조를 유지한 채 PHP 런타임을 Rust와 샌드박스 플러그인으로 교체하는 실험</h3>
            <div class="minor-detail-subheadline">AGPL-3.0 · Rust · ★172 · Zero-Migration WordPress Drop-In</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  2026년 10월 발생한 <code>PHP2Shell</code> 원격 코드 실행 사태와 함께 "신규 웹사이트 중 WordPress 점유율이 22%까지 하락했다"는 보고(HN 43점)가 나오며 레거시 WordPress의 보안 부채가 화두로 올랐습니다. <strong><code>hyscaler/HyScribe</code></strong>는 기존 DB 스키마를 건드리지 않아 언제든 PHP WordPress로 롤백할 수 있는 단일 Rust 서빙 바이너리를 지향합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[무이관 런타임 교체]</strong> Existing WP MySQL + <code>wp-content</code> &rarr; <code>hyscribe</code> 단일 Rust 프로세스 (PHP 제거 · 언제든 롤백 가능)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  아직 비프로덕션 초기 단계이며 HN 74댓글에서는 "워드프레스의 진짜 해자는 PHP 플러그인 생태계이므로 드롭인 호환이 난제"라는 현실론과 "정적·기본 블로그 사이트의 보안 패치 지옥을 끊을 흥미로운 시도"라는 평가가 교차했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/hyscaler/HyScribe" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50744619" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (74댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 7: Steve Yegge's Agentic Coding Factory -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 328점 (416댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 24.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 13.18 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;1년간의 시행착오 끝에 내 AI 코딩 공장이 마침내 매끄럽게 돌아간다&quot; — 스티브 예게의 선언과 416댓글 격론</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Steve Yegge — 다중 에이전트 '소프트웨어 팩토리'의 자동화 성취를 자축한 글이 엔지니어링 품질·번아웃 논쟁을 부르다</span>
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
            <h3 class="minor-detail-headline">자율 코딩 파이프라인의 생산성 폭발인가, 유지보수 불가능한 추상화의 양산인가 — HN 최다 댓글 토론</h3>
            <div class="minor-detail-subheadline">Steve Yegge · Multi-Agent Software Factory · 416 Comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  구글·아마존 베테랑이자 Gas Town·Beads 등 멀티 에이전트 오케스트레이션 실험을 주도해 온 스티브 예게가 "1년간의 튜닝 끝에 에이전트 공장이 마침내 매끄럽게 가동되기 시작했다"고 선언하자, 해커뉴스에서는 단숨에 416개의 댓글이 쏟아지며 올해 가장 치열한 개발 문화 논쟁이 벌어졌습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[팩토리 논쟁]</strong> 자율 멀티에이전트 코드 공장(속도·규모 극대화) vs 인간 이해도·코드 유지보수성 상실 우려
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  찬성파는 개인이 소규모 팀 산출물을 내는 시대를 강조한 반면, 비판파는 "동료가 이해할 수 없는 거대한 자동 생성 코드베이스는 결국 엔지니어링 부채가 된다"고 맞서며 2026년 말 시니어 개발자들의 가장 큰 고민거리를 드러냈습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://twitter.com/Steve_Yegge/status/2127977854944288923" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 포스트 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50736864" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (416댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 8: Zig gets improved float parser/formatter -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 271점 (64댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 9.66 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;부동소수점 파싱과 포매팅을 단일 수학적 프리미티브로 통합해 정밀도와 속도를 끌어올린 Zig 표준 라이브러리&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">codeberg.org/ziglang — 64비트·128비트 이중 백엔드 <code>fp</code> 엔진으로 <code>zmij</code>·기존 구현을 대체한 PR #37793</span>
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
            <h3 class="minor-detail-headline">파서와 포매터가 동일한 <code>fp</code> 프리미티브를 공유하도록 재설계해 코드 크기와 벤치마크 성능을 동시 개선한 시스템 PR</h3>
            <div class="minor-detail-subheadline">Zig Language (Codeberg) · PR #37793 · 64-bit &amp; 128-bit Float Engine</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  부동소수점 숫자를 문자열로 바꾸고(Formatting) 다시 숫자로 읽는(Parsing) 작업은 JSON 직렬화·컴파일러·DB 성능의 핵심 병목이지만 두 경로가 서로 다른 거대한 룩업 테이블을 쓰는 경우가 많았습니다. Zig PR #37793은 64비트 이하와 128비트 엔진을 깔끔히 나눈 통합 <code>fp</code> 프리미티브를 도입해 양쪽 경로를 일원화했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[통합 부동소수점 코어]</strong> Shared <code>fp</code> Primitives &rarr; ≤64-bit Fast Engine / &gt;64-bit 128-bit Engine &rarr; Parse &amp; Format 공용
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 뉴스가 도배된 피드 속에서 저수준 시스템 언어의 정갈한 알고리즘 PR(Codeberg 호스팅)이 271점을 얻으며, 파운데이션 수학 루틴의 단순화와 유지보수성이 여전히 개발자들의 가장 순수한 관심사임을 입증했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://codeberg.org/ziglang/zig/pulls/37793" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> Codeberg PR #37793
              </a>
              <a href="https://news.ycombinator.com/item?id=50733624" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (64댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 9: Amber Eye (Slay the Spire AlphaZero) -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 253점 (114댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 9.00 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;데스크톱 1대로 1,380만 판을 자가 대국해 슬레이 더 스파이어 A20H 승률 90%를 찍다&quot; : Amber Eye</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">8e9f.github.io/amber_eye — 게임 규칙 사전 지식 없이 AlphaZero 기법으로 1달 만에 19연승·최상위권 전략을 재발견한 AI 엔진</span>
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
            <h3 class="minor-detail-headline">불완전 정보·확률성 카드 덱빌딩 게임에서 인간 프로와 전혀 다른 매크로 전략을 찾아낸 트랜스포머 기반 MCTS 엔진</h3>
            <div class="minor-detail-subheadline">AlphaZero-style RL · 13.8M Self-Play Games · 90/100 Ironclad A20H Win Rate</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  바둑·체스와 달리 <em>슬레이 더 스파이어(Slay the Spire)</em>는 무작위 카드 드로우, 유물 조합, 장기 자원 관리가 얽힌 불완전 정보 게임이라 전통적 탐색이 극도로 어렵습니다. <strong><code>Amber Eye</code></strong>는 저자의 개인 데스크톱 컴퓨터 1대에서 한 달간 <strong>약 1,380만 판</strong>을 자가 학습시켜 최고 난이도 Ironclad A20H 100판 중 <strong>90승(최대 19연승)</strong>을 달성했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[자가 대국 RL]</strong> 콤팩트 게임 시뮬레이터 &rarr; 13.8M판 AlphaZero MCTS 탐색 &rarr; 미시/거시 트랜스포머 가치·정책 헤드 &rarr; A20H 90% 승률
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  '팽이(Unceasing Top)'나 3장의 '무모한 돌진(Reckless Charge)' 루프 등 인간 고수들과 사뭇 다른 기발한 승리 루트를 스스로 터득했으며, 100판 리플레이 로그 전체와 상태 압축·탐색 최적화 기법을 아낌없이 공개해 극찬을 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://8e9f.github.io/amber_eye/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 아키텍처·리플레이 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50733552" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (114댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
