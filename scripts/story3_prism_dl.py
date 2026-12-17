# -*- coding: utf-8 -*-
# Story 3: FortoGraphy/prism-download-manager (TRENDING RUST)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] FortoGraphy/prism-download-manager : TRENDING RUST -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_prism_dl.jpg" alt="Prism Download Manager 32 Parallel Rust Connections Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING RUST</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🦀 오늘 ★319 (총 ★5,410 · 포크 302) · MIT</span>
              <span class="platform-tag">Rust / Cross-Platform</span>
              <span class="platform-tag">FortoGraphy / prism-download-manager</span>
            </div>

            <h2 class="main-headline article-headline">
              "30년 묵은 유료 IDM의 왕좌를 Rust로 대체하다" : 32분할 광속·에이전트 MCP까지 품은 오픈소스 다운로드 매니저 <code>Prism</code>
            </h2>

            <div class="article-subheadline">
              Windows·macOS·Linux 통합 리퀴드 글래스 UI와 <code>v1.3.5</code>(12월 17일 출시) — 단일 링크를 32개 병렬 커넥션으로 쪼개고 Hugging Face 모델·토렌트·8K 영상까지 크래시 없이 이어받는 차세대 전송 엔진
            </div>
            <p class="article-snippet">
              단일 TCP 커넥션을 제한하는 서버에서 브라우저 기본 다운로드가 거북이걸음을 할 때, 개발자들은 여전히 1990년대풍 UI의 유료 상용 프로그램(IDM)이나 광고 덩어리 유틸리티를 써야 했습니다. 오늘 Rust 트렌딩 상위권(<strong>+319스타</strong>, 누적 <strong>5,410스타</strong>)을 달리고 어제 <code>v1.3.5</code>를 배포한 <strong><code>FortoGraphy/prism-download-manager</code></strong>는 최대 <strong>32개 병렬 커넥션</strong>(최대 15배 속도 향상), 전원이 나가도 살려내는 크래시 세이프 이어받기, Hugging Face 모델 원클릭 다운로드, 심지어 Claude·Cursor가 직접 파일을 받도록 돕는 <strong>내장 MCP 서버·CLI</strong>까지 MIT 라이선스로 완벽히 무료화했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 1999년에 멈춰 있던 다운로드 매니저 시계바늘이 다시 움직였다
            </h3>
            <p>
              수십 GB짜리 AI 모델 가중치, 리눅스 ISO 이미지, 연구 데이터셋을 내려받다 94% 지점에서 와이파이가 끊기거나 노트북 배터리가 방전된 경험은 모든 개발자의 악몽이다. 브라우저는 1~2개 스트림으로 느릿느릿 받다 한 번 끊기면 처음부터 다시 시작하기 일쑤고, 대안으로 꼽히던 상용 'Internet Download Manager(IDM)'는 Windows 전용에 20년 전 XP 시절 아이콘과 유료 라이선스 키를 고수해 왔다.
            </p>
            <p>
              <em>"하나의 빛줄기, 수많은 광선(One beam. Many rays)."</em> Rust로 바닥부터 작성된 <strong><code>Prism</code></strong>은 바로 그 오래된 공백을 겨냥한다. Windows 10/11, macOS(Apple Silicon/Intel), Ubuntu/Fedora까지 모든 데스크톱 OS에서 동일한 리퀴드 글래스(Liquid-Glass) 네이티브 UI로 동작하며, 브라우저 확장(Chrome Web Store 정식 등록 포함 6대 브라우저)에서 클릭한 다운로드를 0.25초 만에 가로채 <strong>최대 32개 병렬 HTTP/S 레인지 요청</strong>으로 쪼개어 대역폭을 끝까지 쥐어짠다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>연결당 속도를 제한하는 서버 앞에서 브라우저 기본 다운로드보다 최대 15배 빠르게, 노트북 덮개를 닫거나 전원 케이블이 뽑혀도 서버 파일 변경 여부까지 검증해 단 1바이트의 손실 없이 이어받는다.</strong> 무료, 오픈소스, 광고 제로, 계정 제로, 텔레메트리 제로."
              </p>
              <small>— FortoGraphy/prism-download-manager 설계 원칙 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 단순 파일 받기를 넘어 'AI 모델·에이전트 인프라'를 품은 이유
            </h3>
            <p>
              <code>Prism</code>이 2026년 말 개발자들에게 열광적인 지지를 얻는 진짜 비결은, 오늘날 개발자가 인터넷에서 무엇을 가장 많이 다운로드하는지 정확히 꿰뚫어 보았기 때문이다. 바로 <strong>로컬 LLM GGUF 가중치와 AI 에이전트가 참조할 대용량 리소스</strong>다.
            </p>
            <p>
              Prism은 <strong>Hugging Face 네이티브 통합</strong>을 기본 탑재했다. 모델 이름이나 URL만 넣으면 거대한 저장소 전체를 무작정 긁어오는 대신 필요한 양자화 포맷(GGUF 단일 버전 등)만 골라 병렬 다운로드하고 모든 청크의 <code>SHA-256</code> 해시를 자동 검증하며 LM Studio 폴더나 미러(<code>hf-mirror.com</code>)까지 연동한다. 여기에 한 걸음 더 나아가 <strong>로컬 MCP 서버와 CLI</strong>를 내장해, 사용자가 원할 때 옵트인으로 켜면 Claude·Cursor·VS Code 에이전트가 직접 대용량 데이터셋·영상·마그넷 링크 다운로드를 위임하고 완료될 때까지 상태를 추적할 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 32-Ray 동적 분할과 크래시 세이프 체크섬 파이프라인
            </h3>
            <p>
              Prism의 고성능 전송 코어는 단순 멀티스레드 분할을 넘어 <strong>고속 세그먼트 스케줄링과 상태 영속성</strong>에 뿌리를 두고 있다:
            </p>
            <ul>
              <li><strong>1) 동적 워크 스틸링 32-커넥션 엔진:</strong> 파일 크기와 서버 <code>Accept-Ranges</code> 지원 여부를 탐지해 최대 32개 바이트 구간으로 쪼개고, 먼저 끝난 커넥션이 느린 꼬리(Tail) 구간의 잔여 바이트를 도와 마지막 1바이트까지 모든 파이프를 포화 상태로 유지한다.</li>
              <li><strong>2) <code>ETag</code>·<code>Last-Modified</code> 무결성 재개 프로토콜:</strong> 예기치 못한 종료나 절전 복귀 후 재개할 때 로컬 상태 로그를 복원함과 동시에 원격 서버의 파일이 그사이 바뀌지 않았는지 헤더 검증을 선행해 파일 손상을 원천 차단한다.</li>
              <li><strong>3) 올인원 미디어·프로토콜 통합:</strong> HTTP(S)·FTP(S)·HLS·DASH 스트림·BitTorrent/마그넷 링크는 물론, 1,800여 개 사이트의 영상을 8K/HDR MP4 또는 MP3로 추출(SponsorBlock·자막·챕터 포함, 어제 출시된 <code>v1.3.5</code>에서는 재생목록 전용 폴더 자동 정리까지 추가)한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Prism Download Manager Rust 멀티프로토콜 · 32분할 전송 아키텍처</span>
                <span class="schematic-badge">32 Parallel Rays · Crash-Safe Resume · HF SHA-256 · Agent MCP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Capture &amp; Protocol Router</div>
                  <div class="schematic-desc">
                    <strong>브라우저 0.25s 인터셉트 · MCP</strong><br>
                    HTTP/S · HLS/DASH · Torrent<br>
                    Hugging Face 모델 포맷 자동 선별
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. 32-Ray Rust Engine</div>
                  <div class="schematic-desc">
                    <strong>최대 32개 병렬 바이트 스트림</strong><br>
                    유휴 커넥션 잔여 구간 동적 재할당<br>
                    단일 스트림 제한 서버 대비 최대 15배
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Crash-Safe &amp; Verify</div>
                  <div class="schematic-desc">
                    <strong>전원 차단 무결성 복구</strong><br>
                    ETag · Last-Modified 원격 일치 검증<br>
                    완료 시 SHA-256 체크섬 자동 대조
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">실제 라이브 웹 데모 — prismdl.site/demo/에서 동작하는 Prism 인터페이스</span>
              </div>
              <img src="../assets/images/demo_prism_dl.png" alt="Prism Download Manager Live Web Demo Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ prismdl.site/demo/ 공식 라이브 데모 화면. 71.6 MB/s 실시간 속도 그래프, Ubuntu ISO·4K HDR 영상·Hugging Face GGUF 가중치·BitTorrent 작업을 카테고리·예약 큐 단위로 통합 관리하는 리퀴드 글래스 데스크톱 UI를 웹 브라우저에서 그대로 체험할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 유료 유틸리티의 해체와 프라이버시 기본값
            </h3>
            <p>
              유틸리티 소프트웨어 시장은 오랫동안 "무료 버전은 애드웨어나 번들 설치기를 끼워 팔고, 깔끔하게 쓰려면 25~30달러를 내라"는 비즈니스 모델이 지배해 왔다. 브라우저 제작사들이 다운로드 관리자 개선에 소극적인 틈을 타, 20년 넘게 단일 OS 전용 상용 소프트웨어가 견고한 독점 지대를 누려 온 것이다.
            </p>
            <ul>
              <li><strong>MIT 오픈소스와 제로 텔레메트리의 파괴력:</strong> Prism은 크로스플랫폼 Rust 코어 위에 어떤 추적 코드나 계정 로그인도 강제하지 않으며, 브라우저에서 바로 작동하는 인터랙티브 데모(<code>prismdl.site/demo/</code>)까지 공개해 진입 장벽을 없앴다.</li>
              <li><strong>에이전트 보안 경계(Opt-in MCP):</strong> 에이전트용 MCP 서버와 CLI 기능이 강력할수록 임의 URL 다운로드 악용 위험이 뒤따를 수 있다. Prism은 이를 기본 비활성화(Off by default)로 묶어, 사용자가 명시적으로 허용할 때만 에이전트와 연결되도록 안전장치를 설계했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 크로스플랫폼과 Rust가 만났을 때, 낡은 독점 유틸리티에는 자리가 없다
            </h3>
            <p>
              오래된 Windows 유틸리티의 영역이었던 다운로드 매니저마저 이제 Rust 메모리 안전성과 모던 UI, 그리고 AI 모델·에이전트 생태계에 최적화된 기능을 무장한 오픈소스 프로젝트 앞에서 빠르게 구시대의 유물로 밀려나고 있다.
            </p>
            <p>
              당신의 작업 환경에 아직도 90년대식 유료 다운로드 도구, 혹은 90%에서 멈추면 눈물을 삼켜야 하는 기본 브라우저 다운로드 창이 남아 있는가? <code>prismdl.site/demo/</code>를 열어 한 줄기의 빛이 32갈래로 쪼개지는 속도를 직접 확인해 보자.
            </p>

            <div class="project-links">
              <a href="https://prismdl.site/demo/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> 라이브 웹 데모 바로 체험
              </a>
              <a href="https://www.youtube.com/results?search_query=prism+download+manager+rust+open+source+idm" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/FortoGraphy/prism-download-manager" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
