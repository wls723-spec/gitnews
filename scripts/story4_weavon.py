# -*- coding: utf-8 -*-
# Story 4: weavon/weavon (Clean-room Rust drop-in replacement for Pandoc 3.13)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] weavon/weavon                                     -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_weavon.jpg" alt="Weavon 9.26MB Rust Pandoc Replacement Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="file-text" style="width:12px;height:12px;fill:#fff;"></i> STORY #4 · RUST &amp; DOCS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 Show HN 188점 · ★213 · 9.26MB 바이너리로 Pandoc 3.13 대비 15.3~49.7배 가속 · 테스트 99.93% 일치</span>
              <span class="platform-tag">Show HN &amp; GitHub</span>
              <span class="platform-tag">weavon / weavon</span>
            </div>

            <h2 class="article-headline">
              "하스켈 런타임과 거대한 TeX를 버리고 9.26MB Rust로 Pandoc을 49.7배 추월하다" — 문서 변환의 새 표준 <code>Weavon</code>
            </h2>

            <div class="article-subheadline">
              65,937개 기준 테스트 중 65,891개(99.93%)에서 Pandoc 3.13과 바이트 단위 동일 출력을 내면서 바이너리는 21.1배 작고 메모리는 최대 19.2배 적게 쓰는 클린룸 Rust 문서 엔진 + 제로-TeX 내장 PDF 1.7 + Wasm 샌드박스 필터
            </div>
            <p class="article-snippet">
              지난 20년간 개발자와 출판계의 만능 문서 변환기는 단연 Haskell 기반의 <code>Pandoc</code>이었습니다. 하지만 약 200MB에 달하는 바이너리, PDF 생성 시 수 기가바이트짜리 LaTeX(TeX Live) 설치 부담, 대용량 입력에서의 느린 속도는 늘 고질적인 병목이었습니다. 오늘 Show HN(188점·94댓글)을 뜨겁게 달군 <strong><code>weavon/weavon</code></strong>(v0.2.0, MIT/Apache-2.0)은 이 거대한 성역에 Rust 클린룸 재구현으로 정면 도전합니다. <strong>9.26MB 단일 바이너리</strong>로 11개 주력 워크로드 모두에서 Pandoc 3.13과 <strong>바이트 단위 동일 출력(Byte-equal)</strong>을 보장하면서도 최대 <strong>49.7배</strong> 빠르고, TeX 없이 PDF 1.7을 직접 구우며, AI 에이전트를 위한 <code>weavon mcp</code>·<code>extract</code>까지 기본 탑재했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 2.3초 걸리던 1MB 마크다운 변환이 44.8ms로 끝나고 출력 바이트까지 똑같다
            </h3>
            <p>
              CI/CD 파이프라인이나 정적 사이트 빌더, 문서 자동화 컨테이너에 <code>pandoc</code>과 <code>texlive</code>를 한 번이라도 넣어본 개발자라면 그 끔찍한 이미지 크기를 기억한다. 문서 몇 개를 PDF와 HTML로 바꾸겠다고 도커 이미지가 수 기가바이트로 불어나고, 1MB짜리 마크다운 문서 하나를 파싱하는 데 CPU가 2.3초 동안 262MB RAM을 퍼먹는 풍경은 당연한 통과의례처럼 여겨졌다.
            </p>
            <p>
              오늘 Show HN에서 188점(94댓글)과 GitHub ★213을 단숨에 모은 <strong><code>weavon/weavon</code></strong>은 그 익숙한 불편을 단 <strong>9.26 MB</strong>짜리 스트립드 Rust 바이너리(Pandoc 대비 <strong>21.1배</strong> 소형) 하나로 끝장내겠다고 선언했다. Apple Silicon ARM64 기준 1MB 마크다운→HTML(하이라이팅 제외) 변환에서 Pandoc 3.13이 <code>2,227.3 ms</code>를 쓸 때 <code>Weavon 0.2.0</code>은 <strong><code>44.82 ms</code>(49.7배 가속)</strong>를 기록했다. 더 놀라운 대목은 속도만이 아니다. 유사 파서들이 "빠르지만 미묘하게 출력이 다른" 함정에 빠지던 것과 달리, Weavon은 Pandoc 3.13 기준 코퍼스 <strong>65,937개 테스트 유닛 중 65,891개(99.93%)</strong>를 정확히 일치시켰다.
            </p>

            <div class="editorial-quote">
              <p>
                "1MB 마크다운→HTML(62.61ms vs 2,300ms, 36.7배), HTML→JSON(19.53ms vs 807.3ms, 41.3배), 106KB DOCX→JSON(54.65ms vs 1,805.3ms, 33.0배). <strong>11개 핵심 벤치마크 워크로드 전부에서 Pandoc 3.13과 바이트 단위로 똑같은 결과를 쓰면서</strong>, 피크 메모리는 5.6배에서 최대 19.2배까지 깎아냈다."
              </p>
              <small>— Weavon v0.2.0 공식 벤치마크 (Apple Silicon ARM64 중앙값 · vs Pandoc 3.13 / Carta / ferrodoc)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 '호환성 99.93%'와 '제로-TeX PDF + MCP'가 결정적 한 방인가
            </h3>
            <p>
              그동안 Rust 기반 마크다운/문서 변환기는 여럿 나왔지만, 실무자들이 <code>pandoc</code> 심볼릭 링크를 바꿔치기하지 못한 이유는 단 하나—<strong>"미묘한 각주·수식(MathML)·코드 블록 클래스 차이 때문에 기존 스크립트가 깨진다"</strong>는 점이었다. Weavon은 벤치마크 페이지에서 경쟁 Rust 도구(Carta, ferrodoc)가 각주를 링크로 바꾸거나 MathML 대신 <code>&lt;span&gt;</code>을 뱉는 차이점까지 대조표로 공개하며, "실제 <code>pandoc</code> 바이너리를 대체해(<code>--as-pandoc</code>) 기존 스크립트와 파이프라인에 그대로 끼워 넣을 수 있는 <strong>드롭인 호환성</strong>"을 제1원칙으로 세웠다.
            </p>
            <p>
              동시에 2026년의 문서 도구가 갖춰야 할 현대적 무기들도 빠짐없이 챙겼다. <code>--pdf-engine=embedded</code> 옵션은 수 기가바이트짜리 TeX 설치 없이 순수 Rust 엔진만으로 텍스트·수식·SVG와 폰트 서브셋, 접근성 PDF 태그까지 포함된 <strong>PDF 1.7</strong>을 굽는다. 여기에 AI 에이전트가 문서를 구조적으로 뜯어보고(<code>weavon extract</code>) 민감정보를 마스킹하며(<code>weavon redact</code>) 도구로 연결할 수 있는 <strong><code>weavon mcp</code></strong>와 에디터 진단용 <code>weavon lsp</code>, 브라우저 내 100% 로컬 WebAssembly 플레이그라운드까지 한 방에 담았다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 클린룸 AST 파서 × <code>Wasm</code> 샌드박스 필터 × 내장 PDF 1.7 엔진
            </h3>
            <p>
              <code>Weavon</code>이 압도적인 속도와 기존 Pandoc 생태계 호환성을 동시에 잡은 비결은 4단 구조에 있다:
            </p>
            <ul>
              <li><strong>클린룸 Rust AST &amp; 네이티브 무손실 라운드트립:</strong> Markdown, CommonMark, GFM, HTML, LaTeX, DOCX, EPUB, JSON AST를 zero-copy에 가까운 메모리 레이아웃으로 파싱해 피크 RSS를 <code>9.3~29.3 MiB</code>(Pandoc의 5~12% 수준)로 억제한다. 특히 Word/PowerPoint 동일 포맷 변환 시 원본 패키지 파트를 보존해 무손실 라운드트립을 지원한다.</li>
              <li><strong>TeX 없는 내장 PDF 1.7 라이터:</strong> 외부 프로세스(<code>pdflatex</code>/<code>xelatex</code>)를 띄우는 대신 Rust 내부에서 폰트 서브셋팅, 벡터 SVG, 수식 조판을 직접 처리해 단일 컨테이너에서도 밀리초 단위로 PDF를 생성한다.</li>
              <li><strong>WebAssembly 샌드박스 필터 &amp; 다중 언어 바인딩:</strong> 기존 Pandoc의 Lua/외부 프로세스 필터 취약점을 해결하기 위해 <code>--filter FILE.wasm</code>(WASI Preview 1 및 Weavon reactor 모듈) 샌드박스를 도입했고, <code>PyO3</code>(Python)와 <code>Node-API</code>(Node.js) 네이티브 바인딩으로 서버 프로세스 내 직결도 가능하다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Weavon v0.2.0 클린룸 Rust 문서 엔진 &amp; 에이전트 파이프라인</span>
                <span class="schematic-badge">9.26MB Binary · 99.93% Pandoc Parity · 15.3~49.7× Faster</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Format Parser</div>
                  <div class="schematic-desc">
                    MD·HTML·LaTeX·DOCX·CSV/XLSX 입력<br>
                    <strong>65,891 / 65,937</strong> Pandoc 3.13 호환<br>
                    피크 메모리 <strong>5.6~19.2×</strong> 절감
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Wasm Filter &amp; Agent API</div>
                  <div class="schematic-desc">
                    <code>--filter FILE.wasm</code> WASI 샌드박싱<br>
                    <code>weavon mcp</code> · <code>lsp</code> · <code>extract</code> · <code>redact</code><br>
                    PyO3(Python) · N-API(Node) 네이티브 바인딩
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Zero-TeX Output Engine</div>
                  <div class="schematic-desc">
                    <code>--pdf-engine=embedded</code> PDF 1.7 직출력<br>
                    11개 기준 워크로드 <strong>바이트 동일 출력</strong><br>
                    브라우저 내 100% 로컬 Wasm 변환 지원
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 벤치마크 &amp; 웹 실화면 — Weavon v0.2.0 vs Pandoc 3.13 / Carta / ferrodoc 실측 대조</span>
              </div>
              <img src="../assets/images/demo_weavon.png" alt="Weavon Benchmarks vs Pandoc 3.13, Carta, and ferrodoc" class="showcase-img">
              <p class="showcase-caption">
                ▲ Weavon 공식 벤치마크 페이지(weavon.org/benchmarks.html). 11개 문서 변환 워크로드 전체에서 Pandoc 3.13과 바이트 단위로 동일한 출력을 유지하면서도 실행 시간을 15.3배~49.7배 단축하고 피크 메모리 점유율을 5~12% 수준으로 낮춘 실측 데이터를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: Haskell에서 Rust/Wasm으로 넘어가는 문서 인프라
            </h3>
            <p>
              Pandoc은 오픈소스 생태계의 위대한 유산이지만, Haskell GHC 런타임과 수 GB짜리 TeX 의존성은 서버리스·컨테이너·브라우저(Wasm)·AI 에이전트 환경으로 갈수록 무거운 족쇄가 되어 왔다.
            </p>
            <ul>
              <li><strong>실전 프로덕션 통합의 즉각적 이득:</strong> <code>sh -s -- --as-pandoc</code> 한 줄로 기존 CI 스크립트를 손대지 않고 교체할 수 있고, MIT 또는 Apache-2.0 듀얼 라이선스로 제공되어 상용 SaaS의 RAG 전처리(<code>weavon extract</code>)·문서 변환 마이크로서비스에 GPL 전염 걱정 없이 즉시 임베드할 수 있다.</li>
              <li><strong>남은 0.07%(46개 유닛)와 전문 출판의 경계:</strong> 아직 Pandoc이 지원하는 모든 희귀 포맷과 복잡한 TikZ/전문 학술 매크로 조판까지 TeX 없이 100% 대체할 수는 없다. Weavon 역시 "알려진 차이점(Known Differences)" 목록을 투명하게 명시하며, 극단적인 학술 출판은 기존 TeX 경로에 남기되 99%의 실무 마크다운·기술 문서·RAG·비즈니스 PDF 워크로드를 순수 Rust 속도로 흡수하는 현실적 전략을 취하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 도구가 20배 가벼워지면, 문서는 '파일'에서 '실시간 스트림'이 된다
            </h3>
            <p>
              2.3초 걸리던 변환이 44ms로 줄고 200MB + 수 GB짜리 의존성이 9.26MB 바이너리 하나로 압축되는 순간, 문서 변환은 백그라운드 배치 작업이 아니라 웹 페이지와 에이전트 파이프라인 안에서 즉각 반응하는 실시간 연산으로 변한다.
            </p>
            <p>
              <code>Weavon</code>은 20년 묵은 Haskell 거인의 출력 바이트를 99.93% 존중하면서도 그 심장을 Rust와 WebAssembly로 갈아 끼웠다. <strong>호환성은 100% 과거를 잇고, 속도와 아키텍처는 온전히 다음 10년을 향하는 가장 모범적인 클린룸 재작성의 교과서다.</strong>
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Weavon+Rust+Pandoc+replacement+document+converter" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://weavon.org/playground.html" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 Wasm 플레이그라운드
              </a>
              <a href="https://github.com/weavon/weavon" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
