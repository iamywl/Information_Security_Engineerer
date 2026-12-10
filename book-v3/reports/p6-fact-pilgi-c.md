# P6 사실 확인 — pilgi-c (s17~s24)

상태: 완료
완료 지점: s17~s24 전 항목 판정 끝.
남은 일: 없음(수정 지시 2건 + 보완 의견 3건을 반영 담당이 처리).

기준일 2026-12-09. 원고(C = 개념편, P = 문제편, S = 요약본)는 고치지 않았다. 행 번호는 `pilgi/vol2-concepts/sNN-*-concept.html`(C), `…-problems.html`(P), `pilgi/vol1-summary/sNN-*.html`(S) 기준이다.

## 요약

| 장 | 항목 | 맞음 | 틀림 | 부분 | 확인 불가 |
|---|---|---|---|---|---|
| s17 | 10 | 9 | 0 | 1 | 0 |
| s18 | 11 | 8 | 0 | 0 | 3 |
| s19 | 14 | 9 | 0 | 0 | 5 |
| s20 | 9 | 9 | 0 | 0 | 0 |
| s21 | 11 | 7 | 0 | 0 | 4 |
| s22 | 11 | 8 | 0 | 0 | 3 |
| s23 | 11 | 7 | 0 | 1 | 3 |
| s24 | 5 | 1 | 0 | 0 | 4 |
| 계 | 82 | 58 | 0 | 2 | 22 |

- 틀림 0건. 문제 정답이 바뀌는 항목 없음.
- 부분 2건: s17 lastcomm 플래그 문구의 출처 서술, s23 OWASP 2025판 공개 시점.
- 확인 불가 22건은 모두 원문(IEEE 유료 표준, 제조사 문서, KISA·행안부 PDF, 수험서 관용)을 이번에 열지 못한 것이다. 기억과 어긋나는 것은 없고, 대부분 원고가 수치를 쓰지 않았거나 "흔히 ~한다"로 단서를 달아 두어 수정은 필요 없다.
- PROGRESS에 [해결]로 적힌 것(망분리 100만 명 P4-1, Tripwire·Nikto 정정, 루트 KSK 2026-10-11, TLS 1.3 PFS 단서, PROMISC 실측)은 다시 판정하지 않았다.

## 수정 지시

### F1 [부분, 정답 영향 없음] s17 lastcomm 플래그 문구의 출처

- 위치: C:401, P:729(30번 ④ 해설). 같은 취지로 C:392, P:126, P:731.
- 현재 문구(C:401, P:729): "교재에 따라 "SIGTERM으로 종료"로 적기도 하지만 SIGTERM에 한정되지 않는다."
- 사실: "교재"가 아니라 GNU acct의 lastcomm(1) 설명서 자체가 그렇게 적는다. 원문은 `S -- command executed by super-user`, `X -- command was terminated with the signal SIGTERM`이다. 반면 커널이 실제로 쓰는 정의는 acct(5)의 `ASU: Used superuser privileges`, `AXSIG: Killed by a signal`이다. 원고의 실제 의미 설명(S = 특권 사용, X = 신호 종료)은 acct(5) 기준으로 옳다.
- 바꿀 문구(C:401): "플래그 X는 신호로 종료된 프로세스다(acct(5)의 AXSIG, "Killed by a signal"). lastcomm(1) 설명서는 X를 "SIGTERM으로 종료", S를 "슈퍼유저가 실행한 명령"으로 적지만, 커널이 기록하는 실제 뜻은 acct(5)의 정의대로 "신호로 종료"와 "슈퍼유저 권한 사용(ASU)"이다. 시험 보기가 설명서 문구("슈퍼유저가 실행", "SIGTERM")를 그대로 쓰면 그 플래그의 설명으로 받아들인다."
- 바꿀 문구(P:729 ④ 해설): "…X는 신호(signal)로 종료된 프로세스다(AXSIG). lastcomm(1) 설명서는 "SIGTERM으로 종료"라 적지만 SIGTERM에 한정되지 않는다. 정상 종료에는 플래그가 없다."
- 문제 영향: 30번 정답 ③ 불변. ①은 사용자 칸이 user2라는 점으로, ②는 방향이 반대라는 점으로 여전히 틀린 보기다. 다만 P:731 "시험 함정은 S를 root가 실행으로 읽게 하는 것"은 설명서 문구와 충돌하므로 "이 출력처럼 사용자 칸이 일반 사용자인 줄에도 S가 붙는다"는 근거를 함께 두는 편이 안전하다.
- 근거: https://man7.org/linux/man-pages/man1/lastcomm.1.html , https://man7.org/linux/man-pages/man5/acct.5.html

### F2 [부분, 정답 영향 없음] s23 OWASP Top 10 2025판 공개 시점

- 위치: C:414 "OWASP는 2025년 말에 2025판을 공개했고, 지금은 이것이 현행 판이다."
- 사실: 2025판이 현행 공개판이라는 것과 10개 범주(A01 접근통제 실패 ~ A10 예외 상황 처리 미흡), SSRF가 A01에 흡수된 것은 원문으로 확인했다. 확정판의 공개 날짜는 프로젝트 페이지에 적혀 있지 않아 "2025년 말"은 확인하지 못했다(후보판 공개가 2025년 11월이라는 것은 기억 근거).
- 바꿀 문구(선택): "OWASP는 2025판을 공개했고(후보판 2025년 11월), 지금은 이것이 현행 판이다." 날짜를 단정하지 않으려면 "2025년 말에"를 뺀다.
- 근거: https://top10.owasp.org/2025/ , https://top10.owasp.org/2025/0x00_2025-Introduction/ , https://owasp.org/www-project-top-ten/ ("The most current released version is the OWASP Top 10 2025")

### 보완 의견(틀린 것은 아님)

- O1 s17 C:550·556 — auditctl(8) 현행 설명서는 `-w` 감시 형식을 "하위 호환용이며 성능 때문에 deprecated"로, `-p`도 deprecated로 적고 `-a always,exit -F path= -F perm=` 형식으로 바꾸라고 권한다. 권한 글자(r·w·x·a)와 `-e 2`("재부팅해야만 변경 가능") 서술은 원문과 일치한다. C:556 "편의 문법이다" 뒤에 "현행 설명서는 -w를 구식 표기로 분류하고 시스템 호출 규칙 형식을 권한다. 시험은 -w 형식으로 묻는다" 한 문장을 둘지 검토. 근거: https://man7.org/linux/man-pages/man8/auditctl.8.html
- O2 s23 S:184 — "등록 요건: max-age ≥ 31536000 · includeSubDomains · preload"는 헤더 요건으로는 원문과 일치한다. hstspreload.org는 이 밖에 유효한 인증서, 같은 호스트의 HTTP → HTTPS 리다이렉트, 모든 서브도메인의 HTTPS 제공도 요구한다. "헤더 요건"이라고 한정하거나 세 가지를 덧붙일지 검토. 근거: https://hstspreload.org/
- O3 s19 C:224, P:239 — filtered 판정 코드(SYN: 0·1·2·3·9·10·13, UDP: 0·1·2·9·10·13)는 nmap 참조 설명서(man) 문구와 일치한다. 같은 사이트의 책 본문 표(Table 5.2, 5.3)는 code 0을 빼고 "1, 2, 3, 9, 10, 13"으로 적는다. 원고는 설명서 기준이므로 고칠 필요 없다. 근거: https://nmap.org/book/man-port-scanning-techniques.html , https://nmap.org/book/synscan.html

## 항목 표

### s17 (로그·감사·도구)

| # | 항목(출처 보고서) | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | KISA 2026 가이드 U-21·U-67·U-65 번호와 내용 (student-fix) | C:1122~1124, S:203 | 맞음 | 공식 항목명: U-21 "/etc/(r)syslog.conf 파일 소유자 및 권한 설정", U-65 "NTP 및 시각 동기화 설정", U-67 "로그 디렉터리 소유자 및 권한 설정". k04-review가 2026판 PDF로 U-01~U-67을 전수 대조했고 실기 k04 개념편(665·1487·1552행)이 원문 항목명을 쓴다. 이번에 PDF를 다시 열지는 않았다 |
| 2 | 30번 ① "SetUID passwd에 S 플래그" (student-fix) | C:392, P:726 | 맞음 | acct(5) ASU = "Used superuser privileges". 커널은 권한 검사에서 특권을 실제로 쓴 프로세스에 표시한다. passwd는 유효 UID 0으로 setuid(0)·섀도 파일 교체(소유 그룹 변경)를 하므로 특권을 쓴다(커널·shadow 소스는 기억 근거) |
| 3 | 7번 ④ PermitRootLogin no여도 root 시도가 실패로 남음 (student-fix) | P:177 | 맞음 | OpenSSH auth.c: 비밀번호 인증 실패는 `Failed password for root`로 INFO 기록, 실패한 password 방식은 record_failed_login 호출. "남을 수 있다" 표현 적절 |
| 4 | lastcomm X 플래그 "SIGTERM" 문구 (fix) | C:401, P:729 | 부분 | F1 |
| 5 | auditd -w가 내부에서 exit 필터 규칙으로 바뀜 (fix) | C:556, P 29번 ④ | 맞음 | auditctl(8): -F path, -F perm과 같은 뜻의 감시. O1 참조 |
| 6 | -e 2 불변 모드 (fix) | P 29번 ③ | 맞음 | auditctl(8) "The configuration can only be changed by rebooting the machine" |
| 7 | RELP의 응용 수준 확인 응답 (fix) | C:796·869·921 | 맞음 | rsyslog omrelp 문서 "reliable RELP protocol", librelp README "reliable delivery of event messages over TCP" |
| 8 | journald FSS --setup-keys·--verify (fix) | C(심화) | 맞음 | 이 머신의 journalctl(1) |
| 9 | $fromhost-ip가 로컬 메시지에서 127.0.0.1 (fix) | C:885·897, S:152 | 맞음 | rsyslog 속성 문서 "Local inputs (like imklog) use 127.0.0.1 in this property" |
| 10 | sshd "Failed password" 줄의 info 등급 (fix) | C | 맞음 | OpenSSH auth.c auth_log: method가 password면 SYSLOG_LEVEL_INFO |

판정 제외: 접속기록 보관 기간(안전성 확보조치 기준 제8조)은 s17에 수치가 없고 s30 담당이다.

### s18 (네트워크 기초)

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | 서브넷팅 표준화 "1980년대 중반" (fix) | C:597 | 맞음 | RFC 950, August 1985 |
| 2 | SYN 쿠키 5·3·24비트 구성 (fix) | C:1506 | 맞음 | Linux net/ipv4/syncookies.c: COOKIEBITS 24 "Upper bits store count", count는 분 단위 증가, MSS 색인을 더함. 원고가 "전형적인 구성(단순화)"로 밝힘 |
| 3 | DHCP 갱신 T1 = 1/2, T2 = 7/8 (fix) | C:1811 | 맞음 | RFC 2131 §4.4.5 "T1 defaults to (0.5 * duration_of_lease). T2 defaults to (0.875 * …)" |
| 4 | ISN 시계 약 4마이크로초 (fix) | C:1493 | 맞음 | RFC 6528 §3, RFC 9293 §3.4.1 "M is the 4 microsecond timer" |
| 5 | 802.1Q 태그 비트 배치 16·3·1·12 (p4-fix-s18) | C:173·189, S:315, P:690 | 맞음 | 리눅스 if_vlan.h: PRIO 0xe000, CFI/DEI 0x1000, VID 0x0fff. IEEE 802.1Q 원문은 유료라 열지 않음 |
| 6 | VID 0 = 우선순위 전용, 4095 예약, 사용 1~4094 (p4-fix-s18) | C:178·189, S:316, P:690 | 확인 불가 | IEEE 802.1Q 원문 미열람. 통용 사실과 일치, 수정 불요 |
| 7 | 태그 프레임 데이터 최소 42바이트 (p4-fix-new) | C:180 | 확인 불가 | IEEE 802.3 원문 미열람. 64 − (14 + 4 + 4) = 42 계산은 맞음 |
| 8 | 브리지 우선순위 기본 32768, 브리지 ID 2 + 6바이트 (p4-fix-new) | C:213 | 맞음 | Linux 브리지 기본값 prio 0x8000(br_device.c). IEEE 802.1D 원문은 미열람 |
| 9 | 시스코 동작: 네이티브 VLAN 기본 1, DTP dynamic auto·desirable, 액세스 포트의 동일 VID 태그 수용, 컷스루 6바이트·프래그먼트 프리 64바이트, BPDU Guard (p4-fix-s18, p4-fix-new) | C:188~214 | 확인 불가 | 제조사 문서 미열람. 통용 설명과 일치, 원고가 "많은 스위치는"으로 단서를 둠 |
| 10 | PROMISC 플래그와 promiscuity 카운터 (PROGRESS) | C:2440~2441, S:312 | 맞음 | k07 검수 실측 결과와 원고 일치(기존 해결) |
| 11 | RFC 5952 표기 규칙 (student-fix) | C | 맞음 | student-fix에서 RFC 본문으로 확인 |

### s19 (네트워크 공격)

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | secure_redirects만 0이면 제한이 풀림 (fix) | C:978 | 맞음 | ip-sysctl: "Accept ICMP redirect messages only to gateways listed in the interface's current gateway list. Even if disabled, RFC1122 redirect rules still apply" |
| 2 | all·인터페이스 OR 규칙 표(포워딩하지 않는 호스트) (student-fix) | C:987 | 맞음 | ip-sysctl: secure·send는 "at least one of conf/{all,interface}", accept는 포워딩이 꺼진 경우 OR(켜진 경우 AND). 원고가 "포워딩하지 않는 호스트"로 한정함 |
| 3 | rp_filter=1 엄격 모드 (student-fix) | C:854, S:281 | 맞음 | ip-sysctl: 1 = strict(RFC 3704), 2 = loose, all과 인터페이스 중 큰 값 적용 |
| 4 | Linux SYN 쿠키: 타임스탬프 하위 비트에 윈도 확장·SACK, SYN/ACK 재전송 없음 (fix) | C:1665 | 맞음 | syncookies.c: "we encode tcp options in the lower bits of the timestamp value", TS_OPT_WSCALE_MASK 0xf, TS_OPT_SACK BIT(4), TS_OPT_ECN BIT(5). 재전송 없음은 무상태 설계의 귀결(소스 직접 대조는 안 함) |
| 5 | RFC 6528의 M(4마이크로초 타이머) (fix) | C 4.2 심화, P:408 | 맞음 | RFC 6528 §3 |
| 6 | Tiny Fragment·Overlap 대응 "오프셋 1 조각 차단", 첫 조각 8바이트 내용 (p4-fix-s19) | C:448·454 | 맞음 | RFC 1858: "IF FO=1 and PROTOCOL=TCP then DROP PACKET", 첫 조각에 포트, 둘째 조각이 확인 번호부터 |
| 7 | ACK 검사(SEG.ACK > SND.NXT이면 ACK 보내고 버림) (p4-fix-s19) | C:1081~1082 | 맞음 | RFC 9293 §3.10.7.4 "If the ACK acks something not yet sent (SEG.ACK > SND.NXT), then send an ACK, drop the segment, and return" |
| 8 | ICMP type 3 코드와 nmap filtered 판정 (student-fix) | C:224, P:239 | 맞음 | nmap 참조 설명서. O3 참조 |
| 9 | Apache 스코어보드 W = Sending Reply (student-fix) | C:1444·1452, P:854 | 맞음 | httpd mod_status.c |
| 10 | 카민스키 공격의 권한·추가 레코드 오염 설명 (fix) | C:934 | 확인 불가 | 1차 자료(CERT VU#800113, 발표 자료) 미열람. 통용 설명과 일치 |
| 11 | GARP 용도(RFC 5227), 초기 비동기화(Joncheray) (fix) | C:695·1074 | 확인 불가 | 원문 미열람. 통용 설명과 일치 |
| 12 | CC 공격 대표 헤더 값 no-store, must-revalidate (p4-fix-s19) | C:1351·1370, S:207 | 확인 불가 | 국내 대응 자료 원문 미열람. 원고가 "수험서와 시험 보기에 대표 형태로 나온다"로 한정 |
| 13 | Bonk·Boink 구별 (p4-fix-s19, p4-fix-new) | C:1181~1188 | 확인 불가 | 수험서 관용이며 1차 출처가 없다. 원고가 실제 도구는 단편 오프셋을 조작한다고 단서를 둠 |
| 14 | "DRDoS는 좀비 불필요" 보기 (p4-fix-new) | C:1586 | 확인 불가 | 수험서 서술. 원고가 "봇넷은 선택"으로 정리 |

판정 제외: land 어원 문장은 현재 원고에 없다.

### s20 (보안 장비)

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | Snort 2 within의 기준점 = 앞 일치 끝 + distance (student-fix, PROGRESS) | C:1274·1283, 그림 20-32, S:234, P:732·735 | 맞음 | snort-2.9.20 src/detection-plugins/sp_pattern_match.c: `base_ptr += pmd->distance; depth -= pmd->distance;` 뒤에 `if (within < depth) depth = within;`. 탐색 창은 [끝 + distance, 끝 + distance + within) |
| 2 | depth·within이 패턴 길이보다 작으면 룰 오류 | C:1255, S:233 | 맞음 | 같은 파일 `ParseError("within (%d) is smaller than size of pattern")`, 매뉴얼 "allows values greater than or equal to pattern length" |
| 3 | activate·dynamic은 tag·flowbits로 대체 | C:1193 | 맞음 | snort_manual "Activate and Dynamic rules are phased out in favor of a combination of tagging and flowbits" |
| 4 | uricontent = content + http_uri | C:1383, P:889 | 맞음 | snort_manual http_uri 절 |
| 5 | gid 1 = 룰 엔진 | C:1414, S:238, P:920 | 맞음 | doc/generators "rules_subsystem 1 # Snort Rules Engine" |
| 6 | DAQ = 패킷 획득 계층 | C:1145 | 맞음 | snort-2.9.20 doc/README.daq |
| 7 | nat 테이블 INPUT 체인, 커널 2.6.36부터 (fix) | C:649 | 맞음 | iptables(8): nat 내장 체인 PREROUTING·INPUT·OUTPUT·POSTROUTING. 커널 커밋 c68cd6cc21eb "This patch adds a new INPUT chain to the NAT table"(2010-06). 릴리스 번호 2.6.36은 커밋 시기로 본 간접 근거 |
| 8 | 리눅스 임시 포트 32768~60999 (fix) | C 3.1, P 03 ②, S:307, s18 C:2270 | 맞음 | ip-sysctl ip_local_port_range "The default values are 32768 and 60999" |
| 9 | Snort 3에서 threshold가 다름 (fix) | C:1132 | 맞음 | snort3 snort2lua rule_threshold.cc: 룰 옵션 threshold를 event_filter로 변환 |

판정 제외: 망분리 "일일평균 100만 명"은 PROGRESS [해결 P4-1].

### s21 (VPN·무선)

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | IPv6 IPsec 구현 요구 수준 조정 (fix) | C:264 | 맞음 | RFC 6434 §11 "Previously, IPv6 mandated implementation of IPsec … a SHOULD for all IPv6 nodes" |
| 2 | 재전송 윈도 기본 64·최소 32, strongSwan 기본 32 (fix) | S:231 (strongSwan 값은 원고에 없음) | 맞음 | RFC 4303 §3.4.3 "minimum window size of 32 … 64 is preferred". strongswan.conf charon.replay_window 기본 32 |
| 3 | PTW "수만 프레임으로 104비트 키 복구" (fix) | C:1407 | 맞음 | Tews·Weinmann·Pyshkin, ePrint 2007/120 "less than 40.000 frames in 50% of all cases" |
| 4 | TLS 1.0은 패딩 오류와 MAC 오류 경보를 따로 정의 (fix) | C:835 | 맞음 | RFC 2246 bad_record_mac(20), decryption_failed(21) |
| 5 | ESN: 상위 32비트 미전송, ICV에만 포함 (student-fix) | C:601 | 맞음 | RFC 4303 §2.2.1 "only the low-order 32 bits are transmitted" |
| 6 | 안드로이드 서명 키 교체 이력(v3) (scope) | P:798 | 맞음 | source.android.com APK Signature Scheme v3 "APK key rotation" |
| 7 | KRACK 대응 = 패치 (student-fix) | C:1562, S:224·248 | 맞음 | student-fix에서 krackattacks.com으로 확인 |
| 8 | EPC Gen2 킬 비밀번호 32비트 (scope) | C:1981 (수치는 원고에 없음) | 확인 불가 | EPC Gen2 규격 미열람. 원고에 수치가 없어 영향 없음 |
| 9 | RFID 대역 125kHz·13.56MHz·860~960MHz (scope) | C:1934 | 확인 불가 | ISO/IEC 18000 계열 미열람. 통용 수치와 일치 |
| 10 | 블루투스 2.1 보안 간편 페어링, BLE 4.2 LE 보안 연결 (p4-scope-fix) | C:2263 | 확인 불가 | Bluetooth Core 규격 미열람. 통용 사실과 일치 |
| 11 | 802.11 계열: TTAK 구성과 재계산, PMK = MSK 앞 256비트, WPS 11,000회, 192비트 모드 GCMP-256 (student-fix) | C:1449·1512·1482, S:223, P:671 | 확인 불가 | IEEE 802.11·Wi-Fi Alliance 규격 미열람(유료). 통용 사실과 일치 |

### s22 (인터넷 서비스)

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | RFC 9989에서 pct·rf·ri 삭제 (fix, PROGRESS 교차) | S:122, C:962 | 맞음 | RFC 9989(2026-05, RFC 7489·9091 폐지) C.5.2 Tags Removed: pct, rf, ri. C.5.1 추가: np, psd, t |
| 2 | BIND primary·secondary·primaries 표기 (fix) | C:1666, P:1046 | 맞음 | BIND 9.16.12 릴리스 노트 "primaries can now be used as a synonym for masters". 원고는 버전 없이 "최근 표기"로 씀 |
| 3 | NSEC3 권고: 추가 반복 0회, 솔트 없음 (fix) | C:1613 | 맞음 | RFC 9276 §3.1 "an iterations count of 0 MUST be used", "SHOULD NOT use a salt" |
| 4 | PGP 키 ID: v3 공개키 하위 64, v4 지문 하위 64, v6 지문 상위 64 (fix) | C:1188·1194 | 맞음 | RFC 9580 §5.5.4 |
| 5 | DKIM relaxed 정규화 (p4-fix-s22) | C:914 | 맞음 | RFC 6376 §3.4.2·3.4.4 |
| 6 | RMON: mib-2 16, RMON1 MAC 계층·RMON2 네트워크~응용 계층 (p4-fix-s22) | C:2121 | 맞음 | RFC 2819 `rmon OBJECT IDENTIFIER ::= { mib-2 16 }`, RFC 4502 |
| 7 | LimitRequestBody 기본 1GiB, 2.4.53 이하는 0 (student-fix) | S:206 | 맞음 | Apache core 문서 "Default: LimitRequestBody 1073741824", "In Apache HTTP Server 2.4.53 and earlier, the default value was 0" |
| 8 | version 줄이 없으면 BIND가 실제 버전 응답 (student-fix) | C:1717, S:193, P:637 | 맞음 | BIND ARM version 옵션 "The default is the real version number of this server" |
| 9 | 주요 브라우저 FTP 지원 제거 시기 (p4-fix-s22) | C:264 ("몇 해 전") | 확인 불가 | 릴리스 노트 미열람. 원고에 수치 없음 |
| 10 | vsftpd의 쓰기 가능 chroot 루트 거부 (p4-fix-s22) | 원고에 버전·옵션 없음 | 확인 불가 | vsftpd 변경 기록 미열람. 영향 없음 |
| 11 | 루트 KSK 첫 교체 2018년 (fix) | 원고에 연도 없음 | 확인 불가 | IANA 자료 미열람. 영향 없음 |

### s23 (웹 보안)

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | MySQL SLEEP() 정상 종료 시 0 반환 (fix) | P:774 | 맞음 | MySQL 8.0 참조 설명서 "then returns 0", 중단되면 1 |
| 2 | Apache 배포본 기본 CustomLog가 common (fix) | P 03 해설 | 맞음 | httpd 2.4.x docs/conf/httpd.conf.in: `CustomLog … common`, combined 줄은 주석 |
| 3 | HSTS preload 등록 요건 (fix) | C:1519, S:184 | 맞음 | hstspreload.org. O2 참조 |
| 4 | OWASP 세션 ID 엔트로피 최소 64비트 (fix) | C:1370 | 맞음 | OWASP Session Management Cheat Sheet "at least 64 bits of entropy" |
| 5 | Chromium Lax 기본값과 2분 Lax+POST 예외 (fix) | C:1008 | 맞음 | Chromium net/cookies/cookie_constants.cc `kLaxAllowUnsafeMaxAge = base::Minutes(2)`(main 브랜치, 오늘 기준 존재) |
| 6 | AWS IMDSv2: PUT 토큰, X-Forwarded-For 거부, 홉 제한 기본 1 (fix) | C:1057·1069 | 맞음 | AWS EC2 사용 설명서 "PUT requests are rejected if they contain an X-Forwarded-For header", "response hop limit … of 1" |
| 7 | MySQL Connector/J 기본이 클라이언트 측 에뮬레이션 (fix) | C:713 | 맞음 | Connector/J PropertyDefinitions.java: useServerPrepStmts 기본 false |
| 8 | OWASP 2025판 범주와 공개 시점 (p4-fix-s23) | C:414, S:90, P:684 | 부분 | 범주·현행 여부·SSRF 흡수는 맞음. 공개 날짜는 미확인. F2 |
| 9 | 윈도우 UNC 경로 RFI 사례 (fix) | C:1216 | 확인 불가 | PHP 공식 문서에 직접 서술 없음. 원고가 "사례가 알려져 있다"로 씀 |
| 10 | MSSQL·Oracle의 UNION 자료형 엄격성 (fix) | 그림 23-12 캡션 | 확인 불가 | 제조사 SQL 참조 미열람. 통용 사실과 일치 |
| 11 | KISA 보안약점 진단가이드 항목명 대응표 (p4-fix-s23) | 원고에 넣지 않음 | 확인 불가 | 가이드 PDF 미열람. 넣으려면 원문 대조가 선행돼야 한다는 기존 결정 유지 |

### s24 (시큐어 코딩·DB)

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | 보안 관리자: Java 17 제거 예정, JDK 24부터 켤 수 없음 (scope) | C:2062·2142, S:241, P:742 | 맞음 | JEP 486 "Permanently Disable the Security Manager", Release 24. 시작 옵션과 System.setSecurityManager 모두 불가, API는 뒤 릴리스에서 제거 예정. JEP 411(Java 17) |
| 2 | 진단가이드 구현 단계 항목 수(49/47), 설계 단계 20개 (fix) | C:96 (수치 없음) | 확인 불가 | law.go.kr 행정규칙 검색으로 「행정기관 및 공공기관 정보시스템 구축·운영 지침」 별표를 열려 했으나 본문에 닿지 못함. 원고에 수치가 없어 영향 없음 |
| 3 | 개인정보 암호화 안내서의 DB 암호화 방식 명칭 5종 (fix) | C:1815 | 확인 불가 | 안내서 PDF 미열람. 원고가 자료 이름·개수를 단정하지 않음 |
| 4 | 진단가이드 공식 항목명 띄어쓰기 (fix) | C 3·4절 표, S:22~ | 확인 불가 | 가이드 PDF 미열람 |
| 5 | 구축·운영 지침의 개발보안 적용 범위 (fix) | C:96 (수치 없음) | 확인 불가 | 2번과 같음. 원고가 "최신 고시를 확인한다"로 씀 |

## 마무리

상태: 완료
담당 파일: reports/p6-fact-pilgi-c.md (원고·GLOSSARY·PROGRESS 수정 없음)
한 일: s17~s24 확인 필요 82항목 판정(맞음 58, 틀림 0, 부분 2, 확인 불가 22), 수정 지시 2건, 보완 의견 3건
검사 결과: RFC 14종, 리눅스 커널 문서·소스, Snort 2.9.20 소스·매뉴얼, OpenSSH·httpd·Chromium·Connector/J 소스, man 페이지, 제조사·프로젝트 공식 문서로 대조. 문제 정답이 바뀌는 항목 없음
확인 필요: 확인 불가 22건 가운데 원고에 수치가 실제로 있는 것은 s18 #6·#7·#9, s21 #9~#11뿐이다(모두 유료 표준·제조사 문서). KISA 진단가이드·행안부 지침 PDF는 s24에 수치를 넣을 때만 필요하다
다음 사람에게: F1(s17 C:401, P:729)만 반영하면 된다. F2와 O1~O3은 선택. 임시 파일은 /tmp/claude-1000/s/876183355729/scratchpad/p6-pilgi-c/ 에 있다
