# -*- coding: utf-8 -*-
# Story 3: oxc-project/tsrs (Rust Port of TypeScript 7 Compiler & LSP)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] oxc-project/tsrs : Rust Port of TypeScript 7      -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_tsrs.jpg" alt="oxc-project/tsrs Rust Port of TypeScript 7 Compiler Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · COMPILER</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ ★3,547 · TypeScript 7(Go) 대비 최대 6.62배 빠른 Rust 컴파일러 · 메모리 2.75배 절감</span>
              <span class="platform-tag">GitHub Trending &amp; Rust</span>
              <span class="platform-tag">oxc-project / tsrs</span>
            </div>

            <h2 class="article-headline">
              "마이크로소프트가 TypeScript를 Go로 옮기자, Oxc는 그것을 다시 Rust로 재정복했다" — 최대 6.62배 빠른 드롭인 타입 체커 <code>tsrs</code>
            </h2>

            <div class="article-subheadline">
              Cloudflare·VoidZero(Oxc) 진영이 TypeScript 7.1 베타(Go 네이티브 포팅)의 진단 정확도와 100% 호환되면서도 VS Code·Next.js·MikroORM 등 19개 대형 코드베이스에서 검사 속도 최대 6.62배·피크 메모리 최대 2.75배를 앞지른 순수 Rust 컴파일러·LSP (Apache-2.0)
            </div>
            <p class="article-snippet">
              파이썬 생태계의 <code>ty 1.0</code>에 이어 프론트엔드 타입 체킹 전쟁에도 거대한 Rust 열차가 진입했습니다. Oxc 프로젝트가 공개한 <strong><code>oxc-project/tsrs</code></strong>는 마이크로소프트의 차세대 Go 기반 TypeScript 7 컴파일러(<code>tsgo</code>)를 정밀 포팅한 순수 Rust 드롭인 대체재입니다. <code>pnpm add -D tsrs</code> 한 줄이면 기존 프로젝트에서 <strong>진단 오차 0건</strong>을 유지한 채 <code>--fast</code> 모드로 체크 속도를 최대 <strong>6.62배</strong> 끌어올립니다.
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
              <i data-lucide="flame"></i> 1. 리드: VS Code 5.46 GiB 메모리 장벽을 1.99 GiB로 깎아내린 Rust 컴파일러
            </h3>
            <p>
              마이크로소프트가 타입스크립트 컴파일러를 자바스크립트에서 Go로 포팅한 TypeScript 7(일명 <code>tsgo</code>)을 내놓았을 때, 개발자들은 10배 빨라진 속도에 환호했지만 여전히 한 구석에 묵직한 질문이 남았다. <em>"왜 가비지 컬렉터(GC)가 없는 Rust나 Oxc 생태계와 직접 결합하지 않았는가?"</em> 대규모 모노레포인 VS Code를 TypeScript 7.1 베타로 검사할 때 피크 메모리는 여전히 <strong>5.46 GiB</strong>, 소요 시간은 <strong>5.27초</strong>에 달했다.
            </p>
            <p>
              오늘 GitHub Rust 트렌딩 상단을 꿰찬 <strong><code>oxc-project/tsrs</code></strong>는 그 질문에 대한 Cloudflare와 VoidZero(Oxc)의 실증적 답변이다. 동일한 VS Code 코드베이스와 14코어 Apple M3 Max 환경에서 <code>tsrs --fast</code>는 단 <strong>0.91초(5.80배 가속)</strong>, 메모리 <strong>1.99 GiB(2.75배 절감)</strong>로 검사를 마쳤다. <code>mikro-orm</code>에서는 4.63초를 <strong>0.70초(6.62배)</strong>로, <code>t3code-server</code>에서는 7.20초를 <strong>1.19초(6.05배)</strong>로 단축하면서도 타입 진단 출력은 TypeScript 7.1 베타와 100% 일치했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<code>tsrs</code>의 목표는 단순하다. TypeScript 7.1과 <strong>100% 동일한 적합성(Conformance)</strong>을 유지하면서도 훨씬 적은 메모리 사용량과 압도적으로 빠른 타입 체킹 속도를 제공하는 순수 Rust 드롭인 컴파일러 겸 언어 서버가 되는 것이다."
              </p>
              <small>— oxc-project/tsrs &amp; Cloudflare 엔지니어링 발표 (Apache-2.0 · ★3,547)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '자바스크립트 vs Go'에서 'Go 단일 컴파일러 vs Rust 통합 툴체인'으로
            </h3>
            <p>
              타입스크립트 7의 Go 전환 이후 웹 개발 생태계는 미묘한 분열을 겪고 있었다. 파서·린터(Oxlint)·포매터·번들러(Rolldown)는 모두 <strong>Rust(Oxc)</strong> 기반으로 초고속 통합이 진행 중인데, 정작 가장 무거운 타입 체커만 <strong>Go 런타임</strong>으로 따로 놀며 AST 파싱과 메모리를 이중으로 낭비하는 구조였기 때문이다.
            </p>
            <p>
              Cloudflare 블로그 공개와 함께 <strong>3,547스타</strong>를 돌파한 <code>tsrs</code>는 이 단절을 메운다. TypeScript 7.1의 정식 호환성을 타협 없이 계승하면서도 Go의 가비지 컬렉터 오버헤드와 병렬 체커 제약을 Rust의 제로 코스트 아레나·캐시 설계로 풀어내, CI 비용과 클라우드 워커의 램 한계를 동시에 돌파했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 적응형 병렬 체커 × 무GC 메모리 레이아웃 × <code>--fast</code> 캐시
            </h3>
            <p>
              <code>oxc-project/tsrs</code>가 동일한 TypeScript 알고리즘을 구동하면서도 Go 기반 TypeScript 7.1 베타보다 평균 2.5~6.6배 빠르고 메모리를 절반 이하로 쓰는 비결은 시스템 수준의 최적화에 있다:
            </p>
            <ul>
              <li><strong>가비지 컬렉터 없는 결정론적 아레나 할당:</strong> 수백만 개의 AST 노드와 타입 심볼을 생성·비교하는 컴파일러에서 Go의 GC 마킹과 포인터 추적은 피크 메모리를 2배 이상 부풀린다. <code>tsrs</code>는 Rust의 콤팩트한 데이터 구조와 메모리 레이아웃으로 19개 대형 벤치마크(<code>vscode</code>·<code>supabase-studio</code>·<code>next.js</code> 등) 전 구간에서 피크 RAM을 <strong>1.81배~2.75배</strong> 줄였다.</li>
              <li><strong>적응형 체커 수 및 <code>--fast</code> 증분 캐시:</strong> 기본 모드는 핀닝된 TypeScript 체커 수와 파일 순서 민감도까지 100% 모사하여 '진단 결과 0-diff'를 보장하며, <code>--fast</code> 플래그를 켜면 프로젝트 크기에 맞춘 적응형(Adaptive) 병렬 체커 스케줄링과 추가 캐시를 가동해 <code>next-packages-next</code>(<strong>5.98배</strong>), <code>mikro-orm</code>(<strong>6.62배</strong>) 같은 극단적 속도 향상을 끌어낸다.</li>
              <li><strong>브라우저 WASM 플레이그라운드(<code>tsrs-playground.void.app</code>):</strong> 네이티브 바이너리뿐만 아니라 WebAssembly 빌드를 지원해, 설치 없이 웹 브라우저에서 직접 타입 체킹과 JS Emit 결과를 실시간 테스트할 수 있다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">oxc-project/tsrs (Rust) vs TypeScript 7.1 Beta (Go) 아키텍처 &amp; 실측 성능</span>
                <span class="schematic-badge">Up to 6.62× Faster · Up to 2.75× Less RAM · 100% Conformance</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Zero-GC Rust Frontend</div>
                  <div class="schematic-desc">
                    <code>pnpm exec tsrs --noEmit --fast</code><br>
                    Go GC 오버헤드 제거한 아레나 타입 그래프<br>
                    <code>vscode</code> RAM <code>5.46 GiB → 1.99 GiB</code> (2.75×↓)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Adaptive Parallel Checker</div>
                  <div class="schematic-desc">
                    Default: TypeScript 7.1 진단 결과 100% 일치<br>
                    <code>--fast</code>: 적응형 코어 스케줄링 + 심볼 캐시<br>
                    <code>mikro-orm</code> <code>4.63s → 0.70s</code> (<strong>6.62×↑</strong>)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Oxc/VoidZero Ecosystem</div>
                  <div class="schematic-desc">
                    Oxlint · Rolldown과 단일 Rust 툴체인 결합<br>
                    LSP 서버 &amp; npm <code>@tsrs/*</code> 바이너리 배포<br>
                    실시간 WASM 웹 플레이그라운드 제공
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">웹 플레이그라운드 실화면 — tsrs-playground.void.app 브라우저 WASM 타입 체커</span>
              </div>
              <img src="../assets/images/demo_tsrs.png" alt="oxc-project/tsrs Live WASM Browser Playground" class="showcase-img">
              <p class="showcase-caption">
                ▲ tsrs 공식 브라우저 플레이그라운드(tsrs-playground.void.app) 실행 화면. 순수 Rust로 컴파일된 TypeScript 7 호환 타입 체커가 웹어셈블리 환경에서 즉각적인 타입 진단과 코드 Emit을 수행한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: Apache-2.0 클라우드 엣지 최적화와 TypeScript 주도권
            </h3>
            <p>
              왜 Cloudflare가 Oxc/VoidZero의 TypeScript Rust 포팅에 힘을 실었을까? 서버리스 엣지 워커나 브라우저 내 클라우드 IDE, 수만 개의 동시 프리뷰 빌드를 돌리는 클라우드 플랫폼에게 '타입 체커 하나가 5.5 GiB 메모리를 잡아먹느냐, 1.9 GiB로 끝나느냐'는 곧장 인프라 마진과 서버 밀도를 가르는 치명적인 비용 변수다.
            </p>
            <ul>
              <li><strong>Apache-2.0과 클린 툴체인 통합:</strong> TypeScript(Apache-2.0)와 동일한 Apache-2.0 라이선스 아래, <code>tsrs</code>는 마이크로소프트의 공식 Go 바이너리 밖에서 Oxc(파서·린터·트랜스파일러·번들러)와 한 몸으로 움직이는 '올-인-원 Rust 웹 툴체인'을 완성한다.</li>
              <li><strong>고유한 호환성 과제:</strong> TypeScript 자체가 체커 수나 파일 순회 순서에 따라 미묘하게 다른 진단 메시지를 내는 특성이 있어, <code>tsrs</code> 역시 <code>docs/COMPATIBILITY.md</code>를 통해 미세한 잔여 차이를 투명하게 추적하며 TypeScript 7.1 정식 버전에 맞춰 100% 적합성을 조준하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 언어 도구의 마지막 성벽마저 단일 시스템 언어로 수렴한다
            </h3>
            <p>
              불과 며칠 새 파이썬(<code>ty 1.0</code>)과 타입스크립트(<code>tsrs</code>)라는 지구상에서 가장 거대한 두 동적 언어 생태계의 타입 체커가 나란히 순수 Rust로 재편됐다.
            </p>
            <p>
              컴파일러를 자사 언어로 작성하는 '도그푸딩(Dogfooding)'의 시대가 저물고, <strong>가비지 컬렉터 없는 예측 가능한 속도와 절반 이하의 메모리 풋프린트</strong>가 언어 도구의 절대 기준이 된 지금, 거대 기업의 공식 런타임조차 '더 빠른 커뮤니티 Rust 구현체'와 성능을 겨뤄야 하는 시대가 열렸다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=oxc+tsrs+rust+typescript+7+compiler" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://tsrs-playground.void.app" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 웹 플레이그라운드 체험
              </a>
              <a href="https://github.com/oxc-project/tsrs" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
