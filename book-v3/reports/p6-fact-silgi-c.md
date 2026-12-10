# P6 사실 확인 — silgi-c (k15~k21)

상태: 완료

기준일 2026-12-09. 원고·GLOSSARY·PROGRESS는 고치지 않았다. "행"은 HTML 파일의 행 번호다. C = `silgi/concepts/…`, P = `silgi/problems/…`.

## 요약

| 판정 | 건수 |
|---|---|
| 맞음 | 44 |
| 부분(수정·보완 지시 있음) | 6 |
| 틀림 | 0 |
| 확인 불가(1차 출처 미열람) | 12 |
| 해당 없음(원고에서 이미 빠졌거나 "예시"로 표시됨) | 4 |
| 합계 | 66 |

- 정답·채점이 바뀌는 항목은 없다.
- 부분 6건: k16 recent 모듈 기본값, k17 `--rwo` 화면 출력, k17 ifpromisc `PROMISC` 표기(같은 예가 rkhunter 출력·통합 시나리오·k99에도 걸림), k17 AIDE 요약 문자열(0.19 이후), k20 `ls -lZ`(RHEL 7 쪽만 미확인), k21 광고 표시 ⓑ(전자우편 기재 사항).
- 법령(k15·k20·k21)은 law.go.kr 현행 본문을 새로 받아 대조했다. 어긋난 곳은 없다.

## 대조한 원문

| 자료 | 얻은 방법 | 판 |
|---|---|---|
| 정보통신망법 | law.go.kr `lsInfoR.do?lsiSeq=290001` | 법률 제21988호, 2026-10-02 시행 |
| 정보통신망법 시행령, 별표 6(PDF) | `lsiSeq=290483`, `flDownload.do?flSeq=169700431` | 대통령령 제36728호, 2026-10-02 시행. 별표 6은 2021-01-05 개정본 |
| 개인정보 보호법 / 시행령 | `lsiSeq=283839` / `291731` | 법률 제21445호(2026-09-11 시행) / 대통령령 제36804호(2026-11-10 시행) |
| 클라우드컴퓨팅법 / 시행령 | `lsiSeq=277387` / `280955` | 법률 제21066호(2025-10-01 시행) / 대통령령 제35947호(2026-01-02 시행) |
| 개인정보의 안전성 확보조치 기준 | `admRulInfoR.do?admRulSeq=2100000281400` | 보호위원회고시 제2026-9호, 2026-07-01 시행 |
| ISMS-P 인증 고시 별표 7(PDF) | `admRulSeq=2100000244750`, `flSeq=152893983` | 2024-07-24 시행본(현행 최신) |
| rkhunter 1.4.6 `rkhunter`·`rkhunter.conf` | sources.debian.org 1.4.6-13 | |
| chkrootkit 0.58b `chkrootkit`·`ifpromisc.c` | sources.debian.org 0.58b-5 | |
| AIDE `aide.conf.5` | GitHub aide/aide master, v0.18.8 | |
| Nikto `db_content_search`, `nikto_httpoptions.plugin` | GitHub sullo/nikto master·2.5.0 | |
| Snort 2.9 `parser.c`, `README.active`, 설명서 3.2·3.8절 | GitHub 미러(eldondev/Snort), manual-snort-org S3 | |
| iptables-extensions(8) | 이 머신 man 페이지(iptables 1.8.10) | |
| 커널 `xt_recent.c`, `tainted-kernels.rst`, `syscall_64.tbl`·`syscall_32.tbl` | GitHub torvalds/linux master, 이 머신 `modinfo xt_recent` | |
| Apache `mod_log_config` 문서, `util_script.c`(2.2.x·2.4.x) | httpd.apache.org, GitHub apache/httpd | |
| memcached `protocol.txt`, OpenSSH 9.8 릴리스 노트, RHSA-2014:1293, NIST CSRC SP 800-61r3, Tenable 플러그인 41028 | 각 공식 사이트 | |
| AWS IAM 조건 연산자, KMS 키 삭제, CloudTrail 이벤트 기록 | docs.aws.amazon.com | |
| KISA 보호나라 메뉴 | boho.or.kr 첫 화면 | |

내려받은 사본은 `/tmp/claude-1000/s/876183355729/scratchpad/p6-silgi-c/`의 `dl/`, `law/`, `byl/`에 있다.

## 항목 표

### k15 클라우드 보안

| # | 항목(출처 보고서) | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | 통지 대상 중단: 연속 10분 이상, 24시간 안 2회 이상·합계 15분 이상 (student-fix) | C 1320, P 330·332 | 맞음 | 클라우드컴퓨팅법 시행령 제16조 제1호·제2호 |
| 2 | 제3자 제공 예외는 법원의 제출명령·법관이 발부한 영장 (student-fix) | C 1321, P 330 | 맞음 | 클라우드컴퓨팅법 제27조 제1항 |
| 3 | CSAP 유효기간 5년 (student-fix) | C 1327, P 332 | 맞음 | 시행령 제15조의7 제1항 |
| 4 | 유출 통지·신고 72시간, 신고 요건(1천 명 이상 등) (student-fix) | C 389, P 528 | 맞음 | 개인정보 보호법 시행령 제39조 제1항, 제40조 제1항 |
| 5 | 조건 키가 없으면 `Bool`은 불일치, `BoolIfExists`는 참 (student-fix) | C 581, P 357·359 | 맞음 | AWS IAM 사용 설명서 "Condition operators": 키가 없으면 "No match", `…IfExists`는 "evaluate the condition element as true" |
| 6 | CloudTrail 이벤트 기록 90일 (review, 기억 근거) | C 9절 | 맞음 | AWS CloudTrail 사용 설명서 "past 90 days of management events" |
| 7 | KMS 키 삭제 대기 7~30일 (review, 기억 근거) | C 840, P 491 | 맞음 | AWS KMS 개발자 안내서 "waiting period of 7 – 30 days. The default … is 30 days" |
| 8 | KISA DDoS 사이버대피소 현재 명칭·운영 (review, fix) | C 1234 | 맞음 | 보호나라(boho.or.kr) 서비스 메뉴에 "사이버대피소"가 지금도 있다. 원고의 "운영해 왔다"와 맞는다. 메뉴 이름은 "DDoS"가 빠진 "사이버대피소"다(고칠 필요는 없음) |
| 9 | CSAP 등급별 국내 소재 요건 (review, fix) | C 1330 | 맞음 | `p4-ismsp-names.md` 5절이 고시 별표 4 14.2.1 원문으로 이미 확정. 현재 원고 문구가 그 결론과 같다(이번에 고시는 다시 열지 않음) |

### k16 보안장비 운영

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 10 | Snort 2.9 수동 모드에서 reject의 RST·ICMP 주입 여부 (fix O-2) | C 155 | 맞음 | `README.active`: RST 여러 발 보내기는 "really only useful in passive mode", 인라인은 원본 대신 넣는다. 곧 수동 모드에서도 응답 주입은 되고 원본 패킷은 못 버린다. 원고 "이 모드에서만 … 원본 패킷을 실제로 버린다"는 정확하다. 필기 s20 1429행 "인라인에서만 차단 효과"도 틀리지 않다 |
| 11 | recent `--hitcount` 상한과 `ip_pkt_list_tot` 기본 20 (fix O-3) | C 1235 | 부분 | 설명서(iptables-extensions 8)는 `ip_pkt_list_tot=20`과 "초과하면 규칙 거부"를 적는다. 그러나 현행 커널 `xt_recent.c`는 `ip_pkt_list_tot` 초기값이 0(미설정)이고 상한은 `XT_RECENT_MAX_NSTAMPS − 1`이다. 이 머신 `modinfo xt_recent`는 "max. 255", 커널 master는 65535. 수정 지시 1 |
| 12 | threshold 네 인자의 순서 무관 (fix) | P 110 | 맞음 | Snort `parser.c`: 쉼표로 나눈 뒤 `type`·`track`·`count`·`seconds` 키워드를 `strcasecmp`로 가려 처리한다(순서 의존 없음) |
| 13 | limit 기본 `3/hour`, burst 5 (review, 기억 근거) | C 1137·1643 | 맞음 | iptables-extensions(8) "the default is 3/hour", "the default is 5" |
| 14 | hitcount = "이상", connlimit-above = 초과, time은 UTC 기본·`--kerneltz` (review, 기억 근거) | C 1230·1643 | 맞음 | 같은 man 페이지: "greater than or equal to the given value", "above n", "--kerneltz Use the kernel timezone instead of UTC" |
| 15 | 상대 content 재시도 "정해진 횟수 제한", sid 255·522 배포 룰 문구 (review) | — | 해당 없음 | 현재 원고에 두 서술이 없다(grep 0건). C 434의 재귀 검색 설명은 횟수 제한을 말하지 않는다 |
| 16 | 15.2절 TTL 삽입 예, 문제 18 IPS 장애 로그 (student-fix) | C 1584, P 18번 | 해당 없음 | 원고가 "(단순화)"·예시 로그로 밝혔다. 사실 판정 대상이 아니다 |

### k17 시스템 점검 도구

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 17 | `ALLOW_SSH_ROOT_USER`는 PermitRootLogin 값과 글자 비교, `prohibit-password`를 적으면 경고가 사라짐 (student-fix) | C 1282·1499, P 185·188 | 맞음 | rkhunter 1.4.6 17405~17414행: sshd_config 값을 소문자로 바꿔 `[ "${RKHTMPVAR2}" = "${ALLOW_SSH_ROOT_USER}" ]`로 비교. 설정값도 2956행에서 소문자화 |
| 18 | `PKGMGR` 지정 시 패키지 DB 값이 `--propupd` 때 rkhunter.dat에 저장 (student-fix) | C 1290 | 맞음 | rkhunter.conf 403~431행: "This is used when updating the file properties file ('rkhunter.dat'), and when running the file properties check", "All packaged files will use, and store, whatever hash function the relevant package manager uses". 보완 1 참조 |
| 19 | chkrootkit `-s 정규식`(grep -Ev), `-n`(NFS 건너뜀) (student-fix) | C 1123·1124·1132·1133, P 163 | 맞음 | chkrootkit 0.58b usage 2885~2889행: "-s REGEXP filter results of sniffer test through 'grep -Ev REGEXP'", "-n skip NFS mount points". 구현은 218~219행 |
| 20 | AIDE `X` = acl+selinux+xattrs+e2fsattrs+caps(컴파일된 것) (student-fix) | C 856 | 맞음 | aide.conf(5) 429행 "acl+selinux+xattrs+e2fsattrs+caps (if attributes are compiled in, added in AIDE v0.16)" |
| 21 | Nikto "Output from the phpinfo() function was found.", "OPTIONS: Allowed HTTP Methods: …" (student-fix) | C 381·402, P 478·479 | 맞음 | `db_content_search` 750510번, `nikto_httpoptions.plugin` 74행 |
| 22 | CVE-2024-6387은 OpenSSH 9.8p1에서 수정 (student-fix) | P 553 | 맞음 | OpenSSH 9.8 릴리스 노트: 8.5p1~9.7p1 영향. RHEL 패키지 판은 원고에 없다 |
| 23 | `--rwo` 화면에 세부 줄이 나오는가 (fix) | C 1370~1374 | 부분 | rkhunter `display()` 608~626행: `--rwo`이면 경고 줄과 그 아래 들여쓴 세부 줄(File, Current hash …)도 화면에 찍는다. C 1370 "경고와 그 세부 줄만 남는다"는 맞고, C 1374 "화면에는 무엇이 경고인지만 나오고, 자세한 내용은 로그에 있다"가 이와 어긋난다. 수정 지시 2 |
| 24 | Nessus CSV 플러그인 번호·이름, 41028의 v2 7.5·v3 5.9 (fix) | C 274~282 | 맞음 | tenable.com/plugins/nessus/41028: CVSS v2 7.5(High), v3 5.9(Medium), 이름 일치 |
| 25 | Nessus CSV의 Info 위험도 "None", Solution "n/a" (review, fix) | C 278·279 | 확인 불가 | Tenable 문서를 열지 않았다. 원고가 "값은 예시"로 표시해 두었다 |
| 26 | Nessus 2005년 3.0부터 비공개, OpenVAS 분기 (review, 기억 근거) | C 148 | 확인 불가 | 1차 자료 미열람. 통용 서술과 같다 |
| 27 | chkrootkit ifpromisc `PROMISC PACKET SNIFFER` 예, rkhunter 무차별 모드 검사 방식 (PROGRESS, cross-p4-fix) | C 1172·1180·1327·1429, k99 922 | 부분 | `ifpromisc.c`는 `SIOCGIFFLAGS`의 `IFF_PROMISC`가 켜졌을 때만 " PROMISC"를, 패킷 소켓이 있으면 " PACKET SNIFFER(…)"를 찍는다. tcpdump(libpcap)가 켠 무차별 모드는 이 플래그에 안 나타난다(이 책 k06·k07·k99 451행의 실측 결정과 같음). rkhunter의 "promiscuous interfaces" 검사도 `ifconfig`·`ip link` 출력의 PROMISC 글자를 본다(16281~16296행). 패킷 소켓 프로세스는 별도 검사 `packet_cap_apps`가 잡는다. 따라서 tcpdump만 돌 때의 출력은 `eth0: PACKET SNIFFER(/usr/sbin/tcpdump[2210])`다. 수정 지시 3 |
| 28 | AIDE 0.19 이후 요약 문자열 (review) | C 989·1497, P 468 | 부분 | v0.18.8 설명서는 `YlZbpugamcinHAXSEC`(원고와 같음). master(0.19 계열)는 `YlZbpugamcinHAXSECF`로 끝에 한 칸이 늘었다. 수정 지시 4(보완) |
| 29 | 옛 판 chkrootkit lkm 둘째 줄 문구 (review, 기억 근거) | C 1173 부근 | 확인 불가 | 0.58b의 현재 형식(`Searching for for hidden processes with chkproc`)은 원문 388행과 같다. 옛 판 한 줄 형식은 대조하지 않았다 |
| 30 | RHEL changelog 줄, Q30 플러그인 이름 (student-fix) | P 546·547 | 해당 없음 | 원고가 "형식 예·값은 예시"로 표시 |

### k18 침해사고 시나리오

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 31 | 본문 0바이트일 때 `%b`가 `-` (review, fix) | C 287·295, P 405·427 | 맞음 | Apache 2.4 mod_log_config "%b … In CLF format, i.e. a '-' rather than a 0 when no bytes are sent" |
| 32 | PROGRESS 92행의 "k18 개념 287 `200 0` 남음" | C 287 | 맞음(해소) | 현재 `200 -`다. C 890·P 518의 `200 0`은 curl `%{size_download}` 출력이라 무관 |
| 33 | vsftpd 로그인 줄과 전송 줄의 pid가 다름 (review, fix) | C 923~925 | 확인 불가 | vsftpd 소스를 열지 않았다. 실제 로그 관찰과 같은 모양이다 |
| 34 | Debian cron의 syslog 형식 `CRON[pid]: (user) CMD (…)` (fix) | C 346 | 확인 불가 | cron 소스 미열람. 통상 형식과 같다 |
| 35 | auditctl `-S`는 이름·번호 모두, x86-64 execve 59, i386 11 (student-fix2) | C 356·371, P 58·64 | 맞음 | 커널 `syscall_64.tbl` "59 64 execve", `syscall_32.tbl` "11 i386 execve". `-S`가 번호를 받는다는 점은 man 미설치로 기억 근거 |
| 36 | OpenBSD nc에 `-e` 없음 (student-fix2) | C 294 | 맞음 | 이 머신 nc(1)(OpenBSD netcat 1.226): "There is no -c or -e option in this netcat" |
| 37 | taint 비트 0=1, 9=512(W), 12=4096(O), 13=8192(E) (student-fix2) | C 609·624·1324, P 130 | 맞음 | 커널 `tainted-kernels.rst` 표. 12801 = 8192+4096+512+1, 12288 = 8192+4096 재계산 일치 |
| 38 | NIST SP 800-61 Rev.3, 2025년 발행, Rev.2 대체 (student-fix) | C 1214 | 맞음 | NIST CSRC "Date Published: April 2025, Supersedes: SP 800-61 Rev. 2" |
| 39 | auditd PATH 레코드 위치 (fix) | — | 해당 없음 | 원고 pre에 넣지 않았다 |

### k19 주요 취약점

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 40 | RHEL 7.0 기본 bash `bash-4.2.45-5.el7` (fix) | C 353 | 맞음 | RHSA-2014:1293 수정 패키지가 `bash-4.2.45-5.el7_0.2`. 원 패키지가 4.2.45-5.el7이라는 것과 맞는다 |
| 41 | Apache 2.2에도 `malformed header from script` 문구 (fix) | C 287 | 맞음 | httpd 2.2.x `util_script.c` 53행 "malformed header from script. Bad header=", 2.4.x 630행 "malformed header from script '%s': Bad header: %.30s". C 285의 Bad header 값도 30자 안이다 |
| 42 | memcached UDP 프레임 헤더 8바이트 (fix) | C 11절 trap | 맞음 | memcached `protocol.txt` "The frame header is 8 bytes long". 약 1,400바이트 분할은 대조하지 않음 |
| 43 | ntp-monlist `Public Clients (597)` 형식 (fix) | C 1157 | 맞음 | `k19-review.md`가 nse @output 원문으로 확정(이번에 다시 열지 않음) |
| 44 | bash 첫 패치 경고 문구, `() {` 4글자 검사 (review, 기억 근거) | C 187·203 | 확인 불가 | bash 소스 저장소(savannah cgit, GitHub 미러) 접근 실패. 당시 공개된 출력과 같다 |
| 45 | BAF 556.9(TA14-017A), BAF 정의 (review) | C 1069 | 확인 불가 | CISA 경보 원문 미열람. 통용 수치와 같다 |
| 46 | 데비안 changelog 경로 (student-fix) | P 02 해설 | 맞음 | 이 머신 `/usr/share/doc/bash/changelog.Debian.gz` 존재 |
| 47 | student-fix의 계산값(48바이트 id 출력, 440 = 8 + 72×6, 152 = 8 + 72×2) | C 280·1132 | 맞음 | 재계산 일치(`uid=48(apache) gid=48(apache) groups=48(apache)` 47자 + 줄바꿈) |

### k20 정보보안 일반·관리

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 48 | ISMS-P 항목 번호·이름 13개(2.2.2, 2.2.5, 2.3.2, 2.3.4, 2.5.1, 2.5.2, 2.5.5, 2.5.6, 2.6.4, 2.6.6, 2.8.3, 2.8.6, 2.9.3) (student-fix, PROGRESS) | C 14절 표, P 33 | 맞음 | 인증 고시 별표 7: 직무 분리, 퇴직 및 직무변경 관리, 외부자 계약 시 보안, 외부자 계약 변경 및 만료 시 보안, 사용자 계정 관리, 사용자 식별, 특수 계정 및 권한 관리, 접근권한 검토, 데이터베이스 접근, 원격접근 통제, 시험과 운영 환경 분리, 운영환경 이관, 백업 및 복구관리. 원고 표기와 모두 같다. 1영역 항목명(1.1.2~1.4.3)도 일치 |
| 49 | 침해사고 신고 24시간 (student-fix) | C 1156, P 23 | 맞음 | 정보통신망법 제48조의3 제1항 "알게 된 때부터 24시간 이내"(2026-03-31 개정으로 법률에 직접 규정) |
| 50 | CISO 겸직 제한 5조 원 / ISMS 의무 대상 중 5천억 원 (fix) | C 599, P 595·603 | 맞음 | 시행령 제36조의7 제5항 → 제1항 제2호 가목·나목. 상근 요건은 같은 조 제6항 |
| 51 | 제48조의3 제4항 이용자 통지 대상 (fix) | C 1156 | 맞음 | 시행령 제58조의9 제1항 제1호~제3호(2시간 이상 장애·중단, 이용자 정보 유출 등 또는 그 가능성, 이에 준하는 경우) |
| 52 | 개인정보 유출 72시간 (review, fix) | C 1156 | 맞음 | 개인정보 보호법 시행령 제39조·제40조 |
| 53 | DoA 원어 "Degree of Assurance" (student-fix) | C 606 | 확인 불가 | 1차 자료를 찾지 못했다. 국내 수험서·KISA 자료의 관용 표기와 같고 GLOSSARY·필기와도 일치한다 |
| 54 | RHEL 7 이하 `ls -lZ` 형식 차이 (fix) | C 359 | 부분 | 현행 coreutils의 `ls -lZ`가 크기·시각을 함께 보여 주는 것은 이 머신에서 확인. RHEL 7 이하 형식은 확인하지 못했다(기억 근거 그대로). 원고 수정 불필요 |

### k21 정보보안 법규

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 55 | 제48조의3 제1항 후단 간주에 개인정보 유출 신고가 드는지 법문에 명시 없음 (student-fix) | C 820·1079, P 209 | 맞음 | 법문: "이미 다른 법률에 따른 침해사고 통지 또는 신고를 했으면 전단에 따른 신고를 한 것으로 본다". 대상이 "침해사고 통지 또는 신고"로만 적혀 있다. 원고의 "명시가 없으므로 각각 쓴다"는 법문과 맞다 |
| 56 | 제4항 후단(이용자 통지 간주)과 유출 통지의 관계 (student-fix) | P 557 | 맞음 | 법문: "이미 다른 법률에 따른 침해사고 통지를 하였으면 전단에 따른 통지를 한 것으로 본다". 역시 "침해사고 통지"다. 원고가 단정하지 않은 것이 맞다 |
| 57 | 전자우편의 "(광고)" 위치 = 제목이 시작되는 부분 (student-fix) | C 843 | 맞음 | 시행령 별표 6 전자우편 1호 "제목이 시작되는 부분에 (광고)를 표시" |
| 58 | 같은 표 ⓑ "전송자의 명칭과 연락처(전화번호 또는 주소)" | C 843 | 부분 | "전화번호 또는 주소"는 별표 6의 "그 밖의 전자적 전송매체(음성 외)"에만 맞다. 전자우편은 본문에 "전송자의 명칭·전자우편주소·전화번호 및 주소", 팩스는 "명칭, 전화번호 및 주소"다. 수정 지시 5(보완) |
| 59 | 정보통신망법 제2조 제1항 제4호 이용자 정의가 2026-01-06 개정으로 고시 정의와 문언이 다름 (student-fix) | C 324 | 맞음 | 현행 법: "정보통신서비스 제공자가 직접 제공하거나 게재자를 통하여 제공되는 정보통신서비스 또는 정보를 이용하는 자"(제2조 제1항 개정 연혁에 2026. 1. 6.). 고시 제2조 제2호: "…정보통신서비스 제공자가 제공하는 정보통신서비스를 이용하는 자". 원고는 고시 정의를 썼고 근거 표기도 "고시 제2조 제2호"다 |
| 60 | 침해사고 미신고·지연 신고 5천만원 이하, 수신 동의 확인 의무 위반 3천만원 이하, 광고 과징금 매출액 6% | C 81·810·848, P 31 해설 | 맞음 | 법 제76조 제1항 제2호(신설 2026-03-31), 제76조 제2항 제9호의2, 제50조의9 제1항 |
| 61 | 보완 신고 24시간, 14일 기산점, 2년 확인 기한 | C 804·844, P 30·31 | 맞음 | 시행령 제58조의8 제2항, 제62조의2, 제62조의3 제1항 |
| 62 | 고시 제7조 제2항은 방식(일방향·양방향)을 특정하지 않음, 제5조 권한 관리 문언 | C 453·490, P 164 | 맞음 | 고시 제7조 제1항 단서·제2항, 제5조 제1항~제6항 원문 |
| 63 | Q15(가) 판례 취지(대법원 2005도870) (review, 기억 근거) | P 15 | 확인 불가 | 판례 원문 미열람. 원고에 판례 번호는 없다 |
| 64 | 카드번호 저장에 관한 KISA 암호화 안내서 문구 (review) | P 164 | 확인 불가 | 안내서 미열람. 원고는 고시 문언만 근거로 썼고 그 문언은 62번에서 확인 |
| 65 | 식품 알레르기 = 민감정보 (review) | P 525 | 확인 불가 | 해석 판단. 원고는 "보는 것이 일반적"으로 써서 단정하지 않았다 |
| 66 | 휴직 = 고시 제5조 제2항의 "변경" (review) | C 358 | 확인 불가 | 해설서 미열람. 고시 문언은 "개인정보취급자 또는 개인정보취급자의 업무가 변경되었을 경우"다 |

60~62번은 확인 필요 목록에 없었지만 같은 조문을 대조하다 함께 확인한 것이다.

## 수정 지시

1. **[부정확] k16 C 1235 — recent 모듈 보관 개수 기본값**
   - 현재: "recent 모듈은 출발지마다 최근 타임스탬프(Timestamp)를 정해진 개수만큼만 보관한다(커널 모듈 매개변수 ip_pkt_list_tot, 기본 20). iptables-extensions(8) 설명서는 --hitcount를 이 값보다 크게 줄 수 없다고 적는다(커널 버전에 따라 이 상한은 달라질 수 있다)."
   - 바꿀 문구: "recent 모듈은 출발지마다 최근 타임스탬프(Timestamp)를 정해진 개수만큼만 보관한다. iptables-extensions(8) 설명서는 이 개수를 커널 모듈 매개변수 ip_pkt_list_tot(설명서 표기 기본 20)로 적고, --hitcount를 이 값보다 크게 주면 규칙이 거부된다고 한다. 요즘 커널은 이 매개변수를 지정하지 않으면 규칙의 hitcount에 맞춰 보관 개수를 잡고, 상한만 둔다(`modinfo xt_recent`의 "max. 255" 등 판마다 다름)."
   - 근거: 커널 `net/netfilter/xt_recent.c`(`static unsigned int ip_pkt_list_tot __read_mostly;` 초기값 없음, `if (info->hit_count >= XT_RECENT_MAX_NSTAMPS)`), 이 머신 `modinfo xt_recent`. 설명서 문구는 man 1259~1261·1299행.
   - 정답 영향: 없음(C 1643 요약, 문제 204·211행은 이 값에 기대지 않는다).

2. **[부정확] k17 C 1374 — `--rwo` 화면 출력 설명**
   - 현재: "화면에는 무엇이 경고인지만 나오고, 자세한 내용은 로그에 있다."
   - 바꿀 문구: "화면에는 경고 줄과 그 세부 줄(File, Current hash, Stored hash 등)이 나온다. 시각이 붙은 전체 기록과 경고가 아닌 검사 결과는 로그에 있다."
   - C 1371~1373의 예시 출력은 `…` 생략 표시가 있어 그대로 둬도 된다. 세부 줄을 한두 개 더 보여 주면 더 정확하다(예: `         Current hash: 9f2c4d0b…e71a`).
   - 근거: rkhunter 1.4.6 `display()` 608행(경고 줄을 시각 떼고 출력), 625~626행(`--rwo`일 때 9칸 들여쓴 로그 줄도 화면에 출력).
   - 정답 영향: 없음.

3. **[부정확] k17 C 1172·1180·1327·1429, k99 C 922 — tcpdump 예에 `PROMISC` 글자**
   - 현재(C 1172, C 1429): `eth0: PROMISC PACKET SNIFFER(/usr/sbin/tcpdump[2210])`. C 1180: "eth0가 무차별 모드이고 tcpdump가 패킷 소켓을 열고 있다." C 1327: `Checking for promiscuous interfaces [ Warning ]`.
   - 문제: ifpromisc와 rkhunter의 promiscuous 검사는 인터페이스 플래그(`IFF_PROMISC`, `ip link`의 PROMISC 글자)를 본다. tcpdump 같은 libpcap 프로그램이 켠 무차별 모드는 이 플래그에 나타나지 않는다(이 책 k99 451행, PROGRESS "PROMISC" 결정과 같은 사실). tcpdump만 도는 상황이면 실제 출력은 `eth0: PACKET SNIFFER(/usr/sbin/tcpdump[2210])`이고 rkhunter의 그 줄은 경고가 아니다.
   - 수정안 (가) 권장: 시나리오에 한 줄을 더해 출력을 그대로 살린다. C 1180 첫 문장을 "eth0에 PROMISC 플래그가 켜져 있고(누군가 `ip link set eth0 promisc on`으로 직접 켰다는 뜻이다. tcpdump가 스스로 켠 무차별 모드는 이 플래그에 나타나지 않는다) tcpdump가 패킷 소켓을 열고 있다."로 바꾼다. C 1364의 "무차별 모드 인터페이스" 설명에도 "(인터페이스 플래그 기준)"을 붙인다.
   - 수정안 (나): C 1172·1429에서 `PROMISC `를 빼 `eth0: PACKET SNIFFER(/usr/sbin/tcpdump[2210])`로 하고, C 1180을 "tcpdump가 eth0에 패킷 소켓을 열고 있다"로, C 1327을 `Checking for packet capturing applications [ Warning ]`으로 바꾼다. 그림·타임라인에 같은 문자열이 있으면 함께 고친다.
   - k99 C 922의 결과 예시는 어느 안을 택하든 k17과 같은 문자열로 맞춘다.
   - 근거: chkrootkit 0.58b `ifpromisc.c` 274~290행(`ptr->flags & IFF_PROMISC`, 328행 `SIOCGIFFLAGS`), rkhunter 16281~16296행(`ifconfig`·`ip link` 출력에서 `/PROMISC/` 검색), 16397행 `packet_cap_apps`.
   - 정답 영향: 없음. 문제 12(P 158~165)는 `ens3: PACKET SNIFFER(/usr/sbin/dhclient[688])`라 이미 정확하다.

4. **[보완] k17 C 989(그림 K17-15 캡션)·C 1497 — AIDE 요약 문자열의 판 한정**
   - 현재: "AIDE 요약 문자열(YlZbpugamcinHAXSEC 형식)"
   - 바꿀 문구: 캡션 끝에 "(0.18 기준. 0.19부터는 끝에 한 칸이 더 붙어 YlZbpugamcinHAXSECF다)"를 더한다.
   - 근거: aide.conf(5) v0.18.8 285행과 master 294행.
   - 정답 영향: 없음(P 468 해설은 "YlZbpugamcinH 뒤에 확장 속성 칸"이라 판과 무관).

5. **[보완] k21 C 843 — 광고 표시 의무 ⓑ의 매체별 차이**
   - 현재: "ⓑ 전송자의 명칭과 연락처(전화번호 또는 주소)"
   - 바꿀 문구: "ⓑ 전송자의 명칭과 연락처(문자 등은 전화번호 또는 주소, 전자우편은 본문에 전자우편주소·전화번호·주소를 모두)"
   - 근거: 시행령 별표 6(2021-01-05 개정) 전자우편 2호 가목 "전송자의 명칭·전자우편주소·전화번호 및 주소", 그 밖의 전자적 전송매체 2호 가목 "전송자의 명칭과 전화번호 또는 주소".
   - 정답 영향: 없음. P 31의 2번(전자우편)은 표시 의무가 아니라 2년 확인 의무로 판정하고, 지문의 메시지도 "…"로 줄여 표시 사항 누락을 묻지 않는다.

## 보완 메모(수정 지시 아님)

- 보완 1 (k17 C 1290): `PKGMGR=DPKG`는 패키지 DB의 MD5 값만 쓰고 권한·소유자 등은 주지 않는다(rkhunter.conf 412~421행). 원고의 "패키지 DB를 쓰면 … 위험이 줄어든다"에 "데비안 계열은 MD5 해시만 온다"를 한 구절 더할 수 있다. 데비안 패키지의 기본값은 `NONE`이다(같은 파일 437~440행).
- 보완 2 (k16 C 155): "수동 모드에서도 reject·resp는 RST·ICMP를 끼워 보낼 수 있지만(능동 응답을 켠 빌드), 원본 패킷은 이미 지나갔다"를 한 문장 더하면 필기 s20 1429행과 함께 오해가 없다. 필기 s20은 고칠 필요가 없다.
- 다른 장에 걸린 같은 사실: 침해사고 신고 24시간·이용자 통지 대상(k20 C 1156, k21 C 804~820), 겸직 제한 금액(k20 C 599·P 595·603, k21 C 749·874·1101), 유출 72시간(k15 C 389·P 528, k20 C 1156, k21 6절), 클라우드 중단 통지 요건(k15, 필기 s31). 모두 현행 원문과 같아 교차 정정할 곳은 없다.

## 마무리

```
상태: 완료
담당 파일: reports/p6-fact-silgi-c.md (원고는 고치지 않음)
한 일: k15~k21 확인 필요 66건 판정 — 맞음 44, 부분 6, 틀림 0, 확인 불가 12, 해당 없음 4. 수정 지시 5건(부정확 3, 보완 2), 보완 메모 2건
검사 결과: 정답·채점 영향 0건. 법령 6종·고시 2종 현행본 재수신 대조, 어긋남 0건
확인 필요: 확인 불가 12건(Nessus CSV "None", Nessus·OpenVAS 연혁, 옛 chkrootkit lkm 문구, vsftpd pid, Debian cron 로그 형식, bash 패치 경고 문구, TA14-017A 수치, DoA 원어, k21 판례·안내서·알레르기·휴직 4건. k21 4건은 원고가 단정하지 않음)
다음 사람에게: 수정 지시 3(k17 PROMISC)은 (가)·(나) 중 하나를 골라 k17 네 곳과 k99 922행을 함께 고친다. 수정 지시 1·2는 문장 교체만 하면 된다
```
