상태: 완료
담당 파일: book/vol2-concepts/s11-access-threats-concept.html, book/vol2-concepts/s11-access-threats-problems.html, book/vol1-summary/s11-access-threats.html
한 일:
- 병기 추가(대략): 개념편 약 118건(자동 106 + 약어만 있던 곳에 원어 합치기 12), 문제편 약 79건(자동 74 + 합치기 5), 요약본 약 54건(자동 49 + 합치기 5).
- 문제편은 문제 문장·보기·q-head를 피해 해설·요령·리드의 첫 등장에 붙였다. 문제 문장에 이미 원어가 있는 용어는 건드리지 않았다.
- 괄호 안 용어는 대괄호 병기(규칙 1-6). 예: 식별[Identification]·인증[Authentication], ARP[Address Resolution Protocol] 스푸핑[ARP Spoofing], PKCS#5[Public-Key Cryptography Standards].
- 약어만 있던 곳은 원어를 합쳤다: (TCB, Trusted Computing Base), (SAS, …), (SPA, …), (DPA, …), (IDOR, …), (RBAC, …), (PHC, …), (OTP, One-Time Password), 비용 인자(Cost Factor, cost), 인증자(Authenticator, 허용 시차는 …), 가용성(Availability, 잠금 악용 방지).
- 번역어 통일(glossary-review 5절): 다중 인증 → 다중 요소 인증 (개념편 본문 14, 문제편 7, 요약본 2; 첫 등장 개념편은 "다중 요소 인증(MFA, Multi-Factor Authentication, 다중 인증)"), 해시 함수 → 해시함수(개념 1, 문제 4), 함정(entrapment) → 함정 수사(Entrapment)(3개 파일; 개념편 "유인 O 함정 X"도 "함정 수사 X"), 일회용 난수 → 개념편 첫 등장 "일회용 난수, 곧 논스(Nonce, number used once)", 문제편 해설 "논스(Nonce, number used once)", 요약본 "논스(Nonce) 챌린지–응답".
- 6절 판정 중 s11 해당 없음.
- GLOSSARY 용어라도 일반어로 쓰인 곳(대책, 위협, 위험, 객체, 주체, 역할, 가장, 자산, 노출, 영역, 감사·식별(동사), 인가자, 트랩(맨트랩), 보안 정책(윈도 메뉴명), 전수 조사(해설 일반어), IP 주소, 일회용 패드/메시지 인증 코드/강제적 접근통제(MAC·OTP 동음 오매칭))는 붙이지 않았다.
- Kerberos·Blowfish·SetUID·SetGID·Snort·syslog는 원어가 표제어와 같아 따로 병기하지 않았다.
검사 결과:
- 괄호 정규식 `\([A-Za-z][^()<]*\)\(` 병기 때문에 생긴 건 0건. `)(`, `](`, `)[`, `][` 인접도 0건(문제편 1건 발견해 "가용성(Availability, 잠금 악용 방지)"로 합침).
- html.parser 태그 짝 검사 3개 파일 오류 0, 미닫힘 0. SVG 안·title·pre·표 머리글(th)·h1~h6·목차는 손대지 않았다. SVG 안의 "다중 인증"은 그대로 둠(폭 제약).
- 문제편 문제 문장·보기·q-box·q-head 변경은 번역어 통일 3곳(해시함수, TCB 약어 병기)뿐이고 정답 단서가 되는 원어 추가는 없다.
확인 필요:
- TEMPEST는 GLOSSARY에서 방사 보안(Emanation Security)의 이칭이다. 개념편 첫 등장에 "TEMPEST[Emanation Security]"로 썼다(약어 풀이는 쓰지 않음). TEMPEST 자체의 풀이 여부는 검수자 판단.
- 개념편 "순서 번호(SEQ, Sequence Number)"는 GLOSSARY 약어 SEQ를 그대로 따랐다. 본문에서 SEQ를 쓰는 곳이 없어 약어 생략이 나을 수 있다.
- GLOSSARY 추가 후보(병기가 필요해 보이나 표에 없음): 비싱(Vishing), 맨트랩(Mantrap), 피기배킹(Piggybacking), 마스킹(Masking), 챌린지–응답(Challenge-Response), 타임스탬프(Timestamp), 신선성(Freshness), 재전송 공격(Replay Attack), 침투 테스트(Penetration Test), 디가우징(Degaussing), 크로스토크? 아님(해당 없음), CAPTCHA, PBKDF2·bcrypt·scrypt·Argon2(영문 표기라 병기 불필요), 로그 서버, TCP Wrapper.
다음 사람에게: 태그 검사 결과 이상 없음. check_terms.py가 약어 병기 형식(TCB, Trusted…)과 대괄호 병기를 인식하는지 확인하면 된다. 임시 스크립트는 scratchpad s11-terms 아래에 있다.
