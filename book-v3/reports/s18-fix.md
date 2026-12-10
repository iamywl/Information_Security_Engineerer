# s18 네트워크 기초 — 검수 반영(fix)

상태: 완료
담당 파일: book/vol2-concepts/s18-network-basics-concept.html(C), book/vol2-concepts/s18-network-basics-problems.html(P), book/vol1-summary/s18-network-basics.html(S)
입력: book/reports/s18-review.md(지적 21, 의견 4), book/reports/s18-qa.md(누락 4, 옛 표기 2, .deep 0)
완료 지점: 전부 반영, 검사 끝.
남은 일: 없음(GLOSSARY 후보는 GLOSSARY 담당에게).

## 지적별 반영 결과

| # | 지적 | 위치 | 반영 |
|---|---|---|---|
| 1 | 체크섬 = 무결성 서술(부정확) | C 3절 함정, P05 ① | 반영. "데이터 부분의 전송 오류 검출은 TCP·UDP 체크섬"으로 고침. C 함정에 "체크섬은 비밀값이 없어 누구나 다시 계산 → 고의 변조 방지는 MAC·IPsec AH/ESP·TLS"를 한 항목으로 추가. P05 관련 개념도 같은 원리로 보강 |
| 2 | tcpdump -n / -nn(부정확) | C 12절 옵션 표 | 반영. "-n(-nn): 현행 매뉴얼에서는 -n 하나로 포트도 숫자, 옛 버전과 교재는 -n 주소만/-nn 포트까지로 구분하므로 시험은 그 구분으로 답한다". 435행 설명은 그대로 |
| 3 | 서브넷팅 연대(부정확) | C 4절 motive | 반영. "서브넷팅은 1980년대 중반에 먼저 표준화 → 1990년대 초 B 고갈 뒤 CIDR, 사설 IP·NAT". 지시대로 RFC 번호·정확한 연도는 넣지 않음 |
| 4 | P03 조건·해설 불일치(부정확) | P03 | 반영. 조건을 "스위치·라우터 포트에 연결된 링크는 각각 하나의 충돌 도메인으로 센다"로 고치고, ①·② 해설에서 B의 허브 쪽 링크가 허브 구간 전체와 한 충돌 도메인임을 밝힘. 정답 ② 유지(9개, 2개) |
| 5 | ISN "무작위"(부정확) | C TCP 헤더 표, 그림 18-19 캡션 | 반영. "외부에서 예측할 수 없게 정한다(표준 권고: 시계 값 + 연결 주소·포트와 비밀키 해시)", 캡션 "예측하기 어려운 32비트 값" |
| 6 | ACK 설명 논리 | C 플래그 표 | 반영. "첫 SYN을 뺀 모든 세그먼트(SYN+ACK 포함)에 켜진다" |
| 7 | 긴급 포인터 정의 | C TCP 헤더 표 | 반영. 순서 번호에 더하는 오프셋, 긴급 데이터 바로 다음 바이트 |
| 8 | 특권 포트 root | C 그림 18-35(구 18-34) | 반영. SVG 글자 "유닉스는 root 필요", 캡션에 "유닉스 계열 규칙, 리눅스는 CAP_NET_BIND_SERVICE 권한으로도, 윈도우는 제한 없음" 추가. 렌더 확인 |
| 9 | 1518/1522 | C 2절 함정, S 1절 | 반영. "(802.1Q VLAN 태그 4바이트가 붙으면 1522)" |
| 10 | 캡슐화 정의 | C 2절 motive | 반영. 비유 앞에 정의 한 문장 |
| 11 | PDU 정의 | C 1절 표 앞 | 반영. 표 앞에 정의 단락 추가 |
| 12 | 거리 벡터·링크 상태 정의 | C 10절 그림 18-34 앞 | 반영. 정의 두 문장(벨만-포드 / 링크 상태 광고 범람 + 다익스트라) 뒤에 "그림 말풍선은 비유" 명시 |
| 13 | "OSI 참조 모델" 옛 표기 | C 1절 motive | 반영. "OSI 7계층 참조 모델(...)". P01 발문은 관용이라 유지 |
| 14 | "매체 접근 제어" 오탐 | C 1절 표 | 원고 유지(검수 지시). GLOSSARY 후보로 넘김 |
| 15 | "암호학(Cryptology)적으로" | C 6절 SYN Flood 단락 | 반영. "상태 정보를 비밀키 해시로 계산해 서버 ISN 안에 넣어 두는 기법" |
| 16 | 링크 로컬 ≠ APIPA | P10 ④ | 반영. "링크 로컬 주소(윈도우에서는 APIPA[Automatic Private IP Addressing])" |
| 17 | 원어 누락 LAN·FTPS(qa 4건) | C 1절, C 11절, P04 ②, S 함정 2 | 반영. C는 "LAN(Local Area Network)을 VLAN(Virtual LAN)으로" 문장으로 풀고 첫 등장에 병기. FTPS는 "FTP over SSL/TLS, SSL은 Secure Sockets Layer". P·S는 대괄호 병기 |
| 18 | S 그림 2 TCP 플래그 6개 | S 그림 2 캡션 | 반영. 상자 폭(97.8px)이 좁아 SVG는 두고 캡션에 "U A P R S F 앞에 CWR·ECE가 더 있다(8비트)" |
| 19 | DHCP 동작 없음 | C 7절 끝 새 h3 | 반영. "DHCP: 주소를 자동으로 받는 네 단계" — motive, 정의, 그림 18-26(DORA 메시지 순서도, 포트·브로드캐스트 표시), 단계 목록(Request도 브로드캐스트인 이유, NAK), 임대 갱신(절반 경과 시 유니캐스트 Request), 169.254 연결, 함정(순서·67/68·Rogue DHCP·Starvation → SECTION 19 DHCP 스누핑). 13절 정리와 S ARP 카드(→"ARP 계열 · DHCP")에도 한 줄씩 |
| 20 | .deep 0개 | C | 반영. 후보 7개 모두 작성(아래) |
| 21 | 그림 번호 | C | DHCP 그림 삽입으로 기존 18-26~18-35를 18-27~18-36으로 다시 매김(캡션만, 본문 교차참조 없음 확인) |

### .deep 7개(C)

1. 겹치는 단편은 누구 말이 맞는가 — 재조립 키, OS별 정책 차이, IDS 회피 원리, 대상 기반 재조립·정규화, IPv6는 겹침 시 전체 폐기 (그림 18-9 뒤)
2. 인터넷 체크섬의 계산과 한계 — 1의 보수 합 예(0xF000 + 0x1234 → 0xFDCA, 검산함), 의사 헤더의 목적, 순서 바뀜 미검출, 비밀값 없음 → MAC 필요 (3절 함정 뒤)
3. ISN은 왜 예측할 수 없어야 하나 — 블라인드 스푸핑 절차, r-명령 신뢰, 세션 하이재킹, 시계 + 4-튜플·비밀키 해시, 경로상 공격자에겐 무력 (3-way handshake 단계 뒤)
4. SYN 쿠키는 32비트에 무엇을 담나 — 5비트 시간 카운터·3비트 MSS 색인·24비트 해시(단순화 명시), 검증 절차, 옵션 손실, 큐 넘칠 때만 사용, 대역폭 홍수는 못 막음
5. 순서 번호 공간이 한 바퀴 돌 때 — 2^32 바이트, 10Gbps 약 3.4초·1Gbps 약 34초(검산함), PAWS (TIME_WAIT 단락 뒤)
6. 최장 프리픽스 일치가 경로 하이재킹의 지렛대 — 203.0.113.0/24 대 /25 두 개, RPKI 경로 출처 검증, 프리픽스 필터, 출처 검증의 한계 (그림 18-32 뒤)
7. 무한 카운트는 왜 생기고 링크 상태에는 왜 없나 — D_x(y) = min{c(x,v)+D_v(y)}, A–B–C 예(3, 4, 5 … 16), 스플릿 호라이즌의 한계, 다익스트라 음수 비용 전제, 위조 링크 상태 광고 위험 (무한 카운트 단락 뒤)

## 의견 처리

| 의견 | 판단 |
|---|---|
| OSPF "대역폭 기반 비용" | 반영. "비용(보통 대역폭으로 계산)" |
| 백로그 큐 / SYN 큐 | 반영. C 3-way 2단계와 P32 모범답안에 "리눅스는 SYN 큐와 accept 큐를 구분" 한 구절 추가 |
| tcpdump 출력 TS 옵션 | 반영. 출력 앞에 "3행부터도 options [nop,nop,TS …]가 찍히지만 생략" 단락 |
| MAC "Media" vs "Medium" | 원고 유지(GLOSSARY 주표기 따름). 이칭 추가 여부는 GLOSSARY 담당 판단 |

## 문제편

- 문제 36(필기 28, 실기 8) 그대로. 정답 분포 ①②③④ 각 7, 빠른 정답표 변경 없음. 고친 문제: 03(조건·해설, 정답 ② 유지), 05(① 해설·관련 개념), 04(② 해설 병기), 10(④ 해설), 32(모범답안·관련 개념).
- 고친 문제는 다시 풀어 정답이 유일함을 확인했다. 나머지는 검수자의 전수 재계산(체크섬·단편·서브넷·순서 번호) 결과를 따랐다.

## 검사 결과

- 태그 짝, SVG XML 파싱(C 36·P 2·S 6), id 중복: 위반 없음. 그림 36개, figure/figcaption 수 일치, 번호 18-1~18-36 연속.
- .deep: C 7개(P·S 0개, 규칙상 개념편 기준).
- check_terms: 누락 1(오탐), 옛 표기 1(오탐), 보류 5(TLS·ESP 기존 보류). `--parens` 0, `--splits` 0.
  - 오탐 1: C 그림 18-35 캡션 "CAP_NET_BIND_SERVICE"의 BIND를 DNS 서버 BIND로 잡음.
  - 오탐 2: "매체 접근 제어"(검수 지시로 유지).
- 렌더: 새 그림 18-26(DHCP), 고친 그림 18-35(포트) — 글자 넘침·겹침 없음.

## GLOSSARY 추가 후보

- 매체 접근 제어	Medium Access Control	MAC			s18 (검수 제안. MAC 주소 행의 이칭에 "Medium Access Control" 추가도 검토)
- 링크 상태 광고	Link State Advertisement	LSA	 		s18 (기존 LSA 행 = Local Security Authority와 충돌. 원고 본문은 약어 없이 "링크 상태 광고(Link State Advertisement)"로 씀. 그림 18-34 SVG에는 기존대로 "LSA")
- 의사 헤더	Pseudo Header				s18
- 벨만-포드 알고리즘	Bellman-Ford Algorithm				s18
- 다익스트라 알고리즘	Dijkstra Algorithm				s18
- 최장 프리픽스 일치	Longest Prefix Match	LPM			s18
- RPKI	Resource Public Key Infrastructure	RPKI			s18
- PAWS	Protection Against Wrapped Sequences	PAWS			s18
- 가짜 DHCP 서버	Rogue DHCP Server				s18
- DHCP 고갈 공격	DHCP Starvation				s18 (s19와 표기 맞출 것)
- DORA	Discover, Offer, Request, Ack	DORA			s18
- 블라인드 스푸핑	Blind Spoofing				s18
- check_terms 예외 후보: "CAP_NET_BIND_SERVICE"의 BIND

## 확인 필요

- 서브넷팅 표준화 시기 "1980년대 중반" — C 4절 motive. 검수 보고서의 RFC 950(1985)에 기댄 기억 근거라 연도를 단정하지 않고 시기로만 씀.
- SYN 쿠키 비트 배치(5·3·24) — C .deep 4. 고전적 구성 기준, 구현마다 다름을 "전형적인 구성(단순화)"로 밝힘.
- DHCP 임대 갱신 시점 "임대 기간의 절반" — C 7절 DHCP 단락. 표준 기본값(T1 = 0.5) 기억 근거.
- ISN 시계 "약 4마이크로초" — C .deep 3. 검수 보고서와 같은 기억 근거.

## 다음 사람에게

- s19 개념편의 DHCP 스누핑 서술은 이제 C 7절 "DHCP: 주소를 자동으로 받는 네 단계"를 전제로 삼을 수 있다(Rogue DHCP·DHCP Starvation 용어를 s19와 맞출 것).
- 그림 번호가 18-26부터 하나씩 밀렸다. 다른 장이 "그림 18-26~35"를 번호로 가리키는 곳은 grep 결과 없었다.
