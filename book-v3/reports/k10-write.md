상태: 완료

# k10 app-protocols 실기편 신규 집필 보고서

담당 파일: book/silgi/concepts/k10-app-protocols.html, book/silgi/problems/k10-app-protocols-problems.html

## 한 일
- 개념(실습)편 11절: 1 틀(포트·평문·점검 지도) / 2 DNS dig 판별(열린 리졸버, version.bind) / 3 영역 전송·동적 업데이트(U-49~U-51, zone>options 우선, TSIG) / 4 캐시 포이즈닝 tcpdump 판별·카민스키·DNSSEC 검증(+cd, RRSIG 만료) / 5 HTTP 메시지(curl -v, OPTIONS·TRACE, Basic 인증) / 6 FTP 세션(응답 코드, PORT·227 계산, 바운스, vsftpd 로그, U-53~U-57) / 7 SNMP 구조·PDU·BER 덤프·snmpwalk 노출 / 8 SNMPv3 USM·VACM(보안 수준, 메시지 구조, 엔진 ID 발견·시각 창, 오류 메시지, VACM 사슬) / 9 SNMP 점검 U-58~U-61과 snmpd.conf·net-snmp-create-v3-user·시스코 설정 / 10 DHCP 로그·고갈·가짜 서버·스누핑 / 11 한눈에 정리.
- 그림 24개(K10-1~24), .deep 7개, 약 141KB(기준 60~120KB 초과: SNMP를 처음부터 다루느라 늘었음. 줄이지 않음).
- 문제편: 단답 18, 서술 7, 실무 6 = 31문제. 모두 모범답안·채점 기준·해설, 단답 인정 답안. 그림 K10-P1 1개. 약 61KB. 문제 문장에는 원어 병기 없음(해설에만). 덤프 길이·포트 계산·Base64·RRSIG 날짜·Content-Length 전부 검산함(q28 Content-Length 23→22 수정).
- 기준: KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 Unix U-49~U-61 항목명·판단 기준(k04 작가가 scratchpad에 추출해 둔 원문 텍스트를 읽기만 함).

## 검사 결과
- 두 파일: 태그 짝 오류 0, SVG 파싱 25/25 통과, id 중복 0, 내부 앵커 누락 0.
- check_terms --parens: 잇댐·겹침 0 / --splits: 0.
- check_terms 남은 누락(의도적): 「…주요정보통신기반시설 기술적 취약점…」 공식 문서명 안이라 병기 안 함, SSH·SSL·LAN은 SFTP·FTPS·VLAN 원어 풀이 안의 낱말이 잡힌 오탐, ARP(개념편 ARP 스푸핑으로 병기, 문제편 DAI 풀이 안), "접근 제어"는 가이드 원문 인용(U-56 항목명, U-61 판단 기준)이라 유지.
- 렌더: 개념편 24개·문제편 1개 전부 rsvg-convert로 확인. 겹침 있던 K10-4·6·8·12·15·17 수정 후 재확인.

## 확인 필요
- 2021년판 가이드 SNMP 항목이 "서비스 구동 점검·Community String 복잡성" 두 개였다는 서술 — 개념편 9절 trap(번호는 안 씀). 옛 판 원문 대조 안 함.
- BIND 로그 문구("transfer of 'example.com/IN': AXFR started", "zone transfer '…/AXFR/IN' denied")와 vsftpd 로그 형식("[pid N] [user] FAIL LOGIN: Client \"ip\"")은 기억에 의존 — 개념편 3·6절, 문제편 q29. 그림 캡션에 "단순화" 표기.
- net-snmp `rouser`의 수준 생략 시 기본값이 auth라는 서술 — 개념편 9절.
- 시스코 DHCP 스누핑의 chaddr–출발지 MAC 일치 검사가 기본 활성이라는 서술 — 개념편 10절 deep.
- tcpdump의 DHCP 옵션 표시 형식("Server-ID (54), length 4: …") — 개념편 10절, 문제편 q31.

## GLOSSARY 추가 후보
- MIB(Management Information Base), OID(Object Identifier), USM(User-based Security Model, 사용자 기반 보안 모델), VACM(View-based Access Control Model, 뷰 기반 접근통제 모델), NMS(Network Management System), 인폼(Inform), 관리자(Manager, SNMP), 지역화 키(Localized Key), BER(Basic Encoding Rules), 동적 업데이트(Dynamic Update), 카민스키 공격(Kaminsky Attack), 트랜잭션 ID(Transaction ID), 재귀 리졸버(Recursive Resolver), 권한 서버(Authoritative Server), 가짜 DHCP 서버(Rogue DHCP Server), DHCP 고갈(DHCP Starvation), DHCP 스누핑(DHCP Snooping), 포트 보안(Port Security, s18에 있으면 확인), IP 소스 가드(IP Source Guard), 기본 인증(Basic Authentication), XST(Cross-Site Tracing), 제어 연결(Control Connection)/데이터 연결(Data Connection), 응용 프로토콜(Application Protocol), 웹셸(Web Shell).
- GLOSSARY "에이전트"의 원어풀이가 DDoS 뜻만 있음 → SNMP 에이전트 뜻 추가 검토.

## 다음 사람에게
- 링크한 실기 장 앵커: k04-unix-vuln-check.html#s7(FTP 항목), k06-protocol-analysis.html#s11(dig), k09-router-security.html, k11-web-app-vuln.html, k12-web-server-sec.html — 해당 장 완성 후 앵커 유효성 확인 필요.
- 필기 정정 후보: 없음.
- 임시 파일: /tmp/claude-1000/s/538981319142/scratchpad/k10-write/ (렌더용, 프로젝트 밖).
