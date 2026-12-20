# -*- coding: utf-8 -*-
# Story 5: Bndrwe/bob (EARLY ROCKET B2 #1)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] Bndrwe/bob : EARLY ROCKET B2 #1                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_bob_dec21.jpg" alt="Bob 1.12MB Zero-Dependency 3D Engine for AI Agents Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="box" style="width:12px;height:12px;fill:#fff;"></i> EARLY ROCKET</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 49.8시간 만에 ★2,348 (47.11★/h · 포크 199) · MIT</span>
              <span class="platform-tag">Rattle / 3D &amp; Path Tracing</span>
              <span class="platform-tag">Bndrwe / bob</span>
            </div>

            <h2 class="main-headline article-headline">
              "Blender보다 192배 빠른 1.12MB 단일 바이너리로 AI 에이전트가 3D·영상을 빚는다" : 제로 의존성 3D 엔진 <code>Bob 1.0</code>
            </h2>

            <div class="article-subheadline">
              1,000토큰짜리 <code>bob spec</code>으로 문법을 익히고, '거의 닿아 있는 부품(almost touch)' 같은 기하학 경고를 읽어 스스로 고치는 에이전트 전용 3D 모델러 &amp; CPU 패스 트레이서
            </div>
            <p class="article-snippet">
              코딩 에이전트에게 Blender Python 스크립트를 짜게 시키면 무거운 프로세스 기동과 기하학 오류를 못 봐 붕 떠 있는 손잡이, 뚫린 메쉬를 뱉어내기 일쑤였습니다. 공개 <strong>49.8시간 만에 2,348스타</strong>(시간당 <strong>47.11★/h</strong>)를 돌파하고 어제 <code>v1.0</code> 정식 릴리스에 오른 <strong><code>Bndrwe/bob</code></strong>은 단 <strong>1,121,888바이트(1.12MB)</strong> 정적 바이너리 하나로 3D 모델링·불리언 연산·HDRI/물리 기반 조명·CPU 패스 트레이싱·GLB/STL/MP4 출력을 모두 해냅니다. 31종 벤치마크에서 Blender 대비 평균 <strong>192배(최대 407배)</strong> 빠른 속도에, 에이전트가 스스로 오류를 진단할 수 있는 컴팩트 검증 피드백까지 얹어 차세대 에이전트 3D 표준으로 급부상했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 0.0055mm 간격으로 붕 뜬 머그컵 손잡이를, 렌더링 없이 텍스트 경고로 잡다
            </h3>
            <p>
              에이전트에게 <em>"호두나무 테이블 위에 놓인 흰 세라믹 머그컵을 모델링해서 1080p로 렌더링하고 GLB도 뽑아줘"</em>라고 시킬 때, 가장 흔한 참사는 컵 몸통과 손잡이가 0.5mm 어긋나 허공에 떠 있거나 3D 프린팅이 불가능한 비다양체(Non-manifold) 메쉬가 나오는 것이다. 에이전트는 거대한 Blender 창을 띄워 눈으로 확인하지 않는 이상, 자기 코드가 만든 3D 공간의 틈새를 알 길이 없다.
            </p>
            <p>
              <strong><code>Bndrwe/bob</code></strong>은 바로 그 에이전트의 '시각적 맹점'을 텍스트로 뚫어주었다. 에이전트가 몇 줄짜리 Bob 스크립트를 실행하면 밀리초 단위로 부품을 조립한 뒤 즉시 요약표를 되돌려준다: <code>warning: parts "mug" and "handle" almost touch (gap 0.0055); join them with add() or move one</code>. 에이전트는 렌더링에 수십 초를 태우기도 전에 이 한 줄을 읽고 손잡이 좌표를 밀착시킨 뒤, 손잡이 구멍 1개(<code>g=1</code>)가 뚫린 완벽한 폐곡면 솔리드(<code>WT=ok NM=0</code>)가 완성됐음을 확인하고 비로소 포토리얼 패스 트레이싱에 돌입한다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>당신이 Bob을 배울 필요는 없다. 당신의 에이전트가 배운다.</strong> 한 화면에 들어오는 <code>bob spec</code>(약 1,000토큰)을 읽고, 짧은 스크립트를 짜며, Bob이 돌려주는 기하학 검증을 읽어 스스로 실수를 고친 뒤 모델·사진·영상을 건넨다."
              </p>
              <small>— Bndrwe/bob v1.0 README 설계 철학 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 1.12MB 바이너리 하나가 Anthropic의 검증 언어 'Rattle'로 증명한 성능 혁명
            </h3>
            <p>
              <code>Bob</code>의 기술적 정체성을 들춰보면 또 하나의 흥미로운 사실이 드러난다. 이 1,121,888바이트짜리 초경량 3D 엔진의 소스 파일(<code>src/*.rt</code>, <code>kernel/</code>) 전체가 Anthropic이 최근 프리뷰로 공개한 의존 타입(Dependent-type) 시스템 언어 <strong><code>Rattle</code></strong>로 작성됐다는 점이다. <code>bazel build //:bob_proved</code> 명령으로 모든 연산자·배열 인덱스·형변환·부동소수점 연산과 폐곡면 검사·GLB 컨테이너 커널의 안전성을 형식 검증(Formal Proof)해 냈다.
            </p>
            <p>
              덕분에 속도는 압도적이다. 31종 파트 벤치마크(<code>Blender 4.0.2</code>, <code>Sculta 0.4.8-dev</code> 대조)에서 Bob은 Blender 대비 평균 <strong>192배, 최대 407배</strong> 빠른 빌드 속도를 기록했고, 어제 나온 <code>v1.0</code>에서는 64각 구멍 4개에 <code>bevel(all)</code>을 거는 극한 판재 작업조차 기존 <code>0.1.10</code>의 184초에서 <strong>0.05초</strong>로 단축했다. 24개 예제 씬의 CPU 패스 트레이싱 역시 84.7초에서 63.2초로 25%가량 빨라지면서도 픽셀 단위로 완벽히 동일한 이미지를 보장한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 최소 토큰 문법·기하학 정합성 검사·배치 MCP 파이프라인
            </h3>
            <p>
              인간 GUI 툴을 억지로 API로 감싼 기존 3D 솔루션과 달리, Bob은 태생부터 <strong>LLM 컨텍스트 예산과 에이전트 피드백 루프</strong>에 맞춰 설계되었다:
            </p>
            <ul>
              <li><strong>1) 1,000토큰 <code>bob spec</code> &amp; 저토큰 MCP 배치:</strong> 에이전트가 문법을 익히고 <code>eval --json</code> 검증을 돌리는 데 드는 토큰을 <code>0.1.6</code> 대비 절반 수준으로 압축했다. 내장 <strong>MCP 서버</strong>를 통해 부품 변형(Variant) 20개를 한 번에 배치 생성하면 20번 개별 호출할 때보다 모델당 토큰 소비를 약 70% 절감한다.</li>
              <li><strong>2) 밀리초 단위 기하학 자가 진단(<code>WT</code>·<code>NM</code>·<code>g</code>·<code>almost touch</code>):</strong> 각 파트마다 꼭짓점(V), 면(F), 수밀(Watertight <code>WT=ok</code>), 비다양체 모서리(<code>NM=0</code>), 종수/구멍 수(<code>g</code>), 부피(<code>vol</code>), 바운딩 박스(<code>bbox</code>)를 뱉어내고 줄·칸 단위 에러와 수정 가이드를 함께 제시한다.</li>
              <li><strong>3) 풀 파이프라인 CPU 패스 트레이서 &amp; 멀티 포맷 출력:</strong> HDRI·물리 하늘, 금속·유리·피하 산란(SSS), 사진 텍스처, 피사계 심도(DoF) 렌즈 효과를 의존성 제로 CPU 렌더러로 그려내며(Apple Metal·NVIDIA OptiX 실험 백엔드도 별도 제공), 최종 산출물을 PNG, 루프 GIF/영상, <strong>GLB·STL·OBJ</strong>로 내보내 Blender나 3D 프린터, 웹에 즉시 투입한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Bob 1.0 에이전트 중심 3D 모델링 &amp; 포토리얼 패스 트레이싱 루프</span>
                <span class="schematic-badge">1.12 MB Static Binary · Zero Deps · Formal Proved Kernel · MCP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Compact Spec &amp; Script</div>
                  <div class="schematic-desc">
                    <strong><code>bob spec</code> (~1K 토큰) 학습</strong><br>
                    자연어 브리프 → 간결한 Bob 스크립트<br>
                    MCP 배치 모드로 다중 변형 동시 합성
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Solid &amp; Gap Diagnostics</div>
                  <div class="schematic-desc">
                    <strong>렌더링 전 밀리초 기하학 검수</strong><br>
                    <code>WT=ok</code> · <code>NM=0</code> · <code>almost touch</code> 탐지<br>
                    <code>--preview</code> 고속 검증으로 에이전트 자가 수정
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Path Trace &amp; CAD Export</div>
                  <div class="schematic-desc">
                    <strong>HDRI · 유리 · 금속 · SSS 패스 트레이싱</strong><br>
                    PNG · 궤도 회전 GIF/MP4 렌더링<br>
                    GLB · STL · OBJ 내보내기 (Blender 호환)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="bar-chart-2" class="showcase-icon"></i>
                <span class="showcase-title">공식 벤치마크 결과 — Bob vs Sculta vs Blender 31종 파트 생성 속도·메모리 비교</span>
              </div>
              <img src="../assets/images/demo_bob_dec21.png" alt="Bob against Sculta and Blender benchmark summary chart on GitHub" class="showcase-img">
              <p class="showcase-caption">
                ▲ github.com/Bndrwe/bob 공식 저장소의 Blender 4.0.2·Sculta 대비 벤치마크 요약 화면. Blender 대비 최대 407배(평균 192배), Sculta 대비 최대 4.3배 빠른 모델링 성능과 1.12MB 단일 바이너리 아키텍처를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: '사람의 GUI 툴'에서 '에이전트의 헤드리스 컴파일러'로
            </h3>
            <p>
              지난 30년간 3D 소프트웨어 시장은 사람이 마우스와 단축키로 버텍스를 당기는 무거운 GUI 워크스테이션(Blender, Maya, Cinema 4D, SolidWorks) 중심으로 설계되어 왔다. AI 에이전트가 등장한 뒤에도 대부분의 시도는 그 거대한 GUI 위에 어설픈 Python 래퍼를 얹는 수준에 머물렀다.
            </p>
            <ul>
              <li><strong>에이전트 네이티브 소프트웨어의 승리 공식:</strong> <code>Bob</code>은 그래픽 창도, 수 기가바이트짜리 런타임 의존성도 모두 걷어내고 오직 <strong>"에이전트가 읽기 가장 좋은 텍스트 진단 피드백 + 클라우드 컨테이너 어디서나 1초 만에 복사해 실행되는 1.12MB 정적 바이너리 + MIT 라이선스"</strong>에 집중했다. 그 결과 클라우드 샌드박스 에이전트가 별도 GPU나 X11 디스플레이 없이도 즉석에서 산업용 CAD 프로토타입과 제품 컷을 찍어내는 새로운 표준을 열었다.</li>
              <li><strong>검증된 커널과 인간 도구와의 공존:</strong> Bob은 기존 3D 도구를 부정하지 않고 최종 결과물을 GLB·STL·OBJ로 깔끔히 내보내 Blender나 3D 프린터로 넘겨준다. 대신 "90%의 초안·기하학 검증·배치 렌더링"을 에이전트가 밀리초 단위로 끝내도록 판을 바꿨다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 이제 3D 공간도 코드 한 줄처럼 컴파일되고 검증된다
            </h3>
            <p>
              <em>"에이전트가 눈이 없어서 3D를 못 만든다면, 공간의 오류를 정확한 숫자와 문장으로 번역해 귀에 대고 말해주면 된다."</em> <code>Bob 1.0</code>이 49시간 만에 2,300명 이상의 개발자를 매료시킨 것은 단지 192배 빠른 속도 때문만이 아니라, AI 시대의 도구가 어떤 인터페이스를 가져야 하는지에 대한 가장 명쾌한 답안을 1.12MB 안에 증명해 보였기 때문이다.
            </p>
            <p>
              오늘 당신의 코딩 에이전트에게 웹페이지 하나 대신 책상 위 조명을 받은 황동 스탠드와 3D 프린팅용 브래킷 한 개를 주문해 보는 것은 어떨까?
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Bndrwe+bob+3d+engine+ai+agents" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/Bndrwe/bob" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
