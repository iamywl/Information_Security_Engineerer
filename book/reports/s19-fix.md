상태: 완료
담당 파일: book/vol2-concepts/s19-network-attacks-concept.html(C), book/vol2-concepts/s19-network-attacks-problems.html(P), book/vol1-summary/s19-network-attacks.html(S)
입력: reports/s19-review.md(Opus 대체 검수, 지적 18 + 의견 3), reports/s19-qa.md
완료 지점: 모든 지적·의견·qa 항목 반영, 검사 통과. 남은 일 없음.

## 지적별 반영 결과 (s19-review.md)

| # | 지적 | 반영 |
|---|---|---|
| 1 | accept_redirects는 all만으로 꺼지지 않음 (C sysctl, S 273) | C 코드 7행으로 바꿈: accept_redirects all·default·eth0, secure_redirects all·default, send_redirects all·default. 해설 "1~3행"에 "포워딩 안 하는 호스트는 all과 인터페이스 값 중 하나라도 1이면 받음, 호스트 기본값 1, default는 이미 있는 인터페이스에 적용 안 됨"을 넣음. C 9절 표 "accept_redirects=0(all·default·인터페이스 모두)". S 표와 숫자 카드도 같이 고침. P18 정답 ③ 유지, ③ 해설에 같은 주의 한 문장 추가 |
| 2 | secure_redirects 정의(보낸 쪽 → 가리키는 새 게이트웨이) | C "4~5행" 해설을 새로 씀: 새 게이트웨이가 게이트웨이 목록에 있을 때만 받음, 위조를 다 막지 못함. 수신을 끈 상태에서는 효과 없음. 수신을 켠 채 이 값만 0으로 두면 제한이 풀림(커널 동작) |
| 3 | C nmap 출력 "11행" → 12행 | 반영. 같은 목록의 "21·443행" 같은 포트 번호 표기는 행 번호와 헷갈려서 "21·443번 포트 행"으로 바꿈 |
| 4 | C nginx "8~9행" → 7~8행 | 반영 |
| 5 | C dmesg "10행" → 10~11행 | 반영 |
| 6 | nmap filtered ICMP 코드에 0 빠짐 | C 2.4절 목록 "0·1·2·3·9·10·13", 그림 19-8 "ICMP 3/0·1·2·9·10·13", P 해설 2곳 "(0, 1, 2, 9, 10, 13)", S 함정 5 "(0·1·2·9·10·13)" |
| 7 | 그림 19-3에 ACK 예외 없음 | SVG 열린 포트 상자를 두 줄로 나눔: "SYN 없는 패킷 → 무시(응답 없음)" / "단, ACK만 켜진 패킷 → RST". 캡션 "SYN도 ACK도 아닌 … ACK만 켜진 패킷에는 열린 포트도 RST로 답한다(ACK 스캔의 근거)". 렌더 확인 |
| 8 | BCP 38 방향 표기 통일 | C IP 스푸핑 대응 표: BCP 38 설명을 Ingress 행으로 옮김(RFC 2827 제목 "Network Ingress Filtering", ISP가 고객망에서 들어오는 패킷의 출발지 검사). Egress 행은 "고객망 쪽에서 보면 같은 필터"로 고침. 4절 시험 함정에 `.trap` 한 줄 추가. C 8절 표도 고침. P 411은 Ingress·Egress를 따로 병기하고 BCP 38은 괄호로 분리. P 911은 "BCP 38(출발지 검증. ISP 쪽에서는 ingress, 고객망 쪽에서는 egress 필터링)". S 망 단계 카드 "BCP 38 = RFC 2827 = ingress 필터링(고객망 쪽에서 보면 egress)" |
| 9 | gratuitous ARP 목적 | C 4.1 motive: GARP는 NIC 교체·이중화 절체로 같은 IP의 MAC이 바뀐 것을 알리고 주소 충돌을 검사하는 정상 기능. P13 ① 해설도 같이 고침 |
| 10 | 초기 비동기화 서술 | C 5절 표: SYN/ACK를 본 직후 서버에 RST → 같은 소켓 쌍으로 다른 ISN의 SYN → 두 끝의 번호가 어긋남. "목적은 번호를 어긋나게 만드는 것"을 덧붙임 |
| 11 | SYN 쿠키 "자원을 하나도 쓰지 못한다" | C 8.2 motive를 "연결 상태 메모리(백로그)를 하나도 차지하지 못한다. CPU와 송신 대역폭은 여전히 든다"로 고침. 그림 19-34는 그대로 둠 |
| 12 | MAC(메시지 인증 코드) 혼동 | C 5절 표 "메시지 인증 코드[MAC, Message Authentication Code] 검증", P 해설 "세션키(Session Key)로 만든 메시지 인증 코드(MAC, Message Authentication Code)" |
| 13 | RFC 793 → 현행 RFC 9293 | C 2.2절 첫 언급 "RFC 793(현행 RFC 9293)". P도 파일 기준으로 첫 해설(관련 개념) 한 곳에 병기 |
| 14 | 세션 하이재킹 정의 | C 5절 첫 문단에 한 문장 정의를 넣음(motive 앞) |
| 15 | SYN 쿠키·반사/증폭 정의 | C 8.2와 7절 첫 문단에 정의 추가 |
| 16 | 스푸핑 정의 | C 4절 첫 문장을 정의로 바꾸고 "속이기"는 뒤로 보냄 |
| 17 | DHCP 스푸핑·고갈 누락 | C 3.1 표에 행 추가(고갈 → 위조 DHCP 서버가 게이트웨이·DNS 배포, 대응: DHCP 스누핑·포트 보안). S ARP·스푸핑 표에도 한 행 |
| 18 | .deep 0개 | C에 7개 추가(후보 7개 모두): ① RST의 seq/ack 규칙(CLOSED·LISTEN, 덤프 5행과 FIN/NULL/ACK 스캔 연결), ② idle 스캔 IP ID 증가량 판정, ③ ISN = M + F(…) (RFC 6528, 4.2절 끝), ④ 캐시 포이즈닝 경우의 수와 "없는 이름" 질의(카민스키 공격), ⑤ 창 안 수용 검사·ACK 스톰 원리·challenge ACK, ⑥ BAF와 PAF, ⑦ SYN 쿠키 인코딩과 한계(Linux 타임스탬프 활용, tcp_syncookies 1/2). RFC 5961은 번호 없이 내용만 씀(규칙상 시험 내용 아님) |

## 의견 반영

| 의견 | 판단 |
|---|---|
| "출발지 포트·ISN이 모든 탐침에서 같다" 일반화 | 반영. C 2.4 덤프 해설과 P03 ④ 해설을 "이 덤프에서는"으로 좁히고 "도구와 설정에 따라 다를 수 있음"을 덧붙임. C 9절 탐지 단서 표도 "미완성 연결(SYN 뒤 RST)"을 중심으로 고치고 출발지 포트·seq 고정은 괄호로 내림 |
| 반사·증폭 = UDP 단정 | 반영. C 7절 함정을 "대표적인 … UDP. TCP 반사 기법도 보고되었지만 시험은 UDP 서비스로 묻는다"로 누그러뜨림. P28 ③ 해설은 그대로(오답 판정 유효) |
| P32 tcp_syncookies=2 | 반영. 채점 포인트에 "2도 켜는 값이지만 항상 쿠키를 씀. 커널 메시지는 1에 해당하므로 1이 정답, 2를 쓰고 차이를 설명하면 인정"을 추가 |

## qa 반영 (s19-qa.md)

- 그림 19-27(qa가 "19-19 스머프"로 적은 그림): "directed broadcast 전달" 글자를 수직선 오른쪽(x=474, 왼쪽 정렬)으로 옮김. 렌더하면서 같은 그림의 "Echo Reply 100개 (…)" 줄이 오른쪽 끝을 넘는 것을 발견해 두 줄을 x=384로 옮김. 그림 19-8의 새 코드 목록이 생명선과 겹쳐서 t-m을 t-s로 바꿈. 3·8·27을 렌더해 겹침이 없음을 확인함.
- 옛 표기 half-open 스캔: C 2.4 제목에서 빼고 본문에 "TCP SYN 스캔(TCP SYN Scan) … 반개방(half-open) 스캔이라고도"로 씀(이칭으로 남김). P02 해설과 S 함정 1도 같음. C 552 "MAC 주소 테이블(CAM 테이블…)" → "CAM 테이블(CAM, Content Addressable Memory Table. MAC 주소 테이블이라고도 한다)".
- 병기 누락: C에서 스텔스 스캔, HTTP, FTPS(병기 형태를 GLOSSARY 원어 "FTP over SSL/TLS"에 맞춤), NTP 증폭 공격, 프록시, 접근통제, 암호학, 바인딩, 기준선을 처리했고, 이번에 새로 쓴 글에서 생긴 세그먼트, 확인 응답 번호, FIN·NULL·ACK 스캔, DHCP, SSL, 비밀키, 타임스탬프도 병기함. P에서 바인딩, 무작위성, 세션키, 프록시, 스텔스 스캔, 세그먼트, Ingress 필터링, TLS를 처리함.

## 문제편 검산

정답 번호는 바꾸지 않음. 분포 ①~④ 각 7, 문제 36(필기 28·실기 8). 바꾼 해설은 P02, P03, P05(관련 개념), P07, P09, P10, P13, P15, P16, P17, P18, P20, P27, P29(관련 개념), P30, P32, P35이고, 모두 정답과 맞는지 다시 확인함.

## 검사 결과

- 태그 짝 오류 0, SVG 파싱 오류 0(C 36, P 3, S 7), id 중복 0, C .deep 7개.
- check_terms: 누락 0 / 옛 표기 0(세 파일). 보류는 P 411의 BCP 2건만 남음. 본문에 "BCP는 Best Current Practice"를 적었지만 검사기가 보는 범위 밖이라 보류로 남은 것으로 보임.
- --parens 0, --splits 0(세 파일).
- S 크기는 약 26.5KB로 기준 안.

## 확인 필요

- secure_redirects: "수신을 켠 채 이 값만 0으로 두면 제한이 풀린다"는 Linux 커널 리다이렉트 처리 코드(IN_DEV_SEC_REDIRECTS 검사)를 기억해서 쓴 것이다. ip-sysctl 문서의 "Even if disabled, RFC1122 redirect rules still apply"와도 맞는다. — C 4.4절 sysctl 해설 "4~5행"
- SYN 쿠키 심화의 "Linux는 타임스탬프 값의 하위 비트에 윈도 확장·SACK 허용 여부를 실음", "SYN/ACK 재전송 안 함"은 기억에 기댄 것이다(검수자도 같은 내용을 후보로 냈다). — C 8.2 .deep
- 카민스키 공격의 "권한·추가 레코드로 도메인 위임을 오염" 설명과 RFC 6528의 M(4마이크로초 타이머)도 기억에 기댄 것이다. — C 4.3 .deep, 4.2 끝 .deep
- 검수 보고서에서 이어받은 것: gratuitous ARP 근거(RFC 5227), 초기 비동기화 정의(Joncheray)는 기억 근거이다.

## GLOSSARY 추가 후보

| 한글 | 원어 | 약어 | 이칭 | 원어풀이 | 첫등장장 |
|---|---|---|---|---|---|
| DHCP 스푸핑 | DHCP Spoofing | | | 위조 DHCP 서버가 게이트웨이·DNS를 공격자 주소로 내려 줌 | s19 |
| DHCP 고갈 | DHCP Starvation | | DHCP 기아 | 가짜 MAC으로 주소 풀을 소진 | s19 |
| DHCP 스누핑 | DHCP Snooping | | | 신뢰 포트에서 온 DHCP 응답만 허용 | s19 |
| 초기 비동기화 | Early Desynchronization | | | | s19 |
| 대역폭 증폭 계수 | Bandwidth Amplification Factor | BAF | | | s19 |
| 패킷 증폭 계수 | Packet Amplification Factor | PAF | | | s19 |
| 챌린지 ACK | Challenge ACK | | | | s19 |
| idle 스캔 | Idle Scan | | 좀비 스캔 | | s19 |

---
상태: 완료
담당 파일: C·P·S(위 경로)
한 일: 검수 지적 18건과 의견 3건을 모두 반영했고, qa 항목(그림 19-27 선이 글자를 가로지름, 옛 표기 3곳, 병기 누락)도 반영했다. .deep 7개를 추가하고 SVG 3개(19-3, 19-8, 19-27)를 고쳤다. 병기는 C 약 25건, P 약 9건, S 2건 추가했다. 문제 정답은 바꾸지 않았고 해설 17문항을 보강했다.
검사 결과: 태그·SVG·id 이상 없음. check_terms 누락 0, 옛 표기 0, parens 0, splits 0. 정답 분포 각 7. 그림 3개를 렌더해 겹침이 없음을 확인했다.
확인 필요: secure_redirects=0의 커널 동작, Linux SYN 쿠키 세부, 카민스키·RFC 6528 서술(모두 기억 근거). 위 "확인 필요" 절 참조.
다음 사람에게: P 411의 BCP 보류 2건은 검사기 범위 문제로 보인다. GLOSSARY 후보 8개는 메인 세션이 확정해야 한다.
