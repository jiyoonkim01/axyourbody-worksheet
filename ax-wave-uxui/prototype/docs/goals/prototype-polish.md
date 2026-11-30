/goal

## 1) 작업 핵심 목표 및 범위
- 목표: 화면 16개의 `code.html`을 다듬어 아래 셋을 모두 맞춘다.
  - `python3 -I _tools/check.py`가 exit 0이다. 출력의 `CHECK SUMMARY` 줄에서 모든 값이 0이어야 한다.
  - 16개 화면이 모두 aztks-agent 평가에서 GO를 받는다.
  - 결과가 `goal/prototype-polish` 브랜치에 커밋되고 원격에 푸시된다.
- 시작 지점
  - 저장소: `/Users/SAMSUNG/Desktop/ax-wave-uxui` (원격 jiyoonkim01/axyourbody-worksheet, 기준 브랜치 main)
  - 작업 폴더: 그 안의 `ax-wave-uxui/prototype/`. 아래 명령은 모두 이 폴더에서 실행한다.
  - 화면 간 흐름과 화면 안 조작은 2026-11-27 `/aztks` 작업으로 먼저 채워 두었다. 시작 기준선(`python3 -I _tools/check.py | tail -1`):
    `emoji=11 emdash=0 buzz=0 english=18 unwired=0 implied=0 flow_missing=0 numbers_added=0 build_stale=0`
- 작업 대상
  - `s01` `s02` `s03` `s04` `s05_1` `s05_2` `s06` `s07` `s08` `s09` `s10` `s11` `x02` `x03` `x04` `x05` 폴더의 `code.html`
  - 위 파일로 다시 만드는 `axyourbody-prototype.html`
  - 세부 규칙 4장의 예외로 만드는 새 화면 폴더
- 작업 자율성
  - 화면마다 핵심 메시지 방향(세부 규칙 6장 표)을 바꾸지 않는 선에서, 레이아웃과 화면 표현은 충분히 스스로 정해 고친다.
  - 작업 중 사용자에게 묻지 않는다. 질문 파일도 만들지 않는다.
  - 방향이 갈리면 스스로 고르고, 그 의도를 `docs/goals/DECISION_LOG.md`에 남긴다. 사용자가 나중에 이어받을 수 있게 하기 위한 기록이다.
  - 자율 결정 예산: CORE 최대 5건, MINOR 최대 30건.
  - 작업 폴더 안 파일 편집, 아래 명령, `goal/prototype-polish` 브랜치의 커밋·푸시는 확인 없이 진행한다.
    - `python3 -I _tools/build.py`
    - `python3 -I _tools/check.py`
    - `python3 -I _tools/apply_kit.py`
    - 정적 서버 `python3 -m http.server 8765 --bind 127.0.0.1`

## 2) 작업 세부 규칙
- 세부 작업 규칙은 `docs/goals/original-requirements/prototype-polish.md`를 처음에 끝까지 읽고 그대로 적용한다. 그 안에 있는 것:
  - 기준 문서
  - 검토·수정 방식
  - AI 슬롭 점검 목록
  - 조작 완비 규칙과 끊긴 곳 잇기 예외
  - 대표 흐름 표
  - 지킬 것과 화면별 핵심 메시지
  - 자율성·결정 예산·결정 기록 형식
  - 바퀴 규칙
  - 보고서 형식
- 브랜치 준비 (가장 먼저, 저장소 루트에서)
  1. `git fetch origin`
  2. `goal/prototype-polish` 브랜치를 준비한다. 이미 있으면 새로 만들지 않고 그대로 이어서 쓴다.
     - 로컬에 있으면 `git switch goal/prototype-polish`
     - 원격에만 있으면 `git switch --track origin/goal/prototype-polish`
     - 둘 다 없으면 main에서 `git switch -c goal/prototype-polish`
  3. `ax-wave-uxui/prototype/`에 커밋하지 않은 변경이 있으면 첫 커밋으로 남긴다. 메시지: `sync: prototype after aztks interaction pass`
  4. `git push -u origin goal/prototype-polish`
- 검토와 수정은 코드 일괄 처리가 아니라 언어 처리로 한다.
  - 화면을 직접 읽고, 문장과 배치를 화면의 목적과 문맥에 비추어 하나씩 판단한다.
  - 고칠 곳마다 Edit 도구로 그 자리만 고친다.
  - 정규식 일괄 치환, `sed`·`awk`·스크립트로 여러 곳을 한꺼번에 바꾸는 것은 하지 않는다.
- 바퀴 (round)
  - 한 바퀴는 화면 하나에 대해 아래를 끝까지 하는 것이다.
    1. 고치기
    2. `python3 -I _tools/build.py`
    3. `python3 -I _tools/check.py <id>`
    4. aztks-agent 평가
    5. 보고서와 결정 기록 갱신
    6. 커밋
  - 한 바퀴에 30곳까지 고친다. 화면당 5바퀴까지 돈다.
- 품질 관리 (aztks 두 번)
  - 고칠 때는 `/aztks` 기준으로 일한다.
  - 바퀴가 끝나면 Agent 도구로 `subagent_type: aztks-agent`를 부른다.
    - 첫 줄은 `MODE: EVALUATE`로 쓴다.
    - 대상 `code.html`, 세부 규칙 파일, 그 화면의 `check.py` 출력, 6장 핵심 메시지 표를 넘긴다.
  - VERDICT와 TOP_FIX를 대화에 남긴다. NO-GO면 TOP_FIX부터 고쳐 다음 바퀴로 간다.
- 기록
  - `docs/goals/goal-report.md` 맨 위 카운터: `SCREENS_GO: n / 16`, `ROUNDS: n`, `CORE: n / 5`, `MINOR: m / 30`
  - `docs/goals/DECISION_LOG.md` 맨 위 카운터: `CORE: n / 5`, `MINOR: m / 30`
  - 결정마다 의도, 버린 안, 핵심 메시지를 지켰다는 근거, 되돌리는 법을 적는다.

## 3) 종료 조건 및 종료 방법
- turn: `/goal` 평가자가 진행 상태를 한 번 점검하는 메인 에이전트 응답 한 번을 말한다.
- 종료 조건 (아래 중 하나라도 충족되는 순간 즉시 멈춘다):
  - `check.py` 전체 실행이 exit 0이고, 보고서가 `SCREENS_GO: 16 / 16` → STOP REASON: ALL_GO
  - 6번째 CORE 결정이 필요해짐. 그 결정은 하지 않는다 → STOP REASON: CORE_BUDGET
  - 31번째 MINOR 결정이 필요해짐. 그 결정은 하지 않는다 → STOP REASON: MINOR_BUDGET
  - GO가 아닌 모든 화면이 5바퀴를 다 씀 → STOP REASON: ROUND_CAP
  - turn이 누적 120회에 도달 → STOP REASON: TURN_CAP (= or stop after 120 turns)
- 종료 방법:
  1) `docs/goals/goal-report.md` 마지막 줄에 `STOP REASON: <코드>`를 덧붙이고, "이어받는 분께" 절을 채운다.
  2) 아래 명령을 실행해 출력을 대화에 남긴다. ALL_GO면 `CHECK SUMMARY`의 값이 모두 0이고 `EXIT 0`이어야 한다.
     - `python3 -I _tools/build.py`
     - `python3 -I _tools/check.py; echo "EXIT $?"`
  3) 아래 명령을 실행해 카운터와 STOP REASON 줄을 대화에 남긴다.
     - `head -4 docs/goals/goal-report.md && tail -1 docs/goals/goal-report.md`
     - `head -3 docs/goals/DECISION_LOG.md`
  4) 남은 변경을 커밋하고 브랜치를 푸시한 뒤, 아래 명령의 출력을 대화에 남긴다.
     - 커밋 메시지: `polish: stop <STOP REASON>`
     - `git push origin goal/prototype-polish`
     - `git log --oneline main..goal/prototype-polish`
     - `git status -sb`
  5) 브라우저 도구가 있으면 정적 서버를 띄워 과업 1 흐름을 확인한다.
     - 휴대폰 폭(375px)에서 `axyourbody-prototype.html#s01`을 연다.
     - s01 → s02 → s03 → s04 → s05_1 → s06 → s01 순서로 대표 버튼을 눌러 간다.
     - 지나간 화면 id를 대화에 남기고, 서버를 끈다.

## 4) 기타 제약조건
- 브랜치
  - 모든 작업은 `goal/prototype-polish` 브랜치에서만 한다.
  - main에 커밋·머지·푸시하지 않는다. 강제 푸시(`--force`)를 하지 않는다. PR을 만들지 않는다.
  - 통합은 나중에 사용자가 main 기준으로 한다.
- 커밋에는 `ax-wave-uxui/prototype/` 아래 파일만 넣는다(`git add ax-wave-uxui/prototype`). 저장소의 `.claude/`, `screen_spec.md` 같은 다른 미추적 파일은 커밋하지 않는다.
- 수정하지 않는 것
  - `ax-wave-uxui/prototype/_baseline/`
  - `ax-wave-uxui/prototype/warm_paper_editorial/DESIGN.md`
  - `ax-wave-uxui/prototype/docs/goals/original-requirements/prototype-polish.md`
  - `ax-wave-uxui/prototype/_tools/check.py` (새 화면을 `SCREENS`·`FLOW`에 한 줄씩 더하는 것은 허용)
  - 저장소의 `ax-wave-uxui/prototype/` 밖 파일 (`worksheet.md`, `screen.md`, `screen_spec.md` 등). 읽기만 한다.
  - 바탕화면의 `stitch_project_prototyping_tool` 폴더 (예전 작업 폴더이며, 읽지도 고치지도 않는다)
- `axyourbody-prototype.html`은 손으로 고치지 않는다. 항상 `build.py`로 만든다.
- 하지 않는 것
  - 화면 id 바꾸기
  - 아래 메뉴 3개 바꾸기
  - `screen.md`의 흐름 순서와 화면별 핵심 메시지 방향 바꾸기
  - 화면에 보이는 수치를 바꾸거나 새로 지어내기
- 새 화면·메뉴·기능은 만들지 않는다. 단, 세부 규칙 4장의 "끊긴 곳 잇기" 예외는 허용하며 CORE 결정으로 센다.
- 프로그램이나 패키지를 설치하지 않는다. 인터넷에서 파일을 받지 않는다. 작업 폴더 밖에 파일을 쓰지 않는다.
