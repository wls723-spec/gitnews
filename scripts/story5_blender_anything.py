# -*- coding: utf-8 -*-
# Story 5: TiElixir/blender-anything (EARLY SUPERNOVA - Phone Video to Real-Scale Blender 3D Scene)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] TiElixir/blender-anything                         -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_blender_anything.jpg" alt="Blender Anything Phone Video to Real-Scale 3D Scene Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="box" style="width:12px;height:12px;fill:#fff;"></i> EARLY SUPERNOVA</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 공개 9.8시간 만에 ★225 (22.9★/h) · Blender 5 · MIT</span>
              <span class="platform-tag">Spatial AI Skill</span>
              <span class="platform-tag">TiElixir / blender-anything</span>
            </div>

            <h2>스마트폰으로 방을 한 바퀴 찍으면, AI 에이전트가 실제 치수까지 재서 Blender 3D 씬으로 복원한다 : <code>blender-anything</code></h2>

            <div class="article-subheadline">
              카메라 경로 역산(0.8~1.6cm 오차) · 로봇청소기 평면도 교차 검증 · 노출/글로우 조명 매칭 · "측정됨 vs 추정됨" 증거 리포트까지 출력하는 공간 재구성 스킬
            </div>
            <p class="article-snippet">
              현실 공간을 3D로 옮길 때 포토그래메트리나 가우시안 스플래팅은 수정 불가능한 뭉개진 메시를 뱉고, 이미지-투-3D AI는 치수와 조명 원리를 제멋대로 왜곡합니다. 오늘 GitHub B1 버킷 최고 속도로 터진 <strong><code>TiElixir/blender-anything</code></strong>(9.8시간 만에 <strong>225스타</strong>, 시간당 <strong>22.9★/h</strong>)은 휴대폰 영상 하나와 기준 치수 한 개(바닥 타일 60cm 등)만 주면, AI 에이전트가 <strong>카메라 궤적을 풀고 실제 미터 단위 편집 가능 Blender 지오메트리와 조명·노출까지 재건축</strong>해 줍니다. 로봇청소기 앱의 지도 스크린샷을 교차 검증기로 쓰는 기발한 발상까지 결합해 실무 3D 아티스트들의 탄성을 자아냈습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 뭉개진 3D 스캔 덩어리가 아니라, 클릭해서 문도 열고 빛도 바꿀 수 있는 '진짜 Blender 씬'
            </h3>
            <p>
              건축 인테리어, VFX 프리비즈, 인디 게임 레벨 디자인 현장에서 현실의 방이나 거리를 3D로 복원하는 일은 늘 두 가지 극단 중 하나를 강요받아 왔다. 레이저 LiDAR 스캐너나 수백 장 사진 기반 포토그래메트리를 돌리면 겉보기엔 그럴듯하지만 가구와 벽이 한 덩어리로 들러붙은 수백만 폴리곤의 '수정 불가능한 석고상'이 나온다. 반대로 생성형 3D AI에 사진을 넣으면 깔끔해 보이지만 정작 문 높이가 몇 미터인지, 카메라 초점거리가 몇 mm인지 전부 엉터리다.
            </p>
            <p>
              오늘 공개 10시간도 채 되지 않아 <strong>225스타(22.9★/h)</strong>로 폭발한 <strong><code>TiElixir/blender-anything</code></strong>은 접근법 자체가 완전히 다르다. 3D 지오메트리를 블랙박스 확산 모델에 맡기는 대신, 코딩 에이전트에게 <strong>사진측량·기하학 솔버·물리 조명 피팅 Python 스크립트 도구함</strong>을 쥐여주고 Blender 5 안에서 직접 깔끔한 사각형·원통·천·조명 코드를 짜서 조립하게 만든다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>영상에 단 한 번도 보이지 않은 뒷면은 추측이라고 솔직하게 라벨을 붙인다.</strong> 모든 물체마다 실측(measured)·추정(estimated)·추측(guessed) 여부와 센티미터 단위 오차 리포트를 함께 제출해야 비로소 엔지니어링 도구다."
              </p>
              <small>— TiElixir/blender-anything 설계 철학 및 정확도 검증 노트 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "로봇청소기 지도가 내 방의 기하학 검수관으로 변신한다"
            </h3>
            <p>
              이 프로젝트가 화제를 모은 백미 중 하나는 집 안을 굴러다니는 <strong>로봇청소기 평면도 스크린샷을 2차 기하학 검증기로 활용하는 트릭</strong>이다. 단안(Monocular) 스마트폰 영상만으로 벽 각도와 방 전체 비율을 풀다 보면 원근 착시로 벽이 휘거나 스케일이 틀어지기 쉽다. 이때 로봇청소기 앱에 저장된 5cm 격자 기반 라이다 지도를 함께 건네주면, 솔버가 계산한 19° 경사 벽을 청소기 지도(18°)와 대조해 오차 5% 이내로 스케일과 평면 윤곽을 교정해 낸다.
            </p>
            <p>
              정량 벤치마크 역시 꼼꼼하다. 야간 실내 씬(<code>night room</code>)과 야외 뜰 씬(<code>courtyard</code>) 검증에서 24개 프레임 카메라를 <strong>24/24(100%) 해결</strong>하며 카메라 위치 오차 <strong>0.8~1.6cm</strong>, 초점거리 <code>636~642px</code>(실제 640px), 노출 오차 <strong>0.01~0.2 스톱</strong>을 기록했다. 실제 흔들림과 블러가 있는 33초 손촬영 방 영상에서도 38프레임 중 32프레임을 마킹 중앙값 1.6px 오차로 풀어내며 실제 방 치수 대비 약 5% 이내 복원에 성공했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 6단계 <code>Look → Mark → Solve → Build → Match → Compare</code> 자기교정 루프
            </h3>
            <p>
              <code>blender-anything</code>은 Claude Code 플러그인(<code>SKILL.md</code>)과 12종의 독립 Python 스크립트(<code>numpy</code>·<code>scipy</code>·<code>pillow</code> + <code>ffmpeg</code> + Blender 5)가 맞물려 돌아가는 폐쇄 루프 파이프라인이다:
            </p>
            <ul>
              <li><strong>1) Look &amp; Mark (관찰과 특징점 마킹):</strong> <code>frames.py</code>가 영상에서 프레임을 뽑아 픽셀 격자 시트를 만들면, 에이전트가 타일 모서리·문틀·나사·가구 꼭짓점의 좌표를 프레임별로 추적한다.</li>
              <li><strong>2) Solve &amp; Scan Cross-Check (연립 번들 조정):</strong> <code>solve_scene.py</code>가 카메라 경로와 벽/바닥/천장 평면, 물체 좌표를 동시에 풀고 표준 오차를 계산한다. iPad LiDAR(벽간 오차 2.2cm)·RealityScan PLY(1.3cm)·로봇청소기 지도가 있다면 <code>scan.py</code>로 교차 검증한다.</li>
              <li><strong>3) Build, Match Light &amp; Compare (렌더 대조 반복):</strong> <code>blender/kit.py</code>가 편집 가능한 지오메트리·천·조명을 생성한 뒤 <code>fit_look.py</code>로 스마트폰의 자동 노출 변화와 렌즈 글로우까지 맞추고, <code>compare.py</code>로 원본 영상 프레임과 나란히 겹쳐 색상 비율과 윤곽이 어긋난 부분을 수정하는 루프를 반복한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">TiElixir/blender-anything 영상 기반 실측 3D 재구성 6단계 파이프라인</span>
                <span class="schematic-badge">0.8~1.6cm Pose Error · Vacuum Map Check · Blender 5 · MIT</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Extract &amp; Multi-Sensor Anchor</div>
                  <div class="schematic-desc">
                    <strong><code>frames.py</code> + 기준 치수 1개</strong><br>
                    바닥 타일(60cm)·벽돌 실측 스케일<br>
                    로봇청소기 지도 / LiDAR PLY 보조 검증
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Bundle Solve &amp; Kit Build</div>
                  <div class="schematic-desc">
                    <strong><code>solve_scene.py</code> → <code>kit.py</code></strong><br>
                    카메라 6DoF 경로·초점거리 동시 산출<br>
                    수정 가능한 순수 Blender 5 씬 조립
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Exposure Fit &amp; Diff Loop</div>
                  <div class="schematic-desc">
                    <strong><code>fit_look.py</code> + <code>compare.py</code></strong><br>
                    폰 자동노출·렌즈 글로우·태양각 역산<br>
                    실측/추정/추측(cm) 증거 테이블 발행
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layers" class="showcase-icon"></i>
                <span class="showcase-title">실제 3D 재구성 비교 화면 — TiElixir/blender-anything GitHub 저장소</span>
              </div>
              <img src="../assets/images/demo_blender_anything.png" alt="Blender Anything Real Film Frame vs Rebuilt Blender Render Comparison" class="showcase-img">
              <p class="showcase-caption">
                ▲ TiElixir/blender-anything 공식 저장소의 원본 영상 vs Blender 5 재구성 비교 화면. LED 스탠드가 켜진 야간 실내와 햇빛이 드는 야외 중정 씬 모두 벽면 각도, 가구 비율, 그림자 방향, 램프 글로우까지 원본 프레임과 정밀하게 일치한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: "불투명한 3D 생성 API 대신 코드 기반 에이전트 스킬이 3D 시장을 삼킨다"
            </h3>
            <p>
              이번 주 오픈소스 3D 생태계는 놀라운 수렴을 보여주고 있다. 12월 15일 <code>blender-skills</code>(95종 아티스트 스킬), 12월 16일 <code>Anyone3D</code>(단일 사진→셰이프 키 페이셜 3D), 그리고 오늘 <code>blender-anything</code>(폰 영상→실측 공간 씬)까지 모두 <strong>독점 SaaS 3D 생성 플랫폼이 아니라 Blender 위에서 에이전트가 직접 Python 파이프라인을 구동하는 방식</strong>으로 진화했다.
            </p>
            <ul>
              <li><strong>실무 투입의 핵심 조건, 편집 가능성과 오차 투명성:</strong> 유료 3D SaaS가 내주는 GLB 덩어리는 고객이 "의자만 오른쪽으로 20cm 옮기고 창문 빛을 바꾸자"고 하면 쓸 수 없다. 반면 <code>blender-anything</code>은 모든 객체가 분리된 일반 Blender 메시이며, 유리·거울·나무·군중처럼 단안 영상으로 안 되는 영역은 억지로 지어내지 않고 포토그래메트리를 쓰라고 솔직히 안내한다.</li>
              <li><strong>로컬 연산과 프라이버시 경계:</strong> <code>solve_scene.py</code>와 Blender 렌더링은 모두 사용자 PC에서 100% 로컬로 돌아가지만, 특징점 마킹을 위해 추출된 프레임 이미지는 비전 코딩 에이전트 API로 전달된다. 민감한 사내 공간이나 주거지 촬영 시 어떤 모델 프로바이더를 연결할지는 사용자의 선택이 중요해진다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 현실 세계의 모든 방이 코딩 에이전트의 <code>.blend</code> 소스로 열린다
            </h3>
            <p>
              측량 장비나 비싼 LiDAR 리그가 없어도 주머니 속 스마트폰으로 30초 걸어 다니며 찍은 영상과 로봇청소기가 그려둔 방 구조 캡처 한 장이면 충분하다. 에이전트는 그것을 뭉뚱그려 흉내 내는 대신 자를 대고, 빛을 맞추고, 자신이 어디까지 측정했고 어디부터 추측했는지 보고서까지 써서 내놓는다.
            </p>
            <p>
              물리 세계와 3D 디지털 트윈 사이의 문턱이 오늘 또 한 번, MIT 오픈소스 스킬 하나만큼 낮아졌다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=blender-anything+phone+video+to+Blender+3D+agent+skill" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/TiElixir/blender-anything" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
