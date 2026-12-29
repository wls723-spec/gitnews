# -*- coding: utf-8 -*-
# Story 5: shinyobjectz/raea

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] shinyobjectz/raea                                 -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_raea_dec30.jpg" alt="raea Render Anything Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="clapperboard" style="width:12px;height:12px;fill:#fff;"></i> GPU ENGINE #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 일간 +222★ (누적 ★7,689 · v0.2.0 · FSL-1.1-ALv2)</span>
              <span class="platform-tag">Rust + Bevy 0.20 + V8 + React / TypeScript</span>
              <span class="platform-tag">shinyobjectz / raea</span>
            </div>

            <h2>
              "영상 AI의 뭉개진 손가락 대신, AI가 짠 React·TypeScript 코드를 내 GPU로 렌더링하다" : 만능 창작 엔진 <code>raea</code>
            </h2>

            <div class="article-subheadline">
              V8·Bevy 0.20·WGSL 커널 엔진을 내장해 모션 그래픽·3D 씬·플레이 가능한 게임까지 단일 코드베이스로 구동하고, <code>raea check</code>로 에이전트가 스스로 화질 결함까지 검수
            </div>
            <p class="article-snippet">
              오늘 GitHub General &amp; TypeScript 동시 트렌딩에 오른 <strong><code>shinyobjectz/raea</code></strong>(<code>v0.2.0</code>, 누적 <strong>7,689스타</strong>)는 생성형 영상·게임 AI의 고질적인 한계인 '비결정론적 픽셀 환각'을 정면으로 거부합니다. 프롬프트로 픽셀을 때려 맞히는 대신 AI 에이전트(Claude·ChatGPT·로컬 모델)가 가장 잘 쓰는 React와 TypeScript로 씬을 작성하게 하고, Rust + Bevy GPU 파이프라인이 1초 만에 MP4 영상이나 실시간 게임으로 굽고 <code>raea check</code>로 자가 검수합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 글자가 녹아내리고 물리 법칙이 무너지는 생성형 비디오의 한계
            </h3>
            <p>
              화려한 제품 홍보 영상이나 3D 인터랙티브 설명 영상, 혹은 인디 게임 프로토타입을 생성형 디퓨전 비디오 모델에 맡겨 본 개발자라면 누구나 똑같은 좌절을 겪는다. 세 번째 컷까지는 그럴듯하지만 네 번째 컷에서 UI 글자가 외계어로 뭉개지고, "로고를 3픽셀만 오른쪽으로 옮기고 타이포를 14프레임 빠르게"라는 지시를 내리면 영상 전체가 전혀 다른 그림으로 다시 생성된다.
            </p>
            <p>
              프로그래매틱 비디오와 실시간 3D 게임 엔진을 AI 에이전트 시대에 맞게 하나로 합친 <strong><code>shinyobjectz/raea</code></strong>(Render Anything Engine for Anyone)는 정반대의 해법을 내놓았다. AI 에이전트에게 불안정한 픽셀을 생성시키지 말고, 에이전트가 이미 가장 잘 다루는 <strong>React + TypeScript 컴포넌트</strong>를 작성하게 만든 뒤, 내 컴퓨터의 Vulkan·DirectX 12·Metal GPU 위에서 결정론적으로 굽고 실행하자는 발상이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신이 머릿속에 그린 장면을 말하면 AI가 React와 TypeScript 코드를 쓰고 raea가 내 GPU에서 렌더링한다. raea가 그리는 모든 것은 쿼리 가능한 데이터로 남기 때문에, 에이전트가 프레임을 직접 렌더링해 눈으로 확인하고 사람 없이도 틀린 부분을 고친다.</strong>"
              </p>
              <small>— shinyobjectz/raea 공식 철학 및 에이전트 설계 선언</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 브라우저는 버리고 Bevy + V8 + WGSL을 직결한 이유
            </h3>
            <p>
              기존 코드 기반 영상 툴들이 헤드리스 크로미움을 띄워 DOM을 스크린샷 찍으며 느린 CPU 합성 병목에 시달릴 때, <code>raea</code>는 과감히 브라우저 껍데기를 벗어던졌다. 프로세스 내부에 <strong>V8 JavaScript 엔진과 TypeScript 번들러</strong>를 직접 품고, 그 결과를 <strong>Bevy 0.20</strong> GPU 렌더 파이프라인(WGSL 셰이더 + 가우시안 스플랫 + 3D 물리 + 사운드 믹서)과 하드웨어 비디오 인코더(VideoToolbox/NV12 직결)로 꽂는다.
            </p>
            <p>
              그 결과 Apple Silicon 맥에서 1080p 90프레임 영상을 단 1초 만에 구워내며, 똑같은 <code>.tsx</code> 파일 하나가 명령어에 따라 MP4 영상(<code>raea render</code>)이 되기도 하고, 키보드·물리 엔진이 살아 숨 쉬는 실시간 게임(<code>raea play</code>, <code>raea export-game</code>)으로 변신한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>raea check</code> 자가 품질 검수와 3D 직접 수정-코드 역반영
            </h3>
            <p>
              <code>raea v0.2.0</code>은 창작자와 AI 에이전트가 하나의 타임라인·3D 공간 위에서 협업하도록 설계된 독창적 파이프라인을 갖추고 있다:
            </p>
            <ul>
              <li><strong>1) 에이전트 전용 자가 검수 루프 (<code>raea check</code> &amp; <code>--frame</code>):</strong> 에이전트는 특정 프레임만 정지 화면(<code>-o frame.png --frame 45</code>)으로 뽑아 멀티모달 비전으로 확인하고, <code>raea check</code>를 실행해 잘린 텍스트, 저대비 영역, 안전 영역(Safe Area) 이탈, 프레임 정지, 오디오 라우드니스 오류를 자동 검출한 뒤 코드를 스스로 수정한다.</li>
              <li><strong>2) 3D 씬 직관 편집의 코드 역동기화 &amp; R3F 호환:</strong> 사용자가 3D 월드 안을 걸어 다니며 특정 위치에 핀 댓글을 남기거나 오브젝트를 마우스로 옮기면, 그 변경 사항이 다시 원본 React/TypeScript 코드에 그대로 기록된다. 기존 <code>three.js</code>나 React Three Fiber(<code>&lt;R3F&gt;</code>) 코드도 호환된다.</li>
              <li><strong>3) 온디바이스 폴리/사운드 모델 &amp; 오프라인 모드:</strong> <code>raea make sao</code>·<code>raea make tokensynth</code>로 효과음과 악기 노트를 로컬 생성하고, <code>RAEA_OFFLINE=1</code> 환경변수 하나로 모든 외부 네트워크 호출을 차단한 채 100% 폐쇄망에서 렌더링할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">raea v0.2.0 에이전트 코드-투-GPU(Bevy/V8) 통합 렌더링 루프</span>
                <span class="schematic-badge">Rust + Bevy 0.20 + V8 · Video / 3D / Game</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent TSX Authoring</div>
                  <div class="schematic-desc">
                    <strong><code>~/.claude/skills/raea</code> + <code>/goal</code></strong><br>
                    AI가 React/TS · Three.js · Tailwind 작성<br>
                    <code>raea guide</code> 크래프트 규격 준수
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Rust + V8 + Bevy GPU</div>
                  <div class="schematic-desc">
                    <strong>인프로세스 TS 번들러 &amp; WGSL 커널</strong><br>
                    Vulkan/DX12/Metal 직접 컴포지팅<br>
                    NV12 하드웨어 인코딩 + 통합 오디오 믹서
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. QA Gate &amp; Multi-Target</div>
                  <div class="schematic-desc">
                    <strong><code>raea check</code> (클리핑/대비/음압 검사)</strong><br>
                    60fps MP4 출력 · <code>raea play</code> 실구동<br>
                    독립 실행 게임(<code>export-game</code>) 패키징
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="film" class="showcase-icon"></i>
                <span class="showcase-title">공식 raea 데스크톱 창작 스튜디오 &amp; 에이전트 인박스 — raea.io</span>
              </div>
              <img src="../assets/images/demo_raea_dec30.png" alt="raea Render Anything Engine official studio interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>raea.io</code> 공식 데스크톱 스튜디오 및 에이전트 워크플로우 인터페이스. 좌측 프로젝트 레일과 중앙 채팅·<code>/goal</code> 반복 루프, 수동 타임라인 편집, 3D 워크스루 리뷰 탭이 하나로 통합되어 있으며 macOS·Windows·Linux(AppImage) 빌드를 무료 제공한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 라이선스 전략 &amp; 제작 파이프라인의 지각변동
            </h3>
            <p>
              <code>raea</code>는 엔진과 데스크톱 앱을 무료로 풀되, 라이선스는 2년 후 Apache-2.0으로 자동 전환되는 <strong>FSL-1.1-ALv2</strong>(Functional Source License)를 채택했다. 경쟁 상용 서비스 복제만 막고 개인 창작자와 스튜디오의 활용·수정·재배포는 전면 허용하며, 클라우드 저장소와 크로스-머신 검색, 팀 협업 기능으로 Pro/Team 수익 모델을 분리한 전형적인 현대 오픈 코어 전략이다.
            </p>
            <ul>
              <li><strong>실전 생태계 개방:</strong> 공식 샘플 저장소(<code>shinyobjectz/raea-films</code>)에는 단편 영화·뮤직비디오·게임 등 6개 작품의 Apache-2.0 전체 소스 코드가 공개되어 있어, 개발자들이 코드를 뜯어보며 즉시 학습하고 재조립할 수 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "AI에게 그림을 구걸하던 시대에서, GPU를 코딩시키는 시대로"
            </h3>
            <p>
              텍스트 프롬프트로 영상 한 편을 뽑기 위해 주사위를 수십 번 던지던 시대는 빠르게 지나가고 있다. AI가 짠 정밀한 코드와 내 그래픽카드의 순수 연산력이 만날 때, 영상과 3D와 게임의 경계는 사라지고 모든 수정은 픽셀이 아닌 <strong>논리와 타임라인의 제어</strong> 아래 놓인다.
            </p>
            <p>
              <strong><code>raea</code></strong>는 에이전트가 만든 창작물을 눈으로 감시하고(<code>raea check</code>) 단 1초 만에 구워내는 로컬 GPU 스튜디오의 표준 청사진을 제시하고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=raea+Render+Anything+Engine+Bevy+React" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://raea.io" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 raea 스튜디오 &amp; 쇼케이스
              </a>
              <a href="https://github.com/shinyobjectz/raea" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
