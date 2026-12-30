# -*- coding: utf-8 -*-
# Story 3: heygen-com/hyperframes

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] heygen-com/hyperframes                            -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_hyperframes_dec31.jpg" alt="HyperFrames HTML to MP4 AI Video Editor Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="film" style="width:12px;height:12px;fill:#fff;"></i> VIDEO AI #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🎬 일간 +708★ (누적 ★117,029 · Apache-2.0 · v0.10.83)</span>
              <span class="platform-tag">TypeScript / HTML-to-MP4 · MCP · Agent Skills</span>
              <span class="platform-tag">heygen-com / hyperframes</span>
            </div>

            <h2>
              "Premiere 타임라인 대신 HTML을 쓰고, 말로 한 단어만 콕 집어 고친다" : 오픈소스 AI 영상 편집기 <code>HyperFrames</code>
            </h2>

            <div class="article-subheadline">
              HTML·CSS·JS와 탐색 가능한(Seekable) 애니메이션을 결정론적 MP4로 렌더링하는 HeyGen Apache-2.0 코어 — 브라우저·데스크톱 Studio부터 Claude Code·Codex·MCP까지
            </div>
            <p class="article-snippet">
              오늘 GitHub Trending TypeScript 최상위권을 다시 휩쓴 <strong><code>heygen-com/hyperframes</code></strong>(일간 <strong>+708스타</strong>, 누적 <strong>117,029스타</strong>, <code>v0.10.83</code>)는 "영상을 생성형 AI에게 통째로 다시 뽑아달라"는 비효율과 결별합니다. HTML과 CSS·JavaScript로 영상 프로젝트를 조립해 결정론적 MP4로 굽기 때문에, 완성된 영상에서 "제목만 더 키워줘", "이 자막 한 단어만 바꿔줘"라고 말하면 에이전트가 해당 DOM 노드만 정확히 고쳐 재렌더링합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 1초짜리 오타 하나 고치려다 60초 영상을 다시 굽던 악몽
            </h3>
            <p>
              기존 텍스트-투-비디오(Text-to-Video) AI 도구로 제품 런칭 영상을 만들어 본 사람이라면 똑같은 절망을 경험했을 것이다. 15초짜리 홍보 영상이 꽤 근사하게 나왔는데, 8초 지점의 타이틀 폰트가 조금 작거나 컷 전환이 반 박자 느리다. 수정 프롬프트를 넣는 순간 모델은 영상 전체를 확률적으로 다시 생성해 버리고, 방금까지 마음에 들었던 구도와 색감은 온데간데없이 사라진다. 반대로 Adobe Premiere나 After Effects를 켜자니 수백 개의 키프레임과 복잡한 타임라인 트랙이 앞을 가로막는다.
            </p>
            <p>
              HeyGen이 Apache 2.0 라이선스로 오픈소스화해 오늘 <code>v0.10.83</code>까지 맹렬히 진화한 <strong><code>heygen-com/hyperframes</code></strong>는 바로 이 '편집 불가능한 블랙박스 영상'의 딜레마를 웹 표준 코드로 해체했다. 사용자가 원하는 영상을 설명하거나 직접 찍은 스마트폰 푸티지를 올리고, 심지어 참고하고 싶은 기존 영상을 통째로 리메이크해 달라고 하면, <code>HyperFrames</code>는 즉석에서 <strong>프레임 단위까지 수정 가능한 HTML/CSS/JS 프로젝트</strong>를 뱉어낸다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>HTML을 쓰면 비디오가 렌더링된다. 에이전트를 위해 태어났다. 제목을 키우거나 컷을 빠르게 당기고, 딱 한 단어만 표시해 고치라고 말하면 정확히 그 부분만 바뀐다.</strong>"
              </p>
              <small>— heygen-com/hyperframes 공식 README 및 아키텍처 철학</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 영상 업계는 '픽셀 확산'과 'React 프레임워크'를 넘어 순수 HTML로 회귀했는가
            </h3>
            <p>
              프로그래매틱 영상 분야에는 이미 Remotion 같은 React 기반 도구들이 존재했다. 그럼에도 <code>HyperFrames</code>가 단기간에 11만 7천 스타를 모으며 Claude·ChatGPT·Grok의 공식 MCP 커넥터이자 <code>npx skills add heygen-com/hyperframes</code>의 핵심 스킬로 부상한 비결은 <strong>'No React Required(무의존성 표준 웹)'</strong>와 <strong>'에이전트 친화성'</strong>이다.
            </p>
            <p>
              모든 코딩 에이전트(Claude Code, Codex, Cursor, Gemini CLI)가 지구상에서 가장 잘 다루는 언어는 단연 순수 HTML·CSS·SVG·JavaScript다. React 빌드 체인이나 복잡한 상태 훅 없이도, 표준 웹 페이지 위에 탐색 가능한(Seekable) 타임라인 엔진만 얹으면 AI는 데이터 차트 블록, 애니메이션 자막, 스크립트 기반 토킹헤드 편집까지 오차 없는 코드로 빚어낼 수 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 결정론적 탐색 타임라인과 4-웨이 멀티 서피스 엔진
            </h3>
            <p>
              <code>HyperFrames</code>는 단일 편집기 앱이 아니라, 오픈소스 렌더링 코어 위에 네 가지 사용 경로를 결합한 모듈형 비디오 인프라다:
            </p>
            <ul>
              <li><strong>1) 결정론적(Deterministic) HTML-to-MP4 타임라인:</strong> 일반 브라우저 애니메이션은 프레임 드롭에 취약하지만, <code>HyperFrames</code> 코어는 각 프레임 타임스탬프를 <code>seek</code> 가능한 결정론적 클록으로 제어한다. 웹 폰트·CSS 트랜지션·SVG 차트·동영상 푸티지를 프레임 번호 $N$으로 정확히 동결시켜 캡처·인코딩하므로 몇 번을 다시 렌더링해도 1픽셀의 오차 없는 동일 MP4를 얻는다.</li>
              <li><strong>2) 4가지 자유로운 구동 모드 (Studio · CLI · Skills · MCP):</strong> 설치 없이 브라우저나 맥/윈도우/리눅스용 데스크톱 <code>HyperFrames Studio</code>에서 대화형으로 작업할 수도 있고, 터미널에서 <code>hyperframes</code> CLI와 에이전트 스킬(<code>npx skills add heygen-com/hyperframes</code>)로 완전 자동화된 사내 영상 파이프라인을 구축할 수도 있다.</li>
              <li><strong>3) 스크립트 기반 편집 &amp; 영상 리메이크 루프:</strong> 토킹헤드 영상의 대본 텍스트를 지우면 해당 구간 푸티지가 자동 컷 편집되고, 기존 광고 영상을 입력해 레이아웃과 모션 리듬을 분석한 뒤 우리 브랜드의 HTML 프로젝트로 재구성(Remake)하는 워크플로우를 기본 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">HyperFrames 결정론적 HTML-to-MP4 및 에이전트 부분 편집 파이프라인</span>
                <span class="schematic-badge">Apache-2.0 Open Source · v0.10.83 · No React Required</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multimodal Authoring</div>
                  <div class="schematic-desc">
                    <strong>Studio · Agent Skills · MCP</strong><br>
                    프롬프트 · 대본 · 원본 푸티지 · 리메이크<br>
                    단어·타이틀 단위 핀포인트 수정 지시
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Web-Native Composition</div>
                  <div class="schematic-desc">
                    <strong>HTML · CSS · JS · SVG Blocks</strong><br>
                    React 불필요 · 표준 DOM &amp; 카탈로그 블록<br>
                    정밀 타임라인 &amp; Seekable 애니메이션
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Deterministic Rendering</div>
                  <div class="schematic-desc">
                    <strong><code>hyperframes</code> CLI Core</strong><br>
                    프레임 단위 클록 동기화 MP4 인코딩<br>
                    CI/CD·로컬 배치 자동화 및 클라우드 연동
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="clapperboard" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 &amp; 에이전트 영상 제작 워크플로우 — HyperFrames</span>
              </div>
              <img src="../assets/images/demo_hyperframes_dec31.png" alt="HyperFrames open-source AI video editor portal and showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>heygen-com/hyperframes</code> 공식 저장소의 HyperFrames Studio 실구동 데모. HTML/CSS/JS 기반의 개방형 렌더링 코어를 중심으로 브라우저·데스크톱 Studio에서 영상의 특정 단어만 콕 집어 에이전트가 수정하는 워크플로우를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 분석: '무료 Apache-2.0 렌더링 코어'와 '상용 모델 크레딧'의 영리한 분리
            </h3>
            <p>
              AI 아바타와 영상 생성의 선두 주자인 HeyGen이 왜 자사의 차세대 영상 편집 코어를 Apache-2.0이라는 가장 관대한 오픈소스 라이선스로 풀었을까? 답은 생태계 표준 선점에 있다. 누구나 로컬에서 자기 코드와 푸티지로 무료 렌더링을 돌리게 열어둠으로써, 영상 제작의 중간 포맷 자체를 'HTML 기반 HyperFrames 프로젝트'로 표준화하려는 전략이다.
            </p>
            <ul>
              <li><strong>오픈코어 수익화 경계:</strong> CLI와 로컬 렌더링 프레임워크는 100% 무료 오픈소스이지만, 웹/데스크톱 Studio의 호스팅 워크플로우와 월 $25 Pro 플랜에서는 HeyGen Video 1·Seedance 2.5·Lyria 3 Pro 같은 최상위 생성 모델 크레딧(월 25,000크레딧)으로 자연스럽게 업셀링이 일어난다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "미래의 영상 파일은 MP4가 아니라 Git으로 관리되는 HTML이다"
            </h3>
            <p>
              <code>.prproj</code>나 <code>.aep</code> 같은 거대한 바이너리 프로젝트 파일은 코드 리뷰도, Git diff도, AI 에이전트의 정밀한 부분 수정도 허락하지 않았다. <strong><code>HyperFrames</code></strong>는 영상을 다시 <strong>'텍스트와 DOM의 세계'</strong>로 끌어내렸다.
            </p>
            <p>
              이제 마케터와 개발자는 하나의 HTML 저장소 안에서 브랜치를 따듯 홍보 영상을 버전 관리하고, 에이전트에게 단 한 줄의 CSS 수정만으로 수십 개 언어의 런칭 필름을 동시에 찍어내는 시대로 진입하고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=HyperFrames+HeyGen+open+source+video+editor" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://hyperframes.heygen.com" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 문서 &amp; 웹 Studio 체험
              </a>
              <a href="https://github.com/heygen-com/hyperframes" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
