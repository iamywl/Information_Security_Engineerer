상태: 완료

# s22 원어 병기 (P2 패스)

담당 파일: book/vol2-concepts/s22-internet-services-concept.html, s22-internet-services-problems.html, book/vol1-summary/s22-internet-services.html

## 한 일
| 파일 | 병기 추가·치환 | 번역어 통일 |
|---|---|---|
| 개념편 | 61건 | 부인 방지 → 부인방지 2곳(1094 병기와 함께, 1177), 접근 제어 → 접근통제 1곳(1705, 병기와 함께) |
| 문제편 | 56건(해설·푸는 요령·실기 모범답안 쪽에만. 문제 문장·보기·q-box는 건드리지 않음) | 부인 방지 → 부인방지 2곳(460 병기와 함께, 936) |
| 요약본 | 24건 | 해당 없음(원문에 없음) |

- 괄호 안의 용어는 대괄호 병기(예: `(SQL 인젝션[SQL Injection], XSS[Cross-Site Scripting] 등)`, `(능동 모드[Active Mode] 문제 → …)`).
- 이미 괄호가 붙은 자리는 합침: `디렉터리 리스팅(Directory Listing, 백업 파일 유출)`, `POP3(Post Office Protocol version 3, 내려받고 삭제)`, `오탐(False Positive, 공유 IP)`, `가용성(Availability, DoS[Denial of Service] 방어)`, `DNSSEC(DNS Security Extensions, 무결성[Integrity]·출처 인증)`.
- 6절 판정 중 s22 해당분 없음. 5절 A의 부인 방지(s22 2곳)·접근 제어(s22 1곳)는 반영. 개념편 기존 `FTP(File Transfer Protocol)`(105절), `vsftpd(very secure FTP daemon)`, MUA·MDA 표 병기는 그대로 둠(중복이지만 오류 아님).

## 검사 결과
- 태그 짝 검사(html.parser, void 요소 제외): 3파일 모두 불일치 0, 미닫힘 0.
- 병기로 생긴 `X(Orig)(…)` 잇댐·중첩: 0건. 문제편에 `(3)의 port_promiscuous=YES…` 문장 하나가 중첩 괄호로 잡히지만 병기와 무관한 기존 문장.
- 병기 후 재스캔: GLOSSARY 용어 중 첫 등장에 병기가 안 붙은 것은 아래 "의도적으로 건너뜀"뿐.

## 의도적으로 건너뜀
- 일반어로 쓰인 것: 위협, 노출, 영역(realm 아님. 이 장에서는 zone 뜻), 역할, 대책, 위험, 확산, 주체, 스택, 스위치(전역 스위치), 가장(부사), 함정(시험 함정), 격자(공격자의 부분 문자열 오탐), 암호 해독(개념편), 선택자(레코드 이름 `선택자._domainkey`의 일부), RA(DNS 플래그 Recursion Available, 등록기관 아님), 데몬(GLOSSARY의 "에이전트" 이칭과 뜻이 달라 병기하지 않음), Apache(배너 문자열 `Apache/2.4.58`).
- 개념편 `IP 주소`(`<strong>IP 주소</strong>(평판)` 바로 뒤에 괄호가 있어 병기하면 1-6을 어김. 문장 수정 없이는 어렵다).
- 제목(h2·h3)과 목차에만 나오는 것: 리소스 레코드(RR). 본문에 다시 나오지 않아 이 파일에는 병기가 없다. 필요하면 h3에 넣을지 결정해 달라.
- SSL/TLS: FTPS의 풀이름 `FTP over SSL/TLS` 안에만 나온다.
- 요약본·개념편의 SVG 안 용어는 규칙 5에 따라 제외.

## GLOSSARY 추가 후보
- TSIG(Transaction SIGnature), DoT(DNS over TLS), DoH(DNS over HTTPS), SSH(Secure Shell), HTTPS(HTTP over TLS), SMTPS·POP3S·IMAPS, STARTTLS, MX 레코드(Mail Exchanger), AXFR(Authoritative Zone Transfer), CMS(Cryptographic Message Syntax), PKCS #7, RRSIG·DNSKEY·DS·KSK·ZSK·NSEC·NSEC3, sendmail·Postfix·procmail(제품명), 사설 IP는 있으나 "스텁 리졸버(Stub Resolver)", 봉투 주소(Envelope Address)도 후보.
- 병기는 `PKCS#7[Public-Key Cryptography Standards #7]`로 GLOSSARY의 PKCS 행을 썼다. CMS·TSIG·SMTPS 등은 병기하지 않았다(GLOSSARY에 없음).

## 확인 필요
- `대칭키`는 GLOSSARY에서 "비밀키(Secret Key)"의 이칭이라 `대칭키(비밀키, Secret Key)`로 병기했다. "Symmetric Key"를 쓰는 편이 자연스러우면 GLOSSARY 쪽 결정이 필요하다(개념편 1196, 문제편 938).
- `취약점`은 개념편 리드 문장의 괄호와 겹쳐 `취약점(Vulnerability, 예: SQL 인젝션[SQL Injection], XSS[Cross-Site Scripting] 등)`로 "예:"를 넣어 합쳤다. 내용은 같다.
- 개념편 1359 `TSIG(공유 비밀키[Shared Secret] HMAC[…])`: GLOSSARY의 "공유 비밀"을 "공유 비밀키"에 병기한 것이라 표기가 약간 다르다.
- 개념편 `공개키 인증서` 이칭 병기: `인증서(공개키 인증서, Public-key Certificate)`.

## 다음 사람에게
- 수정 스크립트는 scratchpad의 s22-terms 폴더(apply.py, *_edits.py)에 있다. 다시 돌리지 말 것(이미 적용됨).
- 요약본에는 SPF·DKIM·DMARC 등을 각각 첫 등장 한 곳에만 병기했다.
