# k02 유닉스·리눅스 시스템 관리 실무: 검수(review)

상태: 완료
담당 파일: book/silgi/concepts/k02-unix-ops.html, book/silgi/problems/k02-unix-ops-problems.html (읽기만, 수정 없음)
완료 지점: 개념편 1~16절, 문제편 01~32 전부 판정 끝. 남은 일 없음.

판정 요약: 오류 4, 부정확 3, 보완 8, 의견 4. 문제편 정답이 바뀌는 지적은 없다(해설 보강 3건).

## 1. k02-write.md "확인 필요" 판정

| 항목 | 판정 | 근거 |
|---|---|---|
| passwd -l 메시지 "Locking password for user kim. / passwd: Success" | 맞음(기억 근거) | RHEL의 passwd는 shadow-utils가 아니라 별도 passwd 패키지(0.80, c9s passwd.spec으로 버전 확인). 메시지 형식은 그 패키지의 것과 일치. 단 잠금 뒤 해시 접두는 아래 [부정확 B-1] |
| passwd -S RHEL 표기 PS·LK·NP + 괄호 설명 | 설명은 맞음(기억 근거), 예시 출력은 [부정확 B-1] | shadow-utils passwd(1)은 L·NP·P(man7.org 4.19, 로컬 Ubuntu 24.04 `P 2026-11-28 0 99999 7 -1` 확인) |
| stat "Device: fd00h/64768d" (coreutils 8.32) | 형식 맞음 | 8.32는 16진h/10진d 형식. 다만 그림의 시각·inode 값에 모순이 있다 → [오류 A-3] |
| rpm -qf → httpd-core-2.4.62-1.el9.x86_64 | 맞음(기억 근거) | RHEL 9.1부터 /usr/sbin/httpd는 httpd-core 소속, 9.5의 httpd가 2.4.62-1.el9 |
| ausearch -i PATH "mode=file,000", 출력 순서(PROCTITLE→PATH) | 맞음 | ausearch 해석 형식 `mode=file,NNN`, 날짜 형식은 로캘 의존(ausearch(8)) |
| aureport -au 머리글 `# date time acct host term exe success event` | 맞음(기억 근거) | aureport 인증 보고서 형식과 일치 |
| sudo -i 로그 COMMAND=/bin/bash | 맞음 | sudo -i는 대상 계정의 로그인 셸 경로를 COMMAND로 남긴다. 둘째 줄 PAM 서비스명은 [의견 D-1] |
| RHEL /etc/profile·/etc/bashrc의 umask 002/022 조건문 | 틀림 → [오류 A-2] | CentOS Stream 9 setup-2.13.7 spec changelog 원문 확인 |
| journalctl -o verbose의 sudo 항목 _UID=1001 | 맞음 | 로컬 저널에서 sudo 항목이 호출자 UID로 찍히는 것 확인(_UID=1000, _COMM=sudo) |

## 2. 오류

[심각도: 오류] A-1 개념편 14절 ausearch 옵션 표(1429행) `-ua, -ui | UID(모든 종류) / 로그인 UID(auid) | -ui 1001` — `-ui`는 로그인 UID가 아니라 일반 UID(uid) 검색이다. 로그인 UID(auid)는 `-ul`(--loginuid)이다. — 수정안: 행을 "`-ua`, `-ul` | UID(uid·euid·auid 중 하나라도) / 로그인 UID(auid) | `-ul 1001`"로 바꾼다(`-ui`=uid, `-ue`=euid는 필요하면 괄호로). 이 장의 핵심 주장(행위자는 auid로 찾는다)과 직결되는 옵션이라 반드시 고친다. — 근거: ausearch(8) 원문 "-ui, --uid: Search for an event with the given user ID", "-ul, --loginuid: Search for an event with the given login user ID", "-ua: either user ID, effective user ID, or login user ID (auid)"(man7.org 확인).

[심각도: 오류] A-2 개념편 7절 `grep -n umask /etc/profile /etc/bashrc` 출력과 해설(715~724행) — RHEL 9에는 이 조건문(UID 199 초과·개인 그룹이면 002, 아니면 022)이 없다. RHEL 7·8의 형태다. RHEL 9(setup 2.13.7)의 /etc/profile에는 umask 줄이 없고, /etc/bashrc에는 비로그인 셸용으로 ``[ `umask` -eq 0 ] && umask 022`` 한 줄만 있다. 기본 umask 022는 /etc/login.defs의 `UMASK 022`를 pam_umask가 적용한다. 장 머리말이 "RHEL 9 계열 형식"이라고 했으므로 어긋난다. — 수정안: (가) 출력을 RHEL 9 형태로 교체: `# grep -n umask /etc/bashrc /etc/login.defs` → `/etc/bashrc:NN:    [ \`umask\` -eq 0 ] && umask 022`, `/etc/login.defs:NN:UMASK           022`, 해설을 "RHEL 9는 login.defs의 UMASK를 pam_umask가 적용한다(Ubuntu와 같은 방식). RHEL 8 이하는 /etc/profile·/etc/bashrc에 'UID 200 이상이고 개인 그룹이면 002, 아니면 022' 조건문이 있었다. 점검 조치는 login.defs의 UMASK와 /etc/profile의 umask를 022 이상(예: 027)으로 맞추는 것"으로 바꾼다. 또는 (나) 출력 머리에 "RHEL 8 이하"라고 명시. 해설의 "UID가 일정 값 이상"은 "UID 199 초과"로 적는다. 바로 아래 "Ubuntu 계열은 login.defs + pam_umask가 기본" 줄은 RHEL 9도 같으므로 함께 고친다. — 근거: gitlab CentOS Stream rpms/setup c9s setup.spec(Version 2.13.7) changelog "Do not set umask from profile", "Set default umask for non-login shell only if it is set to 0 (#2062601)"; src.fedoraproject.org setup bashrc 원문 69~70행. 다른 장: k04 개념편 865~866행에도 `/etc/profile:61: umask 002`, `/etc/bashrc:12: umask 002` 출력이 있다(취약 예시 서버라면 문제없으나 "기본값"으로 설명했는지 k04 검수에서 확인 필요). 필기 s15 10절의 "umask 022 이상, /etc/profile" 기준값과는 충돌 없음.

[심각도: 오류] A-3 개념편 5절 그림 2-7 stat 출력(489~495행)과 캡션(508행) — Access 03:18:52가 Birth 03:20:31보다 앞선다. 03:20:31에 생성된 inode의 atime이 그보다 이를 수 없다. useradd·passwd는 /etc/shadow를 새 파일로 쓰고 rename하므로(그래서 Birth=Modify가 된 것 자체는 옳다) 03:20의 sysbak 생성 뒤에는 03:18의 열람 atime이 남지 않고, inode 번호도 바뀐다. 그런데 14절 감사 PATH 레코드(1375행, 03:18:52)의 inode=3407934가 03:20 이후 찍은 stat의 Inode 3407934와 같다. 캡션의 "03:18 누군가 shadow를 읽었고(atime)"는 이 출력으로는 성립하지 않는다. — 수정안: ① 그림의 Access를 03:20:31 이후 값으로 바꾸고 ② 캡션을 "03:20 내용이 바뀌었다(mtime·ctime). Birth가 같은 시각인 것은 useradd가 새 파일을 써서 바꿔치기(rename)했기 때문이다. 그 전의 atime은 새 inode로 바뀌며 사라지므로 03:18의 열람은 감사 로그(14절)로만 확인된다"로 고치고 ③ 14절 PATH 레코드의 inode를 다른 값(예: 3407921)으로 바꾼다. atime 단서를 가르치려면 재작성되지 않는 다른 파일(예: /home/kim/.ssh/authorized_keys나 /etc/sudoers)로 예를 든다. — 근거: shadow-utils commonio(임시 파일 작성 후 rename), statx btime 정의.

[심각도: 오류] A-4 개념편 11절 atq 출력(1131~1132행), 15절 타임라인 표 9행(1494행) — 분석 시점은 12월 7일 10시대(다른 출력이 모두 10:10~10:14)인데 atq에 "Mon Dec 7 04:30:00 2026" 작업이 남아 있다. 이미 실행 시각이 지난 at 작업은 실행되고 큐에서 사라지므로 atq에 나오지 않는다(나온다면 atd가 죽어 있는 경우뿐). — 수정안: 예약 시각을 분석 시점 뒤로(예: `Tue Dec  8 04:30:00 2026`) 바꾸고 15절 표의 "04:30 at 작업"을 "8일 04:30 at 작업"으로 맞춘다. 그림 2-21의 "03:58 로그아웃 — last · atq"는 그대로 둘 수 있다. — 근거: at(1)/atd(8) 동작.

## 3. 부정확

[심각도: 부정확] B-1 개념편 2절 passwd -l 예시(228~242행), 그림 2-3(201행) — 한 블록 안에 RHEL passwd 메시지("Locking password for user kim. / passwd: Success")와 shadow-utils 형식의 결과가 섞여 있다. (1) RHEL의 `passwd -l`은 해시 앞에 `!!` 두 개를 붙인다(libuser). `!` 하나는 `usermod -L`과 Debian·Ubuntu의 `passwd -l`이다. (2) 같은 서버의 `passwd -S kim`은 RHEL이면 `kim LK 2026-11-01 1 90 7 30 (Password locked.)`이고, `kim L 2026-11-01 1 90 7 30`은 shadow-utils 형식이다. — 수정안: shadow 줄을 `kim:!!$6$Qx3v...`로, -S 출력을 `kim LK 2026-11-01 1 90 7 30 (Password locked.)`로 바꾸고, 해설에 "RHEL의 passwd -l은 !!, usermod -L과 Debian 계열은 ! 하나. 둘 다 '!로 시작'이므로 판정은 같다"를 한 줄 넣는다. 같은 절 trap의 "!!(RHEL에서 패스워드를 한 번도 설정하지 않은 새 계정)"에는 "또는 passwd -l로 잠근 계정(!! 뒤에 해시가 이어진다)"을 덧붙인다. 문제 02 해설에도 "RHEL의 passwd -l은 !!로 표시된다" 한 줄. 문제 02의 정답은 그대로 유효. — 근거: (기억 근거) RHEL passwd/libuser 동작. RHEL passwd(1)은 "prefixing the encrypted string with an !"라고만 적어(linux.die.net 확인) 원문으로 `!!`를 확정하지 못했다. RHEL 9 실기에서 한 번 확인 권장(미확인).

[심각도: 부정확] B-2 개념편 12절 /var/log/secure 예시(1186~1198행) — (1) `grep sshd … | sed -n '1,3p;$p'`의 마지막 줄(`$p`)이 03:17:40 kim 로그인인데, 같은 파일에 08:40:12 admin 로그인(sshd)이 있으므로 마지막 sshd 줄은 08:40 이후여야 한다. (2) `grep 'Accepted' … | awk`의 출력이 08:40:12 줄 다음에 03:17:40 줄로 시간 역순이다. 로그 파일은 시간순이다. — 수정안: (1) 첫 명령을 `grep 'sshd.*203.0.113.45' /var/log/secure | sed -n '1,3p;$p'`로 바꾸거나 `$p` 대신 해당 줄을 직접 뽑는다. (2) 출력 두 줄의 순서를 03:17:40 → 08:40:12로 바꾼다.

[심각도: 부정확] B-3 개념편 8절 "/proc과 lsof" 해설, 문제 30 해설 — "status의 Name은 실행 파일 이름에서 온다. 둘이 다르면 위장", "Name과 exe 링크는 실행 파일에서 오므로"라고 했지만 Name(comm)도 프로세스가 prctl(PR_SET_NAME)이나 /proc/self/comm 쓰기로 바꿀 수 있다. 프로세스가 바꿀 수 없는 것은 exe 링크다. — 수정안: "Name(comm)은 exec 때 실행 파일 이름으로 정해지지만 프로세스가 바꿀 수 있다(prctl). 가장 믿을 근거는 커널이 관리하는 /proc/PID/exe 링크다. cmdline·Name·exe가 서로 다르면 위장을 의심한다"로 고친다. 문제 30 해설도 같은 취지로. 정답에는 영향 없음. — 근거: proc(5) /proc/pid/comm, prctl(2) PR_SET_NAME.

## 4. 보완

[심각도: 보완] C-1 개념편 1절 답안 예(87행), 2절 표(180행), 문제 28 모범답안 1항(389행) — UID 0 중복 계정에 `userdel sysbak`·`usermod -u 1005 sysbak`를 쓰라고 하지만, 리눅스 shadow-utils는 두 명령 모두 "그 UID로 도는 프로세스가 있는가"를 검사해 UID 0 계정에서는 `user sysbak is currently used by process 1`로 거부한다. — 수정안: 답안(KISA 가이드의 조치 문구)은 그대로 두고, 2절 trap에 "UID 0 계정은 PID 1이 같은 UID라서 userdel·usermod -u가 '사용 중'으로 거부한다. 이때는 `userdel -f`를 쓰거나 `vipw`로 UID를 고친 뒤 삭제한다" 한 줄을 넣는다. 문제 28 인정 답안에 `userdel -f`, `vipw` 편집을 추가. — 근거: shadow 4.13 원문 확인. lib user_busy.c(리눅스에서 /proc의 ruid·euid·suid 비교), userdel.c 1193행(`!fflg`이면 E_USER_BUSY), usermod.c 2176~2181행(uflg·lflg·dflg일 때 user_busy 검사).

[심각도: 보완] C-2 개념편 6절 첫 문단 정의(567행) — "스티키 비트는 디렉터리에 붙어 소유자만 자기 파일을 지울 수 있게 한다"는 주체가 빠졌다. — 수정안: "…그 안의 파일을 파일 소유자·디렉터리 소유자·root만 지우거나 이름을 바꿀 수 있게 한다"(문제 25 모범답안과 같은 표현으로 맞춘다).

[심각도: 보완] C-3 개념편 14절 규칙 파일 예 `/etc/audit/rules.d/50-k02.rules` 안의 `-e 2` — augenrules는 rules.d의 파일을 이름순으로 합친다. 50-* 파일 끝에 `-e 2`를 두면 그 뒤 순서의 파일(예: 70-*, 99-*) 규칙은 적재되지 않는다. — 수정안: `-e 2`를 별도 파일 `99-finalize.rules`에 두는 것으로 예를 바꾸거나 "모든 규칙 파일 중 맨 마지막에 읽히는 파일의 마지막 줄"이라고 적는다. `-e 2` 뒤에는 재부팅해야 규칙을 바꿀 수 있다는 점은 이미 있음. 문제 32 (4) 모범답안도 "마지막에 읽히는 규칙 파일의 끝"으로 맞춘다. — 근거: augenrules(8), audit.rules(7).

[심각도: 보완] C-4 개념편 5절 trap(559행) "4자리 중 하나라도 크면 초과" — 예로 든 값이 모두 세 자리다. — 수정안: "세 자리(소유자·그룹·기타) 중 하나라도 크면 초과".

[심각도: 보완] C-5 빠진 것: 파일 속성 chattr·lsattr — 실기에서 "root인데 파일이 지워지지 않는다(immutable, `chattr +i`)", "로그 파일 덧붙이기 전용(`+a`)"이 단답으로 나오고, 침입자가 백도어·cron 파일을 +i로 보호하는 것은 이 장의 사건 흐름(15절 제거 단계)과 직접 닿는다. 실기편 전체에 chattr·lsattr가 한 번도 없다(grep 0건. 필기 s15·s17에는 있음). — 수정안: 5절 trap이나 15절 "제거" 항목에 "지워지지 않으면 `lsattr`로 i 속성을 확인하고 `chattr -i`로 푼 뒤 지운다. `ls -l`에는 속성이 보이지 않는다" 한두 줄과 필기 s15 링크. 분량 상한을 넘은 상태이므로 문단 추가가 아니라 한 줄로.

[심각도: 보완] C-6 빠진 것: 셸 명령 이력 — 4절에서 "셸이면 그 뒤 명령은 감사 로그나 셸 히스토리로 추적"이라고만 하고 15절 trap에 `unset HISTFILE`가 한 번 나온다. 실기 침해 분석 문항에서 `~/.bash_history`, `HISTTIMEFORMAT`(시각 기록), `history -c`는 자주 쓰는 근거다. — 수정안: 15절 표나 trap에 "`.bash_history`는 기본으로 시각이 없고(HISTTIMEFORMAT 설정 시 기록) 세션 종료 때 쓰이며 사용자가 지울 수 있어 보조 증거" 한 줄.

[심각도: 보완] C-7 개념편 12절 faillock 출력(1237행 이하) — lastb에서 root 실패가 188건인데 `faillock --user root`에는 한 건만 보인다. 해설의 "fail_interval 안의 실패만"은 표시 기준이 아니라 잠금 계산 기준이다(오래된 기록은 Valid 열이 I로 표시될 뿐 목록에는 남는다). — 수정안: 출력 아래에 "(이하 생략)"을 넣고 해설을 "Valid 열 V는 fail_interval 안이라 잠금 계산에 들어가는 기록, I는 기간이 지난 기록"으로 고친다. — 근거: faillock(8)·pam_faillock(8)(기억 근거).

[심각도: 보완] C-8 문제 03 해설 — "만료 후 14일 동안은 로그인할 때 새 패스워드를 강제하고, 그 뒤인 2027-01-14부터는 불가"는 개념편 3절의 계산 규칙(만료일 + ⑦)과 일치하고 정답 유일. 다만 경계일(만료일 당일, +14일 당일)의 포함 여부는 구현(오늘 > 변경일+최대)에 따라 하루 차이가 날 수 있어 채점 기준의 "하루 틀리면 각 1점"을 "하루 차이(경계일 해석)는 정답 인정"으로 완화할 것을 권한다.

## 5. 의견(확신이 낮거나 선택 사항)

- D-1 개념편 4절 secure 로그 2행 `pam_unix(sudo:session)` — RHEL 9에서 `sudo -i`는 PAM 서비스 이름이 `sudo-i`(/etc/pam.d/sudo-i)라 `pam_unix(sudo-i:session)`으로 찍힌다(기억 근거). 해설이 "sudo -i(또는 sudo bash)"라고 했으므로 `sudo bash`로 읽으면 현재 출력이 맞다. 15절 그림·표가 "sudo -i"로 단정하고 있으니 로그를 `sudo-i:session`으로 바꾸거나 해설을 "sudo bash 또는 sudo -i(이때 PAM 줄은 sudo-i:session)"로 맞추면 깔끔하다.
- D-2 개념편 8절·문제 11의 `sh -c bash -i >& /dev/tcp/…` 프로세스 트리 — sh가 bash인 RHEL에서는 리다이렉션을 sh가 처리한 뒤 단일 명령을 exec하므로 실제로는 `sh -c` 프로세스가 `bash -i` 하나로 바뀌어 4410/4411 두 단계로 보이지 않을 수 있다. 수험서의 관용 예시이므로 그대로 두어도 된다.
- D-3 개념편 10절 ss 출력의 telnet.socket 행 `0.0.0.0:23` — systemd `ListenStream=23`은 IPv6 이중 스택 소켓이라 `*:23`으로 나오는 것이 보통이다. 바꾸면 httpd 행(`*:80`)과 형식이 맞는다.
- D-4 문제 29 로그 3행째 `session opened for user dev(uid=1002) by dev(uid=0)` — RHEL 9의 pam 1.5.1은 `by (uid=0)`으로 찍는다(로그인 이름이 붙는 것은 Linux-PAM 1.5.3 이후, Ubuntu 24.04 형식). 정답에 영향 없음.

## 6. 계산·명령 재검증(이상 없음)

- 날수: 20758 = 2026-11-01, +90 = 2027-01-30, +30 = 2027-03-01(개념편 3절·그림 2-4). 문제 03: +60 = 2026-12-31, +14 = 2027-01-14. 문제 28: 20794 = 2026-12-07.
- umask: 027 → 640/750, 026 → 640/751, 0033 → 644/744(그림 2-11), 문제 06 0036 → 640/741, 문제 07 077 ↔ u=rwx,g=,o=, 문제 23 033 → 644(디렉터리 744, 뺄셈과 같음), "022 이상" 판정 규칙(그룹·기타 자리 w 비트).
- 감사 시각: 1796581132 = 2026-12-07 03:18:52 KST, 1796612405 = 12:00:05 KST. PROCTITLE 16진 636174002F6574632F736861646F77 = "cat\0/etc/shadow". syscall 257 = openat, 59 = execve(x86_64), arch c000003e.
- 요일: 2026-12-04 금, 12-05 토, 12-06 일, 12-07 월(last·list-boots·systemctl·atq 출력과 일치). ps aux의 TIME 394:05는 03:25 시작·97.3%·10:10 조회와 맞는다.
- find -perm 세 형식 표(그림 2-9), -perm +mode 폐지, GNU chmod의 디렉터리 SetGID 보존(00755로 제거), 시그널 번호(x86), kill 기본 SIGTERM, systemctl disable --now·mask 출력 형식(systemd 252), cron 일·요일 OR, cron.allow 우선, cronie의 "둘 다 없으면 root만", journalctl -p 범위, awk `$(NF-3)`·`$9,$11` 필드 위치: 모두 맞다.
- 문제편 정답 유일성: 01~32 모두 유일하거나 인정 답안으로 처리됨. 문제 28은 "네 가지"에 대해 채점 기준이 대체 항목을 인정하므로 문제없음.

## 7. 필기 s15(KISA 2026판 반영본)와의 대조

충돌 없음. 대조한 값: /etc/sudoers root·640 이하(기본 440), cron 관련 파일 root·640 이하, crontab 명령 750 이하, su 4750 + pam_wheel use_uid, umask 022 이상(자리별 비트 판정), 패스워드 최소 1일·최대 90일, /etc/passwd 644 이하·/etc/shadow 400 이하·/etc/hosts 644 이하. k02는 항목 번호(U-nn)를 쓰지 않았다. A-2(umask 설정 위치)는 기준값이 아니라 RHEL 9 기본 파일 내용의 문제다.

## 8. 출제 범위(실기 SECTION 01 중 UNIX/Linux 시스템 관리, OUTLINE "다룰 것")

계정·권한·특수 권한·umask 계산, 프로세스·서비스·cron, last·lastb·journalctl·ausearch 모두 다뤘다. 빠진 것은 C-5(chattr·lsattr), C-6(셸 이력)뿐이다. syslog 설정·logrotate는 실기편 어느 장에도 없으나(grep 0건) OUTLINE상 k02의 "다룰 것"이 아니므로 배치는 메인 판단 사항으로 남긴다.

---

상태: 완료
담당 파일: book/reports/k02-review.md (원고 2개는 읽기만)
한 일: 개념편 16절·문제편 32문제 전수 판정. 오류 4건(ausearch -ui/-ul, RHEL 9 umask 조건문, stat 그림 시각·inode 모순, atq 지난 작업), 부정확 3건, 보완 8건, 의견 4건. 집필자 확인 필요 9항목 판정(7 맞음, 1 틀림, 1 부분 수정). 날짜·umask·감사 시각 전부 재계산.
검사 결과: 문제편 정답 변경 0건, 해설 보강 3건(02, 30, 32)과 인정 답안 추가 1건(28), 채점 기준 완화 권고 1건(03). 필기 s15 기준값과 충돌 0건.
확인 필요: RHEL 9에서 passwd -l 뒤 shadow 접두가 `!!`인지(B-1), sudo -i의 PAM 서비스명 sudo-i(D-1), pam 1.5.1의 "by (uid=0)" 형식(D-4), faillock Valid 열(C-7)은 원문을 열지 못해 기억 근거. RHEL 9 장비에서 한 번 확인하면 확정된다.
다음 사람에게: A-1~A-4와 B-1~B-3은 반드시 반영. A-3을 고칠 때 그림 2-7(SVG 텍스트)과 14절 PATH 레코드 inode를 함께 바꿀 것. A-2를 고치면 16절 "한눈에 정리"의 umask 줄은 그대로 두어도 된다. k04 개념편 865~866행의 /etc/profile·/etc/bashrc umask 002 출력은 k04 검수에서 "취약 예시"인지 "기본값 설명"인지 확인할 것. 개념편이 분량 상한(120KB)을 넘은 상태이므로 보완 C-5·C-6은 한 줄씩만 넣는다.
