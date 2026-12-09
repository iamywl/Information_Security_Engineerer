상태: 완료

# K09 학생 검토 반영 (P5)

입력: `reports/k09-student.md`. 대상: `silgi/concepts/k09-router-security.html`(174,686 → 181,341 B), `silgi/problems/k09-router-security-problems.html`(72,834 → 78,170 B). 실기라 요약본 없음, 필기 4지선다 배치 규칙 해당 없음.
원본 사본: `/tmp/claude-1000/s/876183355729/scratchpad/k09-student-fix/`(렌더 PNG도 여기).

완료 지점: 전 항목 반영, 검사 완료.

## 개념편

| 번호 | 반영 | 내용 |
|---|---|---|
| C1 | 반영 | 12.2 분류 ACL: 외부 인터페이스 in에 붙인다는 위치를 명시. 10번 해설에서 "우리가 보낸 ping 312개(20행과 비교)"를 지우고 "응답은 우리가 보낸 요청 수만큼만 와야 하는데 평소 수백 개" 근거로 교체. 20번 해설을 새로 넣어 "바깥이 보낸 echo 요청, 312개는 평소 수준 → ICMP Flood 아님"으로 바로잡음. 이 절의 "10행·30·40행·50·60행"을 "10번·30·40번·50·60번"으로 통일하고, 순서 번호와 코드 줄 번호("1행")를 구별한다는 문장을 도입부에 추가(9절 show 출력 해설은 원래 "번"이라 일치) |
| C2 | 반영 | 그림 K09-21 재작성: 정상 인터넷 출발지 198.51.100.20 행 추가, `rx` / `rx allow-default` / `any` 세 열 × 위조·정상 두 행 판정표(rx에서 정상 패킷 폐기, allow-default에서 통과). 테이블 주석 "(10.99.0.0 경로 없음)" → "(기본 경로 외에 구체 경로 없음)". 캡션에 색 의미(빨강 폐기, 파랑 정상 통과). 본문 3행 해설에 "(그림 K09-21의 ②)" 연결 |
| C3 | 반영 | bogon 괄호 풀이(인터넷에 할당·광고되지 않은 주소, Ingress 목록의 사설·예약 대역이 대표) |
| C4 | 반영 | Fraggle(Smurf의 UDP 판, 브로드캐스트 주소의 UDP echo·chargen 이용), LSRR·SSRR(느슨한·엄격한 소스 라우팅), r 계열(rlogin·rsh, 출발지 IP만 보고 로그인 허용), PAD(옛 패킷 교환망 X.25 단말 서비스) 풀이 |
| C5 | 반영 | GTSM(Generalized TTL Security Mechanism: TTL 값으로 이웃이 바로 옆에 있는지 확인), ECMP(Equal-Cost Multi-Path) 풀이 |
| C6 | 반영 | 11절 심화의 RTBH에 원어와 "(Null0과 RTBH는 12.5절에서 설명한다)" |
| C7 | 반영 | 4절 20~23행 해설에 `transport input none`, `exec-timeout 0 1`(1초 만에 끊음, 0 0과 반대) 추가 |
| C8 | 반영 | TFTP 행을 "시험 답안: `no service tftp`(가이드 표기)나 `no tftp-server 파일` 어느 쪽이든 'TFTP 서버 기능 비활성화'를 함께 쓴다"로 줄이고 긴 설명은 표 아래 주로 이동 |
| C9 | 반영 | 그림 K09-20 라우터 상자에 "G0/1 in: Egress(DMZ)", "G0/2 in: Egress(내부)", 링크에 G0/0·G0/1 표기. 화살촉이 상자 글자를 덮지 않게 끝점 조정 |
| C10 | 반영 | 로그 3행 해설에 IPACCESSLOGP(TCP·UDP, 포트)·IPACCESSLOGDP(ICMP, 유형·코드)·IPACCESSLOGNP(그 밖) 구분 |
| C11 | 반영 | 케르크호프스의 원리 괄호 풀이, "하이퍼큐브의 부분 공간" 표현 삭제(비트 패턴 설명으로 대체) |
| C12 | 반영 | 그림 K09-6 관리 PC → ACL 10 선에 화살촉 |
| C13 | 반영 | 12.4절 첫머리에 SYN Flood 원리 문단(백로그 큐, SYN_RECV, 정상 SYN 거절, 필기 SECTION 19 6절 링크)과 TCP Intercept 한 문장 정의 추가 |
| P9 | 반영 | 9절 8행 해설에 "`established`는 TCP에만, UDP·ICMP는 포트·메시지 유형으로 따로, 상태 검사 방화벽(IOS 영역 기반 방화벽)" 추가 → 24번 모범답안의 두 요소 근거 생김 |
| P10 | 반영 | C13으로 23번 "SYN Flood 원리 2.5점"의 근거 생김 |

## 문제편

| 번호 | 반영 | 내용 |
|---|---|---|
| P1 | 반영 | 23번 지문에서 "(intercept, watch)"를 빼고 "SYN Flood 원리를 쓰고 … 두 동작 모드로 나누어 서술"로. 해설의 ACL 160 설정 3줄(29번 답)을 지우고 개념편 12.4절 안내로. 모드 이름 없이 동작만 써도 동작 점수 인정. 14번 해설의 `ip tcp intercept mode intercept|watch`도 29번 답을 주지 않게 "전역 설정에서 고르며 기본은 intercept"로 |
| P2 | 반영 | 07번: `username netops password 7 096E454A4B53` → 원문 `Bk#26`(오프셋 09, 키 `,.iye`). 직접 XOR로 생성·역산 검산. 해설·정답표 갱신. 개념편 심화 예시(`cisco`)는 유지 |
| P3 | 반영 | 19번: ACL 140(`permit tcp any 203.0.113.0/24` → `deny tcp eq 22` → `deny udp eq snmp` → `permit udp eq domain`)으로 바꾸고 (가) SSH 통과(첫 일치) (나) SNMP 차단(셋째 줄) (다) ping 차단(암묵적 거부) 세 판단을 요구. 채점 7.5 + 2 + 1.5 + 1 = 12 |
| P4 | 반영 | 27번: 이름 `EDGE-IN`, 기관 대역 192.0.2.0/24, 웹 HTTPS만, DNS UDP 53, 협력사 203.0.113.0/28 → 관리 서버 SSH(와일드카드 0.0.0.15 계산), 공격자는 웹 서버만 차단(DNS 질의는 허용)이라는 비틀기. 그림 K09-P2 다시 그림(렌더 확인). 채점 1 + 2.5 + 1.5 + 1.5 + 2 + 2.5 + 1.5 + 1 + 2.5 = 16 |
| P5 | 반영 | 29번: 지문에서 "TCP Intercept"와 "반쯤 열린 연결"을 빼고 "서버 설정을 바꾸지 않고 경계 라우터에서 보호하는 설정"으로. 출력 전면 교체(ACL `COUNT-IN`, HTTPS 서버 192.0.2.44, NTP·ICMP·기타 TCP 잡음 줄, `ss -tan` 원출력에 SYN-RECV·ESTAB 혼재 + `wc -l` 4097). 모범답안 ACL 185·443. 머리 태그 "DoS 분석" → "트래픽 분석". 배점 16 유지 |
| P6 | 유지 | 리뷰 권고대로 20번 유지 |
| P7 | 반영(2문항) | 05번 → VTY 0~4만 access-class가 있는 설정을 주고 빠진 라인 범위와 명령을 묻는 판독형(1 + 2점). 08번 → `show ip interface G0/1` 출력에서 근거 줄(`Directed broadcast forwarding is enabled`)을 찾고 명령·모드를 쓰는 판독형(1 + 1.5 + 0.5점). 04·06·09·16은 단답 성격상 유지 |
| P8 | 반영 | 10번 태그 "불필요 서비스" → "IP 옵션", 13번 "스푸핑 방지" → "인터페이스 명령" |

빠른 정답표 05·07·08·19·27·29 값 갱신(위치 그대로). 배점 합: 단답 18×3, 서술 7×12, 실무 5×16 그대로.

"3-3 묻지 않은 주제"는 이번 범위 밖(문항 수 유지). 05·08 판독형 전환으로 VTY 5~15 빈틈과 `show ip interface` 판독은 새로 다룸.

## 검사

- 태그 짝, SVG XML 파싱(두 파일 전체), id 중복: 이상 없음(27번 그림 title id는 원래대로 `k9p1t`, 20번 그림 `k9p2t`와 겹치지 않음).
- 렌더 확인: 그림 K09-6, K09-20, K09-21, K09-P2(`scratchpad/k09-student-fix/f6.png, f20.png, f21.png, fp2.png`). 겹침 없음.
- `check_terms.py`: 누락 0(편집으로 첫 등장이 옮겨 생긴 VTY·Smurf·DNS·HTTPS·NTP·브로드캐스트·RTBH 7건 해설에 병기해 해소), 비괄호 2(ACE·CAR, 원본부터 있던 것).
- `--parens`: 겹침 0(Fraggle 풀이 중첩 괄호를 콜론 문장으로 바꿔 해소). `--splits`: 0.

## 확인 필요

- `%SEC-6-IPACCESSLOGNP`(그 밖의 IP 프로토콜 ACL 로그) 메시지 이름 — 개념편 14절 로그 3행 해설. 시스코 시스템 메시지 문서로 한 번 확인 권장.
- 29번 `ss -tan state syn-recv '( sport = :443 )'` 출력의 머리글 1줄 포함 여부(state 필터 사용 시에도 머리글이 나오는 것으로 보고 4097 = 머리글 + 4096으로 썼다).

## GLOSSARY 추가 후보

- GTSM — Generalized TTL Security Mechanism
- ECMP — Equal-Cost Multi-Path
- 영역 기반 방화벽 — Zone-Based Firewall
- bogon(원어 그대로, 풀이: 인터넷에 할당·광고되지 않은 주소)
- LSRR / SSRR — Loose / Strict Source and Record Route

## 다음 사람에게

12.2 분류 ACL과 29번은 같은 판독 기법을 쓰지만 값·서비스·잡음 줄이 다르다. 개념편 예시를 바꿀 때는 문제편 05·07·08·19·27·29와 다시 겹치지 않는지 확인할 것.
