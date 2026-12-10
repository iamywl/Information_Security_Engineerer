상태: 완료

# s24 형식 검사 보고서

담당 파일(읽기만 함, 수정 없음): book/vol2-concepts/s24-secure-coding-db-concept.html, book/vol2-concepts/s24-secure-coding-db-problems.html, book/vol1-summary/s24-secure-coding-db.html
검사 시점: 보강(P3) 직전 상태(git HEAD). `.deep`은 아직 없음.

## 요약
- 치명적 위반 없음. 태그·SVG·id·번호·문제편·그림 렌더 통과.
- 괄호 안 괄호 2건(개념 1770행, 문제편 908행), 옛 표기 2건, `.deep` 0개. 원어 실질 누락은 일반어뿐(요약본은 0).

## 1. 태그·SVG·id (통과)
| 파일 | 태그 짝 오류 | SVG 수 | SVG XML 오류 | 중복 id | style.css에 없는 클래스 |
|---|---|---|---|---|---|
| 개념편 | 0 | 44 | 0 | 없음 | 없음 |
| 문제편 | 0 | 3 | 0 | 없음 | 없음 |
| 요약본 | 0 | 7 | 0 | 없음 | 없음 |
- 인라인 style 속성·script·fill/stroke 속성 사용 0건.

## 2. 그림 번호·figcaption (통과)
- 개념편 그림 24-1 ~ 24-44 연속, figcaption 44/44. 문제편 24-P1, 24-P2. 요약본 그림 1~7(figcaption 7/7).

## 3. 문제편 (통과)
- 36문제 = 필기 28 + 실기 8(단답 4, 서술 3, 실무 1). 필기 정답 ①7 ②7 ③7 ④7. 난이도 하 7(19%) 중 19(53%) 상 10(28%). hot 10개.
- 필기 28문제 모두 선택지 4개·해설 li 4개. 실기 8문제 모두 해당 형식. 본문 정답과 「빠른 정답표」 불일치 0.

## 4. 구조 (통과)
- 머리(doctype, lang="ko", charset, viewport, title 형식, style.css 링크, book-head, h1)와 꼬리, 장 내 `.toc`(앵커 17 개 모두 id와 일치), 요약본 `<body class="summary">`가 s25와 같은 구조. 이전·다음 장 네비게이션은 s25에도 없음(차이 없음).
- `.deep` 0개(기준 3~8, 보강 전이므로 미달 예상). motive 17, trap 11.

## 5. 괄호 규칙 (REVISION 규칙 1-6)
- 괄호 안 괄호 2건(대괄호 규칙): 개념편 1770행 `(복사본이라 원 패킷(Packet)을 멈출 수 없음, TCP(Transmission Control Protocol) 리셋 정도)` → `패킷[Packet]`, `TCP[Transmission Control Protocol]`. 문제편 908행 `(벨-라파듈라(Bell-LaPadula) 관점에서도 …)` → `벨-라파듈라[Bell-LaPadula]`.
- 나머지 `nested` 검출은 코드 예시(`sizeof(buf)` 등)로 위반 아님. 잇댐 0.

## 6. 원어 병기 (check_terms, 장 단위 첫 등장)
- 개념편: 일반어만(프레임, IP 주소, 암호학, 자원 관리, 변조 방지). 비괄호 2건(42·318행)은 `IDS(Intrusion Detection System)`·`TOCTOU, Time-Of-Check…`처럼 이미 병기(오탐). 옛 표기 1건: `선형 합동 생성기` → `선형 합동법`(775행).
- 문제편: 일반어만(프록시, 암호학, IP 주소, 스위치).
- 요약본: 누락 0. 옛 표기 `OS 명령어 삽입`(112행)은 KISA 공식 항목명이므로 REVISION 결정 기록에 따라 그대로 두어도 됨(메인 판단).
- 실질 누락 0건, 옛 표기 1건(+공식명 1건).

## 7. 그림 렌더 (rsvg-convert, 5개 직접 확인: 개념 24-7, 24-14, 24-32, 24-34, 24-39)
- 글자 넘침·겹침·선 가로지름 없음. 24-34(GRANT 회수 트리)의 점선 끝에 화살촉이 없는 것은 회수 표현으로 보임. 위반 0.

## 확인 필요
없음(사실·수치는 판정하지 않음).

## 다음 사람에게
- 권장: 괄호 안 괄호 2건 대괄호로, 옛 표기 1건, `.deep` 추가.
- 임시 파일: /tmp/claude-1000/s/488449008305/scratchpad/s21-25-qa/s24/ (프로젝트 폴더에는 없음).
