상태: 완료
담당 파일: book/silgi/concepts/k09-router-security.html, book/silgi/problems/k09-router-security-problems.html
완료 지점: 개념편·문제편 모두 완료, 검사 통과(2026-12-08).

## 한 일
- 개념(실습)편 15절, 그림 27개(K9-1~K9-27), 약 169KB. `.deep` 6개(유형 7 복호, AAA, 와일드카드 정규화, uRPF 판정, CAR·MQC, 라우팅 인증의 한계), 절마다 정의·`.tip`·`.trap`.
  - 1 세 평면 / 2 IOS 모드·설정 파일 / 3 패스워드 유형 0·5·7·8·9, login block-for / 4 콘솔·AUX·VTY, SSH 절차, 배너 / 5 불필요 서비스 표(KISA N-21·24~38) / 6 ACL 처리 원리, in·out 위치 / 7 와일드카드 계산(정·역방향, 비연속, 블록 분할) / 8 표준 ACL·배치 / 9 확장 ACL·established·show 해석 / 10 이름 ACL 편집·resequence·배치 / 11 Ingress·Egress·uRPF / 12 Smurf·분류용 ACL·rate-limit·TCP Intercept·Null0 / 13 OSPF·RIPv2·BGP 인증, passive-interface / 14 로그·NTP·SNMP, KISA N-01~N-38 대응표 / 15 한눈에 정리.
- 문제편 30문제: 단답 18(01~18), 서술 7(19~25), 실무 5(26~30). 난이도 하 6 / 중 15 / 상 9, 빈출 10. 그림 2개(K9-P1 문제 20 망, K9-P2 문제 27 망). 모든 문제에 모범답안·인정 답안·채점 기준·해설·관련 개념. 설정·출력·로그를 주는 문제 8개(07, 15, 17, 19, 26, 28, 29, 30).
- 점검 기준: KISA「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 05. 네트워크 장비 N-01~N-38을 원문 대조(k04가 받은 텍스트 사본을 scratchpad/k09-write/에 복사해 읽음, 프로젝트에 넣지 않음). 항목명은 원문 그대로, 수치 기준(N-04 5회 이하, N-07 10분 이하, N-18 3종류 이상 8자리 이상)은 원문 확인.
- 직접 검산한 값: 유형 7 인코딩·복호(02050D480809 = cisco, R0uter!7 → 08131C5B1D1C175645, 스크립트로 확인), 유형 5 예시 해시(openssl passwd -1로 생성), 와일드카드 계산 전부(/18·/20·/21·/22 등, 172.20.16.0 0.0.15.255·홀수 0.0.0.254 일치 판정, 192.168.10~14 블록 분할), 문제 30개 재풀이.

## 검사 결과
- html.parser 태그 짝 오류 0, SVG XML 파싱 오류 0(개념 27, 문제 2), id 중복 0, style·fill·stroke 속성 0.
- 그림 29개 전부 rsvg-convert로 렌더해 확인, 겹침 수정 완료(K9-3, K9-5, K9-10, K9-14, K9-17, K9-24, K9-P1).
- check_terms: 개념편 누락 0 / 옛 표기 0 / 보류 4(확장 ACL(라우터)·인증 서버·TLS 동음 행 — 실제 누락 아님) / 비괄호 0. 문제편 전부 0.
- --parens 0, --splits 0(두 파일).
- 분량: 개념편 169KB로 AUTHORING-silgi 권장(60~120KB)을 넘는다. 다른 실기 장(k01·k02·k04~k06 137~155KB)과 비슷한 수준이며 필기에 라우터 절이 없어 개념을 이 장에서 설명했기 때문이다.

## 확인 필요
- KISA N-21(TFTP 서비스 차단) 원문 조치 예시의 `no service tftp`는 IOS 명령으로 확인하지 못했다. 원고는 "라우터를 TFTP 서버로 쓰는 `tftp-server …` 설정을 지운다"로 썼다 — 개념편 5절 표.
- IOS 출력·로그 형식은 버전마다 조금 다르다. 다음은 대표 형식으로 썼고 실기 답과 직결되지는 않는다: `%SEC_LOGIN-1-QUIET_MODE_ON` 메시지 본문(3절), `show ip ssh` 2줄(4절), `crypto key generate rsa` 출력(4절), `show ip ospf interface`의 "Message digest authentication enabled / Youngest key id is 1"(13절), 확장 ACL `show access-lists`에서 443 같은 이름 없는 포트를 숫자로 표시하는지(본문 출력에는 넣지 않고 www·smtp·telnet만 보이게 함).
- "많은 IOS 버전은 ACL 주소의 무시 비트를 0으로 바꿔 저장한다"(7절 `.deep`) — 버전별 동작 차이 가능.
- "존재하지 않는 ACL을 인터페이스에 붙이면 모두 허용"(6절 `.trap`) — IOS 인터페이스 ACL 기준. 플랫폼별 차이 가능.
- TCP Intercept는 플랫폼·IOS 판에 따라 지원하지 않을 수 있다고 썼다(12절).

## GLOSSARY 추가 후보
| 한글 | 원어 | 약어 | 비고 |
|---|---|---|---|
| 관리 평면 | Management Plane | | |
| 제어 평면 | Control Plane | | |
| 데이터 평면 | Data Plane | | 전달 평면(Forwarding Plane)이라고도 함 |
| 이름 ACL | Named ACL | | |
| ACL 항목 | Access Control Entry | ACE | |
| 가상 터미널 라인 | Virtual Terminal Line | VTY | KISA 원문은 "가상 유형 터미널(Virtual Type Terminal)" 표기도 씀 |
| 콘솔 포트 | Console Port | | |
| AUX 포트 | Auxiliary Port | AUX | 보조 포트 |
| 사용자 EXEC 모드 / 특권 EXEC 모드 / 전역 설정 모드 | User EXEC Mode / Privileged EXEC Mode / Global Configuration Mode | | |
| 명령행 인터페이스 | Command-Line Interface | CLI | |
| 프록시 ARP | Proxy ARP | | |
| 소스 라우팅 | Source Routing | | LSRR·SSRR 옵션 |
| CDP | Cisco Discovery Protocol | CDP | GLOSSARY의 CDP(CRL Distribution Points)와 동음 — 한정어 필요 |
| PAD | Packet Assembler/Disassembler | PAD | |
| 스푸핑 방지 필터링 | Anti-Spoofing Filtering | | |
| 속도 제한 | Rate Limiting | | |
| CAR | Committed Access Rate | CAR | |
| MQC | Modular QoS CLI | MQC | |
| CoPP | Control Plane Policing | CoPP | |
| 토큰 버킷 | Token Bucket | | |
| CEF | Cisco Express Forwarding | CEF | |
| TCP Intercept | TCP Intercept | | 시스코 기능 이름 |
| 조용한 모드 | Quiet Mode | | login block-for |
| 역마스크 | Inverse Mask | | 와일드카드 마스크의 이칭 |
| GTSM | Generalized TTL Security Mechanism | GTSM | BGP ttl-security |
| LLDP | Link Layer Discovery Protocol | LLDP | |
| 시스코 IOS | Cisco Internetwork Operating System | IOS | |

## 필기 정정 후보
- 없음(필기 s19 4·6절, s20 3·4절과 충돌하는 서술 없음).

## 다음 사람에게
- 그림 번호는 "그림 K9-n"(k06과 같은 형식). svg id 접두는 개념 k9f, 문제 k9p.
- 예시 주소: 공개 대역 203.0.113.0/24, 내부 10.10.0.0/16, 관리망 10.10.99.0/24, 외부 198.51.100.x(문서용 대역임을 도입부에 밝힘).
- 검수 시 우선 볼 곳: 3절 패스워드 유형 표, 7절 와일드카드, 11절 스푸핑 방지 목록(KISA 조치 예시 + 240/4·자기 대역 추가), 12절 TCP Intercept·rate-limit 문법, 14절 KISA 대응표.
