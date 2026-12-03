# -*- coding: utf-8 -*-
# Story 4: welcome-to-the-sunny-side/misa77 (초고속 WORM 디코딩 압축 엔진 misa77 0.9.0)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 4] welcome-to-the-sunny-side/misa77                  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_misa77.jpg" alt="welcome-to-the-sunny-side/misa77 Hyper-Speed Decompression Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #4 · SYSTEMS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚡ Show HN 245점 · GH ★383 · Zstd 대비 최대 3.2배·LZ4 대비 2.3배 빠른 5,909 MB/s 디코딩</span>
              <span class="platform-tag">Show HN &amp; C++</span>
              <span class="platform-tag">welcome-to-the-sunny-side / misa77</span>
            </div>

            <h2 class="article-headline">
              "압축은 한 번, 읽기는 수억 번" — LZ4와 Zstd의 디코딩 한계를 3배 뚫어버린 <code>misa77</code>
            </h2>

            <div class="article-subheadline">
              Write-Once Read-Many(WORM) 워크로드를 위해 압축 속도를 과감히 포기하고 단일 스레드 디코딩 <strong>5,909 MB/s</strong>(레벨 3)·Zstd-22급 압축률에서 <strong>2,633 MB/s</strong>(레벨 13)를 뽑아낸 순수 C++ 무결점 코덱 (MIT)
            </div>
            <p class="article-snippet">
              지난 10년간 시스템 엔지니어들에게 압축 라이브러리 선택지는 사실상 <code>LZ4</code> 아니면 <code>Zstd</code> 양자택일이었습니다. 오늘 Show HN(245점·80댓글)과 GitHub(★383)을 동시에 달군 <strong><code>welcome-to-the-sunny-side/misa77</code></strong>(v0.9.0)은 "한 번 압축해 두고 수백만 번 읽어 들이는" WORM 시장을 정조준해, 동급 압축률에서 <strong>LZ4보다 2배, Zstd보다 최대 3.24배 빠른 단일 스레드 해독 속도</strong>를 달성하며 <code>lzbench</code>와 <code>TurboBench</code> 공식 벤치마크에 정식 합류했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 5,909 MB/s의 벽 — 1인 개발자가 던진 Silesia 코퍼스 성적표
            </h3>
            <p>
              게임 에셋 아카이브, 정적 CDN 번들, 컬럼형 데이터베이스 페이지, 그리고 수조 개의 AI 학습 데이터 샤드까지 현대 인프라의 압도적 다수는 <strong>Write-Once, Read-Many(WORM)</strong> 패턴을 따른다. 빌드 서버에서 한 번 압축한 뒤, 프로덕션에서는 수천만 대의 CPU 코어가 하루 종일 압축을 풀기만 한다. 그런데도 업계 표준인 <code>zstd</code>는 고압축(레벨 19~22)으로 갈수록 디코딩 속도가 813~870 MB/s 선에 묶여 있었다.
            </p>
            <p>
              순수 C++로 작성된 MIT 오픈소스 코덱 <strong><code>misa77 0.9.0</code></strong>이 오늘 해커뉴스에 내놓은 Silesia 코퍼스(212 MB, Intel i7-14650HX 단일 퍼포먼스 코어 고정) 벤치마크는 단숨에 시스템 개발자들의 시선을 붙잡았다. <code>misa77 -3</code>은 42.59% 압축률에서 단일 스레드 디코딩 속도 <strong>5,909 MB/s</strong>를 찍어 <code>lz4 1.11.0</code>(47.32% · 2,551 MB/s)을 압도와 동시에 압축률까지 앞질렀다. 엔트로피 코딩을 더한 <code>misa77ec -13</code>은 <code>zstd -22</code>(24.67% · 813 MB/s)와 대등한 <strong>24.82%</strong> 크기로 압축하면서도 무려 <strong>2,633 MB/s(3.24배)</strong> 속도로 데이터를 토해냈다.
            </p>

            <div class="editorial-quote">
              <p>
                "<code>misa77</code>의 거래는 명쾌하다. 인코딩(압축) 속도를 의도적으로 희생하는 대신, <strong>동급 LZ4/Zstd 대비 2~3배 빠른 단일 스레드 인메모리 디코딩 처리량</strong>과 <strong>입력 크기와 무관한 상수(Constant) 압축 메모리</strong>, 그리고 손상·악의적 입력에도 미정의 동작(UB) 없이 안전하게 종료되는 디코더를 보장한다."
              </p>
              <small>— welcome-to-the-sunny-side/misa77 공식 벤치마크 보고서 (v0.9.0 · MIT · lzbench/TurboBench 병합)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: '대칭형 압축'의 종말과 비대칭 WORM 코덱 춘추전국시대
            </h3>
            <p>
              해커뉴스 스레드(80댓글)에서는 흥미로운 기술 토론이 불붙었다. <code>orlp</code> 등 저명한 알고리즘 엔지니어들은 <em>"<code>zstd -2</code>가 350 MB/s로 압축할 때 <code>misa77 -6</code>은 1.79 MB/s, <code>misa77ec -13</code>은 1.39 MB/s로 인코딩이 매우 느리다"</em>고 짚었고, Meta의 <code>OpenZL 0.3</code>이나 <code>zxc</code> 같은 차세대 초고속 코덱들과의 비교도 이어졌다.
            </p>
            <p>
              하지만 바로 그 지점이 <code>misa77</code>의 존재 이유다. 1.39 MB/s로 한 번만 느리게 굽더라도, 한 번 구워진 200 MB 게임 텍스처나 델타 저장소 청크가 수백만 명의 유저 PC와 서버에서 매초 2.6~5.9 GB/s로 풀린다면 <strong>클라우드 CPU 비용과 애플리케이션 로딩 시간은 극적으로 추락</strong>한다. 이미 <code>lzbench</code>와 <code>TurboBench</code> 두 표준 하네스에 병합되어 누구나 재현 검증할 수 있다는 점도 신뢰를 더한다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 최적 파싱 비대칭 인코더 × 분기 최소화 안전 디코더
            </h3>
            <p>
              <code>misa77</code>은 바이트 단위 고속 매칭(레벨 1~6)과 엔트로피 결합 모드(<code>misa77ec</code> 레벨 11~13)를 이원화하여 극한의 디코딩 파이프라인을 구현했다:
            </p>
            <ul>
              <li><strong>디코드 친화적 비트스트림 설계(Levels 1~6 &amp; 11~13):</strong> 압축 시 더 긴 탐색 비용을 치러 디코딩 루프의 분기 예측 실패(Branch Misprediction)와 데이터 의존성 사슬을 최대한 평탄화한다. 그 결과 <code>misa77 -6</code>(32.34% · 5,334 MB/s)은 <code>lz4hc -12</code>(36.45% · 2,563 MB/s)보다 더 작게 압축하면서 2배 이상 빠르게 풀린다.</li>
              <li><strong>입력 크기에 무관한 상수 메모리 인코더:</strong> 대용량 아카이브를 압축할 때도 입력 파일 크기에 비례해 힙 메모리가 치솟지 않도록 고정 크기 윈도우 버퍼만을 사용하여 임베디드·CI 빌드 컨테이너에서도 OOM 걱정 없이 동작한다.</li>
              <li><strong>UB(Undefined Behavior) 제로 안전 디코딩:</strong> C/C++ 파서·디코더의 고질병인 악의적 변조 페이로드에 의한 경계 밖 메모리 접근(Out-of-Bounds Read/Write)을 원천 차단해, 손상 입력이 들어와도 즉시 안전하게 에러를 반환하며 종료된다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">misa77 (v0.9.0) 비대칭 WORM 초고속 디코딩 파이프라인</span>
                <span class="schematic-badge">Decode 5,909 MB/s (-3) · 2,633 MB/s (-13) · Constant Mem</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Asymmetric Offline Encode</div>
                  <div class="schematic-desc">
                    상수 메모리 윈도우로 고비용 최적 파싱<br>
                    <code>misa77</code>(1~6) vs <code>misa77ec</code>(11~13)<br>
                    디코더 부하를 인코더로 전가(1.4~233 MB/s)
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Flat-Branch Decode Loop</div>
                  <div class="schematic-desc">
                    단일 스레드 인메모리 초고속 루프<br>
                    <code>-3</code>: <strong>5,909 MB/s</strong>(LZ4 대비 2.3×↑)<br>
                    <code>-13</code>: <strong>2,633 MB/s</strong>(Zstd-22 대비 3.2×↑)
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. UB-Safe WORM Deployment</div>
                  <div class="schematic-desc">
                    변조·손상 입력 시 경계 침범 없는 안전 종료<br>
                    게임 에셋(263 MB)·스냅샷·정적 번들<br>
                    <code>lzbench</code> &amp; <code>TurboBench</code> 공식 검증
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — misa77 저장소 및 Silesia 코퍼스 디코딩 처리량 비교 그래프</span>
              </div>
              <img src="../assets/images/demo_misa77.png" alt="welcome-to-the-sunny-side/misa77 GitHub README and Decode vs Ratio Benchmark" class="showcase-img">
              <p class="showcase-caption">
                ▲ welcome-to-the-sunny-side/misa77 저장소 실화면. Silesia 212 MB 코퍼스 기준 레벨 1~6과 엔트로피 코딩 레벨 11~13의 디코딩 처리량 대 압축률 곡선에서 LZ4·Zstd·LZAV를 크게 웃도는 영역을 점유했다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 실전 검증: 1인 프로젝트의 한계와 MIT 호환성
            </h3>
            <p>
              해커뉴스의 실용주의자들은 <em>"압축 알고리즘에서 거대 조직(Meta의 Zstd 등)의 장기 유지보수·퍼징(Fuzzing) 인프라와 개인 개발자 프로젝트를 동일선상에 놓을 때는 신중해야 한다"</em>고 정확히 지적했다. <code>v0.9.0</code>이라는 버전이 말해주듯 포맷 안정화와 장기 생태계 검증은 이제 시작 단계다.
            </p>
            <ul>
              <li><strong>실시간 스트리밍 불가 vs 틈새 독점:</strong> 실시간 로그 수집이나 네트워크 파이프라인(높은 압축 속도 필수)에서는 여전히 <code>LZ4</code>와 <code>Zstd -1~3</code>이 절대 강자다. 반면 <strong>게임 패키징(저자가 14개 게임·12개 엔진에서 직접 추출한 263 MB Game Asset Corpus 포함), OS 이미지, 정적 웹 에셋, AI 가중치 샤드</strong>처럼 디코딩 지연시간이 곧 비용인 영역에서는 <code>MIT</code> 라이선스 단일 C++ 라이브러리라는 점이 막강한 무기가 된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "쓰기는 공장에서, 읽기는 수억 대의 단말에서"
            </h3>
            <p>
              범용 도구의 시대는 늘 '특수 목적의 극단적 최적화'에 자리를 내어주며 진화해 왔다.
            </p>
            <p>
              <code>misa77</code>이 <code>5,909 MB/s</code>라는 숫자로 일깨워 준 진실은 단순하다. 서버와 디바이스가 데이터를 만드는 시간보다 <strong>데이터를 깨워 읽는 시간이 천 배 더 긴 세상</strong>에서, 가장 비싼 자원은 인코딩 CPU가 아니라 <strong>기다리는 유저와 놀고 있는 메모리 버스</strong>라는 사실이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=misa77+compression+zstd+lz4+benchmark" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/welcome-to-the-sunny-side/misa77" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
