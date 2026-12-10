상태: 완료
담당 파일: book/GLOSSARY.tsv (직접 수정), book/reports/p6-glossary.md
한 일: P5 GLOSSARY 후보·결정 항목(PROGRESS.md 15줄 + student-fix 보고서 53개의 "GLOSSARY 추가 후보" 절)을 모아 중복을 없애고 판정했다. 신규 216행 추가, 기존 11행 수정(1953줄 → 2169줄, 6열·머리글 그대로). 동음이의 약어 7건 결정. 등재하지 않은 후보 10건, 이미 등재돼 있던 후보 16건.
검사 결과: 같은 시점의 원고에 옛 GLOSSARY와 새 GLOSSARY로 check_terms를 각각 돌려 비교했다. 합계 누락 83 → 282, 옛 표기 114 → 143, 보류 180 → 198, 비괄호 75 → 83. 늘어난 것은 모두 새 행이 원고에서 원어 병기 없는 첫 등장을 잡아낸 것이고 7절에 file:line으로 적었다. 사라진 오탐 7건(비가시성 2, 지시자 1, ACS 1, SPN 1, k15 PAC 보류 2). 열 수 6 아닌 줄 0, 표제어 중복 0.
확인 필요: (1) s31 문제편 550·552줄의 "전자서명법은 이를 전자서명검증정보라고 부른다"는 현행법과 다르다(8절, law.go.kr 확인). (2) 개인정보 보호법이 법률 제21445호(2026-03-10 일부개정, 2026-09-11 시행)로 바뀌어 있다. 이번 작업에서는 제22조의2·제28조의3·제35조의3·제39조의2·제51조·제74조의 조 번호와 제목만 확인했다. 내용 전수 대조는 s30·k21 법규 검수 몫이다.
다음 사람에게: 7절 목록대로 원고에 병기를 넣으면 check_terms 누락이 원래 수준으로 돌아간다. 줄 번호는 2026-12-09 작업 시점 기준이고, 작업 중 다른 에이전트가 원고를 고치고 있었으므로 몇 줄 어긋날 수 있다(용어로 찾을 것). 6절의 표기 통일(환원 함수, master secret 등)은 원고 수정이 필요하다.

검수 기준일: 2026-12-09. 원고와 PROGRESS.md는 고치지 않았다.

## 1. 수집 범위와 판정 원칙

- 수집: PROGRESS.md의 `[P5 GLOSSARY 후보]` 13줄·`[P5 GLOSSARY 결정]` 2줄, `reports/*-student-fix*.md` 53개의 "GLOSSARY 추가 후보" 절 전부.
- 주표기: 정보보안기사 출제·KISA·TTA 관용 우선. 원고에서 약어로 주로 쓰는 것은 약어를 표제어로 하고 한글 풀이름을 이칭 칸에 둔다(check_terms는 영문 8자 이하 표제어의 한글 이칭을 옛 표기로 세지 않는다).
- 첫등장장: 원고를 grep해 s01~s31, k01~k21 순으로 처음 나오는 장. 후보를 낸 장과 다른 경우가 많다(예: SRM은 k01 후보지만 s14에서 65회, VMK는 k05 후보지만 s12).
- 일반어와 겹치는 표제어는 한정 괄호를 붙여 누락 대신 보류로 잡히게 했다. 한정 괄호로도 오탐이 많은 것은 등재하지 않았다(5절).
- 법령 용어는 기존 행 관례대로 원어 칸에 근거 조문을 적었다(한글 원어는 도구가 검사하지 않는다).

## 2. 동음이의 결정

check_terms의 처리 방식: 약어 칸이 겹치거나, 한정 괄호를 뗀 표면형이 같은 행들은 "보류" 묶음이 된다. 같은 표면형 묶음 가운데 한 행이라도 그 파일에서 병기가 확인되면 묶음 전체를 통과시킨다. 그래서 약어가 본문에 맨몸으로 나오는 뜻마다 `약어(한정어)` 행을 따로 두었다.

| 약어·표기 | 행 | 원어 | 첫등장장 | 처리 |
|---|---|---|---|---|
| PAC | `PAC` (기존) | Privilege Attribute Certificate | s09 | 풀이에 구분 문구 추가 |
| PAC | `PAC(EAP-FAST)` (기존) | Protected Access Credential | s21 | 그대로 |
| PAC | `PAC(프록시)` (신규) | Proxy Auto-Config | k15 | 이칭 프록시 자동 설정. k15의 "PAC 파일, Proxy Auto-Config" 병기가 통과하고 k15의 PAC 보류 2건이 사라짐 |
| PAC | `PAC(ARM)` (신규), `포인터 인증` (기존, 풀이 수정) | Pointer Authentication Code / Pointer Authentication | s16 | PAC은 기능 이름이 아니라 서명 값(Code)의 약어다. s16 개념편 1314줄이 "PAC라는 서명 값"으로만 써서 보류로 남는다(7절) |
| SPN | `SPN` (기존) | Substitution-Permutation Network | s03 | 풀이에 구분 문구 추가 |
| SPN | `SPN(커버로스)` (신규) | Service Principal Name | s09 | 이칭 서비스 주체 이름. s14의 SPN 누락 오탐이 사라짐. 한글 "서비스 주체 이름"은 이칭이라 도구가 검사하지 않으므로 s09 병기 누락은 7절에 손으로 적었다 |
| ACS | `ACS` (기존) | Access Control Server | s25 | 풀이에 구분 문구 추가 |
| ACS | `ACS(SAML)` (신규) | Assertion Consumer Service | s09 | s09 개념편 그림 9-42 캡션의 병기가 통과, 누락 오탐 사라짐 |
| TLS | `TLS` / `TLS(스레드)` (둘 다 기존) | Transport Layer Security / Thread Local Storage | s21 / s16 | 이미 해결돼 있어 손대지 않았다. k03의 "스레드 로컬 저장소(Thread-Local Storage)"는 약어를 쓰지 않으므로 충돌이 없다(붙임표 차이는 도구가 무시). 따로 행을 만들지 않는다 |
| 비가시성 | `비가시성` (기존) | Imperceptibility | s02 | 워터마크 요구 조건. 풀이 추가 |
| 비가시성 | `비가시성(디지털 증거)` (신규) | (없음) | s28 | 디지털 증거의 특성에는 정해진 원어가 없어 원어 칸을 비웠다. s28 요약·문제편의 누락 2건이 보류 2건으로 바뀐다. 보류는 고칠 것이 없다(원어를 지어 붙이지 말 것) |
| 공동 책임 모델 | 기존 행 그대로 | Shared Responsibility Model | s26 | 앞 단계 결정 유지(이칭 책임 공유 모델, 공유 책임 모델). k15 개념편 403줄·문제편 85줄에 이칭이 괄호 밖에 한 번씩 남아 있다(이칭 소개 문장이면 그대로 둬도 된다) |
| PAD | `PAD` (신규) / `PAD(X.25)` (신규) | Peer Authorization Database / Packet Assembler/Disassembler | s21 / k09 | 후보에는 없었지만 k09가 다른 뜻으로 써서 나눴다 |
| DSN | `DSN` (신규) / `DSN(메일)` (신규) | Data Source Name / Delivery Status Notification | k11 / k13 | k13은 코드 블록의 `250-DSN`뿐이지만 반송 메일(NDR) 행과 이어지므로 남겼다 |
| DS | `DS(DNSSEC)` (신규) / `디렉터리 서버(3D Secure)` (기존) | Delegation Signer / Directory Server | s22 / s25 | 두 글자라 기본 검사에서는 빠진다 |
| 회피 공격 | `회피 공격` (신규, 한 행) | Evasion Attack | s20 | IDS 우회(s20·k16)와 적대적 기계학습(s25) 두 뜻의 원어가 같아 행을 나누지 않고 풀이에 둘 다 적었다 |
| 흐름 통제 / 흐름 제어 | `흐름 통제` (신규) / `흐름 제어` (기존) | 둘 다 Flow Control | s10 / s18 | 표면형이 달라 충돌 없음. 풀이에 구분 |
| PG | `PG(전자지급결제대행)` (신규) / `지불 게이트웨이` (기존) | 둘 다 Payment Gateway | s25 / s06 | s26 후보는 지불 게이트웨이 행에 이칭·약어를 더하자는 것이었으나, 국내 결제대행사와 SET의 지불 게이트웨이는 역할 범위가 달라(s25 개념편 185줄이 그렇게 설명) 행을 나눴다 |
| SOA | `SOA` (신규) / `적용성 보고서`(약어 SoA, 기존) | Start of Authority / Statement of Applicability | s22 / s26 | 도구가 약어를 대소문자 구분 없이 견주어 보류 묶음이 된다. 병기 없는 SOA 첫 등장 5곳이 보류로 나온다(7절) |

## 3. 기존 행 수정 (11행)

| 표제어 | 바꾼 칸 | 내용 |
|---|---|---|
| 비가시성 | 원어풀이 | 워터마크 요구 조건임과 별도 행 안내 |
| SPN | 원어풀이 | 블록 암호 구조 설명과 별도 행 안내 |
| PAC | 원어풀이 | 권한 정보 구조 설명과 별도 행 안내 |
| ACS | 원어풀이 | 3-D Secure 발급사 서버 설명과 별도 행 안내 |
| 포인터 인증 | 원어풀이 | PAC = Pointer Authentication Code 명시 |
| AAD | 이칭 | "연관 데이터" 추가(s03 후보. 약어 표제어의 한글 이칭이라 옛 표기로 세지 않는다) |
| 축소 함수 | 이칭, 첫등장장 | 이칭 "환원 함수" 추가, s11 → s05(s05가 먼저 쓴다) |
| EUID | 이칭, 첫등장장 | "유효 사용자 ID" 추가, s15 → s12 |
| RUID | 이칭, 첫등장장 | "실제 사용자 ID" 추가, s15 → s12 |
| RSN | 원어풀이 | RSN IE 설명을 덧붙임(RSN IE를 따로 행으로 두면 s21 개념편에서 RSN이 누락으로 잘못 잡힌다) |
| 블라인드 SQL 인젝션 | 원어풀이 | 불리언 기반·시간 기반 구분(시간 기반 행을 따로 두면 k11·k12·s23에서 누락 4건이 생겨 풀이로 돌렸다) |

## 4. 추가한 행 (216행)

원어풀이 칸은 GLOSSARY.tsv를 볼 것. 원어 칸이 한글(법령·고시 조문)인 행과 "(없음)"인 행은 도구가 검사하지 않는다.

| 첫등장장 | 표제어 | 원어 | 약어 | 이칭 |
|---|---|---|---|---|
| s01 | UPS | Uninterruptible Power Supply | UPS | 무정전 전원 장치 |
| s01 | 재해 복구 | Disaster Recovery | DR |  |
| s02 | CAVP | Cryptographic Algorithm Validation Program | CAVP | 암호 알고리즘 검증 제도 |
| s02 | CTCPEC | Canadian Trusted Computer Product Evaluation Criteria | CTCPEC |  |
| s02 | DCT | Discrete Cosine Transform | DCT | 이산 코사인 변환 |
| s02 | DWT | Discrete Wavelet Transform | DWT | 이산 웨이블릿 변환 |
| s02 | 역할 기반 인증 | Role-Based Authentication |  |  |
| s02 | 신원 기반 인증 | Identity-Based Authentication |  |  |
| s02 | 이중 걸음 | Double Stepping |  |  |
| s02 | 크립 | Crib |  |  |
| s04 | 군(대수 구조) | Group |  |  |
| s04 | 위수 | Order |  |  |
| s04 | 생성원 | Generator |  |  |
| s04 | 부분군 | Subgroup |  |  |
| s05 | 와이드 파이프 | Wide-Pipe |  |  |
| s06 | ASN.1 | Abstract Syntax Notation One | ASN.1 | 추상 구문 표기법 |
| s06 | TBS | To Be Signed | TBS | 서명 대상 |
| s06 | 식별 이름 | Distinguished Name | DN |  |
| s06 | DIT | Directory Information Tree | DIT | 디렉터리 정보 트리 |
| s06 | CMC | Certificate Management over CMS | CMC |  |
| s06 | 최신 CRL | Freshest CRL |  |  |
| s06 | 델타 CRL 지시자 | Delta CRL Indicator |  |  |
| s06 | 전자서명생성정보 | 전자서명법 제2조 제3호 |  |  |
| s08 | SCTP | Stream Control Transmission Protocol | SCTP |  |
| s08 | AVP | Attribute-Value Pair | AVP | 속성-값 쌍 |
| s08 | XTACACS | Extended TACACS | XTACACS |  |
| s08 | 권한 등급(시스코) | Privilege Level |  | 권한 레벨 |
| s08 | 보안 커널 데이터베이스 | Security Kernel Database | SKDB |  |
| s09 | ACS(SAML) | Assertion Consumer Service | ACS | 어설션 소비자 서비스 |
| s09 | 기밀 클라이언트 | Confidential Client |  |  |
| s09 | 공개 클라이언트 | Public Client |  |  |
| s09 | LCP | Link Control Protocol | LCP | 링크 제어 프로토콜 |
| s09 | NCP | Network Control Protocol | NCP | 네트워크 제어 프로토콜 |
| s09 | IPCP | IP Control Protocol | IPCP |  |
| s09 | SPN(커버로스) | Service Principal Name | SPN | 서비스 주체 이름 |
| s09 | Bearer 토큰 | Bearer Token |  | 소지자 토큰, 베어러 토큰 |
| s10 | 통제자(그레이엄-데닝) | Controller |  |  |
| s10 | 흐름 통제 | Flow Control |  |  |
| s11 | 추론 통제 | Inference Control |  |  |
| s12 | 정형 기법 | Formal Methods |  |  |
| s12 | VMK | Volume Master Key | VMK | 볼륨 마스터 키 |
| s12 | FVEK | Full Volume Encryption Key | FVEK | 전체 볼륨 암호화 키 |
| s12 | 평문 키 보호기 | Clear Key Protector |  |  |
| s12 | 플랫폼 키 | Platform Key | PK |  |
| s13 | 공개 접미사 | Public Suffix | eTLD | 유효 최상위 도메인 |
| s13 | 매체 제어 | Device Control |  |  |
| s13 | 기생형 바이러스 | Parasitic Virus |  |  |
| s13 | 동반형 바이러스 | Companion Virus |  |  |
| s13 | 미라이 | Mirai |  |  |
| s13 | 스텁 | Stub |  |  |
| s14 | SRM | Security Reference Monitor | SRM | 보안 참조 모니터 |
| s14 | 이름 있는 파이프 | Named Pipe |  | 명명된 파이프 |
| s14 | LAPS | Local Administrator Password Solution | LAPS |  |
| s14 | Credential Guard | Credential Guard |  |  |
| s14 | DDF | Data Decryption Field | DDF | 데이터 복호화 필드 |
| s14 | DRF | Data Recovery Field | DRF | 데이터 복구 필드 |
| s14 | WINS | Windows Internet Name Service | WINS |  |
| s14 | IFEO | Image File Execution Options | IFEO |  |
| s14 | RPC | Remote Procedure Call | RPC | 원격 프로시저 호출 |
| s15 | 전원 투입 자체 시험 | Power-On Self-Test |  |  |
| s15 | initramfs | initial RAM file system |  |  |
| s15 | 단일 사용자 모드 | Single User Mode |  |  |
| s15 | cgroup | Control Group |  |  |
| s15 | 소켓 활성화 | Socket Activation |  |  |
| s15 | PXE | Preboot eXecution Environment | PXE |  |
| s16 | 호출 규약 | Calling Convention |  |  |
| s16 | GOT 덮어쓰기 | GOT Overwrite |  |  |
| s16 | 대상 없는 링크 | Dangling Symbolic Link |  | 댕글링 링크 |
| s16 | VDSO | Virtual Dynamic Shared Object | VDSO |  |
| s16 | PAC(ARM) | Pointer Authentication Code | PAC | 포인터 인증 코드 |
| s17 | ident | Identification Protocol |  |  |
| s17 | SIGHUP | SIGHUP |  |  |
| s17 | 불변 모드(auditd) | Immutable Mode |  |  |
| s18 | 포트 포워딩 | Port Forwarding |  |  |
| s18 | CSMA/CD | Carrier Sense Multiple Access with Collision Detection | CSMA/CD | 반송파 감지 다중 접속/충돌 검출 |
| s18 | IGRP | Interior Gateway Routing Protocol | IGRP |  |
| s18 | IS-IS | Intermediate System to Intermediate System | IS-IS |  |
| s18 | LSDB | Link State Database | LSDB | 링크 상태 데이터베이스 |
| s19 | IP 포워딩 | IP Forwarding |  |  |
| s19 | EDNS0 | Extension Mechanisms for DNS | EDNS0 | DNS 확장 메커니즘 |
| s19 | EDNS | Extension Mechanisms for DNS | EDNS | DNS 확장 메커니즘 |
| s19 | MPM | Multi-Processing Module | MPM | 다중 처리 모듈 |
| s19 | GeoIP 차단 | GeoIP Blocking |  |  |
| s20 | 삽입 공격(IDS 우회) | Insertion Attack |  |  |
| s20 | 회피 공격 | Evasion Attack |  |  |
| s20 | 이중 인코딩 | Double Encoding |  |  |
| s20 | 상태 전이 분석 | State Transition Analysis |  |  |
| s20 | 페트리넷 | Petri Net |  |  |
| s20 | UEBA | User and Entity Behavior Analytics | UEBA | 사용자·개체 행위 분석 |
| s20 | DAQ | Data Acquisition | DAQ |  |
| s20 | 웹 사이트 위·변조 | Defacement |  | 디페이스 |
| s20 | 포워드 프록시 | Forward Proxy |  | 정방향 프록시 |
| s20 | 망연계 | (없음) |  |  |
| s20 | 사전 마스터 비밀 | Pre-Master Secret |  | pre-master secret, premaster secret, 프리마스터 시크릿 |
| s21 | 마스터 비밀 | Master Secret |  | master secret |
| s21 | HSTS 사전 등록 목록 | HSTS Preload List |  | HSTS 프리로드 목록 |
| s21 | 모니터 모드 | Monitor Mode |  |  |
| s21 | MODP | Modular Exponential | MODP |  |
| s21 | MDM | Mobile Device Management | MDM | 모바일 단말 관리 |
| s21 | PAD | Peer Authorization Database | PAD | 상대 인가 데이터베이스 |
| s21 | ESN | Extended Sequence Number | ESN | 확장 순서번호 |
| s21 | GCMP | Galois/Counter Mode Protocol | GCMP |  |
| s21 | MSK | Master Session Key | MSK |  |
| s21 | TTAK | TKIP-mixed Transmit Address and Key | TTAK |  |
| s21 | MSDU | MAC Service Data Unit | MSDU |  |
| s21 | TSC | TKIP Sequence Counter | TSC |  |
| s21 | RTS | Request To Send | RTS |  |
| s21 | CTS | Clear To Send | CTS |  |
| s21 | 거리 한정 프로토콜 | Distance Bounding Protocol |  |  |
| s21 | Oakley | Oakley |  |  |
| s21 | SKEME | SKEME |  |  |
| s21 | Dragonfly | Dragonfly |  |  |
| s22 | IXFR | Incremental Zone Transfer | IXFR | 증분 영역 전송 |
| s22 | DS(DNSSEC) | Delegation Signer | DS | 위임 서명자 |
| s22 | 참조(DNS) | Referral |  |  |
| s22 | SOA | Start of Authority | SOA | SOA 레코드, 권한 시작 레코드 |
| s22 | TLD | Top-Level Domain | TLD | 최상위 도메인 |
| s22 | FQDN | Fully Qualified Domain Name | FQDN | 완전한 도메인 이름, 전체 주소 도메인 이름 |
| s22 | SDID | Signing Domain Identifier | SDID | 서명 도메인 식별자 |
| s22 | PSD | Public Suffix Domain | PSD | 공개 접미사 도메인 |
| s22 | WebDAV | Web Distributed Authoring and Versioning | WebDAV |  |
| s22 | SSI | Server-Side Includes | SSI | 서버 사이드 인클루드 |
| s22 | ESMTP | Extended SMTP | ESMTP | 확장 SMTP |
| s22 | 반송 메일 | Non-Delivery Report | NDR | 바운스 메일 |
| s22 | 요청 필터링 | Request Filtering |  |  |
| s22 | 응용 프로그램 풀 | Application Pool |  | 애플리케이션 풀 |
| s23 | ORM | Object-Relational Mapping | ORM | 객체 관계 매핑 |
| s23 | CI/CD | Continuous Integration/Continuous Delivery | CI/CD | 지속적 통합/지속적 배포 |
| s23 | XPath | XML Path Language | XPath |  |
| s23 | JSTL | JSP Standard Tag Library | JSTL | JSP 표준 태그 라이브러리 |
| s23 | DTD | Document Type Definition | DTD | 문서 형식 정의 |
| s24 | 오용 사례 | Abuse Case |  | 악용 사례 |
| s24 | SAST | Static Application Security Testing | SAST | 정적 애플리케이션 보안 시험 |
| s24 | DAST | Dynamic Application Security Testing | DAST | 동적 애플리케이션 보안 시험 |
| s24 | 스택 검사 | Stack Inspection |  |  |
| s24 | 가비지 컬렉션 | Garbage Collection | GC |  |
| s25 | 믹스넷 | Mix-net |  |  |
| s25 | 동형 암호 | Homomorphic Encryption |  |  |
| s25 | 시빌 공격 | Sybil Attack |  |  |
| s25 | 재진입 공격 | Reentrancy Attack |  |  |
| s25 | 확산 스펙트럼 | Spread Spectrum |  | 대역 확산 |
| s25 | 인증 이력 서버 | Authentication History Server |  |  |
| s25 | MPI | Merchant Plug-In | MPI | 가맹점 플러그인 |
| s25 | 허가형 블록체인 | Permissioned Blockchain |  |  |
| s25 | 비허가형 블록체인 | Permissionless Blockchain |  |  |
| s25 | 펌뱅킹 | Firm Banking |  |  |
| s25 | PG(전자지급결제대행) | Payment Gateway | PG |  |
| s26 | 위험 선호 | Risk Appetite |  | 위험 성향 |
| s26 | PBRM | Plan, Build, Run, Monitor | PBRM |  |
| s26 | 위협 인텔리전스 | Threat Intelligence |  |  |
| s26 | 정보보호 공시 | 정보보호산업법 제13조 |  |  |
| s27 | PERT | Program Evaluation and Review Technique | PERT |  |
| s27 | 보호 요구사항(위험 관리) | Security Requirement |  |  |
| s27 | 서열척도 | Ordinal Scale |  |  |
| s28 | 복구 사이트 | Recovery Site |  |  |
| s28 | 비가시성(디지털 증거) | (없음) |  |  |
| s28 | 매체 독립성 | (없음) |  |  |
| s28 | 대량성 | (없음) |  |  |
| s28 | 네트워크 관련성 | (없음) |  |  |
| s29 | 리전 | Region |  |  |
| s29 | 보안기능 확인서 | 국가용 보안요구사항(국가정보원) |  |  |
| s29 | CSTL | Cryptographic and Security Testing Laboratory | CSTL |  |
| s29 | 연방 기준 | Federal Criteria | FC |  |
| s29 | 결함 교정 | Flaw Remediation | ALC_FLR | 결함 수정 |
| s30 | 이용자 | 정보통신망법 제2조 제1항 제4호 |  |  |
| s30 | 이용자가 아닌 정보주체 | 개인정보의 안전성 확보조치 기준 제7조 |  |  |
| s30 | 결합전문기관 | 개인정보 보호법 제28조의3 |  |  |
| s30 | 개인정보관리 전문기관 | 개인정보 보호법 제35조의3 |  |  |
| s30 | 법정손해배상 | 개인정보 보호법 제39조의2 |  |  |
| s30 | 단체소송 | 개인정보 보호법 제51조 |  |  |
| s30 | 법정대리인 | 개인정보 보호법 제22조의2 |  |  |
| s30 | 양벌규정 | 개인정보 보호법 제74조 |  |  |
| s30 | 아이핀 | Internet Personal Identification Number | i-PIN |  |
| s31 | 통신제한조치 | 통신비밀보호법 제3조 제2항 |  |  |
| k01 | 작업 스케줄러 | Task Scheduler |  |  |
| k02 | 셸 탈출 | Shell Escape |  |  |
| k05 | 보존 방법(이벤트 로그) | Retention Method |  |  |
| k06 | DNS 쿠키 | DNS Cookie |  |  |
| k06 | snaplen | Snapshot Length |  |  |
| k07 | 플로 기록 | Flow Record |  |  |
| k07 | 패킷 소켓 | Packet Socket |  |  |
| k08 | 로컬 관리 주소 | Locally Administered Address |  |  |
| k08 | U/L 비트 | Universal/Local bit |  |  |
| k09 | PAD(X.25) | Packet Assembler/Disassembler | PAD |  |
| k09 | GTSM | Generalized TTL Security Mechanism | GTSM |  |
| k09 | ECMP | Equal-Cost Multi-Path | ECMP | 등가 다중 경로 |
| k09 | 영역 기반 방화벽 | Zone-Based Firewall | ZBF |  |
| k09 | bogon | bogon |  | 보곤 |
| k09 | LSRR | Loose Source and Record Route | LSRR |  |
| k09 | SSRR | Strict Source and Record Route | SSRR |  |
| k10 | 캐시 스누핑 | Cache Snooping |  | DNS 캐시 스누핑 |
| k11 | MyBatis | MyBatis |  |  |
| k11 | DSN | Data Source Name | DSN | 데이터 원본 이름 |
| k11 | 스트림 래퍼 | Stream Wrapper |  |  |
| k11 | SSTI | Server-Side Template Injection | SSTI | 서버 템플릿 삽입 |
| k11 | 정보 누출 | Information Leakage |  |  |
| k12 | 컬렉션(WebDAV) | Collection |  |  |
| k12 | ETag | Entity Tag |  |  |
| k12 | AJP | Apache JServ Protocol | AJP |  |
| k12 | ISAPI | Internet Server Application Programming Interface | ISAPI |  |
| k13 | DSN(메일) | Delivery Status Notification | DSN | 배달 상태 알림 |
| k13 | SASL | Simple Authentication and Security Layer | SASL |  |
| k13 | LMTP | Local Mail Transfer Protocol | LMTP |  |
| k13 | 정렬(DMARC) | Identifier Alignment |  |  |
| k13 | 백스캐터 | Backscatter |  |  |
| k13 | 확장 상태 코드 | Enhanced Status Code |  |  |
| k14 | 동적 권한 | Dynamic Privilege |  |  |
| k14 | 확장 저장 프로시저 | Extended Stored Procedure |  |  |
| k14 | 리스너(오라클) | Listener |  |  |
| k14 | X 프로토콜 | X Protocol |  |  |
| k15 | PAC(프록시) | Proxy Auto-Config | PAC | 프록시 자동 설정 |
| k15 | 인증서 투명성 | Certificate Transparency | CT |  |
| k17 | 매직 패스워드 | Magic Password |  |  |
| k18 | 넷캣 | netcat |  |  |
| k18 | 커널 잠금 모드 | Kernel Lockdown |  |  |
| k20 | 베이팅 | Baiting |  | 미끼 공격 |

후보에 없었지만 도구 처리를 위해 더한 행: `가비지 컬렉션`(컬렉션(WebDAV)과 겹침 방지), `PAC(ARM)`, `PAD(X.25)`, `DSN(메일)`, `EDNS`(EDNS0와 표면형이 달라 두 행), `작업 스케줄러`(예약 작업 대신), `전자서명생성정보`(전자서명검증정보 대신), `이용자`.

## 5. 등재하지 않은 후보와 이미 있던 후보

등재하지 않음(10건):

| 후보 | 출처 | 이유 |
|---|---|---|
| 전자서명검증정보 | s31 | 현행 전자서명법 제2조에 없는 구법 용어(8절). 대신 `전자서명생성정보` 등재 |
| 예약 작업(Scheduled Task) | k18, PROGRESS | 유닉스 cron에도 쓰는 일반어라 13개 장 19개 파일에서 보류가 생긴다. `작업 스케줄러(Task Scheduler)` 행의 풀이에 적었다 |
| 시간 기반 블라인드 SQL 인젝션 | k11 | 기존 `블라인드 SQL 인젝션` 행 풀이로 처리(3절) |
| 패턴 매칭 | s20 | 일반어. s24의 정규식 문맥까지 누락으로 잡힌다. IDS 문맥은 기존 `오용 탐지` 행이 맡는다 |
| gid(Generator ID) | s20 | 도구가 소문자 표제어를 대소문자 구분 없이 찾아 GID(그룹 ID)와 구분하지 못한다. sid·rev와 함께 본문 풀이로 충분 |
| COM(Component Object Model) | s14 | `.COM` 확장자, `EXAMPLE.COM`, `DCOM`과 겹쳐 오탐. 원고 한 곳(s14 개념편 2290줄)에서 이미 풀이 |
| 재전송 프로브, 모드 선택자 | k07, k17 | 정해진 용어가 아니라 도구 동작을 설명하는 서술어. 원고에서 한 번 풀고 끝난다 |
| 브로드캐스트 공격 | s04 | 원고에 쓰이지 않음 |
| RSN IE | s21 | `RSN` 행 풀이로 처리(3절) |

이칭 제안 가운데 받지 않은 것: "출구 통제"를 `Egress 필터링`의 이칭으로(s13) — 출구 통제는 Egress 필터링보다 넓은 일반어라 이칭으로 두면 s13·k11의 7곳이 옛 표기로 잡힌다. "위협 정보"를 `위협 인텔리전스`의 이칭으로 — 일반어(6곳 오탐 확인 후 뺌). "브로드캐스트 공격"을 작은 공개 지수 공격의 이칭으로 — 원고 미사용.

이미 등재돼 있어 손대지 않은 후보(16건): 타임스톰핑, 임시 포트, 제어 연결, 블라이헨바허 공격, 맹목적 쓰기, 웨어 레벨링, 미탐, 오탐, 지연 바인딩, 애니캐스트, PortFast, 출처 반사, 스마트 컨트랙트, 반개방 스캔(`TCP SYN 스캔`의 이칭), TLS(스레드), 공동 책임 모델.

표제어를 후보와 다르게 잡은 것:
- 약어를 표제어로: SRM, VMK, FVEK, UPS, TBS(서명 대상은 DKIM·전자서명 문맥의 일반어라 표제어로 두면 6개 장에서 오탐), DIT, IXFR, TLD, FQDN, WebDAV, SOA, ESMTP, SSTI, ORM.
- `Bearer 토큰`(후보는 소지자 토큰): 원고와 RFC 6750 표기를 따르고 소지자 토큰·베어러 토큰은 이칭.
- `평문 키 보호기`(후보는 평문 키): "평문 키"는 s07·s13·k15에서 일반어로 쓰여 표제어로 두지 않았다.
- `전원 투입 자체 시험`(후보는 POST): 약어 POST가 HTTP POST와 겹쳐 약어 칸을 비웠다. 원고의 "POST(Power-On Self-Test)" 표기는 그대로 둬도 된다.
- `결함 교정`(s29는 결함 수정): CC 한글판 표기. 첫등장장 s29.
- `사전 마스터 비밀`(후보는 pre-master secret 원어 그대로): 한글 주표기를 정했다.
- `캐시 스누핑`(후보 그대로, 원어 Cache Snooping), `보호 요구사항(위험 관리)`, `권한 등급(시스코)`, `리스너(오라클)`, `컬렉션(WebDAV)`, `삽입 공격(IDS 우회)`, `통제자(그레이엄-데닝)`, `보존 방법(이벤트 로그)`, `불변 모드(auditd)`, `정렬(DMARC)`, `참조(DNS)`, `군(대수 구조)`: 일반어와 겹쳐 한정 괄호.
- `망연계`, `매체 독립성`, `대량성`, `네트워크 관련성`: 원어 없이 등재.
- `결합전문기관`: 법문(제28조의3)은 "전문기관"이고 결합전문기관은 고시 용어임을 풀이에 적었다.

## 6. 주표기 결정·이칭 추가로 원고를 바꿔야 하는 곳

| 옛 표기 → 주표기 | 괄호 밖 횟수 | 위치 |
|---|---|---|
| 환원 함수 → 축소 함수 | 6 | pilgi/vol1-summary/s05-hash-mac.html:172(2회); pilgi/vol2-concepts/s05-hash-mac-concept.html:1179(2회); pilgi/vol2-concepts/s05-hash-mac-problems.html:399(2회). s05 전체로는 8회, s09는 괄호 안 3회(그대로 둠). 첫 등장에 "축소 함수(Reduction Function, 환원 함수)"로 쓰고 나머지를 바꾼다 |
| pre-master secret → 사전 마스터 비밀 | 9 | pilgi/vol2-concepts/s21-vpn-wireless-concept.html:883; s21-vpn-wireless-problems.html:1001; silgi/concepts/k08-vpn-tls-wireless.html:1065(2회); silgi/concepts/k19-major-vulns.html:795(3회); silgi/problems/k08-vpn-tls-wireless-problems.html:354; silgi/problems/k19-major-vulns-problems.html:364. 첫 등장은 "사전 마스터 비밀(Pre-Master Secret)" |
| master secret → 마스터 비밀 | 6 | pilgi/vol2-concepts/s21-vpn-wireless-concept.html:885, 1008, 1093, 2322; s21-vpn-wireless-problems.html:453; silgi/concepts/k08-vpn-tls-wireless.html:1039. k08 1039줄이 키 로그 파일 형식 설명이면 원문대로 둬도 된다 |
| 결함 수정 → 결함 교정 | 3 | pilgi/vol2-concepts/s29-certification-concept.html:919, 963; s29-certification-problems.html:619 |
| 권한 레벨 → 권한 등급 | 1 | pilgi/vol2-concepts/s08-access-control-overview-problems.html:846 |
| 명명된 파이프 → 이름 있는 파이프 | 3 | silgi/concepts/k05-windows-vuln-check.html:498, 1097; silgi/problems/k05-windows-vuln-check-problems.html:273. 1097줄은 윈도우 정책 이름 인용이므로 원문대로 둔다(REVISION 결정 기록의 공식 항목명 규칙). 498·273줄만 바꾼다 |
| 미끼 공격 → 베이팅 | 1 | silgi/problems/k20-general-mgmt-problems.html:419. 모범답안의 인정 답 표기이므로 그대로 둬도 된다 |

영문 원어를 이칭에 넣은 두 행(마스터 비밀, 사전 마스터 비밀)은 본문에 영문만 쓴 곳을 잡으려는 것이다. 괄호 안 병기는 세지 않는다.

## 7. 원어 병기를 넣거나 고칠 곳 (file:line)

옛 GLOSSARY와 새 GLOSSARY로 같은 시점 원고를 검사한 차이다. 경로의 `V1/`은 `pilgi/vol1-summary/`, `V2/`는 `pilgi/vol2-concepts/`, `KC/`는 `silgi/concepts/`, `KP/`는 `silgi/problems/`이고 `.html`은 뗐다. 화살표 뒤가 넣을 원어다. 줄은 그 파일에서 해당 용어의 첫 본문 등장이다.

### 7.1 누락 (90개 용어, 204곳)

- Bearer 토큰 → Bearer Token — V2/s09-authentication-concept:2848; V2/s23-web-security-concept:283
- CAVP → Cryptographic Algorithm Validation Program, CAVP — V2/s29-certification-concept:1181
- CTCPEC → Canadian Trusted Computer Product Evaluation Criteria, CTCPEC — V1/s29-certification:120
- DAQ → Data Acquisition, DAQ — KC/k16-security-devices:155
- DAST → Dynamic Application Security Testing, DAST — V2/s24-secure-coding-db-problems:100
- DCT → Discrete Cosine Transform, DCT — V2/s25-ecommerce-app-tech-problems:628
- DTD → Document Type Definition, DTD — V2/s23-web-security-concept:393
- DWT → Discrete Wavelet Transform, DWT — V2/s25-ecommerce-app-tech-problems:628
- ESMTP → Extended SMTP, ESMTP — V2/s22-internet-services-concept:683; KP/k13-email-sec-problems:162
- FVEK → Full Volume Encryption Key, FVEK — V1/s12-secure-os:188; V2/s12-secure-os-concept:1730
- GCMP → Galois/Counter Mode Protocol, GCMP — V2/s21-vpn-wireless-concept:1482; V2/s21-vpn-wireless-problems:678
- GOT 덮어쓰기 → GOT Overwrite — V2/s16-system-attacks-concept:1279; V2/s16-system-attacks-problems:280; KP/k03-system-hacking-problems:520
- GeoIP 차단 → GeoIP Blocking — V2/s19-network-attacks-concept:1728
- HSTS 사전 등록 목록 → HSTS Preload List — KP/k12-web-server-sec-problems:458
- IP 포워딩 → IP Forwarding — V1/s20-network-security-devices:319; V2/s19-network-attacks-concept:768; V2/s19-network-attacks-problems:775; V2/s20-network-security-devices-concept:491; V2/s20-network-security-devices-problems:206; KC/k06-protocol-analysis:359; KC/k07-network-attack-analysis:318; KC/k16-security-devices:950; KP/k06-protocol-analysis-problems:481; KP/k07-network-attack-analysis-problems:358
- IXFR → Incremental Zone Transfer, IXFR — V2/s22-internet-services-problems:561; KP/k10-app-protocols-problems:50
- LSDB → Link State Database, LSDB — V1/s18-network-basics:279; V2/s18-network-basics-problems:749
- LSRR → Loose Source and Record Route, LSRR — KC/k09-router-security:492; KP/k09-router-security-problems:211
- MODP → Modular Exponential, MODP — V2/s21-vpn-wireless-concept:724
- MPM → Multi-Processing Module, MPM — V2/s19-network-attacks-problems:868
- PBRM → Plan, Build, Run, Monitor, PBRM — V1/s26-isms-governance:218; V2/s26-isms-governance-concept:95; V2/s26-isms-governance-problems:42
- PXE → Preboot eXecution Environment, PXE — V2/s15-unix-linux-security-problems:866; V2/s22-internet-services-problems:159
- RPC → Remote Procedure Call, RPC — V1/s14-windows-security:292; V2/s15-unix-linux-security-concept:1340; KC/k04-unix-vuln-check:961
- SASL → Simple Authentication and Security Layer, SASL — KP/k13-email-sec-problems:607
- SCTP → Stream Control Transmission Protocol, SCTP — V2/s08-access-control-overview-problems:574
- SRM → Security Reference Monitor, SRM — V1/s14-windows-security:143; V2/s14-windows-security-problems:257
- SSI → Server-Side Includes, SSI — V2/s22-internet-services-concept:1907; V2/s22-internet-services-problems:662
- SSRR → Strict Source and Record Route, SSRR — KC/k09-router-security:492; KP/k09-router-security-problems:211
- TLD → Top-Level Domain, TLD — V1/s22-internet-services:169; V2/s22-internet-services-problems:394; KC/k06-protocol-analysis:1580; KP/k10-app-protocols-problems:324
- TSC → TKIP Sequence Counter, TSC — V1/s21-vpn-wireless:233; V2/s21-vpn-wireless-concept:1395
- TTAK → TKIP-mixed Transmit Address and Key, TTAK — V2/s21-vpn-wireless-concept:1449
- UEBA → User and Entity Behavior Analytics, UEBA — V2/s20-network-security-devices-concept:967
- UPS → Uninterruptible Power Supply, UPS — V1/s27-risk-management:212; V2/s27-risk-management-concept:544; KC/k20-general-mgmt:817; KP/k20-general-mgmt-problems:475
- VDSO → Virtual Dynamic Shared Object, VDSO — V1/s16-system-attacks:255; V2/s16-system-attacks-problems:586
- VMK → Volume Master Key, VMK — V1/s12-secure-os:188; V2/s12-secure-os-concept:1730
- WINS → Windows Internet Name Service, WINS — V2/s14-windows-security-problems:1216; KC/k05-windows-vuln-check:577
- WebDAV → Web Distributed Authoring and Versioning, WebDAV — KC/k05-windows-vuln-check:725; KC/k12-web-server-sec:99; KC/k17-check-tools:402; KP/k17-check-tools-problems:495
- X 프로토콜 → X Protocol — KP/k14-db-sec-problems:494
- XPath → XML Path Language, XPath — V2/s23-web-security-concept:405; V2/s24-secure-coding-db-concept:661; KC/k01-windows-ops:1199
- cgroup → Control Group — V2/s15-unix-linux-security-concept:1324; KC/k02-unix-ops:966
- ident → Identification Protocol — V2/s17-logs-audit-tools-problems:674; V2/s22-internet-services-concept:584
- snaplen → Snapshot Length — KP/k06-protocol-analysis-problems:144
- 가비지 컬렉션 → Garbage Collection, GC — V2/s28-bcp-incident-concept:1261
- 거리 한정 프로토콜 → Distance Bounding Protocol — V2/s21-vpn-wireless-problems:750
- 대상 없는 링크 → Dangling Symbolic Link — V1/s16-system-attacks:148
- 동적 권한 → Dynamic Privilege — KC/k14-db-sec:428; KP/k14-db-sec-problems:55
- 마스터 비밀 → Master Secret — KP/k19-major-vulns-problems:364
- 매직 패스워드 → Magic Password — KC/k17-check-tools:1081
- 매체 제어 → Device Control — V2/s13-client-security-concept:99; V2/s13-client-security-problems:736; V2/s20-network-security-devices-concept:194; KC/k16-security-devices:1355; KC/k20-general-mgmt:1412; KP/k20-general-mgmt-problems:417
- 모니터 모드 → Monitor Mode — V2/s21-vpn-wireless-concept:1738; V2/s21-vpn-wireless-problems:1096
- 반송 메일 → Non-Delivery Report, NDR — V2/s22-internet-services-concept:876
- 보안 커널 데이터베이스 → Security Kernel Database, SKDB — V2/s12-secure-os-concept:1277; V2/s12-secure-os-problems:587
- 복구 사이트 → Recovery Site — V1/s28-bcp-incident:12; V2/s28-bcp-incident-concept:13; V2/s28-bcp-incident-problems:13; KC/k20-general-mgmt:822; KP/k20-general-mgmt-problems:341
- 부분군 → Subgroup — V1/s06-signature-pki:101; V2/s04-asymmetric-concept:839; V2/s06-signature-pki-problems:266; V2/s07-key-random-concept:635
- 상태 전이 분석 → State Transition Analysis — V2/s20-network-security-devices-concept:963
- 생성원 → Generator — V2/s04-asymmetric-concept:744; V2/s07-key-random-concept:624; KC/k19-major-vulns:878
- 서열척도 → Ordinal Scale — V1/s27-risk-management:154; V2/s27-risk-management-concept:608; V2/s27-risk-management-problems:573
- 셸 탈출 → Shell Escape — KC/k02-unix-ops:414; KP/k02-unix-ops-problems:251; KP/k04-unix-vuln-check-problems:892
- 소켓 활성화 → Socket Activation — V2/s15-unix-linux-security-concept:1244
- 스누핑 → Snooping — KC/k10-app-protocols:1216
- 스택 검사 → Stack Inspection — V2/s24-secure-coding-db-problems:762
- 시빌 공격 → Sybil Attack — V2/s25-ecommerce-app-tech-problems:583
- 식별 이름 → Distinguished Name, DN — V2/s15-unix-linux-security-concept:180
- 신원 기반 인증 → Identity-Based Authentication — V1/s02-crypto-overview:352; V1/s29-certification:193; V2/s02-crypto-overview-concept:2753; V2/s29-certification-concept:1133
- 아이핀 → Internet Personal Identification Number, i-PIN — V2/s30-privacy-law-concept:540; V2/s31-it-security-laws-problems:387
- 역할 기반 인증 → Role-Based Authentication — V1/s02-crypto-overview:352; V1/s29-certification:193; V2/s02-crypto-overview-concept:2752; V2/s29-certification-concept:1133
- 영역 기반 방화벽 → Zone-Based Firewall, ZBF — KP/k09-router-security-problems:452
- 오용 사례 → Abuse Case — V2/s24-secure-coding-db-problems:61
- 요청 필터링 → Request Filtering — V1/s22-internet-services:210; V2/s22-internet-services-concept:1942; KC/k05-windows-vuln-check:749; KC/k12-web-server-sec:1689; KP/k12-web-server-sec-problems:583
- 위험 선호 → Risk Appetite — V2/s26-isms-governance-concept:96
- 위협 인텔리전스 → Threat Intelligence — V2/s26-isms-governance-concept:1080; V2/s27-risk-management-concept:442; V2/s29-certification-concept:548; V2/s29-certification-problems:356
- 응용 프로그램 풀 → Application Pool — KC/k12-web-server-sec:1692
- 이름 있는 파이프 → Named Pipe — V1/s14-windows-security:201; V2/s14-windows-security-problems:542; V2/s15-unix-linux-security-concept:132; V2/s17-logs-audit-tools-concept:776; KC/k18-incident-scenarios:294
- 이중 인코딩 → Double Encoding — V2/s20-network-security-devices-concept:1029; V2/s23-web-security-concept:1207; KC/k11-web-app-vuln:1011
- 인증서 투명성 → Certificate Transparency, CT — KC/k15-cloud-sec:1232; KP/k15-cloud-sec-problems:435
- 작업 스케줄러 → Task Scheduler — KC/k01-windows-ops:955; KC/k18-incident-scenarios:92; KP/k01-windows-ops-problems:261
- 재해 복구 → Disaster Recovery, DR — V2/s01-infosec-overview-problems:85; V2/s08-access-control-overview-concept:982; V2/s27-risk-management-problems:627; V2/s28-bcp-incident-problems:248; V2/s29-certification-concept:260; V2/s29-certification-problems:149
- 정보 누출 → Information Leakage — KC/k11-web-app-vuln:193; KC/k12-web-server-sec:121; KP/k11-web-app-vuln-problems:430
- 정형 기법 → Formal Methods — KC/k20-general-mgmt:1332
- 추론 통제 → Inference Control — V1/s11-access-threats:251; V1/s24-secure-coding-db:145; V2/s11-access-threats-concept:1197; V2/s24-secure-coding-db-concept:1358; V2/s24-secure-coding-db-problems:560; KC/k14-db-sec:35; KP/k14-db-sec-problems:334
- 캐시 스누핑 → Cache Snooping — KP/k10-app-protocols-problems:475
- 커널 잠금 모드 → Kernel Lockdown — KC/k18-incident-scenarios:627
- 패킷 소켓 → Packet Socket — KC/k07-network-attack-analysis:197; KC/k17-check-tools:1132; KP/k07-network-attack-analysis-problems:58; KP/k17-check-tools-problems:163
- 페트리넷 → Petri Net — V2/s20-network-security-devices-concept:963
- 포워드 프록시 → Forward Proxy — V2/s20-network-security-devices-concept:1528
- 포트 포워딩 → Port Forwarding — V1/s18-network-basics:171; V2/s18-network-basics-problems:357; V2/s20-network-security-devices-concept:566; V2/s20-network-security-devices-problems:250; KC/k16-security-devices:943
- 플로 기록 → Flow Record — KC/k07-network-attack-analysis:69
- 호출 규약 → Calling Convention — V2/s16-system-attacks-concept:162; KP/k03-system-hacking-problems:13
- 회피 공격 → Evasion Attack — V2/s20-network-security-devices-concept:1022; KC/k16-security-devices:202
- 흐름 통제 → Flow Control — V1/s10-access-models:95; V2/s10-access-models-concept:833; V2/s24-secure-coding-db-concept:1383; V2/s24-secure-coding-db-problems:862; KC/k14-db-sec:35; KC/k20-general-mgmt:382

참고:
- `스누핑`(KC/k10-app-protocols:1216)은 새 `캐시 스누핑` 행이 앞의 "캐시 스누핑(DNS Cache Snooping)"을 가져가면서 뒤의 DHCP 스누핑 문맥 첫 등장이 드러난 것이다. "스누핑(Snooping)"으로 병기하거나 "DHCP 스누핑"으로 고쳐 쓴다.
- `Bearer 토큰`, `GeoIP 차단`은 기존 `Egress 필터링(Egress Filtering)` 관례대로 "Bearer 토큰(Bearer Token)"처럼 병기한다.
- `정보 누출`은 가이드 항목명(IL)이다. "정보 누출(Information Leakage)"로 병기한다.
- `재해 복구`는 "재해 복구(DR, Disaster Recovery)". 뒤에 "재해 복구 계획(DRP, Disaster Recovery Plan)"이 80자 안에 오면 도구는 통과시킨다.

### 7.2 보류 (11개 행, 20곳)

- PAC(ARM) → Pointer Authentication Code — V2/s16-system-attacks-concept:1314
- PAC(프록시) → Proxy Auto-Config — V2/s16-system-attacks-concept:1314
- PAD(X.25) → Packet Assembler/Disassembler — V2/s21-vpn-wireless-concept:522
- SOA → Start of Authority — V2/s22-internet-services-concept:1383; V2/s22-internet-services-problems:538; KC/k10-app-protocols:240; KP/k06-protocol-analysis-problems:468; KP/k10-app-protocols-problems:477
- 권한 등급(시스코) → Privilege Level — V2/s08-access-control-overview-concept:1632
- 리스너(오라클) → Listener — V2/s18-network-basics-concept:2288; KP/k06-protocol-analysis-problems:425
- 보존 방법(이벤트 로그) → Retention Method — KP/k05-windows-vuln-check-problems:455
- 보호 요구사항(위험 관리) → Security Requirement — V1/s27-risk-management:183; V2/s26-isms-governance-concept:611; V2/s27-risk-management-problems:745
- 불변 모드(auditd) → Immutable Mode — V2/s17-logs-audit-tools-concept:557
- 비가시성 → Imperceptibility — V1/s28-bcp-incident:265; V2/s28-bcp-incident-problems:624
- 삽입 공격(IDS 우회) → Insertion Attack — V2/s20-network-security-devices-concept:1022; KC/k16-security-devices:1579

처리:
- `PAC(ARM)`·`PAC(프록시)` V2/s16-system-attacks-concept:1314 — "PAC라는 서명 값"을 "PAC(Pointer Authentication Code)라는 서명 값"으로 고치면 이 파일의 PAC 보류 4건(기존 2건 포함)이 모두 사라진다.
- `삽입 공격(IDS 우회)` V2/s20-network-security-devices-concept:1022~1025 — 본문이 "삽입 공격(Insertion)"으로만 병기한다. "(Insertion Attack)"으로, 회피 공격도 "(Evasion Attack)"으로 고친다. KC/k16-security-devices:1579는 정의(1582줄)보다 앞선 언급이므로 1579줄에 병기를 옮긴다.
- `SOA` 5곳 — 첫 등장에 "SOA(Start of Authority)" 병기.
- `권한 등급(시스코)` V2/s08:1632 — "권한 등급(Privilege Level)". `불변 모드(auditd)` V2/s17:557 — "불변 모드(Immutable Mode)". `보존 방법(이벤트 로그)` KP/k05:455 — "보존 방법(Retention Method)".
- `보호 요구사항(위험 관리)` — V1/s27:183, V2/s27 문제편 745줄은 병기. V2/s26:611은 정보 분류 문맥의 일반어라 그대로 둔다.
- `리스너(오라클)` — V2/s18:2288(포트 표의 "Oracle 리스너")은 병기하거나 그대로 둔다. KP/k06:425는 TCP 리스닝 소켓이라는 다른 뜻이므로 고칠 것 없다.
- `PAD(X.25)` V2/s21:522 — 표 머리글 칸 판정의 도구 한계로 남는 것이다. 고칠 것 없다.
- `비가시성` V1/s28:265, V2/s28 문제편 624줄 — 고칠 것 없다(2절).

### 7.3 비괄호 (7개 용어, 8곳) — 괄호 없이 `=`·`:` 등으로 병기한 곳

- ECMP → Equal-Cost Multi-Path — KC/k09-router-security:1210
- ESN → Extended Sequence Number — V2/s21-vpn-wireless-concept:601
- FQDN → Fully Qualified Domain Name — V2/s22-internet-services-concept:1289
- GTSM → Generalized TTL Security Mechanism — KC/k09-router-security:1424
- LMTP → Local Mail Transfer Protocol — KC/k13-email-sec:567
- TBS → To Be Signed — V1/s06-signature-pki:244; V2/s06-signature-pki-concept:1183
- TLD → Top-Level Domain — V2/s22-internet-services-concept:1289

### 7.4 도구가 잡지 못해 손으로 적는 곳

- [보완] pilgi/vol2-concepts/s09-authentication-concept.html:2159 — "서비스 주체 이름이 krbtgt인 티켓"에 병기 없음 — "서비스 주체 이름(SPN, Service Principal Name)" — s14 개념편 1448줄과 같은 형식.
- [보완] silgi/concepts/k15-cloud-sec.html:1232, silgi/problems/k15-cloud-sec-problems.html:435 — "인증서 투명성 로그/기록"에 원어 없음 — "인증서 투명성(CT, Certificate Transparency)" — 7.1에도 있음.
- [보완] pilgi/vol2-concepts/s12-secure-os-concept.html:1755, silgi/concepts/k05-windows-vuln-check.html:1341 — "평문 키(clear key) 보호기", "평문 키(clear key)"로 표기가 갈림 — "평문 키 보호기(Clear Key Protector)"로 통일 — 새 행 기준. k99-command-ref.html:232와 k05 문제편 246줄의 "평문 키"는 뒤따르는 줄임이므로 그대로.
- [보완] pilgi/vol2-concepts/s13-client-security-concept.html:336, 350 — 그림 안 "기생형", "동반형"뿐이고 본문·캡션에 원어 없음 — 캡션이나 본문 첫 등장에 "기생형 바이러스(Parasitic Virus)", "동반형 바이러스(Companion Virus)" — 새 행 기준.
- [보완] pilgi/vol2-concepts/s25-ecommerce-app-tech-concept.html(허가형·비허가형 첫 등장), pilgi/vol1-summary/s25-ecommerce-app-tech.html:229 — "허가형", "비허가형"만 씀 — 첫 등장에 "허가형 블록체인(Permissioned Blockchain)", "비허가형 블록체인(Permissionless Blockchain)".
- [보완] pilgi/vol1-summary/s02-crypto-overview.html:77 — "예상 평문"만 쓰고 크립이 없음 — "크립(Crib, 예상 평문)" — 개념편 1425줄 형식에 맞춘다(두 글자 표제어라 도구 기본 검사에서 빠진다).
- [보완] pilgi/vol2-concepts/s04-asymmetric-concept.html, s06-signature-pki-concept.html, s07-key-random-concept.html — "위수"(두 글자라 도구 제외)의 장별 첫 등장에 "위수(Order)" 병기 확인.
- [보완] pilgi/vol2-concepts/s21-vpn-wireless-concept.html:1179(그림 안), pilgi/vol1-summary/s21-vpn-wireless.html:171 — "HSTS 프리로드 목록", "프리로드" — "HSTS 사전 등록 목록"으로 표기 통일 — k08 개념편 1311줄(그림 안)·k12 개념편 1559줄과 맞춘다. 그림 안 문구에는 원어를 넣지 않아도 된다.

## 8. 사실 지적

- [심각도: 오류] pilgi/vol2-concepts/s31-it-security-laws-problems.html:550, 552 — "전자서명법은 이를 '전자서명검증정보'라고 부른다", "법은 … '전자서명생성정보·전자서명검증정보'라는 기술 중립적 말을 쓴다" — 현행 전자서명법 제2조(정의)는 전자문서, 전자서명, 전자서명생성정보, 전자서명수단, 전자서명인증, 인증서, 전자서명인증업무, 전자서명인증사업자, 가입자, 이용자 열 개뿐이고 전자서명검증정보는 없다. 수정안: 550줄 "인증서에 담겨 공개되는 것은 서명을 검증하는 공개키다(구법은 이를 전자서명검증정보라 불렀고, 현행법 정의에는 전자서명생성정보만 남아 있다)." 552줄 "법은 '개인키' 대신 '전자서명생성정보'라는 기술 중립적 말을 쓴다." — 근거: 국가법령정보센터 전자서명법 제2조(법률 제18479호, 2022-10-20 시행본) 2026-12-09 열람. 전자서명검증정보는 2020년 전부개정 전 제2조 제5호였다(구법 조문은 위키문헌 2014년 시행본으로 확인).
- [심각도: 보완] 개인정보 보호법 관련 장(s30, k21) — 법률 제21445호(2026-03-10 일부개정, 2026-09-11 시행)가 현행으로 열린다. 이번에는 GLOSSARY에 적은 조 번호·제목(제22조의2 아동의 개인정보 보호, 제28조의3 가명정보의 결합 제한, 제35조의3 개인정보관리 전문기관, 제39조의2 법정손해배상의 청구, 제51조 단체소송의 대상 등, 제74조 양벌규정)만 대조했고 모두 맞다. 개정 내용이 원고 수치에 영향을 주는지는 확인하지 않았다(미확인).
- 원문 확인: 통신비밀보호법 제3조 제2항("우편물의 검열 또는 전기통신의 감청(이하 '통신제한조치'라 한다)"), 정보보호산업법 제13조(정보보호 공시), 개인정보 보호법 제28조의3 제1항(법문은 "전문기관")은 law.go.kr에서 확인했다. `이용자`(정보통신망법 제2조 제1항 제4호), `이용자가 아닌 정보주체`(안전성 확보조치 기준 제7조), `양벌규정` 풀이의 정보통신망법 제75조는 기억 근거다.

## 9. 의견

- 의견: `결함 교정` — CC 한글판 표기를 따랐다(기억 근거). s29가 "결함 수정"을 주로 쓰고 있어, 인증 원문 표기를 다시 확인한 뒤 통일할 것.
- 의견: `오용 사례`의 원어는 원고가 쓰는 Abuse Case로 두었다. 엄밀히는 Misuse Case가 오용 사례, Abuse Case가 악용 사례지만 수험서 관용은 둘을 섞어 쓴다. 풀이에 둘 다 적었다.
- 의견: `매체 제어`(Device Control)와 `망연계`는 국내 제품 분류명이다. 매체 제어에 병기를 요구하면 6곳이 누락으로 나온다. 부담이 되면 원어 칸을 비워 망연계처럼 검사 대상에서 빼도 된다.
- 의견: `보안 커널 데이터베이스`의 원어는 Security Kernel Database(SKDB)로 두었다. 교재에 따라 reference monitor database로도 쓴다(s08 후보 메모).
- 의견: 두 글자 약어(DN, PK, CT, FC, DS, PG)는 도구가 80자 창 안의 부분 문자열로 견주어 병기가 없어도 통과시킬 수 있다. 7.4에 적은 곳은 그래서 손으로 확인했다.
- 의견: check_terms는 약어 칸을 대소문자 구분 없이 견준다(SOA와 SoA). 도구를 고칠 기회가 있으면 약어 비교를 대소문자 구분으로 바꾸면 SOA 보류 5곳이 누락으로 정확히 잡힌다.

상태: 완료
담당 파일: book/GLOSSARY.tsv, book/reports/p6-glossary.md
한 일: 신규 216행, 기존 11행 수정, 동음이의 결정 7건(PAC·SPN·ACS·TLS·비가시성·공동 책임 모델 + 후보 밖 PAD·DSN·DS·SOA 정리), 미등재 10건, 원고 병기 위치 목록(누락 204곳·보류 20곳·비괄호 8곳·옛 표기 29곳 + 수동 8건)
검사 결과: GLOSSARY.tsv 2169줄 모두 6열, 표제어 중복 0. check_terms 합계 누락 83 → 282, 옛 표기 114 → 143, 보류 180 → 198, 비괄호 75 → 83(증가분은 7절 목록과 일치)
확인 필요: s31 문제편 550·552줄 전자서명검증정보(오류), 개인정보 보호법 2026-09-11 시행 개정의 원고 영향(미확인), 결함 교정 표기(기억 근거)
다음 사람에게: 7절을 장별로 나눠 원고에 반영한다. 줄 번호는 작업 시점 기준이니 용어로 찾는다. GLOSSARY를 더 고칠 때는 일반어 표제어에 한정 괄호를 붙이고 check_terms를 다시 돌려 오탐을 확인한다.
