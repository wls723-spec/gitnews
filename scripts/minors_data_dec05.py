# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-05 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 4일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: lxe/ferrite -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 45개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 5.98 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;레거시 x86 찌꺼기를 덜어내고 Sway·curl·rustc가 그대로 도는 2.5만 줄 Rust 커널&quot; : Ferrite</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">lxe/ferrite — x86-64-v3와 리눅스 ABI를 스크래치부터 구현해 자체 커널 빌드까지 자급자족(Self-hosting)하는 <code>no_std</code> OS 커널</span>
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
            <h3 class="minor-detail-headline"><code>zsh</code>·<code>curl</code>·<code>Sway 1.12</code>·<code>rustc/cargo</code>까지 수정 없이 구동하는 x86_64 리눅스 ABI 호환 Rust 커널</h3>
            <div class="minor-detail-subheadline">Rust (no_std) · ~25k LOC · x86-64-v3 · UEFI + Tickless x2APIC · Self-Hosting</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  취미용 OS 커널은 보통 셸 프롬프트나 간단한 데모에서 멈추지만, <strong><code>lxe/ferrite</code></strong>는 <code>x86_64-unknown-linux-gnu</code>·<code>musl</code> 바이너리 호환성을 정조준해 수정 없는 리눅스 유저스페이스(<code>Sway</code>, <code>kitty</code>, <code>btop</code>, <code>Mesa llvmpipe</code>, <code>cargo</code>)를 부팅해 내며 공개 직후 주목받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[모던 x86-64-v3 커널]</strong> UEFI Boot &rarr; x2APIC·TSC-deadline 틱리스 &rarr; vDSO·Zero-bounce Runqueue &rarr; Stock Linux ELF (Sway/rustc)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  i386·8259 PIC·PIT 틱 등 수십 년 된 레거시 호환을 과감히 버리고 1GiB 다이렉트 맵, SMEP/SMAP, P-코어/E-코어 하이브리드 스케줄링(<code>CPUID 0x1A</code>)만 2만 5천 줄의 <code>no_std</code> Rust로 압축해 커널 스스로 릴리스 커널을 컴파일하는 셀프 호스팅까지 달성했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/lxe/ferrite" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: algebrainx/ml-hygiene -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 23개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 8.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.86 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;1주일짜리 허위 학습 결과를 막는 의존성 제로 단일 파일 ML 정적 린터&quot; : ml-hygiene</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">algebrainx/ml-hygiene — 데이터 누수·시드 미고정·노트북 출력 커밋·하드코딩 시크릿까지 13종 규칙으로 0~100점 감사 (MIT)</span>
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
            <h3 class="minor-detail-headline">Python 표준 라이브러리만으로 <code>.py</code>·<code>.ipynb</code>·<code>requirements.txt</code>의 재현성 결함과 데이터 누수를 즉석 탐지하는 린터</h3>
            <div class="minor-detail-subheadline">MIT License · Python 3.8+ Stdlib Only · 13 Hygiene Checks · JSON &amp; CI Exit Codes</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  에이전트가 작성한 ML 실험 코드가 늘어나면서, <code>requirements.txt</code> 버전 미고정(<code>MLH-007</code>), 주피터 노트북 셀 출력 커밋(<code>MLH-009</code>), 시크릿 키 노출(<code>MLH-012</code>), 학습/테스트 분할 전 스케일링 같은 '조용한 데이터 누수'를 CI에서 빠르게 걸러낼 도구 수요가 커졌습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[단일 파일 ML 감사]</strong> <code>python mlhygiene.py .</code> &rarr; AST·노트북·의존성 13종 스캔 &rarr; <code>file:line</code> 수정안 &amp; 0~100 위생 점수
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  별도 패키지 설치 없이 <code>mlhygiene.py</code> 파일 하나만 복사해 CI 파이프라인이나 에이전트 pre-commit 훅에 넣으면 JSON 리포트와 종료 코드를 즉시 반환해 실험 재현성을 지켜줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/algebrainx/ml-hygiene" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: Steller-Base/soroban-guard -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 10개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.11 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;외부 크레이트 의존성 없이 Stellar Soroban 스마트 컨트랙트 보안 취약점을 스캔한다&quot; : soroban-guard</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Steller-Base/soroban-guard — 권한 검사 누락·정수 오버플로·스토리지 만료 위험을 SARIF·JSON으로 출력하는 Rust 정적 분석기 (MIT)</span>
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
            <h3 class="minor-detail-headline">수초 만에 빌드되어 매 커밋마다 Soroban 컨트랙트의 치명적 자산 유출 패턴을 차단하는 초경량 보안 린터</h3>
            <div class="minor-detail-subheadline">MIT License · Rust Zero Dependencies · Text / JSON / SARIF Output</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Stellar의 Rust 기반 스마트 컨트랙트 플랫폼 Soroban에서 권한 인증(<code>require_auth</code>) 누락, 미검사 정수 연산, TTL 스토리지 소멸 버그는 즉시 자금 동결이나 탈취로 이어집니다. <strong><code>soroban-guard</code></strong>는 서드파티 크레이트 의존성 없이 작성되어 초고속 컴파일과 CI/GitHub Code Scanning(<code>SARIF</code>) 연동을 제공합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[제로 의존성 컨트랙트 감사]</strong> Rust Crate 입력 &rarr; <code>soroban-guard</code> 규칙 엔진 &rarr; SARIF/JSON 경고 &amp; CI Fail-Gate
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 코딩 에이전트가 작성한 Web3/핀테크 컨트랙트를 배포 전 자동 검증하는 경량 가드레일로, 무거운 심볼릭 실행기 없이도 1차 방어선을 촘촘히 세워줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Steller-Base/soroban-guard" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: DimitriFourny/vibeOS -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 306개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.15 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;나흘 만에 LLM 에이전트들이 25.9만 줄 Rust로 GUI 데스크톱·TLS 1.3·SSH-2 OS를 혼자 짜다&quot; : vibeOS</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">DimitriFourny/vibeOS — 서드파티 크레이트 0개·739KiB 커널·10ms 부팅·11MiB 아이들 RAM의 ARM64 Rust OS 실험 (MIT)</span>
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
            <h3 class="minor-detail-headline">Claude Opus 5.5 워커와 코디네이터가 QEMU 검증을 돌며 4일 만에 완성한 제로 의존성 ARM64 운영체제</h3>
            <div class="minor-detail-subheadline">MIT License · 259k LOC Rust (0 External Crates) · 739 KiB Kernel · 10 ms Boot · 42 Programs</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  인간은 오직 방향만 정하고 단 한 줄의 코드도 직접 타이핑하지 않은 채, 멀티 에이전트가 11월 30일~12월 3일 나흘 동안 작성한 ARM64 OS가 <strong>★306</strong>을 넘기며 GH 10~20h 구간 1위를 차지했습니다. 외부 크레이트 0개(오직 <code>core</code>·<code>alloc</code>)로 커널(34k줄)·라이브러리(141k줄)·프로그램 42종(68k줄)까지 총 <strong>25.9만 줄</strong>을 구축했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[AI 자력 OS 아키텍처]</strong> SMP W^X 커널(739KiB) &rarr; CoW 파일시스템 &amp; IPv4/TLS 1.3/SSH-2 &rarr; 데미지 추적 GUI 컴포지터 (10ms 부팅)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  Wycheproof·NIST CAVP 테스트 벡터를 통과한 상수 시간 암호(ChaCha20-Poly1305·X25519·Ed25519), OpenSSH 클라이언트로 접속 가능한 SSH-2 서버, TrueType 폰트 래스터라이저와 터미널·시스템 모니터까지 <strong>아이들 RAM 11MiB</strong>로 구동되며 LLM 에이전트 시스템 공학의 새 이정표를 세웠습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/DimitriFourny/vibeOS" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: shadcn/laravel-starter-kits -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 98개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 9.31 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Laravel PHP는 물론 Laravel Rust·Laravel Go까지 shadcn UI SDK로 한 번에 세팅한다&quot; : laravel-starter-kits</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">shadcn/laravel-starter-kits — React·Vue·Svelte 프론트엔드를 PHP/Rust/Go 백엔드 스타터에 즉시 이식하는 공식 레지스트리 (MIT)</span>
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
            <h3 class="minor-detail-headline">어제 공개된 <code>Laravel Go</code>·<code>Laravel Rust</code> 템플릿에 <code>npx shadcn add</code> 한 줄로 UI SDK 컴포넌트를 얹는 스타터 모음</h3>
            <div class="minor-detail-subheadline">MIT License · TypeScript / React / Vue / Svelte · PHP &amp; Rust &amp; Go Backends</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Laravel이 PHP를 넘어 Go와 Rust 백엔드 영역으로 확장하자마자, UI 생태계의 표준 <code>shadcn</code>이 곧바로 <code>php-react</code>·<code>php-vue</code>·<code>php-svelte</code>·<code>rust-react</code>·<code>go-react</code> 5종 스타터 키트를 공개해 하루도 안 돼 ★98을 끌어모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[크로스 백엔드 UI 레지스트리]</strong> <code>laravel new --go/--rust</code> &rarr; <code>npx shadcn add shadcn/laravel-starter-kits/go-react</code> &rarr; UI SDK 자동 주입
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  백엔드 언어가 PHP에서 Go·Rust로 바뀌더라도 프론트엔드 컴포넌트 계층(<code>resources/js/components/ui</code>)과 테마 CSS 토큰은 동일한 디자인 시스템으로 유지되는 풀스택 표준화가 가속화되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/shadcn/laravel-starter-kits" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: frontier-ai-next/ESpaDa -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 38개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.39 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;인터넷 1인칭 영상에서 로봇 VLA 학습용 공간 좌표·QA 데이터를 자동 추출한다&quot; : ESpaDa</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">frontier-ai-next/ESpaDa — RGB 프레임을 바운딩 박스·포인팅 픽셀·공간 추론 VQA 쌍으로 변환해 VLM-to-VLA 전이를 실증한 오픈 파이프라인 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">물리적 로봇 텔레오퍼레이션 없이 일반 웹 1인칭 영상(Ego)으로 시각-언어-행동(VLA) 공간 감각을 훈련하는 파이프라인</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Python / PyTorch / CUDA Docker · Spatial Grounding &amp; VLM-to-VLA Transfer</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  로보틱스 VLA(Vision-Language-Action) 모델의 최대 병목은 실제 로봇 팔로 수집한 공간 조작 데이터 부족입니다. <strong><code>ESpaDa</code></strong>는 1024×1024 일반 RGB 프레임에서 객체 박스, 정밀 포인팅 픽셀 좌표, 상대 위치 질문-답변 쌍을 자동 라벨링하는 Docker GPU 파이프라인과 전이 학습 노트북을 <strong>Apache-2.0</strong>으로 공개했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[인터넷 영상 → 공간 VQA]</strong> 1인칭 RGB 프레임 &rarr; CUDA 주석 파이프라인(박스·픽셀 포인트·캡션) &rarr; VLM-to-VLA 전이 학습
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  로봇 하드웨어가 없는 연구팀도 대규모 웹 비디오를 공간 추론 데이터셋(<code>ESpaDa-Ego</code>)으로 변환해 Embodied AI 모델의 사물 위치 파악 정확도를 끌어올릴 수 있는 실용적 출발점을 제공합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/frontier-ai-next/ESpaDa" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: xikhar/pixelcore -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 239개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 10.87 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;스프라이트 시트 복붙 없이 깊이·조명 연산자로 살아 숨 쉬는 픽셀아트를 짜는 에이전트 스킬&quot; : pixelcore</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">xikhar/pixelcore — 3점 조명·접촉 그림자·레이어 평면 프리미티브를 코드로 합성해 루프 애니메이션을 생성하는 스킬 (MIT)</span>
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
            <h3 class="minor-detail-headline">확산 모델의 뭉개진 픽셀 대신 깊이 평면·재질·광원 연산자로 선명한 게임·필름 루프를 생성하는 에이전트 엔진</h3>
            <div class="minor-detail-subheadline">MIT License · JavaScript · Depth Planes &amp; Light Operators · Agent Skill</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  이미지 생성 AI로 픽셀아트를 뽑으면 그리드가 어긋나거나 프레임 간 일관성이 무너지기 일쑤입니다. <strong><code>xikhar/pixelcore</code></strong>는 AI 에이전트가 픽셀 그리드 위에서 <strong>깊이 평면, 재질, 키/필/램프 광원, 반사·헤이즈·그림자 연산자</strong>를 직접 조합해 매끄러운 6초 루프 씬까지 코드로 렌더링하도록 설계해 하루 만에 ★239를 모았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[절차적 픽셀 조명 파이프라인]</strong> 프롬프트/스케치 &rarr; 에이전트 스킬(깊이 평면 + 재질 + 광원 연산자) &rarr; 무손실 픽셀 루프 GIF/시트
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  1인 인디 게임 개발자와 AI 게임 스튜디오가 임의 해상도와 종횡비에서 재현 가능하고 수정하기 쉬운 살아있는 픽셀 아트 에셋을 즉시 뽑아내는 새로운 표준 스킬로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/xikhar/pixelcore" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: igorsyrbu/openboard -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 52개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.30 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;클라우드·계정 없이 3.6MB Swift 바이너리 하나로 AI 에이전트와 협업하는 칸반 보드&quot; : OpenBoard</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">igorsyrbu/openboard — 아이들 CPU 0.03%·RAM 45MB, 로컬 단일 파일 + CLI 에이전트 연동 네이티브 macOS 프로젝트 매니저 (MIT)</span>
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
            <h3 class="minor-detail-headline">무거운 Electron 기반 Linear·Jira 대신 단일 로컬 JSON/파일과 에이전트 커맨드를 결합한 초경량 네이티브 보드</h3>
            <div class="minor-detail-subheadline">MIT License · Swift / macOS Native · 3.6 MB App · 0.03% Idle CPU · Agent Command</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  개인 프로젝트나 소규모 실험에서 1인 개발자가 SaaS 구독과 로그인 벽에 갇히기 싫어하는 흐름을 정확히 파고들었습니다. M1 Mac 실측 기준 앱 크기 <strong>3.6MB</strong>, 대기 CPU <strong>0.03%</strong>, RAM <strong>45MB</strong>로 돌아가면서도 <code>WEB-12</code> 형식 ID, 칸반/리스트 전환, 키보드 단축키(<code>⌘↩</code> 완료)와 내장 AI 에이전트 명령을 제공합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[로컬 퍼스트 1인 칸반]</strong> 단일 로컬 파일(JSON 내보내기) &harr; Swift 네이티브 UI (3.6MB) &harr; AI 에이전트 CLI 태스크 연동
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  로컬 코딩 에이전트들이 읽고 쓰기 쉬운 파일 중심 이슈 트래커와 초고속 네이티브 UI가 결합될 때 생산성이 얼마나 쾌적해지는지 보여주는 모범 사례입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://igorsyrbu.github.io/openboard/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> 공식 페이지
              </a>
              <a href="https://github.com/igorsyrbu/openboard" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: Learnmore-smart/software-craft-glossary -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 31개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.33 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;코요테 타임·히트스톱·낙관적 UI·선형성까지 159개 장인 어휘를 AI 에이전트에 주입하다&quot; : software-craft-glossary</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Learnmore-smart/software-craft-glossary — UX 손맛·분산 시스템·복원력 트레이드오프를 압축 어휘로 정리한 에이전트 스킬 (MIT)</span>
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
            <h3 class="minor-detail-headline">모호한 "왜 느리게 느껴지지?" 대신 정확한 159개 엔지니어링 개념어로 에이전트 설계 품질을 끌어올리는 스킬북</h3>
            <div class="minor-detail-subheadline">MIT License · 159 Named Concepts · UX Feel / Resilience / Distributed Systems · Agent Skill</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI에게 "부드러운 UI 짜줘"라고 말하면 밋밋한 기본값을 내놓지만, <em>"낙관적 UI(Optimistic UI)와 히트스톱, 선형성(Linearizability) 보장 범위를 구분해 적용해"</em>라고 지시하면 결과물이 달라집니다. <strong><code>software-craft-glossary</code></strong>는 X에서 화제가 된 12개 개념을 UX·성능·분산 시스템·제품 진화 영역의 <strong>159개 어휘집과 Devin 호환 스킬</strong>로 확장했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[설계 어휘 압축 스킬]</strong> 159개 정밀 개념(UX·내결함성·일관성) &rarr; 코딩 에이전트 컨텍스트 주입 &rarr; 트레이드오프 기반 구현 선택
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  프롬프트 엔지니어링이 단순 문장 다듬기에서 '검증된 소프트웨어 공학 명명 체계(Taxonomy)'를 에이전트 스킬로 표준화하는 단계로 진화하고 있음을 잘 보여줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Learnmore-smart/software-craft-glossary" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: ECC P-256 Broken Mystery & Chrome/Tailscale PQC Wave (Clustered) -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 651점 (463댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 96.27 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;슈나이어 'ECC P-256 깨졌다는 신뢰할 소식'·크롬 P-256 CA 퇴출·AI의 2015년 NSA 공격 재발견설&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">an.dywa.ng &amp; schneier.com — 256비트 타원곡선 비상 경보에 슈나이어(126점)·크롬 2027년 P-256 차단(497점)·Tailscale v1.106 PQC(499점)·Got PQC?(287점) 클러스터 통합</span>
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
            <h3 class="minor-detail-headline">AI가 2015년 NSA CNSA 1.0이 P-256을 몰래 뺐던 바로 그 ECC 취약점을 재발견했다는 가설과 브라우저·VPN 긴급 전환 파장</h3>
            <div class="minor-detail-subheadline">ECC P-256 / Curve25519 Crisis · Bruce Schneier Update · Chrome March 15, 2027 Cutoff · Tailscale v1.106 PQC</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘 HN 1위를 점령한 <code>an.dywa.ng/ecc.html</code>(651점·463댓글)은 NSA가 2015년 CNSA 1.0 발표 때 유독 <code>P-256</code>만 퇴출하고 <code>P-384</code>와 구형 <code>RSA-3072</code>를 살려뒀던 미스터리를 짚으며, 프론티어 AI가 그 256비트 타원곡선 공격법을 독립 재현하자 NSA가 더 이상 기밀로 묵힐 수 없어 경보를 울렸다는 분석을 내놓았습니다. 직후 보안 거장 <strong>브루스 슈나이어</strong> 역시 블로그 추신(126점·94점/h)에 <em>"신뢰할 만한 소식통으로부터 ECC P-256이 깨졌다는 이야기를 방금 들었다. OpenAI도 연구진에게 암호 연구 중단을 지시했다"</em>고 폭탄 증언을 덧붙였습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[파생 인프라 총집결]</strong> Chrome 보안팀(2027.3.15 P-256 CA 신뢰 중단 · 497점) &rarr; Tailscale v1.106 하이브리드 PQC 키교환(499점) &rarr; <code>gotpqc.com</code> 점검기(287점)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  Google Chrome 보안팀이 <strong>2027년 3월 15일</strong>부터 ECDSA P-256 루트/중간 CA 체인을 전면 불신(전체 화면 경고)하겠다고 공식 못 박고, Tailscale v1.106이 X25519+ML-KEM 하이브리드 PQC 키 교환을 배포하며, 오픈소스 <code>gotpqc.com</code> 도메인 검사기까지 동시 쇄도하는 등 전 인터넷 TLS·VPN 스택의 '탈(脫) 256비트 ECC' 이주가 현실화됐습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://an.dywa.ng/ecc.html" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 분석 (an.dywa.ng)
              </a>
              <a href="https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="shield" class="minor-icon"></i> 슈나이어 블로그
              </a>
              <a href="https://blog.google/security/keeping-https-connections-safe-in-chrome/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> Chrome 공지
              </a>
              <a href="https://news.ycombinator.com/item?id=50762585" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (463댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: CleanYourTV -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 324점 (125댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 46.13 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;루팅도 삭제도 없이 명령어 한 줄로 안드로이드·구글 TV 광고와 블로트웨어를 끄다&quot; — CleanYourTV</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">cleanyour.tv — 147개 브랜드 440여 종 TV 검증, 언제든 원클릭 원복 가능한 오픈소스 TV 클리닝 런처 (GitHub ★63k+)</span>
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
            <h3 class="minor-detail-headline">고가의 스마트 TV 화면을 점령한 광고 배너와 추적 앱을 Wi-Fi ADB 디버깅으로 비활성화해 깔끔한 런처로 되돌리는 프로젝트</h3>
            <div class="minor-detail-subheadline">Android TV &amp; Google TV · No Root · Reversible Disable · 440+ TV Models Tested</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  수백만 원짜리 TV를 사도 홈 화면 절반을 광고와 스폰서 추천이 차지하는 현실에 지친 사용자들이 열광하며 오늘 HN 324점을 기록했습니다. 루팅 없이 TV 설정에서 Wi-Fi 디버깅만 켜면 코딩 어시스턴트나 간단한 CLI가 광고·블로트웨어 패키지를 비활성화(삭제가 아님)하고 경량 런처를 올려줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[비파괴 TV 정화]</strong> TV Wi-Fi 디버깅 ON &rarr; ADB 패키지 비활성화 + 경량 런처 적용 &rarr; 광고 제로(명령 1줄로 즉시 복구)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  Sony·Philips·TCL 등 147개 제조사 440여 개 모델 호환 DB가 커뮤니티 PR 봇을 통해 매시간 갱신되고 있으며, 사용자 하드웨어 소유권을 되찾는 대표적 소비자 오픈소스 도구로 자리 잡았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://cleanyour.tv" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="globe" class="minor-icon"></i> CleanYourTV 공식 사이트
              </a>
              <a href="https://news.ycombinator.com/item?id=50762368" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (125댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: Darling: Steam, WebKit and the Road to Mac OS 9 -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 99점 (17댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 23.04 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;리눅스용 macOS 호환 레이어 Darling, 마침내 Steam(CEF)·Apple WebKit·Finder까지 띄우다&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.darlinghq.org — x86-64·ARM64 동시 Steam 구동, Carbon/Mac OS 9 에라 애플리케이션까지 확장 로드맵 공개</span>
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
            <h3 class="minor-detail-headline">Wine이 Windows 앱을 돌리듯 리눅스 커널 위에서 macOS 바이너리를 직접 실행하는 Darling의 굵직한 GUI 이정표</h3>
            <div class="minor-detail-subheadline">macOS Translation Layer on Linux · Steam / CEF on Wayland · Carbon &amp; PowerPC / Mac OS 9</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  macOS용 Steam 클라이언트를 실행한다는 건 단순 앱 하나가 아니라 멀티프로세스 IPC, GPU 가속 렌더링, 공유 메모리, 방대한 Cocoa/AppKit API를 요구하는 Chromium Embedded Framework(CEF) 전체를 돌린다는 뜻입니다. 창립자 Luboš Doležel은 x86-64와 ARM64 모두에서 Steam과 VLC·Cuphead·Age of Empires II, 자체 Finder·System Preferences, Apple WebKit까지 구동을 달성했다고 발표했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Mach-O → Linux 호환 스택]</strong> macOS App (Steam/CEF·WebKit·Carbon) &rarr; Darling 프레임워크 &amp; Mach IPC &rarr; Linux Kernel / Wayland
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  한때 셸 CLI 실행에 머물던 Darling이 Wayland 위에서 CEF와 Apple WebKit을 소화할 만큼 성숙해졌으며, 앞으로 PowerPC 에뮬레이션과 클래식 Mac OS 9 시대 앱 보존까지 아우르는 청사진을 제시해 시스템 개발자들의 응원을 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.darlinghq.org/2026/12/03/steam-webkit-and-the-road-to-mac-os-9/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 개발 블로그 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50764816" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (17댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: How I almost found the eMudhra d=4 Private Key -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 338점 (65댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 13.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 25.02 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;웹 신뢰 인증기관(CA)의 ECDSA 개인키가 숫자 4였다 — 1년 전 내가 놓친 <code>badkeys</code> 이슈의 비화&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.hboeck.de — eMudhra 발급 인증서 다수가 1바이트 이하 취약 개인키(<code>d=4</code>)를 썼던 사상 초유 WebPKI 사고 해부</span>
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
            <h3 class="minor-detail-headline">브라우저가 신뢰하는 WebPKI 중간 CA 개인키가 단 1바이트 정수였던 역대급 사고와 정적 키 감사 도구 <code>badkeys</code>의 교훈</h3>
            <div class="minor-detail-subheadline">WebPKI CA Compromise · ECDSA P-384 Small Private Key (d=4) · badkeys Audit</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  최근 인증기관(CA) eMudhra의 여러 발급용 <code>P-384</code> ECDSA 인증서 개인키가 무려 <code>d=4</code> 및 1바이트 이내의 아주 작은 정수였다는 충격적 사고가 밝혀졌습니다. 암호 보안 연구자 하노 뵈크(Hanno Böck)는 1년 전(2025년 11월) Theo Buehler가 자신의 키 검사기 <code>badkeys</code> 이슈 트래커에 <em>"작은 정수 EC 개인키를 검사하자"</em>고 제안했을 때 이를 대수롭지 않게 넘겨 11개월 앞서 이 재앙을 막을 기회를 놓쳤던 회고록을 공개했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[ECDSA 작은 개인키 취약점]</strong> 정상 난수 384비트 대신 <code>d = 4</code> (또는 &lt;256) 생성 &rarr; 공개키 <code>4×G</code> 대조만으로 누구든 CA 개인키 즉시 복원
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  아무리 강력한 P-384 곡선을 써도 난수 생성기나 HSM 서명 버그로 <code>d</code> 값이 작아지면 공개키를 몇 번만 더해봐도 개인키가 뚫린다는 점, 그리고 오픈소스 보안 스캐너가 "설마 이런 버그가 있겠어?"라는 가정을 버려야 한다는 뼈아픈 교훈을 남겼습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> Hanno 블로그 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50758376" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (65댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: An OS with no threads: The Actor Model -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 275점 (141댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 13.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 20.84 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;공유 메모리와 스레드·락을 OS 설계에서 아예 추방하다&quot; — 액터 모델 기반 Rust 커널 <code>DbgOS</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">timdbg.com — 전직 하이퍼바이저·디버거 엔지니어가 1973년 액터 모델(메시지 패싱·메일박스)을 OS 동시성 기본 단위로 삼은 설계기</span>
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
            <h3 class="minor-detail-headline">뮤텍스·교착 상태·데이터 레이스의 온상인 공유 스레드 대신 순수 비동기 메시지 패싱 액터로 구축한 OS 동시성</h3>
            <div class="minor-detail-subheadline">Rust OS Design · Actor Model (1973 Hewitt/Bishop/Steiger) · Zero Shared State · Message Passing</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  전직 디버거·에뮬레이터·하이퍼바이저 엔지니어(Augmend 공동창업자)가 Rust로 밑바닥부터 짜는 실험적 운영체제 <code>DbgOS</code>의 동시성 철학을 공개해 HN 275점·141댓글을 기록했습니다. 수십 년간 커널과 앱을 괴롭혀 온 스레드·락 기반 공유 상태 모델을 버리고, Erlang처럼 독립 상태와 메일박스만 갖는 '액터(Actor)'를 OS 1급 시민으로 올렸습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[노-스레드 액터 커널]</strong> 하드웨어 인터럽트(키보드 등) &rarr; 드라이버 액터 메일박스 &rarr; 비동기 메시지 라우팅 (공유 락 0개)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  토론장에서는 "멀티코어 확장성·제로카피 대용량 버퍼 전달 시 성능 절충"을 두고 깊은 OS 아키텍처 논쟁이 펼쳐졌으며, Microkernel/Singularity의 계보를 잇는 현대 Rust OS 설계 레퍼런스로 호평받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.timdbg.com/posts/dbgos-actor-model/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 설계 아티클 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50758542" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (141댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: Memtest86+ v9.10 adds NUMA support -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 143점 (9댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.74 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;멀티 소켓 대용량 AI·서버 램 검증 속도 최대 2배↑&quot; — <code>Memtest86+ v9.10</code> NUMA 지원 탑재</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">github.com/memtest86plus — 다중 소켓 NUMA 인식, AMD 최신 CPU ECC 지원 확대, ARM64·USB 버그 수정 (GPL-2.0)</span>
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
            <h3 class="minor-detail-headline">수백 기가바이트~테라바이트 DDR5 서버 메모리를 로컬 NUMA 노드 코어로 병렬 테스트해 진단 시간을 절반으로 줄인 릴리스</h3>
            <div class="minor-detail-subheadline">GPL-2.0 · NUMA Parallel Memory Test (Up to 2× Faster) · AMD ECC &amp; ARM64 Fixes · EV Signed</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 추론용으로 512GB~1TB급 대용량 서버 RAM을 꽂는 사례가 늘어나면서 부팅 단계 메모리 무결성 검사 도구 <code>Memtest86+</code>의 속도 병목이 커졌습니다. <strong>v9.10</strong>은 멀티 소켓·멀티 노드 서버의 NUMA 토폴로지를 직접 인식해 메모리 테스트 속도를 <strong>최대 2배</strong> 끌어올렸습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[NUMA 병렬 메모리 검증]</strong> 소켓별 로컬 코어 할당(SMT 기본 비활성) &rarr; 원격 버스 병목 제거(2×↑) &rarr; AMD ECC·ARM64 펌웨어 호환
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  SMT(하이퍼스레딩) 스레드를 기본 제외하고 E-코어 병렬 모드 버그·ARM64 LPA2/VHE 부팅 행을 고쳤으며, Windows 인스톨러에 EV 인증서 서명을 적용하고 Microsoft Shim 서명 확보도 순항 중이라 실무 서버 관리자들의 즉각적 업그레이드를 이끌고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/memtest86plus/memtest86plus/releases/tag/v9.10" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> v9.10 릴리스 노트
              </a>
              <a href="https://news.ycombinator.com/item?id=50756380" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (9댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: macOS 27.3 New Accessibility Permission Warning -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 357점 (257댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.24 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;macOS 27.3, Alfred·Raycast가 쓰는 손쉬운 사용 권한을 9단계 공포 경고로 막아 개발자 반발 폭발&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">wojciechkulik.pl — <code>Accessibility</code>를 <code>System &amp; App Protection Override</code>로 개명하고 드래그앤드롭 허용까지 없앤 UX 마찰 논란</span>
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
            <h3 class="minor-detail-headline">창 관리·단축키·런처·에이전트 데스크톱 자동화 앱 전체에 거대한 진입 장벽을 세운 Apple macOS 27.3 권한 흐름 비판</h3>
            <div class="minor-detail-subheadline">macOS 27.3 · "System &amp; App Protection Override" · 9-Click Permission Flow · Power-User Backlash</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Alfred, Raycast, Rectangle, Magnet, Bartender 같은 macOS 필수 생산성 앱들은 창 위치 제어와 단축키 연동을 위해 기존의 '손쉬운 사용(Accessibility)' 권한을 씁니다. 그런데 macOS 27.3에서 Apple이 이 권한 이름을 무서운 어감의 <strong>'System &amp; App Protection Override'</strong>로 바꾸고, 간편 드래그앤드롭 대신 <strong>9번 이상의 클릭이 필요한 공포 유발 확인 절차</strong>로 바꿨다는 고발 글이 HN 357점·257댓글로 불타올랐습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[macOS 권한 UX 변화]</strong> 기존: 설정 드래그&amp;드롭 허용 &rarr; 27.3: "보호 무력화" 경고 문구 + 9단계 다중 확인 플로우(비밀번호·디스크 접근은 원래도 불가)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  에이전트 컴퓨터 유즈(Computer Use)와 악성코드 방어라는 명분 뒤에, 실제로는 샌드박스 밖 서드파티 유틸리티 생태계를 위축시키는 과도한 보안 연극(Security Theater)이라는 Mac 개발자들의 성토가 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 블로그 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50752861" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (257댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: FLUX 3.1 Image (Black Forest Labs) -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 180점 (75댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.37 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;실시간에 가까운 3초 생성·다중 레퍼런스 일관성 편집을 내건 차세대 이미지 모델&quot; — FLUX 3.1 Image</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">bfl.ai — Black Forest Labs가 Nano Banana 2.1을 앞지르는 화질과 픽셀 정밀 부분 편집·상업 가중치 라이선싱으로 공개</span>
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
            <h3 class="minor-detail-headline">대량 카탈로그·가상 피팅·스토리보드 작업에서 승인된 영역은 건드리지 않고 3초 만에 픽셀 단위 부분 수정을 끝내는 FLUX 3.1</h3>
            <div class="minor-detail-subheadline">Black Forest Labs · 3-Second Generation &amp; Editing · Multi-Reference Consistency · Custom Weight Licensing</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Black Forest Labs가 세계 최고속 프론티어 이미지 생성·편집 모델로 <strong><code>FLUX 3.1 Image</code></strong>를 발표하며 HN 180점을 얻었습니다. 1MP 이상 해상도에서 단 <strong>3초</strong> 만에 이미지를 생성·수정하면서도 <code>Nano Banana 2.1</code>을 앞서는 품질과 다중 레퍼런스 객체 일관성을 전면에 내세웠습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[고속 정밀 비주얼 워크플로우]</strong> 다중 레퍼런스 입력 &rarr; FLUX 3.1 (3초 추론) &rarr; 비수정 영역 보존 픽셀 정밀 편집 &amp; 기업 자체 파인튜닝
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 API 제공을 넘어 기업이 자체 IP와 제품 데이터로 가중치를 파인튜닝해 자체 인프라에 올릴 수 있는 맞춤형 가중치 라이선싱 트랙까지 열었지만, 댓글창에서는 오픈 웨이트 공개 시점을 묻는 오픈소스 커뮤니티의 요구도 함께 쏟아졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://bfl.ai/blog/flux-3-1" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 공식 발표 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50750293" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (75댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: Show HN: ArkType 3.0 -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 50점 (14댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 29.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.69 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;빌드 타임 사전 컴파일로 Zod 4보다 15배 빠르고 가장 작은 TS 검증기&quot; — ArkType 3.0</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">arktype.io — 스키마 문법 변경 없이 <code>@ark/aot</code> 플러그인으로 순수 검증 함수로 컴파일하고 1프롬프트 Zod 마이그레이션 스킬까지 제공</span>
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
            <h3 class="minor-detail-headline">속도(ArkType)·번들 크기(Valibot)·빌드 타임 최적화(Typia) 삼자택일을 깬 집합론 기반 TypeScript 밸리데이터 3.0 정식 출시</h3>
            <div class="minor-detail-subheadline">Show HN · @ark/aot Precompiler · 15× Faster than Zod 4 (5.3× vs z.compile) · Agent Migration Skill</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  TypeScript 런타임 검증기 시장은 늘 '속도·번들 크기·초기 구동' 중 두 가지만 고르는 타협의 장이었습니다. 정식 GA로 공개된 <strong><code>ArkType 3.0</code></strong>은 기존 타입스크립트 문자열 문법 정의는 손대지 않으면서, <code>@ark/aot</code> 빌드 플러그인이 빌드 시점에 집합론(Set theory) 교차·분리 분석과 스탠드얼론 검증 함수 사전 컴파일을 끝내버립니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[빌드 타임 TS 검증 컴파일]</strong> <code>type({...})</code> 정의 유지 &rarr; <code>@ark/aot</code> 집합론 분석 &amp; 사전 컴파일 &rarr; Zod 4 대비 <strong>중앙값 15×</strong>(z.compile 대비 5.3×) 가속
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  32개 벤치마크 시나리오 전승(Zod 4 대비 중앙값 15배)과 초경량 번들을 달성했을 뿐 아니라, <code>npx skills add arktypeio/arktype</code> 후 에이전트에게 "Zod에서 ArkType으로 마이그레이션해줘" 한 마디면 기존 프로젝트를 자동 변환해 주는 실전 전략이 개발자들의 호평을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://arktype.io/docs/blog/3.0" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> ArkType 3.0 블로그
              </a>
              <a href="https://news.ycombinator.com/item?id=50749041" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (14댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
