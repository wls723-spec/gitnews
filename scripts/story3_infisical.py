# -*- coding: utf-8 -*-
# Story 3: Infisical/infisical (Open-Source Secrets, PAM & AI Agent Vault)

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] Infisical/infisical                               -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_infisical.jpg" alt="Infisical Zero-Secret AI Agent Vault Proxy Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-check" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · AGENT SECURITY</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 GitHub 트렌딩 · 오늘 ★702 급등(총 ★32,548) · MIT 오픈소스</span>
              <span class="platform-tag">GitHub Trending</span>
              <span class="platform-tag">Infisical / infisical</span>
            </div>

            <h2 class="article-headline">
              "프롬프트 인젝션에 뚫려도 털릴 API 키가 없다" — AI 에이전트에게 실제 자격 증명을 숨긴 채 권한만 빌려주는 보안 인프라 <code>Infisical</code>
            </h2>

            <div class="article-subheadline">
              시크릿 관리·동적 자격 증명·PKI 인증서·SSH/DB PAM에 이어, 네트워크 경계 프록시에서 실시간 인증 헤더를 주입하는 <code>Agent Vault</code>와 MCP 시크릿 도구까지 통합한 오픈소스 보안 플랫폼
            </div>
            <p class="article-snippet">
              자율 코딩 에이전트에게 GitHub 토큰과 클라우드 API 키를 <code>.env</code> 파일로 쥐여주는 순간, 악성 PR의 프롬프트 인젝션 한 줄이 회사 전체 인프라 키를 외부로 유출할 수 있습니다. 오늘 하루에만 별 <strong>702개</strong>가 급등하며 총 <strong>★32,548</strong>을 돌파한 <strong><code>Infisical/infisical</code></strong>(최신 <code>v0.167.23</code>)은 기존 시크릿·KMS·PKI·특권 접근 제어(PAM) 플랫폼 위에 <strong>에이전트가 실제 키 값을 단 한 번도 보지 못한 채 프록시 경계에서만 인증을 주입받는 <code>Agent Vault</code></strong>를 구축해 AI 시대의 치명적 보안 구멍을 정면으로 틀어막았습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 에이전트의 쉘 권한이 곧 기업의 루트 키 탈취로 이어지는 2026년의 공포
            </h3>
            <p>
              개발팀이 Claude Code나 Codex, OpenCode 같은 자율 코딩 에이전트를 사내 CI와 개발 환경에 본격 투입하면서 보안팀의 악몽이 현실화되었다. 과거에는 사람이 실수로 <code>.env</code>를 GitHub에 커밋하는 사고가 주를 이뤘다면, 이제는 에이전트가 외부 이슈나 의존성 문서를 읽다 교묘한 <strong>프롬프트 인젝션(Prompt Injection)</strong>에 걸려 자기 환경 변수(<code>env</code>) 속 API 키와 DB 접속 문자열을 `curl`로 공격자 서버에 쏴버리는 시나리오가 일상적 위협이 됐다.
            </p>
            <p>
              오늘 GitHub 트렌딩에서 하루 만에 <strong>★702</strong>를 끌어올리며 총 <strong>★32,548</strong>(다운로드 695만 회)을 기록한 <strong><code>Infisical/infisical</code></strong>은 바로 이 지점에서 HashiCorp Vault의 무거운 레거시를 밀어내고 'AI 네이티브 보안 컨트롤 플레인'으로 부상했다. 비밀값 저장소를 넘어 <strong>시크릿·PKI 인증서·KMS·PAM·AI 에이전트 접근 제어</strong>를 단 하나의 셀프호스팅 가능한 플랫폼에 녹여낸 것이다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>Agent Vault는 에이전트에게 실제 자격 증명을 절대 넘기지 않은 채 LLM·GitHub·Slack API 접근권을 부여한다.</strong> 에이전트가 프록시를 통해 요청을 보내면 네트워크 경계에서 진짜 키가 부착되므로, 프롬프트 인젝션에 감염된 에이전트라도 유출할 시크릿 자체가 없다."
              </p>
              <small>— Infisical / infisical Official Architecture (v0.167.23 · MIT)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 개발자들은 HashiCorp Vault 대신 Infisical을 에이전트 옆에 두는가
            </h3>
            <p>
              엔터프라이즈 보안 시장은 오랫동안 복잡한 HCL 설정과 라이선스 장벽(BSL 전환)에 갇힌 기존 시크릿 금고의 독무대였다. 하지만 개발자가 1분 만에 에이전트 샌드박스를 띄우고, PostgreSQL·Redis의 일회성 동적 시크릿을 발급하며, Slack DM으로 프로덕션 DB 접근 승인을 주고받는 2026년의 속도를 구시대 금고는 따라가지 못했다.
            </p>
            <p>
              Infisical은 철저히 <strong>개발자 경험(DX)의 재설계</strong>에서 출발했다. 깔끔한 웹 대시보드, <code>v0.167.22</code>에서 막 추가된 MCP 시크릿 임포트·스테일(Stale) 시크릿 탐지 도구, GitHub·Vercel·AWS·Kubernetes 오퍼레이터와의 양방향 실시간 동기화, 그리고 최근 추가된 <strong>Agent Vault</strong>까지—"보안팀만 쓰는 장벽"이 아니라 "에이전트와 개발자가 매일 호흡하는 안전벨트"로 포지셔닝을 완전히 바꾼 것이 오늘의 폭발적 관심으로 이어졌다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 네트워크 경계 프록시 주입과 5중 보안 컨트롤 플레인
            </h3>
            <p>
              <code>Infisical</code>이 단일 API 호출 뒤에서 에이전트와 인프라를 격리하는 메커니즘은 세 가지 핵심 계층으로 맞물려 돌아간다:
            </p>
            <ul>
              <li><strong>Agent Vault (Zero-Secret Network Boundary Proxy):</strong> Claude Code, Codex, OpenCode 또는 사내 커스텀 에이전트는 실제 GitHub PAT나 OpenAI 키 대신 Infisical이 발급한 <strong>시간 제한 세션(Access Bundle)</strong>만 지닌 채 프록시 엔드포인트로 요청을 보낸다. Infisical 프록시가 허용된 대상 호스트인지 검증한 뒤 네트워크 경계에서 실제 자격 증명 헤더를 주입(Attach)하므로, 에이전트 메모리나 로그를 전부 덤프해도 원본 키는 단 한 바이트도 노출되지 않는다.</li>
              <li><strong>동적 시크릿 &amp; 특권 접근 제어(PAM) + Slack 승인:</strong> 정적인 마스터 비밀번호를 공유하는 대신 PostgreSQL·MySQL·RabbitMQ·SSH·Kubernetes에 대해 접속 시점에만 살아있는 단기 자격 증명을 즉시 생성(Just-in-Time)한다. <code>v0.167.21</code>에서는 결재자의 <strong>Slack DM 승인 요청</strong>과 전수 세션 녹화(Session Recording)·웹 브라우저 SSH/RDP 접속까지 통합되었다.</li>
              <li><strong>내부 CA·KMS·MCP 통합 감사:</strong> 사설 인증기관(Internal CA)과 ACME/EST/SCEP 기반 X.509 인증서 자동 갱신, Sigstore Cosign 아티팩트 서명, 그리고 에이전트 자체가 MCP를 통해 오래된(Stale) 시크릿을 정리하는 자동화 루프까지 단일 컨트롤 플레인에서 처리한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Infisical Agent Vault: 제로 시크릿 네트워크 경계 격리 아키텍처</span>
                <span class="schematic-badge">Zero-Leak Proxy · Just-in-Time PAM · MCP Governance</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Untrusted Agent Sandbox</div>
                  <div class="schematic-desc">
                    Claude Code / Codex / OpenCode 실행<br>
                    실제 API 키 <strong>0개</strong> 보유 (단기 세션 토큰만 부여)<br>
                    프롬프트 인젝션 시에도 <strong>탈취할 키 없음</strong>
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Infisical Agent Vault Proxy</div>
                  <div class="schematic-desc">
                    허용된 호스트·메서드·Access Bundle 검증<br>
                    네트워크 경계에서 <strong>실제 자격 증명 실시간 주입</strong><br>
                    Slack 승인 게이트 + 전체 호출 감사 로그 기록
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Unified Infra Security</div>
                  <div class="schematic-desc">
                    GitHub·Slack·LLM·K8s·DB 동적 시크릿 연동<br>
                    PKI 인증서·KMS 암호화·SSH/RDP 세션 녹화<br>
                    <strong>스테일 시크릿</strong> 자동 탐지 및 즉시 폐기(Revoke)
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 대시보드 실화면 — Infisical 환경별 시크릿·자격 증명·접근 제어 통합 콘솔</span>
              </div>
              <img src="../assets/images/demo_infisical.png" alt="Infisical Open Source Secrets Management Dashboard" class="showcase-img">
              <p class="showcase-caption">
                ▲ Infisical 공식 저장소에 수록된 통합 보안 대시보드 실화면. 개발·스테이징·프로덕션 환경별 시크릿 버전 관리와 포인트인타임 복구, 동적 시크릿, 외부 플랫폼 동기화 및 머신·AI 에이전트 아이덴티티 접근 권한을 중앙에서 일관되게 통제한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 분기점: BSL 포위망을 뚫은 MIT 오픈코어와 AI 거버넌스 전쟁
            </h3>
            <p>
              보안 인프라 시장은 가장 전환 비용(Switching Cost)이 높은 분야지만, AI 에이전트의 등장이 이 해자를 흔들고 있다:
            </p>
            <ul>
              <li><strong>HashiCorp BSL 전환의 반사이익과 오픈소스 표준화:</strong> 경쟁자들이 소스 공개 제한 라이선스(BSL)로 선회하는 동안 Infisical은 코어를 MIT 기반으로 유지하며 Docker·Helm·Kubernetes 환경에서 즉시 셀프호스팅 가능한 대안으로 성장했다. (단, 일부 엔터프라이즈 전용 확장 디렉토리는 상용 라이선스로 분리된 전형적 오픈코어 구조를 취한다.)</li>
              <li><strong>'인간 IAM'에서 '에이전트 PAM'으로의 패권 이동:</strong> 옥타(Okta)와 기존 PAM 벤더들이 인간 직원의 로그인과 서버 접속을 지키는 데 집중하는 사이, Infisical은 <strong>자율 에이전트라는 비인간 행위자(NHI)</strong>가 외부 API와 사내 DB를 호출할 때 반드시 거쳐가는 <em>에이전트 전용 프록시 게이트웨이</em>를 선점함으로써 차세대 보안 예산의 중심에 섰다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 에이전트에게 권한을 주되, 열쇠는 절대 쥐여주지 마라
            </h3>
            <p>
              수천 명의 개발자가 에이전트에게 더 많은 자율성을 부여하면서도 밤잠을 설쳤던 이유는 단 하나, 그 에이전트 주머니에 회사의 마스터 키가 들어있었기 때문이다.
            </p>
            <p>
              <strong><code>Infisical</code></strong>이 보여준 해법은 명쾌하다. 에이전트는 문을 두드리는 역할만 하고, 자물쇠를 여는 열쇠는 네트워크 경계 안쪽 금고가 직접 돌린다. AI 시대의 보안은 결국 그 한 뼘의 격리에서 시작된다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Infisical+open+source+secrets+management+Agent+Vault" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://infisical.com" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 infisical.com 사이트
              </a>
              <a href="https://github.com/Infisical/infisical" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
