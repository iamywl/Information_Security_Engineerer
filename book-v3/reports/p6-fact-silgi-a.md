# P6 사실 확인 — silgi-a (k01~k07)

상태: 완료
담당 파일: reports/p6-fact-silgi-a.md (원고·GLOSSARY·PROGRESS 수정 없음)
한 일: k01~k07의 student-fix·fix·review 보고서와 PROGRESS "[P5 확인 필요]"·미결 사항에서 확인 필요·기억 근거 항목 53건을 모아 1차 출처로 판정. 맞음 34 / 부분 2 / 틀림 0 / 확인 불가 14 / 판정 불요 3.
검사 결과: 정답·채점이 바뀌는 항목 0건. 수정 지시 8건(모두 단정 수위 조정·정확한 값 보충, 선택 반영).
확인 필요: 확인 불가 14건(아래 표의 "불가") — 대부분 윈도우 실기기 출력 형식. 원고가 이미 비단정 문장이라 그대로 두어도 틀린 진술은 아님.
다음 사람에게: 수정 지시 F-1·F-2(k04·k02 단정 가능), F-3(k05 removeServerHeader 버전), F-6(k01 Account Lockout 한 줄)만 반영하면 충분. PROGRESS의 k01·k03·k04·k05·k06·k07 "[P5 확인 필요]" 줄은 아래 판정으로 [해결] 처리 가능(k05 ForceKeyProtection 숫자 대응, k01 net accounts 출력만 "불가"로 남음).

근거 자료 위치(임시): /tmp/claude-1000/s/876183355729/scratchpad/p6-silgi-a/dl/ (nmap·리눅스 커널·glibc·systemd·cronie·tomcat·chrony·linux-pam 소스 사본). KISA 2026 가이드 사본: /tmp/claude-1000/k05-review/dl/win.txt.

## 요약

| 장 | 항목 | 맞음 | 부분 | 틀림 | 불가 | 판정 불요 |
|---|---|---|---|---|---|---|
| k01 | 8 | 3 | 0 | 0 | 4 | 1 |
| k02 | 5 | 4 | 0 | 0 | 1 | 0 |
| k03 | 7 | 6 | 0 | 0 | 0 | 1 |
| k04 | 7 | 5 | 0 | 0 | 1 | 1 |
| k05 | 9 | 2 | 2 | 0 | 5 | 0 |
| k06 | 7 | 5 | 0 | 0 | 2 | 0 |
| k07 | 10 | 9 | 0 | 0 | 1 | 0 |
| 계 | 53 | 34 | 2 | 0 | 14 | 3 |

## 항목 표

위치 표기: C = silgi/concepts, P = silgi/problems, 숫자는 행 번호.

### k01 (윈도우 운영)

| # | 항목 | 원고 위치·문구 | 판정 | 근거 |
|---|---|---|---|---|
| 1 | 기본 제공 Administrator(RID 500) 잠금 적용 | C:1267 "전통적으로 잠금 대상에서 빠져 있었고 최근 버전은 정책으로 포함할 수 있게 바뀌는 등 버전·업데이트마다 다르므로" | 맞음 | Microsoft KB5020282: 2022-10-11 이후 누적 업데이트에서 「Allow Administrator account lockout」 정책 추가. 윈도우 11 22H2 또는 그 업데이트가 설치 전에 들어간 새 장비만 기본 사용, 기존 장비는 직접 켜야 함. 네트워크 로그온(RDP 등)에만 적용, 콘솔 로그온은 잠금 중에도 허용. https://support.microsoft.com/en-us/topic/kb5020282-account-lockout-available-for-built-in-local-administrators-bce45c4d-f28d-43ad-b6fe-70156cb2dc00 → F-7(선택) |
| 2 | Audit Account Lockout의 Success 설정이 남기는 이벤트 | 원고 미기재(집필자가 뺌). C:1327·k05 C:902 출력에 `Account Lockout  Success`가 있음 | 맞음(뺀 판단 타당) | MS Learn Audit Account Lockout: 이벤트는 4625(F)뿐, "This subcategory doesn't have Success events". 따라서 Success만 켠 상태에서는 잠긴 계정의 로그온 시도 4625가 남지 않는다. https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-account-lockout → F-6(보완) |
| 3 | net accounts 출력 줄 이름·`Lockout threshold: Never` | C:1411~1417, C:1443 | 불가 | MS Learn net accounts 문서에 출력 예가 없음. 영문판 통용 출력(줄 이름·Never 표기)과는 일치(기억 근거). 실기기 필요 |
| 4 | PowerShell 5.1에서 `sc config …`의 오류 문구 | P 문제 10 — 문구를 싣지 않음 | 판정 불요 | 원고에 문구가 없음. C:117~119의 "sc는 Set-Content 별칭"은 PowerShell 5.1 기본 별칭과 일치 |
| 5 | 7045의 Service Name 칸 = 표시 이름 | C:925 | 불가 | Microsoft 공식 문서에 명시 없음. 공개된 7045 로그 사례(표시 이름 형태가 찍힘)와는 일치(기억 근거). 4697은 서비스 이름이라는 대비도 같은 근거 |
| 6 | TaskScheduler/Operational 로그 기본 비활성 | C:1005 "작업 기록이 켜져 있을 때만 쌓이므로 서버에 따라 비어 있을 수 있다" | 불가 | 1차 문서 찾지 못함. 원고가 기본값을 단정하지 않고 `wevtutil gl`로 확인하라고 했으므로 현 문장 유지 |
| 7 | `sc config … start=disabled`(공백 없음) 허용 빌드 | C:945 "틀린 형식으로 본다" | 맞음 | MS Learn sc.exe config: "A space is required between an option and its value (for example, type= own). If the space is omitted, the operation fails." 원고 채점 기준이 공식 문서와 같다 |
| 8 | 고급 감사 한글 하위 범주 이름 2개 | 영문 병기로 보완된 상태 | 불가 | 한글판 실기기·한글 원문 없음. 영문 병기가 있어 판정에 지장 없음 |

### k02 (유닉스 운영)

| # | 항목 | 원고 위치·문구 | 판정 | 근거 |
|---|---|---|---|---|
| 9 | RHEL `passwd -l` 뒤 shadow 접두 `!!` | C:226·234, 그림 K02-3 | 불가 | libuser 소스(pagure) 접근 실패(404). RHEL 계열에서 `passwd -l`이 `!!`, `usermod -L`이 `!`라는 것은 기억 근거. 원고 예시는 그대로 둔다 |
| 10 | RHEL 9 `sudo -i`의 PAM 서비스명 sudo-i | C 4절 1행 해설 "찍힐 수 있다" | 맞음 | CentOS Stream 9 sudo.spec: `--with-pam-login`으로 빌드하고 `/etc/pam.d/sudo-i`를 설치(spec 100·180·196행). https://gitlab.com/redhat/centos-stream/rpms/sudo/-/blob/c9s/sudo.spec → F-2 |
| 11 | pam_unix `session opened for user dev(uid=1002) by (uid=0)` 형식 | P:434 | 맞음 | linux-pam pam_unix_sess.c: `"session opened for user %s(uid=%s) by %s(uid=%lu)"`, 로그인 이름이 없으면 `by (uid=0)`. sshd는 로그인 이름이 비어 이 형태가 된다 |
| 12 | faillock Valid 열 V/I | C:1267·1274 | 맞음 | pam_faillock main.c: 머리글 `When Type Source Valid`, `status & TALLY_STATUS_VALID ? "V":"I"`. 유효하지 않은(기간 지난) 기록은 I로 표시되고 목록에는 남는다 |
| 13 | RHEL 9에서 login.defs UMASK를 적용하는 주체 | C:761 "PAM의 pam_umask 등" | 맞음 | authselect 프로필 postlogin: `session optional pam_umask.so silent`. pam_umask는 login.defs의 UMASK를 읽는다 |

### k03 (시스템 해킹)

| # | 항목 | 원고 위치·문구 | 판정 | 근거 |
|---|---|---|---|---|
| 14 | FORTIFY_SOURCE=2가 쓰기 가능 메모리의 서식 문자열 %n을 거부 | P:523 (문제 28 해설) | 맞음 | glibc stdio-common/vfprintf-process-arg.c `form_number`: PRINTF_FORTIFY일 때 서식이 쓰기 가능 영역이면 `__libc_fatal ("*** %n in writable segments detected ***")` |
| 15 | checksec 판별 출력 형식 | C 499~510 "판에 따라" | 맞음 | slimm609/checksec README: 새 판은 `checksec file /bin/ls`, 열은 `RELRO Stack Canary NX PIE RPATH RUNPATH Symbols FORTIFY Fortified Fortifiable Name`. 2.x의 마지막 열 이름 FILE은 대조하지 못함 |
| 16 | RHEL /etc/cron.d/0hourly 128바이트 | C:975 | 맞음 | cronie contrib/0hourly 원문이 정확히 128바이트, cronie.spec이 644로 설치 |
| 17 | /dev/shm은 nosuid | P 문제 30, fix 반영분 | 맞음 | systemd src/shared/mount-setup.c: /dev/shm `MS_NOSUID|MS_NODEV|MS_STRICTATIME`. 이 서버 mount 출력도 `nosuid,nodev` |
| 18 | fs.suid_dumpable 기본 0 | C:344 | 맞음 | 커널 Documentation/admin-guide/sysctl/fs.rst: 0 (default). 참고: Ubuntu는 apport가 2로 바꿔 둠(이 서버 실측 2) — 원고는 RHEL 기준이라 수정 불요 |
| 19 | 데비안 cron의 /etc/cron.d 파일 이름 규칙 | k03 fix에서 단정 수위 낮춤 | 맞음 | 이 서버 cron(8): 영문 대소문자·숫자·밑줄·하이픈만, 점이 있으면 무시. cronie는 점으로 시작하는 이름을 건너뜀(k03-review에서 소스 확인) |
| 20 | chkrootkit·rkhunter 출력 문구 | C 1112 부근 | 판정 불요 | k17 검수·cross-k17-fix 소관(미결 사항에 따로 있음). 이 서버에 두 도구 미설치 |

### k04 (유닉스 취약점 점검)

| # | 항목 | 원고 위치·문구 | 판정 | 근거 |
|---|---|---|---|---|
| 21 | `sshd -T`가 prohibit-password를 without-password로 표시 | P:496 "표시하는 판도 있다" | 맞음 | 이 서버 OpenSSH 9.6p1 실측: `PermitRootLogin prohibit-password` → `sshd -T` 출력 `permitrootlogin without-password`. openssh-portable master의 servconf.c는 표 순서가 prohibit-password 먼저로 바뀌어 새 판은 prohibit-password로 찍는다. "판에 따라"가 정확 → F-1(선택: 예시 판 번호 보충) |
| 22 | RHEL 계열 /var/spool/cron 권한 700 | C:1254 | 맞음 | CentOS Stream 9 cronie.spec 226행 `%dir %attr(0700,root,root) %{_localstatedir}/spool/cron` |
| 23 | 644인 sudoers.d 파일을 sudo가 읽는지 | P:808~810 (문제 33) — 동작 언급 없음 | 맞음(원고 무언급 유지 가능) | sudo 1.9.15p5 sudoers(5): 거부 조건은 소유자·그룹 불일치와 world-writable, 기본 모드 0440. 기타 읽기(644)는 거부 사유가 아니라 그대로 읽힌다. 문제 33이 "권한 판정"만 묻는 것은 정확 |
| 24 | chrony 소스 선택이 Stratum만 보지 않음 | P:395 | 맞음 | chrony.conf(5) stratumweight: 기본 0.001초 — "stratum … matters only when the differences between the distances are in milliseconds". 동기화 거리가 가장 짧은 소스를 고름 |
| 25 | glibc가 /etc/passwd의 # 줄을 건너뜀 | C U-05 "건너뛸 수 있지만" | 맞음 | glibc nss/nss_readline.c 70~72행: `if (*p == '\0' || *p == '#') /* Skip empty lines and comments. */ continue;` → F-2b(단정 가능) |
| 26 | chrony가 RHEL 7 기본, RHEL 8에서 ntp 패키지 제거 | C:1489 | 불가 | Red Hat 문서 페이지를 스크립트 렌더라 읽지 못함(기억 근거 유지). RHEL 8에서 ntp 패키지가 빠진 것은 가이드 주석과도 부합 |
| 27 | RHEL의 NIS·talk 제거 시점 | 원고에서 버전 번호 삭제됨 | 판정 불요 | 원고에 해당 수치 없음 |

### k05 (윈도우 취약점 점검)

| # | 항목 | 원고 위치·문구 | 판정 | 근거 |
|---|---|---|---|---|
| 28 | 텔넷 서버가 서버 2016부터 빠짐 | C:580 | 부분 | 서버 2012 R2 문서에 "Telnet server is deprecated. Instead, use Remote Desktop" 확인(learn.microsoft.com …/dn303411(v=ws.11)). 서버 2016 "제거" 목록의 현행 페이지에는 Telnet server 줄이 없고, 2016년 당시 페이지는 보관본을 읽지 못함. 2016에 Telnet-Server 기능이 없다는 것은 기억 근거. 문장 유지 가능 |
| 29 | `removeServerHeader` 도입 버전 | C:749 "최신 IIS에서" | 부분(정확한 값 있음) | MS Learn requestFiltering: "added in IIS 10.0 and does not work in versions of Windows prior to Windows Server, version 1709 or Windows 10, version 1709" → F-3 |
| 30 | ForceKeyProtection 0/1/2의 뜻 | C:1237, C:1482 | 불가(숫자 대응) | 정책의 세 선택지(입력 불필요 / 처음 사용할 때 알림 / 사용할 때마다 암호 입력)는 MS Learn으로 확인. 레지스트리 숫자 0·1·2 대응은 1차 문서를 열지 못함(STIG 기준값 2와 일치한다는 기억 근거). 가이드 W-15 양호 기준 "키를 사용할 때마다 암호 입력"과 표의 2는 부합 |
| 31 | W-15·33·34·58·61·64 항목 번호 | C:580·741·1174·1237·1294·1305 | 맞음 | KISA 2026 가이드 원문: W-15 (상) 사용자 개인키 사용 시 암호 입력 / W-33 (하) HTTP/FTP/SMTP 배너 차단 / W-34 (중) Telnet 서비스 비활성화 / W-58 (중) 사용자별 홈 디렉터리 권한 설정 / W-61 (중) 파일 및 디렉토리 보호 / W-64 (중) 윈도우 방화벽 설정. 번호와 분야(W-15~37 서비스 관리, W-44~64 보안 관리) 모두 일치 |
| 32 | W-63 Kerberos 시계 허용 오차 5분 이하 | P 문제 02, C:950 | 맞음 | 가이드 W-63: "컴퓨터 시계 동기화 최대 허용 오차값이 5분 이하인 경우 양호" |
| 33 | SynAttackProtect가 비스타·2008 이후 쓰이지 않음 | C:1287 심화("알려져 있다") | 불가 | Microsoft 원문을 찾지 못함. 현 완화 표현 유지 |
| 34 | CVE-2021-36934 조치 명령 | C:1149 부근 | 불가 | MSRC 페이지 스크립트 렌더. 원고는 "공급사 공지 확인"으로 완화돼 있음 |
| 35 | `w32tm /query /source` 출력 "Local CMOS Clock" | C:944 | 불가 | MS Learn Windows Time 문서에는 이 출력 문자열 예가 없음(기억 근거, 확신 높음) |
| 36 | 서버 2022 이벤트 로그 보존 방법 선택지 3가지 | C 로그 관리 절 | 불가 | 가이드 주석은 2008~2019만 언급. 실기기 필요 |

### k06 (프로토콜 분석)

| # | 항목 | 원고 위치·문구 | 판정 | 근거 |
|---|---|---|---|---|
| 37 | nmap 기본 SYN 스캔의 윈도우 1024 | C:914 "흔히 1024처럼 작은 고정 값", P:375 (Q28) | 맞음 | nmap tcpip.cc build_tcp_raw: `if (window) … else tcp->th_win = htons(1024);`, scan_engine_raw.cc의 포트 스캔 프로브는 window 인자 0을 넘김 → 항상 1024. (1~4배수로 바뀌는 것은 OS 탐지 프로브) → F-4(선택) |
| 38 | iputils ping 데이터 앞의 시각 16바이트 | C:652 "데이터 앞부분에 송신 시각" | 맞음 | 이 서버 ping(8): "followed by a struct timeval and then … pad bytes". x86-64에서 struct timeval = 16바이트(실측). 원고는 크기를 적지 않아 수정 불요 |
| 39 | 윈도우 `ipconfig /displaydns`에 hosts 항목 표시 | C:1541 "나타날 수 있다" | 불가 | 1차 문서 없음. 판에 따라 다르다는 기억과 현 표현이 부합 |
| 40 | 윈도우 ping이 자기 주소의 Destination host unreachable을 Received로 셈 | C:1336 "표시할 수 있다" | 불가 | 1차 문서 없음(널리 알려진 동작, 기억 근거) |
| 41 | Wireshark 필드 이름 5개 | C 필터 표 | 맞음 | Wireshark 소스 packet-http.c·packet-dns.c·packet-ftp.c·packet-tcp.c에 `http.response.code`, `dns.flags.rcode`, `ftp.request.command`, `tcp.flags.reset`, `tcp.analysis.retransmission` 등록 확인 |
| 42 | SYN 큐의 3/4(마지막 1/4) 조건 | 원고 미기재(Q28 해설은 "정확히 1024에서 멈춘다고 보면 안 된다") | 맞음 | 커널 net/ipv4/tcp_input.c tcp_conn_request: 쿠키가 꺼져 있고 `max_syn_backlog - 큐 길이 < max_syn_backlog >> 2`이며 검증된 상대가 아니면 드롭. ip-sysctl: tcp_max_syn_backlog는 "per-listener limit", somaxconn도 함께 보라고 명시 |
| 43 | libpcap 무차별 모드와 PROMISC 플래그 | C:1534·1671 | 맞음(해결) | k07-review 실측·커널 소스로 확정된 내용이 k06에 반영돼 있음("libpcap이 켠 것은 플래그에 안 보이므로 ip -d link의 promiscuity") |

### k07 (네트워크 공격 분석)

| # | 항목 | 원고 위치·문구 | 판정 | 근거 |
|---|---|---|---|---|
| 44 | nmap 재전송 프로브의 출발지 포트·seq 변경 | C:609 "출발지 포트나 seq가 다를 수 있다" | 맞음 | scan_engine_raw.cc: `sport_encode` = base_port + 시도 번호, `seq32_encode` = ((n<<16)+n) XOR seqmask. `-g`로 출발지 포트를 고정하면 포트는 그대로이고 seq만 바뀐다 — "다를 수 있다"가 정확 → F-5(선택) |
| 45 | 리눅스가 자기 주소를 출발지로 단 외부 패킷을 martian source로 기록 | P:237~245 (문제 15) | 맞음 | net/ipv4/fib_frontend.c fib_validate_source: `inet_lookup_ifaddr_rcu(net, src)`이면 드롭("regarded as a martian source", 사유 IP_LOCAL_SOURCE) — rp_filter가 0이어도 적용(accept_local 기본 0). route.c ip_handle_martian_source가 log_martians일 때 기록. 문제 지문의 `log_martians = 1` 전제와 일치 |
| 46 | 톰캣 `maxPostSize` | P:473 인정 답안 | 맞음 | Tomcat config/http.xml: 커넥터 속성 `maxPostSize` 존재(매개변수로 변환되는 본문 바이트 상한). `maxParameterCount`도 같은 문서에 있음 |
| 47 | 아파치 요청 시간 초과 시 408 | C 9절 | 맞음 | mod_reqtimeout 문서: "… a 408 REQUEST TIME OUT error is sent" |
| 48 | 리눅스 ICMP 오류 속도 제한 | C 6절 | 맞음 | ip-sysctl.rst icmp_ratelimit: 목적지별 응답 최소 간격(ms), Default 1000. 이 서버 값 1000 |
| 49 | nmap "Not shown: N closed tcp ports (reset)" 표기 도입 | C 6절 | 맞음 | nmap CHANGELOG 7.92 [2021-08-07] 절: "The 'All X ports' and 'Not shown:' lines in normal output have been changed slightly to provide more detail" |
| 50 | accept_redirects(OR 조건)·secure_redirects 문구 | C:436~443·494 | 맞음 | ip-sysctl.rst: 포워딩 꺼진 인터페이스는 all·인터페이스 중 하나라도 TRUE면 수용. secure_redirects: "Accept ICMP redirect messages only to gateways listed in the interface's current gateway list" |
| 51 | SYN/ACK 재전송 포기 63초 | C 8절 | 맞음 | ip-sysctl.rst tcp_synack_retries: 기본 5, 마지막 재전송 31초, 최종 타임아웃 63초 |
| 52 | Cisco 포트 보안의 정적 트렁크 허용·동적 포트 거부 | C:256, P:90 | 불가 | cisco.com 설정 가이드 본문을 읽지 못함(기억 근거 유지). C·P 두 곳 표현은 서로 일치 |
| 53 | PHP `max_input_vars` | C:1137, P:471 | 맞음 | PHP 문서 ini.core: max_input_vars 기본 1000, INI_PERDIR |

## 수정 지시 목록

모두 선택 반영이다. 정답·배점이 바뀌는 것은 없다.

- F-1 [보완] silgi/problems/k04-unix-vuln-check-problems.html:496 — 현재 "<code>sshd -T</code>는 이 값을 예전 이름인 without-password로 표시하는 판도 있으므로" → "<code>sshd -T</code>는 OpenSSH 판에 따라 이 값을 예전 이름 without-password로 표시하므로(예: 9.6)" — 근거: OpenSSH 9.6p1 실측, 최신 servconf.c는 prohibit-password를 먼저 둠. 현 문장도 틀리지 않음.
- F-2 [보완] silgi/concepts/k02-unix-ops.html 4절 secure 로그 1행 해설 — "sudo-i:session으로 찍힐 수 있다" → "RHEL 계열은 <code>sudo -i</code>에 별도 PAM 서비스 sudo-i(/etc/pam.d/sudo-i)를 쓰므로 <code>pam_unix(sudo-i:session)</code>으로 찍힌다" — 근거: c9s sudo.spec `--with-pam-login`.
- F-2b [보완] silgi/concepts/k04-unix-vuln-check.html U-05 해설 — "기본 C 라이브러리는 건너뛸 수 있지만" → "glibc는 #으로 시작하는 줄을 주석으로 보고 건너뛰지만" — 근거: glibc nss/nss_readline.c.
- F-3 [부정확→정확한 값] silgi/concepts/k05-windows-vuln-check.html:749 — "<code>Server</code> 헤더는 최신 IIS에서 요청 필터링 설정" → "<code>Server</code> 헤더는 IIS 10.0(윈도우 서버 2019 이상, 서버 2016의 IIS 10.0에서는 동작하지 않음)에서 요청 필터링 설정" — 근거: https://learn.microsoft.com/en-us/iis/configuration/system.webserver/security/requestfiltering/ ("does not work in versions of Windows prior to Windows Server, version 1709").
- F-4 [보완] silgi/concepts/k06-protocol-analysis.html:914 — "흔히 윈도우가 1024처럼 작은 고정 값이고" → "윈도우가 1024로 고정이고" 로 단정해도 된다(nmap tcpip.cc). Q28(P:375) 모범답안은 그대로.
- F-5 [보완] silgi/concepts/k07-network-attack-analysis.html:609 — "출발지 포트나 seq가 다를 수 있다" 뒤에 "(기본은 출발지 포트가 시도 번호만큼 늘고 seq도 바뀐다. 출발지 포트를 고정한 스캔은 seq만 바뀐다)" 추가 가능 — 근거: nmap scan_engine_raw.cc sport_encode·seq32_encode. P Q28의 61221→61222 예와 부합.
- F-6 [보완] silgi/concepts/k01-windows-ops.html:1343 부근(auditpol 출력 steps) — 한 줄 추가: "<code>Account Lockout Success</code>: 이 하위 범주가 남기는 것은 잠긴 계정으로 로그온을 시도했을 때의 4625(실패)뿐이라 Success만으로는 남는 기록이 없다. Failure를 켠다." 같은 출력이 silgi/concepts/k05-windows-vuln-check.html:902에도 있음(해설에 한 구절 추가 가능) — 근거: MS Learn Audit Account Lockout("doesn't have Success events", 4625(F)).
- F-7 [보완] silgi/concepts/k01-windows-ops.html:1267 — "최근 버전은 정책으로 포함할 수 있게 바뀌는 등 버전·업데이트마다 다르므로" → "2022년 10월 누적 업데이트부터 「관리자 계정 잠금 허용」(Allow Administrator account lockout) 정책으로 포함할 수 있고(새로 설치한 장비만 기본 사용, 네트워크 로그온에만 적용되고 콘솔 로그온은 잠기지 않는다) 장비마다 상태가 다르므로" — 근거: KB5020282.

## 다른 장 참고

- F-6의 Account Lockout 출력은 k05 C:900~903에도 있다(같은 기본값 출력).
- 항목 20(chkrootkit·rkhunter 문구)은 PROGRESS 미결 사항 "[확인 필요] chkrootkit ifpromisc 출력"과 함께 k17 묶음에서 판정해야 한다.
- 항목 43(PROMISC): k06·k07은 반영 완료. 필기 s18 개념편 12절은 이 묶음 범위 밖(확인하지 않음).
