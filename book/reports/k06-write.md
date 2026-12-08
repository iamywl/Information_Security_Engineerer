상태: 완료

# k06 protocol-analysis 신규 집필 보고서

담당 파일: book/silgi/concepts/k06-protocol-analysis.html, book/silgi/problems/k06-protocol-analysis-problems.html
한 일: 개념(실습)편 12절(154KB, 그림 23개, .deep 6개, .tip 8개, .trap 10개). 문제편 31문제(57KB): 단답 18, 서술 7, 실무 6. 모든 문제에 모범답안, 인정 답안, 채점 기준(부분 점수), 해설을 달았다. 빠른 정답표 포함. 원어 병기는 개념편 약 120건, 문제편 해설 약 60건이다.
검사 결과: 두 파일 모두 태그 짝 이상 없음, id 중복 0, 문서 안 앵커 누락 0. SVG 23개 모두 XML 파싱과 rsvg-convert 렌더에 성공했다. check_terms는 누락 0, 옛 표기 0, 보류 1(ESP: 표 안 프로토콜 번호 목록에 먼저 나오고 다음 절 심화 상자에서 병기). --parens 0, --splits 0.
확인 필요: 아래 "확인 필요" 절 13건. 모두 도구 출력 형식이나 구현 세부이며, 원고에는 단정을 피하거나 "단순화"라고 밝혀 두었다.
다음 사람에게: 개념편이 실기 분량 기준(60~120KB)을 넘는다. 줄인다면 8절(Wireshark) 표 두 개를 하나로 합치거나 9절 ping 옵션 표를 빼는 것이 손실이 가장 적다. 그림 12~23은 PNG로 직접 보지 못했으니(아래 참고) 검수 때 렌더해 겹침을 확인해 달라.

## 작업 방식과 제약
- 1~4절은 scratchpad의 생성 스크립트로 만들었다. 덤프·체크섬은 바이트를 조립해 계산하고 assert로 확인했다. 작업 도중 scratchpad가 회수되어(환경 통지) 5절부터는 파일을 만들지 않는 표준입력 파이썬으로 HTML 끝에 덧붙였다. 이제 HTML 파일 자체가 원본이다.
- 그림 1~11은 PNG로 렌더해 눈으로 확인하고 고쳤다. 12~23은 scratchpad를 쓸 수 없어 PNG를 볼 수 없었다. 대신 rsvg 렌더 성공 여부와 글자 상자 추정 검사(캔버스 이탈, 글자끼리 겹침)를 돌렸고 이상은 0건이다. 글자와 선이 겹치는지는 검사하지 못했다. 그림 21(traceroute)과 23(DNS)은 좌표 계산으로 확인해 고쳤다.

## 개념편 구성
1 계층과 오프셋(74바이트 SYN 프레임 오프셋 지도) · 2 이더넷·ARP·RARP·GARP·ARP 캐시 · 3 IPv4 헤더(필드 표, 체크섬 계산, 플래그·오프셋 분해, 단편화) · 4 ICMP(유형·코드 표, 에코 덤프, 오류 메시지 구조, sysctl) · 5 TCP(헤더, 플래그 바이트, 옵션 디코딩, seq·ack 계산, 의사 헤더) · 6 UDP·DNS 질의 덤프 · 7 tcpdump·BPF(옵션 표, 바이트 오프셋 필터) · 8 Wireshark(캡처·표시 필터 대조, 표시 필터 11개, 분석 메뉴) · 9 ping·traceroute(리눅스·윈도우 출력) · 10 netstat·ss·ip(상태 판단, 리버스 셸 흔적) · 11 nslookup·dig(플래그, AXFR) · 12 정리.
- 예제 패킷 하나(192.168.10.5:51514 → 192.168.10.80:80 SYN)를 1·3·5·8절이 함께 쓴다. 검산값: IP 체크섬 0x55ec(합 0x2aa11 → 0xaa13), TCP 체크섬 0x542c(의사 헤더 포함 합 0x5abce → 0xabd3), ICMP 에코 0x4d3a(응답이면 0x553a), DNS 질의 UDP 체크섬 0x4189, DNS 메시지 33바이트, 응답 49바이트, dig MSG SIZE 60.
- 필기 연결: s18의 #s1·#s2·#s3·#s6·#s7·#s8·#s9·#s12, s22로 링크했다. 실기 연결: k07(공격 판별), k10(DNS), k18(침해사고).
- 그림 번호는 다른 실기 장(K7-1, K10-1)과 같이 "그림 K6-n"으로 했다. 문제편에는 그림이 없고, 덤프·출력은 `<pre>`로 넣었다.

## 문제편
- 난이도: 하 9, 중 17, 상 5. 빈출 태그 10개.
- 직접 계산한 값: Q01 헤더(체크섬 0x91d1), Q05 체크섬 0xd7b8(합 0x32844 → 0x2847), Q26 프레임 60바이트(IP 체크섬 0xae9a, TCP 체크섬 0x42a0, 패딩 2바이트), Q29 단편 겹침 1400~1479 = 80바이트.
- 다 쓴 뒤 31문제를 모두 다시 풀어 답이 하나로 정해지는지 확인했다. Q11은 `tcp[13] == 2`를 모범답안으로 두고, ECN까지 고려한 `tcp[13] & 0x12 == 0x02`도 정답으로 인정했다.

## 확인 필요
1. tcpdump가 패딩이 붙은 ARP 응답(프레임 60바이트)을 `… length 60: Reply … is-at …, length 46`으로 찍는다는 것(뒤 length가 패딩 포함 46) — 개념편 2절 pre와 해설, 문제편 Q31.
2. tcpdump TCP 플래그 표기 순서(F S R P . U E W)에 따라 Xmas가 `[FPU]`, SYN+FIN이 `[FS]`로 나온다는 것 — 개념편 그림 K6-13.
3. tcpdump `-v`가 단편 오프셋을 바이트로 바꿔 찍고 MF를 `flags [+]`로 표시한다는 것 — 개념편 3절, 문제편 Q29.
4. 리눅스 `arp_accept = 0`에서 요청하지 않은 ARP로 새 항목은 만들지 않고 기존 항목은 갱신한다는 것 — 개념편 2절 .deep.
5. 최신 윈도우에서 `arp -s`가 거부될 때 쓰는 `netsh interface ipv4 add neighbors "이더넷" IP MAC` 문법 — 개념편 2절.
6. 윈도우 ping이 자기 주소에서 온 "Destination host unreachable"을 받음으로 세어 손실 0%가 될 수 있다는 것 — 개념편 9절 표.
7. Wireshark `!=` 연산자의 의미가 바뀐 버전(3.6으로 기억). 원고에는 "최근 버전"이라고만 썼다 — 개념편 8절 .trap.
8. Wireshark 필드 이름 `arp.duplicate-address-detected`, `http.response.code`, `dns.flags.rcode`, `ftp.request.command`, `ip.frag_offset` — 개념편 8절 표.
9. dig 9.18의 `;; SERVER: …#53(…) (UDP)` 형식, 그리고 응답에 DNS 쿠키가 없다고 보고 계산한 `MSG SIZE rcvd: 60` — 개념편 11절.
10. tcpdump의 ICMP 단편화 필요 줄 형식 `ICMP 203.0.113.10 unreachable - need to frag (mtu 1400)` — 개념편 4절.
11. nmap SYN 탐색 패킷의 특징(윈도우 1024, MSS 옵션 하나, 헤더 24바이트, DF 없음) — 문제편 Q26 해설의 근거.
12. Q28의 "SYN-RECV 1,024개 = tcp_max_syn_backlog 1024에 도달"은 단순화다. 실제 SYN 큐 한도는 listen() backlog와 somaxconn에도 영향을 받는다 — 문제편 Q28.
13. 그림 K6-19(Wireshark 화면)는 단순화한 그림이다(캡션에 밝힘). Info 열 문구는 버전마다 다르다.

## GLOSSARY 추가 후보
| 한글 | 원어 | 약어 | 이칭 | 비고 |
|---|---|---|---|---|
| 이더타입 | EtherType | | 이더넷 유형 | k06 |
| BPF | Berkeley Packet Filter | BPF | | k06 |
| 캡처 필터 | Capture Filter | | | k06 |
| 표시 필터 | Display Filter | | 디스플레이 필터 | k06 |
| 1의 보수 합 | One's Complement Sum | | | k06 |
| 네트워크 바이트 순서 | Network Byte Order | | 빅 엔디언 | k06 |
| 빅 엔디언 / 리틀 엔디언 | Big-endian / Little-endian | | | k06 |
| 니블 | Nibble | | | 4비트 |
| RTT | Round-Trip Time | RTT | 왕복 시간 | k06 |
| 데이터 오프셋 | Data Offset | | TCP 헤더 길이 | k06 |
| 긴급 포인터 | Urgent Pointer | | | k06 |
| SACK | Selective Acknowledgment | SACK | 선택적 확인 응답 | k06 |
| 경로 MTU 탐색 | Path MTU Discovery | PMTUD | | k06 |
| 매개변수 문제 | Parameter Problem | | | ICMP 유형 12 |
| 체크섬 오프로드 | Checksum Offload | | | k06 |
| CWR / ECE | Congestion Window Reduced / ECN-Echo | CWR / ECE | | TCP 플래그 |
| BOOTP | Bootstrap Protocol | BOOTP | | 도구가 Bootstrap Protocol로 인식하므로 이미 있을 수 있음 |

## 필기 정정 후보
- 없음. 필기 s18의 12절 tcpdump 표와 겹치지 않게 실기편은 바이트 오프셋 필터, 캡처·표시 필터 대조, 체크섬 계산에 집중했다.

## style.css
- 부족한 점 없음. 기존 클래스(t-m, t-sk, t-sb, ln-bad-dash 등)만 썼다.
