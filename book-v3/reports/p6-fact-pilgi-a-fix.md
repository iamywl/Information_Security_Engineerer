상태: 완료

# P6 사실 확인 반영 — pilgi-a (s01~s08)

입력: `reports/p6-fact-pilgi-a.md`(수정 지시 4건, 선택 보완 A·B). 기준일 2026-12-09.

## 반영 결과

| # | 지시 | 파일 | 결과 | 비고 |
|---|---|---|---|---|
| 1 | 그림 1-5 SVG 안 "HMAC-SHA-256 결과의 앞 8자리" → "설명용" | pilgi/vol2-concepts/s01-infosec-overview-concept.html | 반영 | 지시 문구 그대로. 렌더 확인(겹침 없음, 캡션 "설명용 값"과 일치) |
| 2 | 112비트 강도 문장에 고전 컴퓨터 기준·공개키 전환 일정 단서 | pilgi/vol2-concepts/s02-crypto-overview-concept.html | 반영 | 지시 문구 그대로, "SECTION 04"는 파일 관례대로 `s04-asymmetric-concept.html#s5` 링크로 |
| 3 | `-nodes` 어원 문구 완화 | pilgi/vol2-concepts/s06-signature-pki-concept.html | 반영 | 지시 문구 그대로. 뒤 문장(-noenc, deprecated) 유지 |
| 4 | HKDF를 KBKDF의 하위로 읽히는 분류 수정 | pilgi/vol2-concepts/s07-key-random-concept.html | 반영 | 지시 문구 그대로. 기존 `<strong>키 기반 KDF</strong>` 강조는 유지하고 병기를 [ ] 안으로 옮김 |
| A-1 | "세부 일정은 개정될 수 있다" → 확정형 | pilgi/vol2-concepts/s04-asymmetric-concept.html:1171 | 반영 | "(NIST IR 8547, 2026년 10월 확정)." |
| A-2 | "금지할 계획이다" → "금지하기로 했다" | s04-asymmetric-concept.html:2167 | 반영 | |
| A-3 | "옮길 계획이다" → "옮기기로 했다" | pilgi/vol2-concepts/s04-asymmetric-problems.html:566 | 반영 | 정답 영향 없음 |
| A-4 | "옮길 계획이다" → "옮기기로 했다" | pilgi/vol1-summary/s04-asymmetric.html:208 | 반영 | |
| A-5 | "사용 금지 예정" → "사용 금지" | pilgi/vol1-summary/s06-signature-pki.html:106 | 반영 | |
| B | 「지능정보화 기본법」 뒤 "제2조 제15호" | s01 개념편:126 | 보류 | 선택 사항이고, 위임 범위가 틀림/부분 항목과 IR 8547 문구로 한정됨. 정의를 처음 설명하는 곳이라 넣어도 규칙 위반은 아니므로 다음 패스에서 판단 |

s04 C:1930("전환 일정을 제시했다"), s06 C:580("전환 계획(NIST IR 8547)에서")은 이미 확정 사실과 어긋나지 않는 표현이어서 그대로 두었다.

## 검사

- 변경 8개 파일: html.parser 태그 짝 오류 0, 닫히지 않은 태그 0, SVG XML 파싱 오류 0, id 중복 0.
- `tools/check_terms.py`(기본·`--parens`·`--splits`): HEAD 사본과 결과 diff 없음(새 문제 0).
- 그림 1-5 렌더(rsvg-convert): 글자 잘림·겹침 없음.

```
상태: 완료
담당 파일: pilgi/vol2-concepts/s01·s02·s04(개념·문제)·s06·s07 개념편, pilgi/vol1-summary/s04·s06
한 일: 수정 지시 4건 전부 반영, 선택 보완 A 5곳 확정형으로 반영, B 1건 보류. 그림 수정 1개(1-5 SVG 문구)
검사 결과: 태그 짝·SVG 파싱·id 중복 이상 없음, check_terms 3종 HEAD 대비 변화 없음, 그림 1-5 렌더 정상
확인 필요: 없음(원 보고서의 확인 불가 5건은 그대로 미결)
다음 사람에게: 선택 보완 B(지능정보화 기본법 제2조 제15호)는 미반영. GLOSSARY 추가 후보 없음
```
