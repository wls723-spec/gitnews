# -*- coding: utf-8 -*-
# Story 2: pocketbase/pocketbase (Moved off GitHub -> ganigeorgiev.com/pocketbase)

STORY_2_HTML = r"""
      <!-- ========================================================== -->
      <!-- [HERO 2] pocketbase/pocketbase : GitHub Exodus & BugStage  -->
      <!-- ========================================================== -->
      <article class="article-card" onclick="toggleArticle(this)">
        <div class="article-preview">
          <div class="article-thumb-wrapper">
            <img src="../assets/images/thumb_pocketbase.jpg" alt="PocketBase Leaving GitHub for Self-Hosted BugStage Forge Editorial Illustration" class="article-thumb-img">
            <div class="thumb-play-badge"><i data-lucide="anchor" style="width:12px;height:12px;fill:#fff;"></i> STORY #2 · INFRA &amp; OSS</div>
          </div>

          <div class="article-summary-box">
            <div class="article-meta">
              <span class="aggro-tag">⚓ HN 387점 · 225댓글 · ★61,601 · "GitHub 미러도 두지 않겠다"</span>
              <span class="platform-tag">Hacker News &amp; Go BaaS</span>
              <span class="platform-tag">pocketbase / pocketbase</span>
            </div>

            <h2 class="article-headline">
              "개발은 오직 개인 도메인에서만, 깃허브 미러조차 없다" — ★61,601 오픈소스 백엔드 왕자 'PocketBase'의 전격 GitHub 탈출 선언
            </h2>

            <div class="article-subheadline">
              단일 Go 바이너리와 SQLite로 Firebase·Supabase에 맞서던 스타 6만 1천 개 프로젝트 <code>pocketbase/pocketbase</code>가 이슈 #7872 공지와 함께 GitHub 저장소를 읽기 전용으로 잠그고 창시자의 자체 호스팅 포지(BugStage)로 완전 이주했다 (MIT)
            </div>
            <p class="article-snippet">
              GitHub 스타 61,601개, 포크 3,763개를 기록하며 인디 해커와 스타트업의 표준 단일 파일 백엔드로 군림해 온 <strong>PocketBase</strong>가 GitHub와 완전히 결별했습니다. 창시자 가니 게오르기예프(Gani Georgiev)는 저장소를 아카이브하고 핀 고정된 이슈 #7872를 통해 <strong>"모든 신규 개발은 <code>ganigeorgiev.com/pocketbase</code>에서만 진행되며 GitHub 미러는 유지하지 않겠다"</strong>고 선언해 해커 뉴스(<strong>387점·225개 댓글</strong>)에서 거대한 플랫폼 주권 논쟁을 촉발했습니다.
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
              <i data-lucide="flame"></i> 1. 리드: 6만 1천 스타 저장소 상단에 걸린 노란색 배너와 단 네 줄의 작별 인사
            </h3>
            <p>
              이번 주 개발자 커뮤니티의 타임라인을 달군 가장 의외의 장면은 코드가 아니라 이슈 #7872의 단 네 줄짜리 텍스트였다. 전 세계 풀스택 개발자들이 Supabase나 Firebase의 무거운 컨테이너 대신 즐겨 찾던 Go + SQLite 기반 BaaS <code>pocketbase/pocketbase</code>가 노란색 아카이브 배너와 함께 읽기 전용으로 굳어버린 것이다.
            </p>
            <p>
              보통 대형 오픈소스 프로젝트가 GitHub를 떠날 때도 검색 유입과 스타 유지, 의존성 호환을 위해 읽기 전용 동기화 미러(Mirror) 정도는 남겨두는 것이 관례다. 그러나 게오르기예프는 단호했다. <em>"신규 개발은 오직 <code>ganigeorgiev.com/pocketbase</code>에서만 이뤄지며, 적어도 내가 유지보수하는 GitHub 미러는 없을 것입니다."</em> 릴리즈와 보안 업데이트를 받아보려면 새 집으로 직접 와서 다시 구독하라는 건조한 통보였다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="compass"></i> 2. 넛 그라프: 왜 잘나가던 프로젝트는 'PR 없는 자체 포지'로 숨었는가
            </h3>
            <p>
              해커 뉴스(387점) 댓글 창은 순식간에 "왜?(Why?)"와 "대신 Forgejo나 `git.pocketbase.io`를 쓰지 그랬나"라는 반응, 그리고 GitHub 독점 체제와 AI 봇 스팸에 지친 1인 메인테이너들의 깊은 공감으로 갈라졌다. 사실 PocketBase의 탈출은 하루아침의 변덕이 아니다. 게오르기예프는 최근 <code>pocketbase.io/faq</code>와 보안 정책을 통해 AI 도구가 쏟아내는 저품질 이슈·PR과 LLM이 대량 작성한 '퍼포먼스성 보안 보고서'에 대한 극심한 피로감을 숨기지 않아 왔다.
            </p>

            <div class="editorial-quote">
              <p>
                "PocketBase는 스타트업도, 기업도 아니며 유료 팀도 없습니다. 문서조차 훑어볼 시간 없이 오로지 AI 도구에만 의존해 개발할 생각이라면 제발 PocketBase를 쓰지 마세요. <strong>(새 포지 BugStage는) 내 개인적 필요에 맞춘 1인 메인테이너용 좁은 스코프의 도구</strong>일 뿐입니다."
              </p>
              <small>— Gani Georgiev, PocketBase FAQ &amp; BugStage 소개문 요약 (2026.11 · HN 387점 · ★61,601)</small>
            </div>

            <p>
              실제로 그가 이주한 곳은 Gitea나 Codeberg가 아니라, 자신이 직접 깎아 만든 초경량 단일 메인테이너용 Git 포지(Forge) <strong>BugStage(<code>bugstage.dev</code>)</strong>였다. 흥미롭게도 BugStage에는 GitHub의 상징인 <strong>Pull Request(PR) 기능 자체가 의도적으로 빠져 있다</strong>. 오픈소스 유지보수의 주도권을 '불특정 다수의 PR 머지'에서 '창시자의 단일 비전과 직접 큐레이션'으로 되돌려 놓은 구조적 선택이다.
            </p>

            <h3 class="editorial-section-title">
              <i data-lucide="cpu"></i> 3. 기술 메커니즘: 단일 바이너리 철학의 완성, PocketBase에서 BugStage까지
            </h3>
            <p>
              PocketBase가 6만 명이 넘는 개발자들의 사랑을 받은 기술적 토대와, 그 철학이 그대로 이식된 자체 Git 포지 BugStage의 구조는 다음과 같이 맞닿아 있다:
            </p>
            <ul>
              <li><strong>임베디드 Go + SQLite 아키텍처(v0.42.3):</strong> 별도의 Postgres 클러스터, Redis, S3 프록시, 인증 서버를 띄울 필요 없이 단 하나의 Go 실행 파일 안에 WAL 모드의 SQLite, 실시간 WebSocket 구독, OAuth2/JWT 인증, 파일 스토리지, 스키마 빌더, Svelte 기반 관리자 대시보드, 그리고 자동 Let's Encrypt TLS까지 전부 묶어 넣었다.</li>
              <li><strong>1인 메인테이너용 포지 <code>BugStage</code>:</strong> 대형 팀 협업·CI/CD·무거운 리뷰 파이프라인을 덜어내고, 1인 개발자가 소스 저장소·이슈 트래킹·릴리즈 배포를 자신의 도메인(<code>ganigeorgiev.com</code>)에서 최소 자원으로 직접 통제할 수 있도록 설계했다.</li>
              <li><strong>초기 이주 과도기의 마찰:</strong> HN 이용자(<code>@kragen</code>)가 지적했듯 구형 브라우저에서 <code>Navigation API</code> 의존 스크립트로 인해 <code>ganigeorgiev.com/pocketbase/pocketbase</code>가 빈 화면 오류(<code>navigation is not defined</code>)를 내는 등 자체 호스팅 초기의 거친 모서리가 드러나며 "왜 검증된 Forgejo 대신 자작 포지를 택했는가"라는 논쟁도 뒤따랐다.</li>
            </ul>

            <!-- 순수 CSS/HTML 건축적 에디토리얼 구조도 -->
            <div class="schematic-container">
              <div class="schematic-header">
                <span class="schematic-title">PocketBase 플랫폼 탈출 구조 — 중앙집중 GitHub에서 1인 주권 포지로</span>
                <span class="schematic-badge">61.6k Stars · No GitHub Mirror · Self-Hosted BugStage</span>
              </div>
              <div class="schematic-grid">
                <div class="schematic-box step-1">
                  <div class="schematic-box-title">1. GitHub Read-Only Seal</div>
                  <div class="schematic-desc">
                    <code>pocketbase/pocketbase</code> 이슈 #7872 핀 고정<br>
                    저장소 읽기 전용 아카이브 &amp; <strong>공식 미러 중단</strong><br>
                    무분별한 AI 스팸 PR·LLM 보안 리포트 피로 차단
                  </div>
                </div>
                <div class="schematic-box step-2">
                  <div class="schematic-box-title">2. Self-Hosted BugStage</div>
                  <div class="schematic-desc">
                    <code>ganigeorgiev.com/pocketbase</code> 단일 허브 이전<br>
                    <strong>Pull Request 없는</strong> 1인 메인테이너 최적화 포지<br>
                    이슈 트래킹 · 릴리즈 배포 · 코드 호스팅 자급자족
                  </div>
                </div>
                <div class="schematic-box step-3">
                  <div class="schematic-box-title">3. Single-Binary Core (v0.42.3)</div>
                  <div class="schematic-desc">
                    Go 단일 파일 + Embedded SQLite 실시간 DB<br>
                    인증 · 파일 저장 · 관리자 UI · Auto TLS 내장<br>
                    클라우드 종속 없는 MIT 오픈소스 철학 일관 유지
                  </div>
                </div>
              </div>
            </div>

            <!-- 오픈소스 실구동 데모 쇼케이스 박스 -->
            <div class="media-showcase-box">
              <div class="showcase-header">
                <i data-lucide="monitor" class="showcase-icon"></i>
                <span class="showcase-title">GitHub 실화면 — pocketbase/pocketbase 아카이브 배너 및 이슈 #7872 이주 공지</span>
              </div>
              <img src="../assets/images/demo_pocketbase.png" alt="PocketBase GitHub Issue #7872 Archived Announcement" class="showcase-img">
              <p class="showcase-caption">
                ▲ ★61,601을 기록한 pocketbase/pocketbase 상단의 읽기 전용 아카이브 배너와 이슈 #7872. 창시자 가니 게오르기예프는 GitHub 미러를 두지 않고 자체 도메인으로 개발 거점을 완전 이전했다.
              </p>
            </div>

            <h3 class="editorial-section-title">
              <i data-lucide="shield-alert"></i> 4. 비즈니스 해자 &amp; 생태계 분기점: 빅테크 플랫폼 종속과 AI 스팸 시대의 '작은 웹'
            </h3>
            <p>
              2025~2026년 들어 Zig 언어 재단의 Codeberg 이주에 이어, 대중적인 MIT 라이선스 프로젝트인 PocketBase까지 GitHub에서 발을 뺀 사건은 개발자 플랫폼 지형에 균열이 생기고 있음을 보여준다. 기업형 오픈소스(Supabase, Appwrite)가 수백억 원의 VC 투자금을 업고 GitHub 스타 마케팅과 엔터프라이즈 클라우드 전환에 매달리는 동안, 진짜 '1인 장인'들은 GitHub의 소셜 네트워크 효과와 봇 트래픽을 과감히 버리기 시작했다.
            </p>
            <ul>
              <li><strong>발견 가능성(Discoverability)과 주권의 맞교환:</strong> GitHub를 떠나면 신규 유입과 외부 기여자(PR)는 급감할 수밖에 없다. 하지만 HN 스레드에서 <code>mtlynch</code>나 <code>alexjplant</code> 같은 개발자들이 Codefloe·Gitea·자체 k3s 포지 이주 경험을 공유했듯, '수만 명의 수동적 소비자'보다 '직접 찾아와 문서를 읽는 소수의 주체적 사용자'를 남기려는 탈중앙 포지 운동이 커지고 있다.</li>
              <li><strong>AI 보안 보고서 논쟁:</strong> 다만 게오르기예프의 "LLM으로 작성된 보안 리포트는 타당성 여부와 무관하게 검토하지 않는다"는 강경 정책에 대해서는 HN 내부에서도 "고통은 이해하지만 진짜 취약점까지 무시하는 건 위험하다(<code>@st3fan</code>)"는 날 선 비판이 맞섰다.</li>
            </ul>

            <h3 class="editorial-section-title">
              <i data-lucide="sparkles"></i> 5. 키커: 오픈소스의 집은 플랫폼이 아니라 URL이다
            </h3>
            <p>
              GitHub는 오랫동안 오픈소스의 동의어처럼 여겨졌다. 스타 수가 곧 신뢰도였고, GitHub 계정이 곧 개발자의 이력서였다.
            </p>
            <p>
              하지만 PocketBase의 6만 개 별표 뒤에 남은 노란색 배너는 오래된 진실을 일깨운다. MIT 라이선스 코드와 SQLite 파일 하나를 쥐고 있다면, 개발자는 언제든 거대 플랫폼의 부두에서 닻을 올리고 자신의 도메인이라는 작은 섬으로 항해할 수 있다는 사실이다.
            </p>

            <div class="project-links">
              <a href="https://www.youtube.com/results?search_query=pocketbase+moved+off+github+bugstage" target="_blank" rel="noopener noreferrer" class="project-link youtube">
                <i data-lucide="play-circle"></i> 유튜브 관련 리뷰보기
              </a>
              <a href="https://pocketbase.io/" target="_blank" rel="noopener noreferrer" class="project-link demo">
                <i data-lucide="external-link"></i> PocketBase 공식 홈페이지
              </a>
              <a href="https://github.com/pocketbase/pocketbase/issues/7872" target="_blank" rel="noopener noreferrer" class="project-link github">
                <i data-lucide="github"></i> GitHub 이슈 #7872 원문
              </a>
            </div>

          </div>
        </div>
      </article>
"""
