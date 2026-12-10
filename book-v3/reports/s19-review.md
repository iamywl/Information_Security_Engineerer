# s19 네트워크 공격 — P3 엄밀성 검수

상태: 완료
검수 모델: Opus(대체)
담당 파일: book/reports/s19-review.md (원고 3개는 읽기만 했다)
대상: vol2-concepts/s19-network-attacks-concept.html(C), vol2-concepts/s19-network-attacks-problems.html(P), vol1-summary/s19-network-attacks.html(S)
완료 지점: C 1~9절(SVG 글자 포함), P 01~36과 빠른 정답표, S 1~8절, GLOSSARY s19 행 대조, 원문 대조(RFC 2827, Linux ip-sysctl, nmap 포트 스캔 기법 문서)까지 모두 끝났다.
남은 일: 없음. 아래 지적은 section-author가 반영하면 된다.

행 번호는 2026-12-08 HEAD(1069b6e) 시점 HTML 기준이다.

## 확인 방법

- 다시 계산했고 원고와 모두 맞았다.
  - Ping of Death: 8191×8=65,528. 20+65,528+1,000=66,548, 초과분 1,013. 그림 19-24의 조각 45: 오프셋 8140(=44×185)과 8140×8+408=65,528.
  - Teardrop 그림 19-25: 1000−1480=−480.
  - 세션 하이재킹: 그림 19-21·22(1010/5020→1025, S의 다음 seq 5050), P19(2012, 7040, 2020).
  - 증폭: 그림 19-31(3,000÷60=50, 20 Mbps×50=1 Gbps), P28(2,500÷50=50, 40 Mbps→2 Gbps), P35(4,800÷64=75, 200 Mbps×75=15 Gbps). Smurf 그림 19-27(100대, 초당 1,000→10만).
  - ifconfig 플래그: 4163(0x1043)+0x100=4419.
  - P30의 RST/ACK ack 1051 = 1050+FIN 1.
  - 정답 분포 ①~④ 각 7. 필기 28문제는 모두 정답이 하나뿐이다(복수 정답 없음).
- 원문을 대조했다.
  - RFC 2827(BCP 38) 제목과 적용 위치(rfc-editor.org).
  - Linux ip-sysctl 문서의 accept_redirects·secure_redirects·tcp_syncookies(docs.kernel.org).
  - nmap 포트 스캔 기법 문서의 ICMP 도달 불가 코드(nmap.org/book/man-port-scanning-techniques.html).
- 기억으로 대조했고 어긋난 곳이 없었다: US-CERT TA14-017A 증폭 계수(DNS 28~54, NTP 556.9, CharGen 358.8, SSDP 30.8, SNMPv2 6.3, Memcached 10,000~51,000), ntpd 4.2.7p26의 monlist 제거, memcached 1.5.6의 UDP 기본 비활성, SYN 쿠키 비트 배치(5/3/24비트, 64초 단위), Apache mod_reqtimeout 예시 해석, Cisco IOS 12.0의 no ip directed-broadcast 기본값, ICMP 리다이렉트 code 0~3, RFC 792의 "IP 헤더+64비트", nmap 상태 6종, -T0~-T5, -sP/-P0 옛 표기.

## 지적

### 사실

- [심각도: 오류] C 915~922(sysctl 코드와 1행 해설), S 273 — `net.ipv4.conf.all.accept_redirects=0` 하나만으로는 리다이렉트 수신이 꺼지지 않는다. 포워딩이 꺼진 호스트에서는 all과 인터페이스 값 중 하나만 TRUE여도 수신하는데, 호스트의 기본값은 TRUE이다. 그래서 "1행: 받은 ICMP 리다이렉트로 라우팅 테이블을 고치지 않는다"는 기본 설정의 호스트에서 틀린 진술이다 — 수정안: 코드에 `net.ipv4.conf.default.accept_redirects=0`(그리고 필요하면 `net.ipv4.conf.eth0.accept_redirects=0`)을 넣는다. 해설에 "포워딩을 하지 않는 호스트는 all과 인터페이스 값 중 하나라도 1이면 리다이렉트를 받으므로 default와 각 인터페이스도 0으로 둔다"를 한 줄 덧붙인다. S 273은 `conf.all·default.accept_redirects=0`으로 고친다. P18 정답 ③은 그대로 둔다(보기 중 유일하게 맞는 짝이다). 다만 해설 451에 같은 주의를 한 문장 넣는다 — 근거: Linux ip-sysctl 문서의 accept_redirects 항목("at least one of conf/{all,interface}/accept_redirects is TRUE in the case forwarding for the interface is disabled"), 기본값 "TRUE (host)".
- [심각도: 부정확] C 921 — secure_redirects를 "기본 게이트웨이로 등록된 라우터가 보낸 리다이렉트만 믿는"이라고 풀었다. 커널 정의는 보낸 쪽이 아니라 리다이렉트가 **가리키는 새 게이트웨이**가 기본 게이트웨이 목록에 있을 때만 받는다는 뜻이다 — 수정안: "리다이렉트가 안내하는 새 게이트웨이가 현재 게이트웨이 목록에 있는 경우에만 받는 완화 옵션이다. 이것도 위조를 완전히 막지 못하므로 끈다." — 근거: ip-sysctl secure_redirects("Accept ICMP redirect messages only to gateways listed in the interface's current gateway list").
- [심각도: 오류] C 477 — nmap 출력 해설의 "11행: … MAC 주소와 제조사가 표시된다"에서 행 번호가 틀렸다. 코드 블록(456~469)에서 `MAC Address:` 줄은 빈 줄(460)을 세면 12행이다 — 수정안: "12행". 앞의 "4행"(Host is up)은 맞다.
- [심각도: 오류] C 1363 — "nginx 5~6행: … 8~9행: 출발지 IP별 동시 연결 수"에서 행 번호가 틀렸다. 코드 블록(1352~1359)에서 limit_conn_zone·limit_conn은 7~8행이다(5~6행은 맞다) — 수정안: "7~8행".
- [심각도: 부정확] C 637 — "10행: 커널이 … 시점을 기록한다"가 가리키는 줄이 다르다. 코드 블록(622~632)에서 10행은 `$ dmesg | grep -i promisc` 명령이고, 기록은 11행이다 — 수정안: "10~11행" 또는 "11행".
- [심각도: 부정확] C 223, C 359(그림 19-8 SVG "ICMP 3/1·2·9·10·13"), P 186, P 239, S 287 — nmap이 filtered로 판정하는 ICMP 도달 불가 코드에서 code 0이 빠졌다. SYN 스캔은 0, 1, 2, 3, 9, 10, 13이고 UDP 스캔은 0, 1, 2, 9, 10, 13이다 — 수정안: C 223 "code 0·1·2·3·9·10·13", 그림 19-8 "ICMP 3/0·1·2·9·10·13", P 186·239 "(0, 1, 2, 9, 10, 13)", S 287 "다른 code(0·1·2·9·10·13)" — 근거: nmap 공식 문서 "Port Scanning Techniques"의 -sS와 -sU 항목.
- [심각도: 부정확] C 130(그림 19-3 SVG "열린 포트(LISTEN): … 플래그 이상 패킷 → 무시"), C 138 캡션 — 열린 포트가 ACK만 켜진 패킷에는 RST로 답한다는 예외가 그림과 캡션에 없다. 본문 141과 2.6절(ACK 스캔)은 이 예외를 쓴다. 그래서 그림만 보면 ACK 스캔의 "열린 포트도 RST" 판정과 어긋난다 — 수정안: SVG "SYN 없는 패킷 → 무시(ACK만 켜진 패킷은 RST)". 캡션 "열린 포트는 SYN도 ACK도 아닌 이상한 패킷을 조용히 버린다" — 근거: RFC 793 3.9 LISTEN 상태 처리(ACK가 있으면 RST), RFC 9293 3.10.7.2.
- [심각도: 부정확] BCP 38의 방향 표기가 장 안에서 엇갈린다. C 814는 Egress 필터링 행에 "ISP 단의 출발지 검증 권고가 BCP 38(RFC 2827)", C 1610은 "자기 망에서 나가는 위조 출발지 패킷을 버린다", C 1684는 "BCP 38 = RFC 2827(ingress 필터링)", P 411은 "Ingress·Egress 필터링(Egress Filtering, BCP 38)", P 911은 "BCP 38(Egress 필터링)"이라고 썼다. RFC 2827의 제목은 "Network **Ingress** Filtering"이다. ISP 라우터가 고객망 쪽 입력 링크에서 출발지를 검사한다는 뜻이고, 고객망 입장에서는 같은 필터가 Egress에 해당한다. 시험은 "BCP 38 = 인그레스 필터링"으로 묻는다 — 수정안: C 814의 BCP 38 문장을 Ingress 행으로 옮기거나 "BCP 38(RFC 2827, 제목은 Network Ingress Filtering)은 ISP가 고객망에서 들어오는(ingress) 패킷의 출발지를 검사하라는 권고이다. 고객망 쪽에서 보면 같은 필터가 Egress 필터링이다"로 고친다. 4.2절 시험 함정(941 근처)에 이 방향 차이를 `.trap` 한 줄로 넣는다. P 911은 "BCP 38(출발지 검증. ISP 쪽에서는 ingress, 고객망 쪽에서는 egress 필터링)"으로 고친다. P 411은 괄호를 "(Egress Filtering)"과 "BCP 38"로 떼어 쓴다 — 근거: RFC 2827 제목과 2·3절("input traffic filter on the ingress (input) link of router 2", "ingress filtering on customer links").
- [심각도: 부정확] C 656, P 320 — gratuitous ARP를 받아들이는 이유를 "IP가 바뀐 장비를 빨리 반영하려는 편의 기능"이라고 썼다. gratuitous ARP가 알리는 것은 같은 IP의 **MAC 변경**(NIC 교체, 이중화 장비의 절체)과 주소 충돌 검사이다 — 수정안: "NIC를 바꾸거나 이중화 장비가 절체되어 MAC이 바뀐 것을 빨리 반영하려는 기능" — 근거: RFC 5227 3절, RFC 826의 갱신 규칙(기억 근거).
- [심각도: 부정확] C 999 — 비동기화 방법 ②를 "RST로 서버 쪽 연결을 끊고 같은 포트로 새 연결을 맺어 번호를 다시 맞추는 방법(초기 비동기화)"이라고 썼다. 이 방법의 목적은 번호를 맞추는 것이 아니라 서버와 클라이언트가 서로 다른 ISN을 갖게 해서 **어긋나게** 만드는 것이다 — 수정안: "서버의 SYN/ACK를 본 직후 서버에 RST를 보내고, 같은 소켓 쌍으로 다른 ISN의 SYN을 다시 보내 서버와 클라이언트가 서로 다른 순서 번호를 갖게 만드는 방법(초기 비동기화, early desynchronization)" — 근거: Joncheray(1995)의 early desynchronization 정의(기억 근거).
- [심각도: 부정확] C 1518 — SYN 쿠키에서 "위조 출발지는 … 서버 자원을 하나도 쓰지 못한다"는 과장이다. 서버는 위조 SYN마다 쿠키를 계산하고 SYN/ACK를 보내므로 CPU와 송신 대역폭은 쓴다(P33 해설 832도 연산 부하를 한계로 적었다) — 수정안: "서버의 연결 상태 메모리(백로그)를 하나도 차지하지 못한다". 그림 19-34의 "서버에 남는 것이 없다"는 그대로 둬도 된다.

### 용어

- [심각도: 보완] C 1001("위조 패킷은 MAC 검증에서 걸러진다"), P 496("세션키로 만든 MAC 검증") — 이 장에서 MAC은 줄곧 MAC 주소(Media Access Control)를 뜻한다. 여기서만 메시지 인증 코드라서 수험생이 헷갈린다 — 수정안: "메시지 인증 코드(MAC, Message Authentication Code) 검증".
- [심각도: 보완] C 141, 288, 그림 19-3(127 SVG), P 100·132·711·739 — "RFC 793"만 썼다. RFC 793은 2022년 RFC 9293이 대체했다 — 수정안: 장에서 처음 나오는 C 141에 "RFC 793(현행 RFC 9293)"이라고 한 번 병기한다. 나머지는 그대로 둬도 된다(시험은 793으로 묻는다).

### 엄밀성·정의(REVISION 규칙 2)

- [심각도: 보완] C 947~950(5절 세션 하이재킹) — 절이 "왜 등장했나"로 시작한다. 정의는 문단 끝의 "이것이 TCP 세션 하이재킹이다"에 묻혀 있다 — 수정안: 절 첫 줄에 "세션 하이재킹(Session Hijacking)은 인증이 끝나 이미 맺어진 세션의 식별 정보(TCP에서는 순서 번호·확인 응답 번호, 웹에서는 세션 ID)를 알아내 정당한 사용자 대신 그 세션을 이어 쓰는 공격이다."
- [심각도: 보완] C 1515(8.2 SYN 쿠키), C 1379(7절 반사·증폭) — 두 절도 정의 없이 "왜 등장했나"로 시작한다 — 수정안: 8.2 첫 줄 "SYN 쿠키(SYN Cookie)는 SYN을 받았을 때 상태를 저장하지 않고, 연결 정보를 SYN/ACK의 초기 순서 번호에 인코딩해 두었다가 ACK의 확인 응답 번호로 검증하는 SYN Flood 방어 기법이다." 7절 첫 줄 "반사 공격은 출발지를 피해자로 위조한 요청을 제3의 서버에 보내 그 응답이 피해자에게 가게 하는 공격이고, 응답이 요청보다 클 때 이를 증폭 공격이라 한다."
- [심각도: 보완] C 651 — "스푸핑(spoofing)은 '속이기'이다"는 번역 풀이이지 정의가 아니다 — 수정안: 첫 문장을 "스푸핑은 주소·이름·응답 같은 식별 정보를 위조해 다른 개체로 가장하는 공격이다"로 바꾸고, "속이기"는 뒤로 보낸다.

### 빠진 것

- [심각도: 보완] C 3절·4절 — DHCP 스푸핑(위조 DHCP 서버가 게이트웨이·DNS를 자기 주소로 내려줌)과 DHCP 고갈(starvation) 공격이 없다. 스위치 환경의 MITM 수단으로 ARP 스푸핑과 함께 출제되고, 이 장이 대응으로 든 DHCP 스누핑(C 643, 768)이 무엇을 막는지 설명하려면 필요하다 — 수정안: 3.1절 표에 한 행 추가. "DHCP 스푸핑·고갈 | 가짜 MAC으로 주소 풀을 소진시킨 뒤(고갈) 위조 DHCP 서버가 공격자를 기본 게이트웨이·DNS로 알려 준다 | DHCP 스누핑(신뢰 포트에서 온 DHCP 응답만 허용), 포트 보안".
- [심각도: 보완] REVISION 규칙 3 — `.deep`이 세 파일 모두 0개이다(개념편 기준 3~8개, s19-qa.md와 같다) — 수정안: 개념편에 다음 중 4~6개를 둔다.
  1. TCP 스캔의 근거가 되는 RFC 9293 3.10.7의 세그먼트 처리 규칙(CLOSED·LISTEN에서 RST/ACK의 seq·ack를 정하는 규칙, 예: 닫힌 포트의 RST/ACK가 seq 0, ack=SEG.SEQ+SEG.LEN인 이유. 그림 19-5·P30 덤프와 연결).
  2. idle 스캔의 IP ID 추론 단계(좀비 IP ID 조회 → 위조 SYN → 재조회의 증가량 1/2 판정). 지금 C 427은 한 줄뿐이다.
  3. Kaminsky 공격의 경우의 수: ID 2^16 × 출발지 포트 약 2^16, 그리고 "없는 이름 질의"가 TTL 제약을 없애는 이유.
  4. SYN 쿠키 인코딩의 세부와 한계: 비트 배치, 64초 카운터의 유효 창, Linux가 TCP 타임스탬프에 윈도 확장·SACK 정보를 실어 옵션 손실을 줄이는 방식.
  5. TCP 창 안 수용 검사와 RFC 5961(blind RST·SYN·데이터 삽입 완화, challenge ACK). 하이재킹과 ACK 스톰의 원리를 정확히 만든다.
  6. 대역폭 증폭 계수(BAF)와 패킷 증폭 계수(PAF)의 구분. 그림 19-32가 BAF임을 밝힌다.
  7. ISN 생성 RFC 6528의 식 ISN = M + F(localip, localport, remoteip, remoteport, secretkey).

## 의견 (확신이 낮음)

- C 241, P 88, C 1658 — "출발지 포트와 ISN이 모든 탐침에서 같다"를 스캔 도구의 일반 특징처럼 썼다. nmap 문서는 이를 명시하지 않는다(원문 확인 결과 언급 없음). 실제 nmap -sS는 한 스캔 안에서 출발지 포트를 고정하는 경우가 많지만 seq는 탐침마다 달라질 수 있다. "이 덤프에서는 …가 같다"처럼 덤프 관찰로 한정하는 것이 안전하다.
- C 1468, P 677 — "반사·증폭 공격은 UDP 기반 서비스를 쓴다. TCP는 … 어렵다." 대표 유형으로는 맞다. 다만 TCP SYN/ACK 반사와 미들박스 반사(2021년 보고) 같은 TCP 반사도 있다. "대부분 UDP를 쓴다"로 누그러뜨릴지 검토할 만하다. 필기 P28 ③의 오답 판정은 "핸드셰이크 없이 응답"이라는 이유가 틀렸으므로 그대로 유효하다.
- P32 채점 포인트 809 — "(3) 값 1이 모두 있어야 득점." `tcp_syncookies=2`(항상 쿠키 사용)도 SYN 쿠키를 켜는 값이다. 커널 메시지("Sending cookies")는 1에 해당한다. "2도 켜는 값이나 상시 동작이므로 1이 정답"이라는 한 줄을 채점 포인트에 덧붙이면 논란이 줄어든다(근거: ip-sysctl tcp_syncookies).

## 다른 장 영향

- accept_redirects, BCP 38/RFC 2827: grep 결과 s19 밖의 vol1·vol2 원고에는 나오지 않는다. GLOSSARY 1039행(BCP 비고 "BCP 38 = RFC 2827(Ingress 필터링)")은 RFC 제목과 맞으므로 고치지 않는다.

---
상태: 완료
담당 파일: book/reports/s19-review.md
한 일: C·P·S 전수 판정. 지적 18건(오류 3, 부정확 8, 보완 7), 의견 3. 계산 문항 P19·P23·P28·P35와 그림 수치를 다시 계산했고 모두 맞았다. 필기 28문제 정답 유일성을 확인했다.
검사 결과: 오류는 accept_redirects 설정 불충분(C 915~922, S 273)과 코드 해설 행 번호 두 곳(C 477, C 1363)이다. 부정확은 BCP 38 방향 표기 불일치(C·P 5곳), nmap ICMP 코드 0 누락(5곳), 그림 19-3의 ACK 예외 누락, secure_redirects·gratuitous ARP·초기 비동기화·SYN 쿠키 자원 서술, C 637 행 번호이다. .deep 0개이다.
확인 필요: gratuitous ARP 근거(RFC 5227)와 초기 비동기화 정의(Joncheray)는 기억 근거이다. 나머지 사실 판정은 원문으로 확인했다.
다음 사람에게: section-author는 "사실" 절부터 반영하고, .deep 4~6개를 추가한다(후보 7개 제시). P18은 정답을 바꾸지 않고 해설만 보완한다.
