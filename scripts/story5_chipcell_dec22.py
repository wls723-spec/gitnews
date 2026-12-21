# -*- coding: utf-8 -*-
# Story 5: whstudio123/ChipCell (Single-Chip 4G LTE Base Station on ESP32-S31)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 5] whstudio123/ChipCell : EARLY ROCKET HARDWARE     -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_chipcell_dec22.jpg" alt="ChipCell Single-Chip ESP32-S31 LTE Base Station Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="radio" style="width:12px;height:12px;fill:#fff;"></i> EARLY ROCKET #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 12.7시간 만에 ★507 (39.77★/h · GPL-3.0) · 초신성</span>
              <span class="platform-tag">C / Embedded 4G LTE Base Station</span>
              <span class="platform-tag">whstudio123 / ChipCell</span>
            </div>

            <h2 class="article-headline">
              "단돈 몇 달러짜리 마이크로컨트롤러 하나로 아이폰 16에 4G LTE를 쏘다" : 단일 칩 기지국 <code>ChipCell</code>
            </h2>
            <p class="article-snippet">
              보통 4G LTE 기지국을 실험하려면 고가의 SDR(소프트웨어 정의 라디오) 장비와 별도 리눅스 PC 코어망(EPC)이 필수였습니다. 공개 단 <strong>12.7시간 만에 507스타(시간당 39.77★)</strong>를 폭주 중인 <strong><code>whstudio123/ChipCell</code></strong>은 외부 SDR도 별도 서버도 없이 오직 <strong>ESP32-S31 단일 칩</strong> 하나만으로 테스트 USIM을 인증하고 iPhone 16의 Safari에 웹페이지를 띄우는 데 성공했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 전파 차폐 상자 안, 작은 개발 보드 옆 아이폰 상태바에 뜬 'LTE' 두 글자
            </h3>
            <p>
              와이파이를 완전히 끈 iPhone 16 옆에 엄지손가락만 한 ESP32-S31 개발 보드 한 장이 놓여 있다. 전원을 넣고 전파 차폐(RF-shielded) 챔버 문을 닫은 지 불과 7.6초 만에 아이폰이 기지국에 등록(Attach)되고, 14.0초째에 사파리(Safari) 주소창의 <code>http://172.16.0.1/</code>이 열리며 660바이트짜리 SVG 로고가 박힌 환영 페이지가 뜬다. 그 사이에는 기지국 타워도, 백본 광케이블도, 수백만 원짜리 USRP SDR도 없다. 오직 320MHz로 도는 마이크로컨트롤러 한 개가 기지국(eNodeB)과 인증 코어망, 그리고 웹 서버 역할까지 혼자 다 해냈다.
            </p>
            <p>
              오늘 새벽(UTC 기준 12.7시간 전) GitHub에 모습을 드러내자마자 시간당 39.77개의 스타를 끌어모으며 극초기 레이더를 뚫고 올라온 <strong><code>whstudio123/ChipCell</code></strong>은 <em>"단 한 대의 폰에게 웹페이지 한 장만 띄워주면 된다면, LTE 기지국이 도대체 어디까지 작아질 수 있을까?"</em>라는 기상천외한 질문에 실측 데이터로 답한 하드웨어 역작이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>한 대의 폰이 웹페이지 한 장을 불러오는 것만 목표로 한다면 LTE 기지국은 얼마나 작아질 수 있을까? 우리는 그것을 단일 ESP32-S31 위에 구겨 넣었다. 같은 칩이 LTE 신호를 송출하고, 테스트 SIM을 인증하며, 페이지까지 서빙한다.</strong>"
              </p>
              <small>— whstudio123/ChipCell 공식 프로젝트 README 중 (허가된 차폐 랩 환경 테스트)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 80,000 IQ 샘플/5ms의 LTE 규격이 MCU 위에서 불가능하지 않았는가
            </h3>
            <p>
              통신 공학 교과서 기준으로 LTE 5MHz TDD 채널을 다루려면 초당 <strong>1,600만 개(16 Msps)의 복소수 IQ 샘플</strong>을 실시간으로 변조·복조해야 한다. 5밀리초짜리 반프레임(half-frame) 하나만 해도 8만 개의 샘플이다. 범용 MCU가 매 밀리초마다 이 전체 대역폭의 IFFT를 돌리는 건 물리적으로 무리다.
            </p>
            <p>
              ChipCell 개발자는 문제를 거꾸로 뒤집었다. 다수의 불특정 가입자를 받는 상용 기지국이 아니라 <strong>"셀 배치를 고정하고 단 1대의 테스트 단말만 상대한다"</strong>면, 파형의 90% 이상은 매 80ms마다 똑같이 반복되는 고정 패턴이라는 점을 간파했다. 여기에 더해 ESP32-S31 칩 내부의 <strong>송신(TX) RC 필터 하드웨어 레지스터까지 역공학</strong>으로 뚫어내며 2500MHz Band 41 실측 통과라는 기적을 만들어냈다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: TX RC 필터 역공학과 136마이크로초 듀얼코어 저글링
            </h3>
            <p>
              <code>ChipCell</code>의 C·어셈블리 펌웨어(<code>main/</code>, <code>radio/</code>)가 마이크로컨트롤러 한계의 끝자락에서 LTE 프로토콜 스택을 버텨내는 다섯 가지 묘기는 그 자체로 임베디드 교과서다:
            </p>
            <ul>
              <li><strong>1) 예측 가능 파형 선적재 &amp; XOR 차분 인코딩:</strong> 동기 신호(PSS/SSS), 파일럿, 시스템 정보(SIB)는 재사용 가능한 16 Msps 파형 페이지로 미리 채워 80ms 주기로 재생(Replay)한다. 프레임 번호에 따라 바뀌는 방송 채널(PBCH)은 1,024가지 변형 중 4개 심볼만 골라 1.92 Msps &rarr; 16 Msps 25-phase FIR 필터로 얹는다. 랜덤 액세스 응답(RAR)은 변하는 비트가 단 11비트뿐이라 기준 파형 1개에 <strong>사전 계산된 마스크 11개를 XOR</strong>해 조립한다.</li>
              <li><strong>2) 중심 대역만 계산해 25/3 선형 보간:</strong> 25개 리소스 블록(RB) 중 시그널링 응답엔 3개, 데이터엔 5개 RB만 쓴다는 점을 이용해 1.92 Msps에서 128포인트 IFFT만 돌린 뒤 라디오 메모리(Bank B)로 쏠 때 <code>rar_mix</code>로 16 Msps까지 선형 보간한다.</li>
              <li><strong>3) 136µs 버퍼 스위치 &amp; CPU0/CPU1 분업:</strong> CPU1은 라디오 타이밍과 송수신 윈도우(PRACH/PUSCH) 캡처를 전담하고, CPU0은 SRAM에 뜬 스냅샷에서 디코딩·<code>lwIP</code> IPv4/TCP 스택·660바이트 HTML 서빙을 처리한다. 서브프레임 9 종료 후 버퍼를 전환할 수 있는 여유 시간은 단 <strong>136마이크로초(µs)</strong>뿐이라 수신이 끝나기도 전에 ACK와 다음 업링크 그랜트를 SRAM에 미리 준비(Staging)해 둔다.</li>
              <li><strong>4) ESP32-S31 TX RC 필터 역공학:</strong> 연구팀은 스펙트럼 분석기(SIGLENT SNA5082X)로 계측을 반복해 송신 대역폭을 결정짓는 <strong>PHY-I2C 블록 <code>0x67</code> 레지스터 12·13번</strong>과 <strong><code>0x20100874</code>의 17번 비트</strong>를 세계 최초로 규명했다. 공장 캘리브레이션 상한(40)을 무시하고 Narrow 모드에서 <code>RF_TX_FILTER_CODE=60</code>을 강제 적용하자, -10 dB 컷오프 오프셋이 12.34 MHz에서 <strong>6.93 MHz</strong>로 거의 절반으로 좁혀지며 깨끗한 LTE 방사 마스크를 얻었다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">ChipCell ESP32-S31 단일 칩 4G LTE eNodeB + EPC + HTTP 파이프라인</span>
                <span class="schematic-badge">2500MHz Band 41 · 5MHz TDD · CPU1 Radio / CPU0 lwIP · RC Filter Code 60</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Pre-Built &amp; XOR Tx</div>
                  <div class="schematic-desc">
                    <strong>80ms 순환 파형 + 1.92Msps IFFT</strong><br>
                    11비트 RAR XOR 마스크 조립<br>
                    PHY-I2C <code>0x67</code> C=60 협대역 필터링
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Dual-Core 136µs Swap</div>
                  <div class="schematic-desc">
                    <strong>CPU1 RF Bank B 캡처·전환</strong><br>
                    136µs 내 ACK·업링크 그랜트 선배치<br>
                    DMRS 파일럿 기반 RX 믹서 보정
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. On-Chip Core &amp; Web</div>
                  <div class="schematic-desc">
                    <strong>CPU0 USIM 인증 + lwIP IPv4</strong><br>
                    iPhone 16: 7.6s 등록 → 14s GET<br>
                    vivo S17t 10분 테스트 59/60 응답 성공
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="smartphone" class="showcase-icon"></i>
                <span class="showcase-title">실물 RF 차폐 테스트 사진 — ESP32-S31 보드와 4G LTE로 접속한 iPhone 16 Safari 화면</span>
              </div>
              <img src="../assets/images/demo_chipcell_dec22.png" alt="ESP32-S31 board beside iPhone 16 showing LTE and Welcome to ChipCell webpage" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/whstudio123/ChipCell 공식 실험 사진. 전파 차폐 환경에서 Wi-Fi를 끈 iPhone 16 상단에 'LTE' 신호가 잡히고, 단일 ESP32-S31 보드가 172.16.0.1에서 서빙한 'Welcome to ChipCell' 웹페이지와 SVG 로고가 Safari에 정상 렌더링된 모습.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 규제 경계와 학술적 가치: 100% 연구실 차폐 원칙과 SDR 독점의 해체
            </h3>
            <p>
              저자들이 저장소 최상단에 붉은 경고문을 박아둔 이유는 분명하다. 전원이 들어오는 순간 테스트 단말이 없어도 RF 송신이 시작될 수 있고, 응답하는 상용 폰이 붙으면 무한 송신 상태에 빠질 수 있기 때문에 반드시 <strong>전파 차폐 함체(RF enclosure) 내부와 적법한 실험 허가 환경</strong>에서만 구동해야 한다.
            </p>
            <ul>
              <li><strong>셀룰러 연구 문턱의 수직 낙하:</strong> 최근 며칠 사이 5달러 ESP32-S3 Wi-Fi 라디오로 LTE 단말(UE)을 구현한 <code>NoModem</code>과 Rust 5G 시뮬레이터 <code>Iron5G</code>가 잇따라 등장한 데 이어, 기지국(eNodeB)까지 단일 MCU로 내려온 것은 통신 스택 전체가 오픈소스 해커의 손안으로 들어왔음을 뜻한다.</li>
              <li><strong>하드웨어 미공개 레지스터 발굴의 보고:</strong> 단순 데모를 넘어 ESP32-S31 칩 내부의 문서화되지 않은 PHY-I2C 아날로그 TX 필터 제어 레지스터와 실측 스펙트럼 트레이스까지 GPL-3.0으로 전면 공개해 후속 무선 통신 연구자들에게 귀중한 지도(Map)를 남겼다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 거대한 인프라의 신화가 손바닥 위의 물리학으로 풀릴 때
            </h3>
            <p>
              통신사 기지국 장비와 전용 실리콘은 오랫동안 일반 개발자가 감히 흉내 낼 수 없는 거대한 블랙박스였다. 하지만 <code>ChipCell</code>은 프로토콜을 극한까지 단순화하고 칩의 아날로그 레지스터 한 비트까지 쥐어짠다면, 8만 개 IQ 샘플의 장벽조차 C 코드와 136마이크로초의 정밀한 박자로 건널 수 있음을 증명했다.
            </p>
            <p>
              오늘 GitHub에서 가장 뜨거운 이 작은 보드 사진 한 장은, 하드웨어 해킹의 본질이 여전히 "불가능해 보이는 물리적 제약 앞에서 우아한 지름길을 찾는 예술"임을 일깨워 준다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=ChipCell+ESP32+LTE+base+station" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/whstudio123/ChipCell" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
