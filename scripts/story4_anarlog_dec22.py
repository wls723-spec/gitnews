# -*- coding: utf-8 -*-
# Story 4: fastrepl/anarlog (Local-First Native Rust/GPUI AI Meeting Notepad)

STORY_4_HTML = r"""
      <!-- ========================================================== -->
      <!-- [STORY 4] fastrepl/anarlog : LOCAL-FIRST RUST/GPUI         -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_anarlog_dec22.jpg" alt="Anarlog Local-First Rust GPUI Meeting Notepad Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="mic" style="width:12px;height:12px;fill:#fff;"></i> LOCAL-FIRST #4</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">🦀 오늘 ★791 (총 ★12,486 · MIT) · desktop_v2.0.20</span>
              <span class="platform-tag">Rust (GPUI) / Meeting AI Notepad</span>
              <span class="platform-tag">fastrepl / anarlog</span>
            </div>

            <h2 class="article-headline">
              "Zoom 회의방에 어색한 녹음 봇을 들이지 마라" : 네이티브 Rust·GPUI와 로컬 SQLite로 Granola를 겨냥한 <code>anarlog</code>
            </h2>
            <p class="article-snippet">
              유료 AI 회의록 서비스들은 Zoom·Google Meet에 민망한 제3자 봇을 끼워 넣거나, 내 기밀 회의 전사본을 무조건 미국 AWS 클라우드에 저장합니다. Rust UI 엔진 <strong>GPUI</strong>로 빚어낸 <strong><code>fastrepl/anarlog</code></strong>는 macOS·Windows·Linux에서 시스템 오디오를 직접 낚아채 온디바이스(Soniqo·Whisper)로 전사하고 로컬 SQLite와 Markdown에 보관하며 오늘 <strong>+791스타</strong>(총 12,486스타)를 모았습니다.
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
              <i data-lucide="flame"></i> 1. 리드: "잠깐, 회의 참여자 목록에 있는 저 'Notetaker Bot'은 누구죠?"
            </h3>
            <p>
              중요한 고객사 미팅이나 민감한 인사·아키텍처 회의를 막 시작하려는 순간, 화상회의 대기실에 정체불명의 <em>'AI Notetaker'</em>가 입장 승인을 기다리고 있는 광경은 이제 낯설지 않다. 상대방은 속으로 경계심을 세우고, 대화가 끝나면 녹음과 대화 내용은 어딘가 서드파티 클라우드 서버로 빨려 들어간다. 클라우드 봇 없이 시스템 오디오를 잡는다는 Granola 같은 상용 앱조차 결국 모든 회의 노트와 전사를 미국 AWS 클라우드와 자체 모델 파이프라인에 가둬 둔다.
            </p>
            <p>
              MIT 라이선스 오픈소스 프로젝트 <strong><code>fastrepl/anarlog</code></strong>는 지난 12월 18일 <code>desktop_v2.0.20</code> 릴리스와 함께 이 판에 균열을 내고 있다. 오늘 GitHub Rust 트렌딩 최상위와 전체 트렌딩 8위(<strong>+791스타</strong>, 총 12,486스타)를 기록한 Anarlog의 해법은 단호하다. <strong>"봇은 참가하지 않는다. 오디오는 내 기기 밖으로 나가지 않는다. 그리고 앱은 무거운 Electron이 아닌 Rust + GPUI 네이티브다."</strong>
            </p>

            <div class="editorial-quote">
              <p>
                "<strong>회의에 어떤 봇도 들어오지 않는다. anarlog는 기기 오디오를 직접 캡처하고, 로컬에서 전사하며, 모든 노트와 전사본을 당신 컴퓨터의 로컬 SQLite 데이터베이스에 저장한다. 언제든 Markdown으로 내보내고 코드 전체를 감사할 수 있다.</strong>"
              </p>
              <small>— fastrepl/anarlog 공식 저장소 &amp; Granola/Otter 비교 매트릭스 중</small>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 AI 회의록 시장은 'Electron 웹앱'에서 '네이티브 로컬-퍼스트'로 회귀하는가
            </h3>
            <p>
              하루 종일 화상회의와 코드 에디터, 브라우저를 띄워 놓는 개발자와 프로덕트 팀에게 RAM을 기가바이트 단위로 삼키는 Electron 기반 회의록 앱은 치명적인 짐이다. 더 큰 문제는 보안 규정과 프라이버시다. 법무·금융·보안·반도체 팀에서는 사내 기밀이나 고객 PII가 섞인 회의 음성이 외부 SaaS DB로 올라가는 순간 사내 보안 감사에 걸린다.
            </p>
            <p>
              Anarlog는 웹사이트 <code>anarlog.so</code>와 README에 경쟁 제품인 Granola, Otter와의 비교표를 정면으로 걸어 두었다. Granola·Otter가 "소스 코드 비공개 + 미국 AWS 클라우드 저장 + 자체 클라우드 모델 강제"인 반면, Anarlog는 <strong>MIT 오픈소스 + 로컬 SQLite + 온디바이스 음성인식(Soniqo / Apple Speech / Whisper) + 로컬 LLM(Ollama, LM Studio) 또는 BYOK API</strong> 조합으로 완전한 데이터 주권을 돌려주었다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: <code>desktop-gpui</code> Rust 워크스페이스와 크로스플랫폼 온디바이스 전사
            </h3>
            <p>
              저장소 내부(<code>apps/desktop/Cargo.toml</code>과 <code>crates/*</code>)를 열어보면 <code>anarlog</code>는 단순 스크립트가 아닌 대규모 Rust 모듈형 아키텍처로 짜여 있다:
            </p>
            <ul>
              <li><strong>1) <code>desktop-gpui</code> 네이티브 렌더링 &amp; 다중 크레이트 오디오 엔진:</strong> Zed 에디터로 유명한 GPU 가속 UI 프레임워크 <strong>GPUI</strong>로 데스크톱 앱을 구축해 즉각적인 스크롤과 저전력 구동을 확보했다. 하부에는 음향 반향 제거(<code>crates/aec</code>), 오디오 청킹(<code>crates/audio-chunking</code>), 오디오 디바이스 캡처(<code>crates/audio-device</code>), 캘린더·노션·화자분리(<code>pyannote</code>) 크레이트들이 정교하게 모듈화되어 있다.</li>
              <li><strong>2) 봇 없는 로컬 오디오 캡처 + 온디바이스 전사:</strong> Apple Silicon Mac에서는 <code>Soniqo</code>와 <code>Apple Speech</code>로 실시간 라이브 온디바이스 전사를 돌리고, Windows 및 Linux(x86-64 AVX2/FMA/F16C/BMI2 지원 CPU)에서는 내장 Whisper 모델이 배치 단위로 인터넷 연결 없이 음성을 텍스트로 바꾼다.</li>
              <li><strong>3) 로컬 SQLite + 하이브리드 AI 요약:</strong> 사용자가 미팅 중 끄적인 짧은 메모(예: <em>"ui update - moble api new dash"</em>)와 전사된 대화 맥락을 결합해 구조화된 회의록으로 정리한다. 요약 모델 역시 Ollama·LM Studio 같은 로컬 서버나 내 API 키를 그대로 연결하며, 계정 없는 순수 로컬 사용 시 클라우드는 아예 꺼진다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">Anarlog v2.0 로컬-퍼스트 Bot-Free 회의 인텔리전스 아키텍처</span>
                <span class="schematic-badge">Rust + GPUI · Soniqo / Whisper · Local SQLite · BYOK / Ollama</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. Zero-Bot Audio Tap</div>
                  <div class="schematic-desc">
                    <strong>OS 시스템 오디오·마이크 직결</strong><br>
                    통화 참여자 목록에 봇 미노출<br>
                    <code>crates/aec</code> · <code>audio-chunking</code> 처리
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. On-Device ASR</div>
                  <div class="schematic-desc">
                    <strong>Apple Silicon 라이브 / Whisper</strong><br>
                    외부 음성 업로드 없이 로컬 전사<br>
                    GPU 가속 Rust GPUI 메모 에디터
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Local SQLite &amp; BYOK</div>
                  <div class="schematic-desc">
                    <strong>평문 Markdown 내보내기 지원</strong><br>
                    Ollama · LM Studio · 개인 API 키 요약<br>
                    Pro 클라우드 동기화는 완전 선택 옵션
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="file-text" class="showcase-icon"></i>
                <span class="showcase-title">공식 라이브 화면 — anarlog.so 회의 메모·실시간 전사·AI 요약 인터페이스</span>
              </div>
              <img src="../assets/images/demo_anarlog_dec22.png" alt="Anarlog official website showing meeting agenda, live transcript, and structured AI summary" class="showcase-img">
              <p class="showcase-caption">
                ▲ anarlog.so 공식 웹페이지의 실제 제품 인터페이스 화면. 회의 참가 봇 없이 기기 오디오를 잡아내며, 사용자가 짧게 끄적인 메모와 실시간 전사본을 결합해 깔끔한 구조화 회의록으로 정리하는 모습을 확인할 수 있다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 시장 포지셔닝: '개인 데이터의 사유화'를 거부한 오픈소스 전략
            </h3>
            <p>
              최근 생산성 SaaS 스타트업들의 수익 공식은 "무료로 록인(Lock-in)한 뒤 사용자의 모든 회의 기억을 자사 클라우드에 가두어 구독료를 올리는 것"이다. 반면 Anarlog는 macOS Homebrew(<code>brew install --cask anarlog</code>), Debian/Ubuntu 서명 APT 저장소, Windows 설치판까지 모두 무료 로컬 클라이언트로 풀고 MIT 라이선스를 유지하는 대신, 암호화된 다중 기기 CloudSync와 팀 공유를 원하는 사용자에게만 선택형 Pro 플랜을 제안한다.
            </p>
            <ul>
              <li><strong>벤더 록인 제로와 투명성:</strong> 경쟁사들이 SOC 2 배지를 내세우면서도 결국 자사 서버 보관을 강제하는 것과 달리, Anarlog는 아예 서버에 데이터를 보내지 않는 옵션과 감사 가능한 소스 코드를 제공함으로써 "신뢰할 필요가 없는 보안(Zero-Trust Local)"을 구현했다.</li>
              <li><strong>에이전트 시대의 개인 기억 원천:</strong> 로컬 SQLite와 Markdown으로 쌓인 회의록은 향후 개발자의 로컬 코딩 에이전트나 개인 비서가 제품 기획 맥락을 바로 읽어가는 1차 기억 저장소로 자연스럽게 연결된다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 가장 조용한 도구가 회의의 본질을 되돌려준다
            </h3>
            <p>
              회의록 도구는 대화의 주인공이 아니라 투명한 종이 한 장이어야 한다. 누군가 녹음 봇을 초대할 때마다 묘하게 경직되던 회의실 공기를 바꾸는 건 거창한 AI 기능이 아니라, 그저 내 노트북 안에서 조용히 귀를 기울이고 내 디스크에만 기록을 남기는 단단한 네이티브 앱 한 편이다.
            </p>
            <p>
              오늘 오후 화상회의가 잡혀 있다면, 봇을 부르는 대신 내 컴퓨터 안에 조용한 Rust 메모장을 한 권 펴 두는 쪽을 택해 보자.
            </p>

            <div class="project-links">
              <a href="https://anarlog.so" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="play"></i> Anarlog 공식 사이트 &amp; 다운로드
              </a>
              <a href="https://www.youtube.com/results?search_query=fastrepl+anarlog+meeting+ai+notepad" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://github.com/fastrepl/anarlog" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
