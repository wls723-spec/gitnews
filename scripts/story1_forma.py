# -*- coding: utf-8 -*-
# Story 1: wrong-nebula/forma (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] wrong-nebula/forma : COVER STORY                  -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_forma.jpg" alt="wrong-nebula/forma 1.2 MB Pure-Rust Headless 3D B-rep Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 4.6시간 만에 ★448(96★/h) · 953 MB 블렌더를 1.2 MB로 압축 · AI 에이전트 패스율 100%</span>
              <span class="platform-tag">GitHub New &amp; Rust CAD</span>
              <span class="platform-tag">wrong-nebula / forma</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"953 MB 거대 블렌더를 1.2 MB 순수 Rust 단일 바이너리로 갈아치우다" — AI 에이전트 전용 3D B-rep 엔진 <code>Forma</code></span>
            </h2>

            <div class="article-subheadline">
              콜드 스타트와 <code>bpy</code> 스크립팅 오류에 시달리던 AI 3D 모델링 에이전트를 위해 순수 Rust로 바닥부터 재구축한 헤드리스 B-rep 커널·제로 GPU 스튜디오 렌더러·789토큰 MCP 서버 — 콜드 스타트 89배 가속·메모리 103배 절감·에이전트 토큰 3.49배 절약 (MIT)
            </div>
            <p class="article-snippet">
              그동안 AI 코딩 에이전트에게 3D 부품이나 건축 모델을 짜게 하면 953 MB짜리 헤드리스 블렌더(<code>bpy</code>)를 띄우는 데만 1.3초 이상이 걸리고, 정점 인덱스(<code>v[42]</code>)가 한 번만 어긋나도 비다양체(Non-manifold) 메쉬가 폭발하곤 했습니다. 공개 4.6시간 만에 <strong>448스타(시간당 96★)</strong>를 돌파한 <strong><code>wrong-nebula/forma</code></strong>는 선언형 파이프 언어(<code>Forma-Pipe</code>)와 순수 Rust B-rep 커널, 그리고 789토큰 초경량 MCP 서버로 에이전트 3D 제작의 판을 단숨에 뒤집었습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 1.3초의 콜드 스타트와 깨진 <code>bpy</code> 정점 인덱스가 낳은 반란
            </h3>
            <p>
              터미널에서 LLM 에이전트가 산업용 플랜지(Flange) 부품 하나를 깎아 <code>.glb</code> 파일로 내보내는 순간, 기존 데스크톱 기반 헤드리스 워크플로우는 거대한 중장비처럼 삐걱거린다. 블렌더 5.3 <code>bpy</code> 바이너리 <strong>953 MB</strong>를 끌어올리고 파이썬 런타임과 223 MB의 메모리를 점유한 뒤, 정점 번호 하나가 엇나가면 <code>bmesh</code> 연산이 조용히 구멍 뚫린 메쉬를 토해낸다.
            </p>
            <p>
              오늘 새벽 깃허브에 등장해 4.6시간 만에 448개의 스타를 쓸어 담은 <strong><code>wrong-nebula/forma</code></strong>는 이 무거운 레거시 3D 스택을 정면에서 두 동강 냈다. 단 <strong>1.2 MB</strong>짜리 순수 Rust 바이너리가 플랜지 모델을 평가하고 GLB로 추출하는 데 걸린 시간은 <strong>16.9 ms</strong>(배치 플랜지 기준 <strong>5.4 ms</strong>). 블렌더(1,306.8 ms)보다 <strong>77배~89배</strong> 빠르고, 메모리(Peak RSS)는 <strong>2.16 MB</strong>로 <strong>103배</strong> 적게 쓰며, 12개 프론티어 모델(10개 연구소)의 3D 태스크 통과율을 79.1%에서 <strong>95.5%~100%</strong>까지 끌어올렸다.
            </p>

            <div class="editorial-quote">
              <p>
                "에이전트는 정점 번호를 기억하는 데 컨텍스트를 낭비해서는 안 된다. <code>box(4, 2, 0.4) | cut(cyl(0.5, 1))</code> 같은 <strong>의미론적 파이프 선언과 보장된 다양체(Watertight) 커널</strong>, 그리고 <strong>800토큰 미만의 MCP 스키마</strong>만 주어지면 AI의 3D 성공률은 곧장 100%에 수렴한다."
              </p>
              <small>— wrong-nebula/forma 공식 벤치마크 보고서 (2026.12 · 4.6h 만에 ★448 · MIT)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 3D CAD·에셋 생성은 '에이전트 네이티브 런타임'으로 재작성되는가
            </h3>
            <p>
              인간 아티스트가 마우스와 뷰포트로 조작하던 GUI 도구들은 애초에 텍스트·도구 호출 기반의 AI 에이전트를 위해 설계되지 않았다. 에이전트가 블렌더 파이썬 스크립트를 작성하면 모서리 번호가 바뀔 때마다 전체 스크립트를 다시 뜯어고쳐야 하고, 12개 모델 평균 <strong>294,661개</strong>의 완료 토큰을 허비하면서도 20% 이상 실패했다.
            </p>
            <p>
              <code>Forma</code>는 에이전트가 필요로 하는 <strong>빠른 시행착오 루프(Eval → Inspect → Rollback)</strong> 자체를 컴파일러 설계로 풀었다. 완료 토큰 소모량은 <strong>84,551개(평균 3.49배, 최대 15.5배 절감)</strong>로 떨어졌고, <code>npx -y forma-3d</code> 한 줄로 크로스플랫폼 WASM까지 즉시 구동된다. 이는 텍스트와 코드에 이어 <strong>물리적 3D 기하학·CAD 영역마저 '에이전트 우선(Agent-First) 순수 Rust 엔진'으로 교체되는 신호탄</strong>이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>Forma-Pipe</code> × BVH-국소화 B-rep × 제로 GPU 스튜디오 렌더러
            </h3>
            <p>
              <code>wrong-nebula/forma</code>는 단순한 메쉬 래퍼가 아니라 기하 커널부터 PNG 압축기까지 외부 GPU·네이티브 C++ 의존성 없이 순수 Rust로 직조한 풀스택 엔진이다:
            </p>
            <ul>
              <li><strong>의미론적 선택자를 갖춘 <code>Forma-Pipe</code> &amp; GBNF 문법:</strong> 취약한 정수 인덱스 대신 <code>vertical</code>, <code>top_rim</code>, <code>outer_rim</code> 같은 의미론적 엣지·면 선택자와 <code>| on(base)</code>·<code>| align(...)</code> 공간 제약을 파이프로 연결한다. 또한 <code>forma spec --gbnf</code>로 제약 디코딩(Constrained Decoding) 문법을 내보내 문법 오류를 원천 차단한다.</li>
              <li><strong>배정도(Double-Precision) 다면체 B-rep &amp; 트랜잭션 스냅샷:</strong> BVH-국소화 묄러(Möller) 가드 불리언과 다중 홀 패턴 자동 배치 CSG, 오일러 종수(<code>g</code>) 기반 무결성 진단을 내장해 항상 방수(Watertight) 메쉬를 유지한다. <code>tx</code> MCP 도구를 통해 실패한 연산을 1ms 내에 롤백할 수도 있다.</li>
              <li><strong>제로 GPU 4-뷰 스튜디오 렌더러 &amp; 789토큰 MCP:</strong> 헤드리스 컨테이너에 GPU 드라이버가 없어도 SSAO-lite와 깊이 실루엣, 순수 Rust Deflate 압축으로 4면도(<code>Front/Right/Top/Iso</code>) PNG(20~75 KB)를 <strong>약 4 ms</strong> 만에 뽑아 에이전트 비전 모델이 스스로 형태를 검수하게 만든다. 4개 MCP 도구(<code>eval</code>·<code>inspect</code>·<code>tx</code>·<code>export</code>) 전체 스키마 예산은 단 <strong>789 <code>o200k</code> 토큰</strong>이다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">wrong-nebula/forma AI 에이전트 전용 3D B-rep 파이프라인</span>
                <span class="schematic-badge">1.2 MB Binary · 16.9 ms GLB · 789 MCP Tokens</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Declarative Forma-Pipe</div>
                  <div class="schematic-desc">
                    4개 MCP 도구(<code>eval/inspect/tx/export</code>)<br>
                    <code>vertical</code>·<code>top_rim</code> 의미론적 선택자<br>
                    GBNF 제약 디코딩으로 <strong>토큰 3.49× 절감</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Pure-Rust B-rep Kernel</div>
                  <div class="schematic-desc">
                    배정도 BVH·Möller CSG 배치 불리언<br>
                    Bevel·Shell·Loft·Thread·QEM Decimate<br>
                    Peak RSS <strong>2.16 MB</strong>(Blender 대비 103× 절감)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Zero-GPU Inspect &amp; CAD</div>
                  <div class="schematic-desc">
                    4 ms 내 4-뷰 SSAO 스튜디오 PNG 자가검수<br>
                    1200×900 SVG 설계 도면(<code>forma draw</code>)<br>
                    <code>.glb</code>·ISO <code>.step</code>·<code>.3mf</code>·<code>.stl</code> 즉시 출력
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — wrong-nebula/forma 공식 저장소 및 헤드리스 블렌더 5.3 비교 벤치마크</span>
              </div>
              <img src="../assets/images/demo_forma.png" alt="wrong-nebula/forma GitHub Repository and Blender Benchmark" class="showcase-img">
              <p class="showcase-caption">
                ▲ wrong-nebula/forma 저장소 실화면. 953 MB 헤드리스 블렌더(bpy) 대비 1.2 MB 바이너리로 콜드 스타트 77~89배 가속(16.9 ms), 피크 메모리 103배 절감(2.16 MB), 12개 프론티어 모델 통과율 95.5%~100%를 입증했다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: GPL·GUI 거인의 틈새를 찌른 MIT 경량 커널
            </h3>
            <p>
              블렌더 재단의 <code>bpy</code> 생태계는 GNU GPL 라이선스와 거대한 C/C++ 렌더 파이프라인 위에 서 있으며, 상용 SaaS CAD 커널(Parasolid, ACIS)은 1년 라이선스 비용만 수천만~수억 원대에 달한다.
            </p>
            <ul>
              <li><strong>MIT 라이선스와 5 MB 미만 서버less 3D 워커:</strong> <code>Forma</code>는 완전한 <strong>MIT 오픈소스</strong>이면서도 ISO 10303-21 <code>.step</code> 및 PBR <code>.glb</code>·<code>.3mf</code> 출력을 내장했다. 별도 크레이트인 <code>forma-server</code>는 스크래치 Docker 이미지가 <strong>5 MB 미만</strong>에 불과해 클라우드 에이전트 샌드박스마다 부담 없이 꽂아 넣을 수 있다.</li>
              <li><strong>한계와 공존 구도:</strong> 물론 <code>Forma</code>는 영화급 Cycles 레이트레이싱이나 복잡한 스컬핑·리깅을 대체하지는 않는다. 정밀한 파라미터화 기계 부품·건축 프로토타입과 에이전트의 자동 검증 영역에서 기존 953 MB 데스크톱 툴의 불필요한 오버헤드를 완벽히 도려낸 것이 핵심이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 인간용 GUI가 아니라 에이전트용 컴파일러로 다시 태어나는 소프트웨어
            </h3>
            <p>
              어제까지의 소프트웨어 산업은 "인간이 쓰던 앱 위에 AI를 얹는" 방식에 매달렸지만, 953 MB짜리 인간용 3D 스튜디오를 1.2 MB Rust 파이프로 치환한 <code>Forma</code>는 전혀 다른 질문을 던진다.
            </p>
            <p>
              AI가 직접 도구를 집어 드는 시대, 살아남는 인프라는 가장 화려한 버튼을 가진 앱이 아니라 <strong>가장 적은 토큰과 16밀리초의 지연시간으로 수학적 무결성을 보증하는 순수 커널</strong>일지 모른다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=forma+rust+headless+blender+3d+mcp+ai+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/wrong-nebula/forma" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
