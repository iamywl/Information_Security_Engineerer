상태: 완료

# s19 네트워크 공격 — P4 Fable 재검수

담당 파일: book/reports/p4-rereview-s19.md (원고 3개는 읽기만 했다)
대상: pilgi/vol2-concepts/s19-network-attacks-concept.html(C), pilgi/vol2-concepts/s19-network-attacks-problems.html(P), pilgi/vol1-summary/s19-network-attacks.html(S)
입력: reports/s19-review.md(P3 Opus 대체 검수), s19-fix.md, k07-review.md, k19-review.md
완료 지점: C 1~9절(심화 7개 포함), P 01~36과 빠른 정답표, S 1~8절, k06·k07·k19 교차 대조까지 모두 끝났다. 남은 일 없음.
행 번호는 2026-12-08 HEAD(21c32f4) 시점 HTML 행 번호이다.

## 확인 방법

- 원문 대조(WebFetch, 오늘 확인)
  - Linux ip-sysctl(docs.kernel.org): accept_redirects(포워딩 꺼짐이면 all·인터페이스 OR, 호스트 기본 TRUE), secure_redirects(OR, 기본 TRUE), send_redirects(OR, 기본 TRUE), tcp_syncookies 기본 1, tcp_synack_retries 기본 5(마지막 재전송 31초, 포기 약 63초), icmp_echo_ignore_broadcasts 기본 1, icmp_ratelimit 기본 1000ms.
  - nmap "Port Scanning Techniques": -sS·-sN/-sF/-sX·-sA는 type 3 code 0·1·2·3·9·10·13, -sU는 code 3 = closed, 0·1·2·9·10·13 = filtered, 무응답 = open|filtered. RFC 793을 따르지 않는 시스템(Windows, 다수 Cisco 장비 등).
  - CISA(US-CERT) TA14-017A: DNS 28~54, NTP 556.9, SNMPv2 6.3, SSDP 30.8, CharGEN 358.8, Memcached 10,000~51,000. BAF 정의는 UDP 페이로드 바이트 비.
- 다시 계산해 원고와 맞은 것: PoD 20+65,528+1,000=66,548(초과 1,013), 조각 45의 끝 8140×8+408=65,528, Teardrop 1000−1480=−480, 하이재킹 그림 19-21·22(1010/5020→1025, 5050)와 P19(2012/7040/2020), 증폭 그림 19-31(50배, 1 Gbps)·P28(50배, 2 Gbps, 오답 100 Gbps=40 Mbps×2,500)·P35(75배, 15 Gbps), ifconfig 4163+256=4419, P30 ack 1051, 2^32÷2^16=65,536. 코드 블록 해설의 행 번호(C 238~242, 492~497, 656~658, 956~958, 1226~1227, 1275~1277, 1382~1383, 1406~1407)도 모두 맞다.
- 정답 분포 ①~④ 각 7. 필기 28문제 정답 유일성을 다시 보았고 복수 정답·정답 없음은 없다.
- 기억 근거로 판정한 것은 각 항목에 "(기억 근거)"로 적었다.

## 1. k06·k07·k19 Fable 검수 결과와의 대조

| 항목 | s19 현재 | 판정 |
|---|---|---|
| Memcached 응답 = IP 단편이 아니라 약 1,400바이트 UDP 데이터그램 여러 개 | C 1485·S 263에 단편 서술 없음 | 충돌 없음. 보완 1건(지적 12) |
| 증폭 배수(TA14-017A) | C 1458~1472, S 260~263 | 원문과 일치 |
| BAF = UDP 페이로드 비 | C 1476 | 원문·k19와 일치 |
| BCP 38 = RFC 2827 = Ingress | C 834·835·978·1668, P 411·586·680·911, S 235 | 모두 일치 |
| nmap ICMP 코드 0 포함 | C 224·369, P 186·239, S 288 | 일치 |
| accept_redirects all·default·인터페이스 | C 947~949·956·1722, P 451, S 118·274 | 일치 |
| **send_redirects·secure_redirects도 OR 규칙**(k07 지적 1, k06 반영본 686행은 eth0 줄 있음) | C 950~953은 all·default만 | **어긋남 → 지적 2** |
| **libpcap 무차별 모드는 PROMISC 플래그에 나타나지 않음**(k07 실행 확인, k06 1484·1617, k07 174~199 반영) | C 639·656~658·1717, P 304, S 120은 플래그만 제시. P 304는 "가장 확실하다" | **어긋남 → 지적 1** |
| arpwatch flip flop 정의 | C 774, P 776 "오락가락/번갈아" | 충돌 없음 |
| SYN flooding 커널 메시지 | C 1272·1277, P 795 (v5.4 형식, "버전에 따라 다르다" 있음) | 충돌 없음 |
| NTP `disable monitor`와 `limited` | C 1514~1515에 limited 없음 | 충돌 없음. 의견 참조 |
| 응용 계층 DoS 이름(Hulk, Hash DoS, Slow HTTP 계열), DRDoS | k07·k10·k19에는 있고 s19에는 없음 | **빠짐 → 지적 8·9** |

## 2. 지적

### 오류

1. [심각도: 오류] P 304(문제 12 관련 개념 "ifconfig, ip link의 PROMISC 플래그를 확인하는 것이 가장 확실하다"), C 639(표 "호스트 점검 … PROMISC 플래그"), C 656~658, C 1717, S 120 — 최근 리눅스에서 tcpdump 같은 libpcap 프로그램이 패킷 소켓(PACKET_MR_PROMISC)으로 켠 무차별 모드는 ifconfig·ip link의 플래그에 나타나지 않는다. 플래그에는 `ip link set eth0 promisc on`처럼 사용자가 직접 켠 것만 보인다. 그래서 스니퍼가 돌고 있어도 PROMISC가 없을 수 있고, "플래그 확인이 가장 확실하다"는 틀린 진술이다. C 658이 "패킷 캡처 프로그램을 실행한 시각과 맞춰 보면"이라고 써서 캡처 프로그램이 위 1~2행의 플래그를 만든 것처럼 읽히는 것도 같은 문제다 — 수정안: P 304를 "호스트에 직접 접근할 수 있으면 `ip -d link`의 promiscuity 값(0이 아니면 무차별 모드)과 커널 메시지(entered promiscuous mode)를 확인한다. ifconfig·ip link의 PROMISC 플래그는 사용자가 직접 켠 경우에만 보이므로 플래그가 없다고 안심할 수 없다"로 바꾼다. C 656~658 해설 끝에 같은 내용 한 문장("tcpdump가 켠 무차별 모드는 최근 리눅스에서 1~2행·6~7행의 플래그에 나타나지 않는다. `ip -d link show eth0`의 promiscuity 1과 10~11행의 커널 메시지로 확인한다")을 넣고, C 639 판정 칸을 "PROMISC 플래그 또는 promiscuity 값 > 0", C 1717·S 120의 "PROMISC"를 "PROMISC 플래그·promiscuity 값·커널 메시지"로 고친다 — 근거: k07-review.md 확인 3번(커널 6.8 실행 + net/core/dev.c dev_get_flags 소스), k06 개념편 1484·1617행, k07 개념편 174~199행(반영본). 필기 정답에는 영향 없다(문제 12 정답 ②는 그대로).

### 부정확

2. [심각도: 부정확] C 950~953(코드), C 957~958(해설 "6~7행: … 송신도 끈다") — send_redirects와 secure_redirects도 "all과 인터페이스 값 중 하나라도 1이면 켜짐"이다. 기본값이 둘 다 1이므로 all·default만 0으로 두면 이미 있는 eth0에서는 꺼지지 않는다. 바로 위 956행이 accept_redirects에 대해 설명한 것과 같은 규칙인데 4~7행에는 적용하지 않아 블록 안에서 앞뒤가 맞지 않는다 — 수정안: 코드에 `net.ipv4.conf.eth0.secure_redirects=0`, `net.ipv4.conf.eth0.send_redirects=0` 두 줄을 넣고(행 번호 해설을 "1~3행 / 4~6행 / 7~9행"으로 조정), 해설에 "secure_redirects와 send_redirects도 all과 인터페이스 값의 OR이므로 인터페이스 값까지 0으로 둔다"를 한 문장 넣는다. 코드를 늘리지 않으려면 958행을 "all·default만으로는 이미 있는 인터페이스에서 꺼지지 않으므로 인터페이스 값도 0으로 둔다(포워딩을 하지 않는 호스트는 어차피 리다이렉트를 보내지 않는다)"로 고친다. P 451의 "send_redirects=0으로 송신도 끄고"는 그대로 둬도 된다 — 근거: ip-sysctl 원문 "send_redirects for the interface will be enabled if at least one of conf/{all,interface}/send_redirects is set to TRUE", secure_redirects도 같은 문장(오늘 확인). k06 개념편 678~686행은 eth0 줄이 있다.
3. [심각도: 부정확] C 1304, 1315·1323(그림 19-29), 1418(시험 함정), 1729, S 202 — CC 공격의 헤더를 `Cache-Control: no-cache`(또는 max-age=0)로만 적었다. 국내 수험서·KISA DDoS 대응 자료는 CC 공격을 "Cache-Control 헤더에 no-store, must-revalidate를 넣은 HTTP GET Flood"로 설명하고 시험 보기도 이 두 값으로 나온다(원고 전체에 must-revalidate·no-store 0건). 수험생이 보기의 no-store, must-revalidate를 CC 공격으로 알아보지 못한다 — 수정안: C 1304 "요청에 Cache-Control: no-store, must-revalidate(또는 no-cache)를 넣어"로, 1418 "CC 공격의 핵심은 Cache-Control 헤더(no-store: 캐시 저장 금지, must-revalidate: 원 서버 재검증 강제. no-cache·max-age=0도 같은 효과)로 캐시를 우회하는 것이다"로, 그림 1315·1323과 C 1729·S 202의 "no-cache"는 "no-store, must-revalidate"로 바꾼다 — 근거: KISA DDoS 공격 대응 가이드의 CC Attack 항목(기억 근거, 원문 미확인).
4. [심각도: 부정확] C 573(표 "ARP 스푸핑(ARP Spoofing, ARP 리다이렉트)"), P 280(문제 11 ③ 해설 "ARP 스푸핑(ARP 리다이렉트)이다") — 두 이름을 동의어로 묶었다. 국내 수험서와 기출은 스위치 환경 스니핑 기법을 "스위치 재밍, ARP 스푸핑, ARP 리다이렉트, ICMP 리다이렉트, SPAN 포트 태핑"으로 따로 세고, ARP 리다이렉트를 "공격자가 자신이 라우터(게이트웨이)라고 위조 ARP 응답을 LAN에 브로드캐스트해 모든 호스트의 바깥행 트래픽을 끌어오는 것", ARP 스푸핑을 "특정 두 호스트의 ARP 캐시를 속이는 것"으로 구별해 묻는다. 원리는 같지만 동의어로 쓰면 구별 문제에서 틀린다 — 수정안: C 573 행을 둘로 나누거나 원리 칸에 "특정 호스트 쌍을 속이면 ARP 스푸핑, 공격자가 게이트웨이(라우터)인 것처럼 위조 응답을 LAN 전체에 뿌리면 ARP 리다이렉트라고 구별해 부른다(원리는 같다)"를 넣는다. P 280은 "게이트웨이를 사칭하는 ARP 스푸핑이다(이 형태를 ARP 리다이렉트라고 따로 부르기도 한다)"로 고친다. 정답 ①은 그대로다 — 근거: 국내 정보보안기사 수험서의 스위치 환경 스니핑 5분류(기억 근거).
5. [심각도: 부정확] C 1028(그림 19-22 "서로 상대의 번호가 '창 밖'이라 버리고"), C 1045(심화 "C와 S가 서로에게 보내는 ACK가 상대에게는 늘 창 밖이므로"), P 495(문제 20 ③ 해설 "양쪽이 상대의 번호를 창 밖으로 보고") — 그림의 수치로 보면 창 밖인 것은 한쪽뿐이다. S가 받는 C의 ACK(seq 1010)는 S의 RCV.NXT 1025보다 작아 창 밖이다. 그러나 C가 받는 S의 ACK(seq 5050, ack 1025)는 순서 번호가 C의 창 [5020, …) 안이고, 버려지는 이유는 확인 응답 번호 1025가 C가 아직 보내지 않은 데이터(SND.NXT 1010 초과)를 가리키기 때문이다. 표준은 두 경우 모두 "세그먼트를 버리고 ACK를 보낸다"고 정했고 그래서 스톰이 된다 — 수정안: C 1045 "S에게는 C의 순서 번호가 이미 받은 범위(창 밖)이고, C에게는 S의 확인 응답 번호가 아직 보내지 않은 데이터를 가리킨다. TCP는 두 경우 모두 그 세그먼트를 버리고 자기가 아는 올바른 번호의 ACK를 돌려주므로 …". C 1028 "서로 상대의 번호를 받아들일 수 없어 버리고", P 495 "양쪽이 상대의 번호를 받아들이지 못하고" — 근거: RFC 9293 3.10.7.4의 순서 번호 검사(창 밖 → ACK)와 ACK 검사("If the ACK acks something not yet sent (SEG.ACK > SND.NXT), then send an ACK, drop the segment")(기억 근거).
6. [심각도: 부정확] C 1497(플로 표 `(fragment)  -  203.0.113.10  -  UDP  1,480`) — 출발지 칸을 "(fragment)"로 적어 뒤 단편에는 출발지 IP도 없는 것처럼 보인다. 뒤 단편에 없는 것은 UDP 헤더(포트)뿐이고 IP 헤더의 출발지 주소는 그대로 있다. 크기도 3,542바이트 데이터그램을 MTU 1,500으로 나눈 값(1,500·1,500·582)과 맞지 않는다 — 수정안: `12:00:00  192.0.2.53  -  203.0.113.10  -  UDP(단편)  1,500`으로 바꾸고 1502행에 "뒤 단편에는 UDP 헤더가 없어 포트 칸이 비지만 출발지 IP는 남는다. 그래서 포트 53 조건만으로는 뒤 단편이 걸러지지 않는다"를 덧붙인다 — 근거: RFC 791 단편화(헤더는 조각마다 복사), k19-review.md 45행(뒤 단편에 포트가 없는 것은 DNS·CLDAP처럼 MTU를 넘는 벡터의 이야기).

### 빠진 것(판정 기준 6)

7. [심각도: 보완] C 7절(1425~1428), S 6절, P 28·35 — DRDoS(Distributed Reflection Denial of Service, 분산 반사 서비스 거부)라는 이름이 세 파일 어디에도 없다(grep 0건). 필기·실기 모두 이 이름으로 묻고 실기 k07·k10·k19와 GLOSSARY 15행은 이 표기를 쓴다 — 수정안: C 1425 정의 문단 끝에 "여러 봇이 여러 반사 서버를 이용하는 형태를 DRDoS(Distributed Reflection Denial of Service, 분산 반사 서비스 거부)라 한다. 일반 DDoS와 달리 봇이 피해자에게 직접 보내지 않고, 피해자가 보는 출발지는 정상 서버이며, 출발지 위조가 전제다"를 넣는다. C 1522 함정과 S 그림 7 캡션, P 680(문제 28 관련 개념)에도 이름을 한 번씩 넣는다 — 근거: 출제 범위 기준표 필기 26행, GLOSSARY 15행.
8. [심각도: 보완] C 6.7~6.8절, 그림 19-23(1081), S 199~205 — 이름으로 출제되는 응용 계층 DoS가 빠졌다. ① Hulk DoS(요청마다 URL 매개변수를 바꿔 캐시와 URL 임계치 차단을 피하는 GET Flood), ② Hash DoS(POST 매개변수 수천 개로 해시 테이블 충돌을 일으켜 CPU 고갈). 그리고 시험이 쓰는 이름 Slow HTTP Header DoS(= Slowloris), Slow HTTP Read DoS(= Slow Read)가 없다(Slow HTTP POST만 1342행에 있음) — 수정안: 6.7절 끝에 Hulk·Hash DoS를 두 문장씩(단서: 매 요청 다른 쿼리 문자열 / 매개변수가 비정상적으로 많은 POST. 대응: 임계치 기반 차단·매개변수 개수 제한), 6.8절 1342행과 1417행에 "Slowloris(Slow HTTP Header DoS), RUDY(Slow HTTP POST DoS), Slow Read(Slow HTTP Read DoS)"로 병기, S 표에 Hulk·Hash 한 행 — 근거: GLOSSARY 16~19행(k07에서 확정된 표기), k07-review.md 지적 11.
9. [심각도: 보완] C 1120(6.2절 "변형으로 Bonk와 Boink가 있다(교재에 따라 …)") — 두 이름의 차이가 없어 구별 문제를 풀 수 없다 — 수정안: "국내 수험서의 설명으로는 Bonk는 첫 조각 뒤의 조각들에 모두 같은 순서(오프셋) 값을 넣어 보내는 것, Boink는 처음에는 정상 순서로 보내다가 중간부터 같은 값을 반복하는 것이다. 셋 다 재조합 위치 정보를 조작한다는 점이 같다"를 넣는다 — 근거: 국내 수험서 통용 설명(기억 근거).
10. [심각도: 보완] C 2.9절(436행 "지나치게 작은 첫 조각 차단") — 단편화를 이용한 필터 우회의 이름인 Tiny Fragment 공격(첫 조각을 아주 작게 만들어 TCP 포트·플래그가 둘째 조각에 가게 함)과 Fragment Overlap 공격(둘째 조각의 오프셋을 겹치게 해 재조합 때 첫 조각의 포트를 덮어씀)이 필기 원고 전체에 없다(실기 k16·k99에만 있음). 패킷 필터링 방화벽 우회로 필기에 출제된다 — 수정안: 436행 방법 칸에 두 이름과 한 줄 설명을 넣고 대응 칸의 "재조합 후 검사"와 잇는다. 또는 s20(침입차단시스템) 쪽에 넣는다(메인 판단) — 근거: RFC 1858(기억 근거), 출제 범위 기준표 26·28행.
11. [심각도: 보완] C 1223·1227, P 582·931 — `net.ipv4.icmp_echo_ignore_broadcasts=1`을 새로 켜야 하는 설정처럼만 적었다. 현재 리눅스 커널의 기본값이 1이다 — 수정안: C 1227에 "최근 커널은 기본값이 1이다. 점검에서는 0으로 바뀌어 있지 않은지 본다"를 덧붙인다 — 근거: ip-sysctl 원문(Default: 1, 오늘 확인).
12. [심각도: 보완] C 1485(Memcached 행 "왜 응답이 큰가") — k19 검수에서 확정한 사실을 한 줄 넣으면 실기와 맞물린다 — 수정안: "응답은 IP 단편이 아니라 약 1,400바이트짜리 UDP 데이터그램 여러 개로 오고 모두 출발지 포트 11211이다(패킷 증폭 계수도 크다)" — 근거: k19-review.md 45행.

## 3. 의견(확신이 낮거나 선택 사항)

- C 1147 "자기 땅(land)으로 되돌아온다는 데서 이름이 붙었다": 통상은 1997년 공개된 공격 프로그램 land.c의 이름에서 왔다고 설명한다. 어원 문장을 지우거나 "공격 도구 land.c의 이름에서 왔다"로 바꾸는 편이 안전하다(기억 근거).
- C 1514 `restrict default kod nomodify notrap nopeer noquery`: 4.2.6 이후 kod는 limited와 함께 있어야 뜻이 있다. 관용 예시라 그대로 둬도 되지만, k19 반영본이 limited를 쓰면 "limited가 있으면 disable monitor만으로 목록 수집이 꺼지지 않고 외부 질의 차단은 noquery가 맡는다"는 k19 문장과 맞춰 한 줄 넣을 만하다.
- P 35 그림(요청 64B, 응답 4,800B): monlist 응답 패킷은 8+72n 바이트(보통 440)라 4,800은 실제 크기가 아니다. "계산용으로 정한 값"이라고 밝혔으므로 정답에는 영향이 없다.
- C 1276·P 793 "SYN_RECV 1,024개 = 백로그 큐 한도": 예시로는 무방하나 실제 한도는 listen() backlog·somaxconn·tcp_max_syn_backlog의 조합이다. 고칠 필요는 없다.
- 난이도 배분: 필기 28문제 하 5·중 14·상 9, 실기 8문제 하 1·중 4·상 3. 참고 문제집의 두 단계(중~중상, 중상~상)에 견주어 무리 없다.

## 4. 문제 36개 정답 유일성

- 필기 01~28: 정답 유일. 선지 재판정에서 뒤집힌 것 없음. 문제 18 ④(소스 라우팅 – accept_source_route=0)는 짝 자체는 맞지만 지문의 공격이 아니므로 오답이 맞다.
- 계산 문제 19·23·28·35 재계산 일치.
- 실기 29~36: 모범답안·채점 포인트에 틀린 사실 없음. 문제 32 (3)의 값 2 처리(설명하면 인정)는 ip-sysctl과 맞다.
- 해설 수정이 필요한 문제: 11(지적 4), 12(지적 1), 20(지적 5). 관련 개념 보강: 28(지적 7). 정답 번호 변경 0건.

## 5. 다른 장 영향(고치지 않음)

- k06 개념편 1484행은 PROMISC를 "나타나지 않을 수 있다"로 썼고 k07은 실행으로 확정했다. s19를 지적 1대로 고치면 세 장이 맞는다. 필기 s17 개념편 499·504·1364행(커널 메시지, chkrootkit의 PROMISC 출력)은 충돌 없다.
- send_redirects 인터페이스 줄: k06 678~686행에는 있고, k07 개념편 442~443행에는 all·default만 있다(k07-review 지적 1에서 이미 언급).
- Tiny Fragment·Fragment Overlap: 필기 vol1·vol2 전체 0건, 실기 k16·k99에만 있다. s19와 s20 중 어디에 넣을지는 메인이 정한다.
- CC 공격의 no-store, must-revalidate: 필기·실기 원고 전체 0건이다. k07에 CC 공격 서술이 있으면 같은 보강이 필요하다.

---
상태: 완료
담당 파일: book/reports/p4-rereview-s19.md
한 일: C·P·S 재판정, k06·k07·k19 검수 결과와 12항목 대조, 원문 3종(ip-sysctl, nmap, CISA TA14-017A) 재확인, 계산 10여 건과 코드 해설 행 번호 8곳 재검산. 지적 12건(오류 1, 부정확 5, 보완 6), 의견 5건
검사 결과: 오류 1건은 PROMISC 플래그 서술(P 304 "가장 확실하다" 외 C·S 4곳, k07 실행 결과와 어긋남). 부정확은 send_redirects·secure_redirects 인터페이스 값 누락, CC 공격 헤더 값, ARP 스푸핑=ARP 리다이렉트 동의어 처리, ACK 스톰의 "창 밖" 설명, 플로 표 단편 행. Memcached·증폭 배수·BCP 38은 k07·k19와 어긋나지 않는다. 정답 변경 0건
확인 필요: CC 공격의 no-store, must-revalidate(KISA 자료), ARP 리다이렉트 구별, Bonk·Boink 설명, RFC 9293 ACK 검사 문구, land.c 어원은 기억 근거이다
다음 사람에게: section-author는 지적 1~6을 먼저 반영한다(정답 번호는 건드리지 않는다). 7~10은 시험 빈출 용어이므로 분량이 허락하면 모두 넣고, 10은 s20에 둘지 메인이 정한다. S는 지적 1·3·7·8에 해당하는 칸만 고친다
