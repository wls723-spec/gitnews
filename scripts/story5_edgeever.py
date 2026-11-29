# -*- coding: utf-8 -*-
# Story 5: tianma-if/edgeever (AI-Native Edge Notes & MCP Workspace)

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 5] tianma-if/edgeever : Cloudflare Free PKM + MCP    -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_edgeever.jpg" alt="EdgeEver AI-Native Notes Syncing on Cloudflare Workers and MCP Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="layers" style="width:12px;height:12px;fill:#fff;"></i> STORY #5 · AI PKM &amp; MCP</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">☁️ +68★/d (★3,802) · v2.35.0 출시 · 서버비 0원 Cloudflare 동기화 &amp; MCP</span>
              <span class="platform-tag">GitHub Trending TS</span>
              <span class="platform-tag">tianma-if / edgeever</span>
            </div>

            <h2 class="article-headline">
              "에버노트 구독료도, 옵시디언 유료 싱크도, 비싼 VPS도 필요 없다" — 클라우드플레어 무료 티어로 돌리는 AI 네이티브 노트·MCP 워크스페이스 'EdgeEver'
            </h2>

            <div class="article-subheadline">
              전통적인 3단 노트 앱의 즉각적 다중 기기 동기화에 AI 다차원 테이블·마인드맵·20개 플랫폼 웹 클리퍼·원격 MCP/ACP 에이전트 제어를 결합하고, Cloudflare 무료 할당량만으로 약 15만 개 노트를 서버비 0원에 운영하는 오픈소스 대안 (AGPL-3.0)
            </div>
            <p class="article-snippet">
              지식 관리 앱 시장은 둘로 쪼개져 있었습니다. <strong>에버노트·노션</strong>처럼 동기화가 매끄러우면 갈수록 무거워지고 비싼 구독료와 AI 과금을 요구하고, <strong>옵시디언</strong>처럼 로컬 마크다운을 택하면 수천 개 노트가 쌓일 때 모바일 동기화 충돌과 유료 Sync 구독 벽에 부딪힙니다. 오늘 TypeScript 트렌딩을 강타한 <strong><code>tianma-if/edgeever</code>(v2.35.0)</strong>는 <strong>Cloudflare 무료 서버리스 티어(또는 Docker)</strong> 위에서 초고속 3단 동기화와 네이티브 MCP/ACP AI 협업을 동시에 제공하며 ★3,802를 돌파했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 1만 개 노트의 렉과 월간 동기화 청구서를 한 번에 치운 3단 메모장
            </h3>
            <p>
              개발자와 리서처들이 노트 앱을 고를 때 겪는 피로감은 다 비슷하다. 에버노트는 과거의 민첩함을 잃고 무거운 상용 스위트가 되었고, 조플린(Joplin)은 UI가 10년 전에 멈춘 듯하며 WebDAV 동기화는 파일이 늘어날수록 모바일에서 느려진다. 그렇다고 옵시디언으로 넘어가자니, 첨부파일이 볼트 폴더에 뒤섞여 iCloud나 Git 충돌을 일으키거나 기기·용량별로 매달 Sync 요금을 내야 한다.
            </p>
            <p>
              <code>tianma-if/edgeever</code>는 "그냥 빠르고 가벼운 3단(트리·목록·에디터) 클라우드 노트를 내 손으로 공짜로 돌릴 순 없을까?"라는 지극히 실용적인 질문에서 출발해 11월 29일 밤 <code>v2.35.0</code>까지 진화했다. 웹과 macOS·Windows·Linux·iOS·Android 공식 클라이언트, 브라우저 웹 클리퍼를 모두 갖추고도, 백엔드는 신용카드 한 장 긁을 필요 없는 Cloudflare 무료 인프라 위에서 돌아간다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '파일 폴더 동기화'에서 '엣지 DB + 에이전트 MCP'로의 세대교체
            </h3>
            <p>
              EdgeEver의 진짜 차별점은 단순히 노트를 옮겨 담는 데 있지 않다. 노트가 1만 개를 넘어가도 로컬 디렉터리 풀스캔으로 버벅대지 않는 구조적 경량성과 함께, <strong>외부 AI 코딩 에이전트(Claude Code, Codex, Antigravity 등)가 노트북 단위의 세밀한 읽기/쓰기 권한으로 지식 베이스에 직접 붙는 원격 MCP·데스크톱 ACP</strong>를 태생부터 내장했다는 점이다.
            </p>

            <div class="editorial-quote">
              <p>
                "서버 구매도 VPS 관리도 필요 없습니다. EdgeEver는 <strong>Cloudflare 무료 할당량 내에서 약 15만 개의 단문 노트와 5만 장의 이미지를 서버비 0원으로 운영</strong>할 수 있으며, 노트북별 읽기/쓰기 권한이 제어되는 내장 원격 MCP와 데스크톱 ACP로 외부 AI 에이전트와 협업합니다."
              </p>
              <small>— EdgeEver 공식 아키텍처 &amp; 기능 명세 (2026.11 · v2.35.0 · ★3,802 · AGPL-3.0)</small>
            </div>

            <p>
              실제로 기존 사용자를 단번에 끌어들이기 위해 에버노트, 옵시디언, 노션, 시위안(SiYuan), 조플린, 마크다운 폴더를 계층 구조와 첨부파일까지 원클릭으로 이관하는 GUI 마이그레이션 도구를 기본 탑재해 갈아타기 장벽마저 허물어뜨렸다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: Cloudflare 엣지 스택 · 멀티모달 리치 노트 · MCP/ACP 브리지
            </h3>
            <p>
              <code>EdgeEver</code>는 프론트엔드 3단 워크스페이스와 엣지 서버리스 백엔드, 그리고 AI 에이전트 게이트웨이가 정교하게 결합되어 있다:
            </p>
            <ul>
              <li><strong>제로 코스트 엣지 &amp; Docker 듀얼 백엔드:</strong> Cloudflare Workers + SQLite(D1) + R2/S3 오브젝트 스토리지(또는 개인 VPS·NAS용 원클릭 Docker)를 동일 코드베이스로 지원한다. 이미지는 클라이언트 단에서 50~90% 자동 압축 후 최대 1GiB 청크 스트리밍으로 전송되어 무료 스토리지 효율을 극대화한다.</li>
              <li><strong>3단 듀얼 에디터 &amp; 멀티모달 캔버스:</strong> WYSIWYG 리치 텍스트와 Markdown을 즉시 전환하며, 프롬프트만으로 필터·정렬 가능한 다차원 테이블, 대화형 마인드맵·Mermaid 구조도·인포그래픽, 캔버스 포스터 노트를 생성한다. X·Reddit·GitHub·YouTube 등 20여 플랫폼 전용 웹 클리퍼와 오디오·영상 음성 전사 기능도 내장했다.</li>
              <li><strong>원격 MCP &amp; 데스크톱 ACP, 그리고 샌드박스 플러그인(<code>@edgeever/plugin-api</code>):</strong> 사이드바 BYOK AI 비서(OpenAI·Anthropic·Gemini 호환)뿐 아니라, 외부 에이전트가 안전하게 지식을 읽고 쓰는 원격 MCP 서버와 로컬 에이전트 구동용 ACP를 제공한다. 또한 다중 계정 물리 격리, TOTP 2FA, 암호화 백업(<code>.edgeever.enc</code>) 및 WebDAV 오프사이트 동기화까지 완비했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">EdgeEver 서버리스 지식 베이스 &amp; 원격 MCP/ACP 에이전트 연동 구조</span>
                <span class="schematic-badge">Cloudflare Free / Docker · All-Platform Sync · MCP + ACP</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Capture &amp; 3-Pane Clients</div>
                  <div class="schematic-desc">
                    Web · macOS · Win · Linux · iOS · Android 오프라인 우선<br>
                    20+ 플랫폼 웹 클리퍼 &amp; Evernote/Obsidian 원클릭 이관<br>
                    50~90% 클라이언트 이미지 압축 &amp; 1GiB 청크 업로드
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Zero-Cost Edge Core</div>
                  <div class="schematic-desc">
                    Cloudflare 무료 티어 (~15만 노트·5만 이미지)<br>
                    또는 Docker VPS/NAS 원클릭 자체 호스팅 + S3/OSS<br>
                    무손실 ZIP 백업(<code>.edgeever.enc</code>) &amp; 정적 웹 퍼블리싱
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. AI Studio &amp; MCP/ACP</div>
                  <div class="schematic-desc">
                    프롬프트 기반 다차원 테이블 · 마인드맵 · Mermaid<br>
                    <strong>Remote MCP</strong> (노트북별 R/W 권한 격리)<br>
                    <strong>Desktop ACP</strong>로 Claude Code·Codex·Antigravity 제어
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 웹 화면 — EdgeEver 3단 워크스페이스, 실시간 다이어그램 및 모바일 동기화 UI</span>
              </div>
              <img src="../assets/images/demo_edgeever.png" alt="EdgeEver Official Web and Mobile 3-Pane Workspace Preview" class="showcase-img">
              <p class="showcase-caption">
                ▲ edgeever.org 공식 인터페이스. 좌측 노트북 트리, 중앙 목록, 우측 리치 에디터·Mermaid 아키텍처 뷰의 클래식 3단 구성과 iOS/Android 모바일 실시간 동기화 화면을 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 충격: '노트 동기화' 유료 모델의 해체와 AGPL-3.0 방어선
            </h3>
            <p>
              노션 AI(월 $10 추가), 에버노트(연 수십만 원대 요금제), 옵시디언 Sync/Publish 같은 기존 지식 도구들은 "편리한 다중 기기 동기화와 AI 보조 기능"을 가장 강력한 유료 구독 해자로 삼아왔다. EdgeEver는 클라우드플레어의 글로벌 엣지 무료 할당량이라는 인프라 차익거래(Arbitrage)를 이용해 그 동기화 비용을 0원으로 내려버리고, BYOK(사용자 API 키)와 원격 MCP를 열어 SaaS형 AI 마진 구조까지 무력화한다.
            </p>
            <ul>
              <li><strong>AGPL-3.0 라이선스 전략:</strong> EdgeEver 역시 <code>AGPL-3.0</code>을 채택해 개인과 팀의 자유로운 셀프호스팅은 100% 보장하되, 누군가 소스를 수정해 클라우드 SaaS로 상업 호스팅하려면 변경 소스를 전부 공개하도록 묶어두었다.</li>
              <li><strong>외부 에이전트 시대의 '두 번째 뇌':</strong> 이제 노트 앱은 사람 혼자 글만 쓰는 창고가 아니다. Claude Code나 Codex가 프로젝트 스펙을 읽고 회의록을 정리해 넣는 <strong>에이전트 공유 메모리</strong>로서의 가치가 커지면서, 표준 MCP를 내장한 오픈소스 지식 베이스의 파괴력은 더욱 커질 전망이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 나의 두 번째 뇌를 남의 서버에 월세로 맡길 이유는 없다
            </h3>
            <p>
              수년간 쌓아온 생각과 코드 조각, 웹 스크랩이 남의 클라우드 가격 정책 변경 한 번에 인질로 잡히는 시대는 끝나가고 있다.
            </p>
            <p>
              클라우드플레어 무료 계정이나 집 안의 작은 NAS 위에 3단 노트북과 MCP 에이전트 통로까지 통째로 띄울 수 있다면, 이제 개인의 지식 주권을 지키는 데 필요한 비용은 '구독료'가 아니라 단 한 번의 배포 클릭뿐이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=EdgeEver+cloudflare+obsidian+evernote+mcp" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://demo.edgeever.org" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="external-link"></i> EdgeEver 라이브 웹 데모
              </a>
              <a href="https://github.com/tianma-if/edgeever" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
