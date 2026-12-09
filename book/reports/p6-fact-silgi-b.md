# P6 사실 확인 — silgi-b (k08~k14)

상태: 완료

기준일: 2026-12-09. 원고·GLOSSARY·PROGRESS는 고치지 않았다. 임시 파일은 scratchpad `p6-silgi-b/`.

## 요약

- 모은 항목: 53건 (k08 5, k09 6, k10 4, k11 11, k12 7, k13 10, k14 10)
  - 출처: 각 장 `-student-fix.md`·`-fix.md`의 "확인 필요", PROGRESS.md 160·163·164·165행([P5 확인 필요])
- 판정: 맞음 44 / 틀림 1 / 부분 6 / 확인 불가 2
- 문제 정답·채점에 영향: 없음. 틀림 1건(k13 개념편 6절 Postfix 일괄 삭제 파이프)은 개념편 예시 명령이며, 문제 32번 해설이 이 파이프를 가리키므로 고친 뒤에도 서술은 그대로 유효하다.
- 원고 수정이 필요한 곳: 필수 2건(F1, F2), 권장 5건(F3~F7). 아래 "수정 지시 목록".

경로 약칭: C = `silgi/concepts/<장>.html`, P = `silgi/problems/<장>-problems.html`.

## 항목 표

### k08 (k08-vpn-tls-wireless)

| # | 항목(위치) | 판정 | 근거 |
|---|---|---|---|
| 1 | WPA3-Enterprise: PMF 필수 + `WPA-EAP-SHA256`, 전환 구성은 `WPA-EAP WPA-EAP-SHA256` 나열 (C 1559) | 부분 | hostapd.conf 주석(w1.fi/cgit/hostap/plain/hostapd/hostapd.conf): "PMF enabled: ieee80211w=1 and wpa_key_mgmt=WPA-EAP WPA-EAP-SHA256 / PMF required: ieee80211w=2 and wpa_key_mgmt=WPA-EAP-SHA256". 원고 설정값은 이와 일치. 다만 전환 구성에서 PMF가 선택(ieee80211w=1)이어야 한다는 점이 원고에 없다(F5). Wi-Fi Alliance WPA3 Specification 원문은 로그인 요구로 열지 못함(미확인) |
| 2 | SA Query: AP가 기존 연결 확인, 단말도 보호되지 않은 인증 해제·연결 해제를 받으면 같은 절차 (C 1458) | 부분 | AP 쪽: hostapd.conf `assoc_sa_query_max_timeout`(dot11AssociationSAQueryMaximumTimeout) 설명과 일치. 단말 쪽: wpa_supplicant `sme.c` `sme_event_unprot_disconnect()`는 사유 코드가 CLASS2_FRAME_FROM_NONAUTH_STA(6)·CLASS3_FRAME_FROM_NONASSOC_STA(7)일 때만 SA Query를 시작하고 그 밖의 보호되지 않은 프레임은 그냥 버린다. 원고는 "확인할 수 있다"로 써서 틀리지는 않으나 조건이 빠짐(F6). IEEE 802.11 원문은 유료라 미열람 |
| 3 | nmap `Forward Secrecy not supported by any cipher` 경고 줄과 순서 (C 1195, 1211) | 맞음 | nmap `scripts/ssl-enum-ciphers.nse` 852행 문구 일치. warnings는 `sorted_keys()`로 정렬 출력 → "64-bit block cipher 3DES…" 다음에 "Forward Secrecy…" 순서도 원고와 일치 |
| 4 | tcpdump AH 요약 줄의 `icv=` 표시는 4.99 계열, 옛 판에는 없음 (C 173, 185) | 맞음 | tcpdump `print-ah.c`: 4.99.0 태그에 `ND_PRINT("icv=0x")` 있음, 4.9.3 태그에는 `spi`·`seq`(+`sumlen`)만 있음. 로컬 tcpdump 4.99.4 |
| 5 | ike-scan `KeyExchange(96 bytes)`·`Hash(16 bytes)` (P 326·329·334) | 맞음 | 계산: modp768 = 768/8 = 96바이트, MD5 = 128/8 = 16바이트. 지문 SA 줄(Group=1:modp768, Hash=MD5)과 정합 |

### k09 (k09-router-security)

| # | 항목(위치) | 판정 | 근거 |
|---|---|---|---|
| 6 | `%SEC-6-IPACCESSLOGNP` = "그 밖의 IP 프로토콜" (C 1503) | 부분 | Cisco "Understanding Access Control List Logging"(sec.cloudapps.cisco.com/security/center/resources/access_control_list_logging.html) 표: LOGP = TCP·UDP, LOGDP = ICMP, LOGNP = "all other IPv4 protocols" — 이름과 뜻은 맞음. 다만 같은 표에 LOGSP = IGMP, LOGRP = IPinIP·GRE·EIGRP·OSPF·NOSIP·PIM이 따로 있어 "둘 다 없는 그 밖의 IP 프로토콜은 (전부) NP"는 과한 일반화(F7) |
| 7 | `ss -tan state syn-recv '( sport = :443 )'`는 머리글 1줄 포함 → `wc -l` 4097 = 1 + 4096 (P 633~640, 문제 29) | 맞음 | 로컬 실측(iproute2 6.1.0): state 필터를 써도 머리글 1줄(`Recv-Q Send-Q Local Address:Port Peer Address:Port`)이 나오고 일치 소켓 0개일 때 `wc -l` = 1. 채점 영향 없음 |
| 8 | 권한 수준 0의 명령은 disable·enable·exit·help·logout 다섯 (C 180) | 맞음 | Cisco IOS Security Command Reference `privilege` 항목: "There are five commands associated with privilege level 0: disable, enable, exit, help, and logout." |
| 9 | RIP의 passive-interface는 보내기만 멈추고 받기는 계속 (C 1421, P 471) | 맞음 | Cisco 문서 13675("How Does the Passive Interface Feature Work in EIGRP?"): RIP에서 "the passive-interface command restricts outgoing advertisements only" |
| 10 | `show ip ospf interface`의 `Message digest authentication enabled` / IOS 판에 따라 `Cryptographic authentication enabled` (C 1431, 1433) | 부분 | 확인된 것: IOS 12.2에서 MD5 설정 시 "Message digest authentication enabled / Youngest key id is 1"(Cisco 문서 13697). "Cryptographic authentication enabled"는 IOS XE OSPFv2 Cryptographic Authentication 문서에서 키 체인(HMAC-SHA) 구성의 출력으로 확인("Sending SA: Key 25, Algorithm HMAC-SHA-256 – key chain sample1"). 최신 IOS에서 `message-digest-key … md5` 구성도 이 문구로 나온다는 것은 1차 자료로 확인 못 함(기억으로는 그렇다). 원고의 "어느 쪽이든 MD5 인증이 켜졌다는 뜻"은 키 체인 HMAC-SHA일 수도 있으므로 부정확(F4) |
| 11 | `no service tftp`가 IOS 명령 참조에 없음 (C 489, 502) | 확인 불가 | 부재는 증명할 수 없음. Cisco 명령 참조 색인 페이지는 접근 거부(403). 원고는 "찾기 어려운 표기"로만 쓰고 실제 명령 `no tftp-server …`를 함께 적어 현 문구 유지 가능 |

### k10 (k10-app-protocols)

| # | 항목(위치) | 판정 | 근거 |
|---|---|---|---|
| 12 | allow-recursion 거부 + allow-query-cache any일 때 ra 없음·dig WARNING·캐시 답 제공 (C 198, 1381, P 475·480 문제 26) | 맞음 | BIND 9.18 `lib/ns/client.c`: RA 속성은 recursionacl·cacheacl 등을 모두 통과할 때만 설정. `bin/dig/dig.c`: 질의에 RD가 있고 응답에 RA가 없으면 ";; WARNING: recursion requested but not available" 출력. ARM `allow-query-cache`: 미지정 시 allow-recursion 값을 따름(원고 198행과 일치) |
| 13 | 같은 사용자의 rouser 줄이 둘이면 auth 수준·전체 트리 규칙이 남아 priv 강제가 무력해질 수 있음 (C 1179, P 601~608 문제 30) | 맞음 | net-snmp `agent/mibgroup/mibII/vacm_conf.c` `vacm_create_simple()`: 그룹 이름은 사용자 이름으로만 만들어지고(`grp%.28s`), rouser 줄마다 그 그룹에 수준별 access 항목을 하나씩 만든다(수준 생략 시 `auth`, OID 생략 시 `.1`/`_all_`). authNoPriv 요청은 auth 항목에 걸려 전체 트리를 읽는다(RFC 3415 선택 규칙) |
| 14 | vsftpd 로그인 줄과 전송 줄의 pid가 다를 수 있음 (C 742, P 551~555) | 맞음 | vsftpd `twoprocess.c` `common_do_login()`: 로그인 성공 뒤 fork해 새 자식이 세션을 처리. `logging.c`는 줄마다 `vsf_sysutil_getpid()`를 찍음 → LOGIN 줄(특권 부모)과 UPLOAD 줄(세션 자식)의 pid가 다르다 |
| 15 | 시스코 DHCP 스누핑의 chaddr–출발지 MAC 일치 검사(`ip dhcp snooping verify mac-address`) 기본 활성 (C 1337) | 맞음 | Catalyst 3750 Software Configuration Guide 12.2(55)SE, Table 22-1 "Default DHCP Snooping Configuration": "DHCP snooping MAC address verification — Enabled" |

### k11 (k11-web-app-vuln)

| # | 항목(위치) | 판정 | 근거 |
|---|---|---|---|
| 16 | 아파치 처리기 연결이 확장자를 대소문자 구분 없이 봄 (C 958) | 맞음 | httpd 2.4 mod_mime(AddHandler·AddType): "The extension argument is case-insensitive". 원고의 "~인 설정이면" 단서는 `<FilesMatch "\.php$"> SetHandler`(정규식, 대소문자 구분) 방식과 구별하므로 유지가 맞다 |
| 17 | AddHandler는 이름 속 모든 확장자를 봄 (C 885, 958) | 맞음 | 같은 문서: "Filenames may have multiple extensions and the extension argument will be compared against each of them." |
| 18 | Tomcat 오류 화면의 "Exception"·"Root Cause" 제목 (C 1324) | 맞음 | Tomcat `org/apache/catalina/valves/LocalStrings.properties`: `errorReportValve.exception=Exception`, `errorReportValve.rootCause=Root Cause` |
| 19 | 옛 판(2021) 가이드 항목명: 경로 추적·세션 예측·불충분한 세션 만료·세션 고정·크로스사이트 리퀘스트 변조 (C 1056, 1302, 1433, P 180) | 확인 불가 | 2021판 가이드 PDF 원문을 열지 못함(기억으로는 일치: PT·SE·SC·SF·CF 항목). 원고는 "옛 판을 따른 교재에서는 ~나오기도 한다"로 단정하지 않아 현 문구 유지 가능 |
| 20 | allow_url_include는 allow_url_fopen이 켜져 있어야 동작 (P 271·272, C 1115) | 맞음 | PHP 설명서 filesystem.configuration: "This setting requires allow_url_fopen to be on." |
| 21 | `Unknown column '3' in 'order clause'` (C 225) | 맞음 | MySQL `share/messages_to_clients.txt` ER_BAD_FIELD_ERROR: "Unknown column '%-.192s' in '%-.192s'" (8.0·8.4 동일) |
| 22 | php://filter 자체는 allow_url_include 제한 대상이 아니고 감싼 대상의 제한을 따름 (C 1076, 1081) | 맞음 | PHP 설명서 wrappers.php의 php:// 표: "Restricted by allow_url_include: php://input, php://stdin, php://memory and php://temp only" |
| 23 | 톰캣 `<CookieProcessor sameSiteCookies="lax"/>` (C 1288, P 569) | 맞음 | Tomcat 10.1 config/cookie-processor.html: sameSiteCookies 속성(unset/none/lax/strict) |
| 24 | MySQL SLEEP()의 반환값 0 (C 205~208, P 307) | 맞음 | MySQL 8.0 설명서 Miscellaneous Functions: "…then returns 0" |
| 25 | URLSearchParams가 퍼센트 인코딩을 풀어 줌 (P 133) | 맞음 | 로컬 node 실측: `new URLSearchParams("tab=%3Cimg%20src%3Dx%3E").get("tab")` → `<img src=x>` |
| 26 | web.xml cookie-config에 SameSite 전용 항목 없음 (C 1288, P 569) | 맞음 | Jakarta `web-common_6_0.xsd` cookie-configType: http-only·secure 등 전용 요소는 있고 SameSite 전용 요소는 없음. 단, 서블릿 6.0부터 일반 `<attribute>`(이름/값 쌍) 요소가 추가되어 SameSite를 줄 수 있다(보완은 선택, 수정 지시 없음) |

### k12 (k12-web-server-sec)

| # | 항목(위치) | 판정 | 근거 |
|---|---|---|---|
| 27 | TRACE는 코어가 URL→파일 대응 단계에서 직접 응답, Limit 계열로 제한 안 됨 (C 458·479, P 408·413) | 맞음 | httpd 2.4.x `modules/http/http_core.c`: `ap_hook_map_to_storage(ap_send_http_trace, …)`. `http_filters.c`: TraceEnable Off면 "TRACE denied by server configuration" + HTTP_METHOD_NOT_ALLOWED(405) |
| 28 | WebDAV 꺼진 경로의 정적 파일 PUT → 405, Dav PUT 덮어쓰기 → 204 (C 456·457, P 581·585·586 문제 31) | 맞음 | `server/core.c` `default_handler()`: GET·POST가 아닌 메서드는 OPTIONS를 빼고 HTTP_METHOD_NOT_ALLOWED. `modules/dav/main/mod_dav.c` `dav_created()`: 기존 자원을 바꿨으면 HTTP_NO_CONTENT(204), 새로 만들면 201 |
| 29 | AH01617·AH01618 문구 (C 1388·1389·1397, P 562~564·580) | 맞음 | `modules/aaa/mod_auth_basic.c`: AH01617 `user %s: authentication failure for "%s": Password Mismatch`, AH01618 `user %s not found: %s` — 원고 로그 줄 형식과 일치 |
| 30 | "server reached MaxRequestWorkers setting" 문구 (C 1134) | 맞음 | `server/mpm/prefork/prefork.c` AH00161, `event.c` AH00484: "server reached MaxRequestWorkers setting, consider raising the MaxRequestWorkers setting". MaxClients → MaxRequestWorkers 개명 2.3.13도 mpm_common 문서와 일치. (의견 1 참조) |
| 31 | Nikto 2.1.x 기본 User-Agent의 `(Test:…)` 꼬리 (C 1302·1313) | 맞음 | nikto 2.1.6 `nikto.conf`: `USERAGENT=Mozilla/5.00 (Nikto/@VERSION) (Evasions:@EVASIONS) (Test:@TESTID)`. 2.5.0 `nikto.conf.default`는 Chrome 문자열 |
| 32 | CA/B 포럼: 최대 유효기간이 단계적으로 줄어 2029년 47일 (C 1515) | 맞음 | CA/B Forum Ballot SC-081v3(2025-04-11): 398일 → 47일, "starting in March 2026 and concluding in March 2029" |
| 33 | Alias 문맥 "전역·가상 호스트" (C 1100, k12-review C-8) | 부분 | httpd 2.4 mod_alias 문서의 Alias 머리 표는 "Context: server config, virtual host"로 원고와 일치. 다만 본문에 "`<Location>` 안에서는 URL-path를 생략하고 쓸 수 있다. This syntax is available in Apache 2.4.19 and later"가 있다. 표 수정은 불필요, 보완은 선택 |

### k13 (k13-email-sec)

| # | 항목(위치) | 판정 | 근거 |
|---|---|---|---|
| 34 | DMARC 트리 탐색: 라벨이 많으면 왼쪽 라벨을 건너뛰어 최대 8번 질의 (C 1652·1655) | 맞음 | RFC 9989 4.10절 4단계: "If x >= 8, remove the left-most labels from the subject domain until 7 labels remain." 예시는 12라벨 이름에서 질의 8회. 정확한 값: 라벨이 8개 이상이면 첫 질의 뒤 오른쪽 7개 라벨만 남기고 이어 간다(원고에 숫자를 넣을지는 선택) |
| 35 | sendmail `AUTH=server … bits=` = SASL 보안 계층 키 길이({auth_ssf}) (C 1001·1020) | 맞음 | sendmail `srvrsmtp.c`: `"AUTH=server, relay=%s, authid=%.128s, mech=%.16s, bits=%d"`에 `*ssf` 전달. `doc/op/op.me`: "${auth_ssf} The keylength (in bits) of the symmetric encryption algorithm used for the security layer of a SASL mechanism." |
| 36 | 큐 보관 기간 기본 5일 (C 297, P 426 문제 25) | 맞음 | sendmail `conf.c`: `TimeOuts.to_q_return[i] = 5 DAYS`. Postfix postconf(5): `maximal_queue_lifetime (default: 5d)` |
| 37 | Postfix RBL 거부 문구 `554 5.7.1 Service unavailable; Client host [IP] blocked using …` (C 1120, P 423) | 맞음 | Postfix `mail_params.h` DEF_DEF_RBL_REPLY: "$rbl_code Service unavailable; $rbl_class [$rbl_what] blocked using $rbl_domain${rbl_reason?; $rbl_reason}", DEF_MAPS_RBL_CODE 554 |
| 38 | DNSBL 시험 항목 127.0.0.2 상시 등재 (C 1105~1110) | 맞음 | RFC 5782 5절: "IPv4-based DNSxLs MUST contain an entry for 127.0.0.2 for testing purposes." |
| 39 | SpamAssassin 기본 기준 5.0, `X-Spam-Status`·`X-Spam-Flag` (C 1124) | 맞음 | SpamAssassin `Conf.pm`: "required_score n.nn (default: 5)". 헤더 값 형식(`Yes, score=… required=…`)은 원문 대조하지 않음(기억으로는 일치) |
| 40 | sendmail `mailq` 머리줄, `-qS/-qR/-qI`, `/var/spool/clientmqueue` (C 1071~1081, 1095) | 맞음 | sendmail `queue.c` 4884행 머리줄 `-----Q-ID----- --Size-- -----Q-Time----- ------------Sender/Recipient-----------`와 "Total requests: %d" 일치. op.me: `-q[!][I|R|S][matchstring]`, `/var/spool/clientmqueue` |
| 41 | Postfix `postqueue -p` 출력과 일괄 삭제 파이프 (C 1083~1090) | 틀림 | 출력 형식은 맞음. 파이프의 awk 조건 `/ park@example\.com$/`는 레코드(항목 전체)의 끝, 곧 **마지막 수신자**가 park인 항목을 고른다. 주석은 "발신자가 park인 것"이라 명령과 설명이 어긋난다. 로컬 awk 실측: 발신자가 park인 항목은 안 잡히고 마지막 수신자가 park인 항목이 잡힘. postsuper(1) 예제는 "$7=sender, $8=recipient1"로 적는다(F1) |
| 42 | opendkim-genkey의 `h=sha256` 출력은 `-h sha256`을 줄 때(배포판 패키지는 옵션 없이도) (C 1472) | 맞음 | OpenDKIM `opendkim-genkey.in`: `$hashalgs`가 정의됐을 때만 `h=…;` 출력(상류 기본은 없음). 배포판 패키지의 기본 출력은 대조하지 않음 — 원고의 조건부 서술 유지 |
| 43 | DKIM 키 길이: 서명자 1024비트 이상 의무·2048 이상 권고, 1024 미만은 유효로 인정 안 함 (C 1469) | 맞음 | RFC 8301 3.2절: "Signers MUST use RSA keys of at least 1024 bits… SHOULD use… at least 2048 bits… Verifiers MUST NOT consider signatures using RSA keys of less than 1024 bits as valid signatures." |

### k14 (k14-db-sec)

| # | 항목(위치) | 판정 | 근거 |
|---|---|---|---|
| 44 | 오류 1290 문구 (C 970, P 394·414) | 맞음 | MySQL `messages_to_clients.txt` ER_OPTION_PREVENTS_STATEMENT: "The MySQL server is running with the %s option so it cannot execute this statement" |
| 45 | FILE 권한이 없으면 1045 Access denied (C 970, P 419·420) | 맞음 | MySQL 8.0 `sql/auth/sql_authorization.cc` `check_access()`: 전역 권한 부족 시 `ER_ACCESS_DENIED_ERROR`. 채점 기준("FILE 권한이 없어서"는 0점) 유지 |
| 46 | 운영체제 권한 없음: `Can't create/write to file … (Errcode: 13 - Permission denied)` (C 970, P 420) | 부분 | 이 문구는 5.7 형식(`mysys/errors.c`: "(Errcode: %d - %s)"). 8.0은 `mysys/errors.cc`: "Can't create/write to file '%s' (OS errno %d - %s)". 장이 8.0 기준(caching_sha2_password, validate_password 컴포넌트)이므로 8.0 문구로 맞춘다(F2). 정답·채점 영향 없음(해설 문구만) |
| 47 | 1143 열 권한 거부 `… command denied … for column …` (C 446·451) | 맞음 | ER_COLUMNACCESS_DENIED_ERROR: "%-.16s command denied to user '%-.48s'@'%-.64s' for column '%-.192s' in table '%-.192s'" |
| 48 | 일반 로그는 prepared statement의 Execute를 값이 채워진 꼴로 기록 (C 1090) | 맞음 | `sql/sql_prepare.cc`: 일반·느린 로그가 열려 있으면 `m_with_log`로 매개변수를 채운 질의 문자열을 만들고 `general_log_write(thd, COM_STMT_EXECUTE, …)`로 기록 |
| 49 | 누구나 쓸 수 있는 옵션 파일을 경고와 함께 무시 (C 987, P 385) | 맞음 | MySQL 8.0 설명서 Option Files: "On Unix platforms, MySQL ignores configuration files that are world-writable." `mysys/my_default.cc`: EE_IGNORE_WORLD_WRITABLE_CONFIG_FILE 경고 후 건너뜀 |
| 50 | SHOW GRANTS에서 동적 권한 줄이 전역 정적 줄 바로 다음 (C 456~464) | 맞음 | `sql_authorization.cc`: "Get global access" 다음에 "get dynamic privileges", 그 뒤 DB·테이블 수준 |
| 51 | USER_PRIVILEGES의 SUPER 보유에 mysql.session·debian-sys-maint (C 513~523) | 맞음 | `scripts/mysql_system_users.sql`: "GRANT SUPER ON *.* TO 'mysql.session'@localhost". debian-sys-maint(ALL PRIVILEGES)는 데비안 패키지 스크립트라 원문 대조하지 않음(기억으로는 일치) |
| 52 | `validate_password.changed_characters_percentage`가 없는 판에서는 7행 (C 803·815) | 맞음 | mysql-server 태그 대조: `components/validate_password/validate_password_imp.cc`에 8.0.33에는 없고 8.0.34에 있음. 설명서의 변수 목록은 8개. "8.0 초기 판"은 "8.0.33 이하"로 쓰면 더 정확(F3, 권장) |
| 53 | 1142 메시지의 @ 뒤는 접속 출발지, CREATE_OPTIONS의 `ENCRYPTION="Y"` (C 99·104, 1216~1229) | 맞음 | `sql_authorization.cc`: ER_TABLEACCESS_DENIED_ERROR에 `priv_user()`와 `host_or_ip()`(클라이언트 호스트)를 넣음. MySQL 8.0 설명서 InnoDB Data-at-Rest Encryption 예시 출력: `ENCRYPTION="Y"` |

## 수정 지시 목록

### 필수

**F1. [심각도: 오류] `silgi/concepts/k13-email-sec.html` 1089~1090행 — 일괄 삭제 파이프가 주석과 다르게 동작**
- 현재: `# postqueue -p | tail -n +2 | awk 'BEGIN { RS = "" } / park@example\.com$/ { print $1 }' \` / `| tr -d '*!' | postsuper -d -          ← 발신자가 park인 것 일괄 삭제`
- 바꿀 문구: `# postqueue -p | tail -n +2 | awk 'BEGIN { RS = "" } $7 == "park@example.com" { print $1 }' \` (둘째 줄과 주석은 그대로)
- 이어지는 괄호 설명(1091~1092행)에 한 구절 추가: "RS=""로 읽으면 항목 하나의 필드가 큐 ID($1), 크기($2), 도착 시각($3~$6), 발신자($7), 수신자($8~) 순이다."
- 근거: `RS=""`에서 정규식의 `$`는 줄 끝이 아니라 레코드 끝이라 현재 조건은 마지막 수신자를 본다(로컬 awk 실측으로 재현). postsuper(1) 예제 주석 "$7=sender, $8=recipient1, $9=recipient2" — https://www.postfix.org/postsuper.1.html
- 문제 영향: P 517행(문제 32 관련 개념)은 "발신자가 park인 큐 ID만 골라 postsuper -d -로 지우고(일괄 삭제 파이프는 개념편 6절)"라고만 써서 수정 불필요.

**F2. [심각도: 부정확] `silgi/concepts/k14-db-sec.html` 970행, `silgi/problems/k14-db-sec-problems.html` 420행 — 8.0 오류 문구**
- 현재(C 970): `ERROR 1 … Can't create/write to file … (Errcode: 13 - Permission denied)`
- 바꿀 문구: `ERROR 1 … Can't create/write to file … (OS errno 13 - Permission denied)`(5.7에서는 `(Errcode: 13 - Permission denied)`)
- 현재(P 420): "운영체제 권한이 없으면 `Errcode: 13 - Permission denied`다"
- 바꿀 문구: "운영체제 권한이 없으면 `OS errno 13 - Permission denied`(5.7은 `Errcode: 13`)다"
- 근거: mysql-server 8.0 `mysys/errors.cc` "Can't create/write to file '%s' (OS errno %d - %s)", 5.7 `mysys/errors.c` "(Errcode: %d - %s)" — https://github.com/mysql/mysql-server/blob/8.0/mysys/errors.cc
- 문제 영향: 없음(모범답안·채점 기준은 1290을 근거로 하며 이 문구를 요구하지 않는다).

### 권장

**F3. [심각도: 보완] `silgi/concepts/k14-db-sec.html` 815행**
- 현재: "이 변수가 없는 8.0 초기 판에서는 이 줄을 뺀 7개 행이 나온다."
- 바꿀 문구: "이 변수는 8.0.34에서 생겼으므로 그보다 앞선 판에서는 이 줄을 뺀 7개 행이 나온다."
- 근거: mysql-8.0.33 태그에는 없고 mysql-8.0.34 태그에 있음(`components/validate_password/validate_password_imp.cc`).

**F4. [심각도: 부정확] `silgi/concepts/k09-router-security.html` 1433행**
- 현재: "IOS 버전에 따라 이 줄은 `Message digest authentication enabled` 대신 `Cryptographic authentication enabled`로 나온다. 어느 쪽이든 MD5 인증이 켜졌다는 뜻이다."
- 바꿀 문구: "IOS 버전·설정 방식에 따라 이 줄은 `Cryptographic authentication enabled`로 나오기도 한다. 어느 쪽이든 암호학적 인증(다이제스트를 붙이는 방식)이 켜졌다는 뜻이며, 키 체인으로 설정한 경우에는 이어지는 `Sending SA: Key n, Algorithm …` 줄에서 알고리즘(MD5, HMAC-SHA-256 등)을 읽는다."
- 근거: Cisco IOS XE "OSPFv2 Cryptographic Authentication" 문서의 show 출력("Cryptographic authentication enabled / Sending SA: Key 25, Algorithm HMAC-SHA-256 – key chain sample1"), Cisco 문서 13697(12.2: "Message digest authentication enabled / Youngest key id is 1"). `message-digest-key` 구성이 최신 IOS에서 Cryptographic 문구로 나온다는 것은 미확인.

**F5. [심각도: 보완] `silgi/concepts/k08-vpn-tls-wireless.html` 1559행**
- 현재: "두 방식을 함께 받는 전환 구성은 `wpa_key_mgmt=WPA-EAP WPA-EAP-SHA256`처럼 둘을 나열한다(…)"
- 바꿀 문구: "두 방식을 함께 받는 전환 구성은 PMF를 선택(`ieee80211w=1`)으로 둔 채 `wpa_key_mgmt=WPA-EAP WPA-EAP-SHA256`처럼 둘을 나열한다(…)" — 괄호 속 단서는 그대로 둔다.
- 근거: hostapd.conf 주석 "PMF enabled: ieee80211w=1 and wpa_key_mgmt=WPA-EAP WPA-EAP-SHA256 / PMF required: ieee80211w=2 and wpa_key_mgmt=WPA-EAP-SHA256" — https://w1.fi/cgit/hostap/plain/hostapd/hostapd.conf. PMF를 필수로 둔 채 둘을 나열하면 PMF 미지원 단말은 붙지 못해 전환 구성이 되지 않는다.

**F6. [심각도: 보완] `silgi/concepts/k08-vpn-tls-wireless.html` 1458행**
- 현재: "단말 쪽도 보호되지 않은 인증 해제·연결 해제 프레임을 받으면 같은 절차로 AP에 확인할 수 있다."
- 바꿀 문구: "단말 쪽은 보호되지 않은 인증 해제·연결 해제 프레임을 버리되, 그 사유 코드가 'AP가 이 단말의 연결 상태를 모른다'는 뜻(코드 6·7)이면 같은 절차로 AP에 확인한다."
- 근거: wpa_supplicant `sme.c` `sme_event_unprot_disconnect()` — 사유 코드 CLASS2_FRAME_FROM_NONAUTH_STA·CLASS3_FRAME_FROM_NONASSOC_STA일 때만 SA Query 시작 — https://w1.fi/cgit/hostap/plain/wpa_supplicant/sme.c

**F7. [심각도: 보완] `silgi/concepts/k09-router-security.html` 1503행**
- 현재: "포트가 있는 TCP·UDP는 `IPACCESSLOGP`, 유형·코드가 있는 ICMP는 `IPACCESSLOGDP`, 둘 다 없는 그 밖의 IP 프로토콜은 `IPACCESSLOGNP`로 남는다."
- 바꿀 문구: "포트가 있는 TCP·UDP는 `IPACCESSLOGP`, 유형·코드가 있는 ICMP는 `IPACCESSLOGDP`로 남는다. 그 밖의 프로토콜은 종류에 따라 `IPACCESSLOGRP`(OSPF·EIGRP·GRE 등), `IPACCESSLOGSP`(IGMP), `IPACCESSLOGNP`(나머지 전부)로 갈린다."
- 근거: Cisco "Understanding Access Control List Logging"의 식별자 표 — https://sec.cloudapps.cisco.com/security/center/resources/access_control_list_logging.html

## 의견 (확신이 낮거나 선택 사항)

1. `silgi/concepts/k12-web-server-sec.html` 1134행 "오류 로그에 … 경고가 남는다" — 이 메시지의 로그 수준은 warn이 아니라 error(`APLOG_ERR`, AH00161/AH00484)이고 한 번만 기록된다. "메시지가 (한 번) 남는다"가 더 정확하다. 시험 답안에는 영향 없음.
2. `silgi/concepts/k11-web-app-vuln.html` 1288행 — 서블릿 6.0(톰캣 10.1 이상)은 `cookie-config` 안의 일반 `<attribute>` 요소로 SameSite를 줄 수 있다(web-common_6_0.xsd). "SameSite 전용 항목은 없다"는 그대로 참이므로 추가 여부는 선택.
3. `silgi/concepts/k13-email-sec.html` 1655행 그림 캡션 — RFC 9989의 정확한 값("라벨이 8개 이상이면 첫 질의 뒤 오른쪽 7개 라벨만 남긴다")이 확인되었으므로 숫자를 넣어도 된다. 현 문구도 틀리지 않다.
4. `silgi/concepts/k12-web-server-sec.html` 1100행 Alias 문맥 표 — 공식 문서 머리 표와 일치하므로 그대로 둔다. 2.4.19부터 `<Location>` 안 사용이 가능하다는 것은 시험 범위 밖.

## 확인하지 못한 것

- Wi-Fi Alliance WPA3 Specification 원문(로그인 요구로 내려받기 차단) — 항목 1은 hostapd.conf 기준으로만 판정.
- IEEE 802.11 원문(유료) — 항목 2는 hostapd·wpa_supplicant 소스 기준.
- 최신 IOS에서 `message-digest-key` 구성의 show 출력 문구(항목 10), `no service tftp` 부재(항목 11) — Cisco 명령 참조 일부 페이지 403/404.
- KISA 2021판 가이드 항목명(항목 19) — PDF 미열람.
- 검색 엔진(DuckDuckGo·Bing)은 봇 차단으로 쓰지 못했다. 위 판정은 모두 직접 연 1차 자료·소스·로컬 실측에 근거한다.

```
상태: 완료
담당 파일: reports/p6-fact-silgi-b.md (원고 수정 없음)
한 일: k08~k14 확인 필요 53건 판정 — 맞음 44, 틀림 1, 부분 6, 확인 불가 2. 수정 지시 7건(필수 2, 권장 5), 의견 4건
검사 결과: 1차 자료(RFC 9989·5782·8301, httpd·MySQL·BIND·net-snmp·vsftpd·sendmail·Postfix·Tomcat·nmap·tcpdump·hostapd 소스와 공식 문서, Cisco 문서) 대조 + 로컬 실측 3건(ss, awk, node)
확인 필요: WPA3 규격 원문, IOS 최신판 OSPF show 문구, no service tftp 부재, 2021판 가이드 항목명(모두 원고가 단정하지 않아 현 문구 유지 가능)
다음 사람에게: F1(k13 C 1089행 awk 조건)과 F2(k14 C 970·P 420 오류 문구)는 반영 필수. 문제 정답·채점 변경은 없다
```
