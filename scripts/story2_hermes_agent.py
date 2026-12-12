# -*- coding: utf-8 -*-
# Story 2: NousResearch/hermes-agent

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] NousResearch/hermes-agent                         -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_hermes_agent.jpg" alt="Nous Research Hermes Agent Self-Improving Learning Loop Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="zap" style="width:12px;height:12px;fill:#fff;"></i> TRENDING #2</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚀 오늘 ★336 (총 ★271,102 · 포크 62,190) · v1.0.3</span>
              <span class="platform-tag">Self-Improving Agent</span>
              <span class="platform-tag">NousResearch / hermes-agent</span>
            </div>

            <h2 class="article-headline">
              "372개 PR을 묶어 <code>v1.0.3</code> 출격 — 어제 실패에서 오늘의 스킬을 스스로 빚는 27만 스타 에이전트" : <code>Hermes Agent</code>
            </h2>

            <div class="article-subheadline">
              경험 기반 자율 스킬 생성·FTS5 세션 검색·Honcho 변증법적 사용자 모델링과 6종 샌드박스 백엔드를 단일 게이트웨이로 묶은 Nous Research의 MIT 에이전트
            </div>
            <p class="article-snippet">
              대부분의 AI 에이전트는 세션을 닫는 순간 어제 30분간 씨름해 풀었던 빌드 에러 해법을 백지처럼 잊어버립니다. 총 <strong>271,102스타</strong>·<strong>62,190포크</strong>라는 압도적 생태계를 구축한 <strong><code>NousResearch/hermes-agent</code></strong>가 어제(12월 12일) 약 <strong>372개 PR</strong>을 하나로 롤업한 안정화 릴리스 <strong><code>v1.0.3</code></strong>(macOS DMG·Windows·Linux AppImage·Docker·Cloud)을 배포하며 오늘 GitHub 트렌딩을 다시 달궜습니다. 실행 중 스스로 스킬을 만들고 개선하는 폐쇄 학습 루프와 Python RPC 서브에이전트 파이프라인을 <code>MIT</code> 라이선스로 제공합니다.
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
              <i data-lucide="flame"></i> 1. 리드: 372개의 PR이 증명한 거대 오픈소스 에이전트 군단의 진화 속도
            </h3>
            <p>
              2026년 12월 12일 밤(UTC), Nous Research의 릴리스 파이프라인이 <code>v1.0.3</code> 태그를 찍자마자 GitHub과 데스크톱 사용자 채널이 동시에 움직였다. 직전 <code>v1.0.2</code> 이후 병합된 무려 <strong>372개의 풀 리퀘스트</strong>를 macOS Apple Silicon <code>.dmg</code>, Windows 네이티브 인스톨러·Microsoft Store 앱, Linux AppImage, CLI, Docker, 그리고 Hermes Cloud까지 전 채널에 일제히 실어 보낸 것이다.
            </p>
            <p>
              <code>271,102</code>개의 스타와 <code>62,190</code>개의 포크라는 숫자 뒤에는 빅테크의 폐쇄형 비서(Claude·ChatGPT 데스크톱)에 맞선 개발자들의 절박함이 놓여 있다. 노트북을 덮으면 멈추고, 메신저와 터미널이 단절되며, 다음 날 아침엔 처음부터 컨텍스트를 다시 설명해야 하는 '건망증 에이전트'의 한계를 넘어, <strong><code>NousResearch/hermes-agent</code></strong>는 "5달러짜리 VPS에서도 24시간 살아서 경험과 스킬을 축적하는 자율 동반자"라는 완전히 다른 궤도를 개척했다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>이것은 내장 학습 루프(built-in learning loop)를 갖춘 유일한 에이전트다.</strong> 복잡한 과업을 끝낸 뒤 스스로 스킬을 생성하고, 사용 도중 그 스킬을 깎아 다듬으며, <strong>FTS5 세션 검색과 Honcho 사용자 모델링</strong>으로 세션을 넘어 당신이 누구인지 기억한다."
              </p>
              <small>— NousResearch/hermes-agent 공식 아키텍처 선언 및 v1.0.3 릴리스 노트</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 27만 명의 개발자가 '에이전트 프레임워크' 대신 '살아있는 게이트웨이'를 선택했나
            </h3>
            <p>
              그동안 수많은 Python 에이전트 프레임워크가 등장했지만 대부분은 개발자가 직접 코드를 짜서 API를 엮어야 하는 개발자용 부품에 그쳤다. 반면 <code>Hermes Agent</code>는 <strong>단일 게이트웨이 프로세스</strong> 하나로 터미널(TUI), 텔레그램, 디스코드, 슬랙, 왓츠앱, 시그널, 이메일, 데스크톱 앱을 한 몸처럼 연결한다. 출근길 텔레그램으로 보낸 음성 메모를 전사해 클라우드 VM에서 백업을 돌리고, 사무실 노트북의 TUI를 열어 같은 기억과 대화를 끊김 없이 이어간다.
            </p>
            <p>
              더 결정적인 한 수는 <strong><code>pyproject.toml</code>에 박힌 철저한 공급망 보안 철학</strong>이다. 2026년 5월 PyPI <code>mistralai 2.4.6</code>을 노린 'Mini Shai-Hulud' 웜 사건 이후, Hermes는 핵심 의존성을 전부 <code>==X.Y.Z</code> 정확 버전 고정(exact pin)으로 잠그고, 공급자별 SDK는 사용자가 해당 백엔드를 고를 때만 패키지 매니저(<code>hermes pm</code>)로 격리 설치하도록 폭발 반경을 최소화했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 폐쇄 학습 루프, RPC 제로-컨텍스트 파이프라인, 6종 터미널 백엔드
            </h3>
            <p>
              <code>Hermes Agent</code>의 내부 저장소(<code>agent/</code>, <code>gateway/</code>, <code>terminal_backends/</code>, <code>trajectory_compressor.py</code>)를 뜯어보면 '성장하는 에이전트'를 떠받치는 4개의 엔지니어링 기둥이 선명하다:
            </p>
            <ul>
              <li><strong>자율 스킬 생성·자기 개선 &amp; <code>agentskills.io</code> 표준 호환:</strong> 복잡한 문제 해결을 완수하면 에이전트가 스스로 재사용 가능한 절차(Skill)를 추출해 저장하고, 이후 비슷한 작업에서 실행 오류가 나면 스스로 스킬 문서를 수정한다. 여기에 SQLite <strong>FTS5 전문 검색 + LLM 요약</strong>으로 과거 세션을 회상하고, <strong>Honcho</strong> 변증법적 사용자 모델링과 주기적 기억 넛지(nudge)를 결합해 장기 기억을 유지한다.</li>
              <li><strong>Python RPC 기반 제로-컨텍스트 서브에이전트 파이프라인:</strong> 데스크톱과 CLI에서 병렬 서브에이전트를 띄울 때 각 작업자의 모델·공급자·한도를 <code>Settings → Model → Subagents</code>에서 개별 지정할 수 있을 뿐 아니라, 에이전트가 직접 <strong>RPC로 도구를 호출하는 Python 스크립트</strong>를 짜서 다단계 파이프라인을 돌림으로써 컨텍스트 창 낭비를 '제로'에 가깝게 압축한다.</li>
              <li><strong>동면(Hibernation)을 지원하는 6종 터미널 백엔드:</strong> 로컬(WSL2 및 네이티브 Windows 포함)·Docker·SSH·Modal·Daytona·Vercel Sandbox(여기에 Singularity/Apptainer 플러그인)를 기본 내장했다. 특히 Modal과 Daytona 백엔드는 유휴 시 컨테이너를 자동 동면시켜 세션 사이 과금을 거의 0으로 낮추면서도 파일시스템 상태를 영구 보존한다.</li>
              <li><strong>차세대 모델 학습을 위한 배치 궤적(Trajectory) 압축기:</strong> 단순 소비용 에이전트를 넘어 <code>batch_runner.py</code>와 <code>trajectory_compressor.py</code>를 내장해, 실제 도구 호출 성공 궤적을 대량 생성·압축하여 오픈웨이트 모델 파인튜닝 데이터셋으로 곧바로 환원한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Hermes Agent v1.0.3 폐쇄 학습 루프 &amp; 멀티-서피스 게이트웨이</span>
                <span class="schematic-badge">MIT · Python 3.14 · 372 PRs Rollup · 6 Sandbox Backends</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Omnichannel Gateway</div>
                  <div class="schematic-desc">
                    CLI TUI · Desktop App · <strong>Telegram/Discord/Slack</strong><br>
                    WhatsApp · Signal · Email + 자연어 <strong>Cron 스케줄러</strong><br>
                    모바일·데스크톱 간 <strong>단일 대화·기억 연속성</strong> 유지
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Closed Learning &amp; RPC</div>
                  <div class="schematic-desc">
                    경험 기반 <strong>자율 스킬 생성·자가 수정</strong> (<code>agentskills.io</code>)<br>
                    <strong>FTS5 세션 회상</strong> + <strong>Honcho</strong> 사용자 모델링<br>
                    격리 서브에이전트 + <strong>Python RPC</strong> 무손실 파이프라인
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. 6 Terminal Backends</div>
                  <div class="schematic-desc">
                    Local · Docker · SSH · <strong>Modal · Daytona · Vercel</strong><br>
                    유휴 시 자동 동면(Hibernation) &amp; 필요 시 즉시 기상<br>
                    <code>trajectory_compressor.py</code>로 학습 데이터 추출
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="bot" class="showcase-icon"></i>
                <span class="showcase-title">공식 Hermes Desktop / Web 워크스페이스 실화면 — Nous Research</span>
              </div>
              <img src="../assets/images/demo_hermes_agent.png" alt="Nous Research Hermes Agent Desktop and Web App Interface" class="showcase-img">
              <p class="showcase-caption">
                ▲ hermes-agent.nousresearch.com에 공개된 Hermes Agent 데스크톱 앱 실화면. 다중 에이전트(Personal/Household) 관리, Gmail 인박스 자동 분류·초안 승인 워크플로우, 핀 고정 세션과 예약 자동화(Cron)가 통합되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: <code>MIT</code> 오픈코어와 <code>Nous Portal</code> 단일 구독의 공존
            </h3>
            <p>
              과거 오픈소스 에이전트가 대중화의 벽에 부딪힌 가장 큰 이유는 "LLM 키, 웹 검색 키, 이미지 생성 키, 음성 TTS 키, 클라우드 브라우저 키까지 5~6개 API 계정을 일일이 발급받아야 하는 피로감"이었다. Nous Research는 이 마찰을 영리한 <strong>하이브리드 오픈소스 비즈니스 모델</strong>로 돌파했다:
            </p>
            <ul>
              <li><strong>완전한 <code>MIT</code> 자유와 <code>hermes model</code> 록인 제로:</strong> 에이전트 본체·데스크톱·게이트웨이·스킬 루프는 100% <strong>MIT 라이선스</strong>다. OpenRouter, OpenAI, 로컬 vLLM/Ollama 등 어떤 엔드포인트든 <code>hermes model</code> 명령 한 줄로 즉시 교체할 수 있다.</li>
              <li><strong>원커맨드 <code>Nous Portal</code> 번들링:</strong> 반면 번거로운 API 키 수집을 건너뛰고 싶은 팀을 위해 <code>hermes setup --portal</code> 명령으로 300개 이상의 모델과 웹 검색·이미지 생성(FAL)·TTS(OpenAI)·클라우드 브라우저(Browser Use) 툴 게이트웨이를 하나의 OAuth 구독(Free / Plus $20 / Super $100 / Ultra $200)으로 묶어 제공한다. 오픈소스 저변이 곧 클라우드 포털 전환의 깔때기가 되는 구조다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 도구를 쓰는 에이전트에서, 스스로 도구를 깎아 남기는 동료로
            </h3>
            <p>
              <code>v1.0.3</code> 릴리스 노트 한구석에는 Android Termux용 서명된 APT 저장소 지원부터 네이티브 Windows <code>uv.exe</code> 바이너리 무결성 <code>gh attestation verify</code> 가이드까지, 현장의 온갖 마찰을 깎아낸 372개 PR의 땀방울이 고스란히 배어 있다.
            </p>
            <p>
              일회성 프롬프트에 반응하고 휘발되는 챗봇 시대는 저물었다. <strong><code>NousResearch/hermes-agent</code></strong>가 27만 스타를 끌어모은 이유는 단순하다. 어제 배운 것을 오늘의 스킬로 굳히고, 사용자가 자는 동안에도 5달러 서버 위에서 묵묵히 일하는 <strong>"시간이 지날수록 나를 닮아가는 에이전트"</strong>가 오픈소스 표준으로 자리 잡았기 때문이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=Nous+Research+Hermes+Agent+tutorial+review" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://hermes-agent.nousresearch.com/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 (hermes-agent.nousresearch.com)
              </a>
              <a href="https://github.com/NousResearch/hermes-agent" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
