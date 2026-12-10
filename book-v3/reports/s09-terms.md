상태: 완료
담당 파일: book/vol2-concepts/s09-authentication-concept.html, book/vol2-concepts/s09-authentication-problems.html, book/vol1-summary/s09-authentication.html
한 일: P2 원어 병기(파일마다 독립 첫 등장). SVG·title·pre·th·nav·h1~h4는 제외. 문제편은 q-body·q-box·choices(문제 문장)를 제외하고 lead·tip·해설 첫 등장에 붙임.
- 요약본: 병기 약 36건 (FRR/FAR/CER, MFA, 스마트카드, OTP, 솔트, 계정 잠금, 사전 공격, 레인보 테이블, 키 스트레칭, 크리덴셜 스터핑, 패스워드 스프레이, MD5, S/KEY, 해시 체인, TOTP/HOTP, COS, 부채널 공격, 변조 방지, AS/TGT/TGS, KDC, 세션키, 인증자, SPOF, 영역, SSO, SESAME, PAC, SAML, IdP/SP, 어설션, 인가, 전자서명, JWT, FIDO, WebAuthn, PAP/CHAP, 평문 등).
- 개념편: 병기 약 75건 (lead의 로드맵 용어 17개 포함). 괄호 안 용어는 대괄호 병기 11건(개인키[Private Key], SHA-1, 변조 방지, 생체 활성 탐지, 가용성, UDP/TCP/AES, 전자서명, RADIUS/TACACS+/AAA, 상호 인증 등).
- 문제편: 병기 약 47건 (lead 12, tip 5, 해설 30).
- 번역어 변경(5절 s09 해당분): s09는 5절 A·B 표에 해당 항목이 없어 일괄 치환은 0건. 6절 판정만 반영:
  - TGS 표(개념편 구성 요소 표): "TGS(Ticket Granting Server)" -> "TGS(Ticket-Granting Server, 티켓 발급 서버)", TGT -> "TGT(Ticket-Granting Ticket, 티켓 발급 티켓)", td 끝에 "Ticket-Granting Service라고도 쓴다." 한 문장 추가.
  - CER: 개념편·요약본 첫 등장을 "CER(Crossover Error Rate, 교차 오류율)"로. (개념편 오류율 표의 "CER / EER" 셀은 th/td 안 기존 표기라 손대지 않음. 기존 문장 "CER은 EER(Equal Error Rate, 동일 오류율)이라고도…"는 이미 있었음.)
  - PAC: 개념편·문제편·요약본의 "특권 속성 인증서/Privileged" -> "Privilege Attribute Certificate, 권한 속성 인증서"(GLOSSARY 표제어).
  - Needham–Schroeder 엔 대시는 판정이 "check_terms에서 동일 취급"이라 그대로 둠.
- 괄호 규칙: X(Orig)(설명) 연속 방지를 위해 기존 괄호가 뒤따르는 곳은 한 괄호로 합침: 비용 인자(Cost Factor, cost), PHC·PBE, KDC(…, 키 분배 센터), CSRF(Cross-Site Request Forgery, …), WebAuthn(Web Authentication, …), 키 스트레칭(Key Stretching, PBKDF2, …), HOTP/TOTP(…, RFC …), JWT, 순서 번호(Sequence Number, 상태 유지), 신뢰 당사자(RP, Relying Party).
검사 결과:
- html.parser 태그 짝 검사 3파일 모두 오류 0, 열린 태그 0.
- 정규식 `\([A-Za-z][^()<]*\)\(` 3파일 모두 0건.
- 병기 스캔(GLOSSARY 전체 대조) 후 남은 NEED는 전부 의도적 제외(아래).
확인 필요:
- 일반어로 보고 병기하지 않은 것: 가장, 위험, 노출, 대책, 취약점, 역할, 주체, 프레임, 식별(식별자), 인증(동사형), 인가(비인가자), 접근통제(book-head), 사용자 인증(h1).
- 오탐이라 제외한 약어 충돌: UAF(GLOSSARY는 Use-After-Free인데 이 장은 Universal Authentication Framework), PAP(정책 관리 지점 아님), SP(NIST SP 800-63B), AS/자율 시스템, AD(티켓 필드 AD_C), AP(Kerberos AP 교환), HTTP(SPN 예시), OTP(일회용 패드 행).
- 개념편 lead에서 로드맵 용어를 병기했기 때문에, 이후 절의 기존 병기(SESAME, SAML, PAP, CHAP, HOTP, TOTP, OTP 등)가 같은 풀이름을 한 번 더 갖는다. 두 번째 등장 병기를 지울지는 편집 방침 판단 필요(내용 훼손 없음).
- SHA-1: 개념편에서 "HMAC-SHA-1"만 나오는 문장은 합성어라 병기하지 않았고, 다른 위치(HMAC 설명 인근 괄호 안)에서 SHA-1[Secure Hash Algorithm 1]로 병기됨.
GLOSSARY 추가 후보: UAF(Universal Authentication Framework), U2F(Universal 2nd Factor), CTAP(Client to Authenticator Protocol), FIDO2, PKCE(Proof Key for Code Exchange), OATH(Initiative for Open Authentication; 개념편 본문에 이미 병기), PBKDF2/bcrypt/scrypt/Argon2, kinit/krbtgt 등 도구명, 크리덴셜 스터핑 외 "2단계 인증", 출처 바인딩(Origin Binding; 현재 GLOSSARY는 바인딩만), UAF 약어 충돌 해소(해제 후 사용 행의 약어를 UAF로 두면 이 장 UAF와 충돌).
다음 사람에게: scratchpad/s09-terms/ 의 scan2.py(첫 등장 스캐너, STEM=1이면 문제 문장 제외)와 auto.py(삽입기)는 지워도 된다. 문제편 병기는 문제 문장 제외 정책이다. 문제 문장에 이미 있던 병기(MFA, 솔트(salt), 레인보 테이블(Rainbow Table) 등)는 건드리지 않았다.
