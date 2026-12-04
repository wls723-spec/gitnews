# -*- coding: utf-8 -*-
# Story 3: Axel Engine — Unmodified 748B DeepSeek-V4.1-Flash on ONE RTX 4090

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] Axel Engine: 748B DeepSeek on 1x RTX 4090         -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_axel_deepseek.jpg" alt="748B DeepSeek-V4.1-Flash Running on One RTX 4090 and Host RAM Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="cpu" style="width:12px;height:12px;fill:#fff;"></i> STORY #3 · SYSTEMS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 HN 396점 · 101댓글 · 재양자화 없는 510.3GB 748B 모델을 24GB RTX 4090 1장으로 초당 78.76토큰 생성</span>
              <span class="platform-tag">Hacker News</span>
              <span class="platform-tag">Axel Labs / DeepSeek-V4.1-Flash</span>
            </div>

            <h2 class="article-headline">
              "24GB RTX 4090 한 장과 CPU RAM으로 748B 모델을 78.76 tok/s로 뽑다" — 무손실 초거대 추론의 판도를 바꾼 <code>Axel Engine</code>
            </h2>

            <div class="article-subheadline">
              공식 <code>FP8 + MXFP4</code> 510.3GB 가중치(SHA-256 검증)를 재양자화 없이 468.1GiB EPYC 호스트 메모리와 단일 RTX 4090(22.7GiB VRAM)에 분산해 128K 니들 테스트·6,862토큰 SVG 애니메이션까지 원샷 생성한 실측 리포트
            </div>
            <p class="article-snippet">
              700B급 프론티어 MoE 모델을 돌리려면 수억 원짜리 8×H200/B200 서버 노드가 필수라는 게 업계의 상식이었습니다. 그런데 <strong>Axel Labs</strong>가 공개한 리포트(HN 396점)는 이 통념을 산산조각 냈습니다. <code>deepseek-ai/DeepSeek-V4.1-Flash-1017</code>의 <strong>510.3GB 원본 가중치</strong>를 재양자화 없이 단일 AMD EPYC 9534 CPU 소켓(468.1GiB RAM)과 <strong>단 1장의 24GB RTX 4090 GPU</strong>만으로 구동해, 6,862토큰짜리 애니메이션 SVG를 <strong>디코딩 평균 78.76 tok/s(종단간 74.91 tok/s)</strong>로 91.61초 만에 뽑아낸 것입니다. 검증용 프롬프트·원본 SVG·체크섬 영수증까지 통째로 공개되며 로컬 초거대 추론 커뮤니티를 뒤흔들고 있습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 4장 꽂힌 서버에서 GPU 3장을 꺼버리고, 4090 단 한 장으로 748B를 깨우다
            </h3>
            <p>
              녹화된 시스템 대시보드의 GPU 모니터링 창에는 총 4장의 카드가 떠 있다. 그중 3장은 VRAM 사용량 <code>1 MiB</code>, 연산 점유율 <code>0%</code>로 완전히 잠들어 있다. 오직 단 한 장, 24GB VRAM을 탑재한 소비자용 <strong>NVIDIA GeForce RTX 4090</strong>만이 <code>22.7 GiB</code>를 채운 채 불을 뿜고 있고, 그 옆에는 단일 소켓 AMD EPYC 9534 호스트 메모리가 <code>468.1 GiB</code>(스왑 0B)를 떠받치고 있다.
            </p>
            <p>
              그 위에서 돌아가는 모델은 다름 아닌 <strong>748B 파라미터</strong>의 <code>DeepSeek-V4.1-Flash-1017</code>이다. 품질을 깎아내는 극단적 2비트·1.58비트 재양자화 트릭도 쓰지 않았다. 52개 분할 파일의 SHA-256 해시까지 일치하는 공식 배포 <strong>FP8 + MXFP4 원본 가중치 510.3 GB</strong> 그대로다. <strong>Axel Labs</strong>가 자체 추론 엔진 <code>Axel Engine</code>의 첫 공개 데모로 던진 질문—<em>"가중치 대부분이 시스템 RAM에 살 때, 단 한 대의 머신과 4090 1장은 748B 모델을 얼마나 빠르게 서빙할 수 있는가?"</em>—에 대한 답은 무려 <strong>디코딩 78.76 tok/s</strong>였다.
            </p>

            <div class="editorial-quote">
              <p>
                "펠리컨이 RTX 4090을 등에 메고 자전거를 타는 애니메이션 SVG 생성 요청에서, 모델은 첫 토큰 대기 4.50초를 포함해 <strong>총 91.61초 만에 6,862토큰을 78.76 tok/s(종단간 74.91 tok/s)로 토해냈다</strong>. 또한 127,993토큰짜리 합성 엔지니어링 로그에서 앞·중간·끝 세 지점의 키를 JSON으로 정확히 건져 올리는 추론도 단일 4090으로 완수했다."
              </p>
              <small>— Axel Labs 공식 실측 영수증 (2026.12 · EPYC 9534 + 1× RTX 4090 24GB · SHA-256 Verified)</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 'VRAM 8장 클럽'을 해체하는 이기종 메모리 계층 공학
            </h3>
            <p>
              물론 냉정한 시선으로 숫자의 이면을 뜯어볼 필요는 있다. 해커뉴스(101댓글)에서도 엔지니어들이 즉각 짚었듯, 단일 4090 + EPYC 9534(12채널 DDR5 메모리 대역폭) 조합에서 6,862토큰 SVG 생성이 <code>78.76 tok/s</code>까지 치솟은 데에는 <strong>짧은 출력 반복 패턴과 MoE 희소 활성화의 궁합</strong>이 작용했다. 실제로 Axel Labs 역시 공정성을 위해 별도로 공개한 18개 단문 코딩·산문 벤치마크(256토큰 출력 제한)에서는 평균 <strong>42.81 tok/s</strong>를 기록했다고 투명하게 병기했다.
            </p>
            <p>
              그럼에도 <strong>42.8~78.8 tok/s</strong>라는 수치는 충격적이다. 기존 범용 CPU-GPU 오프로딩(예: 표준 <code>llama.cpp</code> 단순 레이어 분할)에서는 510GB 모델을 시스템 RAM에 올려두면 초당 2~8토큰 수준으로 주저앉는 경우가 허다했다. 게다가 128K 컨텍스트 프리필(127,993토큰 입력 시 첫 토큰까지 196.90초, 이후 추론+JSON 디코딩 59.69 tok/s)까지 재현 가능한 <code>prompt.txt</code>·<code>receipt.json</code>·<code>SHA256SUMS.txt</code> 검증 패키지로 공개하면서 "단일 서버 워크스테이션의 개인 AI 소유권" 논쟁에 불을 붙였다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>22.7GiB VRAM</code> 핫스팟 고정 × <code>468.1GiB RAM</code> MoE 스트리밍
            </h3>
            <p>
              어떻게 24GB VRAM 카드 한 장으로 510.3GB 가중치를 초당 수십 토큰씩 굴릴 수 있었을까? 핵심은 초희소(Ultra-sparse) MoE 구조와 메모리 계층의 정밀한 역할 분담에 있다:
            </p>
            <ul>
              <li><strong>재양자화 제로(Native FP8 + MXFP4):</strong> DeepSeek-V4.1-Flash가 기본 채택한 초경량 <code>FP8</code> + 블록 스케일 <code>MXFP4</code> 포맷을 손실 변환 없이 그대로 로드해 모델 지능 저하를 원천 차단했다.</li>
              <li><strong>VRAM 상주 핫 레이어 vs Host RAM 콜드 익스퍼트:</strong> 총 510.3GB 중 모든 토큰이 매 스텝 밟는 어텐션·KV 캐시·공유 가중치는 <code>22.7 GiB</code> RTX 4090 VRAM 안에 꽉 채워 고정하고, 스텝마다 일부만 선택되는 거대 MoE 익스퍼트 가중치 <code>468.1 GiB</code>는 EPYC 9534의 다채널 DDR5 호스트 메모리에 스왑 없이 상주시켜 비동기 프리페치·CPU-GPU 파이프라이닝으로 병목을 감춘다.</li>
              <li><strong>증명 패킷(Proof Packet) 기반 투명 검증:</strong> <code>prompt.txt</code>, 바이트 단위 원본 출력 <code>pelican.svg</code>, 하드웨어·체크포인트 리비전·짧은 프롬프트 벤치마크가 담긴 <code>receipt.json</code>을 ZIP으로 배포해 누구든 수치 산출식을 검산할 수 있게 했다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Axel Engine 단일 RTX 4090(24GB) × EPYC RAM(468.1GiB) 748B 추론 토폴로지</span>
                <span class="schematic-badge">510.3GB FP8+MXFP4 · Decode 78.76 tok/s · 128K Needle Verified</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Pinned VRAM (22.7 / 24 GiB)</div>
                  <div class="schematic-desc">
                    단일 <strong>RTX 4090</strong>에 어텐션·KV 캐시 고정<br>
                    공유 레이어 및 핫 라우팅 연산 전담<br>
                    나머지 3개 GPU는 <code>1 MiB / 0%</code> 유휴 검증
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Host DDR5 RAM (468.1 GiB)</div>
                  <div class="schematic-desc">
                    단일 소켓 <strong>AMD EPYC 9534</strong> (스왑 0B)<br>
                    원본 <code>FP8 + MXFP4</code> MoE 익스퍼트 적재<br>
                    재양자화 없는 52개 파일 SHA-256 무결성
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Verified Output Throughput</div>
                  <div class="schematic-desc">
                    6,862토큰 SVG: <strong>78.76 tok/s</strong> (TTFT 4.5s)<br>
                    18종 단문 코딩·산문: <strong>42.81 tok/s</strong><br>
                    128K 로그 3키 추출: 199.95s 완주
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">공식 리서치 리포트 실화면 — Axel Engine 748B DeepSeek-V4.1-Flash 단일 RTX 4090 실측 데이터</span>
              </div>
              <img src="../assets/images/demo_axel_deepseek.png" alt="Axel Labs Unmodified 748B DeepSeek-V4.1-Flash on One RTX 4090 Report" class="showcase-img">
              <p class="showcase-caption">
                ▲ Axel Labs 공식 연구 페이지(axel-labs.com). 공식 FP8+MXFP4 체크포인트 510.3GB를 단일 RTX 4090(22.7GiB VRAM)과 EPYC 9534 호스트 RAM(468.1GiB) 위에서 실시간 78.76 tok/s로 구동한 녹화 영상과 검증 영수증(Proof Packet)이 공개되어 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 분기점: '개인 소유 프론티어 머신' vs 클라우드 GPU 과점
            </h3>
            <p>
              Axel Labs의 진짜 목표는 단순한 벤치마크 자랑이 아니다. 이들은 사용자의 이메일·캘린더·금융·프로젝트 맥락을 기억하는 개인 AI 에이전트 <code>Mynd</code>와 <code>Axel</code>을 <strong>타인의 클라우드 서버가 아니라 "사람이 직접 소유할 수 있는 기계"</strong> 위에서 돌리는 것을 비전으로 내걸었다.
            </p>
            <ul>
              <li><strong>DDR5 대용량 서버 RAM + 보급형 GPU의 경제학:</strong> 물론 512GB DDR5 서버 메모리와 EPYC CPU는 일반 게이밍 PC 가격은 아니며, 128K 컨텍스트 프리필에는 196.9초가 걸린다는 물리적 한계도 뚜렷하다. 하지만 수억 원대 8×H200 NVLink 노드 대신 수백만~1천만 원대 단일 소켓 워크스테이션으로 748B 원본 모델을 쾌적하게 돌릴 수 있다는 사실은, 기업 내부 망(Air-gapped) 및 개인 주권 AI 시장의 비용 곡선을 근본적으로 다시 쓴다.</li>
              <li><strong>엔진 공개 여부와 생태계 검증:</strong> 현재 공개된 것은 검증 패킷(<code>pelican.svg</code>, <code>receipt.json</code>)과 실측 녹화이며 <code>Axel Engine</code> 바이너리·소스는 아직 비공개 베타 단계다. 커뮤니티가 이를 vLLM·ik_llama.cpp·KTransformers와 직접 대조하려면 조속한 오픈소스화 또는 재현 바이너리 배포가 뒤따라야 한다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: HBM 독점 시대에 '시스템 RAM + GPU 1장'이 열어젖힌 뒷문
            </h3>
            <p>
              "700B 모델을 돌리려면 VRAM 600GB가 필요하다"는 말은, 모든 가중치를 GPU 안에 우겨넣던 시대의 낡은 공식일지 모른다.
            </p>
            <p>
              어제 MiniMax-M4가 SSD 룩어헤드 오프로딩으로 HBM 장벽을 우회한 데 이어, 오늘 Axel Labs가 단일 RTX 4090과 호스트 DDR5 RAM만으로 748B 원본 모델을 초당 78토큰으로 끌어낸 실증은 한 가지 진실을 가리킨다. <strong>초거대 AI의 다음 전장은 더 비싼 GPU를 사는 경쟁이 아니라, CPU·RAM·VRAM·SSD 사이의 데이터 이동을 누가 가장 영리하게 지휘하느냐의 시스템 공학 싸움이다.</strong>
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=DeepSeek+748B+single+RTX+4090+Axel+Engine" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 리포트 &amp; 검증 패킷
              </a>
              <a href="https://news.ycombinator.com/item?id=50751970" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="message-square"></i> Hacker News 토론 (396점)
              </a>
            </div>

          </div> <!-- .editorial-content -->
        </div> <!-- .article-detail -->
      </article>
"""
