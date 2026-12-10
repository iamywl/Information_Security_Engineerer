상태: 완료
담당 파일: book/reports/k16-review.md (검수 대상: book/silgi/concepts/k16-security-devices.html, book/silgi/problems/k16-security-devices-problems.html — 원고는 고치지 않음)
완료 지점: 개념편 1~16절, 문제편 01~30, k16-write.md 확인 필요 7건, 필기 s20 대조, KISA S-01~S-23 대조 모두 끝남(2026-12-08)

한 일: 개념편 16절·문제편 30문제를 Snort 2.9 설명서·Snort 2.x 소스·KISA 2026 상세가이드와 대조. 예시 계산 전부 재계산(offset/depth 창 4건, distance/within 3건+심화 1건, flags 6×5 일치표, 빈도 12건 → 3·4·1·9, FTP 룰 5패킷, alert_full 412−20−32, limit 토큰 열 13개, recent 7회, 게이트웨이 5패킷, grep 집계 2건, 문제 03·04·08·14·15·27·28·30). 지적: 오류 1, 부정확 4, 보완 5, 의견 5.
검사 결과: 계산·판정표는 그림 K16-11의 d행 1건만 틀림. 그 밖의 계산은 모두 재계산과 일치. 문제편 30문제는 정답이 유일하고 해설과 개념편이 어긋나는 곳 없음. 필기 s20(vol2 concept)과 충돌 없음.
확인 필요: 상대 content 재시도의 "정해진 횟수 제한"(미확인, 의견 O-1). sid 255·522 배포 룰 문구는 기억 근거.
다음 사람에게: E-1(그림 K16-11 d행)과 B-1~B-4를 먼저 고친다. C-1(KISA S-코드 대응)은 15.1절 표에 열 하나를 더하는 일이다. 필기 s20 정정 후보 없음. KISA 가이드 사본은 이번에 다시 내려받지 않고 k05 검수자가 둔 /tmp/claude-1000/k05-review/dl/guide.txt(표지 "2026", 쪽 머리 "04. 보안 장비")를 읽었다.

## 대조한 원문

| 자료 | 얻은 방법 | 대조한 것 |
|---|---|---|
| Snort 2.9 Users Manual §2.1(변수), §3.4(일반 옵션), §3.5(페이로드), §3.6(비페이로드), §3.7(사후 처리), §3.8(threshold) | manual-snort-org.s3-website-us-east-1.amazonaws.com node16·31·32·33·34·35를 curl로 받아 읽음 | !any, sid 범위, classtype 표, depth·within 하한, http_uri 정규화, flags·fragbits·dsize·flow 형식, detection_filter 예 |
| Snort 2.x 소스 log.c(CreateTCPFlagString), sp_tcp_flag_check.c, sp_pattern_match.c | GitHub 미러(eldondev/Snort) raw 파일 | alert_full 플래그 칸 문자, flags 수식어 파싱, depth·within 오류 메시지 |
| KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 IV. 보안 장비 | k05 검수자가 받아 둔 pdftotext 사본(원 출처 kisa.or.kr/2060204/form?postSeq=22) | S-01~S-23 항목명·중요도·판단 기준 |
| iptables(8)·iptables-extensions(8), 커널 xt_limit·xt_recent·ip_forward 동작 | 기억 근거 | limit 기본값, recent·connlimit·time 옵션, LOG 필드, FORWARD의 TTL |
| 필기 s20 | book/pilgi/vol2-concepts/s20-network-security-devices-concept.html grep | sid 범위, 창 계산 규칙, threshold 유형, recent hitcount, nat 체인, 동작 목록 |

## k16-write.md "확인 필요" 판정

| 항목 | 판정 | 근거 |
|---|---|---|
| flags 수식어 위치 +S / S+ | 원고대로 둔다(둘 다 읽힌다) | 설명서 형식은 `flags:[!|*|+]<FSRPAUCE0>[,<FSRPAUCE>];`로 앞에 쓰지만, 같은 설명서 §3.4.6 예시가 `flags:A+;`를 쓴다. sp_tcp_flag_check.c는 문자열을 한 글자씩 돌며 `case '+'`·`'*'`·`'!'`를 위치와 무관하게 mode로 처리한다 |
| HOME_NET any + EXTERNAL_NET !$HOME_NET | 표현을 확정형으로 고친다(B-1) | 설명서 §2.1.2 "'any' can be used to match all IPs, although '!any' is not allowed", 잘못된 예 "Use of !any: ipvar EXAMPLE any / alert tcp !$EXAMPLE …" |
| alert_full의 CWR·ECE 표기 1·2 | 원고대로 둔다 | log.c CreateTCPFlagString: TH_RES1 → '1', TH_RES2 → '2', 이어 U·A·P·R·S·F, 꺼지면 '*' |
| classtype 이름·우선순위 | 원고대로 둔다(6개 모두 일치) | 설명서 표 3.2: policy-violation·unsuccessful-user·attempted-admin·web-application-attack = high(1), successful-recon-limited "Information Leak"·bad-unknown·attempted-recon·attempted-dos = medium(2) |
| DNS AXFR 룰 offset 14 | 원고대로 둔다 | TCP 길이 2 + DNS 헤더 12 = 14. QNAME 최소 길이는 루트의 1바이트(0x00)이므로 14번부터 찾는 것이 맞다. 배포 룰 sid 255는 `content:"|00 00 FC|"; offset:15;`(기억 근거)로 한 칸 뒤에서 시작하는데, 루트 영역을 빼는 차이뿐이다 |
| 상대 content 재시도의 횟수 제한 | 미확인(O-1) | Snort 2.9 설명서에서 content 재시도 횟수 제한 설정을 찾지 못했다 |
| KISA 2026판 보안장비 항목 | 있음. S-01~S-23(C-1) | 가이드 IV. 보안 장비 항목표 |

## 지적

### 오류

1. (E-1) [심각도: 오류] 개념편 743행, 그림 K16-11 d행 "d 내부 192.168.20.5 USER anonymous → 헤더 X, 불일치" — 이 장의 설정(37행 예시 주소, 177~178행 `ipvar HOME_NET 192.168.10.0/24`, `ipvar EXTERNAL_NET !$HOME_NET`)에서 192.168.20.5는 HOME_NET 밖이므로 $EXTERNAL_NET에 속한다. 헤더가 맞고 content 둘도 맞으므로 결과는 "일치"다. — 수정안: d행의 출발지를 HOME_NET 안의 주소로 바꾼다. "d 내부 192.168.10.77 USER anonymous"(헤더 X, 불일치 유지). — 근거: 원고 37·177·178행, 직접 재판정.

### 부정확

2. (B-1) [심각도: 부정확] 개념편 229행 "HOME_NET을 any로 두고 EXTERNAL_NET을 !$HOME_NET으로 두면 … 설정 오류가 나거나 외부발 룰이 의도대로 동작하지 않는다" — 둘 중 하나가 아니라 오류다. — 수정안: "…'!any'가 되는데, Snort는 !any를 허용하지 않으므로 설정을 읽다가 오류로 멈춘다. 내부 대역을 정확히 적거나, HOME_NET이 any면 EXTERNAL_NET도 any로 둔다." — 근거: Snort 2.9 설명서 §2.1.2 IP Variables and IP Lists.

3. (B-2) [심각도: 부정확] 개념편 471행 표 `content:"../"; http_uri; 경로 조작`, 512~516행 룰 1000101과 "http_uri 버퍼는 % 인코딩이 풀린 값이므로 %2e%2e%2f로 감싼 요청도 잡힌다", 1498행 요약 — http_inspect는 URI의 경로 부분에서 디렉터리 이동(`../`) 자체를 정리해 없앤다. 경로에 넣은 `/a/../../etc/passwd`는 http_uri 버퍼에 `../`가 남지 않아 이 룰이 맞지 않는다. `../`가 그대로 남는 것은 `?` 뒤 쿼리 문자열(예: `?file=../../etc/passwd`)이다. 문제 10·28은 쿼리 문자열 예라서 정답에는 영향이 없다. — 수정안: ① 471행 예를 "content:"../"; http_uri; 매개변수 값에 넣은 경로 조작"으로 바꾸고, ② 516행 뒤에 한 문장 추가: "http_inspect는 URI의 경로 부분에 있는 ../를 정리해 없애므로(directory 정규화), 이 룰이 잡는 것은 ? 뒤 매개변수 값에 넣은 ../다. 경로 부분의 ../ 자체를 잡으려면 버퍼 수식어 없는 content나 http_raw_uri를 쓴다." — 근거: 설명서 §3.5 uricontent "if you are writing rules that include things that are normalized, such as %2f or directory traversals, these rules will not alert … /scripts/..%c0%af../winnt/system32/cmd.exe?/c+ver will get normalized into /winnt/system32/cmd.exe?/c+ver".

4. (B-3) [심각도: 부정확] 개념편 626·632행 룰 5 `alert udp … (msg:"Tiny fragment"; fragbits:M+; dsize:<24; …)`와 설명 "헤더를 쪼개는 회피 기법 탐지 예" — 프로토콜 칸이 udp면 Snort가 UDP 헤더를 해석할 수 있는 조각(첫 조각)만 대상이 되므로, 전송 계층 헤더가 잘릴 만큼 작은 조각과 TCP 조각은 이 룰에 오지 않는다. 작은 조각 공격의 전형은 TCP 헤더 분할(RFC 1858)이다. — 수정안: 룰을 `alert ip $EXTERNAL_NET any -> $HOME_NET any (msg:"Tiny fragment"; fragbits:M; dsize:<25; classtype:bad-unknown; sid:1000205; rev:1;)`로 바꾸고, 632행을 "뒤에 조각이 더 있다(M 비트)고 표시하면서 IP 데이터가 25바이트보다 작은 조각. 프로토콜을 ip로 두어 TCP·UDP를 가리지 않는다."로 고친다. 618행의 "헤더의 프로토콜 칸은 ip로 둔다"와도 맞는다. — 근거: 배포 룰 sid 522 "MISC Tiny Fragments"의 형태(기억 근거), 조각 패킷의 디코딩 범위(Snort 디코더, 기억 근거).

5. (B-4) [심각도: 부정확] 개념편 1055행, 그림 K16-17 설명 "처음 버킷의 5개로 4개를 바로 통과시키고" — 토큰 열 5·4·3·2·2·1·0…이 보여 주듯 연속으로 통과하는 것은 6개(0~1.25초)다. 버킷의 5개는 5개를 통과시킨다. — 수정안: "처음 버킷의 5개와 1초 시점에 채워진 1개로 앞의 6개가 연달아 통과하고, 그 뒤에는 1초마다 채워지는 토큰으로 초당 1개씩만 통과한다." 합계 8개 허용·5개 DROP은 맞다. — 근거: 직접 재계산(허용 시각 0, 0.25, 0.5, 0.75, 1.0, 1.25, 2.0, 3.0초).

### 보완

6. (C-1) [심각도: 보완] 개념편 1439~1448행, 15.1절 점검표 — KISA 2026 상세가이드 IV. 보안 장비에 S-01~S-23이 있다. 다른 실기 장(k04 U-, k05 W-, k12 WEB-, k14 D-)처럼 항목 코드를 적는다. — 수정안: 표에 "KISA 항목" 열을 더하고 아래처럼 대응시킨다. 표에 없는 항목(S-16·S-17·S-19·S-20·S-23)은 행을 더하거나 표 아래 한 문장으로 적는다.

   | 원고 행 | KISA 2026 항목(중요도) | 판단 기준(양호) |
   |---|---|---|
   | 기본 계정·패스워드 | S-01 보안장비 Default 계정 변경(상), S-02 비밀번호 관리정책 설정(상) | 기본 계정을 변경해 사용(변경 불가면 기본 비밀번호 변경) / 비밀번호 관리 정책에 맞는 비밀번호 |
   | 계정 권한 | S-03 보안장비 계정별 권한 설정(상), S-04 보안장비 계정 관리(상) | 계정 용도 파악·적절한 권한 / 불필요한 계정 제거 |
   | 로그인 보호 | S-05 계정 잠금 임계값 설정(상), S-08 세션 종료 시간 설정(상) | 로그인 실패 임계값 5회 이하 / Session Timeout 설정 |
   | 관리 접근 통제 | S-06 보안장비 원격 관리 접근 통제(상) | 관리자 IP 또는 특정 IP만 접근 |
   | 관리 프로토콜 | S-07 보안장비 보안 접속(상) | 접속 시 암호화 통신 |
   | 업데이트 | S-09 주기적 보안 패치 및 벤더 권고사항 적용(상) | 패치·권고 적용 |
   | 로그 | S-10 보안장비 로그 설정(중), S-11 보안장비 로그 보관(중), S-13 원격 로그 서버 사용(중), S-14 NTP 및 시각 동기화 설정(중) | 기관 정책에 따른 로그 설정·보관, 원격 로그 서버, NTP 설정 |
   | 정책 | S-15 정책 관리(상), S-18 최소한의 서비스만 제공(상) | 주기적 검사로 미사용·중복 정책 제거 / All Deny 설정과 최소 서비스만 허용 |
   | (원고에 없음) | S-12 보안장비 정책 백업 설정(중) | 적용된 정책을 별도 파일로 보관 |
   | (원고에 없음) | S-16 NAT 설정(상), S-17 DMZ 설정(상) | 외부 공개 필요 없는 시스템에 NAT 적용 / DMZ를 구성해 내부망 보호 |
   | (원고에 없음) | S-19 이상징후 탐지 모니터링 수행(상), S-20 장비 사용량 검토(상) | 모니터링 수행 / 가용성 정기 모니터링·검토 |
   | (원고 1433행 그림 문구에만 있음) | S-21 SNMP 서비스 확인(상), S-22 SNMP Community String 복잡성 설정(상) | 불필요한 SNMP 미사용 / 유추하기 어려운 Community String |
   | (원고에 없음) | S-23 유해 트래픽 탐지/차단 정책 설정(중) | 탐지·차단 패턴 적용 |

   — 근거: KISA 2026 상세가이드 IV. 보안 장비 항목표와 S-01~S-23 판단 기준. 원고 1445행 "실패 시 잠금"에는 "5회 이하"를 적을 수 있다.

7. (C-2) [심각도: 보완] 개념편 10절(951~952행 해설 부근) — 개념편 전체에 옛 표기 `-m state --state`가 한 번도 나오지 않는데, 문제 29의 인정 답안(문제편 480행)은 이 표기를 인정한다. 기출·수험서 지문은 옛 표기가 많다. — 수정안: 964행 해설에 "옛 문법 -m state --state ESTABLISHED,RELATED도 같은 뜻이며 시험 지문에 자주 보인다. 답안에는 어느 쪽을 써도 된다." 한 문장 추가. — 근거: 필기 s20 829행과 같은 서술.

8. (C-3) [심각도: 보완] 개념편 11.3절·1126행 — "스캔 → --tcp-flags로 비정상 플래그 차단"이라고만 쓰고 규칙 예가 없다. 실기 작성형에 나오는 형태다. — 수정안: 11.3절에 예 추가. `iptables -A INPUT -p tcp --tcp-flags ALL NONE -j DROP`(NULL), `iptables -A INPUT -p tcp --tcp-flags ALL FIN,PSH,URG -j DROP`(XMAS), `iptables -A INPUT -p tcp --tcp-flags SYN,FIN SYN,FIN -j DROP`(SYN+FIN). 해설에 "첫 인자는 검사할 비트(마스크), 둘째 인자는 그 가운데 켜져 있어야 할 비트. --syn은 --tcp-flags FIN,SYN,RST,ACK SYN의 줄임"을 적는다. — 근거: iptables-extensions(8) tcp 모듈(기억 근거).

9. (C-4) [심각도: 보완] 개념편 612행 dsize "재조립된 스트림에는 적용되지 않고" — 설명서는 예외를 둔다. — 수정안: "재조립된 스트림 패킷에는 크기와 관계없이 맞지 않는다(프로토콜 인식 플러시가 메시지 시작으로 표시한 경우는 예외)." 수험 범위를 넘으면 그대로 두어도 된다. — 근거: 설명서 §3.6.7.3 "dsize will fail on stream rebuilt packets, regardless of the size of the payload, unless protocol aware flushing (PAF) marks this packet as the start of a message".

10. (C-5) [심각도: 보완] 개념편 762~765행 AXFR 룰 — 배포 룰과 다른 점을 한 줄 적어 두면 수험생이 다른 교재의 offset 15와 헷갈리지 않는다. — 수정안: 765행 뒤에 "배포 룰에는 offset:15로 쓴 것도 있다. 이름이 최소 한 글자 레이블을 가진다고 보고 한 칸 뒤에서 찾는 것으로, 판정 원리는 같다." — 근거: sid 255(기억 근거).

## 의견(확신 없음)

- (O-1) 개념편 434행 심화 "이 되돌아가 다시 찾기(재귀 검색)는 정해진 횟수 제한 안에서 이루어진다" — Snort 2.9 설명서에서 content 재시도 횟수 제한을 확인하지 못했다(미확인). "정해진 횟수 제한 안에서 이루어진다"를 빼고 "…다시 시도한다."로 끝내는 편이 안전하다.
- (O-2) 개념편 155행 "이 모드에서만 drop·reject·sdrop 룰이 실제로 패킷을 막는다" — reject는 능동 응답(RST·ICMP 주입)이어서 수동 모드에서도 응답 패킷을 보낼 수 있다(97행의 "RST 패킷 주입"과 같은 기능). "원본 패킷을 버리는 것은 이 모드에서만"으로 좁히면 97행과 어긋나지 않는다. 필기 s20 1183행도 "인라인 전용"으로 묶었으므로 고친다면 두 곳을 함께 본다(기억 근거).
- (O-3) 개념편 1136행 심화 "ip_pkt_list_tot, 기본 20 … hitcount를 이 값보다 크게 주면 규칙이 거부되거나 영원히 맞지 않는다" — iptables-extensions(8)의 서술과는 맞지만, 리눅스 3.19 이후 커널은 이 제한을 풀어 hitcount 255까지 받는다(기억 근거). "옛 커널에서는"을 붙이는 정도.
- (O-4) 개념편 1323행 그림 K16-22 "기밀성 우선: 망 경계, 금융 결제·제어망 → fail-close" — 제어망 내부는 가용성·안전이 최우선이라는 교재가 많다. 문제 20처럼 "제어망 경계"로 적으면 논란이 없다.
- (O-5) 개념편 717행 "suppress는 탐지를 끄는 것이 아니라 경보 출력을 끄는 것 … 인라인 drop 룰의 차단 동작까지 끄는 기능으로 쓰면 안 된다" — 방향은 맞다고 보지만 suppress된 drop 룰이 패킷을 계속 버리는지는 원문으로 확인하지 못했다(미확인). 지금의 조심스러운 표현은 그대로 두어도 된다.

## 재계산 기록(원고와 일치한 것)

- 그림 K16-4: "GET /admin/login.php" 바이트 번호 0~20, admin 5~9, login 11~15. A 일치, B 일치(창 4~13), C 불일치(15 > 13, depth 12면 일치), D 불일치.
- 그림 K16-5: 창 5~12. P1 admin 5~9 일치, P2 admin 11~15 불일치, P3 admin 4~8 불일치. 심화: 둘째 USER 11~14, 창 16~23, admin 16~20 일치.
- 그림 K16-9: 6패킷 × 5표기 30칸 모두 맞음.
- 그림 K16-10: limit 3건, threshold 4건(3·6·9·12번째), both 1건, detection_filter 9건(4~12번째). 설명서 예 "after the first 30"과 같은 뜻.
- 그림 K16-11: a·b 일치, c 불일치(anonymous 6~14, 창 5~13), e 불일치. d는 E-1.
- 8.1절 grep 집계: sid별 각 1건(역순 정렬 순서 맞음), 출발지 198.51.100.77 2건·203.0.113.50 1건·192.168.10.10 1건.
- 그림 K16-12: 412 − 20 − 32 = 360, TCP 옵션 NOP 1 + NOP 1 + TS 10 = 12, 플래그 칸 순서와 `******S*`, `**U*P**F`.
- 8절 심화: 정탐 9.9건, 오탐 약 1,000건, 진짜 비율 약 1%.
- 그림 K16-16: P1 3행 허용, P2 INPUT, P3 8행 LOG 뒤 정책 DROP, P4 5행 허용·12행 SNAT, P5 2행 허용.
- 그림 K16-17: 토큰 열 5·4·3·2·2·1·0·0·1·0·0·0·1, 허용 8·DROP 5(연속 보충으로 계산해도 같음).
- 그림 K16-18: 4번째 시도(15초)부터 DROP, 100초 통과.
- 12.1절: 규칙 3 9패킷 540바이트, LOG 301 < 정책 1,840의 해석. 그림 K16-20 TTL=63(포워딩에서 1 감소한 뒤 FORWARD 훅) 타당.
- 문제 03(upload 6~11, 창 5~10, 최솟값 7), 04(창 5~8), 08(4건·14건), 14(4개·초당 2개), 15(5번째·40초), 27(삭제 뒤 3번 삽입, SSH 규칙은 5번), 28(간격 0.011초, 200·2,381 / 403·199), 30(오류 5개, 창 2~9).

## 범위 점검(실기 SECTION 13, OUTLINE k16)

Snort(2~8절), iptables(9~12절), 보안 솔루션 종류·특징(13절), 네트워크 보안장비 운영(14절), 보안 솔루션 취약점(15절) 모두 있음. 얕은 곳은 C-1(KISA 항목 코드), C-2(-m state), C-3(--tcp-flags 예).

## 필기 s20과의 일치

sid 범위, depth·within ≥ 패턴 길이, 창 = 끝 다음 위치 + distance부터 within 바이트, threshold 세 유형과 detection_filter, recent hitcount 4 = 4번째부터, nat 테이블의 INPUT 체인(2.6.36), drop·reject·sdrop 서술 모두 같다. s20 1329행의 "S+"는 설명서 예시(`flags:A+;`)에도 있는 표기라 정정 대상이 아니다. B-2(http_uri의 ../)에 해당하는 서술은 s20에서 찾지 못했다(정정 후보 없음).
