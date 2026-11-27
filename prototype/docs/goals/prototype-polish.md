/goal

## 1) 작업 핵심 목표 및 범위
- 목표: 화면 16개의 `code.html`을 다듬어 세 가지를 모두 맞춘다.
  - `python3 -I _tools/check.py`가 exit 0이고 `CHECK SUMMARY` 줄의 모든 값이 0이다. 슬롭 문구·이모지·영문 제목, 동작하지 않는 조작 요소, 대표 흐름 누락, 지어낸 수치, 합친 파일 미갱신이 모두 0이라는 뜻이다.
  - 16개 화면 모두 aztks-agent 평가에서 GO를 받는다.
  - 결과 표가 `docs/goals/goal-report.md`에 저장된다.
- 시작 지점:
  - 작업 폴더: `/Users/SAMSUNG/Desktop/stitch_project_prototyping_tool` (git 저장소가 아님)
  - 원래 상태는 `_baseline/`에 복사해 두었다.
  - 시작할 때 `python3 -I _tools/check.py | tail -1` 기준선: `emoji=11 emdash=0 buzz=0 english=18 unwired=91 implied=6 flow_missing=16 numbers_added=0 build_stale=0`
- 작업 대상:
  - `s01` `s02` `s03` `s04` `s05_1` `s05_2` `s06` `s07` `s08` `s09` `s10` `s11` `x02` `x03` `x04` `x05` 폴더의 `code.html` 16개
  - 이 파일들로 다시 만드는 `axyourbody-prototype.html`
- 작업 자율성:
  - 작업 폴더 안 파일 편집과 아래 명령 실행은 사용자 확인 없이 진행한다.
    - `python3 -I _tools/build.py`
    - `python3 -I _tools/check.py`
    - 같은 폴더의 정적 서버 `python3 -m http.server 8765 --bind 127.0.0.1`
  - 중간 결정은 세부 규칙 7장 순서로 스스로 정하고, 작업 중 사용자에게 묻지 않는다.
  - 가릴 수 없는 결정은 `docs/goals/goal-questions.md`에 적고 넘어간다.

## 2) 작업 세부 규칙
- 세부 작업 규칙은 `docs/goals/original-requirements/prototype-polish.md`를 처음에 끝까지 읽고 그대로 적용한다. 그 안에 다음이 있다.
  - 기준 문서 목록
  - AI 슬롭 점검 목록과 이미 확인된 슬롭
  - 조작 완비 규칙
  - 화면별 대표 흐름과 뒤로 표
  - 지킬 것
  - 중간 결정 원칙
  - 바퀴 규칙
  - 보고서 형식
- 바퀴(round)
  - 한 바퀴는 화면 하나를 [고치기 → `python3 -I _tools/build.py` → `python3 -I _tools/check.py <id>` → aztks-agent 평가 → 보고서 갱신]까지 하는 것이다.
  - 한 바퀴에 15곳까지 고친다. 화면당 2바퀴까지 돈다.
  - 순서는 세부 규칙 8장을 따른다.
- 품질 관리 (aztks 두 번)
  - 고칠 때는 `/aztks` 기준(알아서 · 잘 · 딱 떨어지게 · 깔끔하게 · 센스 있게)으로 일한다.
  - 바퀴가 끝나면 Agent 도구로 `subagent_type: aztks-agent`를 부른다.
    - 프롬프트 첫 줄은 `MODE: EVALUATE`로 쓴다.
    - 대상 `code.html` 경로, 세부 규칙 파일, 그 화면의 `check.py` 출력을 넘긴다.
  - VERDICT와 TOP_FIX를 대화에 남긴다. NO-GO면 TOP_FIX부터 바로 고쳐 다시 평가받는다.
- 화면 사이 이동
  - 화면 사이 이동은 `data-goto="<id>"`로만 잇는다.
  - 화면 안 동작은 그 화면의 `<script>`에 쓴다.
  - 새 외부 라이브러리는 넣지 않는다.
- 기록
  - 바퀴마다 `docs/goals/goal-report.md`를 세부 규칙 9장 형식으로 갱신한다.
  - 맨 위 카운터 줄 `SCREENS_GO: n / 16`, `ROUNDS: n`, `QUESTIONS: n`을 함께 고친다.

## 3) 종료 조건 및 종료 방법
- turn: `/goal` 평가자가 진행 상태를 한 번 점검하는 메인 에이전트 응답 한 번을 말한다.
- 종료 조건 (아래 중 하나라도 충족되는 순간 즉시 멈춘다):
  - `check.py` 전체 실행이 exit 0이고, `goal-report.md`의 `SCREENS_GO: 16 / 16` → STOP REASON: ALL_GO
  - 모든 화면이 2바퀴를 다 썼다 (남은 NO-GO 화면은 보고서에 그대로 남긴다) → STOP REASON: ROUND_CAP
  - `goal-questions.md`의 질문이 10개에 도달했다 → STOP REASON: QUESTION_BUDGET
  - turn 누적 60회에 도달했다 → STOP REASON: TURN_CAP (= or stop after 60 turns)
- 종료 방법:
  1) `docs/goals/goal-report.md` 마지막 줄에 `STOP REASON: <코드>`를 덧붙인다.
  2) 아래 두 명령을 실행해 출력을 대화에 남긴다. ALL_GO라면 마지막 줄이 `CHECK SUMMARY: ... 모두 0`이고 `EXIT 0`이어야 한다.
     - `python3 -I _tools/build.py`
     - `python3 -I _tools/check.py; echo "EXIT $?"`
  3) `head -3 docs/goals/goal-report.md && tail -1 docs/goals/goal-report.md`를 실행해 카운터 세 줄과 STOP REASON 줄을 대화에 남긴다.
  4) 화면별 대표 흐름 확인
     - `grep -o 'data-goto="[^"]*"' s*/code.html x*/code.html | sort | uniq -c`를 실행해 화면마다 이어진 도착 화면을 대화에 남긴다.
     - 브라우저 도구가 있으면 정적 서버를 띄운다.
     - 휴대폰 폭(375px)에서 `axyourbody-prototype.html#s01`부터 과업 1 흐름(s01→s02→s03→s04→s05_1→s06→s01)을 눌러 따라간다.
     - 화면마다 지나간 화면 id를 대화에 남긴 뒤 서버를 끈다.

## 4) 기타 제약조건
- 수정하지 않는 것
  - `_baseline/` 안의 파일
  - `warm_paper_editorial/DESIGN.md`
  - `_tools/check.py`
  - `docs/goals/original-requirements/prototype-polish.md`
  - `/Users/SAMSUNG/Desktop/ax-wave-uxui/` 폴더 안의 모든 파일 (읽기만 한다)
- `_tools/build.py`와 `_tools/shell.html`은 화면을 고친 결과가 반영되지 않는 버그가 있을 때만 고치고, 그 내용을 보고서에 적는다.
- `axyourbody-prototype.html`은 손으로 고치지 않는다. 항상 `build.py`로 만든다.
- 화면을 새로 만들거나 지우지 않는다. 화면 id, 아래 메뉴 3개, 흐름 순서, 화면에 보이는 수치는 바꾸지 않는다. 새 수치를 지어내지 않는다.
- 하지 않는 것
  - 작업 폴더 밖에 파일을 쓰는 것
  - 프로그램이나 패키지를 설치하는 것 (`npm`, `pip` 등)
  - 인터넷에서 파일을 받는 것
  - git 작업
- 예외: 작업 폴더 안의 `docs/goals/goal-report.md`와 `docs/goals/goal-questions.md`는 만들고 고칠 수 있다.
