# -*- coding: utf-8 -*-
# Story 1: morluto/rea (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] morluto/rea : COVER STORY                         -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_rea_dec18.jpg" alt="REA Reverse Engineer Anything 500K Stars Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 오늘 ★1,245 (총 ★502,878 · 포크 120,398) · MIT</span>
              <span class="platform-tag">Binary Reverse Engineering</span>
              <span class="platform-tag">morluto / rea</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"50만 스타가 증명한 블랙박스의 종말" : 바이너리 심연까지 꿰뚫는 리버스 엔지니어링 혁명 <code>REA</code></span>
            </h2>

            <div class="article-subheadline">
              <code>rea-agents 7.2.0</code> 출시로 ARMv7-A·MIPS32 임베디드 펌웨어까지 Ghidra로 직결 — 소스 코드 없는 독점 소프트웨어의 내부 동작을 증거 기반으로 해부해 클린룸 재구현하는 시대
            </div>
            <p class="article-snippet">
              두 달 전 5만 4천 스타로 세상에 충격을 안겼던 <strong><code>morluto/rea</code></strong>가 누적 <strong>502,878스타</strong>(포크 120,398개)를 돌파하며 오늘(<strong>+1,245스타</strong>) 다시 GitHub 트렌딩 정상에 복귀했습니다. 어제 공개된 <code>rea-agents 7.2.0</code>은 Ghidra 기반 ARMv7-A EABI5·MIPS32 o32 바이너리 해독까지 지원 범위를 넓히며, 오늘 극초기 레이더에 오른 Rust 이식 도구 <strong><code>erkamyaman/rustify</code></strong>와 함께 "보고 싶은 기능을 발견하면 바이너리 단위로 해부해 내 프로젝트로 재창조한다"는 새로운 개발 문법을 완성하고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 50만 개의 별이 가리킨 것은 '소스 코드 독점'의 해체였다
            </h3>
            <p>
              과거에는 상용 데스크톱 앱이나 게임, 임베디드 장비의 핵심 알고리즘을 이해하려면 어셈블리 덤프와 수만 줄의 난독화된 자바스크립트 번들 속에서 몇 주 동안 수동으로 호흡을 가다듬어야 했다. 리버스 엔지니어링은 소수의 보안 연구원이나 크래커만이 접근할 수 있는 고립된 암실의 기술이었다. 그런데 2026년 12월, 그 암실의 천장이 통째로 뜯겨 나갔다.
            </p>
            <p>
              <strong><code>morluto/rea</code></strong>가 GitHub에서 <strong>502,878스타</strong>와 <strong>120,398포크</strong>라는 비현실적인 숫자를 돌파한 이유는 단 하나다. 코딩 에이전트에게 <em>"이 앱의 저 기능이 어떻게 동작하는지 알아내고, 증거를 대고, 내 프로젝트용 버전을 만들어줘"</em>라고 묻는 순간, 에이전트가 직접 Hopper·Ghidra·IDA·Kuna 같은 역공학 도구를 손에 쥐고 엔트리 포인트와 레지스터 명령어까지 뽑아 오기 때문이다. 어제(12월 17일) 배포된 <code>rea-agents 7.2.0</code>은 데스크톱 x86/ARM64를 넘어 리틀엔디안 ARMv7-A EABI5 하드플로트 실행 파일과 MIPS32 o32 바이너리까지 Ghidra 파이프라인으로 편입시켰다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>AI가 '있어 보이는 추측'을 지어내는 시대는 끝났다. REA는 에이전트가 실제 바이너리의 메모리 오프셋과 어셈블리 명령어라는 물리적 증거(Evidence)를 인용한 뒤, 동일한 동작을 내 코드로 재구현하게 만든다.</strong>"
              </p>
              <small>— REA(Reverse Engineer Anything) 핵심 아키텍처 선언 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 두 달 만에 다시 1위인가 — '모방'에서 '자동 이식 생태계'로의 진화
            </h3>
            <p>
              10월 중순 첫 등장 당시 개발자들이 놀란 대목은 "데스크톱 앱을 뜯어볼 수 있다"는 신기함이었다. 하지만 두 달이 흐른 지금, REA는 단순 분석기를 넘어 거대한 <strong>클린룸 소프트웨어 재구현 생태계</strong>의 중심으로 자리 잡았다. 웹·Electron·.NET 어셈블리·네이티브 바이너리·실시간 웹앱을 하나의 MCP(Model Context Protocol) 및 CLI 파이프라인으로 통합한 <code>npx rea-agents setup</code>은 이미 수십만 개발자 터미널의 기본 장비가 됐다.
            </p>
            <p>
              심지어 오늘 극초기 레이더(`GH 0~10h`) 1위로 치고 올라온 <strong><code>erkamyaman/rustify</code></strong>는 "원하는 저장소를 고르고 AI를 연결하면 함수·CLI·HTTP 서버를 Mac에서 Rust로 자동 이식하고 원본과 동일 동작을 검증한다"는 도구까지 선보였다. 즉, 블랙박스 바이너리에서 행위 명세와 수식을 추출하는 <strong>REA</strong>와, 이를 안전하고 빠른 네이티브 코드로 재건축하는 이식 도구가 맞물리며 소프트웨어의 '원천 언어·벤더 종속' 자체가 무의미해지는 분기점에 진입했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 에이전트에게 어셈블리 현미경과 반박 불가능한 증거를 쥐여주는 법
            </h3>
            <p>
              REA가 일반 코딩 에이전트와 결정적으로 다른 지점은 <strong>추측을 금지하고 아티팩트 기반의 증거 사슬(Evidence Chain)을 강제하는 3단계 분석 파이프라인</strong>에 있다:
            </p>
            <ul>
              <li><strong>1) 멀티 타깃 런타임 탐지(Target Triage):</strong> 분석 대상이 Mach-O/ELF/PE 네이티브 바이너리인지, Electron ASAR 아카이브인지, .NET IL 어셈블리인지, 혹은 브라우저 런타임 스크립트인지 자동 식별한다.</li>
              <li><strong>2) 역공학 엔진 브리지(Disassembler &amp; Decompiler MCP):</strong> Hopper, Ghidra, IDA Pro, Kuna 등 로컬에 설치된 전문 역공학기와 Chrome DevTools 계측을 MCP 도구로 연결한다. 예를 들어 <code>/usr/bin/true</code>를 묻는다면 엔트리 포인트 <code>0x100000368</code>의 <code>mov w0, #0x0</code>과 <code>ret</code> 명령어를 직접 추출해 한계와 함께 보고한다.</li>
              <li><strong>3) 행위 추출 및 재구현 검증(Behavioral Rebuild):</strong> Chrome 공룡 게임의 가속 수식(초기 속도 <code>6</code>에서 업데이트마다 <code>0.001</code>씩 증가해 <code>13</code>에서 상한)처럼 핵심 상태 전이 규칙만 뽑아낸 뒤, <code>dino-lab</code>처럼 속도 슬라이더를 단 독립적인 클린룸 웹·네이티브 앱으로 재구축해 원본과 대조 검증한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">REA (Reverse Engineer Anything) v7.2 증거 기반 역공학-재구현 파이프라인</span>
                <span class="schematic-badge">Native Binary · Electron · .NET · Ghidra/Hopper MCP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Target &amp; Surface Probe</div>
                  <div class="schematic-desc">
                    <strong>바이너리 · 번들 포맷 판별</strong><br>
                    ARM64 / ARMv7 / MIPS32 / x86<br>
                    Electron ASAR · .NET · Web JS 분리
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Disassembly &amp; Evidence</div>
                  <div class="schematic-desc">
                    <strong>Hopper · Ghidra · IDA 브리지</strong><br>
                    심볼·엔트리 포인트·어셈블리 추출<br>
                    추측 배제 및 한계 명시 보고서 생성
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Clean-Room Rebuild</div>
                  <div class="schematic-desc">
                    <strong>핵심 알고리즘 · 상태 규칙 이식</strong><br>
                    사용자 프로젝트 스택으로 재작성<br>
                    원본 행위와 입출력 정합성 교차 검증
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="cpu" class="showcase-icon"></i>
                <span class="showcase-title">실구동 역공학 화면 — Hopper Disassembler와 연결된 REA 에이전트 증거 출력</span>
              </div>
              <img src="../assets/images/demo_rea_dec18.png" alt="REA opening /usr/bin/true in Hopper Disassembler for a coding agent" class="showcase-img">
              <p class="showcase-caption">
                ▲ morluto/rea 공식 저장소 실구동 데모 화면. 코딩 에이전트가 "/usr/bin/true가 실제로 무엇을 하는가?"라고 묻자 REA가 Hopper에서 ARM64 바이너리를 직접 열어 엔트리 포인트 0x100000368의 어셈블리 명령어(mov w0, #0x0 / ret)를 증거(Evidence)로 제시하는 모습.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: '난독화 보안'의 붕괴와 클린룸 공정 이용의 경계선
            </h3>
            <p>
              수십 년간 소프트웨어 기업들이 기대 온 암묵적 방어선 중 하나는 <strong>"컴파일된 바이너리나 난독화된 클라이언트는 남들이 읽기 어렵다"</strong>는 가정이었다. 하지만 50만 명이 <code>rea-agents</code>를 설치한 지금, 클라이언트 측 로직을 숨겨 독점 기능을 방어하려는 전략은 사실상 수명을 다했다. 이제 기업의 진짜 해자는 클라이언트 코드의 비밀성이 아니라 서버 측 연산, 독점 데이터 네트워크, 그리고 오픈소스 생태계가 따라오기 힘든 실행 속도에만 남는다.
            </p>
            <ul>
              <li><strong>클린룸 재구현과 저작권 판례의 긴장:</strong> 미 연방항소법원의 <em>Sega v. Accolade</em>(1992)와 <em>Sony v. Connectix</em>(2000) 판례는 상호운용성과 비표현적 기능 원리 파악을 위한 역공학을 공정 이용(Fair Use)으로 인정해 왔다. 그러나 AI 에이전트가 역공학부터 재작성까지 몇 분 만에 자동 수행할 때, <strong>원본의 표현(코드·에셋)을 베끼지 않고 순수 기능 명세만 분리하는 '클린룸 경계'</strong>를 어떻게 증명할 것인가는 2027년 소프트웨어 법학의 최대 쟁점이 될 전망이다.</li>
              <li><strong>공급망 보안의 양날의 검:</strong> REA는 기업 보안팀이 사내에 유입된 의심스러운 바이너리나 서드파티 SDK의 백도어·텔레메트리를 몇 분 만에 해부하는 강력한 방패가 되는 동시에, 폐쇄형 펌웨어(ARMv7/MIPS)의 취약점 발굴 장벽 역시 극적으로 낮추고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 모든 앱은 이제 소스 코드가 아니라 '살아 있는 교과서'다
            </h3>
            <p>
              <code>morluto/rea</code>의 50만 스타 돌파는 단순한 인기 기록이 아니다. 소프트웨어가 "만든 자만 읽을 수 있는 닫힌 성채"에서 "누구나 내부 기어를 열어보고 작동 원리를 배울 수 있는 열린 도서관"으로 전환되고 있다는 선언문이다.
            </p>
            <p>
              오늘 당신이 감탄하며 사용하던 상용 앱의 마법 같은 인터랙션 뒤에는 어떤 함수와 어셈블리 명령어가 숨어 있을까? 이제 그 질문을 던지는 데 필요한 것은 수년의 어셈블리 내공이 아니라 터미널에 입력하는 단 한 줄의 명령어다.
            </p>

            <div class="project-links">
              <a href="https://rea.tools/examples/dino-lab/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> 인터랙티브 역공학 랩 체험
              </a>
              <a href="https://www.youtube.com/results?search_query=morluto+rea+reverse+engineer+anything+ghidra+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/morluto/rea" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
