# -*- coding: utf-8 -*-
# Section 9: Minor Radar 18 Items for 2026-12-14 (Dynamic Window: 30.0h -> 0~10h / 10~20h / 20~30h)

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
          직전 발행(12월 13일) 이후 30시간 탐색 윈도우를 균등 3분할(0~10h, 10~20h, 20~30h)하여 시간당 관심 증가율(Velocity) 순으로 엄선·클러스터링한 상호 고유 프로젝트 18선입니다.
        </p>
      </div>

      <div class="minor-items-container">

        <!-- ==================== GITHUB BUCKET 1 (0~10h) ==================== -->
        <!-- [GH 0~10h] Item 1: FONSmartChain/fsc-signet -->
        <div class="minor-item" id="minor-gh-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 269개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 9.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 28.82 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;BEAM 가상머신 위에서 이더리움 트랜잭션을 원샷 서명·전송하다&quot; : Signet (fsc-signet)</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">FONSmartChain/fsc-signet — Elixir로 구현한 경량 EVM 키 관리 및 JSON-RPC 트랜잭션 서명 클라이언트 (MIT)</span>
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
            <h3 class="minor-detail-headline">Elixir/OTP 동시성 환경에서 외부 Node.js 브리지 없이 EVM 컨트랙트를 직접 서명·실행하는 경량 클라이언트</h3>
            <div class="minor-detail-subheadline">MIT · Elixir · Ethereum JSON-RPC · EVM Signing &amp; ABI Client</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  공개 9.3시간 만에 269스타를 기록한 <strong><code>FONSmartChain/fsc-signet</code></strong>은 고가용성 백엔드 언어로 사랑받는 Elixir(BEAM VM) 환경에서 별도의 JavaScript/Rust 사이드카 없이 이더리움 호환 체인(Chain ID <code>201022</code> 등 EVM 체인)과 직접 대화할 수 있도록 설계된 경량 RPC·서명 라이브러리입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Elixir 네이티브 EVM 파이프라인]</strong> <code>Signet.RPC.execute_trx(addr, {"transfer(uint)", [50]})</code> &rarr; 로컬 키 서명(ECDSA) &rarr; RLP 인코딩 &rarr; JSON-RPC 노드 브로드캐스트
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  <code>transfer(uint)</code> 같은 Solidity 시그니처를 튜플 문법으로 바로 넘겨 ABI 인코딩과 가스 가격 지정(<code>{50, :gwei}</code>)을 처리하므로 Phoenix·LiveView 기반 웹3 백엔드의 배포 복잡도를 크게 낮춰줍니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/FONSmartChain/fsc-signet" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 2: earthtojake/swing -->
        <div class="minor-item" id="minor-gh-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 42개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 6.6시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.35 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;무거운 게임 엔진 에셋 0개 — 코드와 커스텀 셰이더만으로 회화풍 브루클린을 웹 스윙하다&quot; : 2.5D Swing</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">earthtojake/swing — Three.js 커스텀 셰이더로 그린 해질녘 브루클린 오픈월드 3인칭 웹스윙 브라우저 게임 (MIT)</span>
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
            <h3 class="minor-detail-headline">빌딩 사이 거미줄 스윙·열차·페리·트램 탑승·16개 체크포인트 레이스까지 웹 브라우저에 담아낸 절차적 셰이더 도시</h3>
            <div class="minor-detail-subheadline">MIT · JavaScript · Three.js · Procedural City &amp; Custom Painterly Shaders</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  6.6시간 만에 42스타를 모은 <strong><code>earthtojake/swing</code></strong>(<code>25d.earthtojake.com</code>)은 외부 3D 모델링 에셋 팩에 의존하지 않고 브루클린 거리 전체를 코드로 생성하고 Three.js 커스텀 셰이더로 회화처럼 채색한 오픈월드 브라우저 게임입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[절차적 웹GL 오픈월드]</strong> 코드 기반 브루클린 블록 생성 &rarr; 커스텀 페인터리 GLSL 셰이더 패스 &rarr; 진자 물리 기반 웹 스윙·월클라이밍·대중교통 탑승 루프
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순한 스윙 데모를 넘어 도시를 달리는 지하철, 페리, 공중 트램까지 물리적으로 상호작용하며 16개 체크포인트 타임어택까지 지원해 브라우저 기반 3D 아키텍처의 레퍼런스로 호응을 얻고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://25d.earthtojake.com/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 브라우저 즉시 플레이
              </a>
              <a href="https://github.com/earthtojake/swing" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 0~10h] Item 3: blue0x1/winFour -->
        <div class="minor-item" id="minor-gh-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 0~10h</span>
                <span class="minor-metric">⭐ 29개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 5.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 5.51 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;에뮬레이터도 VM도 아니다 — 탈옥된 PS4 Pro 베어메탈에 진짜 Windows 10을 직접 부팅하다&quot; : winFour</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">blue0x1/winFour — PS4 커스텀 GPU 드라이버·UPL 부트로더·루트FS를 통합한 PS4 Pro 네이티브 Windows 프로젝트 (GPL-2.0)</span>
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
            <h3 class="minor-detail-headline">PlayStation 4 Pro의 커스텀 x86-64 APU 위에서 하이퍼바이저 없이 Windows 10을 구동하는 저수준 OS 포팅</h3>
            <div class="minor-detail-subheadline">GPL-2.0 · C · PS4 Pro Bare-Metal · Custom GPU Driver &amp; UPL Bootloader</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  공개 5.3시간 만에 시간당 5.5스타를 넘긴 <strong><code>blue0x1/winFour</code></strong>는 기존 리눅스 경유 VM 방식이 아니라 탈옥(jailbroken)된 PS4 Pro 하드웨어에 Windows 10을 <strong>베어메탈(Bare-metal) 네이티브로 직접 부팅</strong>하는 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[PS4 베어메탈 부트 체인]</strong> PS4 익스플로잇 페이로드 &rarr; <code>build-upl.sh</code> 커스텀 부트 패스 &rarr; <code>gpu-driver</code> 초기화 &rarr; Windows 10 네이티브 부팅
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  저장소 내에 전용 <code>gpu-driver</code> 소스와 <code>distro</code>, <code>windows-ps4-rootfs.tar.xz</code> 릴리스까지 포함하고 있어 콘솔 리버스 엔지니어링 커뮤니티에서 큰 반향을 일으키고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/blue0x1/winFour" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 2 (10~20h) ==================== -->
        <!-- [GH 10~20h] Item 4: yrlmz14/MacOS-on-Raspberry-Pi -->
        <div class="minor-item" id="minor-gh-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 114개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.3시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 11.04 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;4GB 라즈베리 파이 5에서 순정 macOS 27을 Metal-over-Vulkan으로 부팅하다&quot; : MacOS-on-Raspberry-Pi</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">yrlmz14/MacOS-on-Raspberry-Pi — tiann/iDroid HLE(ikernel) + Metal2Vulkan + KMS/DRM 웹 데스크톱 구동</span>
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
            <h3 class="minor-detail-headline">비수정 MacBookAir10,1 macOS 27.2.1 이미지를 BCM2712 ARM64 보드 위에서 16KB 페이지·llvmpipe Vulkan으로 실행</h3>
            <div class="minor-detail-subheadline">Python / Shell · Raspberry Pi 5 (4GB) · iDroid ikernel HLE · reims-vgpu + metal2vulkan</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  10.3시간 만에 114스타를 모은 <strong><code>yrlmz14/MacOS-on-Raspberry-Pi</code></strong>는 4GB RAM과 32GB SD카드를 꽂은 라즈베리 파이 5(4× Cortex-A76, 16KB 페이지 커널)에서 수정하지 않은 <strong>macOS 27.2.1(<code>26B131</code>, <code>MacBookAir10,1</code>)</strong>을 부팅한 해킹 레시피를 공개해 화제입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[Apple Silicon HLE 파이프라인]</strong> DietPi 16KB 커널 &rarr; <code>tiann/iDroid ikernel</code> HLE &rarr; <strong><code>reims-vgpu</code> + <code>metal2vulkan</code></strong> (Mesa <code>llvmpipe</code> Vulkan 1.4) &rarr; HDMI KMS/DRM 및 USB HID 웹 데스크톱
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  단순 화면 출력에 그치지 않고 KMS/DRM 전체화면 HDMI 뷰어와 Pointer Lock + USB HID 웹 데스크톱까지 함께 제공해, 저가형 ARM 보드에서 macOS 바이너리 호환 계층(HLE)을 연구하는 실험실 역할을 하고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/yrlmz14/MacOS-on-Raspberry-Pi" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 5: waterdolphinkiller/sao-100-floors -->
        <div class="minor-item" id="minor-gh-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 157개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 15.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 10.31 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;부유성 아인크라드 100층을 전 세계 개발자와 AI가 오픈소스로 함께 쌓아 올리다&quot; : SAO 100 Floors</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">waterdolphinkiller/sao-100-floors — 아인크라드 100층 3D 월드·아키텍처 청사진·실시간 브라우저 1층 데모 공개</span>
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
            <h3 class="minor-detail-headline">모듈형 층별 스펙·아트 디렉션 바이블·AI 협업 규약으로 100개 층을 분산 공창하는 3D 가상세계 프로젝트</h3>
            <div class="minor-detail-subheadline">Open Co-Creation · Python / Web 3D · 100-Floor Architecture &amp; Live Floor-001 Demo</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  15.2시간 만에 157스타를 모은 <strong><code>waterdolphinkiller/sao-100-floors</code></strong>는 소드 아트 온라인의 부유성 '아인크라드' 100개 층을 전 세계 개발자와 AI 에이전트가 공동으로 설계·구현하는 오픈소스 메타버스 공창 프로젝트입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[에이전트-인간 공창 아키텍처]</strong> <code>ARCHITECTURE.md</code> &amp; <code>AI_COLLABORATION.md</code> 규약 &rarr; 층별 3D 씬·던전 생성 &rarr; 인터랙티브 100층 타워 맵 &amp; <code>floor-001</code> 웹 데모 배포
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  거대한 100층 세계관을 단일 스튜디오가 아니라 AI 협업 가이드(<code>AI_COLLABORATION.md</code>)와 아트 디렉션 바이블(<code>ART_DIRECTION_BIBLE.md</code>)로 규격화해 GitHub Pages에서 1층 3D 실기 데모까지 즉시 체험할 수 있게 만든 점이 화제를 모았습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://waterdolphinkiller.github.io/sao-100-floors/demos/floor-001/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 1층 3D 웹 데모
              </a>
              <a href="https://github.com/waterdolphinkiller/sao-100-floors" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 10~20h] Item 6: cayden970207/nb3-pixel-character-craft -->
        <div class="minor-item" id="minor-gh-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 10~20h</span>
                <span class="minor-metric">⭐ 184개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 19.8시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 9.32 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 픽셀아트 스프라이트의 일관성 붕괴를 CC0 2-Bone IK 마네킹 + 무손실 합토로 잡다&quot; : NB3 Pixel Character Craft</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">cayden970207/nb3-pixel-character-craft — 12종 스튜디오 스타터·8/4방향 마네킹·Godot/Unity 자동 스프라이트시트 생성 스킬</span>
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
            <h3 class="minor-detail-headline">Nano Banana 3 이미지 생성과 100% 클린룸 CC0 2-Bone IK 백모(Mannequin)를 결합한 인디게임 캐릭터 파이프라인</h3>
            <div class="minor-detail-subheadline">Agent Skill · Python · CC0 8-Dir/4-Dir Mannequins · Godot 4 / Unity / RPG Maker Export</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  19.8시간 만에 184스타를 쌓은 <strong><code>cayden970207/nb3-pixel-character-craft</code></strong>는 게임 개발자가 AI로 2D 도트 캐릭터를 뽑을 때 프레임마다 체형과 픽셀 격자가 틀어지는 고질병을 해결한 전용 에이전트 스킬입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[스프라이트시트 자동 공정]</strong> 12종 스튜디오 스타일 스타터 선택 &rarr; Nano Banana 3 리스타일링 &rarr; <strong>CC0 8방향/4방향 2-Bone IK 마네킹 매핑</strong> &rarr; 무손실 추출·좌우 반전 자동 아틀라스 합토
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  저작권 분쟁 없는 100% 오리지널 CC0 마네킹 템플릿과 픽셀 추출 스크립트를 함께 묶어, 인디 개발자가 곧바로 Godot 4·Unity·Phaser·RPG Maker에 임포트할 수 있는 완성 스프라이트시트를 단 몇 분 만에 뽑아냅니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/cayden970207/nb3-pixel-character-craft" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== GITHUB BUCKET 3 (20~30h) ==================== -->
        <!-- [GH 20~30h] Item 7: z1k1z/school-widget -->
        <div class="minor-item" id="minor-gh-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 183개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.1시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 6.50 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;앱스토어 심사 없이 iPhone 홈 화면에 종소리를 띄우다 — 메시지 한 줄로 반 전체에 공유되는 시간표 위젯&quot; : School Widget</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">z1k1z/school-widget — iOS Scriptable 기반 현재 수업·다음 강의실·수업 종료 카운트다운 위젯 (MIT)</span>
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
            <h3 class="minor-detail-headline">별도 서버나 로그인 없이 한 사람이 주간 시간표를 입력하면 JSON/메시지로 반 전체가 즉시 복제하는 오프라인 iOS 위젯</h3>
            <div class="minor-detail-subheadline">MIT · JavaScript · iOS Scriptable · Zero-Backend Timetable Sharing</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  28.1시간 만에 183스타를 돌파한 <strong><code>z1k1z/school-widget</code></strong>은 학생이 iPhone 잠금·홈 화면에서 지금 무슨 수업인지, 다음 교실이 어디인지, 종이 치기까지 몇 분 남았는지를 한눈에 보는 초경량 Scriptable 위젯입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[서버리스 P2P 시간표 배포]</strong> 대표 학생 1명 주간 시간표 작성 &rarr; 단일 텍스트/JSON 스냅샷 내보내기 &rarr; 메신저로 학급 전체 공유 &rarr; Scriptable 위젯 즉시 실시간 카운트다운 렌더링
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  광고나 트래커, 유료 구독으로 도배된 모바일 시간표 앱 시장에서 단 하나의 JS 파일과 자동 설치 부트스트래퍼만으로 학급 단위 바이럴을 일으킨 실용 오픈소스 사례입니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/z1k1z/school-widget" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 8: proofofian/depositnet -->
        <div class="minor-item" id="minor-gh-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 114개</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 23.7시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 4.80 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;미등록 지갑은 앱이 아니라 블록체인 체인 자체가 입구 컷한다&quot; : DepositNet Avalanche L1</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">proofofian/depositnet — 토큰화 은행 예금을 위해 TX·배포자 허용 목록을 제네시스에 박은 Subnet-EVM 체인 (MIT)</span>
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
            <h3 class="minor-detail-headline">어제 공개된 <code>treasury-deposit-tokens</code> 컨트랙트를 L1 컨센서스 레벨 허가 통제와 결합한 기관용 정산 네트워크</h3>
            <div class="minor-detail-subheadline">MIT · Solidity · Avalanche Subnet-EVM (Chain ID 77001) · Precompile Allowlists</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  23.7시간 만에 114스타를 모은 <strong><code>proofofian/depositnet</code></strong>은 토큰화 은행 예금(Tokenized Bank Deposits) 시범 구동을 위해 Avalanche Subnet-EVM 제네시스 블록 단계에서부터 <strong>트랜잭션 허용 목록(TxAllowList)</strong>과 <strong>컨트랙트 배포자 허용 목록(ContractDeployerAllowList)</strong> 프리컴파일을 활성화한 허가형 L1(Chain ID <code>77001</code>, 가스 토큰 <code>DEP</code>, PoA) 구현체입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[L1 프로토콜 레벨 KYC 경계]</strong> 비인가 주소 트랜잭션 유입 &rarr; <strong>Subnet-EVM 제네시스 프리컴파일</strong> 단계에서 즉시 거부 &rarr; 인가된 재무 컨트랙트(<code>treasury-deposit-tokens</code>)만 무수정 단일 TX 정산 실행
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  스마트 컨트랙트 내부의 `onlyOwner` 체크를 넘어 블록체인 노드 수준에서 미인가 참여자의 트랜잭션 제출 자체를 봉쇄해, 전통 금융기관의 도매 지급준비금 온체인 정산 프로토타입으로 주목받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/proofofian/depositnet" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
            </div>
          </div>
        </div>

        <!-- [GH 20~30h] Item 9: Pauli1Go/a12z-linux (HN 50869295 동시 화제 통합) -->
        <div class="minor-item" id="minor-gh-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-gh">GH 20~30h</span>
                <span class="minor-metric">⭐ 110개 (+HN 150점)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 28.2시간 전 생성</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 3.90 스타/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;2020년형 아이패드 프로(A12Z)에서 iPadOS 지우지 않고 120Hz VRR 데비안 13 GNOME을 띄우다&quot; : a12z-linux</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Pauli1Go/a12z-linux — RP2350 보드 DFU 부트 ROM 익스플로잇으로 iPad Pro 11"에 순정 Debian 13 부팅 (HN 150점 통합)</span>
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
            <h3 class="minor-detail-headline">단일 스토리지 파일 공존 + 2388×1668 120Hz(24~120Hz VRR) 패널을 살려낸 A12Z 리눅스 포팅</h3>
            <div class="minor-detail-subheadline">Shell / Kernel Patches · iPad Pro 2020 (A12Z / T8027) · Debian 13 GNOME · RP2350 Tethered Boot</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  GitHub 110스타와 Hacker News 150점(44댓글)을 동시에 끌어모은 <strong><code>Pauli1Go/a12z-linux</code></strong>는 2020년형 iPad Pro 11인치 2세대(<code>iPad8,9</code>, Apple A12Z SoC)에서 기존 iPadOS를 그대로 둔 채 같은 스토리지 내 이미지 파일에 Debian 13(GNOME)을 설치하고 RP2350 보드 DFU 익스플로잇으로 테더링 부팅하는 풀스택 패치 저장소입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[A12Z 리눅스 부트 흐름]</strong> RP2350 보드 DFU Boot ROM 익스플로잇 &rarr; 커스텀 Linux 커널 패치 스택 &rarr; iPadOS 공존 이미지 마운트 &rarr; <strong>2388×1668 120Hz (24~120Hz VRR) GNOME</strong> 구동
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 엔지니어링 임팩트</div>
                <p class="minor-paragraph">
                  티어링 없는 120Hz 디스플레이와 백라이트·회전, 심지어 실험적 24~120Hz 가변 주사율(VRR)까지 Linux 커널로 직접 제어해 "소프트웨어 지원이 막힌 구형 애플 실리콘 태블릿을 진짜 유닉스 워크스테이션으로 되살렸다"는 찬사를 받고 있습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/Pauli1Go/a12z-linux" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50869295" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (44댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 1 (0~10h) ==================== -->
        <!-- [HN 0~10h] Item 1: Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release -->
        <div class="minor-item" id="minor-hn-1" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 223점 (💬 98)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 71.89 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;M4 맥용 리눅스(Vulkan 1.4) 알파 릴리스, M5 임박 — AI 코딩이 불붙인 Apple Silicon 리눅스 3파전&quot; : Gravity Linux</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">gravitylinux.org의 M4 Vulkan 1.4 공개 발표와 AI 지원 리눅스 포팅 드라이버 신뢰성 논쟁</span>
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
            <h3 class="minor-detail-headline">전통적 수작업 리버스 엔지니어링 진영과 AI 보조 커널·GPU 드라이버 포팅 진영이 정면 충돌한 Apple Silicon 생태계</h3>
            <div class="minor-detail-subheadline">Apple Silicon Linux · Gravity Linux · Vulkan 1.4 · M4/M5 Bring-up</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  등록 3.1시간 만에 시간당 71.89포인트를 기록하며 HN 최상단에 오른 <strong>Gravity Linux</strong>의 M4 Mac 지원 및 Vulkan 1.4 릴리스 발표는, M4·M5 세대 맥에서 리눅스를 구동하려는 세 개의 경쟁 프로젝트(AI 지원 기반 2곳 + 전통 수작업 1곳) 구도를 수면 위로 끌어올렸습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[M4/M5 Linux 3파전 구도]</strong> Asahi/Aurora 계열 vs Gravity Linux &rarr; <strong>Vulkan 1.4 GPU 브링업 경쟁</strong> &rarr; HN에서 "알파 표기 명확성·바이브 코딩 드라이버 안정성" 격론
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  댓글 창에서는 "제목은 완성형 M4 지원처럼 보이지만 본문은 알파 단계임을 명확히 앞세워야 한다"는 지적과 함께, "AI의 도움을 받아 커널·GPU 드라이버를 빠르게 포팅한 OS를 실제로 메인 머신(daily drive)으로 써도 안전한가"를 둘러싼 치열한 실사용자 경험담이 오갔습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://gravitylinux.org/blog/m4-release/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Gravity Linux 발표문
              </a>
              <a href="https://news.ycombinator.com/item?id=50880229" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (98댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 2: AI is writing the equivalent of the public internet every 15 days -->
        <div class="minor-item" id="minor-hn-2" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 255점 (💬 203)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 3.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 69.55 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI는 이제 15일마다 공개 인터넷 전체 분량과 맞먹는 텍스트를 생성한다&quot; : Sid.ai 리서치</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">LLM 토큰 출력량과 인류 누적 텍스트 규모를 비교 분석한 보고서와 '소비 병목·토큰 산정' 반론 203개</span>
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
            <h3 class="minor-detail-headline">추론(Thinking)·툴 콜 토큰이 폭발적으로 불린 기계 생성 텍스트 시대, 정작 인간의 읽기 대역폭은 제자리걸음</h3>
            <div class="minor-detail-subheadline">Sid.ai Research · LLM Token Volume vs Human Web Corpus · Attention Economy</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  3.7시간 만에 255점·203댓글을 모은 <strong>Sid.ai의 연구 분석</strong>은 전 세계 LLM API와 에이전트가 뿜어내는 일일 토큰 총량을 추산해, 이제 AI가 <strong>단 15일마다 공개 웹 전체 텍스트에 버금가는 분량</strong>을 생산하고 있다고 진단했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[비대칭 정보 폭증]</strong> 추론 토큰 + 에이전트 툴 콜 + 합성 문서(15일당 웹 1회분) &rarr; <strong>인간의 소비·검증 능력 한계 초과</strong> &rarr; 고신호 인간 데이터 희소성 급등
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  HN 독자들은 "이 수치에는 최종 산출물 외에 내부 사고(thinking) 토큰과 반복적인 툴 호출 페이로드가 다수 포함돼 있을 것"이라며 방법론을 짚는 한편, "결국 진짜 재앙은 AI가 너무 많이 쓰는 게 아니라 인간에게 그걸 읽고 리뷰하라고 떠넘기는 것"이라며 촌철살인 비평을 쏟아냈습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.sid.ai/research/llm-output-vs-human-text" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 리서치 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50879862" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (203댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 0~10h] Item 3: First steps on a new server -->
        <div class="minor-item" id="minor-hn-3" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 0~10h</span>
                <span class="minor-metric">🔺 334점 (💬 162)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 8.3시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 40.25 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;AI 에이전트 언급 단 1줄 없는 클래식 리눅스 서버 초기 보안 세팅 가이드, HN 334점을 휩쓸다&quot; : First steps on a new server</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">SSH 강화·방화벽·무인 업데이트·Fail2Ban 필요성 논쟁까지 이어진 개발자들의 정통 서버 구축기</span>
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
            <h3 class="minor-detail-headline">VPS를 처음 임대했을 때 누구나 거쳐야 할 OS 하드닝 체크리스트와 2026년형 OpenSSH/NixOS 자동화 토론</h3>
            <div class="minor-detail-subheadline">Linux Server Hardening · OpenSSH PerSourcePenalties · Fail2Ban vs NixOS</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  AI 뉴스가 도배되던 12월 HN 프론트페이지에서 8.3시간 만에 334점·162댓글을 휩쓴 <strong>David Alvarez Rosa의 새 서버 초기 설정 체크리스트</strong>는 "오랜만에 에이전트 이야기 없이 순수 리눅스 기본기를 다뤄서 속이 다 시원하다"는 열광적 호응을 얻었습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[서버 하드닝 핵심 논점]</strong> 루트 SSH 비밀번호 차단 + 키 인증 &rarr; UFW/nftables 최소 포트 개방 &rarr; <strong>최신 OpenSSH 자체 브루트포스 감속 vs Fail2Ban · NixOS 선언형 구성</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  인프라 엔지니어들은 "최신 OpenSSH에는 이미 자체 무차별 대입(brute-force) 패널티 기능이 들어가 예전처럼 무조건 Fail2Ban이 필수인지 다시 따져봐야 한다"거나 "이 모든 수작업 체크리스트를 선언형 NixOS 설정 한 파일로 영구 봉인하는 편이 안전하다"는 실전 팁을 활발히 공유했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 가이드 원문 읽기
              </a>
              <a href="https://news.ycombinator.com/item?id=50876802" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (162댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 2 (10~20h) ==================== -->
        <!-- [HN 10~20h] Item 4: Apple's password reset was offline with error 503 -->
        <div class="minor-item" id="minor-hn-4" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 358점 (💬 205)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 10.1시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 35.29 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;사용자가 본인 비밀번호를 까먹은 줄 알고 패닉에 빠졌던 Apple `iforgot.apple.com` 503 장애&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">Apple 계정 복구 포털 전면 503 다운 사태(358점·205댓글)와 iCloud 인증 UX의 고질적 취약성</span>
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
            <h3 class="minor-detail-headline">인증·복구 인프라 장애가 일반 서비스 다운보다 10배 더 치명적인 심리적·운영적 이유</h3>
            <div class="minor-detail-subheadline">Apple ID / iForgot 503 Outage · Identity Provider Resilience · UX Failure Modes</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Apple의 공식 계정 비밀번호 재설정 포털인 <code>iforgot.apple.com</code>이 장시간 HTTP 503 오류를 뿜으며 먹통이 된 사건이 HN 358점·205댓글을 기록했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[인증 장애의 심리적 증폭]</strong> <code>iforgot.apple.com</code> 503 다운 &rarr; 사용자는 서비스 장애가 아니라 <strong>"내 계정이 해킹됐거나 비밀번호를 잊었다"고 오인</strong> &rarr; 고객지원·복구 혼선 폭증
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  가장 많은 추천을 받은 댓글은 "일반 장애보다 최악인 이유는, 이 페이지에 접속한 사람 모두가 자신이 비밀번호를 잊었다고 착각하게 만들기 때문"이라고 일침을 놓았고, 이어 iCloud의 불투명한 2차 인증·계정 잠금 해제 절차를 둘러싼 엔지니어들의 성토가 200개 넘게 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://iforgot.apple.com/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> iforgot 포털
              </a>
              <a href="https://news.ycombinator.com/item?id=50875702" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (205댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 5: Memory safe C and C++, checked at compile time (HN 50869995 통합) -->
        <div class="minor-item" id="minor-hn-5" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 328점 (💬 236)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 17.4시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 18.85 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;C와 C++에서도 Rust급 컴파일 타임 메모리 안전성을 검증할 수 있을까?&quot; : Safe-C Project</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">safe-c-project.github.io 공개(328점+51점 통합)와 툴체인 파편화 vs Cargo 생태계 현실론 격돌</span>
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
            <h3 class="minor-detail-headline">레거시 C/C++ 코드베이스에 소유권·수명 검증을 이식하려는 Safe-C 시도와 "결국 Cargo가 문제"라는 개발자 반응</h3>
            <div class="minor-detail-subheadline">Safe-C Project · Compile-Time Memory Safety · C/C++ vs Rust Toolchain Debate</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Rust에 필적하는 컴파일 타임 메모리 안전성 보장을 C와 C++에 도입하겠다고 선언한 <strong><code>safe-c-project</code></strong>가 웹사이트(328점·236댓글)와 GitHub 저장소(51점·48댓글) 양쪽으로 HN에 동시 등판하며 시스템 프로그래머들의 뜨거운 논쟁을 촉발했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[언어 진화 딜레마]</strong> C/C++ 컴파일 타임 정적 안전성 분석기(Safe-C) &rarr; 기존 코드 호환 시도 vs <strong>"문서 난해함 + 50개 빌드 도구 파편화 때문에 결국 Rust Cargo 쓴다"</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  비판적 댓글들은 "설치·테스트·린트·포매팅·패키지 관리를 위해 50가지 도구를 따로 엮어야 하는 C/C++ 환경의 피로도 때문에라도 여전히 Rust와 Cargo를 택할 수밖에 없다"는 의견과, LLM으로 급조된 듯한 문서 구성에 대한 아쉬움을 집중 제기했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://safe-c-project.github.io/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> Safe-C 공식 사이트
              </a>
              <a href="https://github.com/safe-c-project/safe-c" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소
              </a>
              <a href="https://news.ycombinator.com/item?id=50873078" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (236댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 10~20h] Item 6: Extracting Smart Home Device Firmware with Electromagnetic Fault Injection -->
        <div class="minor-item" id="minor-hn-6" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 10~20h</span>
                <span class="minor-metric">🔺 185점 (💬 23)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 18.2시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 10.17 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;스마트홈 기기 칩 위에 전자기 펄스를 쏴서 잠긴 부트로더 펌웨어를 끄집어내다&quot; : EMFI 펌웨어 추출기</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">vegantransistor/BoschSmartHome — 전자기 결함 주입(EMFI)으로 Bosch 스마트홈 칩셋 보호를 뚫은 하드웨어 해킹 리포트</span>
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
            <h3 class="minor-detail-headline">물리적 칩 패키지 개봉 없이 나노초 단위 EMFI 글리치로 읽기 보호(Readout Protection)를 우회한 실전 하드웨어 보안 연구</h3>
            <div class="minor-detail-subheadline">Hardware Security · Electromagnetic Fault Injection (EMFI) · PSA Level 3 · Firmware Extraction</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  18.2시간 만에 185점을 기록한 <strong><code>vegantransistor/BoschSmartHome</code></strong> Part 2 리포트는, 디버그 인터페이스가 잠긴 상용 스마트홈 IoT 기기 MCU 바로 위에서 정밀한 전자기 결함 주입(EMFI) 펄스를 터뜨려 부트 흐름 검증 명령을 건너뛰고 내부 펌웨어를 통째로 덤프한 과정을 공개했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[EMFI 공격 체인]</strong> MCU 전원·클록 트리거 포착 &rarr; 코일 프로브 나노초 EM 펄스 주입 &rarr; <strong>부트로더 읽기 보호 검사 분기(Skip/Flip)</strong> &rarr; 플래시 메모리 전체 추출
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  임베디드 보안 엔지니어들은 "결함 센서나 이중 체크 없는 부트 코드는 EMFI 앞에서 사실상 무방비"라며 ARM PSA Level 3 인증 여부를 따져야 한다고 짚었고, 디버그 인터페이스를 물리적으로 태워 절단(burn-through)한 칩의 방어 한계에 대한 깊이 있는 토론이 이어졌습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> 리포트 원문(GitHub)
              </a>
              <a href="https://news.ycombinator.com/item?id=50872883" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (23댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- ==================== HACKER NEWS BUCKET 3 (20~30h) ==================== -->
        <!-- [HN 20~30h] Item 7: The extended Riemann hypothesis -->
        <div class="minor-item" id="minor-hn-7" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 468점 (💬 279)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 24.0시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 19.54 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;MIT 수학과 교수진이 검증판에 올린 확장 리만 가설(ERH) — AI 수학 프리프린트와 Lean 형식 검증의 최전선&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">MIT Andrew Sutherland 페이지(math.mit.edu/~drew/erh/) 468점·279댓글과 형식 검증(Lean) 파장</span>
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
            <h3 class="minor-detail-headline">데데킨트 제타 함수의 확장 리만 가설 프리프린트를 둘러싼 MIT 수학과·Lean 검증 커뮤니티의 실시간 해부</h3>
            <div class="minor-detail-subheadline">MIT Mathematics · Extended Riemann Hypothesis · Lean Formal Verification</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  MIT 수학과 Andrew Sutherland 교수가 호스팅한 <strong>확장 리만 가설(ERH)</strong> 페이지(<code>math.mit.edu/~drew/erh/</code>)가 24시간 동안 HN 468점·279댓글을 끌어모았습니다. 데데킨트 제타 함수에 대한 ERH 증명 주장을 담은 최신 프리프린트와 이를 독립적으로 Lean 형식 검증하려는 학계·커뮤니티의 움직임이 맞물리며 폭발적 관심을 받았습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[AI 시대 수학 검증 패러다임]</strong> 밀레니엄 난제급 프리프린트 공개 &rarr; 학계 수동 심사 + <strong>커뮤니티 주도 Lean 형식 검증(<code>openai-erh-lean-check</code>)</strong> &rarr; 논리 공백 실시간 감사
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  HN에서는 <code>openai-erh-lean-check</code> 같은 독립 Lean 검증 저장소 링크가 공유되는 한편, "초고난도 수학 증명을 던지는 것보다 실제 소프트웨어 저장소를 1년간 깨뜨리지 않고 유지보수하는 능력이 더 어려운 것 아니냐"는 엔지니어들의 현실적 성찰도 공감을 얻었습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://math.mit.edu/~drew/erh/" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> MIT ERH 페이지
              </a>
              <a href="https://news.ycombinator.com/item?id=50870672" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (279댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 8: TableTop-Beamer -->
        <div class="minor-item" id="minor-hn-8" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 403점 (💬 84)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 29.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 13.56 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;테이블 위 실물 보드게임판에 날씨·안개·조명을 실시간 투사하다&quot; : TableTop-Beamer</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">McFredward/TableTop-Beamer — 보드게임용 천장 프로젝션 매핑 오픈소스(403점)와 '대형 TV 매립 테이블' 비교 토론</span>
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
            <h3 class="minor-detail-headline">물리적 보드게임 말과 종이 지도의 촉감을 지키면서 공간 분위기만 증강하는 오픈소스 프로젝션 매핑 툴</h3>
            <div class="minor-detail-subheadline">Open Source · Projection Mapping · Tabletop RPG / Board Games</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Show/GitHub 화제작으로 HN 403점·84댓글을 모은 <strong><code>McFredward/TableTop-Beamer</code></strong>는 테이블 위에 올려둔 실제 TRPG·보드게임 판 위로 빔프로젝터를 쏴 동적 조명, 안개, 물결, 화염 효과를 덧입히는 오픈소스 프로젝션 매핑 소프트웨어입니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[물리+디지털 보드 증강]</strong> 보드게임 테이블 4모서리 캘리브레이션 &rarr; 실시간 대기/조명 레이어 합성 &rarr; <strong>실물 피규어 위로 동적 이펙트 투사</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  댓글에서는 "천장 프로젝터 대신 대형 평면 TV를 테이블에 눕히고 반투명 매트를 덮으면 손 그림자 문제 없이 더 선명하지 않느냐"는 실용적 대안과 "반대로 프로젝션은 종이 지도나 입체 지형 위를 그대로 비출 수 있고 설치·보관이 압도적으로 편하다"는 옹호론이 맞섰습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://github.com/McFredward/TableTop-Beamer" target="_blank" rel="noopener noreferrer" class="minor-link github">
                <i data-lucide="github"></i> GitHub 저장소 방문
              </a>
              <a href="https://news.ycombinator.com/item?id=50867196" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (84댓글)
              </a>
            </div>
          </div>
        </div>

        <!-- [HN 20~30h] Item 9: Seagate has sold out all of next years HDD supply -->
        <div class="minor-item" id="minor-hn-9" onclick="toggleMinorItem(this)">
          <div class="minor-summary-bar">
            <div class="minor-summary-left">
              <div class="minor-meta-badges">
                <span class="minor-badge badge-hn">HN 20~30h</span>
                <span class="minor-metric">🔺 268점 (💬 208)</span>
                <span class="minor-time"><i data-lucide="clock" class="minor-icon"></i> 21.7시간 전 등록</span>
                <span class="minor-velocity"><i data-lucide="zap" class="minor-icon"></i> 12.36 포인트/h</span>
              </div>
              <div class="minor-title-line">
                <strong class="minor-headline-text">&quot;Seagate 내년 HDD 생산 물량 전량 매진, 가격 상한선 찾을 때까지 인상 예고 — 마진율 20%→60% 폭등&quot;</strong>
                <span class="minor-dash">—</span>
                <span class="minor-sub-text">AI 데이터센터 발 14분기 연속 공급 부족에 휩쓸린 하드디스크 시장과 셀프호스팅/홈랩 비용 폭탄 논쟁</span>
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
            <h3 class="minor-detail-headline">RAM·GPU에 이어 대용량 니어라인 HDD까지 삼켜버린 AI 데이터센터 수요, 무너지는 개인 셀프호스팅 경제학</h3>
            <div class="minor-detail-subheadline">Storage Supply Chain · Seagate Margin 60% · AI Datacenter Demand vs Self-Hosting</div>
            <div class="minor-story-body">
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="help-circle"></i> 왜 지금 뜨는가 (등장 배경)</div>
                <p class="minor-paragraph">
                  Tom's Hardware 보도를 인용해 HN 268점·208댓글을 기록한 이번 소식은, Seagate가 이미 내년치 HDD 생산 물량을 전량 매진시키고도 수요 상한선을 시험하기 위해 가격 인상을 멈추지 않고 있으며 매출총이익률이 <strong>20%에서 60%로 폭등</strong>했다는 충격적 수치를 전했습니다.
                </p>
              </div>
              <div class="minor-schematic">
                <div class="minor-box-flow">
                  <strong>[하드웨어 병목 연쇄]</strong> AI 학습·아카이브 데이터센터 발주 폭증 &rarr; 14분기 공급 부족 &rarr; Seagate 마진 60% &rarr; <strong>개인 NAS·홈랩·오픈소스 미러 스토리지 단가 급등</strong>
                </div>
              </div>
              <div class="minor-story-section">
                <div class="minor-section-tag"><i data-lucide="trending-up"></i> 커뮤니티 핵심 논점</div>
                <p class="minor-paragraph">
                  셀프호스팅 개발자들은 "GPU와 메모리에 이어 이제 가장 싸야 할 대용량 HDD마저 프로슈머의 손이 닿지 않는 가격대로 밀려나고 있다"며 소수 과점 스토리지 제조사 체제에서 경쟁이 실종된 현실을 성토했습니다.
                </p>
              </div>
            </div>
            <div class="minor-footer-links">
              <a href="https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage" target="_blank" rel="noopener noreferrer" class="minor-link demo">
                <i data-lucide="globe"></i> 보도 원문 보기
              </a>
              <a href="https://news.ycombinator.com/item?id=50871734" target="_blank" rel="noopener noreferrer" class="minor-link hn">
                <i data-lucide="message-square"></i> HN 토론 (208댓글)
              </a>
            </div>
          </div>
        </div>

      </div>
    </section>
"""
