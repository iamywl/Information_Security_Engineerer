# s21 VPN·무선 — 검수 반영(fix)

상태: 완료
담당 파일: book/vol2-concepts/s21-vpn-wireless-concept.html(C), book/vol2-concepts/s21-vpn-wireless-problems.html(P), book/vol1-summary/s21-vpn-wireless.html(S)
입력: reports/s21-review.md(지적 12, 의견 4), reports/s21-qa.md(원어 실질 누락 15)
완료 지점: 전부 반영, 검사 끝
남은 일: GLOSSARY SPI 원어 복수형 변경(메인/GLOSSARY 담당). 바뀌면 check_terms의 SPI 누락 3건이 사라진다.

## 지적별 반영 결과

| # | 지적 | 반영 | 위치·내용 |
|---|---|---|---|
| 1 | TLS 1.3 "항상 PFS" | 반영 | C 키 교환 표("인증서 기반 전체 핸드셰이크는 항상 PFS. PSK 단독 재개와 0-RTT 데이터는 PFS 없음"), C 그림 21-26 뒤 문단("전체 핸드셰이크에서는 (EC)DHE만 … PSK 단독 모드와 첫 메시지 데이터에는 PFS 없음"), C 1.3 동기 상자("키 교환은 ECDHE·DHE와 PSK만"), C 한눈에 정리, C 7절 trap에 항목 1개 추가, S 지도 SVG("1.3: 1-RTT · AEAD · (EC)DHE"), S PFS 카드, S 함정 TOP10 8번. P18 해설 ②에 psk_ke·0-RTT 예외, 관련 개념에 "키 교환은 (EC)DHE와 PSK만" |
| 2 | 그림 21-42 캡션 | 반영 | "②의 MIC로 AP가 단말의 PMK 소유를, ③의 MIC로 단말이 AP의 PMK 소유를 확인한다(상호 인증)" |
| 3 | KRACK·WPA3 관계 | 반영 | C WPA3 동기 상자에 "비밀번호를 알아내는 공격이 아니라 키 설치 절차 결함, 패치로 고침, WPA3도 같은 4-way → 대응은 패치". C 그림(무선 보안 변천) WPA2 남은 문제 "KRACK · 관리 프레임" → "관리 프레임 무보호"(렌더 확인). C 한눈에 정리 "KRACK(대응은 패치)". S 무선 공격 카드에서 KRACK 대응을 "패치"로 분리, WIPS·인증서 검증은 악성 AP·이블 트윈 대응으로. S TOP10 10번에 한 문장 |
| 4 | P16 ③ 해설 | 반영 | "압축이 암호화보다 앞인 점은 맞지만, MAC은 압축된 단편에 대해 계산하므로 압축이 MAC보다 먼저 … 헤더는 암호화 뒤 맨 마지막". 관련 개념에 MtE 근본 원인과 Encrypt-then-MAC·AEAD 보강. 정답 ② 유지 |
| 5 | SA 식별(SPI만으로 가능) | 반영 | C 4절 SA 표 뒤 `.deep`(RFC 2401 세 값 정의 → RFC 4301 유니캐스트는 SPI만, 멀티캐스트는 주소 사용, SAD 항목에 표시). C ip xfrm 해설에 한 문장. P9 해설 ②에 "(시험에서 쓰는 정의)", 관련 개념에 원리와 표준 변화. S SA 표에 "(시험 정의. 현행 표준은 유니캐스트면 SPI만으로도 찾는다)". 정답 ④ 유지 |
| 6 | SPI 원어 통일 | 반영 | C·P·S 모두 "Security Parameters Index"(C SVG는 이미 복수). GLOSSARY는 손대지 않음 → 아래 후보 |
| 7 | "보안 파라미터 색인" | 반영 | "보안 매개변수 색인" |
| 8 | CCMP 원어 | 반영 | "CCMP(Counter Mode with CBC-MAC Protocol)", 같은 문장의 CTR은 "카운터 모드[CTR, Counter Mode]" |
| 9 | IKEv1 Public-key Cryptography | 반영 | "공개키로 암호화하는 방식(Public Key Encryption, 상대 공개키로 논스와 ID를 암호화해 증명)" |
| 10 | replay-window 32 vs 기본 64 | 반영(단정 안 함) | "예시의 32는 구현·설정이 정한 값이다. ESP 표준은 최소 32를 반드시 지원, 64를 기본으로 권고하므로 32도 표준에 맞다". strongSwan 기본값은 쓰지 않음 |
| 11 | IPv6에서 IPsec 필수 | 반영(단정 안 함) | C 2절 끝에 `.trap` 신설: 초기 규격의 "구현 요구"일 뿐 사용 의무가 아니며, 요구 수준도 이후 노드 요구사항 개정에서 "조정되었다". RFC 6434·SHOULD 같은 번호·수준은 쓰지 않음 |
| 12 | `.deep` 0개 | 반영 6개 | (a) 4절 SA 식별, (b) 그림 21-23 뒤 MtE와 패딩 오라클(TLS 1.0 별도 경보, Lucky 13, POODLE, encrypt_then_mac, AEAD), (c) 7절 끝 PFS 정의와 TLS 1.3 예외(psk_ke·psk_dhe_ke·0-RTT·티켓 키, 1.2 티켓은 master secret 포함), (d) WEP 결함표 뒤 FMS·PTW, (e) 그림 21-44 뒤 SAE와 PAKE·Dragonblood·H2E, (f) 무선 공격표 뒤 KRACK 논스 재사용 결과(CCMP 복호화·재전송, TKIP·GCMP 위조) |
| O1 | WEP 1999 | 일부 반영 | C 비교표 "802.11 원 표준(1997, 1999년 개정판)". SVG "WEP (1999)"는 교재 관용이라 유지 |
| O2 | AH 분리 이유 | 반영 | "AH가 ESP와 따로 있는 이유로 흔히 드는 설명은 이렇다 …"로 완화 |
| O3 | PMKID 공격 | 반영 | 그림 21-43 뒤 문단 1개(① 메시지의 PMKID, 단말 없이 오프라인 대입, 2018, 대응 동일) |
| O4 | OWE | 반영 | 그림 21-44 뒤 문단 1개(Wi-Fi Enhanced Open, 인증 없는 DH 암호화, 이블 트윈은 못 막음) |
| qa | 원어 실질 누락 15건 | 반영 15/15 | C: LAN(리드 "Wireless Local Area Network", 9절 "유선 LAN(Local Area Network)"), HTTP(2절 동기 문장 재구성), DES, MAC 스푸핑[MAC Spoofing], 키 스케줄(Key Schedule), 암호학·부적합은 일반어라 문장을 고쳐 회피("키를 쓰는 MAC이 아니라 키 없는 CRC-32", "무선에는 쓰지 않는다"). P: LAN(리드, EAPOL[…LAN[Local Area Network]]), HTTP, DES, 키 스케줄, 암호학 2곳 회피. S: ECDHE·AES·GCM 풀이 줄 추가, DES, 스푸핑 |

새로 넣은 문장에서 생긴 첫 등장(유니캐스트·멀티캐스트·암호문·복호화·ARP·엔트로피·이산대수 문제·0-RTT)에도 원어를 붙였다.

## 문제편 확인
- 정답 번호 변경 없음. 필기 ①7 ②7 ③7 ④7, 36문제(필기 28·실기 8). 빠른 정답표 손대지 않음(본문 정답 불변).
- 고친 해설: 9 ②·관련 개념, 16 ③·관련 개념, 18 ②·관련 개념, 3번 ① HTTPS 병기, 7번 SPI, 22번 관련 개념(암호학 회피), 23번 해설(키 없는 CRC-32), 27번 EAPOL, 32번 3DES, 35번 키 스케줄.

## 검사 결과
- 태그 짝 오류 0(3파일), SVG 48/2/6개 XML 파싱 오류 0, id 중복 0, `.deep` C 6개.
- `check_terms.py --parens`: 잇댐 0, 겹침 0(기존 false positive였던 "(AEAD와 (EC)DHE만 남김)"도 "ECDHE·DHE"로 바꿔 해소).
- `--splits`: 0.
- `check_terms.py`: 누락 3(SPI, 3파일 각 1) — GLOSSARY가 단수 "Security Parameter Index"라서 생기는 것. GLOSSARY 갱신 후 사라진다. 비괄호 1(C "SA(Security Association, 보안 연관)") — qa가 확인한 오탐.
- 렌더: 고친 SVG 2개(C 무선 보안 변천, S 지도) rsvg-convert로 확인, 넘침·겹침 없음.
- 요약본 27.8KB(기준 20~30KB 안).

## GLOSSARY 추가 후보
| 한글 | 원어 | 약어 | 이칭 | 원어풀이 | 비고 |
|---|---|---|---|---|---|
| (수정) SPI | Security Parameters Index | SPI | 보안 매개변수 색인 | | 원어를 복수형으로(RFC 4301~4303 원문 표기). s21 밖 사용 없음 |
| PMKID 공격 | PMKID Attack | | | PMK Identifier | s21 |
| OWE | Opportunistic Wireless Encryption | OWE | Wi-Fi Enhanced Open | | s21 |
| PAKE | Password-Authenticated Key Exchange | PAKE | 비밀번호 인증 키 교환 | | s21 |
| Encrypt-then-MAC | Encrypt-then-MAC | EtM | 암호화 후 MAC | | s21(MAC-then-Encrypt와 짝) |
| hash-to-element | Hash-to-Element | H2E | | | s21 |

## 확인 필요
- IPv6 노드 요구사항에서 IPsec 구현 요구가 MUST→SHOULD로 바뀐 개정(검수자 기억: RFC 6434). 원고는 "조정되었다"로만 썼다 — C 2절 끝 `.trap`.
- strongSwan replay_window 기본값 32(검수자 기억). 원고에는 쓰지 않았다 — C 5절 ip xfrm 해설.
- 심화 (d)의 PTW "수만 프레임 수준으로 104비트 키 복구", (b)의 "TLS 1.0은 패딩·MAC 오류 경보를 따로 정의" — 기억 근거, 원문 미열람.

상태: 완료
담당 파일: C, P, S(위)
한 일: 검수 지적 12건 전부, 의견 4건(O1 일부) 반영, qa 원어 누락 15건 해소, `.deep` 6개, `.trap` 1개 신설·항목 2개 추가, SVG 2개 수정, 문제 해설 10곳 수정(정답 불변)
검사 결과: 태그·SVG·id 통과, 정답 분포 7/7/7/7, 괄호·분할 0, check_terms 잔여 3건은 GLOSSARY SPI 표기 대기
확인 필요: IPv6 IPsec 요구 수준 개정, strongSwan 기본값(원고에 미기재), PTW 프레임 수·TLS 1.0 경보(기억 근거)
다음 사람에게: GLOSSARY SPI 원어를 "Security Parameters Index"로 바꾸면 check_terms가 깨끗해진다. 위 GLOSSARY 후보 5개 검토.
