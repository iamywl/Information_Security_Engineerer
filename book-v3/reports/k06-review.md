상태: 완료

# k06 프로토콜·패킷 분석 검수 보고서

담당 파일: book/silgi/concepts/k06-protocol-analysis.html, book/silgi/problems/k06-protocol-analysis-problems.html (읽기만 함, 수정 없음)
한 일: k06-write.md의 확인 필요 13건 판정, 체크섬·덤프 전수 재계산(개념편 덤프 4개, 문제편 Q01·Q05·Q26), tcpdump 출력 형식 실측 대조, 개념편 12절·그림 23개 글자·문제 31개 사실 검토, 필기 s18 충돌 점검. 지적 14건(오류 1, 부정확 6, 보완 7) + 의견 3건.
검사 결과: 체크섬·덤프 수치는 전부 맞다. tcpdump 출력 형식은 실측과 일치한다. 고칠 곳은 윈도우 정적 ARP의 지속성, PROMISC 표시 조건, 리눅스 ping 시각 길이, Q04 채점 기준 모순, Q11 모범답안, Q28 백로그 서술이다.
확인 필요: 아래 "기억 근거로 판정한 것" 3건.
다음 사람에게: 오류 1건과 부정확 6건을 집필자가 반영하면 된다. 그림 K6-12~23의 PNG 육안 확인(글자와 선 겹침)은 이번 검수에서 하지 않았다. qa-checker가 렌더해 봐야 한다. 필기 s18 개념편에 같은 PROMISC 서술이 있으니(아래 "다른 장") 함께 판단한다.

## 검증 방법

- 체크섬: 덤프 바이트를 그대로 옮겨 파이썬으로 다시 계산했다.
- tcpdump 형식: 원고의 패킷을 pcap 파일로 직접 만들어 이 서버의 tcpdump 4.99.4(libpcap 1.10.4)로 `-r` 재생해 출력 문자열을 대조했다. 패딩 ARP, 예제 SYN, ICMP 에코, DNS 질의·응답, 플래그 조합 11종, 단편 4개, ICMP 오류 5종, Q26 프레임, Q27 스캔 흐름을 넣었다.
- dig: 이 서버의 DiG 9.18.39로 실제 질의해 출력 형식을 봤다.
- 원문 확인(WebFetch): Wireshark 3.6.0 릴리스 노트, Wireshark 표시 필터 참조(arp, ip), 커널 ip-sysctl 문서, Microsoft Learn의 arp·netsh interface 문서.
- 임시 파일: /tmp/claude-1000/k06-review/ (mk.py, mk2.py, t.pcap, t2.pcap).

## 재계산 결과 (전부 일치)

| 항목 | 원고 값 | 재계산 |
|---|---|---|
| 예제 SYN IP 체크섬 | 0x55ec (합 0x2aa11 → 0xaa13) | 일치 |
| 예제 SYN TCP 체크섬 | 0x542c (의사 헤더 포함 합 0x5abce → 0xabd3) | 일치. tcpdump도 `cksum 0x542c (correct)` |
| 체크섬 오프로드 예 `0x95d4 (incorrect -> 0x542c)` | 의사 헤더만 더한 값 | 0xc0a8+0x0a05+0xc0a8+0x0a50+0x0006+0x0028 = 0x195d3 → 0x95d4. 일치 |
| ICMP 에코 요청 체크섬 / 응답 | 0x4d3a / 0x553a | 일치. 그 패킷의 IP 체크섬 0x6b35도 일치 |
| DNS 질의 UDP 체크섬 / IP 체크섬 | 0x4189 / 0x5914 | 일치. IP 61바이트, UDP 41, DNS 33, 응답 49 일치 |
| TTL 1 감소 뒤 체크섬 | 0x56ec | 일치 |
| Q01 IP 체크섬 | 0x91d1 | 일치 |
| Q05 | 0xd7b8 (합 0x32844 → 0x2847) | 일치 |
| Q26 IP / TCP 체크섬 | 0xae9a / 0x42a0 | 일치. seq 0x6f1c39a2 = 1864120738, 포트 41392 → 23, 패딩 2바이트 일치 |
| 단편화 예 | 1480·1480·1040, 오프셋 0·185·370, 길이 1500·1500·1060 | 일치 |
| Q29 | 0~1479, 1400~2439, 겹침 80, 헤더 값 175 | 일치 |
| seq·ack 흐름(5절) | 상대값 4행 1:79 / ack 1, 9행 seq 79 / ack 314 | 일치 |
| ping 통계 | avg 9.917, mdev 0.207 | 일치 |
| dig MSG SIZE | 60 = 12+21+16+11 | 일치 |

## 확인 필요 13건 판정

1. 패딩 ARP의 `length 60: Reply … is-at …, length 46` — **맞다**(실측). 참고: `-v`를 주면 `Ethernet (len 6), IPv4 (len 4), Reply …`가 끼어든다. 원고의 ARP 예는 모두 `-v`가 없어 문제없다.
2. Xmas `[FPU]`, SYN+FIN `[FS]` — **맞다**(실측). NULL은 `[none]`, ECN SYN은 `[SEW]`로 나오는 것도 확인했다.
3. `-v`에서 단편 오프셋을 바이트로, MF를 `flags [+]`로 — **맞다**(실측: `offset 1480, flags [+]`, `offset 2960, flags [none]`).
4. `arp_accept = 0` — **맞다**(커널 ip-sysctl 문서: 표에 없는 IP의 gratuitous ARP로 새 항목을 만들지 않으며, 표에 이미 있으면 설정과 관계없이 갱신). 문서의 대상은 "gratuitous ARP"다. 원고의 "요청하지 않은 ARP"는 뜻이 조금 넓지만 틀린 진술은 아니다.
5. `netsh interface ipv4 add neighbors "이더넷" IP MAC` — **문법은 맞다**(Microsoft Learn). 다만 이어지는 "재부팅하면 사라진다"가 netsh에는 맞지 않는다 → 지적 1.
6. 윈도우 ping이 자기 주소의 "Destination host unreachable"을 Received로 센다 — **맞다(기억 근거)**. 원문은 열지 못했다. "표시할 수 있다"는 현재 표현을 유지한다.
7. Wireshark `!=` 의미 변경 버전 — **3.6.0이 맞다**(릴리스 노트: `a != b`가 항상 `!(a == b)`와 같은 뜻이 됨. 옛 의미는 `a ~= b` 또는 `a any_ne b`) → 지적 8.
8. 필드 이름 — `arp.duplicate-address-detected`, `ip.frag_offset`, `ip.flags.mf`는 **맞다**(dfref 원문). `http.response.code`, `dns.flags.rcode`, `ftp.request.command`, `tcp.flags.reset`, `tcp.analysis.retransmission`은 **맞다(기억 근거)**.
9. dig 9.18의 `;; SERVER: …#53(…) (UDP)` — **맞다**(9.18.39 실측). `MSG SIZE rcvd: 60`은 쿠키 없는 응답에서 맞다 → 의견 1.
10. `ICMP 203.0.113.10 unreachable - need to frag (mtu 1400)` — **맞다**(실측, length 556도 재현). time exceeded, udp port unreachable 줄도 일치한다.
11. nmap SYN 탐색 패킷의 특징 — **맞다(기억 근거)**. 윈도우 1024, MSS 단일 옵션, IP 길이 44, DF 없음, 출발지 포트 고정과 재시도 때 +1은 nmap 기본 SYN 스캔의 알려진 모양이다. Q27의 `[R.] seq 0, ack 1864120739`와 `[R] seq 1864120739`는 `-S` 없이도 그대로 찍힌다(실측).
12. Q28의 "SYN-RECV 1,024개 = 한도 1024" — **단순화가 지나치다** → 지적 6.
13. 그림 K6-19 — 캡션에 단순화라고 밝혔으므로 문제없다. `Flags: 0x002 (SYN)`, `74 bytes on wire` 문구는 실제 Wireshark와 같다.

## 지적

1. [심각도: 오류] 개념편 2절 L343 — 리눅스 `ip neigh … nud permanent`, 윈도우 `arp -s`, `netsh … add neighbors`를 나열한 뒤 "이 설정은 재부팅하면 사라지므로 시작 스크립트에 넣어야 한다"고 한데 묶었다. netsh로 넣은 항목은 기본값이 persistent라서 재부팅 뒤에도 남는다 — 수정안: "리눅스의 `ip neigh`·`arp -s`와 윈도우 `arp -s`로 넣은 항목은 재부팅(윈도우는 TCP/IP 재시작)하면 사라지므로 시작 스크립트에 넣는다. 윈도우 `netsh … add neighbors`는 기본 저장 방식이 persistent라서 재부팅 뒤에도 남는다(`store=active`를 주면 다음 부팅 때 사라진다)." — 근거: Microsoft Learn netsh interface 문서(`store=active|persistent`, persistent가 기본), arp 문서("-s 항목은 TCP/IP 프로토콜을 중지했다 시작하면 제거된다").
2. [심각도: 부정확] 문제편 Q21 해설 L273 — "정적 ARP 항목은 재부팅하면 사라지므로 시작 스크립트로 다시 등록해야 한다". 모범답안에 netsh를 함께 적어 놓고 일괄 단정했다 — 수정안: "`arp -s`로 넣은 항목은 재부팅하면 사라지므로 시작 스크립트로 다시 등록한다. netsh로 넣은 항목은 기본적으로 유지된다." — 근거: 지적 1과 같다.
3. [심각도: 부정확] 개념편 10절 L1477, 12절 정리("ip link의 PROMISC = 스니퍼"), 문제편 Q18(L229~) — "PROMISC 표시 = 패킷 캡처 도구가 돌고 있다"를 양방향으로 단정했다. 현행 리눅스에서 tcpdump(libpcap)는 소켓 단위(PACKET_ADD_MEMBERSHIP)로 무차별 모드를 켜며, 이때 `ip link`·`ifconfig`의 플래그에는 PROMISC가 나타나지 않는다. 플래그는 `ip link set eth0 promisc on`처럼 명시적으로 켰을 때 보인다. 따라서 "PROMISC가 없으면 스니퍼가 없다"는 성립하지 않는다 — 수정안: 본문에 한 문장 추가. "PROMISC가 보이면 무차별 모드다. 반대로 보이지 않는다고 안심할 수 없다. 최근 리눅스에서 tcpdump가 켠 무차별 모드는 이 플래그에 나타나지 않으므로 `ip -d link show eth0`의 `promiscuity` 값(1 이상)과 커널 로그(`dmesg`의 'entered promiscuous mode')를 함께 본다." Q18은 문제와 모범답안을 그대로 두고 해설에 같은 문장을 붙인다 — 근거: 커널 `dev_get_flags()`가 사용자 공간에 돌려주는 플래그에서 내부 무차별 카운트를 제외한다(기억 근거).
4. [심각도: 부정확] 개념편 4절 L637 — "리눅스 ping은 기본 56바이트를 보내며 앞 8바이트에 송신 시각을 넣는다". 8바이트는 32비트 시스템의 `struct timeval` 크기다. 64비트 리눅스에서는 16바이트다 — 수정안: "앞부분에 송신 시각(`struct timeval`, 64비트 리눅스에서 16바이트)을 넣는다" — 근거: iputils ping은 데이터 앞에 `struct timeval`을 넣는다. x86-64에서 `sizeof(struct timeval)` = 16(기억 근거).
5. [심각도: 부정확] 문제편 Q04 L69(인정 답안)와 바로 아래 채점 기준 — 인정 답안은 "185만 쓰면 0.5점", 채점 기준은 "(나) 2점(185만 쓰면 1점)"으로 서로 다르다 — 수정안: 인정 답안의 "185만 쓰면 0.5점"을 "185만 쓰면 1점"으로 맞춘다(배점 2점의 절반) — 근거: 같은 문제 안의 불일치.
6. [심각도: 부정확] 문제편 Q28 모범답안 L377과 해설 — "SYN-RECV가 1,024개로 백로그 한도 1024를 가득 채웠고". 현행 리눅스에서 리스너의 SYN 큐 한도는 `listen()` backlog(`somaxconn`으로 상한)이고, 쿠키가 꺼져 있을 때 `tcp_max_syn_backlog`는 큐가 그 값의 3/4를 넘으면 검증되지 않은 상대의 SYN을 버리는 기준으로 쓰인다. 개수가 정확히 1024에서 멈춘다는 근거가 없다. 개념편 10절의 같은 서버(nginx) LISTEN 줄은 backlog 511이라 서로 맞지도 않는다 — 수정안: 모범답안을 "SYN-RECV가 1,000개 넘게 쌓여 `tcp_max_syn_backlog`(1024) 수준에 이르렀고"로 바꾼다. 해설에 "실제 SYN 큐 한도는 `listen()` backlog와 `net.core.somaxconn`에도 묶인다. 그래서 백로그를 늘릴 때는 세 값을 함께 올린다"를 추가한다. (3) 대응의 "tcp_max_syn_backlog를 늘리고"에도 "somaxconn·응용 backlog와 함께"를 붙인다. 채점 기준의 "개수·한도"는 "대량의 SYN-RECV"로 완화한다 — 근거: 커널 ip-sysctl 문서의 tcp_max_syn_backlog 항목("somaxconn도 확인하라"), `tcp_conn_request()`의 3/4 조건(기억 근거).
7. [심각도: 부정확] 문제편 Q11 L151과 빠른 정답표 — 문제는 "SYN은 켜져 있고 ACK는 꺼진 패킷"인데 모범답안 `tcp[13] == 2`는 "SYN만 켜진 패킷"이다. ECN SYN(0xc2)과 SYN+FIN 같은 조합이 빠지므로 문제 조건에 정확히 맞는 식은 지금 인정 답안으로 내려가 있는 마스크 식이다 — 수정안: 모범답안을 `'tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn'`(같은 뜻 `'tcp[13] & 0x12 == 0x02'`)로 올리고 `tcp[13] == 2`는 인정 답안(만점)으로 내린다. 빠른 정답표 11번도 맞춘다. 문제를 그대로 두려면 지문을 "SYN 플래그 하나만 켜진 패킷"으로 바꾼다 — 근거: 개념편 7절 .trap이 이미 "`tcp[13] == 2`는 ECN을 켠 SYN을 빠뜨린다"고 설명한다. 해설과 모범답안의 우선순위가 뒤집혀 있다.
8. [심각도: 보완] 개념편 8절 L1248 — "최근 버전은 뜻을 바꿨지만" — 수정안: "3.6부터는 `a != b`가 `!(a == b)`와 같은 뜻으로 바뀌었지만" — 근거: Wireshark 3.6.0 릴리스 노트.
9. [심각도: 보완] 개념편 8절 대조 표 "SYN만" 행 — 캡처 필터 `tcp[13] == 2`와 표시 필터 `tcp.flags.syn == 1 && tcp.flags.ack == 0`은 같은 조건이 아니다(뒤쪽은 SYN+FIN, ECN SYN도 잡는다) — 수정안: 캡처 필터 칸을 `tcp[13] & 0x12 == 0x02`로 바꾸거나, 표시 필터 칸을 `tcp.flags == 0x002`로 바꿔 양쪽 뜻을 맞춘다 — 근거: 두 식의 진리값 비교.
10. [심각도: 보완] 개념편 7절 옵션 표 L1077 — "`-n`, `-nn` 주소(와 포트)를 이름으로 바꾸지 않음". 필기 s18 12절은 "현행 매뉴얼에서는 `-n` 하나로 포트도 숫자, 옛 버전·교재는 `-n` 주소·`-nn` 포트까지로 구분, 시험은 그 구분으로 답한다"로 정리했다 — 수정안: 같은 문장을 옮겨 적는다 — 근거: tcpdump 4.99.4 man("-n Don't convert addresses (i.e., host addresses, port numbers, etc.) to names"), 필기 s18 개념편 tcpdump 옵션 표.
11. [심각도: 보완] 개념편 6절 DNS 덤프 설명 — 응답 줄 `6699 1/0/0 www.example.com. A 203.0.113.80 (49)`는 `-v`일 때의 모양이다. `-v`가 없으면 이름이 빠져 `6699 1/0/0 A 203.0.113.80 (49)`로 찍힌다. 시험 지문은 대개 뒤쪽이다 — 수정안: 해설 목록에 "`-v` 없이는 응답 줄에 이름이 빠진다"를 한 줄 추가 — 근거: tcpdump 4.99.4 실측.
12. [심각도: 보완] 개념편 2절 GARP 문단, 문제편 Q03 — 정의를 "송신자 IP와 대상 IP가 같은 ARP"로만 적었다. 요청형(대상 MAC 0, 브로드캐스트)과 응답형 두 가지가 있다는 점이 빠졌다. Q31의 위조 응답은 송신자 IP ≠ 대상 IP이므로 GARP가 아니라 "요청받지 않은 응답"이다. Q03 인정 답안의 "요청받지 않은 ARP"는 이 둘을 섞는다 — 수정안: 2절에 "GARP는 요청형과 응답형이 모두 쓰이며 보통 브로드캐스트로 보낸다. ARP 스푸핑 도구가 보내는 유니캐스트 위조 응답은 GARP와 형식이 다르다"를 추가. Q03 인정 답안에서 "요청받지 않은 ARP"를 뺀다(또는 0.5점으로 낮춘다) — 근거: RFC 5227(ARP 알림은 송신자 IP = 대상 IP인 요청), 커널 문서의 gratuitous ARP 정의.
13. [심각도: 보완] 개념편 10절 — 기준표 SECTION 04의 "네트워크 관리 명령어"에 비추어 윈도우 `ipconfig /all`, `ipconfig /displaydns`, `ipconfig /flushdns`가 없다. `ifconfig`, `route -n`, `route print`는 이름만 나온다. 실기 단답에 DNS 캐시 확인·삭제 명령이 나온다 — 수정안: "인터페이스와 경로" 소절에 윈도우 `ipconfig /all`(MAC·DHCP·DNS 서버), `/displaydns`, `/flushdns`를 3~4줄로 추가. 11절 hosts 파일 변조 설명과 잇는다 — 근거: 출제 범위 기준표 실기 SECTION 04.
14. [심각도: 보완] 개념편 10절 `ss -tanp` 설명 — SYN-RECV 줄에 프로세스가 없는 이유(아직 accept 전이라 소켓이 프로세스에 속하지 않는다)와 TIME-WAIT 줄에 프로세스가 없는 이유를 한 줄로 밝히면 출력이 불완전해 보이지 않는다 — 수정안: "SYN-RECV·TIME-WAIT 줄은 응용에 넘어가기 전이거나 이미 닫힌 소켓이라 프로세스 칸이 비어 있다" 추가 — 근거: 출력 예 L1399 블록의 빈 칸.

## 의견 (확신이 낮거나 선택 사항)

1. 개념편 11절 dig 출력 — dig 9.18은 기본으로 DNS 쿠키를 보낸다. 쿠키를 지원하는 서버(BIND 9.11 이상 등)라면 OPT 영역에 `; COOKIE: …` 줄이 생기고 크기가 28바이트 늘어 88이 된다. 지금 출력은 쿠키를 돌려주지 않는 리졸버로 보면 맞다. `MSG SIZE` 설명 끝에 "서버가 쿠키를 돌려주면 그만큼 커진다"를 덧붙일지 판단하면 된다.
2. 문제편 Q29 — 80바이트 겹침은 "겹치는 단편" 일반형이다. 고전 Teardrop은 둘째 단편이 첫 단편 안에 완전히 들어가 길이 계산이 음수가 되는 경우다. 모범답안이 "Teardrop(단편 겹침) 계열"이라고 썼으므로 틀리지 않지만, 해설에 이 차이를 한 줄 넣으면 k07과 연결하기 좋다.
3. 개념편 분량(154KB)은 실기 기준(60~120KB)을 넘는다. 사실 검수 범위 밖이라 판정하지 않는다. 줄인다면 집필자 제안(8절 표 통합)이 내용 손실이 적다.

## 필기 s18과의 충돌

- ISN: k06 5절 "운영체제는 이 값을 예측하기 어렵게 고른다"는 s18 6절(예측 불가, 시계 + 해시)과 충돌 없다.
- TCP 플래그·예약 비트: k06 "플래그 8개, 예약 4비트"와 s18 "옛 교재는 플래그 6·예약 6" 설명이 일치한다.
- tcpdump `-n`: 내용 충돌은 없으나 k06 쪽 서술이 덜 구체적이다(지적 10).
- TTL 초기값, 단편화 예(1480 = 8 × 185), ICMP 오류 규칙, TIME_WAIT·CLOSE_WAIT, 윈도우 502 × 128 = 64,256: 일치.
- 필기 정정 후보: 아래 한 건.

## 다른 장 (고치지 않음, 위치만)

- book/pilgi/vol2-concepts/s18-network-basics-concept.html 12절 "인터페이스 정보와 무차별 모드" — "PROMISC: … 스니퍼(tcpdump 등)가 돌고 있다는 신호다"가 지적 3과 같은 단정이다. 요약본 book/pilgi/vol1-summary/s18-network-basics.html의 "ifconfig(PROMISC)"는 그대로 둬도 된다. 필기 시험의 통용 답은 "PROMISC = 스니퍼 의심"이므로 본문 단정은 유지하고 "최근 리눅스에서는 플래그에 안 보일 수 있다"는 주의 한 줄만 더하면 된다.
- s18 9절 "정적 항목 등록: 리눅스 arp -s"는 리눅스만 말하므로 지적 1과 충돌하지 않는다.

## 기억 근거로 판정한 것

- 윈도우 ping의 "Destination host unreachable"을 Received로 세는 동작(확인 필요 6).
- Wireshark 필드 `http.response.code`, `dns.flags.rcode`, `ftp.request.command`(확인 필요 8의 일부).
- 리눅스에서 libpcap이 켠 무차별 모드가 인터페이스 플래그에 나타나지 않는다는 것(지적 3), iputils ping의 시각 16바이트(지적 4), `tcp_conn_request()`의 3/4 조건(지적 6). 루트 권한이 없어 실측하지 못했다.

## GLOSSARY 추가 후보

k06-write.md의 17행은 이번 검수에서 확정하지 않았다(GLOSSARY 검수 작업이 아님). 눈에 띈 것만 적는다. "네트워크 바이트 순서"의 이칭에 "빅 엔디언"을 넣으면 안 된다(동의어가 아니라 그 순서의 내용이다. 행을 나눈다). "데이터 오프셋"의 이칭 "TCP 헤더 길이"도 동의어가 아니라 풀이이므로 비고로 옮긴다.

상태: 완료
담당 파일: book/reports/k06-review.md (원고 두 파일은 읽기만 함)
한 일: 확인 필요 13건 판정(맞음 11, 문구 수정 필요 2), 체크섬·덤프 전수 재계산(불일치 0), 지적 14건(오류 1, 부정확 6, 보완 7), 의견 3건
검사 결과: 수치·덤프·tcpdump 형식은 모두 맞다. 윈도우 netsh 정적 ARP 지속성 1건이 오류다.
확인 필요: 기억 근거 판정 3묶음(위 절). 루트 권한이 있는 환경에서 PROMISC 플래그 동작을 실측하면 확정된다.
다음 사람에게: 집필자는 지적 1~7을 반영한다. qa-checker는 그림 K6-12~23을 PNG로 렌더해 본다. 필기 s18 12절 PROMISC 주의 한 줄 추가 여부는 메인이 정한다.
