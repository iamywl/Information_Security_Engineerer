상태: 완료

담당 파일: book/vol2-concepts/s07-key-random-concept.html, book/vol2-concepts/s07-key-random-problems.html, book/vol1-summary/s07-key-random.html

한 일(작업 B, P2 패스)
- 원어 병기 추가: 개념편 약 68건, 문제편 약 33건(해설 첫 등장 위주, 도입부 8건), 요약본 약 28건. 합계 약 130건.
  - 개념편 예: PBE·PRNG(리드), 전수 조사(Brute-force Attack), 공개키 암호, 충돌 저항성, 평문·암호문, 세션키·CEK·TLS, MAC, 공개키·개인키 표 셀, 3DES·AES-128·SHA-224 표 셀, KDC, 키 분배 문제, SSO·AS·TGS, 중간자 공격, 이산대수 문제, 인증된 DH·STS·DHE, 하이브리드 암호 시스템, PKI, 키 위탁·복구·비밀 분산, 임계값 방식, 사전 공격, 레인보 테이블, HMAC·PKCS·CBC·IV, CFB·OFB·CTR·GCM, 패딩·OAEP, 선형 합동법, CSPRNG, 키스트림, 역상 저항성, 블록 암호, 운용 모드, 기밀성, PGP, SSL 등.
  - 문제편: 문제 문장·선지에는 넣지 않고 해설의 첫 등장에 붙였다. 도입부(lead·tip)에는 키 공간, 키 관리 수명 주기, 키 위탁, 비밀 분산, PBE, PRNG, 무작위성 등을 붙였다.
- 번역어 변경(glossary-review 5절 A·B, s07 해당분)
  - 개념편: 전수 공격 → 전수 조사 8곳(SVG 글자 포함, 첫 등장은 "전수 조사(Brute-force Attack, 전수 공격)"), 키 배포 센터 → 키 분배 센터 1곳(KDC 소제목), 레인보우 → 레인보 3곳+첫 등장 1곳(4곳, "레인보 테이블(Rainbow Table)"), 부인 방지 → 부인방지 2곳(첫 등장 "부인방지(Non-repudiation)"), 해시 함수 → 해시함수 7곳(첫 등장 "해시함수(Hash Function)"), 순방향 비밀성 → 전방향 안전성 2곳("전방향 안전성(PFS, Perfect Forward Secrecy, 완전 순방향 비밀성)").
  - 문제편: 전수조사 → 전수 조사 7곳. 요약본: 전수조사 → 전수 조사 2곳. 문제편 해시 함수 → 해시함수 11곳, 요약본 1곳(SVG 글자 포함). 문제편의 "완전 순방향 비밀성으로 옮기기도 한다"는 이칭 소개 문장이라 그대로 둠.
  - KEK 풀이름 "Key Encrypting Key" → GLOSSARY대로 "Key Encryption Key"로 바꿈(개념편 표 1곳, 문제편은 해설 첫 등장에 새로 병기).
- 6절 판정: s07 해당분은 엔 대시 표기(Needham–Schroeder, Denning–Sacco) 통일뿐이며 원고 쪽 처리 지시가 없어 그대로 두었다.

검사 결과
- 태그 짝 검사(html.parser, python3 -I): 3개 파일 모두 미닫힘 0, 오류 0.
- 정규식 `\([A-Za-z][^()<]*\)\(` : 3개 파일 0건. 괄호 안 괄호도 추가분에서 모두 풀었다(STS, 레인보 테이블, 트리플 DES, CEK·KEK 중복 병기 정리). 남은 괄호 안 괄호는 수식(PRF(P, …), X(n+1) 등)뿐이다.
- GLOSSARY 대조 스캔(scan 스크립트)에서 남은 미병기 후보는 일반어(인가, 위험, 역할, 노출, 영역, 감사, 대책, 커널 등)와 머리글·리드 문장 안의 괄호 나열(아래)뿐이다.

확인 필요
- 개념편 리드 문장 "(KDC, Needham–Schroeder, Diffie-Hellman, 공개키)"는 괄호 안 나열이라 원어를 넣지 않았다. KDC·Diffie-Hellman 키 교환의 원어는 3절 표 셀(첫 본문 등장)에 붙였다. check_terms가 리드를 본문으로 세면 KDC·공개키가 걸린다.
- 문제편 도입부의 "키 분배(KDC·Needham–Schroeder·Diffie-Hellman)" 역시 같은 이유로 KDC 원어 없음. 해설 첫 등장(KDC(Key Distribution Center))에 붙였다. 문제편 인증기관·Diffie-Hellman 키 교환·공개키 암호/개인키·IV는 문제 문장·선지에만 있거나 해설에서 단독 등장이 없어 해설 병기를 못 했다(일부는 개인키(Private Key)·공개키 암호 병기 누락).
- 개념편은 "nonce"(소문자 영문)를 쓰고 문제편은 "논스"를 쓴다. GLOSSARY 표제어는 "논스(Nonce)"다. 개념편의 17곳을 "논스"로 통일할지 결정이 필요하다. 이번엔 개념편 표기를 그대로 두었다.
- 개념편 SHA-224 표 셀에 "SHA-224(SHA-2, Secure Hash Algorithm 2)"를 병기했다. SHA-224가 SHA-2 계열인 것은 사실이나 GLOSSARY 표제어 SHA-2를 연결하려는 병기다. MD5·SHA-512·ECDHE는 괄호 안 나열이라 원어를 넣지 않았다.
- "Needham–Schroeder"·"Denning–Sacco"는 고유명이라 원어를 따로 병기하지 않았다(엔 대시 vs 하이픈 문제는 check_terms 쪽 처리).

GLOSSARY 추가 후보
- HSM(Hardware Security Module), KMS(Key Management System), PRF(Pseudorandom Function), 스트레칭(Stretching, 키 늘이기), 시드(Seed), 메르센 트위스터(Mersenne Twister), Dual_EC_DRBG, ECDHE(Elliptic Curve Ephemeral DH), PBKDF2(이미 원문에 풀이름 있음), ANSI X9.17.

다음 사람에게
- 논스 표기 결정(위 확인 필요)만 남았다.
- 작업용 스크립트는 scratchpad의 s07 폴더에 있다(적용 도구 apply.py, 스캔 scan2.py).
