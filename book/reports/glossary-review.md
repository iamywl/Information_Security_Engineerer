상태: 완료
담당 파일: book/GLOSSARY.tsv (확정본으로 덮어씀), book/reports/glossary-review.md
한 일: 병합본 1,129행 판정 → 확정 1,049행. 삭제 83, 추가 3(비밀키, 상호 인증[Mutual Authentication], AEAD), 표제어·원어·이칭 수정 약 200행, 약어 표제어 전환 118행, 첫등장장 보정 127행, 원어 `?` 0건.
검사 결과: 전 행 6열, 한글 표제어 중복 0, 원어 빈칸 0, 정렬 첫등장장→한글. 약어 충돌 6종은 의도적으로 남김(아래 3절).
확인 필요: (1) DoA 원어 — KISA ISMS-P 안내서 원문 대조는 하지 못했다(기억에 근거한 판정, 6절). (2) LEA·HIGHT·LSH·HAS-160·RIPEMD 풀이름은 원문 대조 없이 통용 표기를 적었다. (3) 표제어가 원고 표기와 달라진 26건(5절 A·B)은 P2에서 원고를 고쳐야 check_terms가 통과한다.
다음 사람에게: P2 병기 패스는 5절 목록을 그대로 반영하면 된다. check_terms.py는 (a) 하이픈/엔 대시(–)를 같은 문자로 보고 (b) 이칭 칸의 괄호 속 원어를 떼고 비교하며 (c) 약어 충돌 6종을 예외 처리해야 한다. 임시 파일은 scratchpad의 glossary-review/ (ops.py가 판정 전부, apply.py가 적용 스크립트, GLOSSARY.orig.tsv가 병합 원본).

## 완료 지점
- [x] 0. 입력 4종 읽음
- [x] 1. 1,129행 통독·판정
- [x] 2. GLOSSARY.tsv 재작성
- [x] 3. 원고 표기 의심 건 판정
- [x] 4. 보고서 마무리
남은 일: 없음.

## 1. 판정 원칙
1. 표제어는 시험·KISA·TTA 관용을 우선한다. 관용이 갈리면 원고에서 더 많이 쓴 쪽을 택한다(수정량 최소).
2. 띄어쓰기·철자 변이는 이칭에 넣지 않는다. 통일 대상이다(5절 A). 이칭 칸에는 교재마다 실제로 갈리는 번역어와 KISA 보안약점 항목명만 넣었다.
3. 원고가 한글 없이 약어·원어로만 쓰는 용어는 표제어를 그 약어·원어로 두고 한글 번역은 이칭으로 옮겼다(예: 주소 결정 프로토콜 → ARP). 도구가 원고의 실제 문자열 첫 등장에 풀이름 병기를 검사할 수 있게 하기 위해서다.
4. 원어풀이는 원어가 뜻을 설명해 주는 18건만 남겼다. 초안의 "TCP 상태", "ICMP type 11", "IKEv1" 같은 메모는 지웠다.
5. 병합 보고서의 "본문에 없는 73건"은 완전 문자열 일치 기준이라 대부분 틀렸다. 원고에 다른 표기(Rabin, ElGamal, Schnorr, Take-Grant, "다형성", "(k, n) 임계값 방식" 등)로 있었다. 73건 중 실제 삭제는 5건(잘 알려진 포트, 반개방 연결, 배너 그래빙, 수동 배치, 패킷 스니퍼)이고, 나머지는 표제어를 원고 표기에 맞췄다.

## 2. 통일 결정 목록 (채택 ← 이칭)
| 원어 | 채택 | 이칭(허용) | 근거 |
|---|---|---|---|
| Access Control | 접근통제 | 접근 제어 | 시험·KISA 관용, 원고 179회 대 29회 |
| Access Control List | 접근통제 목록 | 접근 제어 목록 | 위와 일관 |
| Access Control Matrix | 접근통제 행렬 | 접근 제어 행렬, 접근 행렬(Access Matrix) | 위와 일관 |
| Non-repudiation | 부인방지 | 부인 봉쇄 | KISA·시험 표기는 붙여 씀 |
| Digital Signature | 전자서명 | 디지털 서명 | 전자서명법, 원고 124회 대 8회 |
| Bell-LaPadula Model | 벨-라파듈라 모델 | BLP 모델 | 수험서 관용, "라파둘라"는 오기로 처리 |
| Buffer Overflow | 버퍼 오버플로 | 버퍼 오버플로우(KISA 항목명) | 외래어 표기법·TTA, 원고 다수 |
| Integer Overflow | 정수 오버플로 | 정수형 오버플로우(KISA 항목명) | 위와 일관 |
| Capability List | 자격 목록 | 권한 목록 | 수험서 관용. "권한 목록"은 authorization list와 혼동. 초안의 "능력 목록"은 삭제 |
| Complete Mediation | 완전한 중재 | 완전한 조정 | Saltzer-Schroeder 원칙의 통용 번역 |
| Completeness | 완전성 | — | 참조 모니터 3요건(격리성·완전성·검증 가능성). Complete Mediation과 분리해 별도 행 |
| Content-dependent Access Control | 내용 의존 접근통제 | 내용 기반 접근통제 | s08 주표기 |
| Key Distribution Center | 키 분배 센터 | 키 배포 센터 | TTA·수험서 관용 |
| Key Distribution Problem | 키 배송 문제 | 키 분배 문제 | 원고 25회. 초안의 "키 배포 문제"는 삭제 |
| Hash Function | 해시함수 | 일방향 해시함수(One-way Hash Function), 해쉬함수(KISA 항목명) | KISA 표기는 붙여 씀, 원고 35회 대 21회 |
| Password Hashing Competition | 패스워드 해싱 경진대회 | 패스워드 해싱 공모 | competition의 뜻 |
| Race Condition | 레이스 컨디션 | 경쟁 조건, 경쟁조건(KISA 항목명) | 원고 12회 대 2회, 시스템 보안 지문 관용 |
| Role | 역할 | 롤(ROLE: DB) | |
| Square-and-Multiply | 제곱-곱 방식 | 제곱-곱셈 알고리즘 | 먼저 나오는 s04 표기 |
| Stateful Inspection | 상태 검사 | 상태 기반 검사, 상태 추적 | 원고 14회 대 1회 |
| Time-Memory Trade-Off | 시간-메모리 트레이드오프 | 시간-메모리 절충 | 원고에는 이 표기만 있다. 표제어는 약어 TMTO로 전환됨 |
| Web of Trust | 신뢰의 웹 | 신뢰망 | PGP 문맥의 수험서 관용 |
| Encapsulation | 캡슐화 | — | 객체지향 행은 삭제(같은 원어) |
| Brute-force Attack | 전수 조사 | 무차별 대입 공격, 전수 공격 | 한 원어 한 행. 암호 장은 전수 조사, 패스워드 장은 무차별 대입 공격을 써도 된다 |
| Product Cipher | 곱 암호 | 합성 암호 | |
| Collision Resistance | 충돌 저항성 | 충돌 내성, 강한 충돌 내성 | |
| Second Preimage Resistance | 제2 역상 저항성 | 약한 충돌 내성, 두 번째 역상 저항성 | |
| Nonce | 논스 | 비표, 일회용 난수 | |
| Avalanche Effect | 쇄도 효과 | 눈사태 효과 | |
| Perfect Forward Secrecy | 전방향 안전성 | 순방향 비밀성(Forward Secrecy), 완전 순방향 비밀성 | KISA 표기. 약어 PFS |
| Public-key Cryptography | 공개키 암호 | 비대칭키 암호(Asymmetric-key Cryptography) | 한 행으로 합침 |
| Multi-Factor Authentication | 다중 요소 인증 | 다중 인증 | TTA 표기, 2요소 인증과 일관 |
| Single Sign-On | 통합 인증 | 단일 인증, 싱글 사인온 | 원고에 "단일 인증"은 없다 |
| Crossover Error Rate | CER | 교차 오류율, 동일 오류율(EER, Equal Error Rate) | 원고는 약어만 쓴다 |
| Data Remanence | 잔류 정보 | 잔여 정보 | |
| Multi-Level Security | 다중 등급 보안 | 다중 수준 보안 | |
| Whitelist / Blacklist | 화이트리스트 / 블랙리스트 | 허용 목록(Allowlist) / 차단 목록(Denylist) | 시험 지문 관용. 원고의 "허용 목록"은 그대로 써도 된다 |
| SQL Injection | SQL 인젝션 | SQL 삽입(KISA 항목명) | |
| OS Command Injection | 명령 삽입 | 운영체제 명령어 삽입(KISA 항목명), OS 명령어 삽입, 명령 인젝션 | |
| Path Traversal | 경로 조작 | 디렉터리 트래버설, 경로 순회, 경로 조작 및 자원 삽입(KISA 항목명) | |
| Format String Attack | 포맷 스트링 공격 | 포맷 스트링 삽입(KISA 항목명) | |
| Circuit-level Gateway | 서킷 게이트웨이 | 회선 레벨 게이트웨이, 회로 수준 게이트웨이 | |
| Authenticated Encryption | 인증 암호 | 인증 암호화 | 원고 11회. AEAD는 별도 행 |
| Pseudorandom Number Generator | 의사난수 생성기 | — | KISA 표기, 원고 27회 대 7회 |
| End-to-End Encryption | 종단 간 암호화 | — | '간'은 의존명사, s18 "종단 간"과 일관 |
| Rainbow Table | 레인보 테이블 | 레인보우 테이블 | 외래어 표기법, 원고 26회 대 8회 |
| Network Separation | 망분리 | — | 법령·KISA 표기. 원어는 Network Segregation에서 Network Separation으로 바꿈 |
| Fail-safe Defaults | 안전한 기본값 | 고장 안전 기본값 | |
| Fail-Secure | 고장 시 안전 | 장애 시 차단, Fail-Closed | "고장 안전(Fail-Safe)" 행은 삭제. 원고가 fail-safe를 영어로만 쓰고 뜻이 문맥에 따라 반대라 한글 표제어를 두지 않는다 |
| Root of Trust | 신뢰의 기반 | 신뢰 루트, 신뢰점 | 원고 표기 |
| Cross-certification | 상호 인증(PKI) | 교차 인증, 상호인증 | Mutual Authentication(상호 인증)과 한글이 같아 행을 나눔 |
| Trapdoor(백도어 뜻) | 백도어 | 트랩도어(Trapdoor) | "트랩도어 일방향 함수"와 혼동을 피하려 단독 행 삭제 |

## 3. 원어·약어 확정
- 충돌 3건: 직무 분리 = Separation of Duties(SoD), 이칭에 Separation of Duty. 변조 방지 = Tamper Resistance. 전방향 안전성 = Perfect Forward Secrecy(PFS), 이칭에 Forward Secrecy.
- `?` 1건: 하드코드된 중요정보 = Hard-coded Credentials(CWE-798 Use of Hard-coded Credentials). 이칭에 옛 항목명 "하드코드된 비밀번호, 하드코드된 암호화 키".
- 약어 충돌(의도적으로 둘 다 약어 칸에 기재): MAC(메시지 인증 코드 / 강제적 접근통제 / MAC 주소), OTP(일회용 패드 / 일회용 패스워드), DLP(이산대수 문제 / 정보 유출 방지), AS(인증 서버 / 자율 시스템), PAP(Password Authentication Protocol / 정책 관리 지점), ESP(IPsec ESP / EFI 시스템 파티션 / 스택 포인터).
- 에이전트가 지어낸 번역어:
  - 오스 → OAuth, 웹오센 → WebAuthn, 세사미 → SESAME, 시스로그 → syslog. 한글 표기 폐기.
  - 커버로스 → 표제어 Kerberos, 이칭 커버로스(원고가 1회 쓴다).
  - 래티스 → 유지, 이칭 격자(원고가 "래티스(lattice, 격자)"로 쓴다).
  - 설비(facility) → 발생원(원고 표기). 심각도(Severity) 유지, 이칭에 priority·level.
  - 함정 수사(Entrapment) → 유지. CISSP 번역 관용이다. 원고가 "함정"으로만 써서 5절 B에 넣었다.
  - 스택 보호 기법 → SSP(Stack Smashing Protector), 자체 도구 활용 공격 → LotL, 측정 신뢰 루트 → CRTM, 실행 방지(NX) → DEP(이칭 데이터 실행 방지, NX 비트). 한글 표기 폐기 또는 이칭으로.
  - 룩어헤드 윈도 → 삭제(원고가 영어로만 1회 쓴다).
  - 쓰기 또는 실행(W^X) → 표제어 W^X, 한글 폐기. XOR은 "또는"이 아니다.
  - 뉴먼-슈로더 → Needham–Schroeder 프로토콜(이칭 니덤-슈로더). "뉴먼"은 오기다.
  - 이칭 "비밀키"(개인키 행) → 삭제하고 "비밀키 = Secret Key, 이칭 대칭키" 행을 새로 둠. 원고 s09의 비밀키 14회는 Kerberos 대칭키다. 개인키(Private Key)와 섞이면 안 된다.
  - 이칭 "능력 목록", "키 배포 문제" → 삭제.
- 그 밖의 원어 수정: LEA(Lightweight Encryption Algorithm), CEK(Contents Encrypting Key: 원고 표기), 암호화 바이러스(Encrypted Virus), TAP(Test Access Point), CC 공격(Cache-Control Attack), 힙 버퍼 오버플로(Heap Buffer Overflow), TGS·TGT(Ticket-Granting Server / Ticket), SHA·MD5·RC4·RC5·IDEA·HAS-160·LSH·RIPEMD-160 풀이름.

## 4. 삭제 83건
삭제한 표제어: 디지털 서명, 암호화(보안 메커니즘), 권한 목록, 접근 제어 목록, 고장 안전, 비대칭키 암호, 키, 일방향 해시 함수, 부인방지, 벨-라파둘라 모델, 비바 무결성 모델, 상태 기반 검사, 접근통제 행렬, 케이퍼빌리티, 키 분배 센터, 패스워드 해싱 공모, 시간-메모리 절충 공격, 신뢰망, 디피-헬먼, 제곱-곱셈 알고리즘, 무차별 대입 공격, 권한, 특권, 로그, 세션, 셸, 임계값, 증명, 출처, 룩어헤드 윈도, 루트 권한, 객체 재사용 방지, 무결성 검사, 트랩도어, 패킷 스니퍼, 식별자, IPv4 헤더, 계층 모델, 플래그, 잘 알려진 포트, netstat, ping, tcpdump, traceroute, nmap, iptables, umask, ServerTokens, ftpusers, named.conf, sendmail, GRANT, REVOKE, HttpOnly, SameSite, X-Content-Type-Options, X-Frame-Options, CLOSE_WAIT, TIME_WAIT, 네트워크 공격, 반개방 연결, 배너 그래빙, 스캐닝, Snort 룰, 수동 배치, 체인, 인증 암호화, 정렬, 요청 메시지, 응답 메시지, 웹 로그, 검사시점과 사용시점, 경쟁조건, 내용 기반 접근통제, 다중 수준 보안, 롤, 버퍼 오버플로우, 캡슐화(객체지향), 포맷 스트링 삽입, 소스, 싱크, 보안 요구항목, 스코프

사유 구분:
- 중복(같은 원어의 다른 번역, 2절에서 이칭으로 흡수): 디지털 서명, 권한 목록, 접근 제어 목록, 비대칭키 암호, 일방향 해시 함수, 부인방지(s25 행), 벨-라파둘라 모델, 비바 무결성 모델, 상태 기반 검사, 접근통제 행렬(s10 행), 키 분배 센터(s09 행), 패스워드 해싱 공모, 시간-메모리 절충 공격, 신뢰망, 디피-헬먼, 제곱-곱셈 알고리즘, 무차별 대입 공격, 인증 암호화, 검사시점과 사용시점, 경쟁조건, 내용 기반 접근통제, 다중 수준 보안, 롤, 버퍼 오버플로우, 캡슐화(객체지향), 포맷 스트링 삽입, 암호화(보안 메커니즘), 트랩도어, 패킷 스니퍼, 객체 재사용 방지, 무결성 검사, Snort 룰.
- 일반어(원어 병기 불필요 또는 다른 용어와 문자열 충돌): 키, 권한, 특권, 로그, 세션, 셸, 임계값, 증명, 출처, 루트 권한, 식별자, IPv4 헤더, 계층 모델, 플래그, 네트워크 공격, 스캐닝, 체인, 정렬, 요청 메시지, 응답 메시지, 웹 로그, 소스, 싱크, 보안 요구항목, 스코프.
- 명령·설정·헤더 이름(한글=원어, 병기할 것이 없음): netstat, ping, tcpdump, traceroute, nmap, iptables, umask, ServerTokens, ftpusers, named.conf, sendmail, GRANT, REVOKE, HttpOnly, SameSite, X-Content-Type-Options, X-Frame-Options, CLOSE_WAIT, TIME_WAIT.
- 본문에 없음: 잘 알려진 포트, 반개방 연결, 배너 그래빙, 수동 배치, 케이퍼빌리티, 룩어헤드 윈도, 고장 안전.

남긴 일반어: 객체·주체·식별·역할·영역(Realm)·범주·지배·추론·집성·스택·힙·커널·세그먼트·패킷·프레임. 접근통제 모델과 PDU 이름으로 시험에 직접 나온다. 다만 문자열이 흔해 check_terms가 오탐할 수 있다.

## 5. 원고에서 고칠 위치 (P2 병기 패스에서 반영)
횟수는 개념편 본문(SVG 제외) 문자열 수다. 문제편은 세지 않았다. 같은 치환을 문제편에도 적용해야 한다.

### A. 반드시 통일 (띄어쓰기·철자·오기)
| 현재 → 바꿀 표기 | 위치(횟수) |
|---|---|
| 부인 방지 → 부인방지 | s01(21) s02(4) s03(4) s04(8) s06(13) s07(2) s08(1) s22(2). X.509 keyUsage의 "nonRepudiation(부인 방지)"와 "부인 방지 서명"도 포함 |
| 해시 함수 → 해시함수 | s01(2) s02(5) s04(1) s06(6) s07(6) s11(1) |
| 접근 제어 → 접근통제 | s01(8) s08(14) s10(1) s12(1) s14(2) s18(1) s20(1) s22(1). "접근 제어 목록·행렬" 포함. 단 s24의 "DB 접근제어"(제품군 이름)와 MAC 주소의 "매체 접근 제어"는 그대로 둔다 |
| 접근 행렬 → 접근통제 행렬 | s10(17). 첫 등장에 "접근통제 행렬(Access Control Matrix, 접근 행렬)" |
| 벨-라파둘라 → 벨-라파듈라 | s08(2) |
| 디지털 서명 → 전자서명 | s01(8), X.800 메커니즘 표 |
| 전수조사 → 전수 조사 | s03(5) s04(3) s24(1) |
| 책임 추적성 → 책임추적성 | s14(1) s15(1) |
| 망 분리 → 망분리 | s01(1) s12(2) |
| 의사 난수 → 의사난수 | s02(2) s05(5) |
| 종단간 → 종단 간 | s02(9) |
| 레인보우 테이블 → 레인보 테이블 | s07(4) s14(2) s24(2) |
| 오버플로우 → 오버플로 | s24(5) 중 KISA 항목명 인용이 아닌 곳. 항목명 표에서는 "정수형 오버플로우"를 그대로 두고 첫 등장에 "정수 오버플로"와 같은 것임을 밝힌다 |
| 키 배포 센터 → 키 분배 센터 | s03(1) s04(3) s07(1). s02는 이미 "키 분배 센터" |

### B. 주표기가 바뀐 것 (장 첫 등장에 "주표기(원어, 이칭)"로 병기하고 본문도 치환)
| 현재 → 주표기 | 위치(횟수) |
|---|---|
| 권한 목록 → 자격 목록 | s08(17) |
| 완전한 조정 → 완전한 중재 | s12(11). 참조 모니터 3요건의 "완전성(Completeness)"은 그대로 |
| 전수 공격 → 전수 조사 | s07(6) |
| 합성 암호 → 곱 암호 | s03(2) |
| 충돌 내성 → 충돌 저항성 | s05(8). "약한/강한 충돌 내성"은 이칭 소개 문장으로만 남긴다 |
| 눈사태 효과 → 쇄도 효과 | s05(3) |
| 비표 → 논스 | s05(5). s11의 "일회용 난수"(2)는 첫 등장에 "논스(Nonce)" 병기 |
| 잔여 정보 → 잔류 정보 | s12(2) |
| 순방향 비밀성 → 전방향 안전성 | s07(2) |
| 신뢰망 → 신뢰의 웹 | s06(2) |
| 상태 기반 검사 → 상태 검사 | s08(1) |
| 다중 인증 → 다중 요소 인증 | s01(3) s08(2) s11(15) s13(1) s14(1) s15(1) s23(1) s24(1). 분량이 많으면 각 장 첫 등장만 "다중 요소 인증(MFA, 다중 인증)"으로 고쳐도 된다 |
| 경쟁 조건 → 레이스 컨디션 | s15(1) s16(1). s24의 "경쟁조건"은 KISA 항목명이라 그대로 |
| 함정(entrapment) → 함정 수사(entrapment) | s11(1) |
| 기관(AS) → 자율 시스템(AS, Autonomous System) | s18 첫 등장 |
| 상호 인증(cross-certification) | s06 첫 등장에 "교차 인증"을 이칭으로 병기해 Mutual Authentication(s09·s11·s21)과 구별 |

### C. 그대로 두는 병행 표기 (첫 등장에 원어만 병기)
허용 목록/화이트리스트, 차단 목록/블랙리스트, SQL 삽입(s24, KISA 항목명), 운영체제 명령어 삽입(s24), 크로스사이트 스크립트·요청 위조(s24), 해쉬(s24 항목명 2회), 무차별 대입(패스워드 문맥), 통합 인증(SSO).

### D. 풀이름 병기가 빠진 약어 (표제어를 약어로 전환한 118건)
아래 약어는 원고에 한글 번역 없이 나온다. 각 장 첫 등장에 "약어(풀이름)"이 붙었는지 P2에서 확인한다.
고급 암호 표준 → AES, 데이터 암호 표준 → DES, 분산 서비스 거부 공격 → DDoS, 서비스 거부 공격 → DoS, 타원곡선 전자서명 알고리즘 → ECDSA, 3중 DES → 3DES, 갈루아/카운터 모드 → GCM, 국내 암호모듈 검증제도 → KCMVP, 스테이션 간 프로토콜 → STS, 암호 피드백 모드 → CFB, 전자 부호표 모드 → ECB, 출력 피드백 모드 → OFB, 카운터 모드 → CTR, 라운드 키 더하기 → AddRoundKey, 바이트 치환 → SubBytes, 암호 블록 연쇄 모드 → CBC, 열 혼합 → MixColumns, 치환-전치 네트워크 → SPN, 행 이동 → ShiftRows, 경로 구성 위임 → DPD, 암호학적 안전 의사난수 생성기 → CSPRNG, HMAC 기반 일회용 패스워드 → HOTP, JSON 웹 토큰 → JWT, 권한 속성 인증서 → PAC, 등록 실패율 → FTE, 램포트 일회용 패스워드 → S/KEY, 보안 어설션 마크업 언어 → SAML, 본인 거부율 → FRR, 시간 기반 일회용 패스워드 → TOTP, 시간-메모리 트레이드오프 → TMTO, 장착형 인증 모듈 → PAM, 지점 간 프로토콜 → PPP, 챌린지 핸드셰이크 인증 프로토콜 → CHAP, 타인 수락률 → FAR, 티켓 발급 티켓 → TGT, 패스워드 인증 프로토콜 → PAP, 역할 공학 → 역할 설계, 역할 폭발 → 역할 폭증, 확장 가능 접근통제 마크업 언어 → XACML, 메모리 관리 장치 → MMU, 변환 색인 버퍼 → TLB, 비트로커 → BitLocker, 선입선출 스케줄링 → FCFS, 신뢰 컴퓨팅 그룹 → TCG, 신뢰 플랫폼 모듈 → TPM, 주소 공간 배치 난수화 → ASLR, 최고 응답률 우선 → HRN, 최단 작업 우선 → SJF, 플랫폼 구성 레지스터 → PCR, 마스터 부트 레코드 → MBR, 명령·제어 서버 → C&C, 보안 식별자 → SID, 엔드포인트 탐지 및 대응 → EDR, 원격 접근 트로이 목마 → RAT, 원래 진입점 → OEP, 이식 가능 실행 파일 → PE, 로컬 보안 인증 → LSA, 보안 계정 관리자 → SAM, 상대 식별자 → RID, 시스템 ACL → SACL, 암호화 파일 시스템 → EFS, 임의적 ACL → DACL, 파일 암호화 키 → FEK, 해시 전달 공격 → Pass the Hash, 실제 UID → RUID, 유효 UID → EUID, 구조적 예외 처리 → SEH, 명령 포인터 → EIP, 반환 지향 프로그래밍 → ROP, 베이스 포인터 → EBP, 3-way 핸드셰이크 → 3-way handshake, 가변 길이 서브넷 마스크 → VLSM, 가산 증가 승법 감소 → AIMD, 네트워크 주소 변환 → NAT, 단편화 금지 → DF, 동적 호스트 구성 프로토콜 → DHCP, 사용자 데이터그램 프로토콜 → UDP, 상태 비저장 주소 자동 설정 → SLAAC, 생존 시간 → TTL, 순환 중복 검사 → CRC, 슬로 스타트 → 느린 시작, 시작 프레임 구분자 → SFD, 역방향 주소 결정 프로토콜 → RARP, 윈도우 스케일 → Window Scale, 이웃 탐색 프로토콜 → NDP, 인터넷 제어 메시지 프로토콜 → ICMP, 전송 제어 프로토콜 → TCP, 주소 결정 프로토콜 → ARP, 최대 세그먼트 크기 → MSS, 최대 전송 단위 → MTU, 추가 단편 있음 → MF, 포트 주소 변환 → PAT, 프레임 검사 시퀀스 → FCS, 프로토콜 데이터 단위 → PDU, 네트워크 기반 IDS → NIDS, 네트워크 접근통제 → NAC, 보안 정보 및 이벤트 관리 → SIEM, 통합 보안 관리 → ESM, 통합 위협 관리 → UTM, 호스트 기반 IDS → HIDS, 보안 매개변수 색인 → SPI, 보안 연관 데이터베이스 → SAD, 쌍별 마스터 키 → PMK, 액세스 포인트 → AP, 인증 헤더 → AH, 인터넷 키 교환 → IKE, 캡슐화 보안 페이로드 → ESP, 확장 인증 프로토콜 → EAP, 도메인 네임 시스템 → DNS, 도메인키 식별 메일 → DKIM, 메일 배달 에이전트 → MDA, 메일 사용자 에이전트 → MUA, 메일 전송 에이전트 → MTA, 발신자 정책 프레임워크 → SPF, 실시간 블랙홀 목록 → RBL, 웹 애플리케이션 서버 → WAS, 콘텐츠 보안 정책 → CSP, 호스트 카드 에뮬레이션 → HCE

## 6. 원고 원어 표기 의심 건 판정
- [부정확] s09 Kerberos 구성 요소 표 "TGS(Ticket Granting Server)" — 틀리지 않지만 하이픈이 빠졌고 Service 표기와의 관계 설명이 없다 — "TGS(Ticket-Granting Server, 티켓 발급 서버)"로 쓰고 TGT도 "Ticket-Granting Ticket"으로 맞춘다. "Ticket-Granting Service로도 쓴다"를 한 번 덧붙인다 — RFC 4120 §1.1이 "ticket-granting server (TGS)"로 처음 정의하고 §1.7 용어집이 "ticket-granting server (or service)", §3.3 제목이 "The Ticket-Granting Service (TGS) Exchange"다(WebFetch로 확인).
- [보완] s09 오류율 표 "CER / EER(Crossover / Equal Error Rate)" — 동치 표기 자체는 맞다(둘 다 FRR=FAR인 점의 오류율). 한글 이름과 완전한 풀이름이 없다 — "CER(Crossover Error Rate, 교차 오류율). EER(Equal Error Rate, 동일 오류율)이라고도 한다"로 푼다 — 생체 인식 문헌의 통용 정의. 시험은 CER과 EER을 같은 것으로 묻는다.
- [보완] s04 "표준 RSA 암호화 방식(RSAES-OAEP)" — 오류 아님. 괄호 안은 원어 병기가 아니라 PKCS #1의 스킴 이름이다 — "RSAES-OAEP(RSA Encryption Scheme – OAEP)"로 풀거나 "PKCS #1 v2 이후 RSAES-OAEP라는 이름으로 표준화되었다"로 문장을 바꾼다. 병기 검사에서는 예외로 둔다 — RFC 8017(PKCS #1 v2.2) §7.1의 스킴 이름.
- [부정확] s06 openssl 옵션 표 "-nodes … 저장한다(no DES)" — 원어 병기처럼 보이지만 옵션 이름의 유래다. 그대로 두면 "DES를 쓰지 않는다"로 읽힌다 — "(옵션 이름은 no DES에서 왔다. 'nodes'가 아니다)"로 바꾼다. OpenSSL 3.0부터 -noenc가 정식이고 -nodes는 폐기 예정임을 덧붙이면 더 정확하다 — openssl-req(1) 매뉴얼.
- [부정확] s01 "위험 수용 수준(DoA, Degree of Assurance)" — 원어와 한글이 서로 번역 관계가 아니다(Degree of Assurance는 "보증 수준"). 국내 ISMS 실무에서 DoA를 "수용 가능한 위험 수준"의 약어로 쓰는 관용은 있다 — "수용 가능한 위험 수준(DoA, Degree of Assurance)은 … 국내 ISMS 실무 용어이며 ISO/IEC 27005는 위험 수용 기준(risk acceptance criteria)이라 한다"로 고친다. GLOSSARY는 표제어 "위험 수용 수준", 이칭 "수용 가능한 위험 수준"으로 두었다 — KISA ISMS-P 인증기준 안내서의 "수용 가능한 목표 위험수준(DoA)" 표기(원문 대조 못 함, 확인 필요).

검수 중 함께 본 것:
- [부정확] s17 syslog "발생원(facility)과 심각도(priority)" — syslog.conf 문법에서는 facility.priority가 맞지만, RFC 5424에서 Priority(PRI)는 facility×8+severity 값이고 등급 이름은 Severity다. 같은 장 그림 17-13이 PRI 계산을 다루므로 한 단어가 두 뜻으로 읽힌다 — "심각도(severity. syslog.conf에서는 priority 또는 level이라 부른다)"로 고친다 — RFC 5424 §6.2.1.
- [부정확] s10 "역할 설계(role engineering)", "역할 폭증/역할 수가 폭발(role explosion)" — 같은 장 안에서 role explosion의 번역이 "폭발"과 "폭증" 둘이다 — "역할 폭증"으로 통일(GLOSSARY 표제어) — 장 안 일관성.
- [보완] s07·s09 "Needham–Schroeder", s07 "Denning–Sacco", s05 "Merkle–Damgård" — 엔 대시(–)로 썼고 Bell-LaPadula·Take-Grant·Diffie-Hellman은 하이픈이다 — 한쪽으로 통일하거나 check_terms에서 두 문자를 같게 본다. GLOSSARY 한글 칸은 원고대로 엔 대시, 원어 칸은 하이픈으로 적었다 — 표기 일관성.
- [보완] s16 "DEP/NX: 데이터 영역 실행 금지(W^X)" — DEP·NX·W^X의 풀이름이 없다 — 첫 등장에 "DEP(Data Execution Prevention)", "NX(No-eXecute) 비트", "W^X(Write XOR Execute: 쓰기와 실행을 동시에 허용하지 않는다)" 병기 — 규칙 1.

## 의견 (확신 없음)
- "화이트리스트/블랙리스트"를 표제어로 둔 것은 시험 지문 관용 때문이다. 원고는 "허용 목록"을 35회로 더 많이 쓴다. 저자가 "허용 목록/차단 목록"을 주표기로 원하면 두 행의 한글과 이칭만 맞바꾸면 된다.
- "레이스 컨디션"과 "다중 요소 인증"도 같은 성격의 선택이다. 뒤집어도 사실 오류는 생기지 않는다.
- "가장(Masquerade)"은 부사 "가장"과 문자열이 같아 도구 오탐이 난다. 표제어를 "신분 위장"으로 바꾸는 편이 낫지만 X.800 번역 관용이 "가장"이라 그대로 두고 이칭에 넣었다.
- s03의 "전치(permutation)"와 s02의 "전치(transposition)"는 원고가 이미 "이 책은 둘 다 전치로 쓴다"고 밝혀 두었으므로 한 행(전치 = Transposition, 이칭 순열·Permutation)으로 두었다.

## 첫등장장 보정 127건
s09~s25 초안이 자기 범위 안에서만 계산한 것을 앞 장 기준으로 옮겼다(한글 표제어 문자열이 앞 장에 실제로 나오는 경우만). 약어 오일치로 앞당겨졌던 10건은 뒤로 돌렸다(강제적 접근통제 s01→s08, 정보 유출 방지 s04→s08, 인증서 서명 요청 s03→s06, 일회용 패드 s01→s02 등). 객체·주체·영역·세그먼트·프레임·트랩 같은 일반 문자열은 건드리지 않았다.
전체 목록: 강제적 접근통제 s01→s08, 고장 시 안전 s01→s08, 선택 평문 공격 s01→s02, 일회용 패드 s01→s02, 차분 전력 분석 s01→s02, 인증서 서명 요청 s03→s06, 정보 유출 방지 s04→s08, 임의적 접근통제 s07→s08, 계정 잠금 s09→s08, 비용 인자 s09→s05, 사용자 인증 s09→s05, 사회공학 s09→s01, 생체 인증 s09→s08, 스마트카드 s09→s02, TMTO s09→s05, 인증 서버 s09→s07, 인증자 s09→s07, 일회용 패스워드 s09→s05, 피싱 s09→s01, 만리장성 모델 s10→s08, 분류 등급 s10→s08, 허가 등급 s10→s08, XACML s10→s08, 권한 상승 s11→s08, 논리 폭탄 s11→s01, 백도어 s11→s01, 쓰레기통 뒤지기 s11→s01, 악성코드 s11→s01, 어깨너머 훔쳐보기 s11→s01, TPM s12→s02, 랜섬웨어 s13→s01, 무결성 점검 도구 s13→s01, 코드 서명 s13→s05, NTFS s14→s08, 그룹 정책 s14→s11, DEP s16→s12, 4-way 핸드셰이크 s18→s21, ARP 캐시 s18→s11, TTL s18→s13, CRC s18→s05, ARP s18→s11, 체크섬 s18→s05, 패킷 s18→s01, ARP 스푸핑 s19→s11, DNS 스푸핑 s19→s11, ICMP 리다이렉트 s19→s18, IP 스푸핑 s19→s01, OS 핑거프린팅 s19→s18, SYN 쿠키 s19→s18, ping 스윕 s19→s18, 백로그 큐 s19→s18, 세션 하이재킹 s19→s11, 증폭 공격 s19→s18, 포트 스캔 s19→s17, Snort s20→s11, 미탐 s20→s11, SIEM s20→s14, 상태 테이블 s20→s18, 시그니처 s20→s11, 오탐 s20→s11, 포트 미러링 s20→s11, 허니넷 s20→s11, CCMP s21→s05, IPsec s21→s03, SSL s21→s03, SSL VPN s21→s19, TKIP s21→s03, WEP s21→s03, WPA s21→s03, WPA2 s21→s05, 암호 스위트 s21→s05, AH s21→s18, IKE s21→s04, 재전송 방지 s21→s07, EAP s21→s09, Apache s22→s17, BIND s22→s19, DMARC s22→s11, DNS 캐시 포이즈닝 s22→s19, DNSSEC s22→s11, FTPS s22→s18, IIS s22→s17, IMAP s22→s18, MIME s22→s04, PEM s22→s06, PGP s22→s03, POP3 s22→s18, S/MIME s22→s04, SFTP s22→s11, SMTP s22→s18, TFTP s22→s18, vsftpd s22→s15, DKIM s22→s11, SPF s22→s11, 스팸 s22→s11, 영역 전송 s22→s18, 익명 FTP s22→s15, 재귀 질의 s22→s19, OWASP s23→s20, OWASP Top 10 s23→s20, SSL 스트리핑 s23→s21, Secure 속성 s23→s13, URL 인코딩 s23→s17, 교차 사이트 추적 s23→s22, 무상태 s23→s13, 사이트 간 요청 위조 s23→s13, 세션 고정 s23→s13, 웹셸 s23→s17, 인증 우회 s23→s13, 출력 인코딩 s23→s13, DB 암호화 s24→s07, 동적 분석 s24→s13, 보안약점 s24→s23, 시큐어 코딩 s24→s07, 정적 분석 s24→s13, SET s25→s06, 공모 공격 s25→s02, 블록체인 s25→s05, 전자봉투 s25→s06, 전자투표 s25→s06, 전자화폐 s25→s06, 주문 정보 s25→s06, 지불 게이트웨이 s25→s06, 지불 정보 s25→s06, 클리어링하우스 s25→s02, 패키저 s25→s02, 해시 체인 s25→s09
