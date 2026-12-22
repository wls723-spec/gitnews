# -*- coding: utf-8 -*-
# Story 1: ruvnet/RuView (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] ruvnet/RuView : COVER STORY                       -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_ruview_dec23.jpg" alt="RuView WiFi DensePose Spatial Intelligence Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★1,237 (총 ★109,633 · MIT) · v0.9.6-beta.1</span>
              <span class="platform-tag">Rust + ESP32-CSI / Spatial AI</span>
              <span class="platform-tag">ruvnet / RuView</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"카메라를 끄고 공유기를 켜라" : 9달러짜리 ESP32와 와이파이 전파로 벽 너머 호흡·자세까지 읽어내는 <code>RuView</code></span>
            </h2>

            <div class="article-subheadline">
              카메라·LiDAR·클라우드 구독 제로 — 8KB 양자화 인코더(Held-out 82.3%)·Home Assistant/Matter 브리지·WASM 엣지 모듈로 무장한 물리 공간 지능의 완성
            </div>
            <p class="article-snippet">
              가정용 스마트홈 보안과 독거노인 낙상 감지는 오랫동안 "거실에 카메라를 달아 사생활을 포기할 것인가, 아니면 고가 웨어러블을 찰 것인가"라는 양자택일에 갇혀 있었습니다. 오늘 GitHub 트렌딩 1위(<strong>+1,237스타</strong>, 누적 ★109,633)를 다시 장악한 Rust 기반 오픈소스 <strong><code>ruvnet/RuView</code></strong>는 9달러짜리 ESP32 노드와 이웃집 공유기 전파의 채널 상태 정보(CSI)를 낚아채 벽 너머 사람의 17개 관절 키포인트, 호흡수(0.1~0.5Hz), 심박수까지 로컬에서 실시간 복원해 냅니다.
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
              <i data-lucide="flame"></i> 1. 리드: 렌즈 없는 어둠 속, 공유기 전파가 벽 너머의 숨결을 그리다
            </h3>
            <p>
              불이 완전히 꺼진 새벽 2시, 침실에는 렌즈가 달린 카메라도, 침대 매트 아래 압력 센서도, 손목 위 스마트워치도 없다. 책상 구석에 꽂힌 9달러짜리 <code>ESP32-S3</code> 보드 하나가 집 안과 옆집 공유기에서 뿜어져 나오는 6개 채널의 와이파이 전파를 묵묵히 수신할 뿐이다. 사람이 뒤척이고 숨을 들이마실 때마다 방 안을 채운 전파의 위상(Phase)과 진폭이 미세하게 일그러지는데, 터미널 화면 위에서는 그 보이지 않는 전파의 물결이 17개 관절을 가진 인간의 실루엣과 분당 호흡수(BPM) 그래프로 실시간 환원된다.
            </p>
            <p>
              <strong><code>ruvnet/RuView</code></strong>(WiFi DensePose)는 바로 이 물리학적 직관을 1,463개 테스트가 통과된 Rust 1.85+ 상용급 공간 지능 스택으로 구현한 오픈소스 프로젝트다. 오늘 하루에만 <strong>1,237개의 스타</strong>를 추가하며 누적 <strong>109,633스타</strong>를 돌파한 배경에는, 단순한 연구 데모를 넘어 12월 릴리스(<code>v0.9.6-beta.1</code> / <code>v3899</code>)에서 보여준 극단적인 실전성—<strong>Home Assistant MQTT 자동 등록(HA-DISCO)</strong>, <strong>Apple Home(HAP-1.1)·Matter 브리지</strong>, 그리고 <strong>단 8KB 크기(4-bit 양자화)의 사전학습 모델</strong>—가 자리 잡고 있다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>모든 와이파이 공유기는 이미 당신의 공간을 전파로 채우고 있다. 사람이 움직이고 숨 쉴 때 그 전파는 측정 가능한 방식으로 교란된다. RuView는 카메라도 웨어러블도 클라우드 수수료도 없이, 물리 법칙만으로 공간을 읽는 엣지 플랫폼이다.</strong>"
              </p>
              <small>— ruvnet/RuView 공식 문서 및 Cognitum Seed 에코시스템 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: "가짜 100% 정확도"를 스스로 철회하고 증명한 정직한 공간 AI의 이정표
            </h3>
            <p>
              오픈소스 하드웨어·AI 프로젝트들이 흔히 빠지는 함정은 단일 환경 과적합 수치를 부풀려 광고하는 것이다. RuView가 최근 개발자 커뮤니티에서 다시 폭발적인 신뢰를 얻은 결정적 계기는 오히려 <strong>스스로의 과장 수치를 철회한 투명성</strong>에 있다. 개발진은 과거 단일 클래스 녹화에서 나왔던 "100% 재실 감지" 수치를 공식 폐기하고, Hugging Face(<code>ruvnet/wifi-densepose-pretrained</code>)에 공개한 v2 인코더의 비지도 홀드아웃(Held-out) <strong>시간적 트리플렛(Temporal-Triplet) 정확도 82.3%</strong>(원시 66.4% 대비 상승)를 정직한 벤치마크로 못 박았다.
            </p>
            <p>
              동시에 <code>v0.9.6-beta.1</code> 패치 배치에서는 관측 대시보드(Observatory)가 데모 데이터를 실시간 측정값처럼 오인하게 만들던 UI를 뜯어고쳐 영구 데모 배너를 박았고, <code>@ruvnet/ruview</code> NPM 메타하네스에 <code>claim-check</code>와 <code>verify</code> 결정론적 검증 명령까지 심었다. "클라우드 월 구독료 3만 원짜리 가정용 보안 카메라를 집 안에 들이기 싫은" 수많은 엔지니어와 스마트홈 유저들이 RuView로 몰려드는 이유다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 9달러 ESP32 CSI 스트리밍 · 8KB 엣지 모델 · Matter 21종 엔티티
            </h3>
            <p>
              RuView의 아키텍처는 <strong>ESP32-S3/Realtek RAC1 물리 전파 수집</strong>, <strong>Rust/WASM 신호 처리 및 바이탈 커널</strong>, <strong>HOMECORE/Matter 로컬 자동화 브리지</strong>라는 3단계 수직 파이프라인으로 동작한다:
            </p>
            <ul>
              <li><strong>1) 다중 채널 CSI 수집 &amp; 30초 SNN 적응:</strong> $9 수준의 ESP32 메시 노드들이 6개 WiFi 채널을 순회하며 이웃 공유기의 전파 반사까지 무료 레이더 조명으로 활용한다. 스파이킹 신경망(SNN)은 30초 이내에 방 안 가구 배치와 배경 RF 지문을 로컬 학습해 문 열림·가구 이동·사람 진입을 즉시 구분한다.</li>
              <li><strong>2) 랩드 위상 대역필터(0.1~0.5Hz) &amp; 8KB DensePose:</strong> <code>wifi-densepose-signal</code> 크레이트는 CSI의 랩드 위상(Wrapped Phase)에 0.1~0.5Hz 대역통과 필터와 순환 분산(Circular Variance) 분석을 걸어 비접촉 호흡수와 심박수를 추출한다. 4비트 양자화로 8KB까지 압축된 인코더는 라즈베리 파이에서도 마이크로초 단위로 17개 인체 관절 키포인트를 추론한다.</li>
              <li><strong>3) 21개 시맨틱 상태 &amp; 암호화 증명 체인:</strong> <code>--mqtt</code> 플래그 하나면 Home Assistant에 노드당 21개 엔티티(원시 신호 11종 + 추론 상태 10종: 수면 중, 낙상 위험 상승, 노인 무활동 이상, 침대 이탈, 화장실 점유 등)가 즉시 등록되며, 모든 센싱 이벤트는 <code>Ed25519</code> 증인 체인(Witness Chain)으로 변조 불가능하게 서명된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">RuView 비접촉 WiFi 공간 지능 &amp; 엣지 스마트홈 파이프라인</span>
                <span class="schematic-badge">ESP32-CSI · Rust Signal Kernel · 8KB Model · Matter/HA-DISCO</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. RF CSI &amp; SNN Calibration</div>
                  <div class="schematic-desc">
                    <strong>$9 ESP32-S3 메시 노드</strong><br>
                    6채널 주변 WiFi 전파 교란 포착<br>
                    30초 내 실내 배경 지문 로컬 학습
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Rust/WASM Vitals &amp; Pose</div>
                  <div class="schematic-desc">
                    <strong>0.1~0.5Hz 호흡·심박 &amp; 17키포인트</strong><br>
                    4-bit 8KB DensePose 마이크로초 추론<br>
                    Ed25519 증인 체인·개인정보 경계 서명
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. HOMECORE &amp; Matter Bridge</div>
                  <div class="schematic-desc">
                    <strong>21종 시맨틱 상태 즉시 노출</strong><br>
                    HA-DISCO MQTT · HAP-1.1(Siri) 연동<br>
                    서명된 WASM 엣지 자동화 실행
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout-dashboard" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 &amp; 공간 지능 데모 — ruvnet/RuView WiFi DensePose</span>
              </div>
              <img src="../assets/images/demo_ruview_dec23.png" alt="ruvnet RuView WiFi DensePose real-time pose and vital sign monitoring demo" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/ruvnet/RuView 공식 저장소의 실시간 WiFi DensePose 시각화 화면. 카메라 없이 일반 공유기와 저가형 ESP32 CSI 수신기만으로 벽 너머 사람의 17개 관절 자세 추정, 심박수(72 BPM), 호흡수(16 RPM), 재실 여부를 동시 복원하는 구조를 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 프라이버시 분기점: 카메라 클라우드 구독 모델의 균열
            </h3>
            <p>
              아마존 링(Ring), 구글 네스트(Nest), 애플 홈킷 시큐어 비디오가 수십억 달러 시장을 구축한 방식은 명확했다. 거실과 침실에 고해상도 광학 카메라를 팔고, 그 영상을 클라우드로 올려 AI로 분석해 주는 대가로 매달 구독료를 받는 모델이다. 하지만 거실에 렌즈가 달린 기기를 들이는 순간 사생활 유출과 클라우드 서버 침해라는 원천적 공포가 뒤따른다.
            </p>
            <ul>
              <li><strong>광학 영상 제로(Zero-Pixel)의 규제·심리적 우위:</strong> RuView는 애초에 픽셀 이미지 자체가 생성되지 않으므로 요양원·병원·어린이집·가정 침실처럼 카메라 설치가 법적·윤리적으로 불가능한 사각지대에 곧바로 진입한다.</li>
              <li><strong>원격 에이전트 안전장치와 생태계 확장:</strong> <code>@ruvnet/ruview</code> MCP 서버는 읽기 전용을 기본으로 강제하고, 하드웨어 접근에는 <code>device-access</code> 권한을, 펌웨어 플래싱에는 HTTP 원격 차단을 걸어 가정 내 RF 센서를 AI 에이전트가 악용할 여지까지 봉쇄했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 가장 완벽한 감시는 아무것도 찍지 않는 것이다
            </h3>
            <p>
              수십 년간 스마트홈 업계는 집 안을 이해하려면 더 선명한 4K 렌즈와 더 큰 클라우드 데이터센터가 필요하다고 믿어 왔다. 그러나 물리학은 이미 집 안 구석구석에 공짜 레이더망을 깔아 두었다.
            </p>
            <p>
              MIT 라이선스로 풀린 <strong><code>RuView</code></strong>가 던진 화두는 명쾌하다: 미래의 집은 우리를 '촬영'하는 카메라가 아니라, 9달러짜리 칩 위에서 우리의 숨결과 안전만을 조용히 '감지'하는 오픈소스 전파 지능으로 움직일 것이다.
            </p>

            <div class="project-links">
              <a href="https://cognitum.one" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> Cognitum 공식 사이트 방문
              </a>
              <a href="https://www.youtube.com/results?search_query=RuView+WiFi+DensePose+ESP32" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/ruvnet/RuView" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
