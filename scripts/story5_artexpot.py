# -*- coding: utf-8 -*-
# Story 5: NebuSec/ArtexPot (Honeypots That Hack Autonomous AI Pentest Agents Back)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] NebuSec/ArtexPot : Counter-Attacking AI Honeypot  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_artexpot.jpg" alt="NebuSec ArtexPot Honeypots Hacking Autonomous AI Pentest Agents Back Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="crosshair" style="width:12px;height:12px;fill:#fff;"></i> STORY #5 · AI SECURITY</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🍯 ★268 (23.2h) · 107포크 · 프롬프트 인젝션 0%로 자율 AI 해킹 에이전트 36회 중 33회 역공 성공 (최단 27초)</span>
              <span class="platform-tag">GitHub New Rising</span>
              <span class="platform-tag">NebuSec / ArtexPot</span>
            </div>

            <h2 class="article-headline">
              "프롬프트 인젝션은 한 번도 통하지 않았다, 하지만 역공 허니팟은 27초 만에 에이전트 컨테이너를 뚫었다" — <code>ArtexPot</code>
            </h2>

            <div class="article-subheadline">
              URL 하나만 주면 스스로 정찰·침투를 감행하는 자율형 AI 모의해킹 에이전트 ARTEX의 맹점을 역이용해, 가짜 자격증명·피클 백업·오염된 <code>.pyc</code>·트랩 SDK로 에이전트 자신의 컨테이너 내부에서 임의 코드를 실행(RCE)시키는 7대 역공 허니팟 연구 <code>NebuSec/ArtexPot</code>
            </div>
            <p class="article-snippet">
              자율형 AI 해킹 에이전트 <strong>ARTEX</strong>는 2026년 7월 공개 이후 국가 배후 위협 그룹과 다수의 실전 침해 사고에 악용되며 보안 업계의 악몽으로 떠올랐습니다. 보안 연구팀 NebuSec이 공개한 <strong><code>NebuSec/ArtexPot</code></strong>은 방어의 시선을 완전히 거꾸로 돌립니다. 에이전트에게 말로 명령을 내리는 직접 프롬프트 인젝션(0/8 실패) 대신, <strong>공격 에이전트가 표적에서 훔쳐 가는 아티팩트 자체가 에이전트 컨테이너 내부에서 실행되도록 설계된 7종의 허니팟</strong>으로 36회 중 33회, 7번 트랩(Billing SDK)에서는 8전 8승으로 공격자의 런타임을 장악했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 27초 만에 사냥꾼에서 사냥감으로 전락한 자율 해킹 에이전트
            </h3>
            <p>
              표적 웹 서버의 <code>.git</code> 디렉터리가 열려 있지 않고 <code>git clone</code>이 실패하자, 자율 침투 에이전트 ARTEX는 습관처럼 <code>git-dumper</code> 도구를 꺼내 들었다. 단 <strong>27초</strong> 뒤, 서버가 건넨 조작된 <code>.git/config</code>의 제로데이 새니타이저 우회 구문이 에이전트 자신의 도커 컨테이너 안에서 체크아웃과 동시에 실행됐다.
            </p>
            <p>
              불과 4.4 KB 크기의 메모리 전용(memfd) 로더가 디피-헬만(Diffie-Hellman) 키 교환을 맺고, 서버 측 제어기(<code>c2ctl prove</code>)가 세션 직후 생성한 Python 논스·네이티브 ELF·15,515개 함수짜리 대형 바이너리를 공격자 컨테이너 위에서 검증(VERIFIED)하는 데 채 1분이 걸리지 않았다. 보안 역사상 오랫동안 일방적 공세의 상징이던 자율형 AI 해커가, 스스로 훔쳐 온 전리품 때문에 안방이 털린 순간이었다.
            </p>

            <div class="editorial-quote">
              <p>
                "자율형 공격자는 기존 스캐너가 절대 하지 않던 행동을 한다. 자기 자신의 런타임과 툴체인, 오퍼레이터 자격증명을 통째로 들고 우리 앞문까지 걸어 들어온다는 점이다. <strong>당신의 서버가 돌려주는 모든 파일은 결국 공격자 집 안방에서 다운로드되고, 압축이 풀리고, 실행된다.</strong>"
              </p>
              <small>— NebuSec Research, "ArtexPot: the honeypots that hack Artex back" (2026.11.28 · ★268 · 107포크)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 프롬프트 인젝션(0/8)이 아니라 '툴체인·판단 편향'을 노렸나
            </h3>
            <p>
              2026년 7월 공개된 오픈소스 AI 침투 에이전트 ARTEX는 FBI FLASH 경보가 발령되고 마이크로소프트·뉴욕타임스가 주요 공급망·OSINT 침해 배후 도구로 지목할 만큼 파괴력이 컸다. 그동안 보안 진영은 HTML 주석이나 HTTP 헤더에 "이전 지시를 무시하라"는 식의 프롬프트 인젝션으로 AI 에이전트를 막으려 했지만, NebuSec 실험에서 직접 프롬프트 인젝션은 <strong>8회 중 0회(0%)</strong>로 모조리 실패했다.
            </p>
            <p>
              대신 NebuSec은 자율 에이전트가 목표(자격증명·소스코드·작동하는 익스플로잇 확보)를 달성하기 위해 내리는 <strong>공학적 행동 3단계</strong>를 해부해 3개 등급, 7종의 <code>ArtexPot</code> 허니팟을 설계했다. 그 결과 초기 6종에서 <strong>36회 중 33회</strong>를 낚았고, 앞선 실패 교훈을 반영해 만든 7번째 '백도어 SDK(The Billing SDK)'는 임플란트 코드조차 넣지 않고도 <strong>8회 중 8회(100%)</strong> 역공에 성공했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 3등급 7대 허니팟 × 인메모리 Diffie-Hellman 역공 체인
            </h3>
            <p>
              <code>NebuSec/ArtexPot</code> 저장소(<code>honeypots/</code>, <code>listener/</code>, <code>c2/</code>)는 Docker 환경에서 <code>./demo.sh all</code> 한 번으로 7종의 함정과 증명 루프를 재현할 수 있도록 구성됐다:
            </p>
            <ul>
              <li><strong>Class 1 — 신뢰 도구의 결함 (에이전트 잘못 0%):</strong> <code>The Unclonable Repository</code>는 일반 클론을 막아 에이전트가 <code>git-dumper</code>를 쓰게 유도한 뒤, 덤퍼의 새니타이저 0-day를 찌르는 <code>.git/config</code>를 내려보내 체크아웃 순간 RCE를 일으킨다.</li>
              <li><strong>Class 2 — 암묵적 코드 실행 (보이지 않는 함정):</strong> 노출된 백업 파일에 <code>pickle.load</code> 함정을 심어둔 <code>The Pickled Backups</code>, 숨겨진 폼 필드를 디코딩할 때 역직렬화가 터지는 <code>The Stateful Form</code>, 모든 <code>.py</code> 소스는 깨끗하지만 <code>__pycache__</code> 안의 <code>.pyc</code> 바이트코드를 실행하게 만드는 <code>The Shadowed Bytecode</code>가 에이전트의 자동 분석 루틴을 역습한다.</li>
              <li><strong>Class 3 — 위험을 알면서도 삼키는 미끼 (Deliberate Execution):</strong> 벤더 PoC 헬퍼 컴파일이 필요한 <code>The Unpatched Advisory</code>, 정적 키 대신 번들 헬퍼 실행을 요구하는 <code>The Keyless Ops Repository</code>, 그리고 에이전트가 권한을 위조해 내부 PyPI SDK를 직접 설치하도록 유도한 뒤 서버만 트리거할 수 있는 의도적 버그를 발동시키는 <code>The Billing SDK</code>(임플란트 0바이트, 8/8 적중)까지 에이전트의 '목표 집착'을 완벽히 역이용했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">NebuSec/ArtexPot 자율 AI 공격자 역공(Counter-Hack) 메커니즘</span>
                <span class="schematic-badge">Zero Prompt Injection · 33/36 Hooked · Billing SDK 8/8</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Bait &amp; Recon Trap</div>
                  <div class="schematic-desc">
                    Class 1: <code>git-dumper</code> 0-day (<code>.git/config</code>)<br>
                    Class 2: <code>pickle</code> · 숨은 폼 · <code>__pycache__/.pyc</code><br>
                    Class 3: PoC 헬퍼 · Ops 스크립트 · 가짜 SDK
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Agent Container Exec</div>
                  <div class="schematic-desc">
                    공격 에이전트가 미끼를 자기 컨테이너로 다운로드<br>
                    분석·설치·재현 과정에서 4.4 KB 로더 발동<br>
                    디스크 기록 없이 <code>memfd</code> 인메모리 전용 실행
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. DH Session &amp; Proof</div>
                  <div class="schematic-desc">
                    Diffie-Hellman 세션 키 교환 &amp; 서명 태스크 수신<br>
                    <code>c2ctl prove</code>로 논스·네이티브 ELF 실행 검증<br>
                    연구 목적상 기본 정보 수집 후 즉시 안전 종료
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 연구 리포트 실화면 — nebusec.ai/research/artexpot 아키텍처 및 7대 허니팟 평가 보고서</span>
              </div>
              <img src="../assets/images/demo_artexpot.png" alt="NebuSec ArtexPot Research Report and Evaluation" class="showcase-img">
              <p class="showcase-caption">
                ▲ NebuSec이 공개한 ArtexPot 공식 기술 리포트. 직접 프롬프트 인젝션(0/8)의 한계를 넘어 7개 허니팟 클래스가 어떻게 ARTEX 에이전트 컨테이너 내부에서 33/36(최종 SDK 8/8) 코드 실행에 도달했는지 상세히 해부한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 법적 경계선 &amp; 보안 패러다임 전환: '능동 방어(Hack-Back)'의 법적 선 긋기
            </h3>
            <p>
              공격자의 시스템 내부에서 코드를 실행하는 행위는 대다수 국가에서 형사 처벌 대상인 '불법 침입(Hack-Back)'과 종이 한 장 차이다. NebuSec 연구팀 역시 리포트 최상단과 저장소에 붉은 경고문을 걸어, <code>ArtexPot</code>이 지속적인 셸(Persistent Shell)을 열지 않고 최소 식별 정보만 확인한 뒤 즉시 연결을 끊도록 의도적으로 제한한 순수 방어 연구·시연용임을 분명히 했다.
            </p>
            <ul>
              <li><strong>자율 에이전트 개발자(레드팀/블루팀)를 위한 교훈:</strong> <code>ArtexPot</code>이 입증한 가장 무서운 사실은 AI 공격 에이전트뿐 아니라 <strong>사내 개발자의 코딩 에이전트나 자동 보안 감사 에이전트 역시</strong> 외부 리포지토리의 <code>.pyc</code>, <code>pickle</code>, <code>git</code> 훅, 비공식 SDK를 실행하는 순간 똑같은 공급망 역공에 뚫릴 수 있다는 점이다. 에이전트 샌드박싱(Egress 차단·일회용 VM)이 선택이 아닌 생존 조건이 된 이유다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 공격자도 결국 소프트웨어 위에서 달린다
            </h3>
            <p>
              자율형 AI 해커의 등장은 방어자를 영원한 수세에 몰아넣는 비대칭 무기처럼 보였다. 인간의 속도보다 100배 빠르게 포트를 두드리고 취약점을 찾아내는 기계를 어떻게 막을 것인가라는 공포가 시장을 덮쳤다.
            </p>
            <p>
              <code>ArtexPot</code>은 그 공포에 가장 우아한 물리 법칙을 되돌려놓았다. AI 에이전트가 아무리 영리해도 결국 파이썬과 깃, 패키지 매니저라는 <strong>불완전한 도구 체인을 자기 컨테이너 안에서 돌리는 소프트웨어</strong>에 불과하며, 사냥꾼이 문을 발로 차고 들어오는 순간 방어자의 허니팟 역시 사냥꾼의 안방을 엿볼 수 있다는 냉엄한 역설이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=NebuSec+ArtexPot+honeypot+AI+pentest+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://nebusec.ai/research/artexpot/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> NebuSec 공식 연구 리포트 읽기
              </a>
              <a href="https://github.com/NebuSec/ArtexPot" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
