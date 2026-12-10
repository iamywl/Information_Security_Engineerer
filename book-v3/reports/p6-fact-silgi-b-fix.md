# P6 사실 확인 반영 — silgi-b (k08~k14)

상태: 완료

입력: `reports/p6-fact-silgi-b.md` 수정 지시 F1~F7. 커밋하지 않았다. 임시 파일은 scratchpad `p6-silgi-b-fix/`(HEAD 원고 사본, 검사 비교용).

## 반영 결과

| # | 파일·위치 | 결과 | 내용·이유 |
|---|---|---|---|
| F1 | `silgi/concepts/k13-email-sec.html` 1089~1094행 | 반영 | awk 조건을 `$7 == "park@example.com"`로 바꿈. 둘째 줄·주석은 그대로. 괄호 설명에 "RS=""로 읽으면 항목 하나의 필드가 큐 ID($1), 크기($2), 도착 시각($3~$6), 발신자($7), 수신자($8~) 순이다" 추가(pre 블록이라 두 줄로 나눔). 원고의 큐 예시와 "마지막 수신자가 park인 항목"을 섞은 입력으로 로컬 awk를 실측해 발신자 항목만 골라짐을 확인. 문제 32 해설(P 517)은 지시대로 그대로 둠 |
| F2 | `silgi/concepts/k14-db-sec.html` 970행, `silgi/problems/k14-db-sec-problems.html` 420행 | 반영 | 개념편: `(OS errno 13 - Permission denied)`(5.7에서는 `(Errcode: 13 - Permission denied)`). 문제편 해설: `OS errno 13 - Permission denied`(5.7은 `Errcode: 13`). 모범답안·채점 기준은 이 문구를 요구하지 않아 배점·정답 변동 없음 |
| F3 | `silgi/concepts/k14-db-sec.html` 815행 | 반영 | "이 변수는 8.0.34에서 생겼으므로 그보다 앞선 판에서는 이 줄을 뺀 7개 행이 나온다." |
| F4 | `silgi/concepts/k09-router-security.html` 1433행 | 반영 | 지시 문구대로 바꿈. 장 첫 등장 병기 규칙에 따라 두 곳 덧붙임: "암호학적 인증(Cryptographic Authentication, 다이제스트를 붙이는 방식)", "HMAC[Keyed-Hash Message Authentication Code] 계열의 HMAC-SHA-256" |
| F5 | `silgi/concepts/k08-vpn-tls-wireless.html` 1559행 | 반영 | "PMF를 선택(`ieee80211w=1`)으로 둔 채" 삽입. 괄호 속 단서는 그대로 |
| F6 | `silgi/concepts/k08-vpn-tls-wireless.html` 1458행 | 반영 | 지시 문구대로 바꿈(사유 코드 6·7일 때만 SA Query) |
| F7 | `silgi/concepts/k09-router-security.html` 1503행 | 반영 | 지시 문구대로 바꿈. 장 첫 등장 병기로 GRE[Generic Routing Encapsulation], IGMP[Internet Group Management Protocol] 추가 |

의견 1~4(p6-fact-silgi-b.md)는 지시 범위(F1~F7) 밖이라 반영하지 않음.

## 검사 결과 (바뀐 5개 파일)

- 태그 짝: 오류 0, 미닫힘 0. SVG 파싱: 103개 전부 통과(k08 21, k09 27, k13 22, k14 22, k14 문제 1). id 중복 0. 그림은 고치지 않아 렌더 생략.
- `check_terms.py`: HEAD 사본과 비교해 새 누락 없음. k09에 "암호학 → Cryptology" 1건이 새로 잡히나 "암호학적 인증"을 Cryptology로 본 오탐이며 Cryptographic Authentication 병기를 붙임. k09 "반사 공격"(484행) 누락은 원래 있던 것. 옛 표기·보류·비괄호는 수정 전과 같음.
- `--parens`: 잇댐·겹침 0(수식 겹침 2건은 원래 있던 것). `--splits`: 0.

## 확인 필요

없음(p6-fact-silgi-b.md의 "확인하지 못한 것"은 그대로).

## GLOSSARY 추가 후보

- 암호학적 인증 — Cryptographic Authentication (k09, OSPF show 출력 문구). 넣으면 위 오탐도 사라진다.

```
상태: 완료
담당 파일: silgi/concepts/k08-vpn-tls-wireless.html, k09-router-security.html, k13-email-sec.html, k14-db-sec.html, silgi/problems/k14-db-sec-problems.html
한 일: F1~F7 7건 모두 반영(필수 2, 권장 5), 병기 추가 4건(Cryptographic Authentication, HMAC, GRE, IGMP). 정답·배점 변동 없음
검사 결과: 태그 짝·SVG 파싱·id 중복 이상 없음, check_terms 새 누락 0(오탐 1건 설명), --parens·--splits 0
확인 필요: 없음
다음 사람에게: k09 "반사 공격"(484행) 병기 누락은 이번 범위 밖이라 남아 있다
```
