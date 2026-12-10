상태: 완료

# P6 사실 확인 — pilgi-a (s01~s08)

기준일 2026-12-09. 원고·GLOSSARY·PROGRESS는 고치지 않았다. 줄 번호는 오늘 HTML 줄 번호다(C = vol2 개념편, P = 문제편, S = vol1 요약본).

## 요약

- 항목 54건: 맞음 45 / 틀림 0 / 부분 4 / 확인 불가 5
- 맞음 45건 가운데 11건은 1차 출처를 열지 못해 기억 근거로 판정했다(표에 "기억" 표시).
- 문제 정답·채점에 영향을 주는 항목은 없다.
- 수정 지시 4건(모두 문구 보완 수준), 선택 보완 2건.
- 수집 범위: s01~s08의 student-fix·layout·review·fix, p4-fix/p4-rereview(s06·s07), PROGRESS "[P5 확인 필요]"·"미결 사항"에서 s01~s08을 가리키는 줄. layout 보고서 8개는 모두 "확인 필요: 없음".

새로 확인된 현행 사실(다른 장에도 걸림):
- NIST IR 8547은 2026-10-27 최종판이 나왔다. RSA·ECDSA·EdDSA·DH·ECDH·MQV 전체(고전 강도 112비트 이상 모두)가 "Deprecated after 2030 / Disallowed after 2035"다(표 2·표 4). SP 800-57이 예고했던 "112비트 공개키 2031-01-01 금지"는 이 일정으로 대체됐다(4.1.1절).
- SP 800-131A는 Rev.2(2019)가 여전히 현행이다. IR 8547 최종판 참고문헌이 Rev.2를 인용하고 Rev.3는 2024년 초안으로만 적는다.
- TACACS+ over TLS 1.3은 RFC 9887(2025-12, RFC 8907 갱신)로 표준화됐다.

## 항목 표

| # | 장 | 항목 | 위치 | 판정 | 근거 |
|---|---|---|---|---|---|
| 1 | s01 | DoA = Degree of Assurance | C:1257, S:336 | 확인 불가 | 이 약어를 정의한 표준·고시를 찾지 못했다(검색 엔진은 봇 차단, KISA 암호·가이드 페이지 리다이렉트). 원고는 "국내 수험서와 ISMS 실무의 관용 약어"로 쓰고 국제 표준 용어(위험 수용 기준)를 따로 밝혀 두었으므로 현 문구 유지 가능 |
| 2 | s01 | 「지능정보화 기본법」 정보보호 정의 | C:126, S:83 | 맞음 | law.go.kr 현행(시행 2026-01-22, 법률 제20672호) 제2조 제15호: "정보의 수집ㆍ가공ㆍ저장ㆍ검색ㆍ송신 또는 수신 중 발생할 수 있는 정보의 훼손ㆍ변조ㆍ유출 등을 방지하기 위한 관리적ㆍ기술적 수단(이하 "정보보호시스템"이라 한다)을 마련하는 것". 원고의 취지 서술과 "물리적은 없다"가 원문과 일치. 조 번호를 적으려면 제2조 제15호 |
| 3 | s01 | 서비스–메커니즘 표(가용성 행 포함) | C:965~974 | 맞음(기억) | X.800 표 1의 다섯 범주 대응과 스탈링스 표의 가용성 행(데이터 무결성·인증 교환)에 부합. ITU PDF는 내려받기가 HTML로 돌아와 원문을 열지 못했다. "이 책의 해석" 표시는 적절 |
| 4 | s01 | 그림 1-5 MAC 예시값 0aa7daf6·bf2a03d3 | C:228~247 | 부분 | 키와 입력 형식이 없어 재계산 불가. 캡션(C:249)은 "설명용 값"인데 그림 안 문구(C:247)는 "HMAC-SHA-256 결과의 앞 8자리"라고 실제 계산값처럼 적혀 서로 어긋난다 → 수정 지시 1 |
| 5 | s02 | 3키 3DES 2023년 말 이후 신규 암호화 불허, 복호만 허용 | C:2574 (s07 C:86, S:258, s04 C:1812도 같음) | 맞음 | SP 800-131A Rev.2 표 1: "Three-key TDEA Encryption — Deprecated through 2023, Disallowed after 2023 / Decryption — Legacy use", 2절 본문 "After December 31, 2023 … disallowed for encryption" |
| 6 | s02 | 112비트 강도 2030년까지, 이후 128비트 이상 | C:2574 | 부분 | SP 800-57 Part 1 Rev.5·SP 800-131A Rev.2(1.2.1절 "transition to a security strength of 128 bits in 2030") 기준으로는 맞다. 다만 IR 8547 최종판(2026-10) 4.1.1절이 공개키의 112비트 금지 예정을 "2030 이후 자제, 2035 이후 금지"로 바꿨다. s04(C:1170~1171)·s07(C:86)은 이 단서를 달았는데 s02 C:2574에는 없다 → 수정 지시 2(보완). 정답 영향 없음 |
| 7 | s02 | 일반 수체 체 상수 1.92 | C:2587 | 맞음 | (64/9)^(1/3) = 1.9230 직접 계산 |
| 8 | s02 | CCRA 상호인정 범위 cPP 또는 EAL2(개정 전 EAL4) | C:2783, P:648, P:953, S:274, S:353 | 맞음 | CCRA 2014(2014-07-02, 2014-09-08 비준) 제2조: "1) a collaborative Protection Profile (cPP) … assurance components up to level 4 and ALC_FLR … 2) Evaluation Assurance Levels 1 through 2 and ALC_FLR" |
| 9 | s02 | 에니그마 주기 26×25×26 = 16,900 | C:1296 | 맞음 | 산술 확인. 이중 걸음으로 가운데 회전자 유효 위치가 25라는 점은 기억 근거 |
| 10 | s02 | CAVP는 CMVP의 전제 | 개념편 6.x | 맞음 | CSRC CAVP 페이지: "Cryptographic algorithm validation is a prerequisite of cryptographic module validation" |
| 11 | s02 | FIPS 140-2 수준 2(변조 증거·역할 기반 인증), 수준 3(변조 시 영점화·신원 기반 인증) | C:2731~2735, S:352 | 맞음 | FIPS 140-2 1.2절·1.3절 |
| 12 | s02 | JPEG이 DCT를 쓴다 | 개념편 워터마킹 | 맞음(기억) | ITU-T T.81(JPEG) 기본 방식. 원문은 열지 않았다 |
| 13 | s03 | ARIA = Academy·Research Institute·Agency | P:434 | 확인 불가 | seed.kisa.or.kr가 kisa.or.kr/1040209(암호모듈 검증 안내)로 넘어가고, web.archive.org는 가져올 수 없었다. RFC 5794에는 이름 풀이가 없다. 원고의 "머리글자로 알려져 있다"는 단정이 아니므로 유지 가능 |
| 14 | s03 | LEA 구조 분류(ARX, 일반화 Feistel 계열로 설명하기도) | C:366, P:438, S:33 | 확인 불가 | 같은 이유로 KISA 명세·KS X 3246 원문 미열람. 원고 표현은 양쪽을 다 열어 두어 유지 가능 |
| 15 | s03 | SEED: 1999년, KISA의 전신 한국정보보호센터 개발 | C:1634 | 맞음 | RFC 4269 1.2절: "developed by KISA (Korea Information Security Agency) since 1998". 1999년 당시 기관명이 한국정보보호센터(2001년 한국정보보호진흥원, 2009년 한국인터넷진흥원)라는 연혁은 기억 근거 |
| 16 | s03 | 2키 3DES: 기지 평문 2^t개면 약 2^(120−t), NIST 평가 80비트 이하 | C:1115, C:1127, C:1135, P:303, S:167, S:333 | 맞음 | "≤ 80 — 2TDEA"는 SP 800-57 Part 1 Rev.5 표 2로 확인. 2^(120−t)는 van Oorschot·Wiener(1990) 결과로 기억 근거 |
| 17 | s04 | NIST 전환 일정: RSA·DH·ECC 키 길이와 무관하게 2030 이후 자제, 2035 이후 금지 | C:1171, C:1930, C:2167, P:566, S:208 (s06 C:580, S:106) | 맞음 | NIST IR 8547 최종판(2026-10-27) 표 2·표 4. "세부 일정은 개정될 수 있다", "계획이다", "예정"은 이제 확정 표현으로 바꿔도 된다(선택 보완 A) |
| 18 | s04·s06 | FIPS 186-5에서 DSA 서명 생성 승인 제외, 검증만 허용 | s04·s06 개념편 | 맞음 | FIPS 186-5 머리말·부록: "This standard no longer approves the DSA for digital signature generation. However, the DSA may be used to verify signatures generated prior to…" |
| 19 | s04 | SP 800-131A Rev.3 최종판 여부 | 원고 미사용 | 맞음(영향 없음) | 아직 초안. csrc …/131/a/r3/final은 404, IR 8547 최종판이 Rev.2를 인용. 원고는 판 번호 없이 "SP 800-131A"로만 쓴다 |
| 20 | s04 | KISA 「암호 알고리즘 및 키 길이 이용 안내서」 수치 | 원고 미사용 | 확인 불가 | KISA 암호 사이트 리다이렉트로 원문 미열람. 원고가 인용하지 않으므로 조치 없음 |
| 21 | s04 | RSAES-OAEP 표기 | C:1290 | 맞음 | RFC 8017 7.1절 제목 "RSAES-OAEP" |
| 22 | s05 | 그림 5-27 블록체인 해시 4개 | C:1340~1392 | 맞음 | 캡션의 입력 규칙대로 SHA-256 재계산: fc159c06, 2efa30fb, 53565b62, 변조 시 3cb7cb75. 모두 일치 |
| 23 | s05 | SSH에서 AES-GCM 사용(그림 5-37 "TLS 1.2/1.3, IPsec, SSH") | 개념편 그림 5-37 | 맞음 | RFC 5647(SSH 전송 계층용 AES-GCM). 로컬 `ssh -Q cipher`에 aes128-gcm@openssh.com·aes256-gcm@openssh.com |
| 24 | s06 | OCSP 오류 응답은 서명되지 않는다 | C:1526 | 맞음 | RFC 6960 2.3절: "In case of errors, the OCSP responder may return an error message. These messages are not signed." |
| 25 | s06 | OCSP 응답 서명자 세 유형 | C:1526 | 맞음 | RFC 6960 4.2.2.2절 기준 1~3(로컬 설정 / 발급 CA / id-kp-OCSPSigning을 넣어 그 CA가 발급) |
| 26 | s06 | 폐지 인증서는 만료 뒤 정기 CRL에 한 번 더 실린 다음 빠질 수 있다 | C:1399, P:720, S:273 | 맞음 | RFC 5280 3.3절: "An entry MUST NOT be removed from the CRL until it appears on one regularly scheduled CRL issued beyond the revoked certificate's validity period." |
| 27 | s06 | SET 이중 서명 이어 붙임 순서 PIMD ∥ OIMD | C:708, P:380, P:392, S:138 | 확인 불가 | SET 규격(Book 2·3) 원문을 구하지 못했다. 스탈링스 교재의 표기 H(H(PI) ∥ H(OI))와는 일치(기억). 책 안 표기는 통일돼 있다 |
| 28 | s06 | 전자서명법 현행: 2021-10-19 일부개정, 2022-10-20 시행 / 전부개정 2020-12-10 시행 | C:1750, S:309 | 맞음 | law.go.kr 현행: [시행 2022. 10. 20.] [법률 제18479호, 2021. 10. 19., 일부개정]. 전부개정은 법률 제17354호(2020-06-09 공포) |
| 29 | s06 | FIPS 186-4 DSA (L, N) 네 조합 | C:496 | 맞음 | FIPS 186-4 4.2절: (1024,160), (2048,224), (2048,256), (3072,256) |
| 30 | s06 | Ed25519 공개키 32바이트, 서명 64바이트 | C:577, C:634 | 맞음 | RFC 8032 5.1.5절·5.1.6절 |
| 31 | s06 | 공개 웹 PKI에서 OCSP 선택화·CRL 중심 회귀 | C:1614 | 맞음(기억) | CA/B Forum 투표 SC-063(2024-03 발효)과 주요 CA의 OCSP 종료 흐름에 부합. 원문은 열지 않았다. 원고는 기관·연도 없이 "변경될 수 있다"로 썼다 |
| 32 | s06 | `-nodes` = "no DES", OpenSSL 3.0부터 `-noenc`가 정식 | C:1008 | 부분 | 뜻과 폐기 예정은 로컬 man openssl-req(3.0.13)로 확인: "-nodes: This option is deprecated since OpenSSL 3.0; use -noenc instead." 어원 "no DES"는 공식 문서에 없다(널리 통하는 설명) → 수정 지시 3(문구 완화) |
| 33 | s07 | RDRAND·RDSEED 출력은 칩 내부 결정적 생성기를 거친 값일 수 있다 | C:1488 | 맞음(기억) | 인텔 DRNG 구현 안내: RDRAND는 AES CTR_DRBG 출력, RDSEED는 조건화된 엔트로피. "일 수 있어"가 둘을 함께 포괄한다. 원문은 열지 않았다 |
| 34 | s07 | 최근 커널의 entropy_avail은 256 같은 고정값 | C:1534 | 맞음 | 이 머신(커널 6.8.0) 실측 `cat /proc/sys/kernel/random/entropy_avail` = 256 |
| 35 | s07 | X9.17: K가 새면 재시드로 회복할 길이 없다 | C:1371, P:659 | 맞음(기억) | Kelsey·Schneier·Wagner·Hall(1998)의 지적과 부합. 원문은 열지 않았다 |
| 36 | s07 | 생성자 사용 기간(OUP)·수신자 사용 기간, 대칭키 암호 주기 = 둘을 합친 전체 | C:367 | 맞음 | SP 800-57 Part 1 Rev.5 5.3.5절: "The (total) cryptoperiod of a symmetric key is the period of time from the beginning of the originator-usage period to the end of the recipient-usage period". 약어 OUP는 표 1에 쓰인다 |
| 37 | s07 | 키 상태 6개(사전 활성화·활성·정지·비활성·침해·파기) | C:366 | 맞음 | SP 800-57 Part 1 Rev.5 7.1~7.6절: Pre-activation, Active, Suspended, Deactivated, Compromised, Destroyed |
| 38 | s07 | X9.17·X9.31 생성기는 현재 NIST 비승인 | P:659, S:286 | 맞음 | SP 800-131A Rev.2 표 5 "RNGs in FIPS 186-2, ANS X9.31 and ANS X9.62-1998 — Disallowed", 부록: "deprecated until December 31, 2015 and disallowed thereafter" |
| 39 | s07 | java.util.Random: 48비트 상태, nextInt()는 상위 32비트, 숨은 16비트 = 65,536가지 | C:1253, P:638 | 맞음(기억) | Java SE API 명세의 `Random.next(int bits)`(48비트 시드, `seed >>> (48 - bits)`). 이 머신에 JDK가 없어 실행 확인은 못 했다 |
| 40 | s07 | OpenSSL enc 출력 머리 `Salted__` 8바이트 + 솔트 8바이트 | C:1020, P:864~878 | 맞음 | 로컬 OpenSSL 3.0.13 실행: 53 61 6c 74 65 64 5f 5f + 8바이트 |
| 41 | s07 | HKDF를 KBKDF의 예로 든 분류 | C:1036 | 부분 | KBKDF는 SP 800-108의 용어이고, HKDF(RFC 5869)는 SP 800-56C Rev.2 5절의 추출 후 확장 방식에 해당한다. "키 기반 KDF(KBKDF; HKDF 등)"는 HKDF를 KBKDF의 하위로 읽힌다 → 수정 지시 4. 문제편·요약본에는 이 표현이 없다 |
| 42 | s07 | TGS = Ticket-Granting Server | C:565, C:1812, S:188 | 맞음 | RFC 4120은 "ticket-granting server (TGS)"(1절)와 "Ticket-Granting Service (TGS)"(3.3절 제목)를 함께 쓴다. 어느 쪽도 틀리지 않다 |
| 43 | s04·s07 | [교차] TLS 1.3 "항상 PFS" 서술 유무 | s04 S:121 | 맞음 | s04·s06·s07에 "항상/모든 … PFS" 문장은 없다. s04 S:121 "TLS 1.3은 RSA 키 전송을 없애고 (EC)DHE로 합의한다"는 RFC 8446과 부합(PSK 단독 모드 예외는 s21 소관) |
| 44 | s08 | 안전성 확보조치 기준 제5조(지체 없이 변경·말소, 내역 최소 3년 보관, 취급자별 계정·공유 금지) | C:1892 | 맞음 | law.go.kr 현행 고시 제2026-9호(2026-07-01 시행) 제5조 제2항·제3항·제4항 원문과 일치. 제4항에는 "정당한 사유가 없는 한" 단서가 있다(원고는 요지 서술이라 그대로 둬도 됨) |
| 45 | s08 | RADIUS 서버 발신 요청(세션 종료·권한 변경)은 확장 규격으로 추가 | C:1538 | 맞음 | RFC 5176(Disconnect-Request, CoA-Request) |
| 46 | s08 | 접근통제 요구사항 8항목("교재에서 흔히 정리하는") | C:755 | 맞음(기억) | 스탈링스 계열 교재의 목록(첫 항목 reliable input)과 부합. 기관명을 뺀 현 문구가 안전 |
| 47 | s08 | BlastRADIUS(2024): MD5 선택 접두 충돌, Reject→Accept 위조, Message-Authenticator 권고 | C:1640 | 맞음 | blastradius.fail: CVE-2024-3596, MD5 chosen-prefix collision, 모든 요청·응답에 Message-Authenticator를 넣고 요구 |
| 48 | s08 | TACACS+ 난독화(무결성·재전송 방지 없음), TLS 1.3 위 TACACS+ 표준화 | C:1641 | 맞음 | RFC 8907 4.5절·10.1절("no meaningful integrity, privacy, or replay protection"), RFC 9887(2025-12, "TACACS+ over TLS 1.3") |
| 49 | s08 | 일부 최신 배포판은 lastlog 대신 lastlog2 | C:1883 | 맞음(기억) | util-linux 2.40 이후의 lastlog2. 이 머신에는 없어 실행 확인은 못 했다 |
| 50 | s08 | 시스코 권한 등급 0~15, 1 = 기본 사용자, 15 = 최고 | C:1633 | 맞음(기억) | Cisco IOS 문서의 privilege level 설명과 부합. 원문은 열지 않았다 |
| 51 | s08 | Diameter AVP 코드 32비트, RADIUS 속성 유형 8비트, 포트 3868 | C:1649, P:574~578 | 맞음 | RFC 6733 4.1절 AVP 머리(AVP Code 32비트)·2.1절(3868), RFC 2865 5절 "The Type field is one octet" |
| 52 | s08 | TACACS+ 인자의 "속성=값" 문자열 형식 | 개념편 7절 | 맞음 | RFC 8907: 인자는 "=" 또는 "*"로 구분한 속성-값 문자열 |
| 53 | s08 | SCTP 다중 스트림·다중 주소 | C:1649, P:576, S:198 | 맞음(기억) | SCTP 규격(RFC 9260)의 멀티스트리밍·멀티호밍. 원문은 열지 않았다 |
| 54 | s08 | 퇴직자 계정: 잠금 → 기록 보존·조사 → 삭제 순서 | C:1887, 그림 8-38 | 맞음(기억) | SP 800-61 Rev.2 3.3절(봉쇄 → 증거 수집 → 제거) 순서와 부합. 원고에는 문서 번호가 없다. 참고로 SP 800-61은 2025년에 Rev.3로 바뀌어 단계 모델이 달라졌으므로 번호를 새로 넣지 않는 편이 낫다 |

대조 대상이 없어 표에서 뺀 것: s03 "SEED는 약어가 아니다"(P5에서 지문 삭제), s06 CRLReason 번호·KCDSA z·"공인전자서명" 도입 시점(원고가 값을 적지 않음), s07 SP 800-38A·SP 800-90A·RFC 5869 절 번호(원고가 절 번호 없이 원리만 씀), CER = EER(s09 소관).

## 수정 지시 목록

1. [부정확] `pilgi/vol2-concepts/s01-infosec-overview-concept.html:247` (그림 1-5 SVG 안 글자)
   - 현재: `MAC 값은 HMAC-SHA-256 결과의 앞 8자리(16진수)만 적은 것`
   - 바꿀 문구: `MAC 값은 설명용이다(16진수 8자리만 표시)`
   - 근거: 키와 입력 형식이 없어 실제 계산값이라는 주장을 재현할 수 없고, 같은 그림 캡션(249행)은 "설명용 값"이라고 적는다. 글자 수가 줄어 SVG 폭 문제는 없다. 실제 값으로 두려면 키와 메시지 바이트를 캡션에 밝히고 재계산해야 한다.

2. [보완] `pilgi/vol2-concepts/s02-crypto-overview-concept.html:2574`
   - 현재: `…112비트 강도는 2030년까지만 허용하고 그 뒤로는 128비트 이상을 쓰도록 권고되어 있다. 단 표의 두 항목은…`
   - 바꿀 문구: `…112비트 강도는 2030년까지만 허용하고 그 뒤로는 128비트 이상을 쓰도록 권고되어 있다(고전 컴퓨터 기준. 공개키 알고리즘은 양자 컴퓨터 대비 전환 일정이 따로 정해졌다. SECTION 04). 단 표의 두 항목은…`
   - 근거: NIST IR 8547 최종판(2026-10-27) 4.1.1절 — SP 800-57이 예고한 112비트 공개키의 2031-01-01 금지를 "2030 이후 자제, 2035 이후 금지"로 대체. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf . s04 C:1170~1171, s07 C:86에는 같은 단서가 이미 있다. 정답 영향 없음.

3. [부정확] `pilgi/vol2-concepts/s06-signature-pki-concept.html:1008`
   - 현재: `(옵션 이름은 no DES[Data Encryption Standard]에서 왔다. 'nodes'가 아니다)`
   - 바꿀 문구: `(옵션 이름은 흔히 no DES[Data Encryption Standard], 곧 "DES로 암호화하지 않는다"로 풀이한다. 'nodes'가 아니다)`
   - 근거: OpenSSL 공식 매뉴얼(openssl-req, 3.0.13)은 `-nodes`의 뜻과 폐기 예정만 적고 어원을 밝히지 않는다. 뒤 문장(-noenc, deprecated)은 매뉴얼과 일치하므로 그대로 둔다.

4. [부정확] `pilgi/vol2-concepts/s07-key-random-concept.html:1036`
   - 현재: `반복 없이 빠른 키 기반 KDF(KBKDF, Key-Based Key Derivation Function; HKDF 등)를 쓴다`
   - 바꿀 문구: `반복 없이 빠른 KDF(추출 후 확장 방식의 HKDF, NIST SP 800-108의 키 기반 KDF[KBKDF, Key-Based Key Derivation Function] 등)를 쓴다`
   - 근거: HKDF는 RFC 5869의 추출 후 확장(extract-then-expand) 방식으로 NIST SP 800-56C Rev.2 5절(two-step KDF)에 대응하고, KBKDF는 SP 800-108 계열을 가리킨다. HKDF는 KBKDF의 하위가 아니다. 같은 문단의 "KDF는 모두 일부러 느리게 만든다는 틀린 선지" 결론은 그대로다. 정답 영향 없음.

선택 보완(틀린 곳은 아님):

- A. IR 8547이 최종판으로 확정됐으므로 다음 표현을 확정형으로 바꿀 수 있다.
  - `s04-asymmetric-concept.html:1171` "…옮기기로 했다. 세부 일정은 개정될 수 있다." → "…옮기기로 했다(NIST IR 8547, 2026년 10월 확정)."
  - `s04-asymmetric-concept.html:2167`, `s04-asymmetric-problems.html:566`, `vol1-summary/s04-asymmetric.html:208`의 "…할 계획이다" → "…하기로 했다"
  - `vol1-summary/s06-signature-pki.html:106` "사용 금지 예정" → "사용 금지"
- B. 조 번호를 밝히고 싶으면 `s01-infosec-overview-concept.html:126`의 "「지능정보화 기본법」" 뒤에 "제2조 제15호"를 넣는다.

## 확인 불가 5건의 근거 시도 기록

- #1 DoA: DuckDuckGo HTML 검색(봇 확인 화면), KISA 사이트. 1차 출처 미발견.
- #13 ARIA 이름, #14 LEA 구조, #20 KISA 안내서: seed.kisa.or.kr 세 페이지 모두 kisa.or.kr/1040209로 302, web.archive.org는 도구가 가져오지 못함, ko.wikipedia ARIA 문서 404.
- #27 SET 이어 붙임 순서: SET 규격 원문 공개 URL을 찾지 못함.

```
상태: 완료
담당 파일: reports/p6-fact-pilgi-a.md (원고는 고치지 않음)
한 일: s01~s08 확인 필요 54건 원문 대조 — 맞음 45(기억 근거 11 포함), 틀림 0, 부분 4, 확인 불가 5. 수정 지시 4건, 선택 보완 2건
검사 결과: 법령 3건(지능정보화 기본법 제2조, 전자서명법, 안전성 확보조치 기준 제5조)은 law.go.kr 현행 본문 대조. NIST 6종·RFC 10종·CCRA 협정문은 본문을 내려받아 대조. 그림 5-27 해시 4개 재계산 일치. 문제 정답·채점 영향 없음
확인 필요: DoA 1차 출처, ARIA 이름 풀이·LEA 구조(KISA 원문), SET 이어 붙임 순서(규격 원문), 기억 근거 11건(표에 표시)
다음 사람에게: IR 8547 최종판(2026-10-27) 확정과 SP 800-131A Rev.3 미확정은 s21·k08 등 키 길이를 쓰는 다른 장에도 같은 기준으로 적용. 내려받은 원문 텍스트는 scratchpad p6-pilgi-a/dl/
```
