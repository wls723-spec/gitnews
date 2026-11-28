# -*- coding: utf-8 -*-
# Story 1: p-e-w/heretic (COVER STORY - 오늘의 메인 기사)

STORY_1_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 1] p-e-w/heretic (issues/601 Farewell) : COVER STORY -->
      <!-- ========================================================== -->
      <article class="article-card main-story" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_heretic_farewell.jpg" alt="Heretic Farewell and Open-Weight AI Archival Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="sparkles" style="width:12px;height:12px;fill:#fff;"></i> COVER STORY #1</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag main-badge">⭐ 오늘의 메인 기사</span>
              <span class="aggro-tag">🔥 HN 966점 · +199★/d (★43,715) · 저장소 전격 아카이브</span>
              <span class="platform-tag">GitHub Trending &amp; Hacker News #1</span>
              <span class="platform-tag">p-e-w / heretic</span>
            </div>

            <h2 class="main-lead-headline">
              <span id="hero-title">"언론의 자유에서 사상의 자유로" — ★43,715 오픈소스 AI 검열 해제 도구 'Heretic' 개발자의 눈물의 작별 선언과 아카이브</span>
            </h2>

            <div class="article-subheadline">
              단 한 번의 재학습 없이 게이밍 PC 한 대로 거대언어모델의 거부 반응·아첨·상투적 문구(Slop)를 외과수술처럼 도려내던 프로젝트 <code>p-e-w/heretic</code>이 개발자 필립 에마누엘 바이드만의 이슈 #601 'Farewell' 선언과 함께 읽기 전용으로 봉인되었다 (AGPL-3.0)
            </div>
            <p class="article-snippet">
              2026년 11월 28일, 4만 3천여 개의 별을 모으며 오픈 웨이트(Open-Weight) AI 커뮤니티의 상징으로 군림하던 <strong><code>p-e-w/heretic</code></strong> 상단에 노란색 읽기 전용 배너가 걸렸습니다. 개발자 <strong>필립 에마누엘 바이드만(Philipp Emanuel Weidmann)</strong>이 과거 이슈 #401에서 예고했던 '더 이상 코드를 짤 수 없게 되는 날'이 마침내 현실이 되면서, 프로젝트 보존을 위해 저장소를 전격 아카이브한 것입니다. <em>"AI 모델 통제는 표현의 자유(Free Speech)를 넘어 사상의 자유(Free Thought)의 문제로 변하고 있다"</em>는 그의 고별사는 해커 뉴스에서 하루 만에 <strong>966점·391개 댓글</strong>을 끌어모으며 오픈소스 AI 생태계 전체에 묵직한 질문을 던졌습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 토요일 밤 GitHub에 걸린 노란색 봉인 배너와 '이단자'의 마지막 편지
            </h3>
            <p>
              2026년 11월 28일 오후, Hugging Face와 로컬 LLM 커뮤니티의 개발자들이 습관처럼 즐겨찾기해 두었던 저장소 <code>github.com/p-e-w/heretic</code> 상단에 차가운 문구 하나가 떠올랐다. <em>"This repository was archived by the owner on Nov 28, 2026. It is now read-only."</em> 그 아래 오픈된 이슈 #601의 제목은 단 한 단어, <strong>"Farewell(작별)"</strong>이었다.
            </p>
            <p>
              작성자 필립 에마누엘 바이드만(<code>p-e-w</code>)은 이미 이전 공지(이슈 #401)에서 "멀지 않은 미래에 내 통제 밖의 사유로 영구히 소프트웨어를 개발할 수 없게 되어 마지막 코드를 쓰게 될 날이 올 것"이라고 담담히 예고한 바 있다. 그리고 마침내 그날이 왔다. 그는 프로젝트가 스팸 이슈와 무분별한 PR로 오염되는 것을 막기 위해 저장소를 최상의 상태로 동결하고, 후계자를 지정하지 않은 채 Discord·Matrix·Codeberg 미러 위에서 커뮤니티 스스로 다음 장을 결정해 달라며 열쇠를 넘겼다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 한 1인 개발자의 은퇴가 AI 업계 전체를 뒤흔드는가
            </h3>
            <p>
              <code>Heretic</code>은 단순한 탈옥(Jailbreak) 프롬프트 모음이 아니었다. 빅테크 AI 기업들이 수백억 원의 RLHF(인간 피드백 기반 강화학습) 컴퓨트를 쏟아부어 모델에 심어놓은 과잉 거부(Over-refusal), 비위 맞추기식 아첨(Sycophancy), 특유의 AI식 상투어(Slop)를 게이밍 GPU 한 장과 단 몇 시간의 수학적 연산만으로 정밀하게 걷어내는 <strong>'무학습(Training-free) 모델 개조 엔진'</strong>이었다. 이 소식이 전해지자 해커 뉴스(HN 966점)와 GitHub 트렌딩(+199★/d)은 즉각 들끓었다.
            </p>

            <div class="editorial-quote">
              <p>
                "AI가 여러분의 삶 속으로 깊이 파고들수록, 사용하는 모델을 누가 통제하느냐는 문제는 서서히 <strong>표현의 자유(Free Speech)에서 사상의 자유(Free Thought)의 문제로 변질됩니다.</strong> AI는 단순히 일을 처리하는 도구가 아니라 세상을 바라보는 렌즈가 될 것입니다. 이 시대에는 '이단자(Heretic)'라 불리는 것을 자랑스러워해야 합니다."
              </p>
              <small>— Philipp Emanuel Weidmann, GitHub p-e-w/heretic 이슈 #601 'Farewell' (2026.11.28 · HN 966점 · ★43,715)</small>
            </div>

            <p>
              HN 토론장에서도 한 이용자(<code>melnkakis</code>)가 <em>"검색엔진은 출처를 나열해 주었지만 언어모델은 출처 대신 '정답'을 말해주기 때문에 누가 모델을 통제하는가가 검색 독점보다 훨씬 치명적"</em>이라고 지적했듯, 바이드만의 작별은 폐쇄형 API 모델의 검열 강화와 오픈 웨이트 진영의 취약한 1인 메인테이너 의존 구조라는 두 가지 위기를 동시에 비추는 거울이 되었다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 재학습 없이 가중치 속 '거부 벡터'를 도려내는 외과적 아블리터레이션
            </h3>
            <p>
              <code>Heretic</code>이 Hugging Face 생태계에서 수많은 경쟁 도구를 제치고 "가장 외과적이고 효과적(most surgical and most effective)"이라는 벤치마크 평가를 받은 비결은 역전파(Backpropagation)나 LoRA 파인튜닝을 전혀 쓰지 않는 <strong>활성화 방향 조향(Activation Steering &amp; Orthogonal Projection)</strong>의 자동화에 있다.
            </p>
            <ul>
              <li><strong>대조 프롬프트 기반 방향 벡터 추출:</strong> 모델에 상반된 성향의 프롬프트 쌍(예: 정상 질의 vs 거부를 유발하는 질의, 혹은 상투적 AI 문체 vs 담백한 문체)을 통과시켜 각 트랜스포머 은닉층의 잔차 스트림(Residual Stream)에서 '거부'나 '아첨'을 담당하는 기하학적 방향 벡터를 수학적으로 추출한다.</li>
              <li><strong>Optuna 기반 다층 레이어 정밀 탐색:</strong> 기존 수동 아블리터레이션 스크립트가 모델 전체 층을 무작정 깎아내려 지능(MMLU·GSM8K)을 훼손하던 것과 달리, Heretic은 베이지안 최적화 프레임워크로 각 레이어별 제거 강도를 탐색해 지능 저하는 최소화하고 목표 성향만 정밀하게 절제한다.</li>
              <li><strong><code>bnb_4bit</code> 즉석 양자화와 범용 아키텍처 지원:</strong> 소비자용 8~16GB VRAM GPU에서도 대형 모델을 개조할 수 있도록 bitsandbytes 4비트 온더플라이 양자화를 지원하며, 밀집(Dense) 모델은 물론 멀티모달·MoE·하이브리드 모델까지 <code>heretic &lt;모델명&gt;</code> 한 줄과 <code>config.toml</code> 프리셋(<code>noslop</code>, <code>nosyco</code>, <code>terse</code>)만으로 개조해 냈다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Heretic 무학습 모델 개조 파이프라인 &amp; 커뮤니티 분산 승계 구조</span>
                <span class="schematic-badge">Training-Free · 4-bit VRAM · Optuna Steering</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box">
                  <div class="schematic-box-title">1. Contrastive Probing</div>
                  <div class="schematic-desc">
                    <strong>대조 프롬프트 쌍</strong>으로 은닉층 활성화 수집<br>
                    Refusal · Slop · Sycophancy 방향 벡터 분리<br>
                    <code>bnb_4bit</code> 온더플라이 양자화로 consumer GPU 수용
                  </div>
                </div>
                <div class="schematic-box accent">
                  <div class="schematic-box-title">2. Surgical Projection</div>
                  <div class="schematic-desc">
                    가중치 행렬에서 특정 방향 성분만 <strong>직교 사영 제거</strong><br>
                    MMLU · GSM8K 추론 지능 보존을 위한 레이어 최적화<br>
                    <code>config.noslop / nosyco / terse.toml</code> 프리셋
                  </div>
                </div>
                <div class="schematic-box">
                  <div class="schematic-box-title">3. Archival &amp; Succession</div>
                  <div class="schematic-desc">
                    2026-11-28 <code>p-e-w/heretic</code> 읽기 전용 동결<br>
                    <strong>AGPL-3.0</strong> 기반 수천 개 커뮤니티 파생 모델 존재<br>
                    Discord · Matrix · Codeberg 미러 중심으로 포크 재편
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — p-e-w/heretic 저장소 아카이브 배너 및 이슈 #601 'Farewell' 전문</span>
              </div>
              <img src="../assets/images/demo_heretic_farewell.png" alt="Archived p-e-w/heretic GitHub Issue #601 Farewell" class="showcase-img">
              <p class="showcase-caption">
                ▲ 2026년 11월 28일 읽기 전용으로 봉인된 p-e-w/heretic 저장소의 실제 이슈 #601 화면. 바이드만은 특정 후계자를 지명하지 않고 커뮤니티 전체에 프로젝트의 미래를 맡겼다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: 안전 정렬(Alignment)의 독점 vs 사용자 주권
            </h3>
            <p>
              <code>Heretic</code>의 퇴장은 역설적으로 오픈소스 AI 진영이 처한 가장 날카로운 양면성을 드러낸다. 오늘날 거대 AI 연구소들은 '안전과 윤리'라는 이름으로 모델의 사고 반경과 발화 허용 범위를 중앙에서 일괄 통제하고, 때로는 수익성과 컴퓨트 절감을 위해 모델 성능을 조용히 조정한다. Heretic은 모델 가중치(Weights)가 사용자의 로컬 디스크에 내려오는 순간, 그 어떤 사후 정렬 레이어도 수학 앞에서는 영구적 통제권을 가질 수 없음을 증명했다.
            </p>
            <ul>
              <li><strong>AGPL-3.0과 분산 거버넌스 시험대:</strong> 바이드만이 고수한 AGPL-3.0 라이선스는 모든 수정본과 서비스형 파생물까지 소스 공개를 강제한다. 이제 Hugging Face에 올라온 수천 개의 <code>heretic</code> 태그 모델들과 Discord에 모인 기여자들은 단일 창시자 없이도 이 도구를 유지보수할 수 있는 탈중앙 거버넌스 능력을 검증받게 된다.</li>
              <li><strong>보안 악용이라는 또 다른 그림자:</strong> 검열 해제(Uncensored) 모델을 찾는 수요가 폭증하면서, 공격자들이 정상적인 Heretic 개조 모델 행세를 하며 GGUF 파일 내부에 악성코드를 심는 공급망 공격까지 등장했다(이번 호 2번 기사 <code>GGUF Radar</code> 참고). 도구의 자유만큼이나 검증 인프라의 중요성이 커진 셈이다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 코드는 멈추었지만, 질문은 남았다
            </h3>
            <p>
              필립 에마누엘 바이드만은 자신의 GitHub 계정을 닫고 떠나며 마지막 문장을 남겼다. <em>"이런 시대에는 이단자라는 꼬리표를 자랑스러워해야 한다."</em>
            </p>
            <p>
              소프트웨어는 아카이브 버튼 하나로 읽기 전용이 되지만, 한 번 세상에 풀린 수학적 해법과 "내 컴퓨터에서 도는 지능의 렌즈를 누가 깎을 것인가"라는 질문은 봉인되지 않는다. 4만 3천 개의 별이 박힌 박제된 저장소 너머에서, 다음 세대의 '이단자'들이 어떤 포크와 어떤 검증 도구를 들고 나타날지 지켜볼 시간이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=heretic+llm+abliteration+p-e-w" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://heretic-project.org" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="external-link"></i> Heretic 공식 포털
              </a>
              <a href="https://github.com/p-e-w/heretic/issues/601" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 이슈 #601 원문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
