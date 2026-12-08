# s07 키 관리·난수 — 검수 반영(fix)

상태: 완료
담당 파일: vol2-concepts/s07-key-random-concept.html(C), vol2-concepts/s07-key-random-problems.html(P), vol1-summary/s07-key-random.html(S)
입력: reports/s07-review.md(Opus 대체 검수), reports/s07-qa.md
완료 지점: 전부(C·P·S 반영, 검사, 합성어 분할 정리)
남은 일: 없음

## 지적별 반영 결과

| # | 위치 | 지적 | 반영 |
|---|---|---|---|
| C1 | C 전체 | .deep 0개 | 반영. 6개 추가: ① DH/CDH·작은 부분군(4절), ② 공개키 NS–Lowe 공격·NSL(4절), ③ 다음 비트 검정·Yao(7절), ④ SP 800-90A/B/C 3부 구조 + 역추적·예측 저항성 + 연속 건강 검사(9절), ⑤ 키 상태·암호 주기의 두 기간(3절), ⑥ Shamir 정보이론적 안전성(5절) |
| C2 | C 1절 키 정의 | 공개키 누락 | 반영. "암호 알고리즘의 동작을 정하는 매개변수, 대칭키·개인키는 비밀, 공개키는 공개" |
| C3 | C 1절 2곳 | "전수 조사은" | 반영. "전수 조사는" |
| C4 | C 1절 보안 강도 표 | 3DES·양자 단서 | 반영. 3키 3DES 2023 이후 새 보호 금지, 양자 일정은 SECTION 04 함정 참조(연도는 쓰지 않음) |
| C5 | C 3절 암호 주기 | 주기 만료 후 복호용 사용 | 반영. 본문 한 문장 + .deep ⑤ |
| C6 | C 3절 갱신 | 해시 연쇄는 이후 키 노출 | 반영. "노출 의심 시 새 난수로 다시 생성" 추가 |
| C7 | C 4절 MITM 대책 | DHE를 인증 수단처럼 | 반영. 서버 서명·인증서가 인증, "임시"는 인증이 아님 명시 |
| C8 | C 4절 DH 안전성 | 이산대수 동치처럼 읽힘 | 반영(.deep ①). 본문·trap 관용 표현 유지 |
| C9 | C 6절 PBE trap·도입 | KEK 단정 | 반영. 2단 구성은 권장·흔함, openssl enc처럼 직접 암호화도 있음. 그림 7-17 캡션에 "KEK–CEK 2단 구성" |
| C10 | C 8절 X9.17 | K 노출 시 서술 | 반영. V만 알면 못 따라감, K가 새면 따라감·재시드 구조 없음 "약점으로 지적된다"(단정 회피) |
| C11 | C 8절 X9.31 | 현행성 | 반영. "현재 NIST 승인 생성기가 아니며 SP 800-90A DRBG를 쓴다". 퇴출 연도는 쓰지 않음 |
| C12 | C 7~9절 | SP 800-90 구조·저항성 누락 | 반영. 7절 표에 DRBG 풀이름, 9절 재시드 행 수정, .deep ④, 10절 대책·한눈에 정리 갱신 |
| C13 | C 9절 RDRAND | 엔트로피원 분류 | 반영(단정 회피). "RDSEED·RDRAND 명령 등. 출력이 칩 내부 결정적 생성기를 거친 값일 수 있어 OS는 다른 원천과 섞음" |
| C14 | C 9절 entropy_avail | 5.18+ 불일치 | 반영(버전 번호 생략). "옛 커널에서는 작을 수 있었다. 최근 커널은 초기화 후 256 같은 고정값" |
| C15 | C 7절 trap | ⊃ 기호 방향 | 반영. 함의 화살표 + 집합으로 볼 때의 방향 병기. 그림 7-21 캡션, 한눈에 정리도 수정 |
| C의견1 | C 4절 표 | KDC 분류 3분류 병기 | 반영. 4절 trap에 한 줄, S에도 |
| C의견2 | C 9절 TRNG | 건강 검사 | 반영. 본문 한 문단 + .deep ④ |
| P1 | P 21·30 관련 개념 | ⊂/⊃ 불일치 | 반영. 함의 화살표로 통일 |
| P2 | P 21 ③, P 24 ③ | 원인은 결정성 | 반영 |
| P3 | P 34 관련 개념 | "PBE를 그대로 구현" | 반영. "직접 암호화하는 단순한 형태의 PBE, 그림 7-17의 2단 구성과 다름" |
| P4 | P 26 ④ | 충분한 엔트로피 조건 | 반영. 예측 저항성·반복 추측 공격 언급 |
| P5 | P 25 관련 개념 | 현행성 | 반영. 약점·비승인·DRBG |
| P6 | P 13 관련 개념 | PFS 대상 | 반영. "노출 이전 세션 보호, 이후는 아님, MITM 방지는 서명" |
| P의견1 | P 27 채점 | 장기 키 | 반영. "(나) 배점 절반" |
| P의견2 | P 04 | CEK 원어 | 해설에 "표준 문서는 Content-Encryption Key/Key-Encryption Key" 한 줄. GLOSSARY 이칭은 아래 후보로 |
| S1 | S 갱신 행 | 이후 키 계산됨 | 반영 |
| S2 | S 3절 | 키 전송/합의·PFS 없음 | 반영. 그림 3 아래 비교표 + PFS `.key` 상자(3분류 병기 포함) |
| S3 | S 그림 5 캡션 | 결정성 | 반영 |
| S4 | S PBE 카드 | 2단 구성 단서 | 반영. 카드와 그림 4 캡션 |
| S5 | S 함정 1 | 세션키=CEK | 반영 |
| QA1 | P 그림 캡션 | "그림 A/B/C" | 반영. "그림 7-P1~P3". 본문 "09번 그림" → "09번 그림(그림 7-P1)" |
| QA2 | C .deep 0 | — | C1로 해결(6개) |
| 추가 | C 110행 | 합성어 분할 "도청(Eavesdropping)될" | 반영. "도청(Eavesdropping)에 노출될". --splits 3파일 0건 |

## 검사 결과
- 태그 짝·SVG XML 파싱·id 중복: 3파일 모두 문제없음. SVG 본체는 고치지 않음(캡션만) → 렌더 생략.
- 문제편: 34문제(필기 26, 실기 8), 정답 ①6 ②7 ③7 ④6 — 변경 없음, 빠른 정답표 불변. (필기 26문항이라 "각 7"은 구조상 불가, 기존 분포 유지)
- check_terms: C 누락 1(DES 줄 78 "3DES(Triple DES, 3키)" 오탐), 옛 표기 1(8절 소제목 "일방향 해시함수를 쓰는 방법" — 수험 관용 명칭이라 유지), 비괄호 2(PRF·CSPRNG, 기존). P 옛 표기 3(일방향 해시함수 2, 완전 순방향 비밀성은 이칭 소개 의도), 비괄호 1. S 비괄호 3(기존). 이번 수정으로 생긴 누락은 모두 해소.
- --parens: 겹침 0(C 한눈에 정리 "사전 분배(n(n−1)/2개)" 겹침 수정), 남은 것은 수식·빈칸 분류뿐.
- --splits: 0.

## 확인 필요
- RDRAND/RDSEED 내부 구조, 리눅스 entropy_avail 고정값(커널 버전), X9.17 K 노출 약점, SP 800-57 OUP 명칭, X9.31 비승인 시점: 검수자 기억 근거 → 원고는 단정하지 않는 표현(버전·연도 미기재)으로 씀.
- SP 800-57 키 상태 6개 이름(사전 활성화·활성·정지·비활성·침해·파기)은 "대략"으로 표기. 원문 대조 권장.
- 3키 3DES "2023년 이후 새 보호 금지"는 검수자가 SP 800-131A Rev.2로 근거 제시한 값을 그대로 씀.

## GLOSSARY 추가 후보
- 계산 Diffie-Hellman 문제 / Computational Diffie-Hellman Problem / CDH
- 작은 부분군 공격 / Small Subgroup Attack
- 다음 비트 검정 / Next-bit Test
- 역추적 저항성 / Backtracking Resistance
- 예측 저항성 / Prediction Resistance
- 결정적 난수 비트 생성기 / Deterministic Random Bit Generator / DRBG
- 난수 비트 생성기 / Random Bit Generator / RBG
- 생성자 사용 기간 / Originator Usage Period / OUP
- 키 전송 / Key Transport, 키 합의 / Key Agreement (GLOSSARY에 이미 있으면 무시)
- CEK 이칭 "Content-Encryption Key", KEK 이칭 "Key-Encryption Key"

---

상태: 완료
담당 파일: vol2-concepts/s07-key-random-concept.html, vol2-concepts/s07-key-random-problems.html, vol1-summary/s07-key-random.html
한 일: 검수 지적 30건 + 의견 4건 전부 반영, QA 위반 2건 해결. .deep 6개 추가, 문제 해설 9문항(04·13·21·24·25·26·27·30·34) 보강, 요약본에 키 전송/합의 비교표와 PFS 상자 추가, 문제편 캡션 "그림 7-P1~P3", 합성어 분할 1건 정리
검사 결과: 태그·SVG·id 이상 없음, 정답 분포 ①6 ②7 ③7 ④6 불변, check_terms 새 누락 0(남은 것은 기존 오탐·관용 표기), 괄호 겹침 0, 분할 0
확인 필요: RDRAND/RDSEED, entropy_avail 커널 버전, X9.17 약점, OUP, X9.31 비승인 시점(모두 단정 회피), SP 800-57 키 상태 이름
다음 사람에게: GLOSSARY 추가 후보 10건 확정 필요. 8절 소제목 "일방향 해시함수" 유지 여부는 GLOSSARY 검수에서 판정
