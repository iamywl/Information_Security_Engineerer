상태: 완료
담당 파일: book/pilgi/vol2-concepts/s18-network-basics-concept.html(C), book/pilgi/vol2-concepts/s18-network-basics-problems.html(P), book/pilgi/vol1-summary/s18-network-basics.html(S)
입력: book/reports/p4-rereview-s18.md (부정확 3 · 보완 4 · 의견 4)
완료 지점: 전부 끝. 남은 일 없음.

## 지적별 반영 결과

| # | 지적(심각도) | 위치 | 반영 |
|---|---|---|---|
| 1 | PROMISC 서술(부정확) | C 12절 "인터페이스 정보와 무차별 모드" | 반영. 항목 하나를 두 항목으로 나눔: ① PROMISC = 플래그로 직접 켰을 때(`ifconfig eth0 promisc`, `ip link set eth0 promisc on`) 나타남, 관리자가 켠 것이 아니면 스니퍼 의심, 시험 답 "PROMISC 보이면 스니핑 의심". ② 없다고 안심 불가: 현재 리눅스에서 tcpdump·와이어샤크가 libpcap 캡처 소켓으로 켠 무차별 모드는 플래그에 나타나지 않고 커널 내부 카운터만 오름 → `ip -d link show`의 promiscuity(1 이상)와 dmesg "entered promiscuous mode"로 확인(실기 K07). "tcpdump 등이 돌고 있다는 신호" 문장 삭제. 조건(리눅스·libpcap)을 문장에 남김 |
| 2 | 13절 정리 명령 줄(보완) | C 13절 | 반영. `ifconfig(PROMISC) · ip -d link(promiscuity)` |
| 3 | 요약 암기 카드 명령(보완) | S 7절 | 반영. `ifconfig(PROMISC, tcpdump가 켠 것은 ip -d link의 promiscuity로)` |
| 4 | ACK 플래그 문장(부정확) | C 6절 플래그 표 | 반영. "연결이 맺어진 뒤의 세그먼트에는 항상 켜진다(SYN+ACK부터). 꺼진 것은 첫 SYN과, ACK가 실린 세그먼트에 답하는 RST([R])뿐이다." 그림 18-19(옛 18-18)의 [R]과 일치 |
| 5 | VLSM 시기(부정확) | C 4절 CIDR 소절 | 반영. "한 기관 안에서도 … 쓸 수 있다. VLSM은 CIDR보다 먼저 기관 내부에서 쓰였고, CIDR는 이 생각을 기관 사이의 주소 할당과 라우팅으로 넓힌 것이다." 연도·RFC 번호는 넣지 않음(REVISION 계보 금지) |
| 6 | tcpdump [R.] 풀이(보완) | C 12절 tcpdump 6행 | 반영. 받아 줄 수 없는 SYN에 대한 거부, `ack 7001` = 출력에 없는 상대 SYN의 seq 7000 + 1, 보낸 것이 없으므로 `seq 0`, `win 0`. 수정안의 "받은 SYN의 seq 7000"은 SYN이 출력에 없으므로 "출력에 없는 상대(192.168.0.30)의 SYN"으로 표현을 바꿈 |
| 7 | VLAN 구성·관리 누락(보완, 범위 SECTION 22) | C 1절 | 반영. "충돌 도메인과 브로드캐스트 도메인" 뒤에 h3 "VLAN 구성과 관리" 신설: .motive, 한 문장 정의(VLAN 간 통신은 라우터·L3 스위치), 그림 18-3(액세스/트렁크 토폴로지 + 802.1Q 태그 4바이트 펼침), 표 5행(구성 방식: 포트 기반 정적/MAC·IP 서브넷·프로토콜 기반 동적, 액세스 포트, 트렁크 포트(ISL 한 줄), 802.1Q 태그 TPID 0x8100·PCP 3·DEI 1·VID 12, 1~4094, 1522, 네이티브 VLAN(시스코 기본 VLAN 1)), VLAN 호핑 2종(스위치 스푸핑[DTP]·이중 태깅, 한 방향·네이티브 VLAN 조건)과 대책, "VLAN은 보안 경계가 아니다 → ACL·방화벽", MAC 플러딩은 같은 VLAN 안으로 한정. h2 1절 제목·목차를 "계층 모델과 장비: OSI 7계층, TCP/IP 4계층, VLAN"으로, 1절 .trap에 VLAN 번호·태그 위치·VLAN 간 통신 함정 1항목, 13절 정리 "계층" 항목에 VLAN 한 문장. S 7절에 "VLAN" 카드(4줄) 추가. P에 필기 29번(VLAN·802.1Q, 정답 ③) 추가 |
| 의견 1 | 겹치는 단편 .deep 표현 | C 3절 .deep | 반영. "재조립 절차 예시에서 나중에 온 사본을 쓴다고 적었을 뿐 … 강제하지 않았고" |
| 의견 2 | netstat -p root 권한 | C 12절 | 반영. "다른 사용자의 프로세스까지 보려면 root 권한 필요" |
| 의견 3 | CSMA/CD·CSMA/CA, ARQ 방식 | — | 반영하지 않음. 필기 비중이 낮고, CSMA/CA는 s21(무선랜)이 자연스럽다는 검수 의견에 동의. s21 담당 판단으로 넘김 |
| 의견 4 | 스위치 전달 방식·STP | C 1절 | 반영. VLAN 소절 뒤 h3 "스위치의 전달 방식과 스패닝 트리": 표 3행(저장 후 전달·컷스루·프래그먼트 프리), STP 정의·루프/브로드캐스트 스톰·BPDU·루트 브리지 탈취와 BPDU Guard·Root Guard 한 문단. 그림 없음 |

## 그림·번호 변경

- 새 그림 1개: C 그림 18-3(VLAN). 렌더해 겹침 없음 확인(/tmp/claude-1000/p4-fix-s18/vlan.png).
- 기존 그림 18-3~18-36 → 18-4~18-37로 캡션 번호를 하나씩 미룸(본문 안 "그림 18-n" 상호 참조는 원래 없었음, 다른 HTML에서 s18 개념편 그림 번호를 참조하는 곳도 없음). svg id(f18-7t 등)는 그대로라 번호와 어긋나지만 화면에 보이지 않는다.
- 검수 보고서(p4-rereview-s18.md)의 그림 번호 18-3 이상은 이제 +1이다.

## 문제편

- 필기 29번 신설(VLAN·802.1Q, 옳지 않은 것: ③ "VID 12비트이므로 4,096개 모두 사용 가능" — 0·4095 예약). 해설에 원어 병기(액세스 포트, TPID·PCP·DEI·VID, 이중 태깅, 네이티브 VLAN, 트렁크 포트, VLAN 호핑, 스위치 스푸핑)와 관련 개념.
- 실기 29~36 → 30~37로 번호 이동(id, q-no, h2, 빠른 정답표). 실기 문항 안에 다른 문항 번호를 가리키는 문장은 없음.
- 리드 문장: 37문제, 1~29 필기, 30~37 실기, "29번은 장비 영역 보강" 한 줄.
- 정답 분포: 필기 29문항 ① 7 · ② 7 · ③ 8 · ④ 7(차이 1 이내). 빠른 정답표 필기 29칸이 본문 정답과 전부 일치(스크립트 대조).

## 검사 결과

- 태그 짝: 세 파일 오류 0. SVG 파싱: C 37 · P 2 · S 6 모두 통과. id 중복 0.
- check_terms.py: P 0, S 0, C 누락 2(에이전트 1796행 "DHCP 릴레이 에이전트(DHCP Relay Agent)" 안, BIND 2254행 "CAP_NET_BIND_SERVICE" 안 — 둘 다 이번 수정 전부터 있던 오탐). 새로 생긴 누락(NAC·TTL·VLAN·LAN·FCS)은 모두 병기로 해소.
- --parens 0, --splits 0.

## 확인 필요

- 없음(이번에 새로 쓴 사실 가운데 확신이 낮은 것은 넣지 않았다). 참고로 기억 근거로 쓴 것: 802.1Q 태그 비트 배치(TPID 16·PCP 3·DEI 1·VID 12, VID 0 = 우선순위 전용·4095 예약), 시스코 네이티브 VLAN 기본값 1, DTP·ISL, 이중 태깅의 한 방향·네이티브 VLAN 조건, 전달 방식 3종의 판단 시점(6바이트·64바이트), BPDU Guard·Root Guard 역할. 검수 때 함께 봐 주면 좋다.

## GLOSSARY 추가 후보

| 한글 | 원어 | 약어 | 첫등장장 |
|---|---|---|---|
| 액세스 포트 | Access Port | | s18 |
| 트렁크 포트 | Trunk Port | | s18 |
| 네이티브 VLAN | Native VLAN | | s18 |
| VLAN 호핑 | VLAN Hopping | | s18 |
| 스위치 스푸핑 | Switch Spoofing | | s18 |
| 이중 태깅 | Double Tagging | | s18 |
| L3 스위치 | Layer 3 Switch | | s18 |
| 스패닝 트리 프로토콜 | Spanning Tree Protocol | STP | s18 |
| 브로드캐스트 스톰 | Broadcast Storm | | s18 |
| 저장 후 전달 | Store-and-Forward | | s18 |
| 컷스루 | Cut-Through | | s18 |
| 프래그먼트 프리 | Fragment-Free | | s18 |
| (약어) TPID / PCP / DEI / VID / DTP / ISL / BPDU | Tag Protocol Identifier / Priority Code Point / Drop Eligible Indicator / VLAN Identifier / Dynamic Trunking Protocol / Inter-Switch Link / Bridge Protocol Data Unit | | s18 |

## 다음 사람에게

- 메인 세션: PROMISC 단서를 s19 C 639~660·P 304, s17 C 504·1380, k06 C 1484에도 넣을지 결정(검수 보고서 "같은 사실이 걸린 다른 장"). 이번 작업은 s18만 고쳤다.
- VLAN 호핑은 필기·실기 어디에도 따로 다룬 곳이 없다(k07에도 없음). C 본문의 "(실기 K07)" 연결은 PROMISC 확인 문장에만 붙였고, VLAN 호핑에는 붙이지 않았다. 실기 k07 또는 k09(라우터·스위치)에 넣을지 검토.
- 다른 문서가 "s18 문제편 36문제"나 실기 29~36번을 가리키면 30~37로 바뀐 것을 반영해야 한다(HTML 안에서는 찾지 못함, PROGRESS 표기 확인 필요).
- 작업 트리에 다른 에이전트의 미커밋 변경(s19·s26·s29·k 문제편 등)이 함께 있다. s18 세 파일만 골라 커밋할 것.
