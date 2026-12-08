# 「도해로 이해하는 정보보안기사」 집필 프로젝트

정보보안기사 수험서(HTML). 원고는 `book/`: 필기편 `book/pilgi/`(1권 요약·2권 개념+문제·3권 기출), 실기편 `book/silgi/`(OUTLINE·AUTHORING-silgi, 개념(실습)편·문제편). 공용: `book/assets/`, `book/GLOSSARY.tsv`, `book/tools/`, `book/reports/`, `book/PROGRESS.md`.

## 세션을 시작하면 이 순서로 읽는다

1. `book/PROGRESS.md` — 현재 단계, 다음 할 일, 섹션 상태표. **여기서 이어서 한다.**
2. `git log --oneline -15` — 마지막 체크포인트 확인. PROGRESS와 어긋나면 git이 사실이다.
3. `book/reports/`에서 PROGRESS에 아직 반영되지 않은 보고서(최근 수정 순)를 확인해 반영한다.
4. 집필·검수를 직접 하거나 맡길 때만: `book/AUTHORING.md`(기본 규칙), `book/REVISION.md`(v2 개정 규칙, 우선), `book/GLOSSARY.tsv`.

원고 HTML 전체를 메인 세션에서 읽지 않는다(장당 100~200KB). 내용 작업은 서브에이전트에 맡기고 메인은 보고서만 읽는다.

## 메인 세션(오케스트레이터)의 일

- 작업을 섹션 단위로 쪼개 `.claude/agents/`의 에이전트에 맡긴다. 독립 섹션은 한 메시지에서 병렬로.
- **정책은 에이전트 파일이 기준이다.** 새 규칙·결정이 생기면 먼저 해당 `.claude/agents/<name>.md`에 쓰고(책 전체 규칙이면 `book/REVISION.md` 결정 기록에도), 그다음 에이전트를 띄운다. 작업 지시문에는 담당 파일·입력 보고서·그 작업에만 해당하는 사항만 넣고, 규칙은 "에이전트 정의를 따른다"로 가리킨다.
- 섹션이 검사·검수를 통과하면 커밋하고 `origin main`에 푸시한다(사용자 위임, 2026-12-08).
- 에이전트 보고서(`book/reports/sNN-<작업>.md`)를 읽고 PROGRESS.md 상태표·미결 사항·세션 로그를 갱신한다.
- 섹션 하나가 끝나 검사 통과하면 그 섹션 파일과 PROGRESS.md를 묶어 커밋한다(사용자가 커밋을 허락한 경우). 메시지: `sNN <단계>: <요약>`.
- 컨텍스트가 길어지면 새 작업을 시작하기 전에 PROGRESS.md를 먼저 갱신한다. 끊겨도 잃는 것이 진행 중인 한 섹션뿐이게.

## 모델 배분

| 에이전트 | 모델 | 맡는 일 |
|---|---|---|
| term-annotator | sonnet | 용어 추출, 1~25장 원어 병기 삽입, GLOSSARY 초안 |
| qa-checker | sonnet | 태그·SVG·문제 수·정답 분포·원어 병기 검사, 그림 렌더 확인 |
| section-author | opus | 26~31장 신규 집필, 1~25장 엄밀성 보강 |
| academic-reviewer | fable | 사실·정의·수치 검수, GLOSSARY 확정, 문제 정답 논란 판정 |

Fable은 비싸다. 판정이 필요한 곳(검수, 기준 확정, 법규·암호 수식)에만 쓰고 생성 작업에 쓰지 않는다.
Fable 한도가 소진되고 다른 모델 한도가 남아 있으면 academic-reviewer를 Opus로 대신 돌릴 수 있다(호출 시 model: opus). 보고서 맨 위에 `검수 모델: Opus(대체)`를 적고, 법규 장(s28~s31)과 GLOSSARY 확정은 대체하지 않는다. 대체 검수한 장은 PROGRESS에 표시해 두고 나중에 Fable로 재검수할지 판단한다.
메인 세션은 Opus로 둔다. 기계적 작업을 메인에서 직접 하지 않는다.

## 고정 규칙

- `assets/style.css`는 이 책의 의도(도해 중심, 원어 병기, 심화 분리)에 맞는 범위에서 클래스를 추가할 수 있다. 기존 클래스의 모양은 바꾸지 않는다. 추가하면 REVISION.md에 적는다.
- 임시 파일은 scratchpad의 자기 하위 폴더에만. 프로젝트 폴더에 남기지 않는다.
- 기출문제는 수집하지 않는다. 사용자가 따로 모아 `book/sources/`에 넣어 준다. 사실 확인용으로 RFC·NIST·법령 원문은 읽을 수 있다.
