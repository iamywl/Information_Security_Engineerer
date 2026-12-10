상태: 완료
담당 파일: pilgi/vol2-concepts/s18-network-basics-concept.html(C18), pilgi/vol2-concepts/s19-network-attacks-concept.html(C19), s19-network-attacks-problems.html(P19), pilgi/vol1-summary/s19-network-attacks.html(S19), silgi/concepts/k07-network-attack-analysis.html(DRDoS 10절만)
입력: reports/p4-review-new-s18-s19.md(부정확 5, 보완 6, 의견 6), reports/p4-fix-s19.md 남은 일(ntp.conf를 k19와 맞춤)
완료 지점: 전부 끝. 남은 일 없음.

# s18·s19 신설분 검수 반영

## 지적별 반영 결과

| 지적 | 위치 | 반영 |
|---|---|---|
| A-1 부정확: Root Guard "무시" | C18 STP 문단 | 반영. 상위 BPDU가 오면 포트를 root-inconsistent 차단 상태로 두어 전달하지 않고 루트 변경을 막으며, 상위 BPDU가 그치면 **자동 복구**. BPDU를 걸러 내는 것은 별개 기능 BPDU Filter라고 밝힘. STP 문단을 정의 문단과 공격·대책 문단 둘로 나눔 |
| A-1 부정확: 그림 18-3 데이터 46 | C18 그림 18-3 | 반영. `42 ~ 1500`으로 고치고 캡션에 "태그가 붙어도 최소 프레임 64바이트 그대로라 데이터 최소는 46이 아니라 42" 추가. 렌더해 겹침 없음 확인 |
| A-1 부정확: 액세스 포트 함정과 이중 태깅 | C18 그림 18-3 캡션, 액세스 포트 행, 이중 태깅 항목, 시험 함정 | 반영. 캡션·표·함정을 "스위치가 내보낼 때(송신 기준)" 서술로 바꿈. 이중 태깅 항목에 "많은 스위치는 액세스 포트로 들어온 프레임의 태그 VID가 포트의 VLAN과 같으면 받아들인다. 이중 태깅은 이 동작을 이용한다" 추가. 함정에 "들어오는 쪽에서는 태그 달린 프레임이 액세스 포트로 들어올 수 있다" 단서 |
| A-1 보완: 브리지 ID | C18 STP 문단 | 반영. 브리지 ID(우선순위 2바이트 + MAC 6바이트)가 **가장 작은** 스위치가 루트, 기본 우선순위 32768, 공격은 우선순위 0 같은 더 작은 값 |
| A-1 보완: BPDU Guard err-disabled | C18 STP 문단 | 반영. PortFast 액세스 포트에서 BPDU 수신 시 err-disabled, 복구는 관리자 또는 errdisable 복구 타이머(Root Guard 자동 복구와 대비) |
| A-1 보완: 동적 VLAN "자리 옮겨도 유지" | C18 구성 방식 행 | 반영. 이동 유지 성질을 MAC 기반(주소 유지 시 서브넷 기반)으로 한정, 프로토콜 기반은 "같은 포트라도 상위 프로토콜(IP, IPX 등)에 따라 VLAN이 갈린다" |
| A-1 보완: MAC 플러딩 범위 | C18 VLAN 호핑 대책 문단 끝 | 반영. 테이블 고갈 영향은 스위치 전체, 뿌려지는 프레임은 자기 VLAN 포트로만 → 엿볼 수 있는 것은 같은 VLAN 트래픽뿐. "MAC 주소 테이블"은 GLOSSARY 주표기 "CAM 테이블(Content Addressable Memory Table)"로 씀 |
| B-2 부정확: DRDoS 정의에 봇넷 | C19 7절 정의 문단, 7절 함정, P19 28번 관련 개념, S19 그림 7 캡션, k07 10절 정의·그림 K07-21 제목·캡션·함정 1300행 | 반영. 정의 = 출발지 위조 + 다수의 반사 서버, 봇넷은 선택(위조 패킷을 보낼 호스트 몇 대로도 가능), 역추적이 더 어려움. C19 함정 "DRDoS = 출발지 위조 + 반사 서버(봇넷은 선택)" + "좀비 PC를 감염시켜 두지 않아도 … 공격할 수 있다는 보기는 옳다". k07 그림은 "봇넷을 쓰는 예"로 제목·캡션만 고침(도형 그대로, 렌더 확인). C19 그림 19-31의 "(또는 봇넷)"은 이미 선택 표현이라 유지 |
| B-2 부정확: Tiny Fragment "(또는 포트)" | C19 4절 단편화 행 | 반영. "(또는 포트)" 삭제. 최소 8바이트 첫 조각에는 포트까지 들어가고 플래그가 둘째 조각으로 넘어간다(RFC 1858 설명)는 서술 + 국내 수험서·보기의 "포트 번호가 둘째 조각" 서술도 Tiny Fragment로 고른다는 단서 |
| B-2 보완: Bonk·Boink "순서 번호" | C19 6절 Teardrop 문단 | 반영. 수험서·보기 표현 "순서 번호(Sequence Number)를 조작"을 병기, Bonk = 처음 뒤 모두 같은 순서 번호(흔히 1), Boink = 중간부터 같은 번호 반복. 실제 도구가 조작하는 값은 IP 조각의 단편 오프셋이라는 단서 |
| B-2 보완: TCP 반사 | C19 7절 정의 문단 뒤, 7절 함정 첫 항목 | 반영. 위조 SYN → 여러 서버의 SYN/ACK(와 재전송)가 피해자에게 몰리는 TCP 반사 한 문단. 함정 첫 항목을 "대표적인 **증폭** 공격은 UDP" + "TCP로는 DRDoS가 불가능하다는 보기는 틀린 말"로 고침. P19 28번 해설 ③("TCP는 핸드셰이크로 큰 응답을 끌어내기 어렵다")은 증폭 맥락이라 그대로 |
| p4-fix-s19 남은 일: ntp.conf | C19 7절 설정 예 | 반영. k19 반영본과 같은 설정(IPv4·IPv6 restrict에 limited, 127.0.0.1·::1 허용, disable monitor)으로 바꾸고, 코드 아래 한 문단: noquery가 monlist 차단의 핵심, limited·kod 뜻, limited가 있으면 disable monitor가 있어도 목록 수집이 계속되므로 실제 차단은 noquery. 실기편 K19로 링크 |

## 의견 처리

| 의견 | 처리 |
|---|---|
| s18 STP 포트 상태·RSTP | 반영. 차단·청취·학습·전달 상태와 RSTP(Rapid Spanning Tree Protocol, IEEE 802.1w) 한 문장 |
| s18 DTP 모드 이름·대책 명령 | 반영. dynamic auto·dynamic desirable, switchport mode access·switchport nonegotiate를 괄호로 |
| s18 음성 VLAN·하이퍼바이저 태그 링크 | 반영하지 않음. 검수자도 시험 범위 밖이라 함 |
| s18 GLOSSARY 새 용어 14개 | 아래 "GLOSSARY 추가 후보"로 넘김 |
| s19 Fragment Overlap 규격 예(플래그)와 수험서 서술(포트) | 반영. ②에 "0이 아닌 오프셋은 8바이트 단위라 규격 예는 플래그를 덮어쓰는 것, 수험서는 흔히 포트 번호를 덮어쓴다고 설명" 한 구절 |
| s19 1409행 스코어보드 R과 RUDY | 반영하지 않음. 검수자도 미확인으로 두었고, 이번 지적 범위 밖. 다음 검수 때 Apache 문서로 확인 |
| k16 Tiny Fragment Snort 예 | 충돌 없음, 조치 없음 |

## 문제·정답

- 정답·보기는 하나도 바꾸지 않았다. P18 29번 정답 ③, P19 28번 해설 ①~④ 판정 그대로. 정답표·분포 변동 없음.
- P19 28번은 "관련 개념" 문장만 고침.

## 검사 결과

- 태그 짝(html.parser), SVG XML 파싱, id 중복: 수정한 5개 파일 모두 오류 0 (SVG C18 37, C19 36, P19 3, S19 7, k07 23).
- 그림 렌더: C18 그림 18-3, k07 그림 K07-21을 rsvg-convert로 렌더해 확인. 겹침 없음.
- check_terms.py: 이번 수정으로 생긴 누락 2건(좀비 PC, MAC 주소 테이블→CAM 테이블)은 고쳐 0. 남은 것은 모두 기존 오탐: C18 "에이전트"(DHCP Relay Agent로 병기됨), "BIND"(CAP_NET_BIND_SERVICE 안의 문자열), C19 "초기 비동기화" 비괄호 1(기존), 보류 4(동형이의어).
- --parens: 0 (k07 수식·빈칸 1은 수정 전부터 있던 것). --splits: 0.

## 확인 필요

- 액세스 포트가 같은 VID 태그 프레임을 받아들이는 동작, 브리지 ID 구성·기본 우선순위 32768, 태그 프레임 데이터 최소 42바이트는 검수자 판정(일부 기억 근거)을 따랐다. IEEE 원문 미확인.
- Bonk "흔히 1", 국내 수험서의 "DRDoS는 좀비 불필요"·"TCP SYN 반사를 DRDoS 예로 듦" 서술은 검수자 기억 근거. 원고는 "교재도 있다", "보기는 옳다" 수준으로만 썼다.

## GLOSSARY 추가 후보

스패닝 트리 프로토콜(STP, Spanning Tree Protocol), RSTP(Rapid Spanning Tree Protocol), BPDU(Bridge Protocol Data Unit), 브리지 ID(Bridge ID), 네이티브 VLAN(Native VLAN), 트렁크 포트(Trunk Port), 액세스 포트(Access Port), VLAN 호핑(VLAN Hopping), 스위치 스푸핑(Switch Spoofing), 이중 태깅(Double Tagging), DTP(Dynamic Trunking Protocol), ISL(Inter-Switch Link), 저장 후 전달(Store-and-Forward), 컷스루(Cut-Through), 프래그먼트 프리(Fragment-Free), 브로드캐스트 스톰(Broadcast Storm).

---
상태: 완료
담당 파일: C18, C19, P19, S19, k07(DRDoS 10절)
한 일: 부정확 5·보완 6 전부 반영, 의견 6 중 3 반영(STP 상태·RSTP, DTP 모드·명령, Fragment Overlap 규격 예), ntp.conf를 k19와 맞춤. 그림 수정 1(18-3 숫자), 그림 제목·캡션 수정 3(18-3, K07-21, S19 그림 7). 문제 정답 변경 0.
검사 결과: 태그·SVG·id 오류 0, 렌더 2개 확인, check_terms 새 누락 0, --parens 0, --splits 0.
확인 필요: IEEE 802.1Q·802.1D·802.3 원문 미확인 항목(42바이트, 32768, 액세스 포트 태그 수용), 수험서 서술(Bonk 1, DRDoS 좀비 불필요) — 검수자 판정을 따름.
다음 사람에게: s19 1409행 Apache 스코어보드 R/W와 RUDY는 다음 검수 때 Apache 문서로 확인. GLOSSARY 후보 16개는 GLOSSARY 검수 때 등재. silgi/problems/k07 404행 해설은 DRDoS를 봇 송신량으로 계산하지만 문항 그림이 봇넷 예라 틀리지 않음(담당 밖, 수정 안 함).
