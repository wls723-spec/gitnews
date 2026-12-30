# -*- coding: utf-8 -*-
# Story 2: DeadInternetStudios/wet-pixels

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] DeadInternetStudios/wet-pixels                    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_wet_pixels_dec31.jpg" alt="Wet Pixels 2D Pixel Art Dynamic 3D Lighting Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> GAME ENGINE #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 공개 5.4시간 만에 ★1,670 (308★/h · MIT · v0.2.0-alpha.1)</span>
              <span class="platform-tag">AI Agent Skill (/pixel) + Python + Godot 3D Lighting</span>
              <span class="platform-tag">DeadInternetStudios / wet-pixels</span>
            </div>

            <h2>
              "픽셀 아티스트들에게 미안하다"… 2D 도트 그림 한 장에 3D 실시간 조명과 빗물을 불어넣는 엔진 <code>Wet Pixels</code>
            </h2>

            <div class="article-subheadline">
              에이전트 명령(<code>/pixel</code>)으로 일관된 팔레트·노멀 맵·발 디딤 접지·손 소켓을 자동 조립하고, Godot에서 실시간 3D 동적 광원·바람·강우 반사까지 구현하는 MIT 툴킷
            </div>
            <p class="article-snippet">
              오늘 새벽 공개된 지 단 <strong>5.4시간 만에 1,670개의 스타(시간당 308★)</strong>를 쓸어 담은 극초신성 <strong><code>DeadInternetStudios/wet-pixels</code></strong>는 AI 게임 그래픽의 고질적 난제였던 '도트 뭉개짐과 평면적 조명'을 정면으로 돌파합니다. 여우 검사가 빗속 달문 아래서 번개를 패링하는 순간 카메라가 3D 측면으로 회전하며 페인트·노멀·그림자·수면 반사 레이어를 쪼개 보여주는 데모 영상은 인디 게임 개발 커뮤니티를 단숨에 충격에 빠뜨렸습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 패링 순간 멈춰 선 빗물, 그리고 도트 위로 미끄러지는 3D 붉은 섬광
            </h3>
            <p>
              AI 이미지 생성 모델이 아무리 사실적인 일러스트를 쏟아내도, 실제 2D 픽셀 아트 게임을 만드는 인디 개발자들에게 AI 아트는 그림의 떡이었다. 한 장의 그림 안에서도 픽셀 격자 크기가 제멋대로 뒤섞이고, 걷기 애니메이션을 뽑으면 캐릭터의 발이 바닥 위에서 빙판처럼 미끄러지며, 외곽선이 프레임마다 지글거리고, 지붕 아래로 비가 뚫고 내리기 때문이다. 결국 게임 엔진에 들어가는 순간 아티스트가 일일이 도트를 다시 찍어야 했다.
            </p>
            <p>
              오늘 <code>v0.2.0-alpha.1</code>으로 공개되자마자 시간당 300개가 넘는 스타를 기록한 <strong><code>DeadInternetStudios/wet-pixels</code></strong>는 첫 화면에 <em>"Pixel artists, I'm sorry."</em>라는 도발적인 한 줄을 내걸었다. 공개된 32초짜리 <code>Moon Gate</code> 데모에서 2D 픽셀 여우 검사가 빗속에서 적의 공격을 패링하는 순간, 화면이 정지하고 3D 카메라가 무대 옆으로 선회한다. 그림은 2D 픽셀 그대로 정지해 있는데, 붉은 광원과 그림자, 웅덩이의 반사광이 여우의 가면과 석조 기둥의 요철을 따라 실시간으로 훑고 지나간다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>캔버스 위에서는 진짜 2D 픽셀 아트다. 하지만 게임 엔진 안에서는 그 동일한 픽셀들이 살아 움직이는 스마트 오브젝트가 된다. 한 장면의 난제를 풀 때마다, 그 해법은 다음 장면에서 재사용할 수 있는 공학 도구가 된다.</strong>"
              </p>
              <small>— DeadInternetStudios/wet-pixels 공식 선언문 및 README</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '프롬프트 복권'에서 '컴파일 가능한 2D/3D 하이브리드 파이프라인'으로
            </h3>
            <p>
              <code>Wet Pixels</code>가 단순한 도트 변환 필터나 LoRA 모델이 아니라 하나의 <strong>픽셀 그래픽 컴파일러</strong>로 폭발적인 호응을 얻은 이유는, 기존 픽셀 아트 파이프라인의 10가지 고질병(불일치 팔레트, 혼합 픽셀 크기, 평면 조명, 발 미끄러짐, 외곽선 깜빡임, 깨진 시차, 정적 그림자, 지붕 관통 빗물)을 생성형 AI의 추측에 맡기지 않고 결정론적 <code>pixel</code> CLI와 스키마로 통제하기 때문이다.
            </p>
            <p>
              개발자는 Claude Code(<code>/pixel</code>)나 Codex(<code>$pixel</code>)에 리포지토리를 연결해 "내 달리기 사이클에서 발이 미끄러지는 프레임을 찾아내라" 혹은 "단풍나무 팔레트 램프에 맞춰 톤을 제한하라"고 지시할 수 있다. LLM은 로컬 Python/Pillow 기반 <code>pixel</code> 툴킷을 직접 호출해 스프라이트 시트와 프레임 데이터를 검증·내보내기하고, 이를 Godot 엔진의 실시간 조명·날씨 시뮬레이션에 곧바로 꽂아 넣는다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 색상 램프 양자화, 이동성 돌풍(Gust) 커브, 그리고 스마트 소켓
            </h3>
            <p>
              <code>docs/light.md</code>와 <code>docs/weather.md</code> 등 기술 문서에 공개된 <code>Wet Pixels</code>의 렌더링 메커니즘은 고전 도트 감성과 현대 물리 셰이더의 정교한 결합체다:
            </p>
            <ul>
              <li><strong>1) 램프(Ramp) 기반 톤 제한 조명 컴파일러:</strong> 3D 광원을 그냥 2D 도트에 덧씌우면 픽셀 아트 특유의 색감이 탁한 그라데이션으로 망가진다. <code>Wet Pixels</code>는 <code>ramps.json</code>에 어두운 색부터 밝은 색까지 2~15개의 엄격한 잉크 램프를 정의하고, RGB 제곱 휘도 비교와 <code>lift</code>/<code>drop</code> 이동 한도·<code>gain_steps</code> 계단 양자화를 적용해 그림자와 하이라이트가 반드시 지정된 팔레트 내부에서만 움직이도록 보장한다.</li>
              <li><strong>2) 물리 스프링 기반 이동 돌풍(Travelling Wind) &amp; 지붕 차폐:</strong> <code>weather.md</code>의 바람 엔진은 무대 픽셀 단위 속도(<code>speed</code>)와 깊이별 경사(<code>slant</code>), 그리고 액터별 주파수·감쇠(<code>bend: {"hz": 0.9, "damping": 0.35}</code>) 응답 커브를 공유해 나뭇가지와 천이 비대칭 홀드 경계에서도 자연스럽게 출렁인다. 동시에 지붕/차폐(Shelter) 테스트를 통해 비가 실내를 관통하지 못하게 막는다.</li>
              <li><strong>3) 스마트 손 소켓(Hand Socket)과 비-Godot 범용 내보내기:</strong> 걷기 사이클 내내 손에 쥔 랜턴이나 검·낚싯대의 위치와 광원 좌표를 묶어주는 소켓 시스템을 제공하며, Godot 없이도 <code>pixel export --no-godot</code> 명령으로 PNG 스프라이트 시트와 프레임 JSON 데이터를 즉시 추출해 Unity·Unreal·웹 캔버스 어디에나 이식할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Wet Pixels AI 스킬 &amp; 2D-3D 하이브리드 픽셀 조명 컴파일 파이프라인</span>
                <span class="schematic-badge">MIT Open Source · v0.2.0-alpha.1 · Python + Godot</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent Skill &amp; CLI</div>
                  <div class="schematic-desc">
                    <strong><code>/pixel</code> · <code>$pixel</code> · <code>pixel</code> CLI</strong><br>
                    프레임 타이밍·발 미끄러짐 정밀 검수<br>
                    <code>pixel proof</code> 3배율 교정 &amp; JSON 추출
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Ramp &amp; Physics Compiler</div>
                  <div class="schematic-desc">
                    <strong><code>ramps.json</code> · <code>weather</code> Engine</strong><br>
                    노멀/페인트/그림자 분리 및 팔레트 양자화<br>
                    이동성 돌풍(Gust) 스프링·지붕 비 차폐
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Godot &amp; Universal Output</div>
                  <div class="schematic-desc">
                    <strong>실시간 3D 조명 + 스마트 소켓</strong><br>
                    수면 반사·시간대·동적 광원 실시간 합성<br>
                    <code>--no-godot</code> 범용 PNG/JSON 시트 출력
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="gamepad-2" class="showcase-icon"></i>
                <span class="showcase-title">Moon Gate 3D 레이어 분리 &amp; 동적 빗물 조명 실구동 데모 — Wet Pixels</span>
              </div>
              <img src="../assets/images/demo_wet_pixels_dec31.png" alt="Wet Pixels GitHub Moon Gate dynamic lighting showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>DeadInternetStudios/wet-pixels</code> 저장소의 <code>Moon Gate</code> 실제 구동 화면. 동일한 2D 픽셀 스프라이트 위에서 페인트·노멀·동적 그림자·수면 반사 레이어가 분리되어 실시간 3D 붉은 광원과 빗줄기가 반응한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 산업적 파장과 창작 생태계의 변화: '에셋 복권'에서 '1인 스튜디오의 엔진화'로
            </h3>
            <p>
              수년간 픽셀 아트 게임 시장은 <em>옥토패스 트래블러</em> 같은 HD-2D 스타일의 등장 이후 눈높이가 급격히 높아졌지만, 소규모 인디 팀이 2D 도트에 노멀 맵과 실시간 광원·날씨 물리까지 일일이 수작업으로 입히기에는 제작 단가가 너무 높았다. <code>Wet Pixels</code>는 그 격차를 MIT 오픈소스 툴킷 하나로 허물어버렸다.
            </p>
            <ul>
              <li><strong>AI 스킬과 결정론적 검증의 모범 사례:</strong> 코딩 에이전트가 모든 픽셀을 임의로 다시 그리는 대신, 엄격한 스키마와 <code>pixel doctor</code>·<code>pixel proof</code> 헬스 체크를 통해 검증된 자산만 컴파일하도록 설계함으로써 "AI가 만든 티가 나는 이질적 도트" 문제를 공학적으로 해결했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "도트는 정지해 있고, 빛과 비만 살아 숨 쉰다"
            </h3>
            <p>
              좋은 기술은 예술의 영혼을 대체하는 것이 아니라, 창작자가 두려워하던 반복 노동의 벽을 치워준다. <strong><code>Wet Pixels</code></strong>가 픽셀 아티스트들에게 농담처럼 건넨 미안함 이면에는, 이제 단 한 명의 인디 개발자도 숨 막히는 빗속의 3D 픽셀 월드를 스스로 빚어낼 수 있다는 새로운 시대의 축포가 울리고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=wet+pixels+DeadInternetStudios+godot+pixel+art" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/DeadInternetStudios/wet-pixels" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
