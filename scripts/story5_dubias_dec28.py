# -*- coding: utf-8 -*-
# Story 5: Ikaleio/dubias

STORY_5_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 5] Ikaleio/dubias                                   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_dubias_dec28.jpg" alt="Dubias LLM API Fingerprinting Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="fingerprint" style="width:12px;height:12px;"></i> AI FORENSICS #5</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 주간 +★2,842 (총 ★8,058 · MIT) · Web + CLI + 4 SDKs</span>
              <span class="platform-tag">TypeScript (Bun) + Rust + Go + Python</span>
              <span class="platform-tag">Ikaleio / dubias</span>
            </div>

            <h2 class="article-headline">
              "API 뒤에 숨긴 모델 바꿔치기·양자화 꼼수를 300개 무작위 정수로 적발한다" : 숫자 분포 편향으로 LLM 정체를 판별하는 지문 탐지기 <code>Dubias</code>
            </h2>
            <p class="article-snippet">
              "비싼 프런티어 모델 요금을 받으면서 실제로는 싼 모델이나 과도하게 양자화된 모델로 몰래 라우팅하는 것 아닌가?"라는 개발자들의 의심이 해커뉴스를 뒤덮은 이번 주, <strong><code>Ikaleio/dubias</code></strong>가 <strong>주간 +2,842스타</strong>(누적 ★8,058)를 기록하며 급부상했습니다. 모델에게 1~355 사이 정수 300개를 무작위로 뽑아 보게 하는 단순한 테스트만으로 모델별 고유 지문을 대조·판별합니다.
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
              <i data-lucide="flame"></i> 1. 리드: "분명 똑같은 모델 이름을 호출했는데, 왜 오늘따라 코딩 실력이 반 토막 났지?"
            </h3>
            <p>
              이번 주 해커뉴스(Hacker News)와 레딧 AI 커뮤니티는 유난히 날 선 폭로와 의혹으로 들끓었다. "OpenAI도 모델 성능을 은근슬쩍 너프(Nerf)하고 있다(575점)"는 토로와 "Anthropic Opus 5.6의 동작이 어딘가 달라졌다"는 경고 스레드가 잇따라 수백 표를 받으며, 클라우드 LLM API의 '블랙박스 라우팅'에 대한 개발자들의 불신이 극에 달했다. API 엔드포인트에 <code>model: "frontier-x"</code>라고 적어 보낸다고 해서, 서버 뒤에서 정말 그 모델이 정직하게 응답했는지는 아무도 검증할 수 없기 때문이다.
            </p>
            <p>
              바로 이 불신의 한복판에서 <strong><code>Ikaleio/dubias</code></strong>(패키지명 <code>lmfpd</code> · 웹 탐지기 <code>lm.ikale.io</code>)가 주간 트렌딩 +2,842스타를 쓸어 담으며 폭발했다. 거대한 벤치마크 문제집을 풀게 하거나 수십만 원의 토큰을 태울 필요도 없다. <code>Dubias</code>는 그저 대상 API 모델에게 <strong>"1부터 355 사이의 정수 약 300개를 머릿속에 떠오르는 대로 무작위로 나열해 보라"</strong>고 요청한 뒤, 그 숫자 배열에 숨겨진 미세한 통계적 습관을 7.3MB 레퍼런스 지문 은행과 대조해 실제로 누가 대답했는지 랭킹을 매긴다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>API 제공자는 한 모델을 광고하면서 실제로는 다른 모델로 요청을 라우팅할 수 있다. Dubias는 모델에게 1에서 355 사이의 정수 약 300개를 떠올리는 대로 나열하게 한다. 무작위로 고르라고 해도 각 모델은 특정 숫자, 구간, 마지막 자릿수를 편애하는 경향이 있다.</strong>"
              </p>
              <small>— Ikaleio/dubias 공식 소개 및 <code>lm.ikale.io</code> 지문 탐지 원리</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 인간도 못 속이는 '무작위 숫자 편향'이 LLM의 주민등록증이 되었는가
            </h3>
            <p>
              거대 언어 모델이 학습 데이터와 사후 학습(RLHF/Post-training)을 거치면서 형성하는 가중치 지형은 모델 패밀리(GPT, Claude, Gemini, Grok, Qwen, DeepSeek)와 세부 버전, 심지어 추론 노력(Reasoning Effort)이나 양자화 수준에 따라 고유한 '무의식적 숫자 버릇'을 남긴다. 인간에게 1~100 중 아무 숫자나 고르라면 '7'이나 '73'에 몰리는 것처럼, 특정 LLM은 200대 초반 소수를 유독 자주 뱉거나 끝자리가 3·7인 숫자를 편애하는 분포 곡선을 그린다.
            </p>
            <p>
              더 놀라운 점은 실행 접근성이다. API 키를 입력하기 껄끄러우면 <code>lm.ikale.io</code>의 <strong>Manual 모드</strong>에 프롬프트 답변만 복사·붙여넣기해도 바로 판별할 수 있고, <code>npx lmfpd@latest</code> CLI는 OpenAI Responses·Chat Completions·Anthropic Messages(SSE 스트리밍)뿐 아니라 로컬 <code>codex</code> CLI(<code>--codex-cli</code>)까지 API 키 없이 직접 검사한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 300-정수 스펙트럼 · 3라운드 신뢰도 보정 · <code>--tokenizer</code> 2중 프로브
            </h3>
            <p>
              <code>Ikaleio/dubias</code>(원 알고리즘 아이디어는 <code>xqy2006/ModelTrace</code>에서 출발)는 단순한 장난감이 아니라 TypeScript·Rust·Go·Python 4개 언어 SDK가 동일한 수학적 채점기를 공유하도록 정밀하게 설계되었다:
            </p>
            <ul>
              <li><strong>1) 최소 80개·55% 커버리지 검증 &amp; 3라운드 보정:</strong> 한 번의 응답에서 최소 80개 이상, 요청 개수(300개)의 55%(165개) 이상 유효한 정수가 추출되어야 채점에 들어간다. 1~2라운드만으로도 후보 모델 순위를 뽑아내며, 3라운드를 모두 돌면 보정된 신뢰도(Confidence) 추정치까지 함께 산출한다.</li>
              <li><strong>2) 선택형 <code>--tokenizer</code> 2중 교차 검증:</strong> <code>--tokenizer</code> 옵션을 켜면 <code>Dubias</code>가 약 12개의 짧은 추가 요청을 보내 API 응답의 <code>usage</code> 필드에 찍힌 토큰 카운트 패턴을 추출한다. 많은 모델이 토크나이저를 공유하긴 하지만, 전혀 다른 토크나이저를 쓰는 이종 모델(예: Claude와 GPT, Qwen과 DeepSeek) 간의 바꿔치기를 1차로 확실히 걸러내는 보조 증거 역할을 한다.</li>
              <li><strong>3) 7.3MB 레퍼런스 은행 &amp; 커스텀 등록(<code>fpd enroll</code>):</strong> 최초 로드 시 약 7.3MB의 검증된 모델 지문 데이터를 캐시하며, 12월 27일에도 OpenRouter·Tencent FP8에서 수집한 <code>HY4.1 Flash</code> 고강도 추론 프로파일이 즉시 등록됐다. 또한 자체 파인튜닝 모델이나 프라이빗 엔드포인트를 위해 <code>fpd sample</code>·<code>fpd enroll</code>·<code>fpd retrain</code> 오프라인 파이프라인과 셀프호스팅 Cloudflare Worker 프록시 배포까지 제공한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Dubias (lmfpd) 2중 API 모델 지문 판별 &amp; 신뢰도 보정 파이프라인</span>
                <span class="schematic-badge">300 Integers (1~355) · 7.3MB Reference Bank · 4-Lang SDK</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Dual Probing (SSE / Manual)</div>
                  <div class="schematic-desc">
                    <strong>1~355 무작위 정수 300개 요청 (×3)</strong><br>
                    최소 165개(55%) 유효 정수 추출<br>
                    선택: 12회 <code>--tokenizer</code> 토큰 카운트 측정
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Statistical Habit Matching</div>
                  <div class="schematic-desc">
                    <strong>수치 빈도·구간·끝자리 분포 대조</strong><br>
                    7.3MB 캐시 레퍼런스 뱅크 스코어링<br>
                    (GPT · Claude · Gemini · Qwen · DeepSeek)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Calibrated Audit &amp; Custom Enroll</div>
                  <div class="schematic-desc">
                    <strong>후보 모델 순위 &amp; 신뢰도 리포트</strong><br>
                    TS / Rust / Go / Python SDK 동일 결과<br>
                    <code>fpd enroll</code>·<code>retrain</code> 오프라인 확장
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="search-check" class="showcase-icon"></i>
                <span class="showcase-title">공식 웹 탐지기 &amp; 레퍼런스 지문 콘솔 — lm.ikale.io</span>
              </div>
              <img src="../assets/images/demo_dubias_dec28.png" alt="Dubias web model fingerprint detector lm.ikale.io" class="showcase-img">
              <p class="showcase-caption">
                ▲ lm.ikale.io 공식 웹 탐지기 화면. API 키를 연결하거나 수동 응답을 붙여넣기만 하면 모델이 생성한 무작위 정수 분포를 분석해 가장 유사한 실제 모델 후보와 신뢰도, 토크나이저 일치 여부를 즉시 시각화한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 신뢰 검증의 한계: 확률적 감사 도구로서의 정직한 고지
            </h3>
            <p>
              서드파티 LLM 리셀러나 멀티 모델 라우팅 게이트웨이가 우후죽순 생겨나는 시장에서, API 호출자가 모델의 진짜 정체를 검증할 독립적인 수단이 없다는 점은 심각한 정보 비대칭이었다. <code>Dubias</code>는 단 몇 센트어치의 토큰만으로 엔터프라이즈·개발자가 상시 감사 루프를 돌릴 수 있게 해 준다.
            </p>
            <ul>
              <li><strong>확률적 증거와 면책 조항의 엄밀함:</strong> <code>Dubias</code> 팀은 문서 최상단에 중요한 한계를 못 박아 두었다. 이 도구는 <em>레퍼런스 라이브러리에 등록된 모델들 사이에서만</em> 순위를 매기므로 실제 모델이 라이브러리에 없다면 다른 모델이 1등으로 뜰 수 있고, 점수와 신뢰도만으로 법적 '단일 증명'을 삼아서는 안 되며 동일한 요청 설정으로 여러 라운드를 돌려 다른 정황과 교차 검증해야 한다고 명시한다.</li>
              <li><strong>MIT 공개 및 자체 프록시 보안:</strong> 웹 프록시가 API 키를 엿볼까 우려하는 사용자를 위해 CORS 직접 연결(Direct) 모드와 원클릭 자체 Cloudflare Worker 프록시 배포를 함께 열어 두었다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "신뢰하되 검증하라" — AI API 시대의 리트머스 시험지
            </h3>
            <p>
              상용 모델의 파라미터와 라우팅은 영업 비밀이라는 장막 뒤에 가려져 있지만, 가중치가 내뿜는 통계적 체취까지 완전히 지울 수는 없다. 300개의 평범한 정수가 블랙박스 API의 가면을 벗기는 디지털 지문이 된 것이다.
            </p>
            <p>
              <strong><code>Dubias</code></strong>가 우리에게 건네는 리트머스 시험지는 묻는다: 당신이 매달 비싼 돈을 내고 호출하는 그 API 엔드포인트 뒤에는, 정말로 당신이 주문한 그 모델이 앉아 있는가?
            </p>

            <div class="project-links">
              <a href="https://lm.ikale.io" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> Dubias 웹 탐지기 실행
              </a>
              <a href="https://www.youtube.com/results?search_query=dubias+lmfpd+llm+fingerprint+detector" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/Ikaleio/dubias" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
