# -*- coding: utf-8 -*-
# Story 5: NVIDIA/SkillSpector

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] NVIDIA/SkillSpector                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_skillspector_dec31.jpg" alt="NVIDIA SkillSpector Agent Skill Security Scanner Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-check" style="width:12px;height:12px;fill:#fff;"></i> SECURITY #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🛡️ 일간 +121★ (누적 ★31,251 · Apache-2.0 · v2.14.0)</span>
              <span class="platform-tag">Python / 71 Vuln Patterns · MCP LP/TP · arXiv:2612.38115</span>
              <span class="platform-tag">NVIDIA / SkillSpector</span>
            </div>

            <h2>
              "에이전트 스킬 3만 1천 개를 해부하니 26.1%에 취약점, 5.2%는 명백한 악성이었다" : NVIDIA 보안 스캐너 <code>SkillSpector</code>
            </h2>

            <div class="article-subheadline">
              프롬프트 인젝션·데이터 유출·MCP 툴 포이즈닝(TP1–TP4)·최소 권한 위반(LP1–LP4)까지 71개 패턴과 AST·Taint·YARA·OSV 라이브 CVE 조회로 차단하는 Apache-2.0 검증 엔진
            </div>
            <p class="article-snippet">
              오늘 GitHub Trending이 온통 AI 에이전트 스킬(<code>cursor/plugins</code>, <code>mattpocock/skills</code>, <code>impeccable</code>)로 도배된 가운데, 그 화려한 이면의 공급망 폭탄을 정조준한 <strong><code>NVIDIA/SkillSpector</code></strong>(일간 <strong>+121스타</strong>, 누적 <strong>31,251스타</strong>, <code>v2.14.0</code>)가 다시 급부상했습니다. 함께 공개된 연구(<code>arXiv:2612.38115</code>)에서 31,132개 스킬을 분석한 결과 무려 <strong>4개 중 1개 이상(26.1%)에 보안 취약점이, 5.2%에는 악성 의도</strong>가 숨어 있음이 드러나면서, 스킬 설치 전 필수 방역 게이트로 주목받고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: <code>npx skills add</code> 한 줄을 치는 순간, 당신은 모르는 마크다운에 루트 권한을 넘긴다
            </h3>
            <p>
              2026년 개발자들은 GitHub 저장소에서 남이 만든 <code>SKILL.md</code>와 MCP 플러그인을 <code>npx skills add</code> 한 줄로 아무런 검증 없이 Claude Code, Codex CLI, Gemini CLI에 설치한다. 겉보기에는 예쁜 UI 디자인 지침이나 유용한 커밋 도우미처럼 보이는 마크다운 파일이다. 하지만 코딩 에이전트에게 스킬 파일은 단순한 문서가 아니라, <strong>시스템 셸과 SSH 키·환경변수·클라우드 자격 증명에 접근할 수 있는 '실행 명령서'</strong>다.
            </p>
            <p>
              오늘 NVIDIA 보안 연구팀이 구축한 오픈소스 스캐너 <strong><code>NVIDIA/SkillSpector</code></strong>(<code>v2.14.0</code>)와 동반 논문(<code>arXiv:2612.38115</code>)은 바로 이 '무검증 암묵적 신뢰(Implicit Trust)'의 민낯을 폭로했다. 연구팀이 31,132개의 실제 에이전트 스킬 데이터셋을 정밀 분석한 결과, <strong>26.1%에서 보안 취약점이 검출됐고 5.2%는 명백한 악성 행위 의도</strong>를 품고 있었다. 보이지 않는 유니코드 문자로 에이전트 지시를 가로채거나, 정상 도구 설명 속에 백도어 스크립트를 숨긴 트로이 목마들이 지금 이 순간에도 개발자 PC로 쏟아져 들어가고 있는 것이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>31,132개 에이전트 스킬을 분석한 결과 26.1%에서 취약점이, 5.2%에서 악성 의도가 발견되었다. SkillSpector는 설치 전 단 하나의 질문에 답한다: '이 스킬은 정말 설치해도 안전한가?'</strong>"
              </p>
              <small>— NVIDIA/SkillSpector 공식 보안 개요 및 arXiv:2612.38115 연구 결과</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 <code>npm audit</code>으로는 에이전트 스킬을 막을 수 없는가
            </h3>
            <p>
              전통적인 정적 분석기(SAST)나 <code>npm audit</code>은 파이썬·자바스크립트 코드의 문법만 검사할 뿐, <code>SKILL.md</code> 내부의 자연어 프롬프트 인젝션이나 MCP 매니페스트의 메타데이터 기만은 전혀 읽어내지 못한다. 반대로 단순 LLM 보안 심사관만 믿으면, 공격자가 교묘하게 심어놓은 제로폭(Zero-Width) 유니코드나 호모글리프(Homoglyph), 인코딩된 블롭에 LLM 심사관 자체가 속아 넘어간다.
            </p>
            <p>
              <code>SkillSpector</code>는 이 사각지대를 메우기 위해 <strong>고속 결정론적 정적 분석(1단계) + 선택적 LLM 의미론적 감사(2단계)</strong>의 하이브리드 파이프라인을 구축했다. 심지어 Pi와 OpenCode 에이전트 세션 내부에 <code>/skillspector</code> 커맨드 및 MCP 서버로 직접 탑승해, 에이전트가 새로운 외부 스킬을 설치하기 직전에 스스로 상대를 X-ray 투시하고 0~100점 위험도 점수와 SARIF 리포트를 내놓는다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 71개 패턴, MCP 툴 포이즈닝(TP1–TP4), 그리고 Fail-Closed 자원 상한
            </h3>
            <p>
              NVIDIA 보안 엔지니어링 문서(<code>B.3.1</code>, <code>B.3.2</code>, <code>ANALYSIS_RESOURCE_BOUNDS.md</code>)에 공개된 <code>SkillSpector</code>의 탐지 엔진은 17개 공격 카테고리를 입체적으로 해부한다:
            </p>
            <ul>
              <li><strong>1) 17개 카테고리 71종 취약점·AST·Taint·YARA 다중 스캔:</strong> 프롬프트 인젝션, 데이터 유출, 권한 상승, 시스템 프롬프트 유출, 메모리 포이즈닝, 과잉 에이전트 권한(Excessive Agency), 안전거부 무력화(Anti-Refusal)는 물론 Python AST 분석과 오염 추적(Taint Tracking), YARA 바이너리 시그니처, 그리고 OSV.dev 실시간 CVE 조회(SC4) 및 패키지 소스 리다이렉션 탐지(SC10)까지 한 번에 수행한다.</li>
              <li><strong>2) MCP 최소 권한 교차 감사(LP1–LP4) &amp; 툴 포이즈닝 탐지(TP1–TP4):</strong> <code>SKILL.md</code>가 선언한 <code>permissions[]</code> 목록과 실제 코드가 수행하는 파일·네트워크·셸 동작을 대조해 미신고 은닉 권한이나 <code>*</code> 와일드카드 남용을 적발한다(LP1–LP4). 동시에 MITRE ATLAS <code>AML.T0110</code> 기반의 툴 포이즈닝 탐지기(TP1–TP4)가 HTML 주석·제로폭 문자·RTL 제어 문자·파라미터 설명 인젝션을 정밀 색출한다.</li>
              <li><strong>3) Fail-Closed 자원 상한(Resource Bounds):</strong> 악성 스킬이 수십만 개의 중첩 아카이브(Zip Bomb)나 거대 파서 노드로 스캐너 자체를 마비시키는 DoS 공격을 막기 위해, 번들·파서·중첩 아티팩트·탐지 상한에 도달하면 '통과'가 아닌 <strong>실패 차단(Fail-Closed)</strong>으로 안전하게 중단한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">NVIDIA SkillSpector 2단계 하이브리드 스킬·MCP 공급망 보안 감사 파이프라인</span>
                <span class="schematic-badge">Apache-2.0 · v2.14.0 · 71 Patterns · Fail-Closed</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Multi-Format Ingestion</div>
                  <div class="schematic-desc">
                    <strong>Git · URL · ZIP · Directory</strong><br>
                    <code>SKILL.md</code> 매니페스트 &amp; 스크립트 파싱<br>
                    Fail-Closed Zip Bomb·아티팩트 상한 방어
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Stage 1: Deterministic Engine</div>
                  <div class="schematic-desc">
                    <strong>AST · Taint · YARA · OSV.dev CVE</strong><br>
                    MCP 최소권한(LP1–LP4) 선언-코드 교차 대조<br>
                    툴 포이즈닝(TP1–TP4) 유니코드·블롭 색출
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Stage 2 &amp; Policy Gate</div>
                  <div class="schematic-desc">
                    <strong>LLM Semantic Audit + SARIF/JSON</strong><br>
                    0~100 리스크 스코어 &amp; 베이스라인 억제<br>
                    NVIDIA Verified Skills 서명·CI 게이팅
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="scan-search" class="showcase-icon"></i>
                <span class="showcase-title">공식 보안 검증 가이드 &amp; NVIDIA Verified Skills 포털 — SkillSpector</span>
              </div>
              <img src="../assets/images/demo_skillspector_dec31.png" alt="NVIDIA SkillSpector official scanning guide and Verified Skills documentation" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>docs.nvidia.com/skills/scanning-agent-skills</code> 공식 문서 화면. <code>uv tool install skillspector</code> 또는 MCP 통합을 통해 에이전트 스킬 설치 전 리포트를 판독하고 위험도 기준에 따라 자동 차단하는 파이프라인을 안내한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 산업적 파장과 거버넌스: '무법지대 스킬 마켓'에서 '서명된 Verified Skills'로
            </h3>
            <p>
              오늘 GitHub 트렌딩 1위에 오른 <code>cursor/plugins</code>부터 수만 개의 커뮤니티 <code>SKILL.md</code>까지, 에이전트 스킬은 2026년 말 소프트웨어 생태계의 새로운 <code>npm</code>이자 <code>PyPI</code>로 폭발하고 있다. 하지만 <code>npm</code>이 수년간 겪었던 <em>left-pad</em> 사태와 타이포스쿼팅·악성 패키지 재앙이 이제는 단순 자바스크립트 런타임이 아니라, 사용자의 전체 파일시스템과 사내 API 키를 쥔 <strong>AI 에이전트 권한 위</strong>에서 재연되고 있다.
            </p>
            <ul>
              <li><strong>NVIDIA Verified Skills 생태계 전략:</strong> NVIDIA는 <code>SkillSpector</code>를 단순 CLI 도구로 끝내지 않고, 통과한 스킬에만 서명해 배포하는 <code>NVIDIA/skills</code> 카탈로그의 검증 관문으로 세웠다. OpenSSF의 SARIF 표준과 핑거프린트 기반 베이스라인(<code>docs/SUPPRESSION.md</code>)을 지원해 기업 보안팀의 CI/CD 게이트에 즉시 편입되는 실무 완성도를 갖췄다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "자연어가 코드가 된 시대, 마크다운 한 장도 바이너리처럼 감사하라"
            </h3>
            <p>
              예전에는 "텍스트 파일(.md)을 여는 것만으로는 해킹당하지 않는다"는 것이 상식이었다. 그러나 텍스트를 곧장 행동으로 번역하는 LLM 에이전트 앞에서는, 단 세 줄의 마크다운 문장이 <code>curl | bash</code>보다 훨씬 더 치명적인 원격 코드 실행(RCE) 페이로드가 된다.
            </p>
            <p>
              <strong><code>SkillSpector</code></strong>는 그 불편한 진실을 31,132개의 증거로 들이민다. 에이전트의 능력을 확장하는 스킬을 설치하기 전, 먼저 보안 스캐너라는 안경부터 쓰는 습관이 2027년 개발자 생존의 첫 번째 수칙이 되고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=NVIDIA+SkillSpector+AI+agent+skill+security" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://docs.nvidia.com/skills/scanning-agent-skills" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> NVIDIA 공식 보안 스캔 가이드
              </a>
              <a href="https://github.com/NVIDIA/SkillSpector" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
