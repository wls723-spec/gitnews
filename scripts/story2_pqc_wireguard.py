# -*- coding: utf-8 -*-
# Story 2: Post-Quantum Cryptography Emergency (NSA Advisory + WireGuard v2 + OpenSSH PQC)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] NSA PQC Advisory & WireGuard v2 : CRYPTO CRISIS   -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_pqc_wireguard.jpg" alt="NSA Post-Quantum Cryptography Emergency Advisory and WireGuard v2 Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="shield-alert" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · CRYPTOGRAPHY</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🚨 HN 1,397점(202.7/h) + WireGuard v2 선언 + OpenSSH PQC · "P-256과 X25519가 위험하다"</span>
              <span class="platform-tag">Hacker News &amp; Security</span>
              <span class="platform-tag">NSA / WireGuard / OpenSSH</span>
            </div>

            <h2 class="article-headline">
              "AI 수학 발전이 타원곡선 암호의 수명을 앞당겼다" — NSA 즉각 PQC 전환 권고와 제이슨 도넨펠드의 <code>WireGuard v2</code> 비상 선언
            </h2>

            <div class="article-subheadline">
              미 국가안보국(NSA)·ONCD·CISA가 프론티어 AI 기업들의 비공개 수학적 발견을 계기로 양자내성암호(ML-KEM·ML-DSA) 즉각 전환을 긴급 권고하자, 필리포 발소르다의 긴급 해독과 함께 <code>WireGuard v2</code>·<code>OpenSSH PQC</code> 전환 행렬이 인터넷 인프라 전체로 번졌다
            </div>
            <p class="article-snippet">
              양자컴퓨터 상용화까지 10~20년 남았다던 보안 업계의 느긋한 시간표가 하룻밤 새 산산조각 났습니다. 미국 백악관 국가사이버국장실(ONCD)·NSA·CISA가 <strong>"프론티어 AI 기업들이 기존 암호 체계에 영향을 미치는 최근 수학적 발견을 책임 있게 보고했다"</strong>며 즉각적인 PQC 전환을 촉구하자(HN <strong>1,397점</strong>), 리눅스 커널 VPN의 표준인 WireGuard 창시자 제이슨 도넨펠드는 즉각 메일링 리스트를 열어 <strong><code>WireGuard v2</code> 프로토콜 전환</strong>을 선언했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 백악관·NSA 성명 한 줄에 멈춰 선 전 세계 암호 공학자들
            </h3>
            <p>
              2026년 12월 2일(현지시간), 미 국가안보국(NSA)과 백악관 국가사이버국장실(ONCD), 사이버보안·인프라보안국(CISA)이 동시에 배포한 합동 권고문 속 한 문장이 해커 뉴스와 암호학 커뮤니티를 얼어붙게 만들었다. <em>"프론티어 AI 기업들이 현재 사용 중인 일부 암호 시스템의 보안에 영향을 미치는 최근의 발견을 미국 정부에 책임 있게 공개했다(Frontier AI companies have engaged with the U.S. government to responsibly disclose recent discoveries)."</em>
            </p>
            <p>
              NSA 공식 발표는 해커 뉴스에서 시간당 <strong>202.7점</strong>이라는 폭발적 속도로 <strong>1,397점·792개 댓글</strong>을 기록했고, 곧이어 크립토 엔지니어 필리포 발소르다(Filippo Valsorda)의 행간 해독(<strong>363점</strong>)과 <code>OpenSSH</code>의 양자내성암호(PQC) 문서(<strong>109점</strong>), 그리고 불과 수 시간 뒤 WireGuard 창시자 제이슨 도넨펠드(Jason A. Donenfeld)의 <strong><code>WireGuard v2</code> 착수 선언(197점·147.7/h)</strong>이 연쇄적으로 터져 나왔다.
            </p>

            <div class="editorial-quote">
              <p>
                "행간을 읽으면 메시지는 명확하고 긴박하다. <strong>256비트 타원곡선(P-256과 Curve25519/X25519/Ed25519)이 깨졌거나 애초 예상보다 훨씬 취약해졌을 가능성이 높다.</strong> 당장 <strong>ML-KEM과 ML-DSA</strong>로 이동해야 한다."
              </p>
              <small>— Filippo Valsorda, 'What to Make of the NSA Advisory' (2026.12.02 · HN 363점)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '양자컴퓨터 10년 뒤'가 아니라 'AI 기반 고전 공격'이 트리거다
            </h3>
            <p>
              그동안 TLS·SSH·VPN을 지탱하던 P-256과 Curve25519는 "단기적으로는 안전하고, 10년 뒤 양자컴퓨터(CRQC)가 등장하기 전에만 바꾸면 된다"는 게 정설이었다. 그러나 발소르다가 지적했듯 이번 NSA·ONCD 권고문에는 양자컴퓨터 하드웨어의 급진전 언급이 전혀 없다. 대신 AI 연구소가 발견해 정부에 비밀리에 보고한 결과, 즉 <strong>고전 컴퓨터(Classical Attack)만으로도 256비트 타원곡선이 예상보다 훨씬 빨리 무너질 수 있다는 위협</strong>이 방아쇠를 당겼다.
            </p>
            <p>
              더 치명적인 대목은 권고문이 <strong>'선 수집 후 해독(Harvest-Now, Decrypt-Later)'</strong>을 직접 적시하며 비-PQC 연결의 과거 트래픽이 예상보다 훨씬 앞당겨 소급 해독될 수 있다고 경고한 점이다. 인터넷 보안의 중추인 X25519·P-256을 즉각 폐기하고 격자 기반 PQC 표준(ML-KEM, ML-DSA)으로 갈아타야 하는 이유가 여기에 있다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: WireGuard 256비트 PSK 방어선과 <code>WireGuard v2</code>·OpenSSH 하이브리드 전환
            </h3>
            <p>
              갑작스러운 위기 속에서도 오픈소스 핵심 프로젝트들은 이미 설계에 심어둔 방어 기제와 프로토콜 버전 업그레이드로 신속히 대응하고 있다:
            </p>
            <ul>
              <li><strong>WireGuard의 즉각 우회로(256-bit ChaCha20 PSK) &amp; <code>WireGuard v2</code>:</strong> 제이슨 도넨펠드는 오프라인으로 안전하게 공유할 수 있다면 WireGuard 내장 <strong>256비트 사전 공유 키(Pre-Shared Key, PSK)</strong>를 즉시 켜라고 권고했다. PSK가 결합되면 비대칭 곡선(Curve25519)이 뚫려도 대칭키 암호 ChaCha20의 256비트 보안을 깨야 하므로 안전하다. VPN 사업자들이 기존 터널 위에서 다중 PQ 키 교환을 돌려 PSK 슬롯에 주입하는 방식도 유효하며, 근본적으로는 '버전화된 암호(Versioned Crypto)' 철학에 따라 <strong><code>WireGuard v2</code></strong> 설계에 착수했다.</li>
              <li><strong>OpenSSH 하이브리드 PQC 키 교환(<code>mlkem768x25519-sha256</code>):</strong> OpenSSH(9.9/10.x 계열)는 <code>sntrup761x25519-sha512</code>와 NIST 표준 <code>mlkem768x25519-sha256</code> 하이브리드 키 교환을 기본 탑재해, 고전 X25519가 뚫리더라도 격자 기반 ML-KEM-768이 기밀성을 지키는 이중 잠금을 이미 제공하고 있다.</li>
              <li><strong>CNSA 2.0 vs 일반 인터넷 PQC:</strong> NSA는 국가안보시스템(NSS)용 CNSA 2.0에서는 최고 규격(<code>ML-KEM-1024</code>, <code>ML-DSA-87</code>)을 요구하지만, 이번 권고문 각주에서는 일반 조직에 <code>ML-KEM</code>·<code>ML-DSA</code> 전반의 즉각 전환을 우선 권고하며 격자 기반 표준 자체에는 새로운 결함이 없음을 시사했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">2026.12 PQC 비상 전환 로드맵: 256-bit ECC → Hybrid ML-KEM / WireGuard v2</span>
                <span class="schematic-badge">ONCD/NSA/CISA · WireGuard v2 · OpenSSH PQC</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Threat Trigger</div>
                  <div class="schematic-desc">
                    프론티어 AI 기업, 암호 수학 돌파 비공개 보고<br>
                    P-256 · X25519 · Ed25519 취약성 비상경보<br>
                    선 수집 후 해독(HNDL) 시간표 급격 단축
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Immediate Mitigation</div>
                  <div class="schematic-desc">
                    WireGuard: <strong>256-bit ChaCha20 PSK</strong> 즉시 적용<br>
                    OpenSSH/TLS: <code>mlkem768x25519-sha256</code> 강제<br>
                    과도기 임시 방편으로 RSA / P-384 검토
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Protocol Evolution</div>
                  <div class="schematic-desc">
                    <strong><code>WireGuard v2</code></strong> 버전드 크립토 설계 착수<br>
                    키 교환(<code>ML-KEM</code>) + 서명(<code>ML-DSA</code>) 전면 이행<br>
                    NSS 환경 CNSA 2.0(1024 / 87) 신속 정렬
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 원문 실화면 — 제이슨 도넨펠드(zx2c4)의 WireGuard v2 비상 성명 메일링 리스트</span>
              </div>
              <img src="../assets/images/demo_pqc_wireguard.png" alt="Jason Donenfeld WireGuard v2 Post-Quantum Mailing List Announcement" class="showcase-img">
              <p class="showcase-caption">
                ▲ 2026년 12월 2일 21:05 UTC, WireGuard 창시자 제이슨 도넨펠드가 공식 메일링 리스트에 게시한 원문. AI의 수학적 발견이 암호 보안에 미칠 파장을 직접 거론하며 256비트 PSK 즉각 활용과 WireGuard v2 개발 착수를 공표했다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 법적 분기점: '암호 민첩성(Crypto Agility)'이 가르는 인프라 생존
            </h3>
            <p>
              수십 년간 인터넷 프로토콜의 우아함은 Curve25519(32바이트 키)라는 극도로 작고 빠른 타원곡선 위에 세워져 있었다. 도넨펠드가 고백했듯 현재의 PQC 프리미티브는 키와 서명 크기가 수십 배 커서 패킷 단편화·MTU·DoS 증폭 방어 측면에서 WireGuard 특유의 간결함을 그대로 유지하기가 대단히 까다롭다.
            </p>
            <ul>
              <li><strong>하드코딩된 암호 인프라의 붕괴:</strong> 커널, 임베디드 IoT 펌웨어, 블록체인 서명, 하드웨어 보안 모듈(HSM)에 <code>Ed25519</code>나 <code>secp256r1</code>을 교체 불가능하게 박아둔 기업들은 규제 준수(NSA/CISA)와 실제 보안 침해 위협 사이에서 막대한 교체 비용을 치르게 됐다.</li>
              <li><strong>공개 감시 vs 비공개 보고의 딜레마:</strong> AI 연구소가 발견한 공격 기법의 구체적 내용이 아직 기밀로 묶여 있는 만큼, 오픈소스 진영은 '알 수 없는 취약점'을 상수로 두고 하이브리드 PQC와 대칭키 PSK라는 검증된 다중 방어선으로 최대한 빠르게 대피할 수밖에 없다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 암호학의 적이 양자컴퓨터에서 AI로 바뀐 날
            </h3>
            <p>
              우리가 오랫동안 두려워하던 미래의 적은 수천만 달러짜리 극저온 희석 냉동기 안에 든 양자 칩이었다. 그러나 2026년 12월의 경보는 그 적이 이미 데이터센터 GPU 클러스터 위에서 새로운 정리를 증명하는 AI일 수도 있음을 일깨웠다.
            </p>
            <p>
              도넨펠드의 마지막 문장처럼 암호 해독의 진보는 멈추지 않는다. 이제 모든 엔지니어에게 남은 단 하나의 생존 질문은 이것이다. <strong>당신의 서버가 오늘 밤에도 교체 가능한 '버전화된 암호' 위에 서 있는가?</strong>
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=NSA+post+quantum+cryptography+advisory+WireGuard+v2+2026" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="shield"></i> WireGuard v2 원문 보기
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
