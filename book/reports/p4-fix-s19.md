상태: 완료
담당 파일: pilgi/vol2-concepts/s19-network-attacks-concept.html(C), s19-network-attacks-problems.html(P), pilgi/vol1-summary/s19-network-attacks.html(S), silgi/concepts/k07-network-attack-analysis.html(redirect sysctl 블록만)
입력: reports/p4-rereview-s19.md(오류 1·부정확 5·보완 6·의견 5)
완료 지점: 지적 12건, 의견 5건 처리와 검사까지 모두 끝났다. 남은 일 없음.

# s19 P4 검수 반영

## 지적별 반영 결과

| # | 심각도 | 지적 | 반영 | 위치(반영 후) |
|---|---|---|---|---|
| 1 | 오류 | PROMISC 플래그를 "가장 확실하다"고 한 것. libpcap이 켠 무차별 모드는 플래그에 나타나지 않음 | 반영. C 탐지 표의 "호스트 점검" 행을 "플래그, `ip -d link` promiscuity, 커널 로그 / PROMISC 또는 promiscuity > 0, entered promiscuous mode"로 고침. 코드 풀이 6~7행에 "플래그로 직접 켰을 때 나타남"을 넣고, 10~11행의 "캡처 프로그램 실행 시각" 문장을 "로그인·실행 기록과 시각 대조"로 바꿈. 이어서 s18 재검수 수정안과 같은 단서 한 항목을 추가함(libpcap 캡처 소켓 → 플래그에 안 보임, `ip -d link show eth0`의 promiscuity와 커널 로그로 확인, 실기 K07, 시험 통용 답). C 정리 표와 S 스니퍼 탐지 행은 "PROMISC 플래그·promiscuity 값·커널 메시지"로 고침. P 문제 12 관련 개념은 검수 수정안대로 바꿈 | C 3.3절 표·풀이, C 9절 표, S 4절 표, P q12 |
| 2 | 부정확 | send_redirects·secure_redirects도 all/인터페이스 OR인데 인터페이스 줄이 없음 | 반영. C 코드에 `eth0.secure_redirects=0`, `eth0.send_redirects=0` 두 줄을 넣고 행 번호 풀이를 1~3 / 4~6 / 7~9로 바꿈. 7~9행 풀이에 "포워딩하지 않는 호스트는 원래 리다이렉트를 보내지 않으므로 라우터를 겸하는 장비에서 의미가 큼"을 넣고, 세 옵션 모두 OR 규칙이라 인터페이스 값까지 0으로 둔다는 항목을 하나 추가함. k07에는 send_redirects eth0 줄이 이미 있었고 secure_redirects eth0 줄이 없었다. 그 줄과 secure_redirects 풀이에 OR 규칙 한 문장을 넣음 | C 4.4절 코드·풀이, k07 4.2절 sysctl 블록 |
| 3 | 부정확 | CC 공격 헤더를 no-cache로만 적음 | 반영. 출처를 단정하지 않고 "수험서와 시험 보기에는 no-store, must-revalidate가 대표 형태로 나오고 no-cache·max-age=0 변형도 있다"로 씀. 그림 19-29의 박스 위 글자는 "캐시 무효화 헤더"로, 아래 설명 줄은 "no-store, must-revalidate 등"으로 바꿈. 함정 상자에는 정밀화 한 문장을 덧붙임: HTTP 캐싱 규격에서 요청 지시자는 no-cache·no-store·max-age 등이고 must-revalidate는 응답 지시자이지만 공격 도구가 섞어 넣는다. C 정리 표와 S 표도 같은 값으로 바꿈 | C 6.7절 motive, 그림 19-29, 6장 함정, 9절 표, S 5절 표 |
| 4 | 부정확 | ARP 스푸핑과 ARP 리다이렉트를 동의어로 둠 | 반영. C 3.1절 표를 두 행으로 나눔. ARP 스푸핑은 특정 호스트 쌍의 캐시 오염, ARP 리다이렉트는 게이트웨이를 사칭한 위조 응답을 LAN 전체에 브로드캐스트하는 것이며, 원리는 같고 나열할 때 따로 센다고 적음. P 문제 11 ③ 해설은 검수 수정안대로 고치고, 관련 개념에 4분류(스위치 재밍, ARP 스푸핑, ARP 리다이렉트, ICMP 리다이렉트) 구별을 넣음. 정답 ① 유지 | C 3.1절 표, P q11 |
| 5 | 부정확 | ACK 스톰을 "서로 창 밖"으로 설명 | 반영. 그림 19-22 아래 글자를 "서로 상대의 번호를 받아들일 수 없어 버리고"로 바꿈. 심화 상자에 방향별 이유를 넣음: S 쪽은 seq 1010 < RCV.NXT 1025라서 창 밖이고, C 쪽은 seq 5050이 창 안이지만 ack 1025가 SND.NXT 1010을 넘으므로 받아들일 수 없다. 두 경우 모두 TCP는 세그먼트를 버리고 ACK를 보낸다. P 문제 20 ③ 해설도 같은 취지로 고침. 정답 ② 유지 | C 그림 19-22, 5장 심화, P q20 |
| 6 | 부정확 | 플로 표 단편 행 `(fragment) … 1,480` | 반영. `192.0.2.53 - 203.0.113.10 - UDP(단편) 1,500`으로 바꿈. 풀이에 3,542B → 1,500·1,500·582 분할, 뒤 단편은 포트가 비지만 출발지 IP는 남음, 그래서 "포트 53" 조건만으로는 걸러지지 않는다는 내용을 넣음(1,480+1,480+562 = 3,522 = 3,542−20으로 검산) | C 7절 플로 표·풀이 |
| 7 | 보완 | DRDoS 이름이 없음 | 반영. C 7절 정의 문단에 DRDoS(Distributed Reflection Denial of Service, 분산 반사 서비스 거부 공격)의 정의와 DDoS와의 차이(봇이 직접 보내지 않음, 출발지가 정상 서버, 위조가 전제)를 넣음. 7절 함정, 그림 19-23("반사·증폭(DRDoS)"), 9절 표, S 그림 7 캡션, P 문제 28 관련 개념에도 넣음 | C 7절·9절·그림 19-23, S 그림 7, P q28 |
| 8 | 보완 | Hulk·Hash DoS, Slow HTTP 계열 이름이 없음 | 반영. C 6.7절 끝에 표 하나(공격/방법/로그 단서/대응)를 넣음: Hulk DoS(HULK, HTTP Unbearable Load King)와 Hash DoS. 6.8절 motive와 함정에 Slowloris(Slow HTTP Header DoS), RUDY(Slow HTTP POST DoS), Slow Read(Slow HTTP Read DoS)를 병기함. 그림 19-23 응용 계층 칸에 Hulk·Hash DoS·"Slow Read (Slow HTTP)"를 넣고 렌더해 겹침이 없음을 확인함. 9절 표에 Hash DoS 행을 넣고 GET Flood 행에 Hulk를 넣음. S 5절 표에 Hulk·Hash 두 행을 넣고 Slow HTTP 이름을 병기함 | C 6.7·6.8절, 그림 19-23, 9절 표, S 5절 표 |
| 9 | 보완 | Bonk·Boink 차이가 없음 | 반영하되 단정하지 않음. "국내 수험서는 흔히 이렇게 구별한다"로 시작해 Bonk와 Boink를 구별하는 설명을 넣고, "도구마다 세부 동작은 차이가 있다"는 단서를 붙임 | C 6.2절 motive |
| 10 | 보완 | Tiny Fragment·Fragment Overlap이 없음 | 반영(메인 결정: s19). C 2.9절 회피 기법 표의 단편화 행 방법 칸에 ①과 ②의 원리를 넣음. 대응 칸에는 TCP 헤더를 다 담지 못하는 첫 조각 차단, 겹치는 조각 차단, 오프셋 필드 값 1(8바이트 위치)인 TCP 조각 차단을 넣음 | C 2.9절 표 |
| 11 | 보완 | icmp_echo_ignore_broadcasts 기본값 1 | 반영(C). 4행 풀이에 "최근 커널은 기본값이 이미 1이므로 점검에서는 0으로 바뀌지 않았는지 본다"를 넣음. P 582·931은 "켜 둔다"는 대책 서술로서 틀리지 않아 그대로 둠 | C 6.4절 풀이 |
| 12 | 보완 | Memcached 응답 형태 | 반영. 표 셀에 "응답은 IP 단편이 아니라 약 1,400바이트 UDP 데이터그램 여러 개, 모두 출발지 포트 11211"을 넣음(k19 Fable 확정 사실) | C 7절 벡터 표 |

## 의견 처리

| 의견 | 판단 |
|---|---|
| land 어원 "자기 땅" | 반영. 어원 문장을 "이름은 이 공격을 처음 퍼뜨린 공격 도구의 이름(land)에서 왔다고 흔히 설명한다"로 바꿈. land.c와 연도는 쓰지 않음 |
| NTP `restrict … kod` + limited | 반영하지 않음. 관용 예시이고, k19 문장과 맞추는 일은 k19 반영본을 확인한 뒤 해도 된다. 정답에 영향이 없음 |
| P 35 monlist 4,800B | 반영하지 않음. 문제에 "계산용으로 정한 값"이라고 밝혀 둠 |
| SYN_RECV 1,024 = 백로그 | 반영하지 않음. 검수자도 고칠 필요가 없다고 봄 |
| 난이도 배분 | 변경 없음 |

## 문제 변경

- 정답 번호를 바꾼 문제 0, 추가한 문제 0. 정답 분포는 ①~④ 각 7 그대로이고 빠른 정답표도 바꾸지 않았다.
- 해설을 고친 문제는 11(③, 관련 개념), 12(관련 개념), 20(③), 28(관련 개념)이다. 다시 풀어 보니 정답은 모두 유일하다.

## 검사 결과

- 태그 짝: 4개 파일 모두 미닫힘 0, 불일치 0. SVG 파싱: C 36, P 3, S 7, k07 23개 모두 정상. id 중복 0.
- 렌더(rsvg-convert, 실제 style.css): 그림 19-22, 19-23, 19-29를 확인했고 겹침이나 넘침은 없다. 19-23의 "Slow Read (Slow HTTP 계열)"가 상자 끝에 닿아서 "Slow Read (Slow HTTP)"로 줄였다.
- check_terms.py: 누락 0. 반영 중 새로 생긴 첫 등장 누락 6건은 모두 고쳤다(ARP 캐시, 라우터, 브로드캐스트, Slow Read, 지시자, 확인 응답 번호, 반사 서버). 남은 보류 2(P의 BCP)와 비괄호 1(C 초기 비동기화)은 HEAD에도 있던 것이다.
- --parens: s19 3개 파일은 0. k07의 "수식·빈칸 1"은 HEAD에도 있던 것이고 손대지 않은 행이다. --splits: 0.

## 확인 필요

- CC 공격의 대표 헤더 값(no-store, must-revalidate). 국내 대응 자료 원문은 확인하지 못했다. 원고에는 "수험서와 시험 보기에 대표로 나온다"고만 썼다. 출처 기관은 쓰지 않았다.
- Bonk·Boink 구별: 국내 수험서에서 통용되는 설명이다(기억 근거). 원고에 "흔히 이렇게 구별한다"와 도구별 차이 단서를 달았다.
- land 어원: 공격 도구 이름에서 왔다는 설명(기억 근거). "흔히 설명한다"로 썼다.
- Tiny Fragment 대응의 "오프셋 필드 값 1인 TCP 조각 차단": RFC 1858의 권고로 기억한다(기억 근거). 원문 대조가 필요하다.
- ACK 검사(SEG.ACK > SND.NXT이면 ACK를 보내고 세그먼트를 버림): RFC 9293 문구로 기억한다(기억 근거).

## GLOSSARY 추가 후보

- ARP 리다이렉트 / ARP Redirect / / / 게이트웨이를 사칭한 위조 ARP 응답을 LAN 전체에 보내는 스니핑 기법 / s19
- Tiny Fragment 공격 / Tiny Fragment Attack / / / 첫 조각을 아주 작게 만들어 TCP 헤더 정보를 둘째 조각으로 넘기는 필터 우회 / s19
- Fragment Overlap 공격 / Overlapping Fragment Attack / / / 겹치는 오프셋으로 재조합 때 첫 조각의 헤더를 덮어쓰는 필터 우회 / s19
- 지시자 / Directive (현재 GLOSSARY에는 s22 첫 등장으로 있다. 추가는 필요 없고 참고로 적는다)

---
상태: 완료
담당 파일: s19 개념편·문제편·요약본, k07 개념편(redirect sysctl 블록 2곳)
한 일: 지적 12건을 모두 반영했다(오류 1, 부정확 5, 보완 6). 의견 5건 중 land 어원 1건만 반영했다. C는 표 1개와 행 4개를 추가하고 그림 3개(19-22, 19-23, 19-29)의 글자를 고쳤다. P는 해설 4문제를 고쳤고 정답 변경은 0이다. S는 표 행 2개를 추가하고 캡션 1개를 고쳤다. k07에는 secure_redirects eth0 줄 1개와 풀이 1문장을 넣었다.
검사 결과: 태그·SVG·id 이상 없음, 정답 분포 7·7·7·7, check_terms 누락 0, --parens·--splits 새 위반 0, 그림 3개 렌더 확인
확인 필요: CC 헤더 대표값 출처, Bonk·Boink 구별, land 어원, Tiny Fragment 오프셋 1 차단 권고, RFC 9293 ACK 검사 문구(모두 기억 근거, 원고에서는 단정하지 않음)
다음 사람에게: k19 반영본이 NTP limited를 쓰면 C 7절의 ntp.conf 예시와 맞출지 판단해야 한다. s17 C 504·1380의 PROMISC 단서는 s18 재검수가 지적했으나 이번 담당 밖이다.
