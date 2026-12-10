# 실기편 목차 (OUTLINE)

정보보안기사 **실기** 대비. 필기편(`book/pilgi/`)이 개념과 원리를 맡고, 실기편은 그 개념을 **손으로 쓰는 답**으로 바꾸는 법을 맡는다: 명령어·설정·로그·패킷을 읽고, 단답으로 짚고, 서술형으로 설명하고, 실무형으로 판단한다.
필기편에 이미 있는 원리는 다시 길게 쓰지 않고 해당 필기 장으로 링크한다(`../../pilgi/vol2-concepts/sNN-...-concept.html#...`). 실기편은 실기에서 새로 필요한 것(명령 출력 해석, 설정 파일, 점검 기준, 로그 분석, 침해사고 시나리오)에 분량을 쓴다.

파일: 개념(실습)편 `book/silgi/concepts/kNN-슬러그.html`, 문제편 `book/silgi/problems/kNN-슬러그-problems.html`.

| KNN | 슬러그 | 제목 | 다룰 것 | 필기 연결 |
|---|---|---|---|---|
| **PART 1 시스템** |||||
| k01 | windows-ops | 윈도우 시스템 실무 | 계정·SID·레지스트리·서비스·이벤트 로그·명령(net, wmic 대체, PowerShell, icacls, auditpol) | s14 |
| k02 | unix-ops | 유닉스·리눅스 시스템 관리 실무 | 계정·권한·특수 권한·umask 계산, 프로세스·서비스·cron, 로그 파일과 명령(last, lastb, journalctl, ausearch) | s15, s17 |
| k03 | system-hacking | 시스템 해킹 분석 | 버퍼 오버플로·포맷 스트링·레이스 컨디션을 코드·메모리 덤프로 읽기, 백도어·루트킷 흔적 | s16 |
| k04 | unix-vuln-check | 유닉스·리눅스 서버 취약점 점검 | KISA 상세가이드(2026판) 계정·파일·서비스·패치·로그 항목: 점검 명령, 판단 기준, 조치 방법 | s15 |
| k05 | windows-vuln-check | 윈도우 서버 취약점 점검 | 같은 가이드의 윈도우 계정·서비스·로그·보안 관리 항목 | s14 |
| **PART 2 네트워크** |||||
| k06 | protocol-analysis | 프로토콜·패킷 분석 | OSI·TCP/IP, ARP/RARP, IPv4·ICMP·TCP·UDP 헤더 덤프 해석, tcpdump·Wireshark 필터, 네트워크 명령(ping, traceroute, netstat/ss, arp, nslookup/dig) | s18 |
| k07 | network-attack-analysis | 네트워크 공격 분석 | 스니핑·스푸핑·포트 스캐닝(nmap 결과 해석)·DoS·DDoS·DRDoS(반사·증폭 배수)를 패킷·로그로 판별, 대응 설정 | s19 |
| k08 | vpn-tls-wireless | 보안 프로토콜과 무선 보안 실무 | VPN·IPsec(AH/ESP·IKE)·SSL/TLS 핸드셰이크 분석, 무선랜 보안 설정 | s21 |
| k09 | router-security | 라우터 보안 | 라우터 자체 보안, 표준·확장 ACL 작성과 해석, ingress/egress 필터링, 라우터를 통한 DoS 대응 | s20, s19 |
| **PART 3 애플리케이션** |||||
| k10 | app-protocols | 응용 프로토콜 보안 | DNS(존 전송·캐시 포이즈닝·DNSSEC), HTTP 메시지, FTP 능동/수동, SNMP(커뮤니티·v3), DHCP | s22, s18 |
| k11 | web-app-vuln | 웹 애플리케이션 취약점 진단 | SQL 인젝션·XSS·CSRF·SSRF·OS 명령 실행·업로드·다운로드·경로 조작·파일 삽입·파라미터 변조·세션·정보 누출: 요청/응답과 코드로 판별, 대응 코드 | s23, s24 |
| k12 | web-server-sec | 웹 서버 보안과 웹 로그 분석 | 디렉터리 리스팅, 메서드 설정, 관리자 페이지·위치 공개·검색엔진 노출(robots.txt), 아파치 보안 설정, 액세스 로그 분석, 보안 서버(HTTPS) 구축 | s23, s22 |
| k13 | email-sec | 이메일 보안 | 메일 시스템 구조, SMTP 형식과 헤더 분석, sendmail 보안 설정, SPF·DKIM·DMARC 레코드 작성·해석 | s22 |
| k14 | db-sec | 데이터베이스 보안 | 위협과 통제(추론·집성), DBMS 접근통제, DB 암호화 방식, MySQL 취약점 점검 명령 | s24 |
| k15 | cloud-sec | 클라우드 보안 | 서비스·배치 모델, 공동 책임 모델, SecaaS, 클라우드 위협과 통제 | s25 |
| **PART 4 침해사고 분석 및 대응** |||||
| k16 | security-devices | 보안장비 운영 | Snort 규칙 작성·해석, iptables 규칙 작성·해석, 보안 솔루션 종류, 장비 운영·취약점 | s20 |
| k17 | check-tools | 시스템 점검 도구 | 취약점 점검(nessus, nikto), 무결성 점검(tripwire, AIDE), 루트킷 점검(chkrootkit, rkhunter) — 설정과 결과 해석 | s17 |
| k18 | incident-scenarios | 침해사고 유형별 시나리오 | 리버스 셸, 루트킷, 드라이브 바이 다운로드, 악성코드 행위 분석, 워터링 홀 — 로그·흔적에서 원인과 대응 도출 | s28, s13, s17 |
| k19 | major-vulns | 주요 취약점 사례 | Shellshock, SSL/TLS 취약점(Heartbleed·POODLE 등), NTP·SSDP 증폭 DDoS — 원리·탐지·대응 | s16, s21, s19 |
| **PART 5 정보보안 일반·관리** |||||
| k20 | general-mgmt | 정보보안 일반·관리 서술형 | 정보보호 개요, 접근통제, 정책, 위험관리, BCP/DRP, 침해사고 대응, 디지털 포렌식, CC, 사회공학, ISMS-P를 서술형·계산형 답안으로 | s01, s08~s11, s26~s29 |
| **PART 6 법규** |||||
| k21 | laws | 정보보안 법규 서술형 | 개인정보 보호법, 안전성 확보조치 기준, 정보통신망법, 정보통신기반 보호법, 전자서명법, 위치정보법 — 조문 요지와 사례형 답안 | s30, s31 |
| **부록** |||||
| k99 | command-ref | 명령어·설정 요약 | 실기에 나오는 명령·옵션·설정 파일을 한 장 표로 | 전 장 |

기출문제는 수집하지 않는다(CLAUDE.md). 사용자가 `book/sources/`에 넣어 주면 출제 경향 분석과 3권(기출편)에 쓴다.
