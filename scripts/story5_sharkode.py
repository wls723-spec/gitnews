# -*- coding: utf-8 -*-
# Story 5: challmy/Sharkode (EARLY ROCKET B2 #1)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] challmy/Sharkode : EARLY ROCKET B2 #1             -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_sharkode.jpg" alt="Sharkode Remote WebRTC AI Agent Cockpit Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="smartphone" style="width:12px;height:12px;fill:#fff;"></i> EARLY ROCKET</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 17.8시간 만에 ★301 (16.82★/h · 포크 36) · Go</span>
              <span class="platform-tag">WebRTC / Mobile-to-Desktop</span>
              <span class="platform-tag">challmy / Sharkode</span>
            </div>

            <h2 class="main-headline article-headline">
              "노트북은 집에 있는데, Codex가 결재를 기다린다" : 폰에서 음성으로 원격 지휘하는 에이전트 콕핏 <code>Sharkode</code>
            </h2>

            <div class="article-subheadline">
              Go 1.26.2 WebRTC P2P + iOS Dynamic Island Live Activity + 가상 트랙패드·음성 답변 — 코드와 도구 실행은 내 Mac/PC에 그대로 둔 채 지하철에서도 개발을 멈추지 않는 원격 조종석
            </div>
            <p class="article-snippet">
              에이전트에게 대규모 리팩토링을 시켜놓고 카페나 지하철로 나왔을 때, 막상 "구버전 API를 지울까요?"라는 확인 창 하나 때문에 작업이 통째로 멈춘 경험이 있을 겁니다. 공개 <strong>17.8시간 만에 301스타</strong>(시간당 <strong>16.82★/h</strong>)를 쓸어 담으며 B2 1위에 오른 <strong><code>challmy/Sharkode</code></strong>는 스마트폰이나 아이패드에서 집에 있는 Mac·Windows의 Codex·Cursor 세션 창을 그대로 이어받아 조작하는 Go + 네이티브 모바일 플랫폼입니다. 알림을 탭해 문맥을 스크롤하고 음성으로 지시를 읊은 뒤 iOS 다이내믹 아일랜드로 테스트 진행 상황까지 추적하는 '에이전트 시대 모바일 원격 조종'의 결정판입니다.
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
              <i data-lucide="flame"></i> 1. 리드: 15분 만에 끝날 테스트가 'Y/N 승인 대기'로 4시간째 멈춰 있을 때
            </h3>
            <p>
              자율 코딩 에이전트가 길게 일하기 시작하면서 개발자들의 일상 풍경이 기묘하게 바뀌었다. 터미널에 작업을 걸어두고 점심을 먹으러 나가거나 잠깐 이동할 때마다 마음 한구석에 불안이 따라붙는다. 혹시 에이전트가 권한 승인을 기다리며 멈추진 않았을까? <em>"옛날 API 아직 필요한가요?"</em>라는 짧은 질문 하나에 대답을 못 해, 성능 좋은 워크스테이션이 네 시간 내내 공회전하는 일이 비일비재하다.
            </p>
            <p>
              그렇다고 좁은 스마트폰 화면에서 SSH 터미널을 띄워 `tmux` 창을 더듬거나 무거운 범용 원격 데스크톱 앱으로 4K 모니터 전체를 축소해 손가락으로 핀치 줌을 하는 것은 고문에 가깝다. <strong><code>challmy/Sharkode</code></strong>는 정확히 이 지점을 파고들었다. <em>"AI는 계속 일하게 두고, 당신은 계속 움직여라(AI keep working. You keep moving)."</em> 코드베이스와 로컬 도구 체인은 온전히 집 책상 위 Mac이나 Windows PC에 둔 채, 스마트폰은 알림을 받고, 음성으로 답하며, 필요할 때만 해당 IDE 창을 확대해 파일명 하나를 다듬는 전용 조종석으로 탈바꿈한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>알림을 탭하면 Codex가 질문한 바로 그 창이 열린다. 위 문맥을 훑어본 뒤 버튼을 누르고 말하라: '옛날 API는 유지해. 테스트 돌리고 실패하는 것만 보여줘.'</strong> 테스트가 돌아가는 동안 폰을 주머니에 넣으면 다이내믹 아일랜드가 진행 상황을 조용히 알려준다."
              </p>
              <small>— challmy/Sharkode 커뮤니티 에디션 워크플로우 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 클라우드 코딩 샌드박스가 넘지 못하는 '내 로컬 머신'의 벽
            </h3>
            <p>
              빅테크 AI 기업들은 저마다 웹 브라우저 기반 클라우드 코딩 에이전트를 내놓고 있지만, 정작 실무 엔지니어들의 손발이 묶여 있는 곳은 <strong>사내 VPN, 로컬 Docker 컨테이너, GPU 드라이버, 커스텀 시크릿 키가 세팅된 개인 Mac과 Windows 데스크톱</strong>이다. 클라우드 컨테이너로 프로젝트를 복제하는 순간 환경 설정에만 반나절이 날아간다.
            </p>
            <p>
              그래서 최근 개발자 씬에서는 로컬 세션을 원격으로 조종하려는 시도가 동시다발적으로 터져 나오고 있다. 오늘 Trending 하단의 <code>sun168567/cc-desk-tunnel</code>이나 <code>Sharkode</code>가 그 대표 주자다. 특히 Sharkode는 단순 웹 터미널 중계를 넘어 <strong>Go 1.26.2 기반 P2P WebRTC 스트리밍, 자체 STUN/릴레이 서버 셀프호스팅 코드, iOS·iPadOS·Android·macOS·Windows 네이티브 클라이언트 소스 전체</strong>를 한꺼번에 오픈해 단숨에 300스타를 돌파했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: WebRTC 직접 경로와 '음성+가상 트랙패드'의 결합
            </h3>
            <p>
              Sharkode가 모바일 환경에서 체감 지연을 최소화하고 네이티브에 가까운 조작감을 끌어내는 내부 구조는 크게 <strong>3계층 네트워크·미디어 파이프라인</strong>으로 나뉜다:
            </p>
            <ul>
              <li><strong>1) Cloud 시그널링 &amp; Peer WebRTC 경로 탐색:</strong> <code>Cloud/</code> 게이트웨이(포트 <code>48700</code>)가 기기 페어링과 인증을 중개하면, <code>Peer/</code> 엔진이 ICE와 자체 <code>STUN</code>을 가동해 LAN·IPv6·IPv4 NAT 홀펀칭·가상 네트워크 중 가장 빠른 <strong>P2P 직접 연결 경로</strong>를 탐지한다.</li>
              <li><strong>2) 릴레이 선행 표시 후 P2P 무중단 핸드오프:</strong> 엄격한 방화벽이나 모바일 셀룰러망에서 직접 경로를 뚫는 동안 화면이 까맣게 멈추지 않도록, 정책상 허용된 경우 <code>preview.go</code> 비디오 릴레이가 첫 프레임을 먼저 띄워주고 첫 유효 직접 프레임이 도착하는 순간 즉시 P2P 직통 비디오로 매끄럽게 전환한다.</li>
              <li><strong>3) 에이전트 특화 모바일 UX(음성 초안 + Live Activity):</strong> Mac/Windows 호스트가 특정 윈도우·데스크톱·디스플레이만 골라 스트리밍하면, 모바일 앱은 음성 인식 초안·가상 키보드·정밀 트랙패드·스크린샷 첨부를 제공해 작은 화면에서도 파일 경로 오타 없이 명령을 내리고 잠금화면 위젯으로 완료 알림을 받는다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Sharkode WebRTC P2P 원격 에이전트 제어 &amp; 핸드오프 아키텍처</span>
                <span class="schematic-badge">Go 1.26.2 · WebRTC / ICE · Direct-First Handoff · Dynamic Island</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Cloud Signaling &amp; ICE</div>
                  <div class="schematic-desc">
                    <strong>기기 인증 &amp; STUN 주소 탐색</strong><br>
                    LAN · IPv6 · IPv4 NAT 경로 프로빙<br>
                    화면 영상은 시그널링 서버 비경유
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. First-Frame Handoff</div>
                  <div class="schematic-desc">
                    <strong>초기 릴레이 &rarr; P2P 즉시 스위칭</strong><br>
                    제한 망에서도 지연 없는 첫 화면<br>
                    입력 채널과 비디오 채널 경로 분리
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Mobile Agent Cockpit</div>
                  <div class="schematic-desc">
                    <strong>음성 초안 · 트랙패드 · 윈도우 전환</strong><br>
                    Codex/Cursor 승인 질문 즉시 알림<br>
                    iOS Live Activity로 테스트 완료 추적
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="smartphone" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 — challmy/Sharkode 멀티플랫폼 아키텍처 및 원격 제어 화면</span>
              </div>
              <img src="../assets/images/demo_sharkode.png" alt="Sharkode Community Edition Repository Overview" class="showcase-img">
              <p class="showcase-caption">
                ▲ challmy/Sharkode 공식 GitHub 저장소 화면. "천 리 밖의 목소리에 두 손을 달아준다"는 슬로건 아래 iOS·iPadOS·Android 클라이언트와 macOS·Windows 호스트, Go 1.26.2 기반 Cloud·Peer 모듈의 전체 소스 코드가 공개되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: '소스 공개형 개인 무료' 라이선스의 전략과 보안 책임
            </h3>
            <p>
              Sharkode를 읽을 때 반드시 짚고 넘어가야 할 핵심 디테일이 하나 있다. 이 프로젝트는 모든 소스 코드를 공개해 투명성과 셀프호스팅 가능성을 열어두었지만, MIT나 Apache-2.0이 아닌 <strong>개인·비상업적 사용 전용 라이선스(Personal, non-commercial use only)</strong>를 채택했다. 기업 내 팀 배포나 상업적 재배포는 제한하되, 개인 개발자가 직접 빌드하고 자가 호스팅 인프라에서 검증하며 쓰도록 경계를 그은 것이다.
            </p>
            <ul>
              <li><strong>기업 보안팀의 딜레마:</strong> 원격 제어와 화면 공유는 본질적으로 내부 소스 코드와 개발자 머신 권한을 외부 네트워크에 노출하는 민감한 공격 표면이다. Sharkode가 릴레이 정책을 분리하고 자체 <code>PULSE_STATE</code> 게이트웨이·STUN 바이너리를 직접 띄워 테스트할 수 있게 만든 이유도 결국 '내 코드는 내 회선을 통해서만 흐른다'는 신뢰를 확보하기 위함이다.</li>
              <li><strong>모바일 개발 경험(Mobile DX)이라는 새로운 격전지:</strong> 이제 IDE 전쟁은 데스크톱 에디터 창 안에서만 벌어지지 않는다. 책상을 떠난 엔지니어가 커피를 사러 가는 10분 동안 에이전트를 얼마나 매끄럽게 감독할 수 있는가가 차세대 AI 개발 도구의 핵심 경쟁력으로 부상했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 코딩의 작업 시간은 '책상 앞'에 묶여 있지 않다
            </h3>
            <p>
              에이전트가 코드를 쓰는 속도가 인간의 타자 속도를 앞지른 뒤부터, 개발자의 역할은 '직접 타이핑하는 직공'에서 '방향을 승인하고 예외를 풀어주는 현장 감독'으로 이동했다. <code>Sharkode</code>는 바로 그 현장 감독의 책상을 주머니 속 6인치 화면으로 옮겨 놓은 첫 번째 본격 시도다.
            </p>
            <p>
              당신의 컴퓨터가 집에서 혼자 코드를 짜고 테스트를 돌릴 때, 당신은 어디에서 어떤 방식으로 그 작업의 고삐를 쥐고 있는가?
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Sharkode+remote+control+codex+cursor+phone" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/challmy/Sharkode" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
