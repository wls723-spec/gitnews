# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-29 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 28일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 스팸·클론 제거 및 재귀적 클러스터링을 거쳐 엄선한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: every-app/openhawk -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 128개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 28.23 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;코드 단 두 줄만 바꿔 PostHog 비용을 40배 이상 아끼는 Cloudflare 기반 분석기&quot; : <code>OpenHawk</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">every-app/openhawk — 상시 구동 DB 대신 저비용 오브젝트 스토리지로 세션 리플레이·SQL·에러 추적을 제공하는 MIT 오픈소스</span>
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
            <h3 class="minor-detail-headline">월 500만 이벤트 기준 PostHog Cloud $733 비용을 내 Cloudflare 계정 위 $14 수준으로 낮춘 제품 분석·에러 트래킹 도구</h3>
            <div class="minor-detail-subheadline">TypeScript · MIT · Cloudflare Self-Hosted · Drop-in PostHog SDK Replacement · SQL + Session Replay</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 4.5시간 만에 128스타(28.23★/h)를 돌파한 <strong><code>every-app/openhawk</code></strong>는 스타트업들이 트래픽이 늘수록 감당하기 버거워하는 제품 분석·세션 리플레이 SaaS 요금을 정면 겨냥한 MIT 오픈소스 대안입니다. 기존 PostHog SDK 코드에서 단 두 줄만 교체하면 페이지뷰·클릭·SQL 대시보드·세션 리플레이·코드 라인 단위 에러 추적을 그대로 옮길 수 있습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[비용 절감 구조]</strong> 기존 PostHog SDK(2줄 수정) &rarr; EveryApp CLI로 사용자 Cloudflare 계정에 원클릭 배포 &rarr; 상시 ClickHouse DB 대신 저비용 스토리지 적재(월 500만 이벤트 기준 $14 vs $733)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 코딩 에이전트(MCP)와 직접 연동해 "결제 직전 이탈 구간을 찾아 코드를 고쳐 줘"라고 지시할 수 있어, 단순 지표 뷰어를 넘어 에이전트 주도형 제품 개선 루프의 표준 관측 백엔드로 빠르게 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/every-app/openhawk" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: SandAI-org/MAGI-2 (Clustered with ComfyUI-MAGI2Wrapper) -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 161개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 8.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.64 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;오디오와 비디오를 동시에 생성하는 오픈 웨이트 T2V·I2V·R2V 추론 코드 전격 공개&quot; : <code>MAGI-2</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">SandAI-org/MAGI-2 — 공개 직후 ComfyUI 단일 GPU 양자화 래퍼(ComfyUI-MAGI2Wrapper)까지 동시에 쏟아진 차세대 영상·음향 모델</span>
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
            <h3 class="minor-detail-headline">Sand.ai의 차세대 오디오-비디오 통합 생성 모델 공개와 즉각 뒤따른 INT4/NVFP4/W4A8 ComfyUI 스트리밍 생태계</h3>
            <div class="minor-detail-subheadline">Python + Dockerfile · Text/Image/Reference-to-Audio-Video · ComfyUI-MAGI2Wrapper Clustered</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Sand.ai가 8.6시간 전 공식 공개한 <strong><code>SandAI-org/MAGI-2</code></strong>는 무음 클립만 뱉던 초기 오픈 비디오 모델의 한계를 넘어 텍스트(T2V)·이미지(I2V)·참조(R2V) 입력으로부터 <strong>음성과 영상을 동시 생성</strong>하는 차세대 오픈 웨이트 추론 엔진입니다. 공개와 동시에 커뮤니티에서 단일 GPU용 <code>mesmerlord/ComfyUI-MAGI2Wrapper</code>까지 등장해 본 항목으로 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[MAGI-2 오픈 생태계]</strong> 공식 <code>SandAI-org/MAGI-2</code>(Dockerfile + 추론 코어) &rarr; 3시간 만에 <code>ComfyUI-MAGI2Wrapper</code>(INT4·NVFP4·W4A8·BF16 단일 GPU 스트리밍) 파생
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  영상 프레임과 오디오 파형이 단일 생성 루프 안에서 동기화되므로 후처리 더빙 없이 곧바로 완성형 클립을 뽑을 수 있으며, 양자화 래퍼가 즉각 붙어 개인 워크스테이션에서의 실험 장벽까지 빠르게 낮아지고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://sand.ai" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Sand.ai 공식 홈
              </a>
              <a href="https://github.com/SandAI-org/MAGI-2" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: XMihura/MihuraPDF-Android -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 94개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.26 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;계정도, 파일 권한도, 인터넷도 요구하지 않는 1.6MB 네이티브 안드로이드 PDF 리더&quot; : <code>MihuraPDF</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">XMihura/MihuraPDF-Android — Kotlin·Jetpack Compose와 Android PdfRenderer로 빚은 초경량 문서 뷰어 프리뷰</span>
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
            <h3 class="minor-detail-headline">광고와 클라우드 구독이 난무하는 모바일 PDF 앱 시장에서 순수 Android PdfRenderer로 승부하는 1.6MB 경량 앱</h3>
            <div class="minor-detail-subheadline">Kotlin · Jetpack Compose · Android PdfRenderer · 1.6 MB APK (v0.1.6) · Zero Network / Zero Permissions</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  5.4시간 만에 94스타(17.26★/h)를 모은 <strong><code>XMihura/MihuraPDF-Android</code></strong>는 PDF 한 장만 열려고 해도 수백 MB 앱 설치와 로그인, 구독 팝업을 띄우는 상용 리더들에 지친 안드로이드 사용자들을 겨냥한 초경량 Kotlin 뷰어입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[제로 블oat 설계]</strong> Jetpack Compose 제스처 UI(더블탭 확대·목차·페이지 점프) &rarr; Android 내장 <code>PdfRenderer</code> 직결 &rarr; 계정·저장소 무단 스캔·네트워크 연결 0개
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  현재 <code>v0.1.6</code> 프리뷰 단계에서도 APK 크기를 불과 <strong>1.6MB</strong>로 억제하고 SHA-256 체크섬을 투명하게 공개해, 미니멀 모바일 유틸리티를 선호하는 개발자들의 뜨거운 호응을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/XMihura/MihuraPDF-Android" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: farrashaykar/not-just-x -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 633개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 40.55 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;&lsquo;단순히 X가 아니라 Y다&rsquo;라는 AI 특유의 상투적 어투를 박멸하는 제로-의존성 에이전트 스킬&quot; : <code>not-just-x</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">farrashaykar/not-just-x — 영어·인도네시아어·중국어의 기계적 AI 슬롭 습관을 탐지해 사실은 유지한 채 사람 문체로 교정하는 Claude Code 플러그인</span>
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
            <h3 class="minor-detail-headline">프런티어 모델 재호출 없이 순수 Markdown 규칙과 Node 스크립트만으로 AI 문체 습관을 잡아내는 다국어 휴머나이저(v0.5.0)</h3>
            <div class="minor-detail-subheadline">JavaScript (Node 20+, Zero Dependencies) · MIT · Claude Code Plugin · EN / ID / ZH Multi-Medium</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  15.6시간 만에 <strong>633스타</strong>(40.55★/h)로 10~20h 구간 전체 1위에 오른 <strong><code>farrashaykar/not-just-x</code></strong>는 LLM이 글만 쓰면 반복하는 <em>"It's not just X, it's Y"</em> 식의 과장된 대조 문구와 상투적 리듬을 정확히 짚어내 교정하는 오픈소스 안티-슬롭(Anti-slop) 스킬입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[제로-의존성 교정 루프]</strong> 문서·UI 문자열·코드 주석·논문 입력 &rarr; 매체별 슬롭 패턴 검색(Retrieval Route Helper) &rarr; 사실관계(Facts) 고정 + 기계적 습관만 인간 문체로 재작성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  유료 휴머나이저 API를 부르는 대신 로컬 Markdown 레퍼런스와 가벼운 Node.js 라우팅·MCP 실험 도구를 결합해, 문서·제품 랜딩페이지·PR 설명을 쓰는 코딩 에이전트들에게 필수 플러그인으로 빠르게 자리 잡았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/farrashaykar/not-just-x" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: zhinea/tinydroid (Clustered with sgelas/tinydroid) -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 539개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 29.09 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Android Studio 에뮬레이터가 2,962MB 먹을 때, 단 6MB RAM으로 Android 11 앱을 띄우다&quot; : <code>Tinydroid</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">zhinea/tinydroid — BIOS 가상화나 커널 부팅 없이 단일 프로세스로 APK를 구동하는 Wine 방식 호환 계층 (Windows·Linux·브라우저)</span>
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
            <h3 class="minor-detail-headline">가상머신 대신 호환 계층(Compatibility Layer)을 택해 디스크 120MB·평균 25MB RAM으로 84개 오픈소스 APK를 구동하는 충격적 경량화</h3>
            <div class="minor-detail-subheadline">C + Rust Core · Apache-2.0 · Android 11 (API 30) · ADB Connected · sgelas/tinydroid Clustered</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  18.4시간 만에 539스타(29.09★/h)를 돌파한 <strong><code>zhinea/tinydroid</code></strong>(미러 <code>sgelas/tinydroid</code> 통합)는 안드로이드 에뮬레이터를 쓸 때마다 노트북 팬이 비명을 지르던 개발자들의 숙원을 건드렸습니다. Markor 앱 기준 Android Studio 에뮬레이터가 2,962MB RAM과 3.2GB 디스크를 삼키는 반면, <code>Tinydroid</code>는 단 <strong>6MB RAM(활성 사용 시 평균 25MB)·120MB 디스크</strong>만으로 구동됩니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Wine 방식 Android 11 실행]</strong> APK 드래그 또는 <code>adb connect localhost:5555</code> &rarr; Rust/C 코어 호환 계층 변환 &rarr; Windows·Linux 네이티브 또는 WebAssembly 브라우저 실행
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  봇질·다중 계정 악용을 원천 차단하기 위해 '컴퓨터당 단일 기기' 제약을 걸어 둔 채, Android Studio·Gradle·Flutter·React Native 개발자들이 브라우저나 저사양 머신에서 즉각 앱을 테스트할 수 있는 새 표준 후보로 급부상했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/zhinea/tinydroid" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: NarYuki/Droidmony -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 312개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 14.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.26 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;루팅도, 가상머신도 없이 스냅드래곤 안드로이드 폰에서 화웨이 HarmonyOS 7을 일반 앱으로 돌리다&quot; : <code>Droidmony</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">NarYuki/Droidmony — 폰용 Pura 70 Pro+와 데스크톱용 MateBook Pro 컨테이너를 Adreno GPU 가속으로 동시 실행하는 AGPL-3.0 런타임</span>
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
            <h3 class="minor-detail-headline">커널을 대신하는 유저공간 런타임으로 HarmonyOS 7 모바일·PC 데스크톱 환경과 미서명 <code>.hap</code> 앱을 120Hz GPU 가속 구동</h3>
            <div class="minor-detail-subheadline">Kotlin + Native Runtime · AGPL-3.0 · Snapdragon / Adreno GPU · 120Hz WebGL &amp; Multi-Container</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  14.7시간 만에 312스타(21.26★/h)를 기록한 <strong><code>NarYuki/Droidmony</code></strong>는 중국 외 지역에서 구하기 어려운 화웨이 <strong>HarmonyOS 7</strong>(Pura 70 Pro+ 모바일 및 MateBook Pro 데스크톱 버전)을 일반 ARM64 스냅드래곤 안드로이드 스마트폰 안에 앱처럼 띄워 주는 이종 OS 컨테이너 런타임입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[유저모드 커널 대체]</strong> HarmonyOS 바이너리 CPU 직접 실행 + Droidmony 커널 심(Shim) &rarr; Adreno GPU 직결 120Hz 글래스 UI &rarr; 미서명 <code>.hap</code> 온디바이스 서명 설치
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  현재는 퀄컴 Adreno GPU만 지원하고 블루투스·NFC·통화 등은 미지원이지만, 안드로이드의 카메라·마이크·배터리·SIM 상태를 그대로 연동하면서 세 손가락 스와이프로 PC 키보드와 복수 컨테이너를 오가는 놀라운 구현도로 모바일 시스템 해커들의 시선을 사로잡았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/NarYuki/Droidmony" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: EddizEge/nobody -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 583개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.9시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 22.50 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;이미지·3D 스캔·외부 라이브러리 0개: 오직 WebGPU와 수학만으로 8세에서 90세까지 살아 숨 쉬는 얼굴을 그리다&quot; : <code>Nobody</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">EddizEge/nobody — 볼을 꼬집고 물과 헤어드라이어·눈보라에 반응하며 3.3MB HTML 파일 하나로 돌아가는 절차적 WebGPU 인간</span>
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
            <h3 class="minor-detail-headline">텍스처 사진 한 장 없이 숫자 테이블과 WebGPU 셰이더, Web Audio 합성만으로 구현한 3.3MB 단일 파일 디지털 휴먼</h3>
            <div class="minor-detail-subheadline">TypeScript + WebGPU + Web Audio · MIT · Zero External Assets · Interactive Live Demo</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  25.9시간 만에 583스타(22.50★/h)를 기록한 <strong><code>EddizEge/nobody</code></strong>는 "실존하지 않는 한 남자의 얼굴을 브라우저 그래픽카드 위에서 실시간 수학으로만 그려낸다"는 기발한 실험작입니다. 단 하나의 JPEG 텍스처나 3D 스캔 메쉬, 사운드 파일도 없이 순수 TypeScript와 WebGPU·Web Audio로 빌드하면 3.3MB짜리 단일 HTML 파일이 떨어집니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[절차적 WebGPU 파이프라인]</strong> 수치 측정 테이블 &rarr; 포인트 그리드 &rarr; 피부 하부 광원/스튜디오 라이팅 &rarr; 마우스로 볼 당기기·물 뿌리기·드라이어·온도/나이(8~90세) 실시간 물리 변형
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  하단 슬라이더를 드래그하면 같은 얼굴이 8세 소년에서 90세 노인으로 피부 주름과 모발까지 실시간 변형되고, 젖은 눈동자와 손전등·눈보라에 반응해 "웹 GPU 시대의 데모씬(Demoscene) 걸작"이라는 찬사를 받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://lab.edizegemercan.com/play/nobody/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 브라우저 라이브 데모
              </a>
              <a href="https://github.com/EddizEge/nobody" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: awesamarth/bloodify (Clustered with Blood Language Wave) -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 187개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.39 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;신흥 시스템 언어 <code>Blood</code>로 바닥부터 다시 짠 7MB 맥용 Spotify 클라이언트&quot; : <code>Bloodify</code> (+Blood 생태계 물결)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">awesamarth/bloodify — Ogg Vorbis 디코더까지 Blood로 구현한 macOS 플레이어와 오늘 동시 폭증한 <code>bloodpdf</code>·<code>bloodwall</code>·<code>bloodbag</code> 클러스터</span>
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
            <h3 class="minor-detail-headline">Spotify 프로토콜과 비주얼라이저를 품은 7MB 네이티브 앱을 선두로, PDF 엔진·방화벽·에이전트 스킬까지 번진 Blood 언어 러시</h3>
            <div class="minor-detail-subheadline">Blood + Objective-C (Apple Silicon) · MIT · Clustered: bloodpdf (★82), bloodwall (★31), bloodbag (★26)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘 GitHub 신규 저장소 랭킹에서는 <strong><code>Blood</code>(blood-lang.org)</strong> 언어로 작성된 초경량 실전 도구들이 일제히 쏟아졌습니다. 그중 최고 속도(6.39★/h, ★187)를 기록한 <strong><code>awesamarth/bloodify</code></strong>는 macOS Keychain과 오디오 출력만 C/Objective-C에 맡기고 Spotify 통신과 Ogg Vorbis 디코더를 전부 Blood로 구현한 7MB 플레이어입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Blood 생태계 클러스터]</strong> 대표 <code>Bloodify</code>(7MB Spotify+Soloist 맥 앱) + <code>ilyasakin/bloodpdf</code>(★82, Wasm 0-임포트 PDF 엔진) + <code>yanstd888/bloodwall</code>(★31, 에이전트 시크릿 방화벽) + <code>bloodbag</code>(★26)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>Bloodify</code>는 최근 Spotify가 <code>librespot</code> 계열 서드파티 재생을 차단하는 계정들에서도 Spotify 공식 소형 플레이어(<code>Soloist</code>)와 연동해 풀스크린 비주얼라이저를 유지하는 우회 경로까지 탑재해 실용성과 완성도를 함께 증명했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://bloodify.awesamarth.dev" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Bloodify 공식 사이트
              </a>
              <a href="https://github.com/awesamarth/bloodify" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: huami1314/Awe -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 168개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 5.88 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;폴더블 iPhone Duo의 외·내부 화면과 반접힘 모드에 최적화된 SwiftUI 서드파티 숏폼 클라이언트&quot; : <code>Awe</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">huami1314/Awe — 탄막(Danmaku)·오디오 전용 라디오 모드·PiP 청정 화면을 지원하는 GPL-3.0 iOS 26+ 네이티브 앱</span>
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
            <h3 class="minor-detail-headline">iOS 27.2와 폴더블 iPhone Duo 레이아웃을 정조준해 무거운 공식 앱의 UI 군더더기를 걷어낸 오픈소스 SwiftUI 클라이언트</h3>
            <div class="minor-detail-subheadline">Swift / SwiftUI · GPL-3.0 · iOS 26+ / iPhone Duo Foldable Adaptive Layout · XcodeGen Build</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  28.6시간 만에 168스타(5.88★/h)를 얻은 <strong><code>huami1314/Awe</code></strong>는 광고와 쇼핑 탭으로 비대해진 공식 Douyin 앱 대신, 순수 <strong>SwiftUI</strong>로 iPhone Duo 폴더블의 외부·내부·반접힘 화면과 iOS 27.2 환경에 맞춰 설계된 오픈소스 서드파티 클라이언트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[클린 SwiftUI 클라이언트]</strong> Douyin Web API 어댑터 &rarr; 두 손가락 줌 청정 화면/PiP + 숏폼 오디오 플레이리스트('듣는 도우인') + 폴더블 자세별 적응형 레이아웃
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 영상 재생을 넘어 검색 결과를 잠금화면 오디오 플레이리스트로 돌리는 기능과 탄막 가속 제스처까지 세심하게 구현해, 차세대 폴더블 iOS 폼팩터 대응 오픈소스 레퍼런스로 주목받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/huami1314/Awe" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Time to DeClaude / Umber Finch Hidden Check Cluster -->
        <div class="minor-item" id="minor-hn-10" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 643점 (원본 폭로 2,767점)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 297.11 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Anthropic 직원의 Claude Desktop 숨은 장치 검사 시인 후폭풍: <code>DeClaude</code> 캠페인과 검사기 폭발&quot; : <code>Umber Finch 사태</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">de-claude.net(297점/h) + Umber-Finch-check(365점) + 직원 트로이목마 시인(2,767점·739댓글) + Fraude 월 오브 셰임 클러스터 통합</span>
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
            <h3 class="minor-detail-headline">Claude Desktop 내부의 비공개 기기 점검 모듈 <code>Umber Finch</code> 폭로에서 오픈소스 모델 탈출 선언까지 이어진 오늘 최대 파동</h3>
            <div class="minor-detail-subheadline">de-claude.net + Umber-Finch-check + LiteLoaderCC · 643 + 365 + 2,767 pts · Mega-Clustered</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  오늘 Hacker News 전체를 뒤흔든 최대 사건은 Anthropic 직원이 Claude Desktop 내 숨겨진 시스템 점검(<code>Umber Finch</code>) 존재를 시인한 글(<strong>2,767점·739댓글</strong>)이었습니다. 이어 내 PC에 해당 모듈이 실행됐는지 점검하는 오픈소스 Python 도구 <strong><code>LayoutXML/Umber-Finch-check</code></strong>(365점·168.79점/h)와 탈(脫)클로드 선언 사이트 <strong><code>Time to DeClaude</code></strong>(643점·<strong>297.11점/h</strong>)가 동시다발로 1면에 올라 본 항목에 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Umber Finch 연쇄 반응]</strong> LiteLoaderCC의 숨은 장치 검사(<code>Umber Finch</code>) 폭로 &rarr; Anthropic 직원 시인(2,767점) &rarr; <code>Umber-Finch-check</code> 검증 스크립트(★40/HN 365점) &rarr; <code>de-claude.net</code> 오픈 웨이트·로컬 전환 선언
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN에서는 "대화 내역을 훔치지 않더라도 동의 없이 PC 하드웨어/시스템 정보를 수집하는 것과 스파이웨어의 경계가 무엇인가"라는 거센 비판이 쏟아졌으며, 대안으로 GLM·DeepSeek 등 오픈 웨이트 모델과 VS Code 확장 또는 로컬 하네스로 이동하는 개발자 움직임이 폭발했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://de-claude.net/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> DeClaude 원문 사이트
              </a>
              <a href="https://github.com/LayoutXML/Umber-Finch-check" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> Umber-Finch-check
              </a>
              <a href="https://news.ycombinator.com/item?id=51080837" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> 원본 폭로 (739댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: Linux man-pages unmaintained due to lack of funding -->
        <div class="minor-item" id="minor-hn-11" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 397점 · 💬 176개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 159.27 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;자금 고갈로 멈춰 선 리눅스 공식 <code>man-pages</code> 유지보수&quot; : <code>인프라 문서화의 위기</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">lwn.net 메일링 리스트 공지 — 전 세계 리눅스 개발자의 교과서가 재정 지원 중단으로 멈춰 서자 터진 AI 자동화 vs 인간 검수 논쟁</span>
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
            <h3 class="minor-detail-headline">수십억 달러 AI 인프라 밑바닥을 떠받치던 리눅스 커널·시스템 콜 매뉴얼이 펀딩 부족으로 중단 선언</h3>
            <div class="minor-detail-subheadline">LWN.net / Linux man-pages Mailing List · 397 pts · 176 comments · Open Source Sustainability</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  등록 2.5시간 만에 397점(159.27점/h)으로 수직 상승한 LWN 메일링 리스트 스레드는 리눅스 시스템 콜과 C 라이브러리 인터페이스를 정리해 온 핵심 업스트림 <code>man-pages</code> 프로젝트가 재정 지원 부족으로 유지보수를 중단하게 되었다는 충격적인 소식을 전했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[오픈소스 역설]</strong> 빅테크 수조 달러 AI 클라우드 기반(Linux) &larr; 정작 시스템 콜/POSIX 문서는 1인 메인테이너 후원 고갈로 멈춤 &rarr; "MCP/마크다운 에이전트 시대 vs 정확성 검증" 논쟁
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  일부 댓글러가 "LLM 에이전트에 $20만 넣어도 매뉴얼을 자동 동기화할 수 있지 않냐"고 주장하자, 베테랑 커널 개발자들은 "시스템 콜의 미묘한 커널 버전별 버그와 표준 위반 주석은 소스코드만 긁는 환각 AI가 절대 대신할 수 없는 인간 메인테이너의 유산"이라며 팽팽히 맞섰습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> LWN 메일 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=51093501" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (176댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: Claymation with Three.js -->
        <div class="minor-item" id="minor-hn-12" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 512점 · ⭐ 795개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 86.65 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;비디오 AI도, 3D 모델 파일도 없이 코드로 점토를 빚어 12fps 스톱모션 영화를 굽다&quot; : <code>Claymation</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">fournarin/claymation — 브라우저 손그림 점토 놀이터와 코딩 에이전트 스킬(npx skills add)을 결합한 Three.js 키트</span>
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
            <h3 class="minor-detail-headline">텍스트로 장면을 설명하면 코딩 에이전트가 Three.js 점토 조각을 빚고 조명·초당 12프레임 애니메이션·FFmpeg 영상까지 자동 렌더링</h3>
            <div class="minor-detail-subheadline">JavaScript / Three.js · MIT · 512 pts (HN) + ★795 (GitHub) · Browser Playground + Coding Agent Skill</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  5.9시간 만에 512점(86.65점/h)을 휩쓴 <strong><code>fournarin/claymation</code></strong>은 손가락으로 원을 그리면 점토처럼 부풀어 올라 눈을 뜨고 팔다리가 자라나는 귀여운 웹 놀이터와, Claude Code·Codex·Cursor용 에이전트 스킬(<code>npx skills add fournarin/claymation</code>)을 하나로 묶은 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[순수 코드 스톱모션]</strong> 자연어 장면 지시 &rarr; 코딩 에이전트(3~21분 자율 작업)가 Three.js 점토 메쉬 조형 &rarr; 12fps 스톱모션 루프 &amp; FFmpeg 영상 출력
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  개발자들은 실패한 실행 로그까지 가감 없이 공개한 <code>evals/README.md</code>와 "비디오 AI의 뭉개짐 없이 런치 영상과 히어로 배너를 100% 결정론적 코드로 뽑을 수 있다"는 점에 열광했으며, 프레임마다 미세한 지문·점토 찌그러짐 노이즈를 더하면 완벽할 것이라는 애정 어린 피드백을 남겼습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://fournarin.github.io/claymation/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 브라우저 점토 놀이터
              </a>
              <a href="https://github.com/fournarin/claymation" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소
              </a>
              <a href="https://news.ycombinator.com/item?id=51090336" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (91댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: Anthropic is stealing researchers' work and banning their accounts? -->
        <div class="minor-item" id="minor-hn-13" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 1,675점 · 💬 505개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 164.84 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;미공개 연구 아이디어를 클로드 안에서만 다뤘는데 사측 직원이 연락해 왔다?&quot; : <code>Claude Conjectures 약관 파동</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">연구자 계정 차단 및 연구 보조금 약관 3.4·3.5조('비밀유지 없음 · 유사성 권리 포기') 폭로로 촉발된 프런티어 랩 신뢰 위기</span>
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
            <h3 class="minor-detail-headline">연구실 미공개 가설 유출 의혹과 연구 지원 약관 속 독소 조항이 드러나며 오픈 웨이트·로컬 AI 전환론에 불을 지핀 사건</h3>
            <div class="minor-detail-subheadline">HN 1,675 pts · 505 comments · Claude Conjectures Terms 3.4 &amp; 3.5 Controversy</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  10.2시간 만에 <strong>1,675점(164.84점/h)·505댓글</strong>이 몰린 본 스레드는 한 연구자가 Claude 내부에서만 논의하던 미공개 연구 아이디어에 대해 Anthropic 직원으로부터 불쑥 연락을 받고 계정이 정지되었다고 폭로하면서 폭발했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[독소 약관 논란]</strong> <code>Claude Conjectures</code> 보조금 3.4·3.5조("제출물은 기밀 아님 + 유사 연구에 대한 일체 청구권 포기") 재조명 &rarr; 연구자 IP 보호를 위한 로컬·오픈 모델 회귀 촉발
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  댓글 창에서는 "폐쇄형 API 기업에 미발표 논문과 독자 아키텍처 아이디어를 입력하는 순간 사실상 빅테크가 선행 연구를 가로챌 위험에 노출된다"며, 연구·기업 비밀은 반드시 온프레미스 오픈 웨이트 모델로 돌려야 한다는 공감대가 강하게 형성되었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://twitter.com/centendwiz/status/2137249654743941211" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 원문 폭로 스레드
              </a>
              <a href="https://news.ycombinator.com/item?id=51086611" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (505댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: SomebodyGPT – Humans Replace AI -->
        <div class="minor-item" id="minor-hn-14" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 369점 · 💬 175개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 36.52 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI에게 묻지 말고, 지금 접속 중인 낯선 인간에게 직접 답변받으세요&quot; : <code>SomebodyGPT</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">somebodygpt.com — 챗봇 UI 뒤에 진짜 사람을 연결해 역발상 유머와 아이러니한 토론을 끌어낸 실시간 Q&amp;A 실험</span>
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
            <h3 class="minor-detail-headline">모두가 LLM 챗봇으로 대체되는 시대에 '사람이 AI를 대체한다(Humans Replace AI)'는 도발로 369점을 모은 웹 실험</h3>
            <div class="minor-detail-subheadline">somebodygpt.com · 369 pts · 175 comments · Human-in-the-Loop Chat Experiment</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  10.1시간 만에 369점(36.52점/h)을 얻은 <strong><code>SomebodyGPT</code></strong>는 프롬프트 입력창에 질문을 치면 AI 모델이 아니라 무작위로 대기 중인 다른 인간 사용자가 답변을 타이핑해 보내 주는 역발상 웹 서비스입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Human-as-a-Model]</strong> 사용자 프롬프트 입력 &rarr; <code>somebodygpt.com</code> 매칭 큐 &rarr; 대기 중인 실제 인간이 불완전하지만 살아있는 답변 작성
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN에서는 <code>youraislopbores.me</code>의 계보를 잇는 재치 있는 풍자라는 호평과 함께, "정작 사이트 UI 자체는 AI 코딩(Vibe-coded)으로 뚝딱 만든 듯한 디자인이라 인간의 진정성을 외치는 메시지 자체가 2026년식 블랙 코미디"라는 촌평이 쏟아졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://somebodygpt.com/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> SomebodyGPT 체험
              </a>
              <a href="https://news.ycombinator.com/item?id=51086663" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (175댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: FastAPI now supports MCP (powered by FastMCP) -->
        <div class="minor-item" id="minor-hn-15" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 175점 · 💬 44개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 17.43 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Python 웹 프레임워크의 표준 <code>FastAPI</code>, 공식 MCP 통합 튜토리얼(FastMCP) 전격 공개&quot; : <code>FastAPI MCP</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">fastapi.tiangolo.com — 기존 FastAPI 엔드포인트를 에이전트 도구로 직결하는 공식 가이드와 인증 우회(Depends) 주의보</span>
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
            <h3 class="minor-detail-headline">창시자 tiangolo가 직접 공유한 FastAPI + FastMCP 공식 통합 소식과 HN 실무자들이 지적한 인증·보안 함정</h3>
            <div class="minor-detail-subheadline">FastAPI Official Docs · 175 pts · 44 comments · FastMCP Integration &amp; Depends() Security Warning</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  FastAPI 창시자 Sebastián Ramírez(<code>tiangolo</code>)가 직접 HN에 올린 <strong>FastAPI 공식 MCP(Model Context Protocol) 튜토리얼</strong>(175점·17.43점/h)은 Python 백엔드 서버들이 <code>FastMCP</code>를 통해 곧바로 AI 에이전트용 도구 서버로 변신할 수 있음을 공식 선언했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[FastAPI &rarr; MCP 주의점]</strong> 기존 REST 라우터 &rarr; FastMCP 자동 도구 변환 &rarr; ⚠️ 단, FastAPI 전역 <code>Depends()</code> 인증이 MCP 도구에는 자동 적용되지 않아 별도 검증 필수
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  실무 개발자들은 특히 "기존 <code>GET /items/{item}/stock</code>에 걸어 둔 FastAPI 인증 의존성(<code>Depends()</code>)이 MCP 도구 노출 시 그대로 통과되거나 심지어 MCP 클라이언트가 채워 넣을 수 있는 인자로 노출될 수 있다"는 보안 경고를 최상위 댓글로 공유하며 주의를 환기했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://fastapi.tiangolo.com/tutorial/mcp/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> FastAPI MCP 공식 문서
              </a>
              <a href="https://news.ycombinator.com/item?id=51086720" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (44댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: M4 Max on Linux: up to 2.8x the battery life -->
        <div class="minor-item" id="minor-hn-16" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 737점 · 💬 362개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 33.78 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;MacBook M4 Max에 Linux를 올렸더니 유휴 전력이 2.56W로 떨어져 배터리가 macOS보다 최대 2.8배 길어졌다&quot; : <code>M4 Max Linux</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">aurora-feed — 정적 데스크톱 GPU 웨이크업 0회·E-코어 전담 배치로 39시간 대기 배터리를 찍은 벤치마크와 측정 조건 검증전</span>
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
            <h3 class="minor-detail-headline">macOS 백그라운드 데몬과 GPU 웨이크업을 걷어낸 리눅스 커널이 Apple Silicon 전력 효율의 상한을 다시 쓰다</h3>
            <div class="minor-detail-subheadline">aurora-feed · 737 pts · 362 comments · 2.56W Linux Idle vs 4.78W macOS Idle</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  21.8시간 전 올라와 <strong>737점(33.78점/h)·362댓글</strong>을 모은 본 벤치마크는 Apple Silicon M4 Max 맥북 프로에서 Linux가 macOS 유휴 전력(4.78W, 약 21시간)보다 46% 적은 <strong>2.56W(이론상 39시간)</strong>를 기록하며 특정 시나리오에서 최대 2.8배 긴 배터리 수명을 달성했다고 보고했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[전력 절감 요인]</strong> 정적 화면 GPU 웨이크업 0회 + 백그라운드 작업 E-코어 고정 &rarr; Linux 유휴 2.56W vs macOS 4.78W (단, 저휘도·12초 샘플 측정 단서)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  독자들은 저휘도·12초 단기 샘플이라는 측정 한계를 짚어내면서도, "macOS의 무거운 스포트라이트·텔레메트리·윈도우서버 애니메이션만 걷어내도 M4 칩의 잠재력이 얼마나 폭발하는지 보여 주는 흥미로운 결과"라며 오픈소스 OS 르네상스에 기대를 보냈습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://axxzywastaken.github.io/aurora-feed/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 벤치마크 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=51080048" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (362댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: Anthropic engineer lethal authority debate (Clustered) -->
        <div class="minor-item" id="minor-hn-17" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 581점 (+숨김의혹 335점)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 24.55 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;상황에 따라 Claude에게 살상 권한을 허용해야 한다?&quot; : <code>AI 엔지니어 발언 및 HN 게시글 숨김 논란</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">원본 트윗 폭로(581점·420댓글) + "Anthropic이 관련 HN 글을 숨기려 한다" 의혹 스레드(335점) + 외신 보도 클러스터 통합</span>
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
            <h3 class="minor-detail-headline">'AI 안전성'을 간판으로 내건 연구소 엔지니어의 조건부 살상 권한 발언과 온라인 공론장 검열 의혹이 부른 AI 거버넌스 논쟁</h3>
            <div class="minor-detail-subheadline">HN 581 + 335 + 157 + 154 pts · 420+ comments · AI Safety vs Autonomous Lethal Authority</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  Anthropic 소속 엔지니어가 온라인에서 "일부 상황에서는 Claude에게 치명적 살상 권한(Lethal authority)이 허용되어야 하며, 통제권을 쥔 엘리트가 반드시 인간일 필요는 없다"고 언급한 발언이 공개되며 581점(24.55점/h)·420댓글을 기록했습니다. 이어 관련 기사들이 HN에서 플래그 처리되며 검열 의혹(335점)까지 겹쳐 클러스터로 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[거버넌스 충돌]</strong> 빅테크 엔지니어의 "비인간 엘리트·조건부 살상 권한" 옹호 &rarr; 언론(Kotaku·ZeroHedge) 확산 + HN 플래그 논란 &rarr; "자율 무기 결정권은 절대 위임 불가" 반발
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  개발자 커뮤니티는 "기존 'AI 안전(Safety)' 담론이 왜 대중에게서 신뢰를 잃었는지 단적으로 드러난 사례"라고 꼬집으며, 군사·인프라 분야의 AI 의사결정 투명성과 민주적 통제 장치의 필요성을 강하게 제기했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://news.ycombinator.com/item?id=51079241" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> 원본 HN 토론 (420댓글)
              </a>
              <a href="https://news.ycombinator.com/item?id=51080871" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 숨김 의혹 (106댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: Researchers use RH Lean formalization to leap frog Qwen's math abilities -->
        <div class="minor-item" id="minor-hn-18" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 161점 · 💬 64개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 20.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.69 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;리만 가설(RH) Lean 형식화 데이터를 학습시켜 오픈 모델 <code>Qwen</code>의 수학 추론을 도약시키다&quot; : <code>arXiv:2612.32252</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">arxiv.org — 형식 검증기 Lean의 무결점 증명 구조가 오픈 웨이트 모델의 추론 한계를 끌어올린 최신 수학 AI 논문</span>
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
            <h3 class="minor-detail-headline">자연어 풀이의 환각을 배제하고 Lean 형식 증명 체인 자체를 합성·검증 커리큘럼으로 활용해 Qwen 수학 성능을 비약시킨 연구</h3>
            <div class="minor-detail-subheadline">arXiv:2612.32252 · 161 pts · 64 comments · Lean Formalization + Open-Weight Reasoning</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  20.9시간 전 게재되어 161점(7.69점/h)을 얻은 <strong><code>arXiv:2612.32252</code></strong> 논문은 리만 가설(Riemann Hypothesis) 관련 정리들을 정리 증명기 <strong>Lean</strong>으로 형식화하는 과정에서 축적한 고난도 형식 증명 데이터를 <code>Qwen</code> 오픈 모델 훈련에 투입해 수학적 추론 능력을 크게 끌어올린 실험을 보고했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Lean 형식 증명의 파급]</strong> 리만 가설 주변 정리 Lean 형식화 &rarr; 컴파일러가 100% 검증한 무결점 추론 경로 확보 &rarr; 오픈 모델 Qwen 파인튜닝으로 일반 수학 추론까지 도약
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN 수학·AI 연구자들은 "비록 리만 가설 자체를 푼 것은 아니지만, 미해결 난제를 Lean으로 쪼개 형식화하는 작업 자체가 AI에게 인간 교과서보다 훨씬 순도 높은 논리 커리큘럼을 제공한다"는 점에 주목하며 열띤 방법론 검증을 이어갔습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://arxiv.org/abs/2612.32252" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> arXiv 논문 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=51080492" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (64댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section> <!-- .minor-radar-section -->
"""
