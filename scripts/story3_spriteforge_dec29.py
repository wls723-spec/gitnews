# -*- coding: utf-8 -*-
# Story 3: 0x0funky/agent-sprite-forge

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 3] 0x0funky/agent-sprite-forge                      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_spriteforge_dec29.jpg" alt="Agent Sprite Forge 2D Pixel Art Game Skill Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="gamepad-2" style="width:12px;height:12px;"></i> GAME FORGE #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 일간 3위 +1,490★ (누적 ★10,639 · MIT) · v1.1.3</span>
              <span class="platform-tag">Python + Blender/FFmpeg + Agent Skills</span>
              <span class="platform-tag">0x0funky / agent-sprite-forge</span>
            </div>

            <h2 class="article-headline">
              "API 키 없이 기존 AI 구독 하나로 픽셀 스프라이트·8방향 모션·플레이 가능한 HD-2D 게임까지 찍어내다" : <code>Agent Sprite Forge</code>
            </h2>
            <p class="article-snippet">
              단 하루 만에 <strong>+1,490스타</strong>(누적 10,639스타)를 기록한 <strong><code>0x0funky/agent-sprite-forge</code></strong>는 Claude Code·Codex·Grok·Antigravity에 2D 게임 아트 디렉팅 스킬을 이식합니다. 문장 한 줄로 캐릭터 도트 시트, 32각도 회전/파괴 오브젝트, 그리고 바람과 풀잎이 반응하는 단일 HTML 플레이어블 게임까지 추가 API 결제 없이 완성해 인디 게임 제작의 문턱을 허물고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: "노란 우비를 입은 배달 소년이 항구 거리에서 우산으로 요괴와 싸운다"
            </h3>
            <p>
              2D 인디 게임을 만들려던 개발자들이 가장 먼저 좌절하는 지점은 코딩이 아니라 '일관된 픽셀 아트와 프레임 애니메이션'이다. 생성형 이미지 모델에 "여우 검사 달리기 스프라이트 그려 줘"라고 시키면 첫 번째 장과 두 번째 장의 머리 길이와 칼 색깔이 제멋대로 바뀌고, 격자 정렬이 어긋나 게임 엔진에 넣는 순간 캐릭터가 부르르 떨리는 참사가 벌어진다. 게다가 전문 에셋 생성 SaaS를 쓰자니 별도 API 키와 매달 수십 달러의 추가 구독료가 발목을 잡는다.
            </p>
            <p>
              오늘 GitHub 트렌딩 3위에 오른 <strong><code>0x0funky/agent-sprite-forge</code>(ASF v1.1.3)</strong>는 이 문제를 별도의 모델 학습이나 유료 API 서버 없이 순수 <strong>'에이전트 스킬(Agent Skills)'과 이미지/모션 파이프라인 스크립트</strong>만으로 해결해 버렸다. 한국어·일본어·중국어·영어 README를 모두 갖춘 이 프로젝트에서, 사용자는 이미 결제해 둔 Codex, Grok, Claude Code, Antigravity 구독 하나만 물려두고 원하는 장면을 말로 지시하면 된다. 저장소 상단에 걸린 4편의 데모 — 돌등불 거인과 싸우는 여우 검사, 빗속 항구 소년, 붓질이 닿으면 풀숲이 갈라지고 등불 꽃이 피어나는 화가 소녀 — 는 모두 단일 HTML 파일로 브라우저에서 즉시 플레이되는 결과물이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>AI 구독 하나면 충분하다. API 키는 필요 없다. 문장 하나로 시작해도 좋다 — Codex와 Grok은 각자 혼자서 도끼를 든 수달 벌목꾼의 대기 자세와 도끼질 모션을 처음부터 끝까지 그려냈고, Claude Code가 감독을 맡으면 한층 더 정교한 픽셀 정합성이 나온다.</strong>"
              </p>
              <small>— 0x0funky/agent-sprite-forge 공식 벤치마크(<code>docs/which-ai.md</code>) 및 v1.1.3 릴리스 노트</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '단순 이미지 프롬프트'가 아닌 '감독(Claude) + 안무(Grok) + 작화(Codex) 분업'이 통하는가
            </h3>
            <p>
              <code>Agent Sprite Forge</code>가 주목받는 진짜 이유는 벤더 종속을 깨고 <strong>각 AI CLI의 강점을 게임 스튜디오 파이프라인처럼 엮어 놓았기 때문</strong>이다. 제작자 <code>0x0funky</code>는 동일한 '하늘색 땋은 머리를 가진 무술가의 날아차기' 과제를 두고 5가지 AI 조합을 직접 비교 실험해 투명하게 공개했다.
            </p>
            <p>
              실험 결과, 그림을 그리지 못하는 <code>Claude Code</code>는 뛰어난 아트 디렉터 역할을 수행했고, <code>Grok</code>의 비디오 모델은 자연스러운 물리적 도약과 타격 궤적을 잡는 데 강했으며, <code>Codex</code>는 원본 스프라이트의 도트 격자 위에 프레임별 픽셀을 깔끔하게 정화(Paint)하는 데 강점을 보였다. 세 CLI를 함께 묶은 '추천 파이프라인(<code>$video2dsprite</code> + <code>$generate2dsprite</code>)'은 Grok 클립에서 13개 핵심 동작 프레임을 따고, Claude가 프레임을 검수한 뒤 Codex가 도트를 찍어 65분 만에 실전 게임용 모션 시트를 뽑아냈다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 도트 정합성 보정·32각도 회전 프롭·단일 HTML HD-2D 게임 번들링
            </h3>
            <p>
              <code>agent-sprite-forge</code>는 단순 프롬프트 모음집이 아니라 <code>numpy</code>·<code>Pillow</code>·<code>scipy</code>·<code>ffmpeg</code>·<code>Blender 4.2+</code>가 결합된 정교한 후처리 엔진이다:
            </p>
            <ul>
              <li><strong>1) <code>pixel_edit</code> &amp; 도트 그리드 클린업:</strong> 생성된 원화에서 배경 알파 채널을 깎고, 기존 캐릭터 스프라이트(<code>hero.png</code>)의 색상 팔레트와 픽셀 크기 비율에 맞춰 리샘플링·정렬한다. 최근 <code>v1.1.3</code>에서는 UTF-8 BOM이 포함된 편집 JSON 처리와 xAI 데이터 비보존 팀용 <code>--upload-url</code> 옵션까지 패치됐다.</li>
              <li><strong>2) 말로 만드는 동작 &amp; 32각도 회전·파괴 오브젝트(v1.1 신기능):</strong> 비디오 클립 없이 말로만 지시해도 키프레임과 중간 동작을 설계하며, 우물이나 포장마차 같은 배경 소품 그림 한 장을 넣으면 32방향 회전 스프라이트와 타격 시 산산조각 나는 파편 세트, 8방향 탑다운 걷기 시트까지 자동 생성한다.</li>
              <li><strong>3) <code>living maps &amp; playable games</code> 단일 HTML 컴파일:</strong> 배경 타일·캐릭터 물리·풀잎 흔들림·바람·광원(HD-2D 배틀 및 횡스크롤)을 결합해 서버나 엔진 설치 없이 브라우저에서 바로 열리는 <strong>단일 HTML 파일</strong> 게임으로 내보낸다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Agent Sprite Forge 멀티-에이전트 2D 게임 아트 &amp; HTML5 빌더 파이프라인</span>
                <span class="schematic-badge">MIT · No Extra API Key · Single HTML Output</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Motion &amp; Direction</div>
                  <div class="schematic-desc">
                    <strong>Claude Code(감독) + Grok(영상 모션)</strong><br>
                    <code>$video2dsprite</code>로 키프레임 추출<br>
                    또는 텍스트만으로 키포즈·인비트윈 설계
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Pixel Alignment &amp; Clean</div>
                  <div class="schematic-desc">
                    <strong>Codex/Antigravity + SciPy/Pillow</strong><br>
                    <code>$generate2dsprite</code> 도트 정화<br>
                    8방향 걷기 · 32면 회전 · 파괴 파편화
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Living Map &amp; Single HTML</div>
                  <div class="schematic-desc">
                    <strong>Blender 4.2+(선택) + WebGL/Canvas</strong><br>
                    풀숲 상호작용 · 그림자 · 광원 합성<br>
                    단일 <code>.html</code> 플레이어블 게임 완성
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="layout" class="showcase-icon"></i>
                <span class="showcase-title">공식 저장소 플레이어블 게임 쇼케이스 — github.com/0x0funky/agent-sprite-forge</span>
              </div>
              <img src="../assets/images/demo_spriteforge_dec29.png" alt="Agent Sprite Forge playable pixel art games showcase on GitHub" class="showcase-img">
              <p class="showcase-caption">
                ▲ 0x0funky/agent-sprite-forge 공식 README에 수록된 실전 제작 게임 4종(돌등불 거인 보스전, 빗속 항구 횡스크롤, 붓질이 닿으면 색이 피어나는 낮/밤 숲). 모두 에이전트 스킬과 내장 파이프라인만으로 제작된 단일 HTML 게임들이다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 생태계 파장: "API 종량제 크레딧 SaaS를 우회하는 '구독형 CLI 스킬'의 역습"
            </h3>
            <p>
              그동안 AI 게임 에셋 시장은 토큰당·장당 과금하는 폐쇄형 웹 툴들의 전유물이었다. 그러나 <code>Agent Sprite Forge</code>는 개발자들이 이미 월정액으로 구독 중인 코딩 에이전트(Claude Code, Codex, Grok, Antigravity)를 '연산·그리기 엔진'으로 직접 호출하고, 도메인 노하우만 오픈소스 스킬(<code>SKILL.md</code> + Python 후처리)로 패키징해 배포하는 새로운 문법을 제시했다.
            </p>
            <ul>
              <li><strong>실패 사례까지 공개하는 투명한 평가:</strong> 제작자는 "Antigravity로 로봇 스프라이트를 돌렸더니 23분 만에 2장 그리고 이미지 할당량(Allowance)이 바닥났다"거나 "어느 AI가 어떤 구도에서 뭉개지는지"를 가감 없이 <code>docs/which-ai.md</code>에 기록해 개발자들이 헛돈을 쓰지 않도록 안내한다.</li>
              <li><strong>오늘 HN 4위 <code>Claymation</code>과의 공명:</strong> 같은 날 Hacker News에서 512점을 휩쓴 <code>fournarin/claymation</code>(Three.js 스톱모션 점토 애니메이션 스킬)과 함께, "코드 에이전트에게 3D·2D 아트 디렉팅 스킬을 가르쳐 직접 에셋과 영상을 굽게 만드는" 흐름이 2026년 연말 오픈소스 최대 트렌드로 자리매김했다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 1인 인디 개발자가 스튜디오 아트 팀을 터미널에 들이다
            </h3>
            <p>
              예전에는 게임 아이디어가 떠올라도 도트 찍을 아티스트를 구하거나 수백 시간씩 Aseprite를 붙잡아야 프로토타입 하나를 만질 수 있었다. 이제는 에이전트에게 스킬 폴더 하나를 꽂아 두고 "수달 벌목꾼의 도끼질과 바람에 흔들리는 갈대밭을 만들어 줘"라고 지시하는 것으로 충분하다.
            </p>
            <p>
              <strong><code>Agent Sprite Forge</code></strong>가 증명한 것은 AI가 인간 아티스트를 대체한다는 뻔한 구호가 아니다. <strong>누구든 머릿속에만 있던 작은 세계를 오늘 밤 브라우저 안에서 직접 걸어 다닐 수 있게 된 '창작 주권의 해방'</strong>이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=agent-sprite-forge+0x0funky+pixel+art+game" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/0x0funky/agent-sprite-forge" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
