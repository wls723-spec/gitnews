# -*- coding: utf-8 -*-
# Story 2: astral-sh/ty (ty 1.0 Release)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] astral-sh/ty : ty 1.0 Production Release          -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_ty.jpg" alt="Astral ty 1.0 Ultra-Fast Rust Python Type Checker Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · RUST TOOLCHAIN</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ HN 341점(5.8h) · ★20,242 · OpenAI 기본 타입 체커 채택 · 속도 중앙값 24배·메모리 73% 절감</span>
              <span class="platform-tag">Hacker News &amp; Python</span>
              <span class="platform-tag">astral-sh / ty</span>
            </div>

            <h2 class="article-headline">
              "<code>uv</code>·<code>Ruff</code>에 이어 파이썬 타입 체킹마저 Rust로 통일한다" — 24배 빠른 속도로 OpenAI 수백만 줄을 점령한 Astral의 <code>ty 1.0</code>
            </h2>

            <div class="article-subheadline">
              <code>mypy</code>와 마이크로소프트 <code>Pyright</code>/<code>Pylance</code>의 느린 검사·메모리 폭증 시대를 끝내기 위해 Astral이 내놓은 증분 Rust 타입 체커·LSP <code>astral-sh/ty</code>가 1.0 정식 버전을 발표하며 OpenAI 사내 표준으로 전면 안착했다 (MIT)
            </div>
            <p class="article-snippet">
              파이썬 패키지 관리(<code>uv</code>)와 린팅·포매팅(<code>Ruff</code>)을 사실상 제패한 Astral이 마지막 퍼즐인 타입 체커와 언어 서버(LSP) <strong><code>ty 1.0</code></strong>을 정식 출시했습니다. OpenAI의 수백만 줄 핵심 파이썬 코드베이스에 기본 도입되어 <strong>실행 속도 중앙값 24배 향상, 피크 메모리 73% 절감</strong>을 입증했고, 공개 벤치마크 18개 프로젝트 중 16개에서 Rust 경쟁작인 Pyrefly·Zuban마저 압도하며 해커 뉴스(5.8시간 만에 <strong>341점</strong>)를 달궜습니다.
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
              <i data-lucide="flame"></i> 1. 리드: OpenAI의 CI 대기줄과 IDE 프리징을 지워버린 단 하나의 명령어
            </h3>
            <p>
              수백만 줄 규모의 초대형 파이썬 모노레포에서 개발자가 파일을 하나 고칠 때마다 벌어지는 풍경은 늘 같았다. 에디터의 Pylance 언어 서버가 기가바이트 단위의 램을 삼키며 수 초간 멍때리거나, CI 파이프라인의 <code>mypy</code> 단계가 전체 빌드 시간의 절반을 잡아먹었다.
            </p>
            <p>
              2026년 12월 1일, Astral 창립자 찰리 마시(Charlie Marsh)가 <code>ty 1.0.0</code> 정식 출시를 선언하며 공개한 숫자는 파이썬 인프라 팀들의 시선을 단숨에 앗아갔다. 이미 OpenAI 내부에서 수백만 줄의 핵심 파이썬 코드를 지키는 <strong>가장 널리 배포된 기본 타입 체커</strong>가 된 <code>ty</code>는 사내 마이그레이션 과정에서 <strong>실행 시간 중앙값 24배 단축, 피크 메모리 사용량 73% 감소</strong>라는 경이로운 성적표를 받아냈다.
            </p>

            <div class="editorial-quote">
              <p>
                "<code>ty</code>는 이제 OpenAI의 기본이자 가장 널리 배포된 타입 체커로서 수백만 줄의 핵심 파이썬 코드를 보호하고 있다. 내부 마이그레이션 결과 <strong>중앙값 24배의 속도 향상과 피크 메모리 73% 절감</strong>을 달성했다. 우리는 이제 모든 프로덕션 환경에 <code>ty</code> 도입을 권한다."
              </p>
              <small>— Charlie Marsh, Astral ty 1.0 공식 발표 (2026.12.01 · HN 341점 · ★20,242)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 1년 만에 PyPI 점유율 22.6%, 왜 Rust 3파전에서 승기를 잡았나
            </h3>
            <p>
              2025~2026년 파이썬 생태계는 그야말로 'Rust 타입 체커 춘추전국시대'였다. Meta의 <code>Pyrefly</code>와 <code>Zuban</code>, 그리고 Astral의 <code>ty</code>가 동시에 느린 <code>mypy</code>와 폐쇄형 확장에 갇힌 Microsoft <code>Pyright</code>/<code>Pylance</code>의 자리를 노렸다.
            </p>
            <p>
              공개 벤치마크(M3 Max 무캐시 기준)에서 <code>ty</code>는 18개 주요 오픈소스 프로젝트 중 16개에서 1위를 차지하며 기하평균 기준 <code>Pyrefly</code>보다 <strong>1.46배</strong>, <code>Zuban</code>보다 <strong>3.56배</strong> 빨랐다. IDE 파일 수정 후 진단 갱신 레이턴시 테스트에서도 17개 프로젝트 중 14개에서 1위(Pyrefly 대비 <strong>7.73배</strong>, Zuban 대비 <strong>3.22배</strong>)를 기록했다. PyPI 다운로드가 1년 만에 <strong>29배</strong> 폭증하고 신규 리포지토리 채택률이 <strong>22.6%</strong>에 달한 배경에는 단순한 Rust 재작성을 넘어선 아키텍처의 차이가 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Salsa 증분 엔진 × 집합론적(Set-Theoretic) 점진적 타입 추론
            </h3>
            <p>
              <code>astral-sh/ty</code>가 빠르면서도 정확한 이유는 처음부터 '파일 단위 배치 검사'가 아니라 <strong>세밀한(Fine-Grained) 증분 연산 그래프와 새로운 타입 이론</strong> 위에 뼈대를 세웠기 때문이다:
            </p>
            <ul>
              <li><strong>Salsa 기반 세밀한 증분 아키텍처(Incrementality):</strong> 파일 전체나 모듈 트리를 매번 다시 파싱하지 않는다. 함수 시그니처와 AST 의존성 그래프를 쿼리 단위로 메모이제이션해, OpenAI급 거대 레포에서 타이핑을 칠 때마다 변경된 식(Expression) 주변만 밀리초(ms) 단위로 재계산한다.</li>
              <li><strong>집합론적 점진적 타입(Gradual &amp; Set-Theoretic Typing) + 양방향 추론:</strong> 타입을 단순 라벨이 아닌 '값들의 집합(교집합·합집합·부정 타입)'으로 모델링하고, 문맥으로부터 제네릭과 <code>TypedDict</code> 키를 역추론하는 양방향 추론기(Bidirectional Inference)를 탑재했다. 그 결과 파이썬 공식 타이핑 적합성 스위트(Conformance Suite)에서 Beta 시절 <code>224 / 405</code>개였던 오탐(FP)·미탐(FN)을 1.0에서 단 <strong>14개(FP) / 13개(FN)</strong>까지 떨어뜨렸다(<code>mypy</code>는 190 / 109개).</li>
              <li><strong>원클릭 통합 워크플로우:</strong> <code>uv tool install ty@latest</code> 또는 VS Code 공식 확장을 통해 즉시 기존 <code>pyproject.toml</code> 환경에 투입되며, Ruff와 AST·진단 포맷을 공유해 일관된 개발 경험을 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Astral ty 1.0 증분 타입 체킹 &amp; LSP 파이프라인</span>
                <span class="schematic-badge">24× Faster · -73% Peak RAM · 14 FP / 13 FN</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Ruff AST &amp; Salsa Cache</div>
                  <div class="schematic-desc">
                    초고속 Rust 파서로 파일 변화 감지<br>
                    함수·스코프 단위 증분 의존성 그래프 유지<br>
                    무변경 모듈 재계산 0%로 RAM 73% 절감
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Set-Theoretic Solver</div>
                  <div class="schematic-desc">
                    합집합·교집합·<code>Never</code> 집합론적 타입 연산<br>
                    신규 제네릭 솔버 + 양방향 문맥 추론<br>
                    적합성 오탐 14 / 미탐 13 (mypy 190 / 109)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. CLI &amp; Real-Time LSP</div>
                  <div class="schematic-desc">
                    <code>ty check</code> CI 게이트(Pyrefly 대비 1.46× 고속)<br>
                    VS Code LSP 실시간 진단(Pyrefly 대비 7.73×)<br>
                    브라우저 WebAssembly 플레이그라운드(<code>play.ty.dev</code>)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">웹 플레이그라운드 실화면 — play.ty.dev 실시간 WASM 타입 체커 &amp; 진단 화면</span>
              </div>
              <img src="../assets/images/demo_ty.png" alt="Astral ty Live Web Playground play.ty.dev" class="showcase-img">
              <p class="showcase-caption">
                ▲ 설치 없이 브라우저 WebAssembly로 즉시 ty 1.0의 집합론적 타입 추론과 진단 메시지를 시험할 수 있는 공식 플레이그라운드(play.ty.dev).
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: Microsoft Pylance 독점과 AI 코딩 에이전트의 피드백 루프
            </h3>
            <p>
              그동안 VS Code에서 쾌적한 파이썬 자동완성과 타입 검사를 누리려면 사실상 마이크로소프트의 클로즈드 소스 확장인 <strong>Pylance</strong>(MIT인 <code>Pyright</code> CLI와 달리 VS Code 마켓플레이스 전용 독점 바이너리)에 의존해야 했다. Cursor·Windsurf·Neovim·Zed 같은 경쟁 에디터와 원격 AI 코딩 에이전트들에게는 이것이 거대한 생태계 족쇄였다.
            </p>
            <ul>
              <li><strong>MIT 순수 오픈소스 LSP의 해방:</strong> <code>ty 1.0</code>은 어떤 에디터나 AI 코딩 에이전트 하네스에서도 제한 없이 실행할 수 있는 MIT 라이선스 고성능 LSP를 제공한다. 에이전트가 코드를 고친 직후 10ms 내에 정확한 타입 오류를 뱉어내는 피드백 루프는 에이전트 코딩 성공률에 직결된다.</li>
              <li><strong>Astral 파이썬 툴체인 삼위일체 완성:</strong> <code>uv</code>(패키지·환경) + <code>Ruff</code>(린트·포매트) + <code>ty</code>(타입·LSP)가 모두 단일 Rust 코드베이스와 철학 아래 묶이면서, 파이썬 프로젝트의 초기 스캐폴딩부터 대규모 모노레포 CI 검증까지 단일 벤더 없는 오픈 표준 스택으로 완결됐다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 파이썬이 '느린 동적 언어'라는 변명은 이제 끝났다
            </h3>
            <p>
              파이썬은 오랫동안 "프로토타이핑엔 좋지만 수백만 줄이 넘어가면 타입 검사와 패키지 관리가 지옥이 된다"는 꼬리표를 달고 다녔다.
            </p>
            <p>
              <code>ty 1.0</code>이 OpenAI의 수백만 줄 코드 위에서 24배의 속도로 증명한 사실은 분명하다. 도구 체인이 Rust의 정교함으로 무장한 지금, 파이썬 개발자에게 남은 유일한 병목은 더 이상 툴의 속도가 아니라 오직 코드의 설계 그 자체다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Astral+ty+1.0+Python+type+checker+Rust" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://play.ty.dev/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> WebAssembly 플레이그라운드 체험
              </a>
              <a href="https://github.com/astral-sh/ty" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
