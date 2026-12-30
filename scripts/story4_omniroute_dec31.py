# -*- coding: utf-8 -*-
# Story 4: cheaper-inference/OmniRoute

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] cheaper-inference/OmniRoute                       -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_omniroute_dec31.jpg" alt="OmniRoute Free AI Gateway and Prompt Compression Switchboard Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="route" style="width:12px;height:12px;fill:#fff;"></i> AI INFRA #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ 일간 +372★ (누적 ★98,076 · MIT · v3.8.56)</span>
              <span class="platform-tag">TypeScript / Unified /v1 AI Gateway · 541 Providers</span>
              <span class="platform-tag">cheaper-inference / OmniRoute</span>
            </div>

            <h2>
              "541개 AI 프로바이더와 311개 무료 모델을 단일 <code>/v1</code> 파이프에 꽂다" : 월 118억 토큰 게이트웨이 <code>OmniRoute</code>
            </h2>

            <div class="article-subheadline">
              78개 무료 티어·유료 키·커스텀 엔드포인트를 22가지 전략으로 자동 폴백 라우팅하고, RTK + Caveman 이중 프롬프트 압축(평균 ~89% 절감)으로 한도 고갈을 막는 MIT 오픈소스 게이트웨이
            </div>
            <p class="article-snippet">
              오늘 GitHub Trending TypeScript 부문을 뜨겁게 달군 <strong><code>cheaper-inference/OmniRoute</code></strong>(일간 <strong>+372스타</strong>, 누적 <strong>98,076스타</strong>, <code>v3.8.56</code>)는 코딩 에이전트의 최대 적 'Rate Limit 429'와 토큰 청구서 공포에 맞서는 개발자들의 인프라 해방구입니다. 34개 공유 풀과 369개 무료 카탈로그 항목(중복 풀 제외 실가용 월 ~1.35억~2.66억 토큰, 카탈로그 합산 ~11.8B 토큰)을 단일 OpenAI/Anthropic 호환 API 뒤에 통합하고, 실시간 쿼터 추적과 자동 우회 라우팅을 무료 오픈소스로 제공합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 밤샘 코딩 에이전트가 새벽 3시에 '429 Too Many Requests'로 멈추는 순간
            </h3>
            <p>
              Claude Code, Codex, Cursor, Cline, Antigravity 같은 자율 코딩 에이전트를 밤새 돌려본 개발자라면 누구나 새벽의 배신을 안다. 한창 테스트 코드를 고치던 에이전트가 특정 모델 프로바이더의 5시간 제한이나 일일 무료 크레딧을 들이받고 그 자리에서 멈춰 버리는 것이다. 인터넷을 뒤지면 Cerebras, Groq, OpenRouter, NVIDIA NIM 등 수많은 회사가 매달 무료 티어와 신규 가입 크레딧을 풀고 있지만, 도구마다 API 포맷이 다르고 키를 일일이 갈아 끼우며 남은 쿼터를 추적하는 일은 불가능에 가까웠다.
            </p>
            <p>
              브라질의 개발자 Diego Souza가 만든 <strong><code>cheaper-inference/OmniRoute</code></strong>(<code>v3.8.56</code>)는 이 파편화된 AI 무료·유료 자원들을 단 하나의 로컬/도커 게이트웨이로 묶어버렸다. 단일 <code>/v1</code> 엔드포인트를 에이전트 설정에 입력해 두면, 한 프로바이더의 무료 한도가 0%에 닿는 순간 <code>OmniRoute</code>가 밀리초 단위로 다음 가용 무료 모델이나 예비 유료 키로 요청을 매끄럽게 우회(Auto-Fallback)시킨다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>여기의 모든 것은 무료다. 다른 카탈로그가 실시간 데이터 접근에 연 $19에서 평생 $49를 받을 때, OmniRoute는 541개 프로바이더의 실시간 쿼터와 22가지 라우팅 전략, 프롬프트 압축까지 오픈소스로 열어젖혔다.</strong>"
              </p>
              <small>— cheaper-inference/OmniRoute 공식 README 및 무료 티어 감사 보고서</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '과장된 마케팅 숫자'까지 스스로 감사해 공개하는 정직한 토큰 경제학
            </h3>
            <p>
              <code>OmniRoute</code>가 9만 8천 스타의 거대한 신뢰를 얻은 결정적 이유는, 겉으로 내세운 "~11.8B 무료 토큰/월"이라는 숫자조차 <code>FREE_TIERS.md</code> 감사 문서를 통해 냉정하게 해부해 보여주는 엔지니어링 정직함에 있다. 개발팀은 2026년 11월과 12월 전체 카탈로그 전수 조사를 통해 "모든 카탈로그 행을 단순 합산하면 11.8B이지만, 동일 회사가 공유하는 풀 중복을 제거한 순수 월간 지속 가능 쿼터는 약 135M 토큰, 첫 달 가입 크레딧 포함 시 최대 266M 토큰"이라고 투명하게 공개한다.
            </p>
            <p>
              여기에 유료 구독자가 한도 직전까지 본전을 뽑을 수 있는 라우팅 전략과, 프로바이더의 약관 위반 소지가 있는 경로(<code>tos: avoid</code>)를 기본 자동 라우팅에서 제외하는 안전장치까지 내장했다. 즉, 단순 '무료 API 꼼수 모음'이 아니라 개인과 소규모 팀이 다중 AI 공급망을 안정적으로 운영하는 <strong>클라이언트 측 LLM 로드밸런서</strong>로 자리잡은 것이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 22종 라우팅 전략과 RTK + Caveman 스택 프롬프트 압축
            </h3>
            <p>
              <code>OmniRoute</code>가 한정된 토큰 쿼터를 몇 배 이상 길게 늘려 쓰는 비결은 라우팅 엔진과 이중 압축 파이프라인의 결합에 있다:
            </p>
            <ul>
              <li><strong>1) OpenAI·Anthropic·SSE 유니버설 브리지 &amp; 22가지 라우팅 전략:</strong> <code>open-sse/</code> 코어는 541개 프로바이더(무료 접근 78개, 고유 무료 모델 311종)의 이질적인 API 스펙을 단일 <code>/v1</code> OpenAI·Anthropic 호환 포맷으로 실시간 번역한다. 사용자는 비용 우선, 지연 시간 우선, 가중치 라운드 로빈, 쿼터 잔량 기반 자동 폴백 등 22개 전략을 대시보드(<code>/dashboard/free-tiers</code>)에서 조합할 수 있다.</li>
              <li><strong>2) RTK + Caveman 스택 이중 프롬프트 압축 (~89% 토큰 절감):</strong> 코딩 에이전트는 <code>git diff</code>, 빌드 로그, 디렉터리 트리 같은 장황한 도구 출력을 매 턴마다 컨텍스트에 실어 보낸다. <code>OmniRoute</code>는 프록시 계층에서 RTK와 Caveman 압축기를 직렬 적용해 입력·도구 출력의 중복 노이즈를 15~95%(평균 ~89%) 깎아내어 동일한 무료 쿼터로 5~9배 더 많은 코딩 턴을 버텨낸다.</li>
              <li><strong>3) 영구 로컬 설치와 크로스 플랫폼 배포:</strong> <code>npm install -g omniroute</code>, 공식 Docker 이미지(<code>cheaperinference/omniroute</code>), macOS/Windows/Linux 네이티브 바이너리를 모두 지원하며, 내장 대시보드로 34개 쿼터 풀의 실시간 소진율과 잔여 한도를 한눈에 관제한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">OmniRoute 이중 압축 프록시 &amp; 다중 프로바이더 자동 폴백 아키텍처</span>
                <span class="schematic-badge">MIT Open Source · v3.8.56 · 541 Providers · 311 Free Models</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Coding Agents &amp; Clients</div>
                  <div class="schematic-desc">
                    <strong>Claude Code · Codex · Cursor · Cline</strong><br>
                    단일 로컬 <code>/v1</code> 엔드포인트 연결<br>
                    OpenAI · Anthropic 호환 스트리밍
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Compression &amp; 22 Routers</div>
                  <div class="schematic-desc">
                    <strong>RTK + Caveman 압축 (~89% 절감)</strong><br>
                    <code>tos: avoid</code> 준법 필터 &amp; 쿼터 추적<br>
                    429 한도 도달 시 밀리초 단위 폴백
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Multi-Provider Token Pool</div>
                  <div class="schematic-desc">
                    <strong>78개 무료 티어 + 사용자 유료 키</strong><br>
                    311개 무료 모델 · 34개 풀 실시간 관제<br>
                    커스텀 로컬·vLLM 엔드포인트 통합
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="gauge" class="showcase-icon"></i>
                <span class="showcase-title">공식 포털 &amp; 다중 프로바이더 라우팅 아키텍처 — OmniRoute</span>
              </div>
              <img src="../assets/images/demo_omniroute_dec31.png" alt="OmniRoute official website and multi-provider gateway overview" class="showcase-img">
              <p class="showcase-caption">
                ▲ <code>omniroute.online</code> 공식 사이트 화면. 541개 프로바이더와 311개 무료 모델을 단일 API 게이트웨이로 묶어 코딩 에이전트의 한도 중단을 방지하고 토큰 비용을 극단적으로 낮추는 아키텍처를 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 분석: 단일 모델 벤더 락인(Lock-in)의 종말과 '추론 애그리게이터'의 부상
            </h3>
            <p>
              대형 AI 랩들이 고액의 월정액 Max 요금제와 사용량 기반 API 락인으로 개발자를 묶어두려 할수록, 반작용으로 개발자들은 <strong>'특정 모델 1개에 종속되지 않는 라우팅 독립성'</strong>을 갈망한다. <code>OmniRoute</code>는 OpenRouter 같은 중앙집중식 상용 게이트웨이가 부과하던 마크업 수수료와 프라이버시 경유 비용조차 없앤 <strong>자체 호스팅형(BYOK + Free-Tier) 애그리게이터</strong>다.
            </p>
            <ul>
              <li><strong>프로바이더 약관 경계(Compliance Boundary):</strong> 개발자는 <code>OmniRoute</code> 자체가 토큰을 공짜로 찍어주는 마법이 아니라 "사용자가 각 서드파티 프로바이더에 직접 가입해 발급받은 무료 티어와 유료 키를 적법하게 오케스트레이션하는 도구"임을 명확히 고지한다. 각 공급자의 이용 약관과 한도 변화에 따라 카탈로그가 실시간으로 업데이트되는 살아있는 생태계다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "토큰은 이제 한 회사의 수도꼭지가 아니라, 스스로 전환되는 전력망이다"
            </h3>
            <p>
              한 발전소가 과부하로 차단되면 도시 전체가 정전되던 시대는 지났다. 현대의 AI 워크플로우는 수십 개의 프로바이더와 로컬 GPU, 무료 티어 풀을 실시간으로 넘나드는 <strong>지능형 스마트 그리드</strong>를 요구한다.
            </p>
            <p>
              <strong><code>OmniRoute</code></strong>는 거대 모델 기업들의 가격 인상과 429 스로틀링 사이에서 1인 개발자가 쥐고 흔들 수 있는 가장 날카로운 토큰 방패다. 에이전트의 코딩이 멈추지 않는 한, 혁신의 속도 역시 멈추지 않는다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=OmniRoute+cheaper-inference+free+AI+gateway" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://omniroute.online" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 사이트 &amp; 무료 티어 가이드
              </a>
              <a href="https://github.com/cheaper-inference/OmniRoute" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
