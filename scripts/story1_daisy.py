# -*- coding: utf-8 -*-
# Story 1: nullmoth/daisy (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] nullmoth/daisy : COVER STORY                      -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_daisy.jpg" alt="DAISY Static Binary Rewriter Windows to Native Mac Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 28시간 만에 ★415 (+14.5★/h) · Wine·DXVK 없는 정적 바이너리 재작성</span>
              <span class="platform-tag">GitHub New Rising #1</span>
              <span class="platform-tag">nullmoth / daisy</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"에뮬레이터도, Wine도, JIT도 없다" — 윈도우 게임과 32비트 맥 앱을 네이티브 64비트 <code>.app</code>으로 다시 써버리는 정적 바이너리 리라이터 'DAISY'</span>
            </h2>

            <div class="article-subheadline">
              빌드 시점에 x86 PE 바이너리와 Direct3D 셰이더(DXBC)를 64비트 Mach-O와 사전 컴파일된 Metal(<code>.metallib</code>)로 완전히 재작성해 맥 네이티브 앱으로 굽는 정적 재컴파일러 <code>nullmoth/daisy</code>가 공개 28시간 만에 415스타를 돌파했다 (PolyForm Noncommercial 1.0.0)
            </div>
            <p class="article-snippet">
              맥북에서 윈도우 게임이나 고전 VST2 오디오 플러그인, 애플이 카탈리나 이후 죽여버린 32비트 맥 앱을 돌리려면 여태까지 무거운 Wine/CrossOver 번역 레이어나 Rosetta, 혹은 실시간 셰이더 변환 스터터링을 감내해야 했습니다. <strong><code>nullmoth/daisy</code></strong>는 그 판을 아예 뒤집습니다. 사용자가 합법적으로 보유한 게임 폴더나 설치 이미지(<code>.zip</code>·<code>.dmg</code>)를 창 위에 끌어다 놓으면, 빌드 타임에 <strong>기계어와 Direct3D 9/11/12 셰이더를 통째로 64비트 Mach-O와 Metal 라이브러리로 재작성</strong>해 <code>/Applications</code>에 독립 실행 <code>.app</code>을 꽂아줍니다.
            </p>
            <div class="article-action">
              <span>메모 펼치기</span>
              <i data-lucide="chevron-down" class="chevron-icon"></i>
            </div>
          </div>
        </div>

        <div class="article-detail" onclick="event.stopPropagation()">
          <div class="editorial-content">

            <h3 class="editorial-section-title">
              <i data-lucide="flame"></i> 1. 리드: 7시간 만에 네이티브 <code>.app</code>으로 부활한 배틀필드 2, Wine은 없었다
            </h3>
            <p>
              프로젝트 내부 설계 문서(<code>DAISY.md</code>)에 적힌 타임라인은 바이너리 엔지니어들의 상식을 정면으로 건드린다. 첫 커밋을 찍은 시각은 11월 23일 오후 8시 32분. 불과 다섯 시간 반 뒤인 새벽 2시에 3D 월드가 화면에 그려졌고, 오전 3시 24분에는 사운드와 마우스까지 묶인 실행 가능한 <code>.app</code> 번들이 완성됐다. 2005년작 32비트 Direct3D 9 게임 〈배틀필드 2(Battlefield 2)〉 데모가 <strong>단 7시간 만에 순수 macOS 네이티브 앱으로 다시 태어난 순간</strong>이었다.
            </p>
            <p>
              더 충격적인 것은 그 <code>.app</code> 번들 내부다. 흔한 맥용 게이밍 래퍼 안에 들어있는 Wine 프리픽스도, MoltenVK도, DXVK도, Apple Game Porting Toolkit의 D3DMetal도 전혀 들어있지 않았다. 실행 시점에 API 호출을 가로채 통역하는 대신, 아예 처음부터 macOS용 64비트 Mach-O 실행 파일과 Cocoa·Metal·Core Audio로 직결된 자체 런타임으로 바이너리를 <strong>'다시 써버렸기(Rewrite)'</strong> 때문이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '실시간 번역'에서 '빌드 타임 정적 재작성'으로의 전환인가
            </h3>
            <p>
              수십 년간 크로스플랫폼 호환성의 정답은 '동적 번역 레이어(Dynamic Translation Layer)'였다. 하지만 런타임 번역은 두 가지 치명적 대가를 요구한다. 첫째는 Win32/DirectX 호출을 POSIX/Vulkan/Metal로 실시간 중계하며 생기는 CPU·메모리 오버헤드요, 둘째는 게임 플레이 도중 새로운 Direct3D 셰이더가 등장할 때마다 컴파일이 멈추는 '셰이더 컴파일 스터터링(Shader Stuttering)'이다.
            </p>

            <div class="editorial-quote">
              <p>
                "규칙: DAISY는 macOS용으로 프로그램을 <strong>다시 쓴다(REWRITES)</strong>. 번역 레이어는 없다. 빌드된 앱 안에는 Wine, DXVK, DXMT, D3DMetal, MoltenVK, Rosetta, 에뮬레이터, JIT가 일절 들어가지 않으며 게임 실행 중 셰이더 변환도 하지 않는다. 모든 것은 사용자의 Mac에서 <strong>빌드 타임에 단 한 번</strong> 재작성된다."
              </p>
              <small>— NullMoth Systems, nullmoth/daisy 설계 문서 DAISY.md 핵심 원칙 (2026.11 · ★415 · +14.53★/h)</small>
            </div>

            <p>
              DAISY의 사정권은 최신 64비트 윈도우 Direct3D 11·12 프로그램과 32비트 Win32 앱에 그치지 않는다. 애플이 macOS Catalina(10.15)에서 32비트 지원을 영구 퇴출하면서 영영 열리지 않던 <strong>구형 32비트 맥용 SDL·Cocoa·Carbon 앱과 32/64비트 VST2 오디오 플러그인</strong>까지 <code>~/Library/Audio/Plug-Ins</code>의 64비트 Audio Unit과 VST2로 되살려 Logic Pro 안에서 창까지 띄워준다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>pe2mac</code> 정적 리프팅 · DXBC→MSL · 네이티브 Mach-O 링킹
            </h3>
            <p>
              <code>nullmoth/daisy</code> 저장소에 공개된 전체 소스코드는 이 마법이 철저한 정적 분석과 OS 런타임 클린룸 재구현의 산물임을 보여준다. 전체 파이프라인은 크게 네 개의 엔진이 맞물려 돌아간다:
            </p>
            <ul>
              <li><strong>코드 탐색과 정적 재작성(<code>pe2mac/rewrite.py</code>, <code>pe64.py</code>, <code>macho32.py</code>):</strong> PE32/PE64와 32비트 Mach-O 바이너리에서 엔트리포인트, 재배치(Relocation) 타깃, 후보 명령어 블록을 고정점(Fixed Point)까지 반복 추적해 코드와 데이터를 완벽히 분리한다. 예컨대 <code>BF2.exe</code>의 151만 개 명령어를 전수 조사한 뒤 x86-32를 x86-64로 정적 재작성하며, 전체 명령어의 약 95%는 그대로 방출하고 호출 규약·세그먼트·레지스터 폭 차이만 정교하게 치환해 <code>clang</code>·<code>lld</code>로 단일 64비트 Mach-O로 엮는다.</li>
              <li><strong>Direct3D 9/11/12 셰이더 → Metal 사전 컴파일(<code>pe2mac/dxbc.py</code>, <code>runtime/d3d9_shader.c</code>, <code>w64/d3d11.m</code>):</strong> 게임 파일에서 추출하거나 초기 트레이스 실행 중 기록한 셰이더(SM 1~3 및 DXBC 바이트코드)를 Metal Shading Language(MSL)로 변환한 뒤, 하나의 통합 <code>.metallib</code> 아카이브로 구워 번들에 봉인한다. 덕분에 2회차 변환부터는 셰이더 스터터링이 0에 수렴한다.</li>
              <li><strong>OS·오디오·32비트 Carbon 네이티브 런타임(<code>runtime/</code>, <code>w64/</code>, <code>m32/</code>):</strong> 4GB 이하 저주소 공간 로더(<code>loader.c</code>, <code>lowheap.c</code>)가 DLL 임포트와 <code>DllMain</code>을 연결하고, <code>k32_*.c</code>·<code>user32.m</code>·<code>dsound.c</code>가 파일·스레드·GDI·DirectSound/XAudio2를 macOS Cocoa·Core Audio로 직접 처리한다. 32비트 맥 앱과 VST2 플러그인은 <code>m32/carbon.m</code>·<code>objc.m</code>·<code>vsthost.c</code>가 담당한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">DAISY 빌드 타임 정적 바이너리 재작성 아키텍처 (No Wine · No JIT)</span>
                <span class="schematic-badge">PE32/64 &amp; Mac32 → 64-bit Mach-O + .metallib</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Inspect &amp; Dissect (<code>pe2mac/</code>)</div>
                  <div class="schematic-desc">
                    PE32/64 · 32비트 Mach-O · VST2 입력 분석<br>
                    재배치·임포트 클로저 추적 및 코드 블록 고정점 식별<br>
                    <code>dxbc.py</code>로 D3D9/11/12 셰이더 추출·MSL 번역
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Static Rewrite &amp; Link</div>
                  <div class="schematic-desc">
                    <code>rewrite.py</code>로 32→64비트 기계어 사전 재작성<br>
                    해시 기반 모듈 캐싱 + <code>clang</code>/<code>lld</code> Mach-O 링크<br>
                    전체 셰이더를 단일 사전 컴파일 <code>.metallib</code>로 결합
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Native Mac Runtime (<code>w64/</code> · <code>m32/</code>)</div>
                  <div class="schematic-desc">
                    자체 Win32 / D3D9·11·12 → Metal / Core Audio 구현<br>
                    사라진 Carbon·Cocoa 32비트 &amp; VST2 → AU 64비트 심<br>
                    <code>/Applications</code>에 독립 서명 <code>.app</code> 즉시 설치
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — nullmoth/daisy 저장소 및 DAISY 1.1 릴리즈·핵심 컴파일러 트리</span>
              </div>
              <img src="../assets/images/demo_daisy.png" alt="nullmoth/daisy GitHub Repository and DAISY 1.1 Release" class="showcase-img">
              <p class="showcase-caption">
                ▲ 공개 28시간 만에 415스타를 모은 nullmoth/daisy 저장소. pe2mac/ 정적 리라이터, runtime/·w64/ 윈도우 API 및 D3D9·11·12→Metal 런타임, m32/ 32비트 맥·VST2 호환 레이어 전체 소스가 공개되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: CrossOver의 벽과 PolyForm 비상업 라이선스
            </h3>
            <p>
              macOS 생태계에서 윈도우 앱 호환성은 오랫동안 CodeWeavers의 유료 구독형 <strong>CrossOver</strong>(연 $74+)나 Parallels Desktop(연 $99+)이 쥐고 있던 수익성 높은 시장이었다. 게다가 오디오 프로듀서들은 애플이 32비트 지원을 끊으면서 수백만 원어치의 구형 VST2 플러그인을 통째로 버려야만 했다. DAISY는 타사의 저작물을 전혀 재배포하지 않고 <strong>사용자 자신의 맥 로컬 디스크 위에서 합법적 보유 바이너리만 직접 재컴파일</strong>함으로써 저작권 재배포 리스크를 구조적으로 비켜간다.
            </p>
            <ul>
              <li><strong>PolyForm Noncommercial 1.0.0의 방패:</strong> 제작자 NullMoth는 상업적 리패키징 남용을 막기 위해 MIT나 GPL 대신 <code>PolyForm Noncommercial 1.0.0</code>을 선택했다. 개인 연구와 비상업적 사용에는 소스를 통째로 열어두되, 상용 호환성 제품에 무단 편입되는 길은 법적으로 차단한 셈이다.</li>
              <li><strong>남은 과제(Apple Silicon 네이티브 백엔드):</strong> 현재 <code>rewrite.py</code>가 생성하는 Mach-O 64비트 코드는 Intel x86-64를 거쳐 Apple Silicon의 Rosetta 위에서 동작하며, <code>DAISY.md</code>에는 다음 마일스톤으로 순수 <code>arm64</code> 백엔드와 Xcode 독립형 Metal 컴파일러 내장이 명시되어 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 호환성 레이어의 종말, 바이너리의 영구 보존
            </h3>
            <p>
              운영체제가 메이저 업데이트 한 번으로 과거의 ABI와 32비트 명령어를 도려낼 때마다, 수십 년간 인류가 만든 소프트웨어와 게임, 음악 도구는 순식간에 디지털 화석이 되어버렸다.
            </p>
            <p>
              DAISY가 보여준 해법은 명쾌하다. 과거를 흉내 내는 무거운 가상 머신이나 번역기 위에 기대지 말고, 바이너리의 뼈대를 해부해 오늘날의 네이티브 기계어와 GPU 언어로 다시 빚어내라는 것. 이제 Apple Silicon용 <code>arm64</code> 백엔드까지 연결되는 날, 맥북 위의 소프트웨어 역사는 더 이상 애플의 OS 지원 종료표에 좌우되지 않을지도 모른다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=daisy+nullmoth+windows+to+mac+binary+rewriter" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/nullmoth/daisy" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
