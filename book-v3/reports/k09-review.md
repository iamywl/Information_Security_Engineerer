상태: 완료
담당 파일: book/silgi/concepts/k09-router-security.html, book/silgi/problems/k09-router-security-problems.html (읽기 전용 검수, 원고는 고치지 않음)
완료 지점: KISA N-01~N-38 대조, 개념편 1~15절, 문제 01~30 모두 판정 완료(2026-12-08)
남은 일: 없음(아래 지적의 반영은 집필자 몫)

## 0. 판정 요약

- 오류 1 / 부정확 5 / 보완 8 / 의견 4.
- 오류는 11절 uRPF strict 설정 한 곳이다(외부 인터페이스에 `allow-default` 없이 적용 — 기본 경로만 있는 경계에서는 인터넷 출발지 패킷이 전부 폐기된다). 문제 13·22와 15절 표에 파급.
- 문제 30개 재풀이: 정답이 바뀌는 문제 없음. 해설 문장 보정 3건(13, 25, 28), 표기 보정 1건(30).
- KISA 대응표(14절) 38행: 항목명·중요도·수치 기준 전부 원문과 일치.

## 1. 대조에 쓴 원문

| 대상 | 원문 | 확인 방법 |
|---|---|---|
| KISA N-01~N-38 | 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 05. 네트워크 장비 | k04가 내려받은 텍스트 사본(scratchpad/k09-write/guide.txt 17054~20520행)을 항목별로 추출해 판단 기준·Cisco IOS 조치 전수 대조. 사이트 재다운로드는 하지 않았다 |
| 빈 ACL, 인터페이스·방향당 1개, 라우터 발신 패킷, 표준 ACL 마스크 생략, 번호 ACL 한 줄 삭제 | Cisco IOS XE "IP Access List Overview"(sec-access-list-ov) | WebFetch 확인 |
| ACL 번호 범위 | Cisco "Configure IP Access Lists"(23602) | WebFetch 확인 |
| TCP Intercept 기본 모드·watch-timeout | Cisco IOS Security Command Reference(sec-cr-i3) | WebFetch 확인 |
| uRPF `allow-default` | Cisco IOS IP Switching Command Reference(isw-i1), uRPF 설정 가이드(xe-16 cfg-unicast-rpf) | WebFetch 확인 |
| exec-timeout 기본값, directed-broadcast 기본값, GTSM, OSPF·BGP MD5, 유형 9 권고, 소형 서비스 기본값 | Cisco Guide to Harden Cisco IOS Devices(13608-21) | WebFetch 확인 |
| 로그·show 출력 형식, 권한 수준 0, RIP passive-interface, 옛 uRPF 명령의 변환 | — | (기억 근거) 원문 미확인 |

## 2. KISA N-01~N-38 대조 결과

- 14절 대응표의 항목명 38개: 원문 상세 페이지 제목과 일치. (원문은 목차 표와 상세 페이지의 제목이 다른 곳이 있다 — N-03 "가용/사용", N-05 "사용자, 명령어별 권한 수준 설정/사용자·명령어별 권한 설정", N-07 "세션 종료 시간 설정/Session Timeout 설정". 원고는 상세 페이지 쪽을 따랐고 문제없다.)
- 중요도(상·중·하) 38개: 일치. N-16만 "하".
- 수치 기준: N-04 "5회 이하", N-07 "10분 이하", N-18 "영어 대·소문자, 숫자, 특수문자 중 3종류 이상 조합 8자리 이상" 일치. "수치가 있는 항목은 세 개"라는 서술도 맞다.
- N-22 조치 예시 ACL(0/8, 10/8, 127/8, 169.254/16, 172.16/12, 192.0.2/24, 192.168/16, 224.0.0.0 15.255.255.255, permit ip any any, 외부 인터페이스 in): 11절 목록과 일치. 240/4와 자기 대역은 원고가 덧붙인 것이며 본문에 그렇게 밝혀져 있다.
- N-23 "ACL, Rate limiting, TCP Intercept(Intercept·Watch, 30초, Intercept가 메모리·CPU 더 사용)": 12절과 일치.
- N-09 AUX 조치(`no exec`, `transport input none`, `exec-timeout 0 1`), N-16 timestamp 두 형태, N-13 `logging buffered 16000`, N-19 `snmp-server community 문자열 RO ACL번호`, N-26·N-36의 신·구 명령 병기: 일치.

## 3. 집필자 "확인 필요" 5건 판정

1. **N-21 `no service tftp`** — KISA 원문 조치 예시는 실제로 `Router(config)# no service tftp` 한 줄이다(원문 확인). 이 표기는 IOS 명령 참조에서 찾지 못했다(Cisco 하드닝 가이드·명령 참조 열람 범위에 없음, 부재 증명은 미확인·기억 근거). IOS에서 라우터를 TFTP 서버로 만드는 전역 명령은 `tftp-server flash:파일 [ACL]`이므로 원고의 기술 서술("tftp-server … 설정을 지운다, 써야 하면 ACL")은 유지한다. 다만 시험·점검 보고서는 KISA 표기를 그대로 인용할 수 있으므로 아래 [보완] B-1대로 한 줄 병기한다.
2. **IOS 출력·로그 형식** — `%SEC_LOGIN-4-LOGIN_FAILED`, `%SEC_LOGIN-1-QUIET_MODE_ON`(실제 메시지는 끝에 `[ACL: sl_def_acl] at …`가 더 붙는다. 원고는 `…`로 생략했으므로 문제없다), `show ip ssh` 2줄, `crypto key generate rsa` 출력, `%SEC-6-IPACCESSLOGP`/`IPACCESSLOGDP`, `%SYS-5-CONFIG_I`, `show ip interface`의 각 줄, 표준 ACL의 `wildcard bits` 표기: 실제 형식과 부합(기억 근거). `show ip ospf interface`는 B-6 참조.
3. **ACL 주소 정규화(7절 심화)** — IOS가 입력 시 무시 비트를 0으로 바꿔 저장하는 동작은 표준·확장 ACL 공통으로 관찰되는 동작이다(기억 근거, Cisco 문서의 명시 문장은 찾지 못함 — 미확인). "많은 IOS 버전은"이라는 현재 한정 표현이면 충분하다. 수정 불요.
4. **빈 ACL 동작(6절 trap, 10절, 15절)** — Cisco 원문 확인: "If an access list is referenced by a name, but the access list does not exist, all packets pass." / "An interface or command with an empty access list applied to it permits all traffic into the network." 수정 불요.
5. **TCP Intercept(12.4절)** — Cisco 원문 확인: 기본 모드 intercept, `watch-timeout` 기본 30초. KISA N-23 설명과도 일치. "플랫폼·IOS 판에 따라 미지원" 한정도 타당. 수정 불요.

## 4. 직접 재계산한 것

- 유형 7: 키 문자열 53글자 확인. `02050D480809` → cisco, `08131C5B1D1C175645` → R0uter!7 (스크립트 복호 일치). KISA 원문 예시 `0822455D0A1648121C0A0E082F` → cisco-enable(참고).
- 유형 5: `openssl passwd -1 -salt k9Qz 'R0uter!7'` → `$1$k9Qz$3VhuxfJNy5Zc1EY2BYpPU.` — 그림 K9-4의 `$1$k9Qz$3VhuxfJN…`과 앞부분 일치.
- 와일드카드: /18 → 0.0.63.255(172.16.64.0~127.255), 192.168.40.0 0.0.7.255 → ~47.255·2,048개, 172.20.16.0 0.0.15.255 → 16~31, 192.168.10.1 0.0.0.254 → 홀수, 172.16.32.0 0.0.15.255 → 32~47, 10.1.4.0 0.0.3.255 → ~10.1.7.255·1,024개, 192.168.1.16~31 → 0.0.0.15, 192.168.10~14의 3블록 분할, /12 → 0.15.255.255(172.16~172.31), 224.0.0.0 15.255.255.255 → 224~239: 전부 맞다.
- 그림 K9-5: 감시 창 60초, 5번째 실패 40초, 조용한 모드 40~160초, 로그의 "timeleft … 20 secs"(60−40): 서로 일치.
- 문제 28 수정안의 최종 순서(20·30·50·60), 문제 29의 30·40행 분류 논리, 문제 30의 네 오류: 재풀이 일치.

## 5. 지적 사항

### 5.1 오류

- [심각도: 오류] 개념 11절 uRPF 설정 예(`ip cef` 아래 pre 3행, 그 해설 "3행", 그림 K9-21 주석 "기본 경로는 기본으로 검증 근거로 쓰지 않는다", 심화 상자) — 그림 K9-21의 라우팅 테이블은 외부로 가는 경로가 `0.0.0.0/0 → G0/0` 하나뿐인데, 외부 인터페이스 G0/0에 `ip verify unicast source reachable-via rx`만 걸었다. 원고가 스스로 적은 대로 IOS는 `allow-default`가 없으면 기본 경로로만 닿는 출발지를 폐기하므로, 이 설정을 그대로 넣으면 인터넷 출발지(구체 경로가 없는 모든 주소) 패킷이 전부 버려진다. 위조 패킷(10.10.5.5)만 버린다는 그림의 설명과 설정이 맞지 않는다. — 수정안: ① 3행을 `ip verify unicast source reachable-via rx allow-default`로 바꾸고 해설에 "기관 경계처럼 바깥 경로가 기본 경로 하나뿐이면 `allow-default`를 붙여야 정상 인터넷 트래픽이 통과한다. 이때도 출발지 10.10.5.5는 더 구체적인 경로(→ G0/2)가 있어 G0/0에서 폐기된다"를 넣는다. ② "옛 표기는 `ip verify unicast reverse-path`다"는 "옛 명령 `ip verify unicast reverse-path`는 기본 경로를 검증에 쓰는 strict 동작이었다(새 문법의 `rx allow-default`에 해당)"로 고친다(뒤 절반 "rx allow-default로 변환"은 기억 근거). ③ 15절 표 "uRPF strict" 행에 "(기본 경로만 있는 경계는 `allow-default` 추가)" 병기. ④ 내부 인터페이스(G0/2) strict 예를 한 줄 더하면 allow-default 없이 성립하는 예가 된다. — 근거: Cisco IOS IP Switching Command Reference, `ip verify unicast source reachable-via {any | rx [l2-src]} [allow-default] [allow-self-ping] [access-list]`: "Normally, sources found in the FIB but only by way of the default route will be dropped. Specifying the allow-default keyword option will override this behavior." / Cisco uRPF 설정 가이드의 단일 ISP 예는 `ip verify unicast reverse-path` + 기본 경로이며 "Unicast RPF works with a single default route".

### 5.2 부정확

- [심각도: 부정확] 개념 2절 "자주 틀리는 점" 3번째 — "레벨은 0~15의 16단계이고 기본으로 정의된 것은 1과 15다" — IOS가 미리 정의한 수준은 0·1·15 세 개다(0은 disable·enable·exit·help·logout 다섯 명령). KISA N-05 주석이 "레벨 1과 레벨 15는 기본적으로 정의"라고 쓴 것을 옮긴 문장이다. — 수정안: "기본으로 명령이 배정된 것은 0(disable·enable·exit·help·logout), 1(사용자 EXEC), 15(특권 EXEC)이고 2~14는 관리자가 정의한다. KISA 가이드는 1과 15만 든다." — 근거: Cisco 권한 수준 문서(기억 근거), 하드닝 가이드의 "levels 0, 1, and 15" 언급.
- [심각도: 부정확] 개념 2절 "자주 틀리는 점" 2번째 — "show 명령은 특권 EXEC에서 입력한다" — show는 EXEC 명령이고 사용자 EXEC에서도 일부(`show version`, `show ip interface brief` 등)가 된다. 바로 아래 문장("사용자 EXEC에서는 show running-config를 볼 수 없다")과도 결이 어긋난다. — 수정안: "show 명령은 EXEC 모드(사용자·특권)의 명령이다. 설정 모드에서는 앞에 do를 붙인다. 설정 내용을 보는 show running-config 등은 특권 EXEC에서만 된다."
- [심각도: 부정확] 개념 13절 7행 해설과 문제 25 모범답안 마지막 문장 — "passive-interface … PC가 라우팅 갱신을 엿듣거나 이웃인 척하는 것을 막는다"를 프로토콜 구분 없이 썼다. OSPF는 Hello를 주고받지 않아 이웃 자체가 생기지 않으므로 맞지만, RIP의 passive-interface는 송신만 멈추고 수신은 계속하므로 위조 갱신 주입을 막지 못한다. — 수정안: 13절에 "RIP에서는 보내기만 멈추고 받는 것은 계속하므로, 위조 갱신 주입은 인증이나 수신 경로 필터(distribute-list in)로 막는다" 한 문장 추가. 문제 25는 지문이 "OSPF 등"이므로 모범답안의 "이웃인 척 갱신을 주입하는 것을 막는다" 앞에 "OSPF에서는"을 넣는다. 정답·채점 기준은 그대로. — 근거: Cisco RIP passive-interface 동작(기억 근거).
- [심각도: 부정확] 문제 28 모범답안 (나) — "20·30번과 일치할 TCP 패킷은 모두 10번에서 먼저 일치하므로" — 20번은 목적지가 any여서 203.0.113.0/24 밖(예: 라우터 자신의 외부 주소 198.51.100.2)으로 가는 텔넷은 10번을 지나 20번에 닿는다. "모두"가 틀린다. — 수정안: "기관 대역(203.0.113.0/24)으로 가는 TCP는 모두 10번에서 먼저 일치하므로, 서버로 가는 텔넷(20번)과 웹(30번)은 그 아래까지 내려오지 않는다." 정답은 바뀌지 않는다.
- [심각도: 부정확] 개념 도입부(HTML 13행) — "Ingress 필터링과 Smurf 공격의 원리는 필기 SECTION 19의 6절" — 필기 s19에서 Ingress·Egress·BCP 38 설명은 4절(스푸핑, concept 834~835행)에 있고 6절에는 Smurf만 있다. 같은 장 11절은 "SECTION 19의 4절"로 바르게 걸었다. — 수정안: "Ingress 필터링의 원리는 필기 SECTION 19의 4절, Smurf 공격의 원리는 6절"로 나누고 링크도 #s4, #s6 둘로.

### 5.3 보완

- [심각도: 보완] B-1. 개념 5절 표 TFTP 행(N-21), 14절 대응표 N-21 행 — KISA 원문 조치 예시 표기가 빠져 있다. — 수정안: 5절 표 "끄는 명령" 칸 끝에 "KISA 가이드의 조치 예시는 `no service tftp`로 적혀 있다(IOS 명령 참조에서는 확인되지 않는 표기). 점검 답안에서 가이드를 인용할 때는 그 표기를, 실제 장비에서는 `no tftp-server …`를 쓴다." — 근거: KISA 원문 N-21 Step 2.
- [심각도: 보완] B-2. 개념 3절 "안전하게 고친 설정" 2~4행 해설 — N-05의 두 축 가운데 "명령어별 권한"(`privilege exec level`)이 14절 표에만 이름으로 나오고 예시가 없다. KISA는 `privilege exec level 15 connect|telnet|rlogin|show ip access-list|show logging`을 조치 예로 든다. — 수정안: 3절에 2줄 예시(`privilege exec level 15 show logging` 등)와 "명령의 권한 수준을 올려 낮은 계정이 쓰지 못하게 한다" 한 문장.
- [심각도: 보완] B-3. 개념 5절 표 — KISA 조치 예시에 있으나 원고에 없는 명령: N-29 `ip dhcp bootp ignore`(BOOTP 요청 무시), N-27 `ip http active-session-modules exclude_webexec`(HTTP 서버를 써야 할 때 WEB_EXEC 비활성화), N-09 `no password`. — 수정안: 해당 행에 괄호로 한 줄씩. 시험 직결도는 낮다.
- [심각도: 보완] B-4. 문제 13 인정 답안 — 오류 5.1 반영에 맞춰 `ip verify unicast source reachable-via rx allow-default`도 인정 답안에 넣고, 해설에 "기본 경로만 있는 경계에서는 allow-default가 필요하다" 한 문장. 정답(rx = strict)은 그대로.
- [심각도: 보완] B-5. 문제 30 모범답안·해설 — 오류 목록은 "2행, 3행"(pre의 줄 번호 기준)으로 세고, 해설은 같은 줄을 "1행에 걸리고"(ACL 항목 기준)라고 한다. — 수정안: 해설을 "첫 번째 deny 줄(2행)에 걸리고"로 통일.
- [심각도: 보완] B-6. 개념 13절 `show ip ospf interface` 출력 — 최근 IOS는 "Cryptographic authentication enabled / Youngest key id is 1"로 표시한다. — 수정안: 출력 아래에 "버전에 따라 Message digest authentication 또는 Cryptographic authentication으로 나온다" 한 줄(기억 근거).
- [심각도: 보완] B-7. 개념 8절 그림 K9-15·예제(서버망 쪽 = R2 G0/2 out)와 문제 20 그림 K9-P1·모범답안(서버망 쪽 = R2 G0/1 out) — 같은 망·같은 과제인데 서버망 인터페이스 번호가 다르다. 각각은 자기 그림과 일치하므로 틀린 것은 아니지만, 개념편을 외운 독자가 문제 20에서 G0/2로 답하기 쉽다. — 수정안: 문제 20 해설에 "개념편 그림 K9-15와 인터페이스 번호가 다르다. 그림을 보고 서버망 쪽 인터페이스를 고른다" 한 문장을 넣거나 번호를 한쪽으로 맞춘다.
- [심각도: 보완] B-8. 용어: 개념 3절 로그 해설(HTML 275행) "무차별 대입(Brute Force Attack)" — GLOSSARY 328행 주표기는 "무차별 대입 공격(Brute-force Attack)"이고 문제편(99행)은 그 표기를 쓴다. — 수정안: "무차별 대입 공격(Brute-force Attack)"으로 통일.

### 5.4 의견(확신이 낮거나 선택 사항)

- 의견 1. 개념 5절 표 소형 서비스 "IOS 11.3부터 기본 꺼짐" — KISA N-28 주석과 Cisco "TCP and UDP Small Servers" 문서는 11.3, Cisco 하드닝 가이드는 "disabled in Cisco IOS Software Releases 12.0 and later"라고 적는다(후자 WebFetch 확인, 전자 기억 근거). 시험은 KISA를 따르므로 11.3 유지가 무난하고, "(시스코 문서에 따라 12.0으로도 적는다)"를 덧붙일지는 선택.
- 의견 2. 개념 4절·문제 09 "아무것도 쓰지 않으면 기본값 10분" — 사실은 맞다(Cisco 확인). 다만 KISA N-07 취약 기준 문구가 "설정하지 않거나 10분 초과"이므로, 점검 답안에서는 기본값에 기대지 말고 `exec-timeout`을 명시하는 쪽이 안전하다는 한 문장을 넣으면 채점 논란이 줄어든다.
- 의견 3. 개념 9절 ACL 120의 7행(`permit udp any eq domain host 203.0.113.53`) — 출발지 포트 53이기만 하면 DNS 서버의 모든 UDP 포트로 들어온다. 8행 established의 한계(ACK 스캔)는 설명했으므로, 같은 무상태 한계가 UDP에도 있다는 한 문장을 7행 해설에 붙이면 균형이 맞는다.
- 의견 4. 개념 9절 show 출력 해설 "20번 일치: Land 공격이나 내부 호스트로 위장한 접근" — Land는 출발지 = 목적지(주소·포트)인 특수한 경우여서 "자기 대역 출발지" 일치의 대표 원인으로 앞세우기에는 좁다. "내부 호스트로 위장한 접근 시도(출발지와 목적지가 같으면 Land 공격)" 순서가 더 정확하다.

## 6. 범위 점검(실기 SECTION 06, OUTLINE "다룰 것")

- 라우터 자체 보안(2~5, 14절), 표준·확장 ACL 작성과 해석(6~10절), ingress/egress 필터링(11절), 라우터를 통한 DoS 대응(12절): 모두 다뤘다. 블랙홀(Null0)·uRPF·ICMP unreachable 차단 이유까지 포함. 빠진 주제 없음.
- 문제편: 단답 18·서술 7·실무 5, 난이도 하 6·중 15·상 9, 빈출 10 — 집필 보고와 일치. 정답 유일성 문제 없음.

## 7. 다른 장과 겹치는 사실

- 필기 s19 4절(Ingress·Egress·BCP 38, concept 834~835·978·1668·1720행), s19 6절(Smurf·directed broadcast, 1177행): k09와 충돌 없음. 필기에는 uRPF `allow-default` 수준의 서술이 없어 정정 대상 아님.
- KISA 수치(N-04 5회, N-07 10분, N-18 3종류 8자리)는 k09에서만 확인했다. 다른 실기 장(k10 SNMP 등)이 같은 수치를 쓰면 이 값과 맞는지 해당 장 검수에서 대조할 것.

```
상태: 완료
담당 파일: book/silgi/concepts/k09-router-security.html, book/silgi/problems/k09-router-security-problems.html (검수만, 수정 없음)
한 일: KISA N-01~N-38 원문 전수 대조(항목명·중요도·수치·Cisco 조치), 확인 필요 5건 판정, 유형 7 복호 3건·유형 5 해시 1건·와일드카드 10여 건 재계산, 문제 30개 재풀이. 지적 오류 1 / 부정확 5 / 보완 8 / 의견 4.
검사 결과: 정답이 바뀌는 문제 0. 14절 KISA 대응표 38행 원문 일치. check_terms 개념편 누락 0·보류 4, 문제편 전부 0(재실행 확인).
확인 필요: (1) `no service tftp`가 IOS에 없는 표기라는 판단은 부재 증명을 못 한 기억 근거. (2) 옛 명령 `ip verify unicast reverse-path`가 `rx allow-default`로 변환된다는 부분, RIP passive-interface의 수신 지속, 권한 수준 0의 다섯 명령, OSPF 출력의 "Cryptographic authentication" 표기는 기억 근거. (3) ACL 주소 정규화는 Cisco 명시 문장 미확인.
다음 사람에게: 먼저 5.1(11절 uRPF에 allow-default)을 고치고 15절 표·문제 13 인정 답안을 같이 맞춘다. 그다음 5.2의 다섯 문장. 5.3·5.4는 한 줄 추가 수준이다. KISA 원문 사본은 scratchpad/k09-write/guide.txt(프로젝트 밖)이며 항목별 추출본은 scratchpad/k09-review/kisa.txt.
```
