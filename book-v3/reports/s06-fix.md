# s06 전자서명·PKI — 검수 반영(fix)

상태: 완료
담당 파일: vol2-concepts/s06-signature-pki-concept.html(C), vol2-concepts/s06-signature-pki-problems.html(P), vol1-summary/s06-signature-pki.html(S)
입력: reports/s06-review.md(지적 27, 의견 5. Opus 대체 검수), reports/s06-qa.md
완료 지점: 전부 끝(C·P·S 반영, 검사 통과)
남은 일: 없음

## 추가 반영 — 표준 번호 한 번만(메인 지시)

- 기준: 파일마다 처음 의미 있게 설명하는 곳에 번호 한 번, 나머지는 "현행 DSS", "현행판", "9절의 두 표준" 등으로.
- 개념편 10곳 교체: FIPS 186 1(DSS 표 행), FIPS 186-4 1(비교표 → "DSS 개정 4판까지"), FIPS 186-5 5(570·574·628·637·1800행), RFC 5280 1(10절 표준 표 "X.509 · 인터넷 프로파일"), RFC 6960·5055 각 1(10절 표준 표 OCSP·SCVP 행), RFC 9810 1(12절 요약). 남은 번호: FIPS 186(DSA 동기), FIPS 186-4(그림 6-11 캡션), FIPS 186-5(DSS 표 행), RFC 6979(ECDSA), RFC 5280(8절 도입), RFC 6960(OCSP 동기), RFC 5055(SCVP 동기), RFC 4210·9810(CMP 행), RFC 4211(CRMF 행) — 각 1회.
- 문제편(FIPS 186-5 1회)·요약본(FIPS 186-4·186-5 각 1회)은 이미 기준에 맞아 그대로.
- 태그 짝·SVG·id 검사: 이상 없음.

## 지적별 반영 결과

| # | 위치 | 반영 |
|---|---|---|
| 1 | C 8절 기본 제약 | "사용자 인증(User Authentication)서로" → "사용자 인증서로". 같은 유형인 C 1절 표 "공유 비밀(Shared Secret)키(Secret Key, 대칭)" → "공유 비밀키(Shared Secret Key, 대칭)" |
| 2 | C 9절 CRL·OCSP 실습 | 안 (가) 채택. CRL 출력 일련번호 3B7710E2C4A90F01로 교체, "앞의 서버 인증서와 같다" 삭제. OCSP Revocation Time을 Dec 6 14:20:00으로. 설명 줄을 "12월 6일 폐지 → 12월 1일 CRL에 없고 12월 8일 CRL에야 실림, OCSP는 지금(12월 7일) 알려 줌"으로 |
| 3 | C 3절 DSA | DSS 표 행에 FIPS 186-5 현행(RSA·ECDSA·EdDSA만 승인, DSA는 기존 서명 검증만) 추가. 비교표 "FIPS 186-4까지. 186-5에서 신규 서명 생성 승인 제외". 그림 6-11 캡션 "FIPS 186-4의 (L, N) = (1024, 160)·(2048, 224)·(2048, 256)·(3072, 256)". 3절 .trap에 옛 교재 대비 한 줄. 12절 요약에도 반영 |
| 4 | C 그림 6-5·표·6-28·1절 | 그림 6-5 제목 "서명 검증(RSA 기준)", 상자 "공개키로 복원 V(RSA)", 캡션에 이산대수 계열 검증식 단서. 단계 표 머리 "(RSA 기준)"과 2·3단계 문구, 복원형/부가형 비교표 "검증" 행 수정. 그림 6-28 캡션에 RSA 기준·ECDSA 단서. 1절 기밀성 행 "풀어 볼 수 있다" 삭제 |
| 5 | C 비교표 Rabin | "제곱근 구하기가 소인수분해와 동등함이 증명됨(서명 방식 자체는 패딩·해시가 있어야 안전)" |
| 6 | C OCSP 표 응답 서명 | 정상 응답은 서명, 오류 응답은 무서명, 서명자 3유형(CA, CA가 OCSPSigning 넣어 직접 발급한 위임 응답자, 검증자가 따로 신뢰하도록 설정한 응답자) |
| 7 | C CMP | "(RFC 4210, 현행 RFC 9810)". 12절 요약 CMP에도 |
| 8 | C -nodes | "OpenSSL 3.0부터 -noenc가 정식, -nodes는 폐기 예정. 둘 다 동작" |
| 9 | C 그림 6-17 | "다중 서명 1개(서명자 수와 무관한 크기)" → "다중 서명(여러 서명자의 서명을 묶음)". 표 다중 서명 행에 순차형·집합형 구분 한 문장. 렌더 확인 |
| 10 | C 그림 6-33 캡션 | "CA의 서명" → "응답자의 서명" |
| 11 | C 파일 형식 표 | 표 아래 "확장자는 관례일 뿐…BEGIN이면 PEM, 이진이면 DER" 한 줄 |
| 12 | C 1절 정의 | .motive 뒤에 굵은 한 문장 정의 + 키 생성·서명·검증 세 알고리즘 문단. .motive 끝의 원어 병기는 정의 문단으로 옮김 |
| 13 | C 3절 EdDSA | ECDSA 절 뒤에 h4 "EdDSA" 문단(Schnorr 계열, 에드워즈 곡선, 결정적 k, Ed25519 32/64바이트, SSH·TLS 1.3, FIPS 186-5 승인). 비교표에 EdDSA 행 |
| 14 | C k 대책 | ECDSA 목록에 결정적 ECDSA(RFC 6979)와 FIPS 186-5 승인. DSA 표 "주의" 행에 대책 안내 |
| 15 | C .deep 0 → 5 | (a) 5절 공격 분류 뒤 "서명의 안전성 정의(EUF-CMA)", (b) 2절 부가형 뒤 "해시 후 서명이 해시함수에 요구하는 성질", (c) Schnorr 뒤 "왜 소수 위수 q의 부분군에서 계산하나"(Pohlig–Hellman, √q), (d) 9절 비교표 뒤 "폐지 확인의 알려진 한계"(soft-fail, Must-Staple, 짧은 유효기간, CRL 회귀 흐름은 "변경될 수 있다"로), (e) 8절 체인 검증 뒤 "경로 구성과 경로 검증은 별개다" |
| 16 | C 저장소·함정 LDAP | 저장소 행 "전통적으로 X.500·LDAP, 인터넷 PKI에서는 HTTP로도 배포(CRL·OCSP 주소에 LDAP·HTTP URI 모두)". 6절 .trap "시험에서 묻는 접근 프로토콜은 LDAP, 실제로는 HTTP도". 12절 요약도 |
| 17 | C 키 용도 | 9개 비트 모두(encipherOnly·decipherOnly 추가), nonRepudiation에 "최신 X.509에서는 contentCommitment" |
| 18 | C 598행 역원 | "곱셈 역원(Multiplicative Inverse, 모듈러 역원)". PKCS #3 "Diffie-Hellman 키 합의 표준"은 검수 판정대로 둠(check_terms 옛 표기 1건 남음, 의도) |
| 19 | P 기본 제한 | 6곳 모두 "기본 제약"(검수 집계 5보다 1곳 많았음). 22번 해설에 원어 병기 |
| 20 | P 14·36, S 그림 3 | 순서를 개념편 그림 6-16(PIMD ∥ OIMD)에 맞춰 통일: P 14번 선지 ③ 문장, 해설 ③ "H(H(PI) ∥ H(OI))", 15번 그림 title, 36번 모범답안 (2)에 "(PIMD ∥ OIMD)", 빠른 정답표 36, S 그림 3 캡션. 규격 원문 순서는 단정하지 않음(책 안 통일만) |
| 21 | P 05번 | ④ 해설 "복원형의 대표는 RSA 계열", 관련 개념 "자연스럽게 얻어지고(Nyberg–Rueppel 같은 예외)". 정답 ② 유지 |
| 22 | P 06번 | 해설 ③ 끝에 RSA 기준·DSA 계열 검증식 단서, 31번 참조. 그림 캡션도 "(RSA 기준)" |
| 23 | P 09번 | 관련 개념에 FIPS 186-5 현행 한 문장, ①이 여전히 옳은 이유. 정답 ② 유지 |
| 24 | S 함정 4 | "인증 경로에서 자체 서명 인증서(Self-signed Certificate)가 신뢰 앵커(Trust Anchor)로 쓰이는 것은 루트 CA다" |
| 25 | S 표 DSA | "NIST DSS(FIPS 186-4까지)의 알고리즘. 186-5에서는 기존 서명 검증용으로만 남음" |
| 26 | S 그림 3 | 20 참조 |
| 27 | S 3절 표 | EdDSA 행 추가(원어 병기 포함) |

## 의견 반영

| 의견 | 반영 여부 |
|---|---|
| 1 법령 기준 | 반영. C 11절 .motive 뒤 "법령 기준일: 2026-12-08. 현행은 2021.10.19 일부개정(2022.10.20 시행)본, 아래 골격은 그 뒤 달라지지 않음". 요약본에는 전자서명법 내용이 없어 넣지 않음 |
| 2 OCSP 비중 감소 | .deep (d) 안에 "OCSP 제공을 선택 사항으로 돌리고 CRL 중심으로 되돌아가는 흐름(업계 정책은 변경될 수 있다)"로만. 기관명·연도·Let's Encrypt는 쓰지 않음 |
| 3 SC-081 | 반영 안 함(검수 의견대로 손댈 필요 없음) |
| 4 만료 후 CRL 한 번 더 | 반영. C 9절 "유효기간 만료는 폐지 사유가 아니다" 문단, P 25번 정답 해설 괄호, S CRL 카드 괄호 |
| 5 RA 위치 | 반영. S "→ CA → RA(RA는 CA의 업무 창구)" |

## QA 반영

- 문제편 캡션 "문제 06/15/24 그림" → "그림 6-P1/6-P2/6-P3".
- .deep 0 → 5.
- 비괄호 병기: C 전자봉투 "(하이브리드 방식, 전자봉투[Digital Envelope])", 지불 게이트웨이 "은행(지불 게이트웨이[Payment Gateway])", 생일 공격은 새 .deep (b)의 첫 등장에 "생일 공격(Birthday Attack)"을 붙이고 그림 6-18 캡션은 "(생일 공격)"으로. P 800행 "PKCS #5(패스워드 기반 암호[PBE, Password-Based Encryption])".
- 옛 표기 "모듈러 역원" → 지적 18대로. "DH 키 합의"는 PKCS #3 정식 표제라 유지.

## 원어 병기 이동·추가(새 문장 때문에 첫 등장이 앞당겨진 것)

C: 키 쌍(Key Pair, 정의 문단으로 이동), 부가형 서명(Signature with Appendix), 제2 역상 저항성(Second Preimage Resistance), 보안 강도(Security Strength), 중국인의 나머지 정리(CRT, Chinese Remainder Theorem), SSH(Secure Shell), HTTP(HyperText Transfer Protocol, 9절의 기존 병기는 6절로 이동), PEM(Privacy Enhanced Mail), 곱셈 역원, EdDSA(Edwards-curve Digital Signature Algorithm), EUF-CMA, 랜덤 오라클 모델(Random Oracle Model). P: 기본 제약(Basic Constraints). S: ECDSA 원어를 그림 2 캡션으로 이동, HTTP, 자체 서명 인증서, 신뢰 앵커, EdDSA. 합계 병기 추가·이동 약 20건.

## 검사 결과

- 태그 짝·SVG XML 파싱·id 중복: 세 파일 모두 문제없음.
- .deep: C 5개.
- 문제편: 36문항(필기 28·실기 8), 필기 정답 분포 ①7 ②7 ③7 ④7. 정답 번호 변경 없음. 빠른 정답표 36행과 해설 정답 일치(스크립트 대조).
- 그림 렌더: C 그림 6-5(문구 "(RSA 기준)", "V(RSA)" 추가), 6-17(다중 서명 상자) 렌더해 넘침·겹침 없음 확인.
- check_terms: C 누락 4(전자서명 알고리즘·신청자·브리지 = QA가 판정한 일반어 오탐, 사용자 인증 = "사용자 인증서"의 일부라 합성어 규칙상 건너뜀), 옛 표기 1(PKCS #3 표제, 의도). P 누락 3(같은 일반어 오탐). S 0.
- --parens: 잇댐 0, 겹침 0(14번 해설의 H(H(…)) 수식을 한글 없는 꼴로 바꿔 해소). 나머지는 수식.
- 합성어 중간 병기: `check_terms.py --splits`가 아직 없어 scratchpad 스크립트(한글(원어)한글 패턴, 표 칸 경계·조사 제외)와 육안으로 검사. 실제 분리 2건(C "공유 비밀(Shared Secret)키", "사용자 인증(User Authentication)서") 수정, 작업 중 생긴 "집합(aggregate)형"도 "집합형(aggregate)"으로. 남은 것은 표 칸 경계와 동사·조사(부인할, 인가, 하여)뿐.

## 확인 필요

- RFC 6960 세부(오류 응답 무서명, 응답자 3유형)와 RFC 5280 3.3(만료 후 한 번 더 싣기): 검수자 기억 근거. 반영 문장은 "~할 수 있다" 수준으로 썼으나 원문 대조는 못 함 — C 9절 OCSP 표 "응답의 서명" 행, C 9절 첫 문단, P 25번, S CRL 카드.
- SET 이중 서명 이어 붙임 순서(PI 먼저): 책 안 통일만 했고 규격 원문은 확인 못 함 — C 그림 6-16, P 14·15·36, S 그림 3.
- 전자서명법 현행 버전(2021.10.19 일부개정, 2022.10.20 시행): 검수자가 law.go.kr 현행 표시로 확인했다고 적은 것을 따름 — C 11절 기준일 문단.
- FIPS 186-4의 DSA (L, N) 네 조합: 기억 근거 — C 그림 6-11 캡션.
- Ed25519 공개키 32바이트·서명 64바이트, SSH·TLS 1.3 사용: 기억 근거(널리 알려진 값) — C 3절 EdDSA 문단, 비교표.
- 웹 PKI의 OCSP 선택화·CRL 회귀 흐름: 의견 2(검수자 미확인). 기관·연도 없이 "변경될 수 있다"로만 씀 — C .deep (d).

## GLOSSARY 추가 후보

| 한글 | 원어 | 약어 | 비고 |
|---|---|---|---|
| EdDSA | Edwards-curve Digital Signature Algorithm | EdDSA | s06 |
| 에드워즈 곡선 | Edwards curve | | s06 |
| 결정적 ECDSA | Deterministic ECDSA | | s06 |
| 존재적 위조 불가(적응적 선택 메시지 공격 아래) | Existential Unforgeability under adaptive Chosen-Message Attack | EUF-CMA | s06 |
| 랜덤 오라클 모델 | Random Oracle Model | ROM | s06 |
| 서명 오라클 | Signing Oracle | | s06 |
| 경로 구성 | Path Building | | s06 (DPD의 이칭 "경로 구성 위임"과 구분) |
| 경로 검증 | Path Validation | | s06 |
| 집합 서명 | Aggregate Signature | | s06 (본문 "집합형") |
| 순차 다중 서명 | Sequential Multisignature | | s06 |
| Pohlig–Hellman 방법 | Pohlig–Hellman algorithm | | s06 |
| 콘텐츠 확약 | contentCommitment | | s06, 키 용도 비트명(번역어 미정, 원문 그대로 씀) |
| Must-Staple | TLS Feature extension (Must-Staple) | | s06 |
| 소프트 페일 / 하드 페일 | soft-fail / hard-fail | | s06 |

## 다음 사람에게

- 메인: 세 파일 커밋 가능. `check_terms.py --splits` 구현이 아직 없다(qa-checker·section-author 정의에는 있음).
- s31 개념편 859행 "SECTION 04" → "SECTION 06"은 s31 담당(검수 보고서 그대로).
- 표준 번호는 메인 지시(파일마다 한 번)대로 정리 완료("추가 반영" 절).

```
상태: 완료
담당 파일: vol2-concepts/s06-signature-pki-concept.html, vol2-concepts/s06-signature-pki-problems.html, vol1-summary/s06-signature-pki.html
한 일: 검수 지적 27건 모두 반영, 의견 5건 중 4건 반영. .deep 0→5개, EdDSA 문단·표 행 추가, CRL·OCSP 실습 시각 수정, RSA 한정 서술 7곳에 단서, 문제편 "기본 제한" 6곳·캡션 3개·이중 서명 순서 세 파일 통일, 합성어 분리 3건 수정, 병기 추가·이동 약 20건. 그림 2개 수정·렌더
검사 결과: 태그·SVG·id 이상 없음, 36문항 필기 ①~④ 각 7, 정답표 일치, --parens 잇댐·겹침 0, check_terms 남은 누락은 일반어 오탐과 합성어뿐
확인 필요: RFC 6960·5280 세부, SET 이어 붙임 순서, FIPS 186-4 (L,N), Ed25519 크기, 전자서명법 현행 버전, OCSP 선택화 흐름(위 표)
다음 사람에게: --splits 도구 미구현. 표준 번호는 파일마다 1회로 정리함(개념편 10곳 교체). s31 SECTION 04→06은 s31 담당
```
