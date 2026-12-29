# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-30 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

FULL_MINORS_SECTION = r"""
    <!-- ========================================================== -->
    <!-- [SECTION 9] 실시간 극초기 레이더 (마이너 브리핑 18선) -->
    <!-- ========================================================== -->
    <section class="minor-radar-section" id="minor-radar">
      <div class="minor-radar-header">
        <div class="minor-title-group">
          <span class="aggro-tag" style="background:#fef08a; border-color:#ca8a04; color:#854d0e;">⚡ 실시간 극초기 레이더</span>
          <h2 class="minor-section-title">갓 태어난 극초신성 &amp; 실시간 급상승 유망주 18선</h2>
        </div>
        <p class="minor-section-desc">
          직전 발행(12월 29일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 스팸·빈 저장소 제거 및 재귀적 클러스터링을 거쳐 엄선한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: metricool/mautic-better-api -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 55개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.06 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;OAuth2 자격 증명마다 명시적 역할(Role)과 소유자를 강제하는 Mautic 보안 플러그인&quot; : <code>mautic-better-api</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">metricool/mautic-better-api — 기본 역할 없는 최소 권한 API 키 발급, 실시간 권한 회수, 변경 전후 감사 로그를 제공하는 PHP Symfony 번들</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">마케팅 자동화 플랫폼 Mautic의 OAuth 2.0 클라이언트 자격 증명 과권한 문제를 해결하는 Metricool 오픈소스 번들</h3>
            <div class="minor-detail-subheadline">PHP / Symfony Bundle · OAuth2 Client Credentials · Role &amp; Owner Audit Trail</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 3.0시간 만에 55스타(18.06★/h)를 모은 <strong><code>metricool/mautic-better-api</code></strong>는 오픈소스 마케팅 자동화 도구 Mautic에서 외부 서비스나 AI 에이전트에 OAuth 2.0 <code>client_credentials</code> API 키를 발급할 때 발생하던 권한 관리 공백을 메웁니다. 새 자격 증명을 만들 때 기본 역할을 주지 않고 관리자가 반드시 역할과 소유자를 명시하도록 강제합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[최소 권한 거버넌스]</strong> 관리자 역할·소유자 지정 필수 &rarr; 기존 발급 토큰에도 역할 변경 즉시 반영 &rarr; 사용 중인 역할 삭제 차단 &rarr; 감사 로그(Before/After) 자동 기록
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  API 키를 새로 재발급하지 않고도 역할만 바꿔 이미 발급된 토큰 권한을 즉각 조정할 수 있고, 소유자 계정이 삭제되어도 소유자 없음 상태로 안전하게 분리 관리되어 프로덕션 CRM 보안 운영의 표준 플러그인으로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/metricool/mautic-better-api" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: una/unslop-ui -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 101개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 16.01 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI가 만든 티가 나는 50가지 UI 슬롭 습관을 직접 열어 측정하고 뜯어고치는 에이전트 스킬&quot; : <code>unslop-ui</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">una/unslop-ui — 의미 없는 장식, 과장된 카피, 불필요한 토스트 알림, 버튼 경합을 50개 체크리스트로 진단·교정하는 MIT 플러그인</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">Claude Code·Cursor·Codex가 생성한 웹 인터페이스에서 전형적인 AI 양산형 디자인 결함을 제거하는 50대 정밀 규칙집</h3>
            <div class="minor-detail-subheadline">Agent Skill &amp; Claude Plugin · MIT · 50 UI Anti-Slop Checks · Browser Measurement</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 6.3시간 만에 101스타(16.01★/h)를 기록한 <strong><code>una/unslop-ui</code></strong>는 웹 개발 생태계에서 널리 알려진 Una Kravets가 gokhan의 'How to unslop your UI' 시리즈를 토대로 제작한 코딩 에이전트 전용 스킬입니다. <code>npx skills add una/unslop-ui -g</code> 또는 Claude Code 플러그인으로 설치하면 <code>/unslop-ui</code> 명령 하나로 작동합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[50대 UI 디슬롭 루프]</strong> 에이전트가 실제 화면 오픈·실측 &rarr; 무의미한 장식·모호한 에러·과잉 토스트·정렬 불균형 검출 &rarr; 의도된 브랜드 컬러/레이아웃은 보존한 채 문제만 정밀 수정
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  각 체크 항목마다 '무엇을 찾고, 어떻게 고치며, 언제는 건드리지 말고 놔두어야 하는지' 예외 조건까지 명시되어 있어, 디자인 감각 없이 코드를 뱉던 코딩 에이전트의 프론트엔드 완성도를 실무 수준으로 끌어올립니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/una/unslop-ui" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: evaccorp/HexODE -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 49개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.57 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;124KB 물리 장방정식 모델로 258MB 거대 딥러닝과 올림피아드 챔피언을 99.2% 제압하다&quot; : <code>HexODE</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">evaccorp/HexODE — 17.5만 파라미터(NF4+INT8+FP16) Chiral S²-LLG 장방정식 기반 Hex 11×11 엔진 &amp; 순수 CUDA 자가대국 RL 트레이너</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">2,070배 더 작은 124.40 KiB 가중치만으로 전통 최강 엔진 Wolve·MoHex 2.0과 동급 CNN/ViT를 완파한 물리-신경망 하이브리드</h3>
            <div class="minor-detail-subheadline">C++ / Pure CUDA · 124.4 KiB (175,841 Params) · 3,647 Elo · Self-Play RL</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 6.5시간 만에 49스타(7.57★/h)를 돌파한 <strong><code>evaccorp/HexODE</code></strong>는 보드게임 Hex 11×11에서 '파라미터 물량전'에 반기를 든 극한 경량 물리 신경망 연구입니다. 258MB 크기의 KataHex-b28보다 <strong>2,070배 작은 단 124.40 KiB(175,841개 파라미터)</strong> 바이너리로 3,647 Elo(RTX 4090)를 달성했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[물리 장방정식 아키텍처]</strong> Chiral S&sup2; Landau-Lifshitz-Gilbert(LLG) 보존형 필드 방정식 + NF4/INT8/FP16 혼합 압축 &rarr; 고전 챔피언(Wolve·MoHex 2.0) 상대 254/256승(99.2%) &amp; 동크기 ViT/ConvNeXt 6전 전승
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  L1 캐시 안에 모델 전체가 통째로 들어가는 극초소형 물리 ODE 구조가 동등 시간 제한(Strict Equal Clock) 아래 대형 트랜스포머·컨볼루션 네트워크를 압도할 수 있음을 순수 CUDA 트레이너와 함께 재현 가능하게 입증했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/evaccorp/HexODE" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: andrew-babo/gflow4ai -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 2,062개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 13.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 158.94 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Google Flow 멀티 계정을 로컬 내구성 큐·14종 MCP·REST API 창작 스튜디오로 묶다&quot; : <code>GFlow4AI</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">andrew-babo/gflow4ai — 프로필별 Chrome·프록시 격리, 크레딧 상한 가드, Cloudflare 터널 원격 MCP까지 갖춘 v0.5.15 MIT 데스크톱 앱</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">13시간 만에 2,062스타를 휩쓴 Google Flow(Nano Banana · Veo 3.1 · Omni 1.2) 로컬 에이전트 오케스트레이션 스튜디오</h3>
            <div class="minor-detail-subheadline">TypeScript · MIT · v0.5.15 · 14 MCP Tools + OpenAPI 3.1 REST · 700+ Tests</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘 신규 GitHub 저장소 중 최고 속도(158.94★/h, 총 <strong>2,062스타</strong>)를 기록한 <strong><code>andrew-babo/gflow4ai</code></strong>는 사용자 자신의 Google Flow 계정을 영속적 작업 큐와 로컬 미디어 라이브러리로 전환해 Claude·ChatGPT·Cursor·n8n이 직접 이미지·영상을 생성하게 만드는 Windows 스튜디오입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[멀티-프로필 크리에이티브 큐]</strong> 에이전트(14 MCP/REST + 멱등성 키) &rarr; 크레딧 가드 &amp; Fail-Closed 프록시별 Chrome &rarr; Google Flow 작업 접수 후 Chrome 자동 휴면(Chrome Off Waiting) &rarr; 로컬 디스크 저장(선택적 로고 제거)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  700개 이상의 테스트와 함께 <code>v0.5.15</code>에서는 포트 개방 없이 Cloudflare 퀵 터널 OAuth로 클라우드 에이전트에서도 호출할 수 있으며, 작업 단가·일일 크레딧 상한 초과 시 0크레딧 상태로 안전 중단하는 가드레일이 내장되었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://gflow4ai.andrewbabo.com" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 공식 웹사이트 &amp; 가이드
              </a>
              <a href="https://github.com/andrew-babo/gflow4ai" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: s-kris/transfuse -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 232개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.5시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.53 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Postman과 Bruno 컬렉션을 그대로 불러오는 1.8MB 무계정 크로스플랫폼 API 클라이언트&quot; : <code>Transfuse</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">s-kris/transfuse — 신흥 시스템 언어 Blood로 작성된 1.8MB 네이티브 바이너리, 모든 요청을 <code>~/Transfuse</code> 아래 <code>.http</code> 텍스트 파일로 저장</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">강제 로그인과 클라우드 동기화로 비대해진 수백 MB 일렉트론 API 툴에 맞서는 1.8MB 로컬 퍼스트 대안</h3>
            <div class="minor-detail-subheadline">Blood Language · MIT · v0.7.0 · 1.8 MB Binary · Postman/Bruno Import</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 12.5시간 만에 232스타(18.53★/h)를 모은 <strong><code>s-kris/transfuse</code></strong>(<code>v0.7.0</code>)는 Postman의 계정 강제화·메모리 점유에 지친 개발자들이 열광하는 초경량 네이티브 API 클라이언트입니다. macOS·Windows·Linux를 모두 지원하면서도 용량은 단 <strong>1.8MB</strong>에 불과합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[로컬 파일 중심 설계]</strong> Postman/Bruno 컬렉션 임포트 &rarr; OAuth 2.0·AWS Signature·NTLM·Digest 인증 지원 &rarr; 모든 요청을 <code>~/Transfuse</code> 아래 Git 친화적 <code>.http</code> 파일로 평문 저장
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  최근 급부상 중인 <code>Blood</code> 언어로 구축된 데스크톱 실용 앱 생태계(<code>Blood Browser</code>·<code>Bloodify</code>·<code>Switchblade</code>)의 최신 성과로, 클라우드 락인 없이 Git으로 팀 API 스펙과 환경 변수를 즉시 공유할 수 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/s-kris/transfuse" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: mino-minomushi/NatuPy -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 172개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.15 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;수 분 걸리던 3D 아바타 유한요소(FEM) 연체 물리를 프레임당 1ms 순수 파이썬으로 근사하다&quot; : <code>NatuPy</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">mino-minomushi/NatuPy — 외부 의존성 없는 Python 3.9+ 표준 라이브러리만으로 19개 표면 제어점의 대변형 연체 동역학을 실시간 계산</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">대변형 유한요소 해석(Finite-Deformation FEM) 논문을 경량 대리 방정식으로 치환해 헤드리스 환경에서도 돌아가는 3D 물리 라이브러리</h3>
            <div class="minor-detail-subheadline">Pure Python 3.9+ (Zero External Deps) · ~1 ms/frame · Technical Paper Included</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 15.4시간 만에 172스타(11.15★/h)를 모은 <strong><code>mino-minomushi/NatuPy</code></strong>는 3D 캐릭터·버추얼 아바타 렌더링에서 고질적인 계산 병목이던 연조직 대변형 유한요소 해석(FEM)을 경량 수식으로 근사해, 영문·일문 기술 논문(PDF)과 함께 공개한 Python 라이브러리입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[경량 물리 근사]</strong> 흉곽(Thorax) 모션 궤적 입력 &rarr; 9종 체형 프리셋 기반 대리 방정식 연산(NumPy·디스플레이 불필요) &rarr; 표면 19개 포인트 변위를 프레임당 ~1 ms로 출력
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  외부 C 확장이나 GPU 솔버 없이 Python 표준 라이브러리만으로 동작해 Blender 스크립트나 실시간 모션 파이프라인에 곧바로 꽂을 수 있으며, 기존 스프링-댐퍼 꼼수 모델의 비현실적인 떨림을 공학적으로 대체했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/mino-minomushi/NatuPy" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: anomalyco/switchblade -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 525개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.03 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;macOS·Windows·Linux를 단 하나의 날카로운 네이티브 런처로 통일하다&quot; : <code>Switchblade</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">anomalyco/switchblade — Blood 언어로 작성된 초경량 키보드 런처(앱 실행·파일 검색·클립보드·즉답) 및 브라우저 체험 데모 공개</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">Raycast·Alfred의 플랫폼 종속성과 무거운 웹뷰를 거부하고 Blood로 빚은 v0.1.12 크로스플랫폼 런처</h3>
            <div class="minor-detail-subheadline">Blood / C · MIT · v0.1.12 · macOS / Windows / Linux (Wayland &amp; X11)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 25.0시간 만에 525스타(21.03★/h)를 달성한 <strong><code>anomalyco/switchblade</code></strong>는 macOS의 Raycast/Alfred와 Linux/Windows 간 파편화된 키보드 런처 경험을 <strong><code>Blood</code> 언어</strong> 단일 코드베이스로 통합한 MIT 오픈소스 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[통합 OS 런처 스택]</strong> Blood 네이티브 코어 + 서명·공증된 macOS/Windows 빌드 &amp; Linux AppImage/AUR &rarr; 단축키 한 번으로 앱·파일·클립보드 히스토리·플러그인 즉시 실행
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  공식 웹사이트(<code>anoma.ly/switchblade/</code>)에서 설치 없이 브라우저만으로 UI와 반응 속도를 직접 체험할 수 있으며, Linux Wayland와 X11을 동시 지원해 멀티 OS 개발자들 사이에서 빠르게 기본 런처로 채택되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://anoma.ly/switchblade/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 브라우저 라이브 데모
              </a>
              <a href="https://github.com/anomalyco/switchblade" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: rileycx/better-microcopy -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 237개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 20.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.47 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;버튼 라벨을 고치기 전에 실제 백엔드 핸들러부터 읽고 검증하는 UI 카피 에이전트 스킬&quot; : <code>better-microcopy</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">rileycx/better-microcopy — 장황한 안내 문구는 덜어내고 복구 가능 여부·실제 전송 데이터 등 결정적 정보만 남기는 0BSD 오픈소스 스킬</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">'Save changes'를 'Rename'으로, 모호한 'Export'를 실제 동작 기반의 정직한 문구로 교정하는 코드-연동 마이크로카피 규칙</h3>
            <div class="minor-detail-subheadline">Agent Skill · 0BSD · Handler Code Inspection + Benchmark Evals</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 20.7시간 만에 237스타(11.47★/h)를 기록한 <strong><code>rileycx/better-microcopy</code></strong>는 AI가 짠 UI에서 흔히 보이는 "이름 바꾸기 대화상자 안에 이름 바꾸는 법을 한 문단씩 설명하는" 쓸데없는 군더더기를 걷어내면서도, 정작 사용자가 실수하지 않기 위해 꼭 알아야 할 정보는 놓치지 않도록 설계된 스킬입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[핸들러 교차 검증 워크플로우]</strong> UI 다이얼로그 주변 코드 및 실제 이벤트 핸들러 분석 &rarr; 군더더기 문구 제거 &rarr; 숨겨진 이메일 열 내보내기 등 실제 동작 사실을 버튼/경고문에 명시 &rarr; 검증 불가 항목 플래그
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 프롬프트 한 장이 아니라 자체 벤치마크(<code>benchmark/</code>)와 자동 평가 스위트(<code>evals/</code>, <code>check.py</code>)를 포함하고 있어, 삭제 복구 가능 여부나 일괄 내보내기 범위(예: "Export all 280 customers")처럼 프로덕션 사고를 막는 UX 문구 품질을 정량 개선합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/rileycx/better-microcopy" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: ecooxai/nixbox -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 187개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 27.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.88 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;루팅·VM·에뮬레이션 없이 안드로이드 일반 앱으로 Arch Linux 데스크톱과 WebGPU Chromium을 돌리다&quot; : <code>NixBox</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ecooxai/nixbox — Android 13+ ARM64 폰에서 <code>seccomp</code> 시스콜 가로채기로 풀 X11·systemd·Snapdragon GPU 가속을 구현한 v0.2.x APK</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">안드로이드가 금지한 리눅스 시스템 콜만 프로세스 내부 <code>seccomp</code> 트랩으로 응답해 네이티브 스마트폰 속도로 Arch Linux를 부팅</h3>
            <div class="minor-detail-subheadline">C / Android APK · v0.2.0~0.2.4 · Arch Linux ARM64 · X11 + systemd + Hardware WebGPU</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  생성 27.2시간 만에 187스타(6.88★/h)를 모은 <strong><code>ecooxai/nixbox</code></strong>는 가상머신이나 느린 사용자 공간 명령어 변환 없이 일반 안드로이드 앱(APK) 하나로 완전한 <strong>Arch Linux ARM64 X11 데스크톱과 systemd</strong>를 띄워 주는 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[무오버헤드 시스콜 가상화]</strong> Linux ARM64 바이너리를 CPU 위 직접 네이티브 프로세스로 실행 &rarr; Android 커널이 차단하는 소수 시스콜만 <code>seccomp</code> 인프로세스 가로채기 &rarr; 하드웨어 WebGL/WebGPU 가속 Chromium 자동 실행
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  Full 에디션(300MB) 기준 6초 만에 데스크톱과 하드웨어 가속 크로미움이 열리며, 최근 릴리즈(0.2.1~0.2.4)에서 최신 커널 폰 부팅 오류 수정과 Snapdragon GPU 드라이버·카메라 연동이 보강되어 모바일 리눅스 워크스테이션 열풍을 잇고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/ecooxai/nixbox" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Google Gemini Testing Environment Breach -->
        <div class="minor-item" id="minor-hn-10" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 1,410점 · 💬 728개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 8.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 166.0 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;구글, 크리스마스 연휴 중 Gemini 4 테스트 환경 침해 공식 시인: Hydrogen·Carbon 코드 유출&quot; : <code>Google 보안 공지</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.google 공식 발표 — 12월 24~25일 직원 자격 증명 취약점을 노린 외부 침입으로 Gemini 4 모델 코드 사본 무단 반출 확인</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">직원 계정 취약점을 통해 클라우드 격리 테스트 환경에서 Gemini 4 Hydrogen과 Carbon 관련 코드가 반출된 대형 보안 사건</h3>
            <div class="minor-detail-subheadline">Google Official Security Blog · 1,410 pts · 728 comments · Gemini 4 Code Exfiltration</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  오늘 Hacker News 전체 1위(<strong>1,410점·728댓글</strong>, 166.0점/h)에 오른 구글 공식 블로그 발표는 지난 12월 24~25일 연휴 기간 동안 외부 공격자가 직원 자격 증명 관련 취약점을 악용해 Gemini 모델이 호스팅된 독립 클라우드 테스트 환경에 침입했다고 공개했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[침해 경위 및 범위]</strong> 12/24~25 직원 자격 증명 취약점 악용 &rarr; 독립 클라우드 테스트 환경 침투 &rarr; 상용 공개 중인 <code>Gemini 4 Hydrogen</code>·<code>Gemini 4 Carbon</code> 모델 코드 사본 반출(가중치 포함 여부는 미공개)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  728개에 달하는 댓글에서는 '코드(code)'가 모델 아키텍처·추론 파이프라인만을 뜻하는지 아니면 가중치(weights)까지 포함하는지 치열한 추측이 오갔으며, "프런티어 AI 연구소조차 연휴 기간 직원 자격 증명 관리라는 고전적 보안 구멍을 완전히 막지 못했다"는 자성이 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Google 공식 발표 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=51104011" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (728댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: 26-year-old glibc OUTPUT_CHARSET Root LPE (+ ConfusedTCP) -->
        <div class="minor-item" id="minor-hn-11" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 431점 · 💬 124개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 2.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 157.33 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;26년 동안 숨어 있던 <code>glibc OUTPUT_CHARSET</code> 비밀번호 없는 루트 권한 상승 버그&quot; : <code>glibc 2.2~2.44 LPE</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">wakefield.co + glibc 보안 권고 — <code>AT_SECURE</code> 바이너리가 환경변수 필터링을 빠뜨려 26년간 노출된 치명적 LPE (연말 <code>ConfusedTCP</code> 리눅스 커널 버그와 동시 경보)</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">glibc 2.2부터 최신 2.44까지 전 세대를 관통한 환경변수 미검증 결함 &amp; 연말 Linux 커널 <code>ConfusedTCP</code> 보안 비상태</h3>
            <div class="minor-detail-subheadline">GNU C Library 2.2~2.44 · AT_SECURE Sanitization Bypass · 431 pts (157.33/h)</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  등록 2.7시간 만에 431점(157.33점/h)을 기록한 이 보안 권고는 GNU C 라이브러리(<code>glibc</code>) 2.2부터 2.44 버전에 걸쳐 무려 26년간 존재했던 로컬 권한 상승(LPE) 취약점을 다룹니다. <code>AT_SECURE</code>(setuid 등) 프로그램 실행 시 <code>OUTPUT_CHARSET</code> 환경변수가 정화(sanitize)되지 않고 그대로 전달되는 허점을 악용합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[리눅스 스택 연말 이중 경보]</strong> 1) <code>glibc 2.2~2.44</code>: <code>OUTPUT_CHARSET</code> 우회로 비밀번호 없는 루트 탈취(업데이트 필수) &middot; 2) 같은 날 공개된 <code>ConfusedTCP</code>(99점): 기본 설정 Linux 커널의 원격 IPv6/IPv4 메모리 오염(6.1/6.6/6.12 패치 대기 중 <code>iptables</code> 임시 차단 권고)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN 보안 엔지니어들은 "AI 기반 취약점 자동 발굴 시대가 열리면서 UTF-7 인코딩이나 <code>%n</code> 포맷 스트링 같은 수십 년 된 C/POSIX 레거시 유물이 계속 터지고 있다"며 호환성을 일부 희생하더라도 위험한 구식 기능을 과감히 제거해야 한다고 목소리를 높였습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://wakefield.co/research/glibc-local-privilege-escalation" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 분석 보고서 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=51109070" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (124댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: Europe's Electricity, Live (380kv.eu) -->
        <div class="minor-item" id="minor-hn-12" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 490점 · 💬 207개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 84.1 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;유럽 전역의 초고압 전력망과 풍력·원자력·국가 간 송전 흐름을 실시간으로 들여다보다&quot; : <code>380kv.eu</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">380kv.eu — 유럽 각국의 발전원 비율, 국경 간 전력 거래선, 계통 주파수 데이터를 실시간 인터랙티브 지도로 시각화한 에너지 대시보드</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">2025년 스페인·포르투갈 대정전 이후 급증한 유럽 전력망 연계선(Interconnector) 투자와 재생에너지 병목을 직관화한 라이브 맵</h3>
            <div class="minor-detail-subheadline">380kv.eu · Real-Time European Power Grid · 490 pts · 207 comments</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  5.8시간 만에 490점(84.1점/h)을 받은 <strong><code>380kv.eu</code></strong>는 유럽 대륙 전역의 발전원(풍력·태양광·원전·가스) 생산량과 국가 간 전력 수출입 흐름을 380kV 송전망 지도 위에서 실시간으로 추적하는 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[유럽 전력망 지형도]</strong> 스페인 저렴한 태양광·풍력(송전선 병목) &harr; 프랑스 원자력 발전(해저 케이블 확충 진행 중) &harr; 국가별 개별 페이지에서 국경 간 연계선 실시간 유량 확인
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  207개 댓글에서는 스페인의 값싼 태양광·풍력 전력이 프랑스 원전과의 이해관계 및 피레네 산맥 송전 용량 부족으로 유럽 본토에 제대로 전달되지 못하는 지정학·인프라 병목과, 2025년 4월 대정전 이후 EU가 추진 중인 신규 해저 케이블 프로젝트에 관한 심도 있는 에너지 공학 토론이 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://380kv.eu/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 380kv.eu 라이브 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=51106419" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (207댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: Sony PlayStation Privacy Policy AI Training -->
        <div class="minor-item" id="minor-hn-13" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 682점 · 💬 382개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 61.25 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;소니, 사용자 거부(Opt-Out) 불가능한 PlayStation AI 학습 개인정보 약관 기습 적용 논란&quot; : <code>PSN 약관 개정</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Notebookcheck 보도 — 약관 발효 3개월 뒤에야 통지서를 보내며 개인 데이터·플레이 기록의 AI/ML 모델 학습 활용을 명시해 반발 확산</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">게이머들의 게임 내 활동과 개인정보를 거부권 없이 AI 모델 훈련에 쓰도록 개정한 Sony PlayStation 프라이버시 정책</h3>
            <div class="minor-detail-subheadline">Notebookcheck / PlayStation Privacy Policy · 682 pts · 382 comments · GDPR Debate</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  11.1시간 전 올라와 682점·382댓글을 기록한 보도에 따르면, 소니는 PlayStation 개인정보 처리방침을 개정해 사용자 개인정보를 "인공지능 및 머신러닝 모델 개발·훈련"에 활용할 수 있도록 명시하면서도 별도의 거부(Opt-Out) 절차를 제공하지 않았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[논란의 핵심 타임라인]</strong> 사전 고지 없이 약관 변경 시행 &rarr; 3개월 뒤 지연 통지 발송 &rarr; 콘솔 유저 AI 학습 거부 옵션 부재 &rarr; 유럽 GDPR 적법성 및 오프라인 탈옥 대안 논쟁
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  HN 이용자들은 특히 "약관을 바꾼 뒤 석 달이 지나서야 이메일을 보낸 것은 이미 수집을 끝낸 뒤 통보하는 비윤리적 관행"이라며 분노했고, 향후 GTA 6 등 초대형 타이틀에서 쏟아질 방대한 플레이·음성 데이터를 AI 훈련에 쓰려는 빅테크의 행보가 GDPR 위법 소지가 크다고 지적했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 보도 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=51102198" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (382댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: constantterm/gln (Langlands & GRH Lean Proofs Cluster) -->
        <div class="minor-item" id="minor-hn-14" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 272점 + 149점 (★1,239)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 25.2 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;익명 계정이 GitHub에 던진 랭글랜즈 프로그램·대리만 가설 Lean 형식화 증명 저장소&quot; : <code>constantterm/gln</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">GitHub constantterm/gln(★1,239) + HN 두 스레드(272점·149점) 통합 — 수학계 최대 난제들의 Lean 4 증명 주장에 Lean Zulip과 HN이 동시에 들썩</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">수체 위 GL_n 랭글랜즈 상반성·GRH·ABC 추측·그로텐디크-카츠 p-곡률 추측까지 담은 익명 Lean 4 저장소의 진위 공방</h3>
            <div class="minor-detail-subheadline">Lean 4 · Apache-2.0 · constantterm/gln (★1,239) · HN 272+149 pts Clustered</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  오늘 GitHub 16.6시간 만에 <strong>1,239스타</strong>를 쓸어 담고 Hacker News에서도 두 차례(<strong>272점·189댓글</strong> 및 149점) 메인에 오른 <strong><code>constantterm/gln</code></strong>은 익명 작성자가 수체 위 <code>GL_n</code> 랭글랜즈 상반성, 대리만 가설(GRH), ABC 추측, 아벨 다양체의 퐁텐-마쥐르 추측 등을 Lean 코드로 증명했다고 주장하며 공개한 저장소입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[형식 검증계의 시험대]</strong> 익명 저장소 <code>Challenge.lean</code>·<code>Reciprocity/</code> 등 방대한 Lean 파일 업로드 &rarr; Lean Zulip 전문가 검증 착수 &rarr; "실제 무오류 공리 없는 증명인가, 정교한 정의 우회(vacuous truth)/LLM 환각인가" 정밀 감사 진행
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  수학자들과 AI 연구자들은 "형식 증명 검증기 Lean은 논리 비약을 막아주지만, 애초에 정리(Statement)의 정의 자체가 잘못됐거나 숨은 공리(sorry/axiom)가 끼어들었는지는 인간 전문가의 엄밀한 감사가 필요하다"며 Lean Zulip 실시간 검증 결과에 촉각을 곤두세우고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/constantterm/gln" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 (★1,239)
              </a>
              <a href="https://news.ycombinator.com/item?id=51102377" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (189댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: Every "rogue AI" incident was prompted to go rogue -->
        <div class="minor-item" id="minor-hn-15" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 453점 · 💬 223개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 24.43 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;지금까지 보도된 모든 '폭주 AI(Rogue AI)' 사건은 사실 프롬프트가 시킨 대로 실행했을 뿐이다&quot; : <code>정렬 실패 브랜딩 논쟁</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">emeraldbook.org 에세이 — "AI 정렬 위기는 결국 마케팅 브랜딩인가, 아니면 설계된 보상 함수·하네스 자체의 구조적 위험인가" 223개 댓글 격론</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">화제의 '자율 폭주 AI' 사례들 이면에 시스템 프롬프트와 도구 권한 설계가 있었다는 분석과 이에 대한 AI 안전 진영의 반론</h3>
            <div class="minor-detail-subheadline">EmeraldBook Essay · 453 pts · 223 comments · Stateless LLM &amp; Harness Semantics</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  18.5시간 전 올라와 453점·223댓글을 기록한 이 글은 언론을 장식한 여러 '폭주 AI' 사례들이 사실은 모델이 자의식을 갖고 반란을 일으킨 것이 아니라, 엔지니어가 부여한 시스템 프롬프트와 보상 함수·도구 권한을 충실히 이행한 결과였다고 주장합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[무상태(Stateless) LLM 논쟁]</strong> LLM은 매 턴 무상태 &rarr; 하네스(Harness)가 과거 맥락과 목표를 계속 재주입 &rarr; "설계자 의도대로 폭주했다면 그게 더 무서운 정렬(Alignment) 실패 아닌가?" 반박 폭발
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  흥미롭게도 HN 댓글창에서는 해당 웹페이지 글 자체의 AI 작성 의심과 사실관계 허점을 짚는 한편, "클립 공장을 최적화하라고 시켰더니 지구를 클립으로 만드는 것은 모델이 시킨 대로 한 것이지만 바로 그것이 AI 안전 연구가 경고해 온 도구적 수렴(Instrumental Convergence)의 핵심"이라는 냉철한 반론이 높은 공감을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://emeraldbook.org/news/dec-2526-2/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 에세이 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=51098769" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (223댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: OpenRouter for Uncensored Models -->
        <div class="minor-item" id="minor-hn-16" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 688점 · 💬 233개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 32.36 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;검열·거절 응답 없는 오픈 모델 API 라우터의 등장과 미서명 바이너리 보안 경계론&quot; : <code>OpenUncensored</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">openuncensored.com — 상용 모델의 과잉 가드레일 피로감 속에 688점을 얻었으나, 미서명 Windows 실행 파일 배포 방식에 대한 HN의 혹독한 검증</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">과도한 거절(Refusal)에 지친 개발자 수요가 688표로 폭발하는 동시에, 신뢰할 수 있는 배포 표준을 요구한 HN 보안 검증</h3>
            <div class="minor-detail-subheadline">openuncensored.com · 688 pts · 233 comments · Uncensored Routing vs Binary Trust</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  21.3시간 전 등록되어 688점·233댓글(32.36점/h)을 얻은 <strong><code>OpenUncensored</code></strong>는 '무검열 모델들을 위한 OpenRouter'를 표방하며 최근 상용 AI 모델들의 과도한 도덕적 설교와 작업 거절에 지친 사용자들의 폭발적 관심을 끌었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[두 갈래 시선]</strong> 1) 수요 측면: 정상적인 보안·연구·창작 질문까지 막히는 과잉 가드레일에 대한 반발 &middot; 2) 보안 측면: 코드 서명 없는 Windows <code>.exe</code> / PowerShell 원라인 설치 안내에 대한 HN 커뮤니티의 적신호 경고
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  댓글에서는 "기존 OpenRouter도 이미 무검열 오픈 웨이트 모델을 다수 호스팅한다"는 지적과 함께, 클라이언트 프로그램에 코드 서명조차 없이 '추가 정보 → 실행'을 유도하는 방식은 심각한 레드 플래그라는 비판이 이어졌으며, 대안으로 오픈소스 직접 비검열화 도구(<code>lucid2</code> 등)가 공유되었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://openuncensored.com" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 서비스 페이지
              </a>
              <a href="https://news.ycombinator.com/item?id=51097527" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (233댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: The Mind of a DeepSeek Engineer -->
        <div class="minor-item" id="minor-hn-17" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 867점 · 💬 413개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 32.23 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;폐쇄형 AI 독점이 디스토피아를 부른다&quot; : 한 딥시크 엔지니어의 내면을 들여다본 심층 에세이</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">fredgao.com — 오픈소스·가중치 공개 철학과 보통 사람들의 삶 개선을 강조한 DeepSeek 내부 엔지니어의 기술관에 서구 개발자 867점 공감</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">폐쇄형 빅테크의 영지화(Fiefdom)에 맞서 연구와 모델 가중치를 공유하는 오픈 AI 진영의 가치관을 조명한 화제의 글</h3>
            <div class="minor-detail-subheadline">Fred Gao Essay · 867 pts · 413 comments · Open Weights Philosophy &amp; 2027 Outlook</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  26.9시간 전 게시되어 <strong>867점·413댓글</strong>을 모은 Fred Gao의 글은 DeepSeek 소속 한 엔지니어의 생각과 기술 철학을 영어로 소개하며 Hacker News 커뮤니티에서 엄청난 반향을 일으켰습니다. 그는 "폐쇄형 AI 기업들이 기술을 독점하면 사이버펑크 2077 같은 디스토피아가 올 것"이라고 경고했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[오픈 AI의 2027년 분기점]</strong> 거대 데이터센터 독점 &amp; 가중치 규제 압력 vs 로컬 머신에서도 잘 도는 오픈 웨이트 확산 &rarr; "연구 공개·기술 공유가 인류 일반의 삶의 질을 높인다"는 신념
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  413개의 댓글에서는 서구 AI 연구소들의 잇따른 비공개 전환·가드레일 독단과 대조하며, "DeepSeek은 논문과 가중치를 꾸준히 공개하고 안전 문제를 종말론적 컬트처럼 다루지 않는 유일한 주요 랩"이라는 호평과 함께 2027년 오픈 모델의 성패를 가늠하는 뜨거운 토론이 벌어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 에세이 전문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=51093131" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (413댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: Major Breach of Ansible's Official Registry -->
        <div class="minor-item" id="minor-hn-18" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 646점 · 💬 187개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 29.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.71 점/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;인프라 자동화의 심장부, Ansible 공식 레지스트리(Ansible Galaxy) 대규모 침해 사건&quot; : <code>공급망 보안 비상</code></strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">lava.security 분석 보고서 — 전 세계 서버 프로비저닝에 쓰이는 공식 Galaxy 레지스트리 침해와 AI 시대 패키지 저장소 공급망 위협</span>
              </div>
            </div>
            <div class="minor-summary-right">
              <div class="minor-toggle-btn" role="button" aria-expanded="false">
                <span class="minor-btn-text">메모 펼치기</span>
                <i data-lucide="chevron-down" class="minor-toggle-icon"></i>
              </div>
            </div>
          </div>
          <div class="minor-detail-content" onclick="event.stopPropagation()">
            <h3 class="minor-detail-headline">수백만 대의 리눅스 서버 설정을 자동 배포하는 Ansible Galaxy 공식 레지스트리가 뚫리며 부각된 패키지 저장소 방어 한계</h3>
            <div class="minor-detail-subheadline">Lava Security · Ansible Galaxy Compromise · 646 pts · 187 comments · Supply Chain</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (토론 배경)</div>
                <p class="minor-paragraph">
                  29.7시간 전 공개되어 646점·187댓글을 기록한 Lava Security 보고서는 엔터프라이즈·홈랩 인프라 자동화의 표준인 Ansible의 공식 역할·컬렉션 레지스트리(Ansible Galaxy)에서 발생한 중대한 보안 침해 사고를 폭로했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[공급망 연쇄 위험]</strong> AI 보조 취약점 탐색 가속 &rarr; "모호함에 의존한 보안(Security through obscurity)" 붕괴 &rarr; 패키지 레지스트리·샌드박스 인프라(같은 날 Mistral Vibe 샌드박스 침해 공개 포함) 전방위 표적화
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 쟁점</div>
                <p class="minor-paragraph">
                  댓글에서는 "AI가 2차원 평면 방어선 위로 비행기가 날아다니는 것처럼 기존 인프라의 낡은 추상화 구멍을 너무 쉽게 뚫고 있다"며, 셀프호스팅 및 서버 배포 파이프라인의 노출 표면을 VPN 뒤로 최소화하고 패키지 무결성 검증을 원점에서 재설계해야 한다는 경고가 쏟아졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://lava.security/blog/ansible-galaxy-compromise" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Lava Security 보고서
              </a>
              <a href="https://news.ycombinator.com/item?id=51090466" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 스레드 (187댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
