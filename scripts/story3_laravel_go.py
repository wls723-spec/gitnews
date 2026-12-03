# -*- coding: utf-8 -*-
# Story 3: laravel/go & laravel/rust-framework (Laravel의 PHP→Go·Rust 공식 대이동과 COBOL 패러디 열풍)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] laravel/go & laravel/rust-framework               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_laravel_go.jpg" alt="Laravel Go and Laravel Rust Compiled Runtime Migration Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · WEB INFRA</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GH ★1,245 · HN 296점(Laravel Go) &amp; 339점(Laravel COBOL 패러디) · PHP 대비 18배 빠른 컴파일 시대</span>
              <span class="platform-tag">GitHub &amp; Hacker News</span>
              <span class="platform-tag">laravel / go &amp; rust-framework</span>
            </div>

            <h2 class="article-headline">
              "AI 코딩 시대에 웹 프레임워크는 컴파일러를 입어야 한다" — PHP 제왕 <code>Laravel</code>의 Go·Rust 동시 상륙
            </h2>

            <div class="article-subheadline">
              테일러 오트웰이 이틀 연속 공식 투하한 <code>Laravel Go</code>(표준 <code>net/http</code>·고루틴 네이티브)와 <code>Laravel Rust</code>(Axum·Tokio, PHP 대비 18배 속도) — 내장 에이전트 스킬로 AI가 짜는 코드에 컴파일 타임 가드레일을 씌우다 (MIT)
            </div>
            <p class="article-snippet">
              지난 15년간 PHP 웹 개발의 상징이었던 라라벨(Laravel)이 공식 GitHub 조직 아래 <strong><code>laravel/go</code></strong>(★1,245)와 <strong><code>laravel/rust-framework</code></strong>를 이틀 만에 연달아 공개하며 개발자 커뮤니티를 발칵 뒤집어 놓았습니다. "인간이 코드를 한 줄씩 읽고 쓰는 시대가 저물면서 <strong>엄격한 타입 시스템과 빠른 컴파일러</strong>가 최고의 AI 가드레일이 됐다"는 선언은 곧바로 <code>laravel-cobol</code>(HN 339점) 패러디와 치열한 아키텍처 논쟁으로 번졌습니다.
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
              <i data-lucide="flame"></i> 1. 리드: PHP 코끼리에서 고퍼(Go)와 게(Rust)로 갈아탄 15년 제국의 선언
            </h3>
            <p>
              웹 개발 역사에서 라라벨(Laravel)과 PHP는 떼려야 뗄 수 없는 동의어였다. 라우팅, ORM(Eloquent), 큐(Queue), 세션, 인증을 한 상자에 담아 '배터리 포함(Batteries-included)' 생산성을 극대화한 라라벨은 수많은 스타트업의 첫 번째 무기였다. 그런데 창시자 테일러 오트웰(Taylor Otwell)이 12월 1일 <strong>Laravel Rust</strong> 베타를 낸 바로 다음 날, 12월 2일 <strong><code>laravel/go</code></strong>까지 공식 출시하며 판을 완전히 흔들어 버렸다.
            </p>
            <p>
              반응은 즉각적이고도 폭발적이었다. <code>laravel/go</code>는 공개 직후 1,245스타와 해커뉴스 296점·227댓글을 빨아들였고, 몇 시간 뒤에는 커뮤니티가 풍자 프로젝트 <strong><code>pihedy/laravel-cobol</code></strong>(★123, HN 339점)을 올리며 "내일은 Laravel C++이 나오느냐"는 유쾌한 패러디가 뒤따랐다. 하지만 농담을 걷어낸 자리에는 묵직한 질문이 남는다. <em>왜 PHP의 간판 프레임워크가 직접 Go와 Rust로 자기 자신을 재구현하고 나섰는가?</em>
            </p>

            <div class="editorial-quote">
              <p>
                "<code>Laravel Go</code>와 <code>Laravel Rust</code>는 앞으로 인간이 애플리케이션 코드를 직접 쓰거나 수동으로 읽지 않는 시대를 전제로 설계됐다. AI 에이전트가 코드를 작성할수록 <strong>강력한 가드레일, 엄격한 컴파일러, 배터리 포함 관례</strong>가 그 어느 때보다 중요해진다."
              </p>
              <small>— Taylor Otwell, Introducing Laravel Go (2026.12 · MIT · Built-in Agent Skills)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '개발자 손맛'에서 'AI 에이전트 친화 컴파일 타깃'으로의 이동
            </h3>
            <p>
              과거 동적 스크립팅 언어(PHP·Ruby·Python)가 사랑받은 이유는 문법이 유연하고 보일러플레이트가 적어 인간 타이핑 속도가 빨랐기 때문이다. 하지만 코딩 에이전트가 수천 줄의 백엔드를 1분 만에 생성하는 지금, 동적 언어의 '마법(Magic)'과 느슨한 타입은 오히려 AI가 런타임 버그를 몰래 심어 놓기 쉬운 온상이 됐다.
            </p>
            <p>
              라라벨의 해법은 <strong>관용적(Idiomatic) 컴파일 언어 포팅 + 내장 에이전트 스킬(Built-in Agent Skills)</strong>이다. <code>Laravel Rust</code>가 Axum·Tokio 위에서 DB 컬럼명·관계·폼 검증·시크릿을 컴파일 타임에 못 박아 <strong>Laravel PHP 대비 18배 속도</strong>를 낸다면, <code>Laravel Go</code>는 매크로나 복잡한 제네릭 마법을 덜어내고 Go의 단순한 문법과 초고속 컴파일 루프로 인간과 AI 에이전트 모두가 1초 안에 피드백을 주고받도록 설계했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 제로 서드파티 <code>net/http</code> × 고루틴 × Inertia/Vite Plus 풀스택
            </h3>
            <p>
              <code>laravel/go</code>(Go 1.27+ · Node 22.18+)는 PHP 문법을 Go에 억지로 욱여넣는 대신 Go 표준 라이브러리의 정통성을 그대로 끌어안았다:
            </p>
            <ul>
              <li><strong>서드파티 웹 프레임워크 없는 순수 <code>net/http</code> 코어:</strong> Gin이나 Echo 같은 외부 라우터에 기대지 않고 Go 표준 <code>net/http</code>와 경량 고루틴 위에 구축했다. 앱 자체가 표준 <code>http.Handler</code>이며 <code>*web.Request</code>가 <code>*http.Request</code>를 임베드하므로 기존 Go 생태계 미들웨어를 수정 없이 꽂아 쓸 수 있다.</li>
              <li><strong>풀스택 배터리 내장(DB·큐·스케줄러·Inertia):</strong> PostgreSQL 기반 쿼리 빌더·모델·마이그레이션·시더·팩토리, 암호화 쿠키/CSRF·서명 URL, Redis/백그라운드 큐 워커·스케줄러뿐 아니라 <strong>Inertia + React + TypeScript + Tailwind + Vite Plus</strong> 프론트엔드 SSR 스캐폴딩까지 <code>go run . migrate</code> 몇 줄로 즉시 뜬다.</li>
              <li><strong>격리형 DB 테스트 러너 &amp; 에이전트 스킬:</strong> <code>go test ./...</code>를 실행하면 테스트별로 <code>laravel_test_1</code>, <code>laravel_test_2</code> 복제 DB를 자동 생성·마이그레이션해 병렬 테스트를 돌린다. 신규 프로젝트마다 코딩 에이전트에게 라라벨 Go 관용구를 가르치는 스킬 파일도 기본 동봉된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Laravel 멀티런타임 아키텍처 (Laravel PHP vs Laravel Go vs Laravel Rust)</span>
                <span class="schematic-badge">AI-Age Guardrails · Standard net/http · Axum/Tokio 18×</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Agent Skills &amp; Conventions</div>
                  <div class="schematic-desc">
                    신규 앱에 <strong>코딩 에이전트 스킬</strong> 기본 내장<br>
                    통일된 디렉토리·라우팅·검증 규약<br>
                    AI 코드 생성 시 아키텍처 이탈 방지
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Laravel Go (Fast Loop)</div>
                  <div class="schematic-desc">
                    서드파티 없는 순수 <code>net/http</code>·고루틴<br>
                    빠른 컴파일·적은 디스크·명시적 트랜잭션<br>
                    Inertia + React + Vite Plus SSR 풀스택
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Laravel Rust (18× Max)</div>
                  <div class="schematic-desc">
                    Axum + Tokio 전 구간 논블로킹 비동기<br>
                    DB 컬럼·관계·시크릿 <strong>컴파일 타임 검증</strong><br>
                    Laravel Cloud 기준 PHP 대비 <strong>18배 속도</strong>
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 발표 페이지 실화면 — Introducing Laravel Go 기술 아키텍처 및 코드 예시</span>
              </div>
              <img src="../assets/images/demo_laravel_go.png" alt="Introducing Laravel Go Official Announcement Page" class="showcase-img">
              <p class="showcase-caption">
                ▲ Laravel 공식 블로그(laravel.com/blog/introducing-laravel-for-go). Go의 표준 net/http와 고루틴, Postgres 마이그레이션, 큐 워커, Inertia/React 스택, 그리고 AI 에이전트를 위한 내장 스킬 철학을 설명하고 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 커뮤니티 반발: Laravel Cloud 락인 vs Go 생태계의 경계심
            </h3>
            <p>
              라라벨은 단순한 오픈소스 프레임워크가 아니라 PaaS 플랫폼인 <strong>Laravel Cloud</strong>를 수익 엔진으로 둔 비즈니스다. PHP 런타임의 한계 때문에 고성능·저지연 마이크로서비스나 AI 에이전트 백엔드를 짜야 할 때 고객들이 Go나 Rust로 이탈하던 흐름을, "라라벨 규약 그대로 Go/Rust를 쓰되 배포는 Laravel Cloud에 하라"는 전략으로 정면 흡수하려는 포석이다.
            </p>
            <ul>
              <li><strong>Go/Rust 개발자 진영의 냉소와 <code>laravel-cobol</code> 패러디:</strong> 해커뉴스에서는 <em>"프레임워크는 언어의 고유한 관용구에서 자라나는 것인데, LLM이 코드를 대신 짜 준다고 해서 한 팀이 Go와 Rust 버전을 동시에 유지보수할 수 있겠느냐"</em>는 회의론이 팽팽하다. 심지어 <code>pihedy/laravel-cobol</code>이 하루 만에 ★123을 받으며 '무차별 다언어 포팅'에 대한 풍자적 경고음을 울렸다.</li>
              <li><strong>실용적 파급력:</strong> 그럼에도 기존 Go 웹 생태계에 부족했던 '인증·큐·메일·마이그레이션·프론트엔드 통합 표준'이 MIT 오픈소스로 풀린 만큼, AI 코딩 에이전트용 백엔드 스타터 킷으로서의 파급력은 결코 가볍지 않다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 인간이 읽기 좋은 언어에서 컴파일러가 지켜주는 언어로
            </h3>
            <p>
              "코드는 이제 싸구려가 됐고, 중요한 건 컴파일러가 잡아주는 불변 조건이다."
            </p>
            <p>
              PHP 왕좌에 앉아 있던 라라벨이 스스로 Go와 Rust를 들고 성문을 나선 오늘의 사건은, AI 코딩 시대의 웹 프레임워크가 더 이상 '인간 손가락의 타이핑 수'를 줄여주는 도구가 아니라 <strong>'에이전트가 뱉어낸 수만 줄의 코드를 안전하게 가둬두는 타입 감옥이자 조립 라인'</strong>으로 재정의되고 있음을 보여준다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Laravel+Go+Laravel+Rust+Taylor+Otwell" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://laravel.com/blog/introducing-laravel-for-go" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 Laravel Go 발표
              </a>
              <a href="https://github.com/laravel/go" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
