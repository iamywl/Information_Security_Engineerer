상태: 완료

# s21 원어 병기(P2) 보고서

담당 파일: vol2-concepts/s21-vpn-wireless-concept.html, vol2-concepts/s21-vpn-wireless-problems.html, vol1-summary/s21-vpn-wireless.html
완료 지점: 3개 파일 모두 끝

## 한 일
- 병기 추가: 개념편 124건, 문제편 102건(해설·lead·tip 기준, 문제 문장·보기·q-box에는 넣지 않음), 요약본 59건. 합계 285건.
- 규칙 1-6: 이미 괄호 안에 있는 용어는 대괄호(예: `AES[Advanced Encryption Standard]-GCM[Galois/Counter Mode]`, `터널링[Tunneling]`). 뒤에 괄호가 붙은 용어는 합침(`L2TP(Layer 2 Tunneling Protocol, 2계층)`, `WPA(Wi-Fi Protected Access, TKIP[Temporal Key Integrity Protocol])`, `단편화(Fragmentation, ≤2<sup>14</sup>)`, `ISAKMP(Internet Security Association and Key Management Protocol, 메시지 틀과 협상 절차)` 등).
- 번역어 통일(glossary-review 5절): s21 해당분 없음(부인 방지, 해시 함수, 접근 제어, 다중 인증 등 대상 문자열 0건 확인). 6절 판정 중 s21 해당분 없음.
- 병기하지 않은 것: SVG·th·h1~h4·목차(앵커) 안의 용어, 코드명(TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256 등 스위트 이름), RSA·Heartbleed·IEEE 802.1X 같은 이름, 일반어(취약점, 위험, 역할, 노출, 식별, 주체 등), 이미 병기된 것(VPN, PPP, 신청자, 인증자 등).
- 개념편 lead에서 처음 나온 용어는 lead에서 병기했다(IPsec, SSL, TLS, WEP, WPA 등). 같은 단어가 목차에만 먼저 나오는 경우는 본문 첫 등장에 붙였다.
- 문제편 AES는 보기·해설에 스위트 이름(AES_256_GCM)으로만 먼저 나와 이름 안에는 넣지 않고, 산문으로 처음 나오는 "→ AES(예: ...)"에 병기했다.

## 검사 결과
- html.parser 태그 짝: 3개 파일 모두 미닫힘·오류 0.
- 정규식 `\([A-Za-z][^()<]*\)\(` 및 `)(` 잇댐: 병기 때문에 생긴 것 0건. 괄호 중첩(안쪽 괄호)도 병기로 생긴 것 0건(남은 1건은 원문 "(AEAD와 (EC)DHE만 남김)").
- 작업 중 개념편·요약본에 `--dry` 없이 한 번 먼저 적용되어, 요약본의 `WPA(...)(TKIP[...])` 잇댐 4곳을 곧바로 합쳐 고쳤다(최종본은 위 검사 통과).

## GLOSSARY 추가 후보 / 행 정정 제안
- MIC: GLOSSARY의 "MIC"는 강제 무결성 통제(Mandatory Integrity Control, s10)뿐이다. s21의 MIC는 Message Integrity Code(Michael MIC, 4-way의 MIC)이므로 별도 행이 필요하다. 이번에는 병기하지 않았다.
- PAC: GLOSSARY는 Privilege Attribute Certificate(Kerberos)만 있다. s21 EAP-FAST의 PAC은 Protected Access Credential이다. 행을 나눠야 한다. 병기하지 않았다.
- 추가 후보(원고에 나오지만 행 없음): PMF(Protected Management Frames), PTK(Pairwise Transient Key), GTK(Group Temporal Key), KCK, ICV(Integrity Check Value), PRF(Pseudo-Random Function), GRE(Generic Routing Encapsulation), MPPE, NAT-T(NAT Traversal), HKDF, BSS/ESS, WPS, WIPS, KRACK, EAP-FAST/PEAP/EAP-TTLS, 0-RTT/1-RTT, ChangeCipherSpec, FALLBACK_SCSV.
- 약어 풀이 이름 일치: NAPT를 PAT 행(Port Address Translation) 이칭으로 보고 "NAPT(Network Address Port Translation)"로 병기했다. GLOSSARY 원어 칸(Port Address Translation)과 다르므로 확인 바람.
- "DH"는 GLOSSARY 원어(Diffie-Hellman Key Exchange)대로, "(EC)DHE"는 DHE 행(Ephemeral Diffie-Hellman)대로 병기했다. EC(Elliptic Curve) 쪽은 따로 풀지 않았다.
- 문제편 `Traffic Selector`는 개념편 선택자(Selector) 행에 맞춰 "트래픽 선택자(Traffic Selector: ...)"로 병기했다(개념편 1곳).

## 확인 필요
- 사실 문장은 건드리지 않았다. 위 NAPT 원어와 "Traffic Selector" 표기만 검수자 확인.

## 다음 사람에게
- 병기 대상 목록 생성·적용 스크립트는 scratchpad의 s21-terms/에 있다(임시 파일, 보존 불필요).
