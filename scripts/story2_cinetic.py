# -*- coding: utf-8 -*-
# Story 2: Leonxlnx/cinetic (TRENDING #2)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] Leonxlnx/cinetic : TRENDING #2                    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_cinetic.jpg" alt="Cinetic v3 Motion Design for Coding Agents Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="film" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🎬 오늘 ★670 (총 ★2,975 · 포크 213) · MIT</span>
              <span class="platform-tag">TypeScript / Motion Design</span>
              <span class="platform-tag">Leonxlnx / cinetic</span>
            </div>

            <h2 class="article-headline">
              "코딩 에이전트가 60fps 런치 필름을 직접 연출·컷편집한다" : 코드로 빚는 시네마틱 모션 스튜디오 <code>Cinetic v3</code>
            </h2>

            <div class="article-subheadline">
              대본 리허설부터 Skia·HarfBuzz 정밀 타이포그래피·합성 이펙트·비트 싱크 오디오 믹싱까지 — 영상 파일(<code>1080p60 MP4</code>)과 수정 가능한 소스코드를 동시에 납품하는 에이전트 감독
            </div>
            <p class="article-snippet">
              스타트업 런치 영상 한 편을 외주 제작하려면 수주일의 시간과 수천만 원의 비용이 들던 공식이 무너지고 있습니다. 어제 <code>v3.0.0</code>을 전격 공개하며 오늘 GitHub TypeScript 트렌딩 최상위권(<strong>+670스타</strong>)으로 뛰어오른 <strong><code>Leonxlnx/cinetic</code></strong>은 <code>Claude Code</code>와 <code>Codex</code>에 전문 모션 디자이너의 연출 문법(<code>cinetic-studio</code>)을 이식합니다. 단순히 AI 생성 비디오 클립을 이어 붙이는 대신, Python·Skia·FFmpeg 기반 코드로 한 글자, 한 프레임 단위를 수학적으로 제어해 <strong>완성된 MP4 영상과 언제든 고칠 수 있는 소스 코드</strong>를 함께 뱉어냅니다.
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
              <i data-lucide="flame"></i> 1. 리드: "00:46의 단어 색상만 코랄로 바꾸고 잉크가 튀게 해줘"
            </h3>
            <p>
              기존 텍스트-투-비디오 생성 모델로 제품 홍보 영상을 만들어 본 팀이라면 누구나 같은 벽에 부딪힌다. 모델이 토해낸 4초짜리 MP4 클립은 첫눈엔 그럴듯하지만, 로고 철자가 뭉개지거나 UI 목업이 일그러져도 "여기 이 단어의 폰트 베이스라인만 2픽셀 내리고, 음악 비트에 맞춰 0.3초 일찍 컷 전환해 달라"는 수정이 불가능하다. 영상이 편집 가능한 구조체가 아니라 불투명한 픽셀 덩어리이기 때문이다.
            </p>
            <p>
              <strong><code>Leonxlnx/cinetic</code></strong> v3는 정반대의 철학에서 출발한다. 모션 그래픽을 확산 모델의 확률적 꿈이 아니라 <strong>결정론적 코드와 에이전트의 연출 감각이 만나는 프로그래밍 산출물</strong>로 다룬다. 브리프 한 줄을 넘기면 에이전트는 <code>cinetic-studio</code> 스킬의 연출 가이드에 따라 대본 타이밍을 먼저 리허설하고, 벡터 아트워크와 8종 합성 이펙트를 코드로 짠 뒤, 로컬 리스닝 룸에서 BGM과 효과음 레벨을 맞춰 <strong>1920×1080 60fps MP4</strong>를 렌더링한다. 심지어 나중에 특정 장면의 잉크 색상(<code>ink = "Cobalt"</code> → <code>"Coral"</code>) 한 줄만 바꿔 한 프레임만 다시 검증할 수도 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신은 완성된 영화(MP4)만 받는 것이 아니라, 그 영화를 언제든 다시 편집할 수 있는 살아 있는 소스 코드까지 함께 받는다.</strong> 에이전트가 대본을 쓰고, 아트워크를 움직이고, 음악에 맞춰 컷을 치며, 최종 내보내기까지 스스로 검수한다."
              </p>
              <small>— Cinetic v3.0.0 Studio 아키텍처 핵심 개념 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '비디오 생성 AI' 전성시대에 코드 기반 모션 디자인이 폭주하는가
            </h3>
            <p>
              오늘 오픈소스 생태계에서는 두 개의 거대한 미디어 혁명이 동시에 진행 중이다. 한편에서는 기존 영상을 편집하는 오픈소스 에디터들이 등장했고, 다른 한편에서는 <strong><code>Leonxlnx/cinetic</code></strong>처럼 코딩 에이전트가 애프터이펙트(After Effects)와 리모션(Remotion) 영역을 코드로 대체하는 움직임이 폭발하고 있다. 2026년 12월 16일 릴리스된 <code>v3.0.0</code>은 기존 Cinetic 2의 Remotion 키트에 더해 순수 Python·Skia(<code>skia-python</code>)·HarfBuzz(<code>uharfbuzz</code>)·FFmpeg(<code>libx264</code>)를 직접 구동하는 독립 스튜디오 엔진을 장착했다.
            </p>
            <p>
              개발자와 1인 창업자 입장에서 이는 엄청난 해방이다. <code>npx skills add Leonxlnx/cinetic --skill cinetic-studio</code> 또는 Codex·Claude Code 플러그인 명령 한 줄이면, 제품 스크린샷과 카피 몇 줄만으로 Apple 키노트나 Linear 런치 필름 부럽지 않은 타이포그래피·카메라 무빙·사운드 싱크 영상을 사내 레포지토리 안에서 Git으로 버전 관리하며 찍어낼 수 있기 때문이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 에이전트에게 '편집실'과 '시사회장'을 통째로 차려주는 5단계 연출 엔진
            </h3>
            <p>
              Cinetic v3가 단순히 애니메이션 스크립트만 생성하고 손을 털지 않는 이유는, 전문 영상 프로덕션의 피드백 루프를 <strong>로컬 CLI 검증 도구 세트</strong>로 구현했기 때문이다:
            </p>
            <ul>
              <li><strong>1) 스크립트 리허설 &amp; 페이싱 분석(<code>tempo.py</code>):</strong> 영상 렌더링을 시작하기 전 텍스트 카피의 리듬을 시간축으로 먼저 재생해 보고(<code>Play the words before there is a movie</code>), 러프 컷의 텐션이 떨어지는 구간(Weak seconds)을 수치로 검출한다.</li>
              <li><strong>2) 정밀 타이포그래피 &amp; 8대 합성 이펙트:</strong> <code>uharfbuzz</code>와 <code>skia-python</code>을 결합해 컷 전환 중에도 글자의 베이스라인·외곽선·자간이 1픽셀도 흔들리지 않게 고정하며, <code>fx_preview.py</code>로 마스크·모션 블러 등 8가지 합성 이펙트의 시트(Contact Sheet)를 뽑아 확인한다.</li>
              <li><strong>3) 로컬 리스닝 룸 &amp; 나란히 비교(Side-by-Side Playback):</strong> 배경음악, 내레이션, 효과음(SFX) 트랙을 하나의 그림에 얹어 밸런스를 맞추고, <code>ffprobe</code>·프레임 단위 비교기로 최종 인코딩 무결성을 자동 감사한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Cinetic v3 Studio 에이전트 기반 시네마틱 모션 파이프라인</span>
                <span class="schematic-badge">Skia-Python · uharfbuzz · FFmpeg libx264 · Editable Source</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Brief &amp; Script Timing</div>
                  <div class="schematic-desc">
                    <strong>연출 브리프 · 대본 리허설</strong><br>
                    <code>launch.md</code> 컷 시퀀스 설계<br>
                    사전 텍스트 리듬·휴지기 검증
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Vector &amp; Audio Synthesis</div>
                  <div class="schematic-desc">
                    <strong><code>Skia</code> + <code>HarfBuzz</code> + 오디오 믹스</strong><br>
                    베이스라인 고정 키프레임 애니메이션<br>
                    8종 합성 이펙트 &amp; 사운드 싱크
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Frame QA &amp; Dual Export</div>
                  <div class="schematic-desc">
                    <strong><code>tempo.py</code> · <code>ffprobe</code> 검수</strong><br>
                    약한 구간 재편집 후 1080p60 출력<br>
                    완성 MP4 + 수정 가능한 코드 동시 납품
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="clapperboard" class="showcase-icon"></i>
                <span class="showcase-title">공식 쇼케이스 — Leonxlnx/cinetic v3 1080p60 런치 필름 및 스튜디오 프리뷰</span>
              </div>
              <img src="../assets/images/demo_cinetic.png" alt="Cinetic v3 Launch Film Showcase Frame on GitHub" class="showcase-img">
              <p class="showcase-caption">
                ▲ Leonxlnx/cinetic v3 공식 저장소의 60초 1080p60 런치 필름 쇼케이스 화면. 모든 모션 그래픽, 키프레임 전환, 타이포그래피와 오디오 믹싱이 에이전트가 작성한 코드 기반 Cinetic Studio 워크플로우로 제작되었으며 Git으로 한 줄씩 수정할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 타임라인 GUI에서 '버전 관리되는 모션 코드'로의 대이동
            </h3>
            <p>
              수십 년간 모션 디자인 산업은 Adobe After Effects의 무거운 타임라인과 불투명한 바이너리 프로젝트 파일(<code>.aep</code>) 위에 성을 쌓아 왔다. 제품 UI가 조금만 바뀌어도 디자이너가 레이어를 일일이 다시 캡처하고 키프레임을 옮겨야 했다.
            </p>
            <ul>
              <li><strong>SaaS 마케팅 팀의 워크플로우 혁명:</strong> 제품 코드가 바뀔 때마다 CI/CD 파이프라인이나 코딩 에이전트가 직접 런치 영상 소스의 컴포넌트·카피를 갱신해 새 1080p60 홍보 영상을 빌드하는 시대가 열렸다. <strong>"코드를 커밋하면 제품 문서와 함께 런치 영상도 함께 빌드된다"</strong>는 개념이 현실화되는 순간이다.</li>
              <li><strong>MIT 라이선스와 상업적 자유:</strong> Cinetic은 완전한 MIT 라이선스로 배포되며 로컬 Python·FFmpeg 환경에서 100% 오프라인 렌더링이 가능하다. 클라우드 비디오 생성 API에 매달 수백 달러를 지불하거나 저작권·워터마크 약관에 얽매일 필요가 없다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 브랜드 필름도 Pull Request로 리뷰하는 시대
            </h3>
            <p>
              픽셀을 수작업으로 깎던 시대는 코드로 화면을 빚는 에이전트 디렉터의 등장으로 전환점을 맞았다. 완벽한 첫 컷을 기도하는 대신, 리듬을 측정하고 프레임을 검수하며 마음에 들지 않는 0.5초를 변수 하나 고쳐 다시 뽑아내는 힘 — <code>Cinetic v3</code>가 코딩 에이전트에게 건넨 것은 단순한 렌더러가 아니라 <strong>재현 가능하고 수정 가능한 연출의 문법</strong>이다.
            </p>
            <p>
              다음 제품 출시를 앞두고 있다면, 외주 견적서를 열어보기 전에 당신의 코딩 에이전트에게 첫 번째 20초짜리 시네마틱 브리프를 던져보는 건 어떨까?
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=cinetic+v3+motion+design+coding+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/Leonxlnx/cinetic" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
