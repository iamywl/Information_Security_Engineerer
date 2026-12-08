상태: 완료

# k07 network-attack-analysis 신규 집필 보고서

담당 파일: book/silgi/concepts/k07-network-attack-analysis.html, book/silgi/problems/k07-network-attack-analysis-problems.html

## 완료 지점
- 개념(실습)편 완료: 12절, 그림 23개(K7-1~K7-23), .deep 4개, 약 160KB.
- 문제편 완료: 32문제(단답 20·서술 7·실무 5), 그림 2개(K7-P1·P2), 약 75KB.
- 검사 완료(아래). 남은 일 없음.

## 한 일
- 개념편 절 구성: 1 판별 틀(증거 자리·판별 순서도) / 2 스니핑(ip -d link promiscuity, ifconfig 4163·4419, dmesg, auditd ANOM_PROMISCUOUS, MAC 플러딩 tcpdump, 포트 보안 설정) / 3 ARP 스푸핑(arpspoof 명령, tcpdump -e, arpwatch changed·flip flop, DAI 설정) / 4 IP 스푸핑(rp_filter·log_martians, martian 로그)·ICMP 리다이렉트(tcpdump -e로 IP·MAC 불일치, sysctl)·DNS 스푸핑(같은 ID 응답 둘) / 5 세션 하이재킹(tcpdump -S 순서 번호 추적, ACK 스톰) / 6 포트 스캔(플래그→스캔 종류, 응답→nmap 6상태, SYN 스캔 tcpdump, iptables LOG, 시각-포트 산점도, -sS·-sA 합성 추론, -sX·-sU 출력, 옵션 표, 디코이) / 7 PoD(오프셋 계산)·Teardrop·Land·Smurf / 8 SYN Flood(백로그 점유 63초 계산, netstat·dmesg·netstat -s, sysctl)·UDP·ICMP Flood / 9 GET Flood·CC(access_log awk 집계, Cache-Control)·Slowloris(server-status R)·RUDY·Slow Read(win 0), mod_reqtimeout / 10 DDoS·DRDoS(구조, 증폭 배수 계산표, 플로 기록, 주체별 대응) / 11 대응 층(sysctl 묶음, iptables, uRPF) / 12 한눈에 정리.
- 필기 s19와 겹치는 원리는 한두 문장 + 링크로 줄이고, 실기편은 명령 출력·로그 해석·답안 골격에 썼다. CHAPTER 06(ARP 캐시·정적 ARP)과도 링크로 나눴다.
- 문제편 난이도 하 5·중 17·상 10, hot 10. 모든 문제에 모범답안·인정 답안(단답)·채점 기준(배점)·해설. 문제 문장에는 원어 병기 없음, 해설에 병기.
- 모든 문제를 다시 풀어 검산(PoD 66,020, SYN 점유 15초·34.1/초, 증폭 64배·19.2 Gbps, NTP 200.0배·100배, DNS 쿼리 길이 34·50, awk 필드 번호 등). 검산 중 Q20 지연 시간(3.8→약 4.0ms), Q32 요청 크기 설명 불일치를 고쳤다.

## 검사 결과
- 태그 짝 오류 0, SVG 파싱 오류 0(25개), id 중복 0 — 두 파일 모두.
- check_terms: 두 파일 누락 0 / 옛 표기 0 / 보류 0 / 비괄호 0. --parens 잇댐·겹침 0. --splits 0.
- 그림 25개 전부 rsvg-convert로 렌더해 확인. 겹침 5곳(K7-4 고정폭 글자, K7-8 회전 글자, K7-10 ACK 스톰 문구, K7-15 점선 안내선, K7-16 Teardrop 라벨, P2 라벨) 수정 후 재확인.

## 분량
- 개념편 약 160KB로 AUTHORING-silgi의 60~120KB 상한을 넘는다. SVG가 약 56KB, pre가 약 17KB. 공격 종류가 많아(스니핑~DRDoS 17종) 절마다 출력 예시와 그림을 두다 보니 커졌다. 줄여야 하면 후보: 11절 iptables·라우터 부분(CHAPTER 09·16과 겹침), 6절 옵션 표, 그림 K7-12(산점도)·K7-17(Land).

## 확인 필요
- 커널 메시지 형식: "device eth0 entered promiscuous mode"(신 커널은 "eth0: entered promiscuous mode"로 바뀐 것으로 앎), "TCP: request_sock_TCP: Possible SYN flooding on port 80. Sending cookies.  Check SNMP counters."(버전에 따라 주소 표기 추가) — 개념편 2절·8절, 문제 30 해설. 본문에 "버전에 따라 다르다"로 완화해 두었다.
- auditd ANOM_PROMISCUOUS 레코드 필드(dev, prom, old_prom, auid, uid, gid, ses) — 개념편 2절. "버전에 따라 필드가 더 붙을 수 있다"로 완화.
- libpcap이 PACKET_MR_PROMISC로 무차별 모드를 요청하면 ifconfig/ip 플래그에 PROMISC가 안 보이고 ip -d link의 promiscuity만 오른다는 서술 — 개념편 2절 그림 K7-4·심화, 문제 02·22. 커널 dev_get_flags 동작 기준으로 썼다.
- arpwatch syslog 형식("changed ethernet address IP 새MAC (옛MAC) iface", 앞자리 0 생략), arpspoof 출력 형식 — 개념편 3절, 문제 05.
- tcpdump가 첫 단편이 아닌 ICMP 단편을 "ip-proto-1"로 찍는다는 점 — 개념편 7.1, 문제 14.
- nmap 7.9x의 "Not shown: N closed tcp ports (reset)" 표기, 재전송 프로브의 출발지 포트 변경 — 개념편 6.3, 문제 28.
- 아파치가 RequestReadTimeout으로 끊은 연결을 408로 기록하는 경우가 많다는 서술 — 개념편 9.2(“경우가 많다”로 완화).
- 리눅스 ICMP 오류 속도 제한 "대략 초당 1개 수준의 버킷" — 개념편 6.3.
- Linux SYN/ACK 재전송 타이밍(초기 1초, 2배, 기본 5회 → 63초) — 개념편 그림 K7-19, 문제 17·24·30.

## GLOSSARY 추가 후보
- DRDoS	Distributed Reflection Denial of Service	DRDoS	분산 반사 서비스 거부 공격 (현재 원고는 lead에서 병기)
- 역경로 필터	Reverse Path Filter	rp_filter
- 마션 패킷	Martian Packet		(있을 수 없는 출발지 주소의 패킷)
- 출발지 경로 지정	Source Routing
- 유휴 스캔	Idle Scan		(nmap -sI)
- 반사 서버	Reflector		반사기
- 증폭기	Amplifier		(Smurf 증폭망)
- 비동기화	Desynchronization		(세션 하이재킹)
- 제로 윈도우 탐침	Zero Window Probe
- 플로 기록	Flow Record		(NetFlow 등)
- DHCP 스누핑	DHCP Snooping	(GLOSSARY에 있는지 재확인 — 도구가 병기를 요구했으므로 있는 것으로 보임)
- 대역폭 증폭 계수 / 패킷 증폭 계수	Bandwidth / Packet Amplification Factor	BAF / PAF (s19에 쓰였는데 GLOSSARY에 없으면 추가)

## 필기 정정 후보
- 없음(s19의 해당 절은 링크 대상으로만 읽었고 충돌하는 서술을 보지 못했다).

## 다음 사람에게
- 링크한 실기 장(k09·k10·k11·k12·k16·k19)은 OUTLINE의 슬러그로 걸었다. 파일이 생기면 링크가 살아난다.
- 그림 번호 체계는 k06을 따라 "그림 K7-n", 문제편 "그림 K7-Pn", marker id는 k7fN*/k7p2*.
- 분량 상한 초과 여부는 메인 세션이 판단해 주기 바란다(줄일 후보는 위 "분량" 참조).
