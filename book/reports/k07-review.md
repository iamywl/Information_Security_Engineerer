상태: 완료

# k07 network-attack-analysis 검수 보고서

담당 파일: book/reports/k07-review.md (원고는 고치지 않음)
대상: book/silgi/concepts/k07-network-attack-analysis.html(이하 C), book/silgi/problems/k07-network-attack-analysis-problems.html(이하 P). 줄 번호는 원고 HTML 줄 번호.

## 완료 지점
- 집필 보고서의 확인 필요 9건 판정 완료(실행 3건, 원문 소스 5건, 기억 근거 3건 — 아래 표).
- 개념편 1~12절, 문제 01~32 전부 검토·재계산 완료. 남은 일 없음.

## 검증 방법
- 실행: 이 장비(커널 6.8.0, tcpdump 4.99.4 / libpcap 1.10.4)에서 격리된 네트워크 네임스페이스(`unshare -n`) 안에 dummy 인터페이스를 만들어 시험했다. 호스트 인터페이스는 건드리지 않았다. nmap·arpwatch·arpspoof·ifconfig는 설치되어 있지 않아 실행하지 못했다.
- 원문: 리눅스 커널 소스 v5.4·v6.8(net/core/dev.c, net/ipv4/tcp_input.c), dsniff arpspoof.c, arpwatch 2.1a15(db.c·util.c, Debian 소스), nmap scan_engine_raw.cc·scan_engine.h(master).
- 교차 대조: 필기 s19 반영본(BCP 38, nmap ICMP 코드, accept_redirects·secure_redirects), k06 반영본(PROMISC 완화).

## 1. 집필자 "확인 필요" 9건 판정

| # | 항목 | 판정 | 근거 |
|---|---|---|---|
| 1 | 커널 무차별 모드 메시지 | 맞음. 본문 예시 `device eth0 entered promiscuous mode`는 구형(v5.4 dev.c 7673행 `pr_info("device %s %s promiscuous mode\n")`), 6.8 실측은 `dum0: entered promiscuous mode`. C 176의 "버전에 따라 다르다" 설명과 일치 | 실행 + 소스 |
| 1' | SYN flooding 메시지 | 본문 예시는 v5.4 형식과 글자까지 일치(`%s: Possible SYN flooding on port %d. %s.  Check SNMP counters.`). v6.8은 `Possible SYN flooding on port %pI4:%u. %s.`로 주소가 붙고 "Check SNMP counters"가 없다. 보완 지적 12 참조 | 소스 v5.4·v6.8 |
| 2 | auditd ANOM_PROMISCUOUS 필드 | 맞음. v6.8 dev.c 8445행 `"dev=%s prom=%d old_prom=%d auid=%u uid=%u gid=%u ses=%u"`, prom 값은 `dev->flags & IFF_PROMISC`이므로 256. 두 경로(플래그·패킷 소켓) 모두 기록된다 | 소스 |
| 3 | libpcap 무차별 모드와 PROMISC 플래그 | 맞음(확정). tcpdump 실행 중 `ip -d link`는 플래그에 PROMISC 없이 `promiscuity 1`, `ip link set promisc on`은 플래그 PROMISC + `promiscuity 1`. dev_get_flags()가 dev->flags의 IFF_PROMISC를 지우고 gflags 것만 돌려준다(dev.c 8585~8595행). k06에서 "기억 근거"로 남긴 판정도 이것으로 확정된다. "나타나지 않을 수 있다"를 "나타나지 않는다"로 써도 된다 | 실행 + 소스 |
| 4 | arpwatch syslog 형식 | 맞음. util.c dosyslog: `"%s %s %s %s"` = 제목, IP, `새MAC (옛MAC)`, 인터페이스. 제목 문자열 "changed ethernet address"·"flip flop"·"new station" 일치. 2.1a15의 e2str은 앞자리 0을 생략한다(3.x는 0을 채우는 옵션이 있다 — 기억 근거). 단 flip flop의 뜻은 지적 6 참조 | 소스 |
| 4' | arpspoof 출력 형식 | 맞음. arpspoof.c 69~82행: `ether_ntoa(sha) ether_ntoa(tha) 0806 42: arp reply IP is-at ether_ntoa(sha)`. ether_ntoa가 앞자리 0을 생략 | 소스 |
| 5 | tcpdump ip-proto-1 | 맞음. lo(MTU 1500)에서 `ping -s 4000` 실측: 첫 단편만 `ICMP echo request … length 1480`, 뒤 단편은 `ip-proto-1`, -v에서 `offset 1480, flags [+], proto ICMP (1), length 1500` 형식. C 806~812·P Q14 출력 형식과 일치 | 실행 |
| 6 | nmap "Not shown: N closed tcp ports (reset)", 재전송 프로브 | 맞음. 재전송 시 출발지 포트 = 기준 포트 + 시도 번호, seq = seqmask XOR (시도 번호를 두 번 겹친 값). P Q28의 61221→61222, 377120901→377186436(XOR 0x00010001)은 구버전 부호화와 정확히 맞는다. master는 tryno가 isPing 비트와 합쳐져 증가폭이 2일 수 있으나 "포트와 seq가 바뀐다"는 서술은 그대로 성립. "(reset)" 표기는 기억 근거(7.92부터) | 소스 + 기억 |
| 7 | 아파치 408 기록 | 맞음(기억 근거: mod_reqtimeout 문서 — 시간 초과 시 408). "경우가 많다" 완화 유지 | 기억 |
| 8 | 리눅스 ICMP 오류 속도 제한 | 맞음(기억 근거: icmp_ratelimit 기본 1000ms, 목적지별 토큰 버킷. nmap 문서의 "초당 1개"와 같다). 현재 표현 유지 | 기억 |
| 9 | SYN/ACK 재전송 63초 | 맞음. 초기 RTO 1초, 2배 증가, tcp_synack_retries 5 → 마지막 재전송 31초 시점, 포기 63초(커널 문서 ip-sysctl의 tcp_synack_retries 설명과 같음 — 기억 근거). retries 2 → 7초, 3 → 15초도 맞다 | 계산 + 기억 |

## 2. 지적 사항

### 오류
1. [심각도: 오류] C 436~442(4.2절 sysctl), C 1326(11절 묶음), C 480·1370(답안 골격·정리표), P Q08 해설(135행) — `net.ipv4.conf.all.accept_redirects = 0`과 `default`만으로 "리다이렉트를 받아들이지 않는다"고 썼다. 포워딩을 하지 않는 호스트는 all과 인터페이스 값 중 하나라도 1이면 받는다(OR). default는 새로 생길 인터페이스의 초깃값일 뿐이라 이미 있는 eth0의 1은 그대로 남는다 — 수정안: 4.2절 pre에 `net.ipv4.conf.eth0.accept_redirects = 0`(쓰는 인터페이스마다) 한 줄을 추가하고 해설을 "호스트는 all과 인터페이스 값 중 하나라도 1이면 받으므로 all·default·각 인터페이스를 모두 0으로 둔다"로 고친다. 11절 묶음에도 default·인터페이스 줄을 넣거나 주석으로 가리킨다. Q08 해설은 "all과 각 인터페이스의 accept_redirects를 모두 0"으로. C 408 심화의 "결합 규칙이 항목마다 다르다"에 이 규칙을 명시한다 — 근거: 커널 문서 ip-sysctl의 accept_redirects 항목(기억 근거), 필기 s19 반영본 C 946~956(같은 오류를 s19 검수에서 고쳐 eth0 줄을 넣음). send_redirects도 all과 인터페이스의 OR이므로 같은 방식으로 적는다.
2. [심각도: 오류] C 214 — "1행 목적지 09:31:…, 2행 목적지 61:b2:…"에서 61:b2:9f:14:e0:4c는 2행이 아니라 4행의 목적지다(2행 목적지는 4e:c8:…로 첫 바이트 짝수) — 수정안: "1행 목적지 09:31:…, 4행 목적지 61:b2:…" — 근거: C 206~210 덤프.

### 부정확
3. [심각도: 부정확] C 1270(주체별 대응 표), P Q25 모범답안(401행) — BCP 38을 "자기 망에서 나가는 위조 출발지 차단 … Egress 필터링, uRPF"로만 적어 s19 반영본과 방향 표기가 어긋난다 — 수정안: C 1270 "예" 칸을 "Ingress 필터링(BCP 38 = RFC 2827 'Network Ingress Filtering': ISP가 고객망에서 들어오는 패킷의 출발지 검사)·uRPF. 고객망 쪽에서 보면 같은 필터가 Egress"로, P 401은 "(출발지 검증: ISP 쪽 Ingress 필터링[BCP 38], 자기 망 쪽 Egress 필터링, uRPF)"로 고치고 둘 다 인정 답안으로 둔다 — 근거: RFC 2827 제목, s19-fix.md 8번, s19 개념편 "BCP 38 = RFC 2827(ingress 필터링)".
4. [심각도: 부정확] C 665(그림 K7-13 캡션), P Q13 해설(211행) — filtered로 읽는 ICMP 유형 3의 코드를 "1·2·9·10·13 등"으로 적어 코드 0이 빠졌다. s19 반영본은 "0·1·2·9·10·13"(TCP는 "0·1·2·3·9·10·13") — 수정안: "코드 0·1·2·9·10·13"으로 통일 — 근거: nmap 문서 포트 스캔 기법 표, s19-review.md의 "코드 0 누락" 지적과 반영본.
5. [심각도: 부정확] C 443 — "secure_redirects … 1이면 기본 게이트웨이 목록에 있는 라우터가 **보낸 것**만 받아들이는데"는 틀렸다. 검사 대상은 보낸 쪽이 아니라 리다이렉트가 **가리키는 새 게이트웨이**다 — 수정안: "1이면 리다이렉트가 안내하는 새 게이트웨이가 기본 게이트웨이 목록에 있을 때만 받는다. 보낸 쪽을 검사하는 것이 아니고, accept_redirects를 껐다면 효과가 없다. 점검 항목은 함께 0을 요구한다" — 근거: 커널 문서 "Accept ICMP redirect messages only to gateways listed in the interface's current gateway list"(기억 근거), s19 반영본 C 957.
6. [심각도: 부정확] C 334, P Q05 문제 문장(90행) — flip flop을 "짧은 시간에/짧은 시간 안에 옛 MAC으로 되돌아갔다"로 정의했다. arpwatch는 시간과 관계없이 "가장 최근 MAC에서 두 번째로 최근 MAC으로 바뀌면" flip flop을 낸다(시간 조건 FLIPFLOP_DELTA는 DECnet 주소 억제에만 쓰인다) — 수정안: "짧은 시간에"를 지우고 "직전의 옛 MAC(두 번째로 최근에 본 MAC)으로 되돌아갔을 때" — 근거: arpwatch 2.1a15 db.c 130~150행, 매뉴얼 설명.
7. [심각도: 부정확] C 1003·1009 — SYN Flood 증거로 든 `times the listen queue of a socket overflowed`(ListenOverflows)는 완성 연결(accept) 대기열이 넘친 횟수다. 반개방 대기열이 차서 쿠키로 넘어간 횟수는 TCPReqQFullDoCookies, 버린 횟수는 TCPReqQFullDrop이고, `SYNs to LISTEN sockets dropped`(ListenDrops)는 모든 사유의 합이다. 쿠키가 켜져 "Sending cookies"가 찍힌 상황에서 두 값이 같은 5032인 것도 설명되지 않는다 — 수정안: 1003~1004행을 `TCPReqQFullDoCookies: 48213`(netstat -s의 TcpExt 줄)로 바꾸거나, 1009행 해설에 "listen queue overflowed는 완성 연결 대기열 기준이며 순수 SYN Flood에서는 거의 늘지 않는다. 반개방 쪽은 TCPReqQFullDoCookies·TCPReqQFullDrop으로 본다"를 넣는다. P Q30(쿠키 0, SYNs dropped)은 그대로 맞다 — 근거: v5.4·v6.8 tcp_input.c tcp_syn_flood_action(LINUX_MIB_TCPREQQFULLDOCOOKIES / TCPREQQFULLDROP).
8. [심각도: 부정확] C 1250~1254·1259 — 플로 표의 수치가 서로 맞지 않는다. 출발지 1,600여 곳이 각 약 4,000 패킷/초(첫 단편)를 보내면 응답은 초당 약 650만 개이고, 3,000바이트 응답 하나에 뒤 단편이 2개(1,500 + 40바이트)이므로 "(단편)" 행은 약 1,300만 패킷/초여야 한다. 본문은 812,300이다. 1259행은 같은 것을 "수천 곳"이라 했다 — 수정안: "출발지 200여 곳", (단편) 행 "1,620,000 / 1.25G", 1259행 "수백 곳"으로 고치면 합계가 약 19.7 Gbps로 그림 K7-22의 20 Gbps와도 맞는다(검산: 응답 810,000개/초 × 3,040바이트 × 8). 단편 행의 평균 크기 약 770바이트는 지금도 맞다 — 근거: 직접 계산.
9. [심각도: 부정확] P Q32 지문(562~565행) — "출발지 약 1,400곳, 합계 약 12 Gbps"가 표의 값과 맞지 않는다. 9,800 패킷/초 × 468바이트 × 8 = 36.7 Mbps, × 1,400곳 = 약 51 Gbps — 수정안: 패킷/초를 2,300·2,280·2,310으로 낮추거나(2,300 × 468 × 8 × 1,400 ≈ 12.1 Gbps) 출발지를 "약 330곳"으로 줄인다. (3)의 200.0배·100배 계산과 정답은 영향 없다 — 근거: 직접 계산.
10. [심각도: 부정확] P Q04 해설(84행) — "포트 보안은 액세스 포트에서만 켤 수 있으므로"는 지나치다. 정적 트렁크 포트에도 걸 수 있고, 거부되는 것은 동적(DTP 협상) 포트다. 개념편 C 254는 바르게 썼다 — 수정안: "동적(협상) 상태의 포트에는 걸 수 없으므로 switchport mode access로 고정한다" — 근거: Cisco 포트 보안 설정 지침(기억 근거), C 254와의 불일치.

### 보완
11. [심각도: 보완] C 9절·P Q26 — 실기 수험서와 기출에서 이름으로 묻는 응용 계층 DoS가 빠졌다: Hulk DoS(URL 매개변수를 매번 바꿔 캐시·임계치 차단을 피하는 GET Flood. C 1096의 `/?r=4821`이 같은 수법인데 설명이 없다), Hash DoS(POST 매개변수의 해시 충돌로 CPU 고갈), 그리고 통용 명칭 Slow HTTP Header DoS(= Slowloris)·Slow HTTP POST DoS(= RUDY)·Slow HTTP Read DoS — 수정안: 9.1에 Hulk·Hash DoS를 두세 문장씩(흔적: 매 요청 다른 쿼리 문자열 / 매개변수 수천 개의 POST, 대응: 매개변수 개수 제한·임계치), 9.2·9.3 제목 옆과 P Q26 인정 답안에 Slow HTTP 계열 이름을 병기 — 근거: 출제 범위 기준표 실기 SECTION 04 DoS·DDoS, 필기 s19는 "Slow HTTP POST"를 쓰는데 k07에는 없다(grep 0건).
12. [심각도: 보완] C 998·1008, P Q30 해설(527행) — 최근 커널(6.8 확인)은 `TCP: request_sock_TCP: Possible SYN flooding on port 192.168.10.20:80. Sending cookies.`처럼 주소가 붙고 "Check SNMP counters"가 없다. 쿠키가 꺼져 있으면 같은 줄이 "Dropping request."로 끝난다 — 수정안: C 1008에 두 사실을 한 문장으로 추가하고, Q30(쿠키 0 상황) 해설에 "지금 상태에서는 … Dropping request. 가 남는다"를 덧붙인다 — 근거: v6.8 tcp_input.c 7015~7021행, v5.4 6479~6496행.
13. [심각도: 보완] C 164 — 예시의 `promiscuity 1 minmtu 46 …`은 구버전 iproute2 형식이다. 6.8 실측은 `promiscuity 1  allmulti 0 minmtu …` — 수정안: 그대로 두되 "버전에 따라 allmulti 항목이 더 보인다" 정도만 추가(선택) — 근거: 실행 결과.
14. [심각도: 보완] C 10절 — DDoS 공격 도구(Trinoo, TFN, TFN2K, Stacheldraht)는 실기 단답으로 나올 수 있는데 k07에는 이름이 없다(s19에는 있음) — 수정안: 10절 정의 문단 끝에 "도구 이름은 필기 SECTION 19 7절" 링크 한 줄 — 근거: 기준표 SECTION 04 DDoS.

## 3. 의견(확신이 낮거나 선택 사항)
- C 241(그림 K7-5) "Gi0/5는 두 번째 새 MAC에서 차단된다": 바로 아래 설정은 maximum 2다. 공격자 PC의 실제 MAC이 이미 학습된 상태라면 맞지만, 읽는 사람은 "세 번째 MAC"으로 셀 수 있다. "허용 개수(2)를 넘는 MAC이 나타나는 순간"으로 바꾸면 모호함이 없다.
- C 1216·1235·1238: "3,000바이트 응답 패킷"은 실제로는 단편화되어 IP 헤더가 더 붙는다(약 3,040바이트). 캡션에 "단편 헤더는 무시"를 넣으면 1260행의 단편 설명과 충돌하지 않는다.
- P Q32: 요청 234바이트는 이더넷 헤더 포함(192 + 8 + 20 + 14), 응답 468바이트는 IP 기준(440 + 28)으로 보인다. 문제는 주어진 값으로 풀리므로 정답에는 영향이 없다.
- P Q17 인정 답안 "35개 이상": "계속 가득 채우는 데 필요한" 값으로 올림한 답이라 인정할 수 있으나, 채점 기준에 올림 인정 사유를 한마디 적어 두는 편이 낫다.
- C 199·P Q02·Q22의 "나타나지 않을 수 있다": 실측으로 확정됐으므로 단정해도 된다. k06 반영본(완화 표현)과는 충돌하지 않는다.

## 4. 일치 확인(문제 없음)
- nmap 결과 해석: 6상태 표(K7-13), -sS/-sA 합성 추론(K7-14, Q10), Xmas·UDP 출력, 호스트 탐색 4종, 기본 1,000포트, 권한별 기본 스캔 — s19 반영본·nmap 문서와 일치(코드 0 누락만 지적 4).
- 증폭 배수: 3,000/60 = 50, 400 Mbps × 50 = 20 Gbps, 10 Gbps/50 = 200 Mbps, 2,972/32 = 92.9 — 맞다. 기준 차이(페이로드 대 패킷) 설명은 s19의 BAF 정의(UDP 페이로드 기준)와 충돌하지 않는다.
- 패킷 판별: PoD 65120 + 1480 + 20 = 66,620(필드 값 8140), Teardrop 28 − 32 = −4, Land 프레임 54바이트, ICMP 리다이렉트 length 36·프레임 70, DNS (34)/(50), 포트 도달 불가 length 556, iptables LOG LEN=44, ifconfig 4163/4419, awk 필드 번호($6, substr($4,2,20), -F'"' $8) — 모두 재계산 일치.
- k06 반영본과: PROMISC 서술 방향 일치.

## 5. 문제 32개 정답 유일성
- 재계산: Q14 66,020 / Q17 15초·34.1개 / Q19 64배·19.2 Gbps / Q20 0.29ms·4.02ms / Q32 200.0배·100배 — 모두 맞다.
- 정답이 갈리는 문제 없음. 고칠 곳은 Q04 해설(지적 10), Q05 문제 문장(지적 6), Q08 해설(지적 1), Q13 해설(지적 4), Q25 모범답안(지적 3), Q32 지문 수치(지적 9), Q26 인정 답안(지적 11), Q30 해설(지적 12).
- Q18: RUDY는 본문 수신 단계라 스코어보드가 R로 몰리지 않으므로 Slowloris 단일 정답으로 본다.

## 6. 다른 장
- 필기 s19: 충돌 없음(k07 쪽을 s19 반영본에 맞추면 된다).
- k06 개념편 681~685행: `net.ipv4.conf.all.accept_redirects = 0`만 보이고 "0이 양호"로 적었다. 지적 1과 같은 사안이다(인터페이스 값도 0이어야 실제로 꺼진다). k06 원고는 고치지 않았다.
- k06·s18의 PROMISC "나타나지 않을 수 있다(기억 근거)": 이번 실측으로 확정됐다. 단정 표현으로 바꿀지는 메인이 정한다.

---
상태: 완료
담당 파일: book/reports/k07-review.md
한 일: 확인 필요 9건 판정(실행 3·소스 5·기억 3), 개념편 12절과 32문제 검토, 계산 문제 5개와 덤프 수치 재계산. 지적 14건(오류 2, 부정확 8, 보완 4), 의견 5건
검사 결과: 오류는 accept_redirects 설정 불충분(C 4.2절·11절, Q08 해설)과 C 214 행 번호. 부정확은 BCP 38 방향, ICMP 코드 0 누락, secure_redirects, flip flop 정의, listen overflow 카운터, 플로 표 수치 2곳(C 10절, Q32), Q04 해설. 정답이 갈리는 문제 없음
확인 필요: 기억 근거로 남은 것 — 아파치 408 기록, ICMP 오류 속도 제한, nmap "(reset)" 표기 도입 버전, 커널 문서의 accept_redirects·secure_redirects 문구, Cisco 포트 보안의 트렁크 허용. nmap·arpwatch·arpspoof는 설치되어 있지 않아 실행 대신 소스로 판정
다음 사람에게: 집필자는 지적 1~10을 반영하고 11~14는 분량(개념편 160KB 초과)을 보고 판단한다. 지적 8·9는 수치만 바꾸면 되고 정답은 그대로다. k06 681~685행의 accept_redirects는 메인이 함께 판단한다
