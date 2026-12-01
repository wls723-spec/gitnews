# -*- coding: utf-8 -*-
# Story 4: finiteloop/truss (Bret Taylor's Agent-First Formal Verification Language)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] finiteloop/truss : Agent-Written Language         -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_truss.jpg" alt="Bret Taylor Truss Programming Language for AI Agents Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="check-circle" style="width:12px;height:12px;fill:#fff;"></i> STORY #4 · LANGUAGE DESIGN</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🏛️ ★430 (41.7h) · Bret Taylor 신작 · "인간이 쓰기 편한 문법 대신 에이전트의 수학적 증명을 선택하다"</span>
              <span class="platform-tag">GitHub New Rising</span>
              <span class="platform-tag">finiteloop / truss</span>
            </div>

            <h2 class="article-headline">
              "더 이상 인간이 코드를 타이핑하지 않는 시대의 언어" — 브렛 테일러가 공개한 AI 에이전트 전용 정형 검증 언어 <code>Truss</code>
            </h2>

            <div class="article-subheadline">
              인간의 작성 편의성(Authoring Ergonomics)을 과감히 버리고, 계약(<code>contract</code>)과 구현체(<code>provider</code>), 동봉된 증명 파일(<code>package.proof</code>)을 컴파일러가 수학적으로 검증해 코드 생성까지 무결성을 보존하는 Rust 기반 신언어 <code>finiteloop/truss</code> (Apache-2.0)
            </div>
            <p class="article-snippet">
              구글 지도 공동 창시자이자 세일즈포스 공동 CEO·OpenAI 이사회 의장을 맡아온 브렛 테일러(Bret Taylor)가 Rust로 구현된 전혀 새로운 프로그래밍 언어 프로토타입 <strong><code>finiteloop/truss</code></strong>를 공개해 41시간 만에 430스타를 모았습니다. <code>Truss</code>는 코드의 주된 작성자가 인간에서 AI 에이전트로 넘어갔다는 전제 아래, <strong>"작성할 때 토큰을 더 쓰더라도 인간은 단번에 검증할 수 있고 실행 시 100% 수학적으로 안전한 소프트웨어"</strong>를 목표로 설계됐습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 50년간 프로그래밍 언어를 지배해 온 '인간 타이핑 편의주의'와의 결별
            </h3>
            <p>
              C에서 Python, Ruby, TypeScript에 이르기까지 지난 반세기 동안 모든 프로그래밍 언어의 설계 목표는 단 하나였다. <strong>"인간 개발자가 키보드로 코드를 덜 치고, 읽기 쉽게 만들자."</strong> 동적 타이핑과 암묵적 형 변환, 느슨한 부작용 허용은 모두 인간의 손가락 피로를 줄이기 위한 타협이었다.
            </p>
            <p>
              브렛 테일러가 <code>finiteloop/truss</code> 저장소 서문에 내건 표는 그 50년 역사의 전제를 정면으로 뒤집는다. 전통 언어가 '인간의 편집(Editing)'과 '편의성'에 최적화됐다면, <code>Truss</code>는 <strong>'인간의 검증(Verification)'</strong>과 <strong>'정확성(Correctness)'</strong>에 최적화한다. AI 에이전트가 코드를 짜는 시대에는 작성 시점에 토큰과 연산 시간을 10배 더 쓰더라도, 일단 증명된 패키지는 영구적인 견고함과 속도를 보장해야 한다는 철학이다.
            </p>

            <div class="editorial-quote">
              <p>
                "AI 이전에 작성된 대부분의 소프트웨어는 불완전하고 보안에 취약하며 느리기 때문에 우리는 결국 그 코드들을 다시 쓰게 될 것이다. 나는 <strong>증명 가능할 만큼 정확하고, 검증 가능할 만큼 안전하며, 믿을 수 없을 만큼 빠른 소프트웨어</strong>를 원한다 — 그리고 에이전트를 통해 그 품질을 갖춘 전례 없는 규모의 소프트웨어를 만들고 싶다."
              </p>
              <small>— Bret Taylor, finiteloop/truss 공식 README 선언문 (2026.11.30 · ★430 · Apache-2.0)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 기존 정형 검증(Lean·Coq)은 대규모 코드베이스에서 좌초했는가
            </h3>
            <p>
              "코드가 수학적 사양을 만족함을 컴파일 타임에 증명한다"는 정형 검증(Formal Verification)의 이상은 수십 년 전부터 존재했다. 하지만 대규모 실무 소프트웨어에서는 늘 실패했다. 의존 패키지가 바뀔 때마다 전체 프로그램의 증명을 처음부터 다시 계산해야 했고, 증명 작성 비용이 실제 구현 코드의 10배를 넘겼기 때문이다.
            </p>
            <p>
              <code>Truss</code>는 이 두 가지 벽을 AI 에이전트 시대의 아키텍처로 정면 돌파한다. 첫째, 증명을 쓰는 지루한 작업은 에이전트가 작성 시점에 토큰을 써서 대신 수행한다(<code>truss proof update</code>). 둘째, 패키지 경계를 <strong>계약(Contract)과 제공자(Provider)</strong>로 완전히 분리하고, 증명 결과물을 구현체 옆에 <code>package.proof</code> 파일로 동봉해(Proof-Carrying Code), 이를 가져다 쓰는 상위 프로그램은 구현체 전체를 다시 증명할 필요 없이 <strong>10배 이상 빠른 증명 검증(Validation)</strong>만으로 전체 안전성을 확신할 수 있게 했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>contract</code> · <code>provider</code> · <code>package.proof</code> 3단 검증 사슬
            </h3>
            <p>
              <code>finiteloop/truss</code>의 <code>compiler/</code>(Rust 워크스페이스)·<code>verification/</code>·<code>library/</code> 코드베이스가 보여주는 실제 작동 원리는 3단계로 맞물린다:
            </p>
            <ul>
              <li><strong>명세 계약(<code>contract</code>)과 부작용(<code>effects</code>) 선언:</strong> <code>ReplaceElement</code> 예제처럼 계약 파일(<code>.truss</code>)에 <code>requires index &lt; words.len</code>(사전조건), <code>ensures result == old(words[index]) ...</code>(사후조건), <code>terminates</code>(무한루프 방지), 그리고 <code>effects { read(words), write(words) }</code>(메모리 접근 범위)를 명시한다. 인간 리뷰어는 복잡한 구현 대신 이 짧은 계약서만 읽으면 된다.</li>
              <li><strong>구현체(<code>provider</code>)와 오프라인 증명(<code>package.proof</code>):</strong> <code>InlineMap</code>이나 <code>SortedMap</code> 같은 개별 구현체는 <code>truss proof update</code>를 실행해 자신이 계약의 모든 조건을 만족함을 입증하는 증거 파일(<code>package.proof</code>)을 생성한다. 클라이언트는 <code>package.truss</code>에서 <code>bind Map to provider "..."</code>로 원하는 구현체를 갈아 끼우기만 하면 된다.</li>
              <li><strong>코드 생성·링킹까지 이어지는 종단간 보존:</strong> 컴파일러는 소스코드를 번역할 때 관찰 가능한 동작이 보존됨을 함께 증명하고, 분리 컴파일 규칙(Separate-Compilation Rule)을 통해 다른 검증된 패키지와 링킹된 뒤에도 보장 조건이 깨지지 않음을 확인한다. 표준 라이브러리(<code>library/</code>)에는 이미 정렬 불변성(<code>Sort</code>), 청크 경계 무관 바이트 다이제스트 보존(<code>SHA-256</code>), 분할 읽기 대응(<code>HTTP response framing</code>)까지 실전 계약 예제가 포함되어 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Truss 계약-증명 기반 에이전트 소프트웨어 빌드 아키텍처</span>
                <span class="schematic-badge">Contract ↔ Provider + package.proof ↔ Verified Binary</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Contract (Human-Auditable)</div>
                  <div class="schematic-desc">
                    <code>requires</code> / <code>ensures</code> 불변 조건 명세<br>
                    <code>terminates</code> 종료 보장 &amp; <code>effects</code> 메모리 격리<br>
                    인간 리뷰어는 짧은 계약서만 검증
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Provider &amp; <code>package.proof</code></div>
                  <div class="schematic-desc">
                    에이전트가 토큰을 투입해 구현체 &amp; 증명 생성<br>
                    <code>truss proof update</code> → <code>package.proof</code> 동봉<br>
                    클라이언트는 10× 빠른 증명 유효성 확인만 수행
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. End-to-End Codegen</div>
                  <div class="schematic-desc">
                    Sort · SHA-256 · HTTP 프레이밍 등 표준 계약 제공<br>
                    번역 보존 증명 &amp; 분리 컴파일 링크 불변성 유지<br>
                    모듈 바인딩 교체 시에도 전체 안전성 유지
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — finiteloop/truss 저장소 및 contract · provider · package.proof 문법 명세</span>
              </div>
              <img src="../assets/images/demo_truss.png" alt="finiteloop/truss GitHub Repository and Contract Proof Example" class="showcase-img">
              <p class="showcase-caption">
                ▲ finiteloop/truss 저장소에 공개된 계약(contract) 및 제공자(provider) 바인딩 아키텍처. 패키지 단위로 package.proof 증거를 동봉해 대규모 프로젝트에서도 정형 검증이 선형으로 확장되도록 설계됐다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 생태계 &amp; 아키텍처 논쟁: "AI 시대의 Rust 다음 타자는 누구인가"
            </h3>
            <p>
              Rust의 소유권 모델이 인간에게는 가파른 학습 곡선이었지만 역설적으로 AI 코딩 에이전트에게는 "컴파일러가 메모리 버그를 대신 잡아주는 최고의 가드레일"이 된 것처럼, 업계에서는 이미 "에이전트가 짜는 코드에 최적화된 다음 세대 언어"를 둘러싼 담론이 달아오르고 있다.
            </p>
            <ul>
              <li><strong>프로토타입의 한계와 담론의 가치:</strong> 브렛 테일러 스스로도 <code>Truss</code>를 "대화를 시작하기 위한 프로토타입"이라고 명시했듯, 당장 범용 생태계 라이브러리나 기존 C/Rust FFI 생태계를 대체할 단계는 아니다. 그럼에도 "인간의 코드 리뷰 대역폭이 병목이 된 AI 시대에, 코드가 아니라 계약과 증명을 리뷰하게 만드는 언어"라는 문제의식은 소프트웨어 공학의 핵심을 정확히 관통한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 인간이 코드를 읽지 않아도 안심할 수 있는 유일한 조건
            </h3>
            <p>
              AI가 하루에 수만 줄의 코드를 뱉어내는 세상에서, "인간이 한 줄씩 눈으로 읽고 버그가 없길 기도하는" 전통적인 코드 리뷰는 이미 수명을 다했다.
            </p>
            <p>
              <code>Truss</code>가 던진 화두는 명징하다. 미래의 프로그래밍 언어가 감동시켜야 할 대상은 더 이상 개발자의 손가락이 아니라, 실행 전 단 한 점의 거짓도 허용하지 않는 <strong>수학적 증명 검증기</strong>다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Truss+programming+language+Bret+Taylor+AI+agents" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/finiteloop/truss" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
