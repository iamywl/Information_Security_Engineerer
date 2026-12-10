상태: 완료
담당 파일: book/tools/check_terms.py, book/vol2-concepts/s11-access-threats-{concept,problems}.html, book/vol2-concepts/s31-it-security-laws-concept.html, book/reports/tool-check-terms.md
한 일: `--splits` 옵션 추가(설명은 tool-check-terms.md). 전권 실행 결과 최초 후보 약 200건은 대부분 표 칸·`<strong>` 제목 경계·조사·어미 오탐이라 도구에서 걸러 낸 뒤, 실제 분할만 남겼다. 최종 실제 분할은 8건이었다. 담당 범위(s01~s05, s11~s31) 2건을 고쳤다: s11 개념 1058줄, s11 문제 516줄의 `도청(Eavesdropping)자`를 `도청자(Eavesdropper)`로 바꿨다(GLOSSARY에는 `도청`만 있고 `도청자`가 없어, 낱말 전체 뒤로 옮기고 영어 대응어를 썼다. 필요하면 GLOSSARY에 `도청자 / Eavesdropper` 추가 후보). s31 개념 859줄 "SECTION 04"를 "SECTION 06"으로 고쳤다.
장별 건수(수정 전 실제 분할): s11 2건. 그 외 s01~s05, s12~s31은 0건. 최초 s06 개념 2건(115, 1205줄)은 다른 에이전트가 이미 고쳐 현재 0건이다.
s06~s10(건드리지 않음, 현재 건수): s07 개념 110줄 `도청(Eavesdropping)될`(1건), s08 문제 839줄 `공유 비밀(Shared Secret)값(key)`(1건), s09 개념 909줄 `공유 비밀(Shared Secret)키`(1건). s06·s10 0건.
검사 결과: 고친 3개 파일 모두 태그 짝 0 오류, `--parens` 0건, `--splits` 0건. 전권 `--splits` 합계는 남은 s07·s08·s09 3건뿐이다.
확인 필요: `도청자(Eavesdropper)`는 GLOSSARY에 없는 영어 대응어이므로 확정 여부 확인. 도구가 `X(Orig)되/받/했` 꼴(예: 도청(Eavesdropping)될, 인가(Authorization)받지)은 동사 어미라 제외한다. 이를 분할로 볼지 판단 필요.
다음 사람에게: s07 110줄은 `도청되`가 합성 동사이므로 `도청(Eavesdropping)` 뒤에 붙은 `될`을 풀어 쓰거나 그대로 둘지 s07 담당이 정한다. s08 문제 839줄은 `공유 비밀값(Shared Secret, key)` 꼴로, s09 개념 909줄은 `공유 비밀키(Shared Secret Key)` 꼴로 옮기면 된다.
