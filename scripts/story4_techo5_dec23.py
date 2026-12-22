# -*- coding: utf-8 -*-
# Story 4: HuskerMinion/techo5 (Your Echo, Rebuilt with Alpine Linux & Home Assistant)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 4] HuskerMinion/techo5 : HARDWARE LIBERATION        -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_techo5_dec23.jpg" alt="TECHO5 Alpine Linux Echo Hardware Liberation Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> HARDWARE FREEDOM #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔓 오늘 ★355 (총 ★1,901 · MIT) · v1.6.86 출시</span>
              <span class="platform-tag">Go + Alpine Linux / Smart Display OS</span>
              <span class="platform-tag">HuskerMinion / techo5</span>
            </div>

            <h2 class="article-headline">
              "아마존 에코 쇼에서 Fire OS와 알렉사를 완전히 도려내다" : 2만 원대 중고 디스플레이를 로컬 알파인 리눅스 단말로 되살리는 <code>TECHO5</code>
            </h2>
            <p class="article-snippet">
              광고 배너와 강제 쇼핑 추천을 띄우며 매 순간 아마존 클라우드로 음성을 실어 나르던 Amazon Echo Show·Echo Dot 시리즈가 해커들의 손에서 100% 오프라인 스마트홈 단말로 환골탈태하고 있습니다. 어제(12월 22일) Echo 4세대·Dot 4세대 시계 버전과 Lenovo Smart Clock까지 지원 폭을 넓힌 <code>v1.6.86</code>을 공개한 Go 기반 오픈소스 <strong><code>HuskerMinion/techo5</code></strong>는 안드로이드·Fire OS를 완전히 밀어버리고 경량 알파인 리눅스와 ESPHome 네이티브 API를 심어 오늘 +355스타를 기록했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 침대 머리맡 광고판이 되어버린 스마트 디스플레이를 탈옥시키다
            </h3>
            <p>
              아마존 에코 쇼(Echo Show)를 침대 옆에 두고 자본 사람이라면 분노의 원인을 잘 안다. 분명 시계와 날씨, 가족 사진만 조용히 보여달라고 샀는데, 어느 날부턴가 화면에 "지금 특가 상품", "오늘의 알렉사 팁", 심지어 스폰서 광고 카드가 번갈아 뜨기 시작한다. 인터넷 회선이 잠깐 끊기기라도 하면 알람이나 조명 제어조차 멍청해지고, 내 방에서 부른 목소리는 어김없이 아마존 클라우드 서버를 왕복한다. 제조사가 하드웨어 가격을 원가 수준으로 후려쳐 판 뒤 평생 광고와 데이터로 본전을 뽑는 전형적인 미끼 상품 구조다.
            </p>
            <p>
              그런데 역설적이게도 바로 그 '원가 이하로 풀린 훌륭한 터치스크린·마이크 어레이·스피커 하드웨어'가 오픈소스 개발자들에게 최고의 보물창고가 됐다. <strong><code>HuskerMinion/techo5</code></strong>는 Echo Show 5(1·2세대)와 Show 8, Echo Spot, Echo Dot 2~5세대는 물론 Lenovo ThinkSmart View·Smart Clock까지 아우르며 <strong>Fire OS와 안드로이드, 알렉사를 완전히 삭제하고 알파인 리눅스(Alpine Linux) 기반의 단일 Go 바이너리(<code>echod</code>)</strong>로 기기를 재탄생시킨다. 어제(12월 22일) <code>v1.6.86</code> 릴리스와 함께 오늘 GitHub Go 트렌딩 상위권(<strong>+355스타</strong>, 총 1,901스타)으로 치고 올라왔다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신의 에코를 다시 짓다. 안에는 알파인 리눅스, 지휘는 Home Assistant, 아마존 클라우드는 제로. 당신의 목소리는 아마존이 아니라 당신 자신의 Home Assistant 서버로만 향한다.</strong>"
              </p>
              <small>— HuskerMinion/techo5 프로젝트 매니페스토</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 낡은 안드로이드 위에 앱을 덮는 대신 커널까지 밀어버렸는가
            </h3>
            <p>
              기존의 에코·스마트 클록 개조 프로젝트들은 대개 기기 속 낡은 Android/Fire OS를 그대로 둔 채 키오스크 브라우저나 APK 앱을 덧씌우는 타협책을 썼다. 하지만 구형 1GB RAM 기기에서 무거운 안드로이드 런타임과 웹뷰를 계속 돌리면 버벅임이 심할뿐더러, 백그라운드의 아마존 데몬들이 틈만 나면 수명을 갉아먹는다.
            </p>
            <p>
              <code>TECHO5</code>가 선택한 길은 <strong>완전한 OS 교체(Clean-Slate Alpine Linux)</strong>다. Show 5 2세대(<code>cronos</code>)의 경우 리눅스 6.18 커널 옵션까지 제공하며, 안드로이드 프레임워크를 통째로 덜어낸 덕분에 하루 플래시 쓰기량을 <strong>약 35MB 수준</strong>으로 억제해 수년 된 중고 에코의 eMMC 수명까지 지켜낸다. 인터넷이 완전히 끊긴 집 안에서도 로컬 Home Assistant와 직접 <code>ESPHome API</code>로 대화하고, 심지어 Home Assistant 서버마저 꺼져 있어도 기기 단독으로 알람·일출 화면·기기 간 인터콤 통화를 멈추지 않는다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Alpine Linux · 단일 Go 데몬 <code>echod</code> · 듀얼 로컬 웨이크워드
            </h3>
            <p>
              <code>TECHO5</code>의 전체 기기 제어는 <code>echod</code>라는 단일 Go 바이너리 내부에 응축되어 있으며, 3계층 로컬 아키텍처로 구동된다:
            </p>
            <ul>
              <li><strong>1) 부트로더 언락 &amp; A/B 슬롯 안전 업데이트:</strong> 기기별 부트로더 언락 절차를 거쳐 경량 Alpine Linux 이미지를 심으며, 이후 업데이트는 Home Assistant의 업데이트 카드에서 서명된 릴리스를 예비 슬롯에 내려받아 설치한다. 새 이미지 부팅이 실패하면 자동으로 직전 슬롯으로 롤백돼 벽돌 위험을 최소화한다.</li>
              <li><strong>2) 동시 2종 웨이크워드 &amp; 스트리밍 TTS:</strong> <code>Alexa</code>, <code>Okay Nabu</code>, <code>Hey Jarvis</code> 등 11종 기본 호출어(또는 직접 학습한 호출어) 중 2개를 동시에 대기시키며 각기 다른 어시스턴트에 연결할 수 있다. 집 안 여러 대가 있을 때는 가장 가까운 기기 한 대만 응답하고, 알람이나 음악을 끌 때는 호출어 없이 <code>"Stop"</code> 한마디로 즉시 정지한다. <code>v1.6.86</code>에서는 로컬 TTS 서버 응답을 받자마자 스트리밍으로 바로 재생을 시작해 체감 지연도 획기적으로 줄였다.</li>
              <li><strong>3) 13종 테마·AirPlay 2·Immich·SIP·보안 방화벽:</strong> 13개 UI 테마와 16종 시계 스타일(기상 20분 전 어두운 붉은색에서 금빛으로 서서히 밝아지는 일출 알람 포함), Music Assistant(Sendspin)·AirPlay 2·Spotify Connect·DLNA·Immich 사진 액자·SIP 전화 및 서명된 애드온을 모두 내장했다. SSH는 기본 비활성화(키 전용)이며 방화벽은 명시된 서비스 포트만 연다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">TECHO5 클라우드 제로 스마트 디스플레이 아키텍처</span>
                <span class="schematic-badge">Bootloader Unlock · Alpine Linux (35MB/day) · Go echod · ESPHome API</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Alpine Linux Base</div>
                  <div class="schematic-desc">
                    <strong>Fire OS·Android 완전 제거</strong><br>
                    경량 알파인 커널(최대 Linux 6.18)<br>
                    A/B 슬롯 롤백 &amp; 35MB/day 저마모 쓰기
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Go <code>echod</code> Engine</div>
                  <div class="schematic-desc">
                    <strong>단일 바이너리 올인원 런타임</strong><br>
                    듀얼 웨이크워드 · 로컬 일출 알람<br>
                    AirPlay 2 · Immich · SIP · 방화벽 내장
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Local Home Assistant</div>
                  <div class="schematic-desc">
                    <strong>ESPHome 네이티브 직결</strong><br>
                    스트리밍 로컬 음성/TTS 파이프라인<br>
                    인터넷 단절 시에도 기기 간 인터콤 유지
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">실제 기기 구동 화면 — TECHO5 일출 알람(Sunrise) UI &amp; 로컬 대시보드</span>
              </div>
              <img src="../assets/images/demo_techo5_dec23.png" alt="TECHO5 sunrise alarm screen running on Amazon Echo Show hardware" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/HuskerMinion/techo5에 공개된 실제 Echo Show 구동 화면. 알람 20분 전부터 화면이 어두운 붉은빛에서 금빛 태양으로 서서히 밝아지는 로컬 일출 알람과 아마존 클라우드·광고 없는 순수 Home Assistant 제어 기능을 보여준다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 수리권(Right to Repair) 분기점: 전자폐기물에서 주권 하드웨어로
            </h3>
            <p>
              제조사가 구형 스마트 스피커와 디스플레이의 소프트웨어 지원을 끊거나 광고 비중을 높여 사실상 사용 불능 상태로 만들 때, 전 세계 가정에는 수백만 대의 멀쩡한 ARM 보드와 터치 스크린이 전자폐기물로 버려진다. 게다가 언락을 원치 않는 사용자를 위해서도 메타 포털·안드로이드 태블릿용 <code>TECHO5 Panel</code> 앱까지 따로 제공해 진입 장벽을 낮췄다.
            </p>
            <ul>
              <li><strong>보조금 하드웨어의 역설:</strong> 빅테크가 클라우드 락인(Lock-in)을 전제로 헐값에 뿌린 기기들이, 부트로더 언락과 오픈소스 펌웨어라는 열쇠를 만나는 순간 세상에서 가장 가성비 높은 <strong>오프라인 로컬 AI 음성 위성</strong>으로 변신한다.</li>
              <li><strong>데이터 주권의 물리적 탈환:</strong> 마이크와 카메라를 물리적으로 떼어내는 소극적 저항을 넘어, 기기 OS를 통째로 갈아 끼워 카메라가 "누군가 실제로 볼 때만 켜지는" Home Assistant 엔티티로 복속시킨 점은 스마트홈 생태계의 주인이 소비자로 돌아왔음을 선언하는 사건이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 칩의 주인은 클라우드 계정이 아니라 전원을 꽂은 당신이다
            </h3>
            <p>
              돈을 주고 산 하드웨어가 내 허락 없이 내 방에 광고를 띄우고 내 목소리를 어딘가로 전송한다면, 그 기기는 내 소유가 아니라 빅테크가 내 책상 위에 세워둔 임대 단말기에 불과하다.
            </p>
            <p>
              중고 장터에서 먼지 쌓여가던 2만 원짜리 에코 쇼에 알파인 리눅스의 심장을 다시 꽂아 넣는 <strong><code>TECHO5</code></strong>는, "내가 산 물건의 소프트웨어는 내가 결정한다"는 해커 정신이 거실과 침실로 걸어 들어온 가장 따뜻한 승리다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=TECHO5+Echo+Show+Home+Assistant+Alpine+Linux" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/HuskerMinion/techo5" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
