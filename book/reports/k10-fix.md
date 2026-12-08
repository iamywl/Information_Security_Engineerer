상태: 완료

# k10 응용 프로토콜 보안(실기) 검수 반영 보고서

완료 지점: 전부(review 지적 16건, 의견 3건, QA 권고 4건). 남은 일 없음.
담당 파일: book/silgi/concepts/k10-app-protocols.html(C), book/silgi/problems/k10-app-protocols-problems.html(P)
입력: book/reports/k10-review.md, book/reports/k10-qa.md. book/reports/k04-review.md는 없음. U-58 해석은 가이드 원문 추출본(scratchpad k04-write/crit.txt: 항목명 "불필요한 SNMP 서비스 구동 점검", 판단 기준 "취약: 사용하는 경우", 조치 "사용하지 않는 경우 중지")을 직접 확인해 맞췄다.

## 지적별 반영 결과

| 번호 | 구분 | 위치 | 반영 |
|---|---|---|---|
| 1 | 오류 | C 1215(구 1212) | "진짜 서버보다 약 2.9밀리초 먼저(Discover 뒤 0.8밀리초)"로 고침. 재계산: 103877−101012 = 2.865ms, 101012−100201 = 0.811ms |
| 2 | 오류 | P 문제 27 | "약 18.9밀리초" 삭제, "(위조 일치 응답은 질의 0.45밀리초 뒤, 진짜는 질의 약 18.7밀리초 뒤)"로. 재계산: 018940−000201 = 18.739, 000655−000201 = 0.454 |
| 3 | 부정확 | C 361·362, 그림 K10-6 눈금 | "질의 0.8밀리초 뒤", "질의 약 21.8밀리초 뒤", 눈금 0.9 ms → 0.8 ms. 렌더해 확인 |
| 4 | 부정확 | P 문제 30 모범답안 | 순서를 ① stop ② net-snmp-create-v3-user(도구가 rouser 줄을 덧붙임) ③ 도구가 넣은 rouser 줄을 `rouser nmsuser priv -V sysView`로 바꿈 + `grep '^rouser'`로 줄이 하나뿐인지 확인 ④ start로 재구성. 채점 기준에 "도구가 넣은 줄을 두고 priv 줄을 따로 추가하면 priv 강제 1점 없음" 추가. net-snmp의 중복 줄 동작은 기억 근거이므로 "무력해질 수 있다"로 단정하지 않음 |
| 5 | 부정확 | C 693, P 문제 29 | "같은 pid" → "같은 계정·같은 클라이언트 주소로 그 시각 이후의 OK UPLOAD·OK DOWNLOAD", pid가 다를 수 있으므로 pid로 묶지 않는다는 이유(권한 분리, 지문의 5120/5122) 명시 |
| 6 | 부정확 | P 문제 30 U-58 판정·채점·빠른 정답표, C 1039 | 모범답안: 문구상 취약, 필요성 소명 시 양호 해석도 성립, 근거와 함께 쓰라고 서술. 채점: 근거 있으면 둘 다 인정, 근거 없으면 0점. 정답표 "버전·복잡성·접근통제 취약(구동 항목은 필요성 판단), v3 authPriv로 수정". C 1039에 같은 해석 한 문장 + k04 9절 링크 추가(review 5부 제안) |
| 7 | 부정확 | C 그림 K10-18 문구·캡션 | "관리자가 가진 이 에이전트의 Boots·Time 사본이 없거나 어긋났으면 받은 값으로 맞춘다". 캡션: 벽시계가 아니라 엔진별 Boots(부팅 횟수)·Time(마지막 부팅 뒤 경과 초), 관리자가 에이전트별 사본 유지, NTP와 무관, ±150초는 "자기 값" 기준. 렌더해 글자 넘침 없음 확인 |
| 8 | 부정확 | C 983 부근 | 첫째 정상, 둘째·셋째 USM Report(usmStatsUnknownUserNames, usmStatsWrongDigests), 넷째 VACM의 Response 오류 상태(authorizationError)로 고침. 마지막 문장도 "Report와 오류 상태로" |
| 9 | 보완 | C PDU 표 | Report 버전 칸 "v3에서 사용(형식 정의는 v2)", InformRequest 방향에 "(원래는 관리자 → 관리자 통지용으로 정의)" |
| 10 | 보완 | C·P DHCP tcpdump | 각 패킷에 `DHCP-Message (53), length 1: Discover/Offer` 줄 추가(양쪽 6줄). C에 "줄 머리의 Request·Reply는 BOOTP(Bootstrap Protocol)의 방향 표시인 요청·응답이지 네 메시지 중 셋째인 Request가 아니다" 문장 추가 |
| 11 | 보완 | C 1181 부근 | 로컬 관리 비트만으로 단정하지 않는다(단말 MAC 무작위화), 양과 함께 근거가 된다는 두 문장 추가 |
| 12 | 보완 | C 6절 점검표 아래 | 익명 FTP(Anonymous FTP, anonymous_enable=NO)는 k04 7절 U-35, TFTP(Trivial File Transfer Protocol, UDP 69)는 k04 6절 U-44로 가리킴(k04 절 제목에서 항목 위치 확인) |
| 13 | 보완 | C 코드 주석·목록 | 주석 "← 도구가 넣은 rouser 줄을 이 줄로 바꾼다(둘 다 남기지 않는다)", 목록에 고쳐 쓰기·grep 확인 문장 추가 |
| 14 | 보완 | C U-54·U-56 행 | "SFTP로 대체하거나 FTPS(ssl_enable=YES)로 암호화", "방화벽(구형 배포판은 TCP Wrapper)" |
| 15 | 보완 | C 904 | "(HMAC-SHA-224/256/384/512, 싣는 인증값은 차례로 16/24/32/48바이트)" 추가. RFC 번호는 시험 내용이 아니라 적지 않음(에이전트 규칙) |
| 16 | 보완 | P 문제 13 | 인정 답안 "161/udp·162/udp 표기, ㉡에 인폼 함께 써도 인정" |
| O-1 | 의견, 반영 | C 215 | 정의에 "(IXFR은 응답이 작으면 UDP로도 할 수 있다)". 답안 기준 문장(330 "영역 전송은 TCP 53")은 유지 |
| O-2 | 의견, 반영 | C 1121 | v2c Set은 커뮤니티만 맞으면 되고 요청 ID를 맞히는 경주가 없다는 문장 추가 |
| O-3 | 의견, 반영 | P 문제 6 | 랜덤 서브도메인 공격(DNS Water Torture)은 0점 + 이유 |

## QA 권고 반영

| 항목 | 반영 |
|---|---|
| 머리 형식 | 양 파일 `실기편 · PART 3 애플리케이션 · K10`. 그림 번호는 이미 K10-n·K10-P1 |
| hot 16개 | 11개로 줄임(03·10·16·20·25 제거. 남김: 01·02·07·13·15·18·19·22·23·26·30) |
| ARP 병기 | C·P의 "후속 ARP 스푸핑(ARP Spoofing, ARP = Address Resolution Protocol)". P 296의 ARP는 DAI(Dynamic ARP Inspection) 원어 풀이 안의 낱말이라 도구 오탐 |
| 접근 제어 | 본문 서술 2곳(C 1082 소제목, 1121)을 "접근통제"로. 704·1034는 가이드 항목명·판단 기준 원문 인용이라 유지 |
| 나머지 병기 누락 | 주요정보통신기반시설·취약점(공식 문서명 안), SSH·SSL·LAN·SSH(원어 풀이 안 낱말)는 QA 판단대로 유지 |

## 검사 결과
- 태그 짝 오류 0, id 중복 0, SVG 24+1 파싱 성공, figcaption 누락 0, 앵커 누락 0, 그림 번호 K10-1~24·K10-P1 연속.
- 바뀐 그림 K10-6·K10-18 렌더 확인: 겹침·넘침 없음.
- check_terms --parens 0/0, --splits 0/0. 이번 수정으로 생긴 새 누락(TFTP·NTP·BOOTP·권한 분리·익명 FTP·DoS)과 옛 표기(커뮤니티 문자열) 모두 해소. 남은 누락은 반영 전부터 있던 의도적 항목뿐.
- 실기 문제편이라 ①~④ 정답 분포 해당 없음. 빠른 정답표 27·30행을 모범답안과 대조해 일치.

## 확인 필요
- net-snmp에서 같은 사용자의 rouser 줄이 둘일 때 실제 동작(수준별 규칙 둘이 생겨 authNoPriv 요청이 넓은 규칙에 걸리는지) — 원고 C 1105 목록·P 문제 30 채점 기준. "무력해질 수 있다"로 단정하지 않고 썼다.
- vsftpd 로그인 줄과 전송 줄 pid가 다르다는 점은 지문 설정과 기억 근거. "다를 수 있다"로 썼다 — C 693, P 문제 29.
- 시스코 `ip dhcp snooping verify mac-address` 기본 활성(review 미확인, 원고 변경 없음).

## GLOSSARY 추가 후보
- 에이전트(SNMP 뜻, Agent) — 기존 행은 DDoS 뜻만(review 5부).
- BOOTP(Bootstrap Protocol)는 GLOSSARY에 있음. 새 용어 없음.

## 다음 사람에게
- 필기 s22에 SNMP 절이 없다(review 5부 메모, 메인 판단).
- 임시 파일: /tmp/claude-1000/k10-fix/(치환 json, 렌더 png).
