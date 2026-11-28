# -*- coding: utf-8 -*-
# Story 4: NYLLON-SOFTWARE/SignuDoc

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] NYLLON-SOFTWARE/SignuDoc : Open E-Signature       -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_signudoc.jpg" alt="SignuDoc Open-Source $0 per Seat E-Signature Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="file-signature" style="width:12px;height:12px;fill:#fff;"></i> STORY #4 · SAAS UNBUNDLED</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">✍️ +197★/d (★3,697) · 좌석당 $0 · PAdES 암호화 봉인 전자서명</span>
              <span class="platform-tag">GitHub Trending #3 &amp; TypeScript</span>
              <span class="platform-tag">NYLLON-SOFTWARE / SignuDoc</span>
            </div>

            <h2 class="article-headline">
              "연간 수천만 원짜리 DocuSign 좌석 구독을 0원으로 끝내다" — 내 Vercel·Neon 계정에 10분 만에 띄우는 오픈소스 전자서명 플랫폼 'SignuDoc'
            </h2>

            <div class="article-subheadline">
              좌석당 과금과 연간 100건 봉투 제한(Envelope Allowance) 없이 최대 25인 순차·병렬 서명, PAdES 암호화 PDF 봉인, 해시 체인 감사 인증서, 클라이언트 측 무업로드 무결성 검증까지 MIT 라이선스로 완전 개방 (v0.9.2)
            </div>
            <p class="article-snippet">
              스타트업이 성장할수록 가장 억울한 SaaS 청구서 중 하나가 전자서명입니다. 계약서 몇 장 보내는 데 직원 1인당 월 수십 달러를 내야 하고, 그마저도 연간 발송 건수 상한에 막히기 일쑤입니다. GitHub 트렌딩 3위(+197★/d)로 치솟은 <strong><code>NYLLON-SOFTWARE/SignuDoc</code></strong>은 Next.js와 Neon Postgres, Vercel Blob, Resend 조합을 원클릭 배포 버튼 하나로 묶어 <strong>내 클라우드 계정 안에 <code>$0/seat</code> 전자서명 서버</strong>를 세워줍니다. 서명이 끝나면 PDF 자체에 PAdES 암호화 봉인을 입히고 해시 체인 감사 추적표를 발행하며, 외부인도 파일을 서버에 올리지 않고 브라우저에서 위변조 여부를 검증할 수 있습니다(★<strong>3,697</strong>·MIT).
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
              <i data-lucide="flame"></i> 1. 리드: 계약서 한 장의 "서명하기" 버튼에 묶여 있던 연간 1,000만 원의 통행세
            </h3>
            <p>
              중소기업이나 개발팀이 외주 계약서, NDA, 입사 제안서를 보낼 때마다 마주하는 풍경은 늘 비슷하다. DocuSign Standard나 Business Pro 요금제에서 15명 팀이 계정을 쓰려면 1년에 최소 $5,400에서 $8,100(약 750만~1,100만 원)을 내야 하고, 그마저도 1인당 연간 100건의 봉투(Envelope) 한도를 넘기면 추가 요금 폭탄이 날아온다. 게다가 회사의 가장 민감한 M&amp;A 문서와 연봉 계약서 PDF가 전부 타사 SaaS 서버에 보관된다.
            </p>
            <p>
              Nyllon Software가 공개한 <strong><code>SignuDoc</code></strong>(최신 v0.9.2)은 이 비대한 전자서명 SaaS의 껍질을 단숨에 벗겨낸다. GitHub 저장소의 <em>Deploy to Vercel</em> 버튼을 한 번 누르면 Neon Postgres 데이터베이스, 비공개 Vercel Blob 파일 저장소, Resend 이메일 발송기까지 무료 티어 기준으로 자동 연결된다. 1명이 쓰든 50명이 쓰든 좌석 요금은 영원히 <code>$0</code>이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '단순 이미지 도장'이 아니라 법적 증거력을 갖춘 PAdES 봉인과 해시 체인
            </h3>
            <p>
              오픈소스 전자서명 도구가 흔히 실패하는 지점은 두 가지다. 첫째는 별도의 Docker·Redis·스토리지 서버를 직접 패치해야 하는 운영 부담이고, 둘째는 PDF 위에 마우스 손글씨 그림만 얹어 법적 감사 추적(Audit Trail)과 위변조 탐지가 허술하다는 점이다. <code>SignuDoc</code>은 서버리스 1-클릭 배포로 운영 부담을 없애는 동시에, 금융·법률 문서 수준의 암호화 봉인과 감사 인증을 코어에 심었다.
            </p>

            <div class="editorial-quote">
              <p>
                "DocuSign Business Pro는 좌석당 연 $8,100과 연 100건의 봉투 제한을 요구합니다. <strong>SignuDoc에서는 1명이 보내든 50명이 보내든 비용이 동일하며,</strong> 모든 PDF는 내 계정의 비공개 Vercel Blob에 머무르고, 완료된 문서와 감사 인증서는 누구나 PDF 리더와 공개 검증 페이지로 위변조를 확인할 수 있는 PAdES 암호화 봉인을 품습니다."
              </p>
              <small>— NYLLON-SOFTWARE/SignuDoc 공식 명세 (MIT · v0.9.2 · ★3,697)</small>
            </div>

            <p>
              특히 <code>pdf.js</code>(v5.5.207) 기반의 매끄러운 필드 배치 UI와 더불어 라틴·키릴·그리스 문자뿐 아니라 <strong>한국어·중국어·일본어(CJK) 유니코드 폰트까지 깨짐 없이 PDF와 감사 인증서에 직접 렌더링</strong>하도록 설계된 점은 글로벌 실무 팀의 즉각적인 채택을 이끌어냈다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 서버리스 3종 세트, 25인 워크플로우, 그리고 '무업로드' 해시 검증
            </h3>
            <p>
              <code>SignuDoc</code>이 가벼운 Next.js(TypeScript 76%) 코드베이스만으로 상용 엔터프라이즈 전자서명 도구의 핵심 기능을 모두 구현한 아키텍처는 크게 세 층위로 나뉜다:
            </p>
            <ul>
              <li><strong>실전 다자간 서명 엔진 &amp; 9종 필드:</strong> PDF 하나당 최대 25명의 서명자를 순차(Sequential) 또는 병렬(Parallel) 단계로 배치하고 참조(CC) 수신자를 지정한다. 서명·이니셜·날짜·이름·텍스트·숫자·체크박스·드롭다운·라디오 버튼 등 9종 필드를 드래그해 배치하며, 선행 서명자의 입력값은 즉시 잠겨 후속 서명자에게 투명하게 노출된다.</li>
              <li><strong>PAdES 봉인 &amp; 변조 감지 해시 체인:</strong> 마지막 서명이 완료되면 서버가 최종 서명본 PDF와 별도의 감사 인증서(접근 코드·일회용 이메일 OTP 인증 여부, IP 주소, 브라우저 User-Agent, 타임스탬프 포함)를 생성해 PAdES 표준 전자서명으로 봉인한다. 데이터베이스 내 감사 로그는 이전 행의 해시를 물고 가는 <strong>해시 체인(Hash-chained)</strong> 구조여서 중간 행을 몰래 수정하거나 삭제하면 즉시 들통난다.</li>
              <li><strong>클라이언트 지문 기반 공개 검증(<code>/verify</code>) &amp; API·웹훅:</strong> 누구든 최종 PDF를 공개 Verify 페이지에 끌어다 놓으면 파일을 서버로 업로드하지 않고 브라우저 로컬에서 해시 지문만 대조해 원본 일치 여부를 판별한다. 또한 OpenAPI 명세(<code>/api/v1/openapi.json</code>), 서명된 웹훅, 자사 웹사이트 내부에 서명창을 띄우는 임베디드 서명, CSV 대량 발송(Send to many)까지 지원한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">SignuDoc 서버리스 전자서명 &amp; PAdES 무결성 봉인 파이프라인</span>
                <span class="schematic-badge">$0/Seat · MIT · PAdES Seal · Hash-Chained Audit</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box">
                  <div class="schematic-box-title">1. Prepare &amp; Dispatch</div>
                  <div class="schematic-desc">
                    PDF 업로드 &amp; 최대 25인 순차/병렬 라우팅<br>
                    9종 필드 배치 + 템플릿 저장 + CSV 대량 발송<br>
                    Resend 이메일 링크 + 선택적 OTP/접근코드 인증
                  </div>
                </div>
                <div class="schematic-box accent">
                  <div class="schematic-box-title">2. Sign &amp; Hash-Chain Audit</div>
                  <div class="schematic-desc">
                    계정 가입 없이 모바일·PC에서 타이핑/직접 서명<br>
                    CJK 유니코드 내장 PDF 렌더링 &amp; 선행 필드 잠금<br>
                    Neon Postgres에 IP·브라우저·시각 <strong>해시 체인 기록</strong>
                  </div>
                </div>
                <div class="schematic-box">
                  <div class="schematic-box-title">3. PAdES Seal &amp; Local Verify</div>
                  <div class="schematic-desc">
                    최종 PDF + 감사 인증서 <strong>PAdES 암호화 봉인</strong><br>
                    비공개 Vercel Blob 보관 &amp; 서명 웹훅/REST API 연동<br>
                    <code>/verify</code> 페이지서 파일 업로드 없이 로컬 지문 검증
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">SignuDoc 공식 UI — 마우스 드로잉 전자서명 모달, 다자간 서명 상태 및 봉인 워크플로우</span>
              </div>
              <img src="../assets/images/demo_signudoc.png" alt="SignuDoc Electronic Signature Drawing Interface and Signer Status" class="showcase-img">
              <p class="showcase-caption">
                ▲ SignuDoc 공식 인터페이스: 첫 번째 서명자의 입력이 잠긴 상태에서 후속 서명자가 별도 로그인 없이 서명을 그리고 완료하는 실제 워크플로우 화면.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: 전자서명 API의 상품화(Commoditization)
            </h3>
            <p>
              DocuSign과 Adobe Sign의 수조 원대 시가총액은 오랫동안 "법적으로 유효한 전자서명 인프라는 직접 구축하기 어렵다"는 공포와 좌석당 구독 Lock-in 위에 서 있었다. 그러나 미국 ESIGN Act·UETA, 유럽 eIDAS, 한국 전자서명법의 대부분에서 일반 상거래 계약의 효력은 '서명 의사의 명확한 동의', '서명자 신원 확인 기록', '문서 사후 변조 방지 증명' 세 가지 요건으로 결정된다.
            </p>
            <ul>
              <li><strong>데이터 주권과 프라이버시 규제 대응:</strong> 금융·헬스케어·법무팀에게 계약서 원문이 제3자 미국 SaaS 서버에 쌓이는 것은 늘 컴플라이언스 리스크였다. SignuDoc은 사용자가 선택한 리전의 Neon Postgres와 프라이빗 Blob에만 문서를 남기므로, 규제 민감 기업이 사내 클라우드 통제권을 유지한 채 즉시 도입할 수 있다.</li>
              <li><strong>AI 에이전트 계약 워크플로우의 API 관문:</strong> 최근 AI 에이전트가 견적서와 NDA를 자동 생성해 발송하는 사례가 늘면서, 봉투당 요금을 내는 SaaS 대신 자체 OpenAPI와 웹훅을 품은 MIT 오픈소스 서명 서버를 사내 파이프라인의 한 부품으로 내장하는 수요가 빠르게 커지고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 전자서명은 이제 '플랫폼'이 아니라 내 앱의 한 '기능'이다
            </h3>
            <p>
              단순한 PDF 위에 이름 두 줄을 적고 도장을 찍는 일에 직원 한 명당 매년 수백 달러의 통행세를 바치던 시대가 서서히 저물고 있다.
            </p>
            <p>
              암호화 봉인과 해시 체인 감사 기술이 MIT 라이선스 TypeScript 저장소 하나에 통째로 담겨 10분 만에 내 Vercel 계정으로 배포되는 순간, 전자서명은 더 이상 비싼 외부 성채에 빌려 쓰는 서비스가 아니다. <code>SignuDoc</code>은 "계약의 증거는 계약 당사자의 손에 있어야 한다"는 가장 상식적인 원칙을 코드로 되돌려놓고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=signudoc+open+source+docusign+alternative" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/NYLLON-SOFTWARE/SignuDoc" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
