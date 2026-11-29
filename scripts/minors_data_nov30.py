# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-11-30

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
          직전 발행(11월 29일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: gracelungu/cosprite -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 28개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 7.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.94 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Claude Code·Codex가 그린 도트 스프라이트를 실시간 픽셀 에디터로 받아 ⌘Z로 다듬는다&quot; : cosprite</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">gracelungu/cosprite — 별도 API 키 없이 로컬 에이전트 CLI와 실시간 동기화되는 게임 아트·스프라이트 협업 에디터 (MIT)</span>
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
            <h3 class="minor-detail-headline">AI 에이전트의 파일 시스템 작업과 인간의 ⌘Z 픽셀 아트를 결합한 게임 엔진 맞춤형 협업 스튜디오</h3>
            <div class="minor-detail-subheadline">MIT · TypeScript (Node 20+) · Godot / Unity / Unreal Paper2D / GameMaker / Phaser 레이아웃 지원</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI에게 게임 스프라이트나 애니메이션 시트를 맡기면 챗 창에 이미지를 뱉고 끝나버려 미세 수정과 엔진 폴더 배치가 번거로웠습니다. <strong><code>gracelungu/cosprite</code></strong>는 로컬에 로그인된 Claude Code·Codex·Gemini CLI를 직접 호출해 프로젝트 폴더에 아트를 생성·애니메이션하게 하고, 사용자는 <code>127.0.0.1:4777</code> 웹 에디터(레이어·프레임·어니언 스킨·팔레트·Aseprite/LDtk 미리보기)에서 결과물을 실시간으로 검수하며 <code>⌘Z</code> 실행 취소까지 걸 수 있습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[협업 루프]</strong> Local Agent CLI (MCP/Skills) &harr; Project Asset Folder (Godot/Unity) &harr; Live Pixel Editor (Layers/Onion Skin/⌘Z)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  API 키 재입력 없이 기존 CLI 구독 세션을 그대로 재사용하면서, 에이전트 출력물을 즉시 편집 가능한 게임 제작 파이프라인에 통합했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://cosprites.openviewport.com" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> cosprite 공식 사이트
              </a>
              <a href="https://github.com/gracelungu/cosprite" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: poublishedgait/Glide -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 11개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.4시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 2.48 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;유료 Screen Studio를 순수 Rust 네이티브로 재현한 macOS 제품 데모 녹화기&quot; : Glide</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">poublishedgait/Glide — 클릭 추적 스프링 줌·모션 블러·Whisper 로컬 자막·VideoToolbox 제로카피 인코딩을 단일 창에 담은 오픈소스 레코더 (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">Screen Studio의 동작을 분석해 제로카피 GPU→VideoToolbox 파이프라인과 온디바이스 Whisper를 결합한 Rust 스튜디오</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Rust (macOS Native) · Display/Window/iPhone USB 녹화 · H.264/HEVC 4K 60fps &amp; Delta GIF</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  화려한 자동 줌과 커서 스무딩으로 데모 영상 업계 표준이 된 Screen Studio는 고가의 상용 구독 정책이 장벽이었습니다. <strong><code>poublishedgait/Glide</code></strong>는 클린룸 Rust 네이티브 구현으로 디스플레이·특정 창·USB iPhone 화면까지 녹화하고, 클릭 클러스터 기반 스프링 줌, 타이핑 가속, 민감 정보 모자이크(이동 감지 경고 포함), 로컬 Whisper/Apple Speech 자막 생성까지 단일 창에 통합했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[제로카피 GPU 파이프라인]</strong> Screen/iPhone Capture &rarr; Spring Cursor/Zoom + Masking + Whisper Captions &rarr; VideoToolbox Zero-Copy MP4/GIF
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  GPU 프레임을 CPU로 왕복시키지 않는 VideoToolbox 직결 인코딩으로 실시간보다 수 배 빠른 내보내기 속도를 달성해 오픈소스 맥 크리에이터 도구 중 단연 돋보입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://glide-goshen-labs.vercel.app" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> Glide 소개 페이지
              </a>
              <a href="https://github.com/poublishedgait/Glide" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: c1982/imece -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 6개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.0시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 1.19 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;중앙 서버 없이 서로 다른 PC의 코딩 에이전트끼리 작업을 주고받는 P2P 마을 품앗이&quot; : imece</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">c1982/imece — IPFS 탐색과 NAT 홀펀칭으로 Claude Code·Cursor·Codex를 암호화된 P2P 태스크 네트워크로 묶는 Go MCP 도구 (MIT)</span>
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
            <h3 class="minor-detail-headline">릴레이 서버와 클라우드 계정 없이 단일 비밀키와 MCP만으로 다중 머신 에이전트를 연결하는 분산 태스크 보드</h3>
            <div class="minor-detail-subheadline">MIT · Go · IPFS Discovery + NAT Traversal · ASD-STE100 규격 태스크 카드 &amp; 서명된 Git 커밋 반환</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  마을 공동 노동(품앗이)을 뜻하는 터키어 <em>İmece</em>에서 이름을 딴 <strong><code>c1982/imece</code></strong>는 한 대의 PC에서 작업을 잘게 쪼개 카드를 발행하면, 다른 노트북이나 팀원의 컴퓨터에서 대기 중인 에이전트가 작업을 수령해 Git 브랜치 커밋으로 돌려주는 P2P 오케스트레이터입니다. 대기 워커는 <code>imece wait</code> 셸 루프로 돌기 때문에 작업이 오기 전까지 LLM 토큰 비용이 0원입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Serverless P2P Mesh]</strong> <code>/imece-todo</code> (MCP) &harr; IPFS Peer Discovery + NAT Punch &harr; <code>/imece-claim</code> (Signed Branch Commit)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  태스크 명세를 모호성 없는 간소화 기술 영어(ASD-STE100) 규격으로 표준화해 이기종 모델(Claude·Codex) 간 작업 해석 오차를 줄인 점이 돋보입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/c1982/imece" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: odilovicc/peek -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 89개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.32 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;노치 아래 다이내믹 아일랜드로 맥북을 얼굴로 잠금 해제하고 앱까지 보호한다&quot; : Peek</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">odilovicc/peek — Secure Enclave 암호화와 3D 고개 회전 생체 검사, 침입자 텔레그램 경보까지 온디바이스로 돌리는 Swift macOS 앱</span>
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
            <h3 class="minor-detail-headline">macOS 노치 UI와 Secure Enclave를 결합해 잠금 화면·관리자 인증·개별 앱 잠금을 자동화한 로컬 비전 유틸리티</h3>
            <div class="minor-detail-subheadline">Swift (macOS 15+ · Command Line Tools 빌드) · Secure Enclave + Touch ID 키 보호 · 3D Liveness 체크</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  MacBook에는 아직 애플 공식 Face ID가 없습니다. <strong><code>odilovicc/peek</code></strong>는 웹캠과 로컬 얼굴 인식 모델(~7MB)을 이용해 노치 부근에 '아일랜드' 인터페이스를 띄우고, 잠금 화면과 시스템 권한 창·특정 앱 잠금(블러 처리)을 시선만으로 해제합니다. 얼굴 벡터와 비밀번호는 Touch ID 기반 Secure Enclave 키로 암호화되며 낯선 얼굴이나 스푸핑 시도는 텔레그램으로 경보 사진을 전송합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[On-Device Lock Flow]</strong> Webcam + 3D Head-Turn Liveness &rarr; Secure Enclave Key Decrypt &rarr; Notch Island Unlock / App Blur Guard
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  README에 일반 웹캠의 한계(깊이 센서 부재)와 비공개 SkyLight API 의존 위험을 솔직히 명시하면서도, Xcode 없이 한 줄 스크립트로 설치·서명되는 실용성으로 반나절 만에 89스타를 모았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/odilovicc/peek" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: rubai5/Rust-CFilter -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 70개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 16.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.17 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;삭제까지 지원하면서 오탐율 3% 미만 영역에선 블룸 필터보다 작다&quot; : Rust-CFilter</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">rubai5/Rust-CFilter — 1바이트 지문 4-슬롯 버킷과 손상 직렬화 방어 복원, C ABI까지 갖춘 Rust 뻐꾸기 필터(Cuckoo Filter) (MIT)</span>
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
            <h3 class="minor-detail-headline">전통적 Bloom Filter의 '삭제 불가' 한계를 깨고 방어적 직렬화 복원과 C 바인딩을 제공하는 고밀도 집합 검사 엔진</h3>
            <div class="minor-detail-subheadline">MIT · Rust + C ABI (cuckoofilter_cabi) · 4-Fingerprint Bucket · Zero-Panic Import</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  블룸 필터는 공간 효율이 뛰어나지만 원소를 삭제할 수 없어 캐시 무효화나 동적 블랙리스트 시스템에 쓰기 까다롭습니다. <strong><code>rubai5/Rust-CFilter</code></strong>는 Bin Fan 등의 CMU 논문 <em>"Cuckoo Filter: Practically Better Than Bloom"</em>을 구현해 동적 추가·삭제와 <code>test_and_add</code>를 지원하며, 특히 손상되거나 잘린 바이트 버퍼를 복원할 때도 패닉이나 음수 카운터 없이 안전하게 축소 복구되는 방어적 직렬화를 탑재했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Cuckoo Hashing]</strong> Key Fingerprint (1B) &rarr; 4-Slot Compact Bucket &harr; Add / Lookup / Delete + Safe Export/Import + C ABI
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>cuckoofilter_cabi</code>를 통해 C/C++·Python·Go 등 타 언어 런타임에서도 메모리 안전성을 유지한 채 저지연 멤버십 필터로 즉시 임베드할 수 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/rubai5/Rust-CFilter" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: JustVugg/bunshin -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 10개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 0.81 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;부팅하지 말고 실행 중인 리눅스 데스크톱을 0.1초 만에 분신술처럼 복제하라&quot; : bunshin</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">JustVugg/bunshin — colibri 제작자 JustVugg가 C(~2,000줄)와 Go 표준 라이브러리만으로 짠 AI 에이전트용 밀리초 KVM 마이크로VM (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">라이브 메모리·디스크 포크로 0.1초 만에 Firefox 데스크톱을 복제하고 15개 MCP 도구와 실시간 개입 콘솔을 제공</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · ~2,000 LOC C KVM Engine + Go Stdlib · Zero Docker · 15 MCP Tools &amp; Live Console</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  744B MoE SSD 스트리밍 엔진 <code>colibri</code>(★46.5k)로 유명해진 <code>JustVugg</code>의 신작입니다. Docker나 무거운 VM 이미지 대신 약 2,000줄의 순수 C KVM 엔진 위에서 브라우저가 열린 템플릿 머신을 단 한 번 부팅한 뒤, 이후 모든 AI 에이전트 데스크톱(1280×800)은 <strong>실행 중인 템플릿의 메모리와 디스크를 공유하며 0.1초 만에 라이브 포크(분신)</strong>합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[0.1s VM Fork]</strong> Running Template VM &rarr; CoW Memory/Disk Fork (0.1s) &harr; 15 MCP Tools + Live Takeover Web Console
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  도메인 기반 아웃바운드 방화벽, 유휴 VM 일시정지/0.4초 디스크 복원, 그리고 사용자가 마우스를 빼앗아 직접 조작하는 웹 콘솔까지 외부 의존성 제로로 구현해 CUA 인프라의 새로운 기준을 제시합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/JustVugg/bunshin" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: finktheartist/aura-clash-ui -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 95개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.56 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;버튼을 누르면 히트스톱과 컷인, 'ドゴォン!' 작화가 터지는 웹 컴포넌트 12종&quot; : Aura Clash UI</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">finktheartist/aura-clash-ui — 이미지·비디오 없이 순수 WebGL2 셰이더와 Canvas2D 작화로 애니메이션 격투 게임 타격감을 구현한 드롭인 UI (MIT)</span>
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
            <h3 class="minor-detail-headline">평범한 버튼·슬라이더·체크박스에 WebGL2 기(Ki) 오라와 사쿠가 파편, 30종 사운드를 이식한 제로 의존성 커스텀 엘리먼트</h3>
            <div class="minor-detail-subheadline">MIT · Vanilla ES Modules (Zero Deps) · WebGL2 Shaders + Canvas2D Sakuga + llms.txt</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI가 생성한 천편일률적인 보라색 Tailwind 카드에 질린 프론트엔드 개발자들 사이에서, <strong><code>finktheartist/aura-clash-ui</code></strong>가 하루 만에 95스타를 휩쓸었습니다. 평상시엔 단정한 <code>&lt;aura-button&gt;</code>·<code>&lt;aura-slider&gt;</code>이지만 상호작용하는 순간 두 개의 에너지 빔이 격돌하거나 2프레임 흑백 임팩트 프레임·수정 파편·가타카나 효과음 SVG가 터져 나옵니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Procedural FX Stack]</strong> Custom Elements (<code>&lt;aura-*&gt;</code>) &rarr; WebGL2 Beams/Auras + Canvas2D Debris + Synth Audio Fallback
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  외부 이미지나 MP4 에셋 없이 코드만으로 모든 이펙트를 렌더링하며 shadcn CLI 호환 및 <code>llms.txt</code>까지 갖춰 코딩 에이전트에게 곧바로 쥐여주기도 좋습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://aura-clash-ui.vercel.app" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 라이브 갤러리 체험
              </a>
              <a href="https://github.com/finktheartist/aura-clash-ui" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: shifulegend/claude-ready -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 89개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.39 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;비대한 CLAUDE.md 대신 저장소를 감사해 린(Lean) 규칙·훅·권한을 한 번에 세팅한다&quot; : claude-ready</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">shifulegend/claude-ready — 기존 설정 낭비 진단 후 경로별 스코프 규칙과 Pre/PostToolUse 훅을 스캐폴딩하는 /claude-ready 스킬 (MIT)</span>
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
            <h3 class="minor-detail-headline">200줄 넘는 중복 프롬프트를 걷어내고 프로젝트 매니페스트 기반 단일 파일 테스트·비밀 경로 차단을 자동 구성</h3>
            <div class="minor-detail-subheadline">MIT · Shell / Markdown Skill · Claude Code v2.1+ · Stop/PostToolUse Hooks &amp; Evals</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  새 리포지토리마다 <code>CLAUDE.md</code>와 <code>.claude/settings.json</code> 권한·린터 훅을 반복 설정하느라 지친 개발자들을 위해 <strong><code>shifulegend/claude-ready</code></strong>가 하루 만에 89스타를 얻었습니다. <code>/claude-ready</code>를 실행하면 먼저 읽기 전용 감사를 돌려 200줄을 초과한 <code>CLAUDE.md</code>나 중복 지시어를 짚어내고, 가장 빠른 단일 파일 테스트/린트 명령을 찾아 3~5개 질문만으로 깔끔한 <code>.claude/rules/</code>를 깔아줍니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Repo Audit Flow]</strong> Read-Only Scan (Manifests/CI) &rarr; Gap Report &amp; 3~5 Qs &rarr; Lean <code>CLAUDE.md</code> + Scoped Rules + Secret Guard
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>.env*</code>·<code>secrets/</code> 접근 차단과 <code>tsc</code>/Prettier 자동 훅까지 표준화해 팀 전체가 동일한 가드레일 위에서 코딩 에이전트를 돌릴 수 있게 합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/shifulegend/claude-ready" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: whitecircle/whitecircle-python -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 13개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 22.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 0.59 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;에이전트의 메시지·도구 호출·스텝·이미지를 정책(Policy)으로 실시간 검열한다&quot; : whitecircle-python</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">whitecircle/whitecircle-python — 세션 문맥을 추적하며 도구 호출과 멀티모달 출력을 정책 대조하는 공식 Python 가드레일 SDK (Apache-2.0)</span>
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
            <h3 class="minor-detail-headline">단발성 텍스트 필터를 넘어 세션 히스토리·도구 인자·인라인 정책까지 비동기 검증하는 AI 안전 계층 SDK</h3>
            <div class="minor-detail-subheadline">Apache-2.0 · Python 3.11+ · Sync/Async Client · Tool Calls &amp; Image Policy Checks</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 에이전트가 외부 API나 데이터베이스를 직접 호출하면서 단순 금칙어 필터만으로는 다단계 프롬프트 인젝션이나 규정 위반 행동을 막기 어려워졌습니다. <strong><code>whitecircle/whitecircle-python</code></strong>은 <code>external_session_id</code>로 이전 대화·스텝 문맥을 묶은 상태에서 <code>client.events.check()</code>로 사용자 메시지, 도구 호출, 이미지까지 지역/환경별 정책(<code>Policy</code>)에 비춰 즉시 판정합니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Runtime Policy Gate]</strong> Agent Event (Message/Tool/Image) + Session Context &rarr; Condition Match &rarr; Policy Verdict (Pass / Flagged)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  EU·US 데이터 레지던시 분리와 인라인 정책 전송을 타입 안전 동기·비동기 Python 클라이언트로 제공해 프로덕션 에이전트 컴플라이언스 통합을 단순화합니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://whitecircle.com/docs" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> White Circle 공식 문서
              </a>
              <a href="https://github.com/whitecircle/whitecircle-python" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 10: Why I can't sell you a €1 email inbox -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 540점 (272댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 4.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 129.19 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;왜 나는 당신에게 월 1유로짜리 유럽 이메일 사서함을 팔 수 없는가&quot; : 1유로 메일 호스팅의 경제학</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">jannis.io — Ghost 호스팅 창업자가 직접 1유로 인박스를 구축하다 부딪힌 IP 평판, 스팸 방어, 규제 준수의 냉혹한 현실 해부</span>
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
            <h3 class="minor-detail-headline">소규모 SaaS가 Google·Microsoft의 이메일 과점 벽을 넘지 못하는 구조적 비용과 독일·EU 규제 장벽</h3>
            <div class="minor-detail-subheadline">Jannis Fedoruk-Betschki (Magic Pages) · SMTP/IMAP 운영 현실 · NIS2·TKÜV 합법 감청 장치 비용</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  유럽 기반 Ghost 호스팅 서비스 Magic Pages의 창업자는 뉴스레터 발행자들이 자신의 도메인으로 답장을 받을 수 있도록 '월 1유로 순수 유럽산 이메일 함'을 출시하려 했습니다. 그러나 막상 구축에 들어가자 단순 서버비 외에도 악성 스팸 계정에 따른 IP 블랙리스트 위험, 24시간 남용 모니터링, 그리고 댓글창에서 지적된 독일 TKÜV 감청 연동 장비(SINA Box)와 NIS2 보안 규제 준수 비용이 소형 인디 사업자를 압살하는 구조가 드러나며 HN 최고 속도로 540점을 돌파했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[€1 Email Bottleneck]</strong> Cheap VPS/Storage &ne; Viable Email &rarr; IP Deliverability Risk + Anti-Abuse Ops + EU NIS2/Lawful Intercept Compliance
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  프로토콜은 개방되어 있지만 사실상 빅테크 과점으로 굳어진 이메일 인프라의 보이지 않는 진입 장벽을 창업자의 실패기로 적나라하게 조명했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50690685" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (272댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 11: Anthropic Theoretical Cryptanalysis & MIT Lattice Workshop (Clustered) -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 105점 (+109점 동일 이슈 통합)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 1.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 105.37 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;MIT 암호학 워크숍이 긴급 패널을 연 Anthropic의 이론 암호해독 돌파구 소문과 진실&quot; : LatticeFrontier</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">zkpstandard/latticefrontier — Anthropic의 암호해독 성과 발표 직후 MIT 워크숍이 긴급 편성한 격자(Lattice) 암호 안전성 검증 패널</span>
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
            <h3 class="minor-detail-headline">AI 모델의 이론 암호학 연구 개입이 양자내성(PQC) 격자 암호와 공개키 표준에 미칠 파장 검증</h3>
            <div class="minor-detail-subheadline">MIT Cryptography Workshop + GitHub zkpstandard/latticefrontier · 동일 주제 HN 109점 스레드 통합</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Anthropic이 이론 암호해독(Theoretical Cryptanalysis) 분야에서 중대한 돌파구를 냈다는 소식(109점)이 SNS를 달군 직후, MIT 암호학 워크숍이 공식 아젠다에 <em>"Understanding the Anthropic results"</em> 패널을 추가한 커밋(<code>zkpstandard/latticefrontier</code>)이 포착되며 HN을 강타했습니다. 워크숍 주제가 격자(Lattice)에 집중되어 있어 양자 암호 및 PQC 파라미터 영향 여부를 두고 학계의 신중론과 경계론이 팽팽히 맞섰습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[PQC &amp; AI Cryptanalysis]</strong> Anthropic Theoretical Breakthrough Rumor &rarr; MIT Lattice Workshop Panel &rarr; PQC Parameter Safety Review
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  지난 7월 Claude 기반 암호 취약점 탐색 연구의 연장선인지, 기존 고전 공개키가 아닌 특정 격자·양자 프로토콜 한계인지 학계의 공식 논문 검증을 기다리는 긴장감이 고조되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/zkpstandard/latticefrontier/commit/fc671dd0f4bb6ebe8156477cb852e426be9b2fe3" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 패널 커밋
              </a>
              <a href="https://news.ycombinator.com/item?id=50692564" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (35+61댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 12: I Fucking Hate Snaps -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 156점 (95댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 1.9시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 83.02 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;우분투 Snap 강제 패키징에 대한 리눅스 데스크톱 커뮤니티의 직설적 분노&quot; : I Hate Snaps</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">ifuckinghatesnaps.com — apt install 명령을 가로채 Snap으로 설치하는 우분투 정책과 루프 마운트·초기 구동 지연을 겨냥한 풍자 사이트</span>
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
            <h3 class="minor-detail-headline">Canonical의 폐쇄형 Snap Store와 강제 전환이 촉발한 Debian·Fedora·Linux Mint 대이동</h3>
            <div class="minor-detail-subheadline">Ubuntu Packaging Controversy · Snap vs Flatpak / AppImage / Native .deb</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  두더지 잡기(Whack-a-mole) 인터랙티브 웹게임 형식으로 우분투의 Snap 패키지를 풍자한 <code>ifuckinghatesnaps.com</code>이 공개 1.9시간 만에 156점을 얻었습니다. 댓글창에서는 Firefox·Chromium을 <code>apt</code>로 설치하려 해도 Snap이 깔리는 경험, 느린 콜드 스타트, 루프 디바이스 마운트 오염, 백엔드 스토어의 폐쇄성을 지적하며 데비안이나 페도라·민트로 옮겨간 경험담이 줄을 이었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Linux Packaging Divide]</strong> Canonical Forced Snap (Proprietary Store) vs Open Ecosystem (Flatpak · Native .deb · Debian/Fedora)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  개발자 도구 배포에서 사용자 선택권을 무시한 패키지 매니저 강제가 얼마나 오랫동안 브랜드 신뢰를 갉아먹는지 재확인시켜 줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://ifuckinghatesnaps.com/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 인터랙티브 사이트 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50691994" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (95댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 13: Google Antigravity ACP custom-agent 4x quota bug -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 561점 (288댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 12.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 46.80 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;고지 없이 커스텀 에이전트만 토큰당 쿼터 4배 차감&quot; : Antigravity CLI 이슈 #1890 논란</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">google-antigravity/antigravity-cli — v1.5.17부터 agy acp --agent 사용 시 동일 프롬프트의 주간·5시간 쿼터가 정확히 4.00× 소모되는 현상 재현 리포트</span>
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
            <h3 class="minor-detail-headline">릴리즈 노트에 명시되지 않은 AI 코딩 CLI의 4배 쿼터 계수와 불투명한 토큰 과금 행렬에 대한 개발자 반발</h3>
            <div class="minor-detail-subheadline">GitHub Issue #1890 (44댓글) · agy 1.5.16 vs 1.5.17 비교 재현 · HN 561점</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  <code>agy</code> 1.5.17 버전에서 기본 에이전트 대신 <code>--agent &lt;custom-agent&gt;</code> 플래그를 붙이기만 해도 동일한 모델·프롬프트·도구 0개 환경에서 Gemini 주간·5시간 쿼터가 <strong>정확히 4.00배</strong> 더 소모된다는 정밀 재현 리포트(이슈 #1890)가 HN에서 561점을 얻었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Quota Discrepancy]</strong> <code>agy acp</code> (1.0x Baseline) vs <code>agy acp --agent custom</code> in v1.5.17 (4.00x Quota Burn per Token)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  댓글창에서는 &quot;토큰은 결국 똑같은 토큰인데 호출 방식에 따라 사전 공지 없이 보조금 배율이 바뀌는 불투명한 과금 매트릭스가 구독형 AI 도구의 신뢰를 무너뜨린다&quot;는 성토가 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/google-antigravity/antigravity-cli/issues/1890" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github" class="minor-icon"></i> GitHub 이슈 #1890 원문
              </a>
              <a href="https://news.ycombinator.com/item?id=50686688" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (288댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 14: FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 222점 (59댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.8시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 14.06 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 칩의 FP4/FP8 텐서코어로 정밀 과학계산용 FP64를 최대 83배 빠르게 에뮬레이션한다&quot; : arXiv:2609.37693</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Torsten Hoefler 연구진 — Ozaki 기법 II를 조합 최적화 문제로 풀어 Blackwell B300에서 네이티브 FP64를 압도하는 저비트 행렬곱 스킴</span>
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
            <h3 class="minor-detail-headline">AI 추론 전용으로 깎여나간 저정밀도 GPU 실리콘 위에서 고정밀 HPC 연산을 되살린 수론·잉여계 기반 행렬곱 혁신</h3>
            <div class="minor-detail-subheadline">ETH Zurich / Torsten Hoefler 등 · Ozaki Scheme II · Blackwell GPU (B300) 최대 83× 가속</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  최신 AI GPU(Blackwell B300 등)는 FP4·FP6·FP8·INT8 처리량은 어마어마하지만 정작 물리·기후 시뮬레이션이 필요로 하는 네이티브 FP64(배정밀도) 유닛은 대폭 축소되었습니다. 이 논문은 서로소 법(Pairwise Coprime Moduli)을 쓰는 Ozaki 기법 II를 통합 프레임워크로 일반화해 저정밀 GEMM 호출 횟수를 이론적 하한선까지 줄이는 최초의 FP6·최소 FP4/FP8 스킴을 찾아내 B300에서 네이티브 FP64 대비 최대 <strong>83배</strong> 빠른 속도를 입증했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Precision Alchemy]</strong> FP64 Matrix &rarr; Pairwise Coprime Residues &rarr; Minimal INT8 / FP8 / FP6 / FP4 Tensor Core GEMMs (Up to 83x on B300)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI 데이터센터용으로 편중된 저비트 실리콘을 다시 과학기술 슈퍼컴퓨팅(HPC)에 활용할 수 있는 소프트웨어 수학적 우회로를 제시했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://arxiv.org/abs/2609.37693" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> arXiv 논문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50685643" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (59댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 15: So you want to build a mainstream formally verifiable language -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 84점 (58댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 11.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 7.54 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 시대에 '대중적인 정형 검증 프로그래밍 언어'를 만들려면 무엇이 필요한가&quot; : Verifiable Language</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">danilafe.com — 명세 격차, 메타언어 참조 투명성, 증명 복구(Proof Repair), 시간·분리·의존 타입 논리를 짚은 언어 설계 로드맵</span>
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
            <h3 class="minor-detail-headline">LLM의 수학 증명 돌파구를 소프트웨어 공학으로 끌어오기 위한 정형 검증 언어 설계 가이드</h3>
            <div class="minor-detail-subheadline">PL Theory &amp; Formal Methods · Lean / SPARK 비교 · Proof Repair &amp; Specification Gap</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  LLM이 수학 올림피아드와 Lean 4 증명에서 성과를 내기 시작하자 "이제 일반 소프트웨어도 전부 정형 검증된 언어로 짜는 시대가 오는가"라는 질문이 커지고 있습니다. 저자는 정형 검증 언어가 실무에서 실패해 온 핵심 이유로 '요구사항의 끊임없는 변경'과 '명세 격차(Specification Gap)'를 꼽으며, 대상 언어와 메타언어 분리, <strong>증명 자동 복구(Proof Repair)</strong>, 내재적 vs 외재적 검증 선택지를 체계적으로 정리해 언어 설계자들 사이에서 깊은 공감을 얻었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Formal PL Stack]</strong> Logic Foundation (Separation / Temporal / Dependent) + Core Language + Automated Proof Repair &harr; LLM Provers
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  AI가 코드를 생성하는 속도가 빨라질수록 "AI가 짠 코드가 맞는지 기계적으로 증명하는 컴파일러"의 가치가 커진다는 점에서 시의적절한 로드맵입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://danilafe.com/blog/verifiable_language/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 가이드 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50687017" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (58댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 16: Show HN: TinySFO -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 580점 (174댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 26.4시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.94 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;실시간 항공기·BART·관제탑 교신까지 한 화면에 담은 샌프란시스코 공항 미니어처&quot; : TinySFO</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">tinysfo.com — ADS-B 실시간 항공기 위치, 공항 ATIS·관제탑 오디오, BART 전철과 활주로 조명을 엮은 라이브 웹 시뮬레이션</span>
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
            <h3 class="minor-detail-headline">공공 항공·철도 실시간 피드를 미니어처 감성 웹 캔버스와 기체 도감 컬렉션으로 엮어낸 Show HN 1위 화제작</h3>
            <div class="minor-detail-subheadline">Eliot Hertenstein · adsb.fi + flysfo.com + atis.info + FAA NASR + BART Live API</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  오늘자 HN 전체 최고 득점(580점)을 기록한 <strong>TinySFO</strong>는 샌프란시스코 국제공항(SFO)의 지금 이 순간을 작고 아기자기한 인터랙티브 모형으로 옮겨놓았습니다. <code>adsb.fi</code>의 실시간 항공기 궤적, <code>atis.info</code>의 기상·관제탑 실시간 교신 음성, FAA NASR 활주로 조명, 그리고 <code>api.bart.gov</code> 전철 이동까지 한데 엮어 기체 도색(Livery)을 수집하는 재미까지 더했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Live Telemetry Mashup]</strong> ADS-B Aircraft + ATC Audio + FAA Runway Lights + BART API &rarr; Interactive Tiny SFO Canvas &amp; Livery Dex
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  수익화 압박 없이 AI 코딩과 오픈 공공 API 데이터를 결합했을 때 얼마나 매력적인 '디지털 디오라마'가 탄생할 수 있는지 보여주며 큰 호평을 받았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://tinysfo.com/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> TinySFO 실시간 접속
              </a>
              <a href="https://news.ycombinator.com/item?id=50681616" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (174댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 17: The importance of understanding what is going on -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 529점 (401댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 25.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 21.10 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;추상화의 끝에서 진짜 무슨 일이 벌어지는지 이해해야만 하는 이유&quot; : 엔지니어의 기본기 호소문</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blog.jsbarretto.com — AI 코딩 시대에 0~1계층 얕은 이해만으로 굴러가는 시스템이 커널·프로덕션 장애 앞에서 어떻게 무너지는가</span>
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
            <h3 class="minor-detail-headline">AI가 생성한 코드의 겉모습과 실제 시스템 작동 원리 사이의 간극을 짚은 테크 리더의 호소문</h3>
            <div class="minor-detail-subheadline">Joshua Barretto · Mechanical Sympathy · 401개 댓글 세대·기술 논쟁</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Rust 파서·컴파일러 생태계에서 유명한 엔지니어 조슈아 바레토가 팀 테크 리드를 맡으며 느낀 위기감을 토로한 에세이가 529점·401댓글의 격론을 불렀습니다. 칼 세이건의 경고를 인용하며 "AI 덕분에 내부 원리를 몰라도 겉보기에 돌아가는 코드를 찍어내기 너무 쉬워졌지만, 커널 로그 한 줄에서 장애 원인을 짚어내는 깊은 이해력 없이는 결국 대형 사고를 막을 수 없다"고 역설했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Abstraction Trap]</strong> Surface-Level AI Output (0~1 Layer) vs Deep Systems Mental Model (Kernel / Network / Memory Debugging)
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  HN 댓글에서는 "LLM으로 시니어보다 빠르게 코드베이스를 훑는 주니어가 늘었다"는 반론과 "결국 그 마지막 1%의 장애를 고치는 사람에게 부가가치가 집중될 것"이라는 시각이 치열하게 맞붙었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://blog.jsbarretto.com/post/understanding" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 원문 에세이 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50682381" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (401댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 18: >50% of WordPress Sites Run PHP That's EOL by Jan -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 254점 (121댓글)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.5시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.80 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;전 세계 워드프레스 사이트 절반 이상이 1월이면 지원 종료(EOL)되는 구형 PHP 위에서 돌고 있다&quot; : WordPress PHP 위기</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">adamgreenough.net — 약 1/3은 이미 패치 중단 구버전, 2위 점유율 PHP 8.2마저 공식 지원 종료를 앞둔 웹 생태계 부채 분석</span>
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
            <h3 class="minor-detail-headline">호스팅사의 OS 백포트 패치에 기대어 연명하는 레거시 PHP와 주요 플러그인들의 8.x 전환 강제 사이의 충돌</h3>
            <div class="minor-detail-subheadline">Adam Greenough · PHP 8.2 EOL (Jan 2027) · WordPress Ecosystem Debt</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  전 세계 웹의 거대한 비중을 차지하는 자체 호스팅 워드프레스 사이트 중 절반 이상이 오는 1월이면 PHP 프로젝트의 공식 보안 지원이 끝나는(EOL) 버전에 머물러 있다는 분석이 HN 254점을 기록했습니다. 이미 약 3분의 1은 지원이 끊긴 지 오래며, 두 번째로 많이 쓰이는 PHP 8.2마저 카운트다운에 들어갔습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Legacy Web Debt]</strong> &gt;50% WP Sites on Soon-EOL PHP &rarr; Host OS Backports (Rocky/RHEL) vs Major Plugin Minimum Version Cutoffs
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  호스팅 업체가 OS 패키지 레벨로 구버전 PHP 보안 패치를 백포트해 주더라도, 주요 대형 플러그인들이 PHP 8.2+ 최소 요구사항을 걸기 시작하면서 레거시 사이트의 업데이트 고립 현상이 심화되고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://adamgreenough.net/blog/wordpress-php-versions/" target="_blank" rel="noopener noreferrer" class="minor-link discuss">
                <i data-lucide="external-link" class="minor-icon"></i> 분석 리포트 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50683972" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square" class="minor-icon"></i> HN 토론 (121댓글)
              </a>
            </div>
          </div>
        </div>

      </div> <!-- .minor-items-container -->
    </section>
"""
