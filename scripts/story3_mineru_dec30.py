# -*- coding: utf-8 -*-
# Story 3: opendatalab/MinerU

STORY_3_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 3] opendatalab/MinerU                                -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_mineru_dec30.jpg" alt="MinerU Document Parsing Engine Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="file-text" style="width:12px;height:12px;fill:#fff;"></i> DOCUMENT AI #3</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🔥 일간 +1,150★ (누적 ★89,025 · MinerU 4.5.7 출시)</span>
              <span class="platform-tag">Python / ONNX GPU · PDF/Office/WPS/LaTeX</span>
              <span class="platform-tag">opendatalab / MinerU</span>
            </div>

            <h2>
              "에이전트 RAG의 진짜 병목은 LLM이 아니라 뒤틀린 PDF 표와 수식이었다" : 통합 문서 파싱 표준 <code>MinerU 4.5.7</code>
            </h2>

            <div class="article-subheadline">
              초장문·기울어진 스캔부터 PDF 변환 없는 Word·WPS·Apple iWork·LaTeX·EPUB 직접 파싱까지 — 반절 모델 크기로 2~3배 빠른 <code>MinerU 4.5</code> 에이전트 문서 인프라
            </div>
            <p class="article-snippet">
              어제 <code>4.5.7</code> 마이너 릴리즈와 함께 오늘 GitHub Python 트렌딩 상위권(일간 <strong>+1,150스타</strong>, 누적 <strong>89,025스타</strong>)을 재점령한 OpenDataLab의 <strong><code>MinerU</code></strong>는 AI 에이전트가 실제 기업·학술 문서를 읽다 환각을 일으키는 근본 원인인 '레이아웃 붕괴'를 해결합니다. 1.1MB로 경량화된 코어 패키지와 반절 크기로 기존 2.5 버전을 넘어선 <code>Basic</code> 모델(GPU 속도 2~3배 향상), 그리고 페이지·블록 단위 원문 인용 CLI/스킬을 통해 에이전트의 문서 독해력을 한 단계 끌어올렸습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 다단 논문과 합쳐진 표 앞에서 무너지는 최첨단 AI 에이전트
            </h3>
            <p>
              수백만 토큰 컨텍스트를 자랑하는 프런티어 LLM에 80페이지짜리 재무제표 PDF나 2단 편집된 물리학 논문, 혹은 스마트폰으로 비스듬히 찍은 계약서 스캔본을 던져 보면 뼈아픈 현실이 드러난다. 일반 PDF 텍스트 추출기는 2단 컬럼의 왼쪽과 오른쪽 문장을 가로로 이어 붙여 횡설수설을 만들고, 병합된 셀(Merged Cell)이 들어간 표는 열 정렬이 어그러져 숫자가 옆 항목으로 밀려나며, 복잡한 적분 수식은 깨진 유니코드 기호로 변한다.
            </p>
            <p>
              "쓰레기가 들어가면 쓰레기가 나온다(Garbage in, garbage out)"는 격언이 가장 잔혹하게 적용되는 곳이 바로 기업용 RAG와 자율 리서치 에이전트다. 누적 8만 9천 스타를 돌파하며 사실상 오픈소스 문서 파싱 표준으로 자리 잡은 <strong><code>opendatalab/MinerU</code></strong>는 어제 <code>4.5.7</code> 업데이트를 기점으로 단순한 'PDF-to-Markdown 변환기'를 넘어, PDF·오피스·전자책·수식 소스를 AI 에이전트가 즉시 인용하고 검증할 수 있는 구조화된 지식 베이스로 바꾸는 전용 엔진으로 거듭났다.
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>에이전트에게 긴 문서를 몇 페이지씩 끊어 읽히고, 표와 수식을 원본 블록과 대조하며, 모든 결론 뒤에 정확한 페이지 번호와 구절 인용을 달게 하라. MinerU 4.5는 복잡한 현실 문서를 AI가 즉시 쓸 수 있는 마크다운과 구조화 JSON으로 바꾼다.</strong>"
              </p>
              <small>— opendatalab/MinerU 4.5 공식 에이전트 워크플로우 가이드</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 개발자들은 4.5 버전의 '경량화와 비정형 내성'에 열광하는가
            </h3>
            <p>
              그동안 고성능 문서 OCR·레이아웃 모델은 수 기가바이트에 달하는 무거운 VLM 파이프라인과 느린 추론 속도 때문에 로컬 노트북이나 가벼운 에이전트 툴로 돌리기에 부담이 컸다. <code>MinerU 4.5</code>는 이 공식을 완전히 뒤집었다.
            </p>
            <p>
              새로 재정비된 <code>Basic</code> 티어는 전체 소형 모델 번들을 약 <strong>400MB</strong> 수준으로 유지하면서도 <code>OmniDocBench 1.6</code> 기준 <strong>93.07점</strong>을 기록해 이전 세대 주력 모델인 <code>MinerU 2.5</code>를 절반 크기로 앞질렀다. 동시에 ONNX GPU(Windows/Linux)는 4.4 대비 약 3배, Mac Torch GPU는 2배 빨라졌다. 특히 스캔본의 기울기·원근 왜곡(Skew &amp; Perspective) 자동 보정과 초장문·초광폭·접지(Foldout) 도면 지원이 더해져, <code>Real5-OmniDocBench</code> 열화 테스트에서도 95.07점(Standard 티어 기준, 하락폭 -0.67%)이라는 압도적 안정성을 입증했다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 4단계 티어링, 네이티브 오피스 직독, FTS v5 문서 라이브러리
            </h3>
            <p>
              <code>MinerU 4.5.7</code>은 기존 PDF 변환 파이프라인의 병목을 우회하고 코딩 에이전트와의 결합력을 극대화하는 3대 구조적 혁신을 담고 있다:
            </p>
            <ul>
              <li><strong>1) PDF 중간 변환 없는 네이티브 다중 포맷 파싱:</strong> Microsoft Office, WPS Office(<code>.wps</code>, <code>.et</code>, <code>.dps</code>), OpenDocument, Apple iWork(Pages/Numbers/Keynote), RTF, LaTeX 원본, EPUB 전자책, 웹 문서까지 LibreOffice PDF 변환 단계를 거치지 않고 직접 파싱해 레이아웃 손실과 변환 시간을 제거한다.</li>
              <li><strong>2) 1.1MB 초경량 코어 &amp; 4단계 티어 아키텍처:</strong> WebUI를 별도 옵션 패키지(<code>mineru-webui</code>)로 분리해 코어 휠 크기를 3.8MB에서 <strong>1.1MB</strong>로 줄였으며, 작업 난이도와 하드웨어 사양에 따라 <code>flash</code>·<code>basic</code>·<code>standard</code>·<code>advanced</code> 4개 티어를 선택한다. PDF 내 추출 이미지는 기본 WebP로 저장해 저장 공간을 절감한다.</li>
              <li><strong>3) <code>mineru</code> 에이전트 스킬 &amp; Doclib 다국어 FTS v5 검색:</strong> <code>npx skills add opendatalab/MinerU --skill mineru</code> 한 줄로 코딩 에이전트에 스킬을 장착하면, 에이전트가 <code>mineru-kit parse</code>로 <code>middle_json</code> 구조화 블록을 뽑고 Doclib의 다국어 전문 검색(FTS v5)을 조회해 원문 페이지 좌표를 정확히 인용한다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">MinerU 4.5 멀티포맷 문서 해체 &amp; 에이전트 인용(Grounding) 파이프라인</span>
                <span class="schematic-badge">Core 1.1MB · Basic 400MB · OmniDocBench 95.71</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Native Format Ingest</div>
                  <div class="schematic-desc">
                    <strong>PDF/OFD · 스캔 사진 · Office · WPS · iWork</strong><br>
                    초장문/접지/원근 왜곡 자동 보정<br>
                    PDF 중간 변환 없이 LaTeX·EPUB 직독
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Tiered Layout &amp; OCR</div>
                  <div class="schematic-desc">
                    <strong>Flash · Basic(400MB) · Standard · Advanced</strong><br>
                    ONNX GPU 3&times; / Mac Torch 2&times; 가속<br>
                    다단 읽기 순서·병합 표·수식·그림(WebP) 분리
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Agent Skill &amp; Doclib FTS</div>
                  <div class="schematic-desc">
                    <strong>Markdown + <code>middle_json</code> + 블록 좌표</strong><br>
                    다국어 FTS v5 전문 검색 · 오프라인 WebUI 대조<br>
                    원문 페이지 정확한 출처 인용 보장
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="file-search" class="showcase-icon"></i>
                <span class="showcase-title">공식 MinerU 4.x 웹 포털 및 지원 포맷 허브 — opendatalab.github.io/MinerU</span>
              </div>
              <img src="../assets/images/demo_mineru_dec30.png" alt="MinerU 4.x official portal and supported document formats showcase" class="showcase-img">
              <p class="showcase-caption">
                ▲ MinerU 4.x 공식 포털 화면. PDF/OFD와 스캔 이미지뿐 아니라 Word·PPT·Excel·WPS·OpenDocument·Apple iWork·LaTeX·EPUB까지 단일 로컬 CLI 및 Hugging Face/ModelScope 라이브 데모에서 처리한다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 데이터 주권과 상용 OCR API 대체: "민감 문서를 클라우드 밖에 남기지 않는다"
            </h3>
            <p>
              기업의 법무 계약서, M&amp;A 실사 자료, 미공개 R&amp;D 특허 명세서를 외부 상용 클라우드 OCR이나 폐쇄형 멀티모달 API로 전송하는 것은 보안 컴플라이언스상 거대한 걸림돌이었다. <code>MinerU</code>는 400MB대 소형 모델과 로컬 ONNX/Torch 실행만으로 상용 API를 뛰어넘는 표·수식 파싱 정밀도를 제공하며, 파싱 전 원격 전송 시 반드시 사용자 확인을 구하는 프롬프트 가드레일까지 공식 에이전트 스킬에 내장했다.
            </p>
            <ul>
              <li><strong>에이전트 시대 인프라로의 전환:</strong> 과거에는 '논문 한 편을 마크다운으로 변환하는 도구'로 쓰였다면, 4.5.7의 <code>Doclib FTS v5</code>와 <code>mineru-kit</code> 구조화 JSON 출력은 사내 전체 지식 폴더를 AI 코딩 에이전트가 자율적으로 탐색하고 페이지 번호까지 검수하는 로컬 지식 인프라의 표준으로 자리매김하고 있다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: "문서를 읽는 눈이 정밀해질 때, AI의 거짓말은 사라진다"
            </h3>
            <p>
              모델의 추론 능력이 상향 평준화될수록 현업 자동화의 성패는 <strong>'문서 속 표 한 칸과 각주 한 줄을 얼마나 왜곡 없이 LLM의 컨텍스트 창에 밀어 넣는가'</strong>에서 갈린다.
            </p>
            <p>
              8만 9천 개의 스타와 <code>4.5.7</code>의 가속 엔진을 장착한 <strong><code>MinerU</code></strong>는 비정형 문서라는 마지막 아날로그 장벽을 깨고, 모든 오피스·학술 자료를 에이전트 네이티브 데이터로 평탄화하고 있다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=MinerU+OpenDataLab+PDF+Markdown+AI+agent" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://opendatalab.github.io/MinerU/demo/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="globe"></i> 공식 라이브 웹 데모
              </a>
              <a href="https://github.com/opendatalab/MinerU" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
