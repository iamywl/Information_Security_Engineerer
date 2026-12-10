# s17 로그 관리와 시스템 보안 도구 — P3 엄밀성 검수

상태: 완료
검수 모델: Opus(대체)
담당 파일: book/reports/s17-review.md (원고 3개는 읽기만 했다)
대상: vol2-concepts/s17-logs-audit-tools-concept.html(C), vol2-concepts/s17-logs-audit-tools-problems.html(P), vol1-summary/s17-logs-audit-tools.html(S)
완료 지점: C 1~12절(그림 17-1~17-32 SVG 글자 포함), P 01~36과 빠른 정답표, S 1~10절, GLOSSARY 대조, s14·s28·s30 연결 확인까지 모두 끝났다.
남은 일: 없음. 아래 지적은 section-author가 반영하면 된다.

행 번호는 2026-12-08 커밋 1069b6e 시점 HTML 기준이다.

## 확인 방법

- 직접 계산했고 원고와 모두 맞았다.
  - PRI: <34>=auth.crit, <132>=local0.warning, <13>=user.notice, <38>=auth.info(P13), lpr.warning=52, syslog.info=46, local3.err=19×8+3=155, <86>=10×8+6=authpriv.info, <0>=kern.emerg(P31).
  - 요일: 2026-12-06 일, 12-07 월, 12-08 화. 원고의 last·xferlog 요일과 맞다.
  - awk 필드: Combined 공백 분할에서 $1 IP, $9 상태, $10 바이트. secure "Accepted … for root from IP"에서 $9 계정, $11 IP. "… from IP port N ssh2"에서 IP는 $(NF-3).
  - URL 디코딩: `10%27%20OR%20%271%27%3D%271` → `10' OR '1'='1`. `..%2F` 반복 → `../../../etc/passwd`.
  - logrotate 보관 개수: weekly·rotate 5, daily·rotate 14, 그림 17-19의 rotate 3과 delaycompress 동작.
- 원문을 대조했다.
  - Debian 13(trixie) 릴리스 노트 5.1.9 "The last, lastb and lastlog commands have been replaced"(debian.org). last·lastb는 util-linux에서, lastlog는 login 패키지에서 빠졌다. 대체는 wtmpdb와 lastlog2다. 사유는 Y2038(로그인 시각 칸 크기)이다.
  - acct(5) man 페이지(로컬): `ASU = Used superuser privileges`, `AXSIG = Killed by a signal`.
- 아래는 기억으로 대조했다(원문을 다시 열지 않음). 어긋난 곳은 없었다.
  - utmp 레코드: glibc x86-64 384바이트, ut_type 1·2·6·7·8, utmpdump 필드 순서.
  - syslog: RFC 5424 facility 0~23과 severity 0~7, RFC 5425 TLS 6514, RFC 6012 DTLS UDP 6514. IANA 514/udp syslog, 514/tcp shell.
  - rsyslog: RHEL 기본 rules, legacy 지시어($ModLoad, $UDPServerRun, $InputTCPServerRun, $AllowedSender, $template, `&`, `stop`), logger 기본 user.notice.
  - logrotate: RHEL 기본 logrotate.conf와 wtmp·btmp 블록, size·minsize·maxsize의 의미.
  - Tripwire: twadmin·tripwire·twprint 옵션과 -m 문자, 정책 문법과 미리 정의된 마스크, 속성 글자. Tripwire를 1992년 Purdue의 Gene Kim·Spafford가 만들었다는 사실.
  - rpm -V 9칸(SM5DLUGTP), AIDE의 aide.db.new.gz 처리.
  - xferlog 14필드, Apache CLF·Combined, IIS W3C 형식의 UTC 기본값, COPS(1990)·SATAN(1995).
- 법령: C 65행과 906행은 접속기록 보관 기간을 수치 없이 쓴다. 수치는 s30이 담당하므로 대조하지 않았다. law.go.kr에서 「개인정보의 안전성 확보조치 기준」이 개인정보보호위원회고시 제2026-9호(2026-07-01 시행)로 일부 개정되었다는 것까지만 확인했다. 제8조 본문은 열지 못했다(미확인). s30 검수 때 현행 고시로 대조할 것.

## C(개념편)

### 오류

없음.

### 부정확

1. [심각도: 부정확] C 1036~1051행 그림 17-21 "변조 전 wtmp" — 레코드 순서가 user1 09:12 → root 03:16 → user2 09:30 → 로그아웃 09:40이다. wtmp는 덧붙이기 파일이라 파일 순서가 곧 시간 순서다(같은 장 그림 17-6 제목 "파일 순서 = 시간 순서"). 그러므로 03:16 root 레코드가 09:12 앞에 와야 한다. 지금 그림은 같은 그림의 탐지 단서 "시간이 거꾸로 가는 레코드"를 변조 전 파일이 이미 보여 주는 꼴이다. — 변조 전·후 두 상자 모두 root 03:16(과 그 로그아웃 03:58)을 맨 위에 둔다. 변조 후에는 그 자리를 "[0으로 채운 빈 레코드]"로 둔다. — 근거: wtmp의 append 구조(C 199행 SVG, 그림 17-5·17-6).

2. [심각도: 부정확] C 373행 그림 17-8 플래그 "S: 슈퍼유저 권한으로 실행 … X: SIGTERM으로 종료", P 126행 "X(SIGTERM으로 종료)" — 두 가지가 다르다. S(ASU)는 "슈퍼유저 권한을 실제로 **사용**했다"는 뜻이다. root가 실행했다는 뜻이 아니다. X(AXSIG)는 SIGTERM에 한정되지 않고 **신호로 종료됐다**는 뜻이다. C 381~383행 예시에서 root의 tar에는 S가 없고 wget에는 S가 있는데, 이 차이도 "사용"으로 읽어야 설명된다. — 373행을 "S: 슈퍼유저 권한을 사용함 F: fork 후 exec 없이 종료 D: 코어 덤프 생성 X: 신호(signal)로 종료"로 고친다. P 126행의 "X(SIGTERM으로 종료)"는 "X(신호로 종료)"로 고친다. GNU acct의 lastcomm 설명서가 X를 SIGTERM으로 적는다면 "(설명서에 따라 SIGTERM으로 적기도 한다)"를 덧붙인다(의견 1). — 근거: acct(5) `ASU 0x02 Used superuser privileges`, `AXSIG 0x10 Killed by a signal`.

3. [심각도: 부정확] C 360행 "커널이 … 기록하므로 사용자가 끌 수 없다", 376행 그림 17-8 캡션 "사용자가 지울 수 없는 명령 실행 기록", 1066행 표 "pacct·auditd처럼 사용자가 끌 수 없는 기록" — root는 `accton off`로 끄고 pacct 파일을 지울 수 있다. auditd도 `auditctl -e 0`이나 서비스 정지로 끌 수 있다. 이 장이 다루는 위협이 root를 얻은 침입자이므로(6·8절), "사용자가 끌 수 없다"는 문장은 틀린 기대를 준다. — 360행을 "커널이 기록하므로 **일반 사용자는** 끌 수 없다. root는 `accton off`로 끌 수 있지만, 그 행위 자체가 마지막 레코드로 남고 원격 로그·감시의 대상이 된다"로 고친다. 376행은 "일반 사용자가 지울 수 없는"으로 고친다. 1066행 대응 칸은 "pacct·auditd(일반 사용자가 끌 수 없음. auditd는 `auditctl -e 2`로 재부팅 전까지 규칙 변경을 잠근다) 병행"으로 고친다. P 21번 ②(486행)와 P 5번 관련 개념(126행)도 같이 고친다(P 3번). — 근거: accton(8), auditctl(8) `-e 2`(기억 근거).

4. [심각도: 부정확] C 1495행 "원격 로그와 로컬 로그가 다르면 로컬이 변조된 것이다" — 단정이다. 같은 장 6절(798행, 그림 17-18)이 말하듯 UDP syslog는 손실이 있고, 순환·전송 장애로도 두 사본이 다를 수 있다. — "원격 로그와 로컬 로그가 다르면 로컬 변조를 강하게 의심한다(UDP 손실·전송 장애·순환 시점 차이를 먼저 배제한다). 빠진 구간 자체가 증거가 된다"로 고친다. — 근거: 같은 장 798행, 898행.

5. [심각도: 부정확] C 857~868행 로그 서버 설정과 879행 "서버 8" 해석 — 서버의 `*.* ?RemoteLogs` / `& stop`은 **원격 메시지만** 고르는 조건이 아니다. 서버 자신의 로컬 메시지(imjournal·imuxsock 입력)도 `*.*`에 걸린다. 이 줄이 기본 규칙보다 앞에 있으면 서버 자신의 로그도 /var/log/remote/<자기 호스트명>/로 가고, stop 때문에 messages에는 남지 않는다. 879행 "서버 자신의 messages에 섞이지 않게 한다"의 효과는 이 설정으로 나지 않는다. — 두 방법 가운데 하나로 고친다. (가) 868행 앞 조건을 `if $fromhost-ip != '127.0.0.1' then ?RemoteLogs`(다음 줄 `& stop`)로 바꾸고 879행을 "보낸 쪽이 자신(127.0.0.1)이 아닌 메시지만 원격 파일로 저장하고 멈춘다"로 고친다. (나) 설정은 그대로 두고 879행 끝에 "(단순화: 실제로는 이 규칙이 서버 자신의 메시지에도 걸리므로 fromhost-ip 조건이나 입력별 ruleset으로 원격 메시지만 고른다)"를 덧붙인다. — 근거: rsyslog 속성 `$fromhost-ip`, 입력 ruleset 바인딩(기억 근거).

6. [심각도: 부정확] C 1101행 "시각은 속일 수 있어도 해시는 속일 수 없다", 그림 17-24 제목(1132행) "해시는 못 속인다" — 무조건문이라 엄밀하지 않다. 해시 비교가 믿을 만한 근거는 **2차 역상 저항성**이다. MD5처럼 충돌 공격이 알려진 해시도 있다. 그래서 정책 마스크(1177행 "M·S")에서 무엇을 고르느냐가 중요해진다. — 1101행을 "시각은 touch로 되돌릴 수 있지만, 내용이 바뀐 파일이 같은 해시값을 갖게 만드는 일은 암호학적 해시의 2차 역상 저항성 때문에 사실상 불가능하다"로 고친다. 1177행 끝에 "MD5는 충돌 공격이 알려져 있으므로 SHA-2 계열을 함께 쓴다"를 덧붙인다. 그림 제목은 "시각은 되돌려도 해시는 맞출 수 없다"로 고친다. 아래 .deep 1번으로 보충한다. — 근거: s05(해시) 2차 역상 저항성 정의, REVISION 규칙 2-2.

7. [심각도: 부정확] C 496행 "배포판에 포함되지 않은 커널 모듈이 적재되었다(taint)" — "loading out-of-tree module taints kernel"은 **커널 소스 트리 밖에서 빌드된** 모듈이라는 뜻이다. 배포판이 제공하는 서드파티 드라이버(가상화 게스트 도구, GPU 드라이버 등)도 이 메시지를 낸다. 지금 문장은 이 메시지를 곧 악성 신호로 읽게 만든다. — "커널 소스 트리 밖에서 빌드된(out-of-tree) 모듈이 적재되어 커널이 taint 상태가 되었다. 정상 서드파티 드라이버도 이 메시지를 내므로, 모듈 이름·서명(`module verification failed`)·설치 이력을 확인해 LKM 루트킷 여부를 가린다"로 고친다. S 87행 "낯선 커널 모듈"은 그대로 둬도 된다. — 근거: 커널 taint 플래그 O(out-of-tree)(기억 근거).

8. [심각도: 부정확] C 497행 "스크립트가 매시 실행된다" — CROND 로그 한 줄(04:00:01)에서는 실행 주기를 알 수 없다. — "04:00에 실행되었다. 주기는 crontab(`crontab -l -u root`, /etc/cron.d 등)으로 확인한다"로 고친다. — 근거: 로그 줄 자체의 내용.

9. [심각도: 부정확] C 848행 그림 17-18 TCP "연결·재전송 · 순서 보장", 778행 rsyslog "큐로 손실 방지" — 일반 TCP syslog도 연결이 끊길 때 송신 버퍼에 있던 메시지를 잃을 수 있다. 애플리케이션 수준 확인 응답이 없기 때문이다. 이 때문에 rsyslog는 RELP(Reliable Event Logging Protocol)를 따로 둔다. 그림 17-18 캡션 "신뢰성은 TCP가"는 단순화다. — 그림 17-18 캡션을 "…신뢰성은 TCP가(완전하지는 않다. 연결이 끊기면 버퍼의 메시지를 잃을 수 있어 rsyslog는 RELP를 쓴다), 기밀성·무결성은 TLS가 더한다"로 고친다. 778행은 "디스크 큐와 RELP로 손실을 줄임"으로 고친다. — 근거: rsyslog RELP 설명서(기억 근거).

### 보완

10. [심각도: 보완] C 37행 "왜 로그를 남기나" — REVISION 규칙 2-1에 따른 핵심 개념의 한 문장 정의가 없다. 로그와 감사 추적을 쓰기만 하고 정의하지 않는다. — 37행 상자 앞에 `<p>`로 정의를 둔다. "**로그(log)**는 시스템·응용이 사건을 발생 시각과 함께 남긴 기록이다. **감사 추적(Audit Trail)**은 그 기록들을 사용자·사건 단위로 시간순으로 이어, 일어난 일의 순서를 재구성하고 검토할 수 있게 한 보안 관련 기록이다." 비유와 사례는 그 뒤에 둔다. 같은 방식으로 1098행 9절 앞에 "**파일 무결성 점검**은 신뢰할 수 있는 시점의 파일 속성·해시를 기준값으로 저장하고, 이후 상태를 그 기준과 비교해 변경을 탐지하는 통제다"를, 1245행 10절 앞에 "**취약점 스캐너**는 대상의 서비스·설정·버전을 수집해 알려진 취약점 DB와 대조하는 자동 점검 도구다"를 둔다. — 근거: REVISION 규칙 2-1. 감사 추적 정의는 NIST 용어집(CNSSI 4009)의 "chronological record of system activities to enable the reconstruction and examination of the sequence of events"(기억 근거).

11. [심각도: 보완] C 118행 그림 17-2 캡션, 3절 전체 — 최근 배포판에서 바이너리 로그 체계가 바뀐 사실이 빠졌다. Debian 13(2025)은 Y2038 문제(로그인 시각 칸이 32비트) 때문에 util-linux에서 last·lastb를, login 패키지에서 lastlog를 뺐다. 대체는 wtmpdb(`wtmpdb last`)와 lastlog2이고, lastb 대신 `lslogins --failed`를 쓴다. 시험은 전통 명령을 묻지만, 실무자인 수험생은 "lastlog 명령이 없다"는 상황을 만난다. — 118행 캡션 끝이나 337행 뒤에 "최근 데비안(13 이후)은 Y2038 문제로 wtmp·btmp·lastlog 대신 wtmpdb·lastlog2(SQLite)를 쓰고 last·lastb·lastlog 명령을 뺐다. 시험은 전통 파일과 명령을 기준으로 묻는다"를 한 줄 둔다. 또는 .deep 2번으로 둔다. — 근거: Debian trixie 릴리스 노트 5.1.9.

12. [심각도: 보완] C 1145행 그림 17-24 캡션, 1068행 표 "시각 위조" — `touch`는 mtime·atime만 되돌린다. **ctime(inode 변경 시각)은 사용자 공간에서 임의로 설정할 수 없다**(시스템 시계를 바꾸지 않는 한). 무결성 점검과 포렌식 타임라인(s28)에서 쓰는 핵심 단서인데 빠졌다. — 1145행 캡션 끝에 "touch는 ctime을 되돌리지 못하므로 ctime도 변경 단서가 된다(Tripwire 속성 c)"를 덧붙인다. 1068행 대응 칸에 "ctime 대조"를 추가한다. — 근거: utimensat(2)는 atime·mtime만 설정한다(기억 근거).

13. [심각도: 보완] C 204행 utmpdump의 포렌식 언급, 1029행 8절, 1468행 "여러 로그를 시간순으로 엮기" — s28이 s17을 세 곳에서 참조한다(s28 1159행 utmp·wtmp 수집, 1304행 타임라인 분석, 1404행 wtmp 편집·원격 로그 사본). 그런데 s17에서 s28로 가는 연결은 1491행 하나뿐이다. — 1468행 h3 아래 첫 문장에 "이 절의 상관 분석은 디지털 포렌식의 타임라인 분석(Timeline Analysis, SECTION 28)의 일부다"를 둔다. 1033행 8절 상자 끝에 "흔적 지우기는 안티 포렌식의 한 형태다(SECTION 28)"를 둔다. — 근거: s28-bcp-incident-concept.html 1159·1304·1404행.

14. [심각도: 보완] C 65행 "법령·인증 기준이 요구하는 접속 기록 보관 의무", 906행 "법·정책이 요구하는 보존 기간" — 근거 법령과 담당 장을 밝히지 않았다. — 65행 끝에 "(개인정보처리시스템의 접속기록 보관·점검 의무는 「개인정보의 안전성 확보조치 기준」, SECTION 30)"을 덧붙인다. 수치는 s30 한 곳에만 둔다. 고시가 2026-07-01 시행 개정(제2026-9호)되었으므로 s30 쪽 수치를 현행으로 다시 확인한다(미확인). — 근거: law.go.kr 고시 목록.

15. [심각도: 보완] 용어 — C 1238행 "사후 탐지(detective) 통제", P 516행 "사후 탐지(detective) 통제"가 GLOSSARY 주표기 "탐지 통제(Detective Control)"와 다르다. "사후"를 붙이면 교정 통제(Corrective Control)와 헷갈린다. — 두 곳을 "탐지 통제(Detective Control)"로 고친다. — 근거: GLOSSARY.tsv(s01 행).

16. [심각도: 보완] 용어 — 장 첫 등장 원어 병기가 빠졌다(qa 보고서와 같다). C 477행 그림 17-10 캡션 "무차별 대입 공격의 흔적"을 "무차별 대입 공격(Brute-force Attack)의 흔적"으로, P 808행 "SSH 무차별 대입(brute force) 공격"을 "SSH 무차별 대입 공격(Brute-force Attack)"으로 고친다. P 383행 "HTTPS(HTTP over TLS)"는 HTTP가 장 첫 등장이므로 "HTTPS(HTTP[HyperText Transfer Protocol] over TLS)"로 고친다. 그러면 P 674행의 HTTP 풀이는 지운다. C 1381행 "Apache(Apache HTTP[HyperText Transfer Protocol] Server)"는 같은 말이 겹치므로 "Apache HTTP(HyperText Transfer Protocol) Server"로 고친다. — 근거: REVISION 규칙 1-1·1-6, GLOSSARY.

17. [심각도: 보완] 용어 — C 547행 "심각도(Severity. syslog.conf에서는 priority 또는 level이라 부른다)"는 괄호 안에 마침표가 있어 어색하다. — "심각도(Severity, syslog.conf에서는 priority 또는 level이라 부른다)"로 고친다. — 근거: REVISION 규칙 1-6.

18. [심각도: 보완] .deep 상자 0개(REVISION 규칙 3의 기준 3~8개 미달). 아래 후보 가운데 4~6개를 둔다. 모두 본문이 이미 꺼낸 개념의 "정확한 의미"나 "알려진 한계"라서 시험 흐름이 끊기지 않는다.
   1. **해시 비교가 믿을 만한 이유와 그 한계** — 9절 그림 17-24 뒤에 둔다. 공격자가 바꾼 파일이 기준 해시와 같아지려면 2차 역상을 찾아야 한다. 충돌 저항성이 깨진 MD5라도 "이미 정해진 기준 파일"에 대한 2차 역상 공격은 아직 비현실적이다. 다만 공격자가 설치 전부터 개입할 수 있으면(공급망) 충돌 공격이 의미를 갖는다. 그래서 SHA-2를 쓴다. ctime은 touch로 되돌릴 수 없다는 점(보완 12)도 여기에 둔다.
   2. **utmp·wtmp의 Y2038과 wtmpdb·lastlog2** — 3절 끝에 둔다(보완 11). 레코드의 시각 칸(ut_tv.tv_sec)이 32비트여서 2038-01-19 이후 값을 담지 못한다. 데비안 13이 SQLite 기반 wtmpdb·lastlog2로 옮긴 이유이고, 고정 길이 레코드 설계의 대가가 드러나는 사례다.
   3. **로그 무결성의 정확한 의미: 순방향 보안(forward security)** — 8절 끝에 둔다. "침입 뒤에도 침입 **전** 로그는 변조를 탐지할 수 있어야 한다"는 성질이다. 해시 체인과 주기적으로 갱신하는 키(이전 키는 지움)로 구현한다. journald의 Forward Secure Sealing(`journalctl --setup-keys`, `--verify`), syslog 메시지 서명 RFC 5848이 그 예다. append-only 속성과 원격 사본이 이 성질을 각각 어떻게 근사하는지 대비시킨다.
   4. **syslog 전송의 신뢰성 단계: UDP → TCP → RELP → TLS** — 6절 그림 17-18 뒤에 둔다(부정확 9). TCP는 전송 계층 확인 응답만 주므로 연결 단절 시 손실이 남는다. RELP는 애플리케이션 수준 확인 응답을 준다. TLS(RFC 5425)는 상호 인증서 인증까지 설정해야 출발지 위조를 막는다는 점도 적는다.
   5. **교차 관점 탐지가 커널 루트킷에 약한 이유** — 10절 그림 17-28 뒤에 둔다. 사용자 모드 루트킷은 ps 같은 바이너리만 바꾸므로 /proc과 비교하면 드러난다. LKM 루트킷은 시스템 호출(getdents 등)을 가로채 /proc 목록까지 거짓으로 만든다. 그래서 두 관점이 같은 거짓을 말한다. 외부 매체 부팅·메모리 포렌식(SECTION 28)이 필요한 이유다.
   6. **auditd 규칙의 정확한 의미** — 4절 auditd 상자 뒤에 둔다. `-w 경로 -p wa`는 내부적으로 시스템 호출 감시 규칙(-a always,exit -F path=… -F perm=wa)으로 바뀐다. `-e 2`로 규칙을 잠그면 root도 재부팅 전에는 바꿀 수 없다. pacct가 "명령 이름만" 남기는 것과 달리 execve 감사는 인자(argv)까지 남긴다.

## P(문제편)

정답 유일성은 01~28을 모두 다시 풀어 확인했다. 복수 정답이나 논란 선지는 없었다. 실기 29~36의 모범답안·계산(31번)도 맞다.

### 부정확

1. [심각도: 부정확] P 472행 20번 ① 해설 "확장 속성(Extended Attribute)은 lsattr로 확인한다" — chattr·lsattr가 다루는 것은 **파일 속성(file attributes, inode 플래그)**이다. 확장 속성(xattr)은 이름:값 쌍으로 붙는 별개 기능이다. getfattr·setfattr로 다루고, ACL과 SELinux 레이블이 여기에 저장된다. — "chattr 속성(파일 속성)은 `ls -l`이 아니라 `lsattr`로 확인한다"로 고친다. 같은 오기가 s15 개념편 890행 h3 "확장 속성(Extended Attribute, chattr)과 ACL"에 있다. GLOSSARY에도 "확장 속성 / Extended Attribute / s15" 행이 chattr 뜻으로 올라 있다. s15와 GLOSSARY는 이 보고서에서 고치지 않는다. 메인 세션이 판단하도록 적어 둔다. 권고안: s15 h3을 "파일 속성(chattr)과 ACL"로 바꾸고, GLOSSARY에 "파일 속성 / File Attribute / 이칭 chattr 속성"을 새 행으로 둔다. "확장 속성 / Extended Attribute"는 xattr 뜻으로 원어풀이를 단다. — 근거: chattr(1) "change file attributes on a Linux file system", xattr(7)(기억 근거).

2. [심각도: 부정확] P 126행 5번 관련 개념 "X(SIGTERM으로 종료)" — C 2번과 같다. "X(신호로 종료)"로 고친다. — 근거: acct(5).

3. [심각도: 부정확] P 486행 21번 ② "사용자가 끌 수 없는 pacct나 auditd 기록", P 126행 "pacct는 사용자가 끌 수 없는(커널이 쓰는) 명령 실행 기록" — C 3번과 같다. 21번은 정답(①)에 영향이 없다. ②를 "일반 사용자가 끌 수 없는 pacct나 auditd 기록"으로 고친다. 494행 해설을 "사용자 공간의 기록은 그 사용자가 끌 수 있으므로 커널 수준의 기록으로 보완한다. root는 커널 기록도 끌 수 있으므로 원격 로그·auditd 잠금(-e 2)을 겹친다"로 고친다. 126행도 "일반 사용자가 끌 수 없는"으로 고친다. — 근거: accton(8).

### 보완

4. [심각도: 보완] P 516행 22번 ③ 해설 "사후 탐지(detective) 통제" — C 15번과 같다. "탐지 통제(Detective Control)"로 고친다.

5. [심각도: 보완] P 808행, 383행, 674행 원어 병기 — C 16번과 같다.

## S(요약본)

1. [심각도: 부정확] S 279행 "Combined 9필드($9 상태)" — Combined의 논리 필드 9개 가운데 9번째는 User-Agent다. awk의 $9가 상태 코드인 것은 시각 필드가 공백으로 둘로 갈리고 요청 줄이 셋으로 갈리기 때문이다. 이대로 두면 "9번째 필드 = 상태 코드"로 오해한다. — "Combined 논리 9필드, 공백 분할 시 awk $9 = 상태·$10 = 바이트"로 고친다. — 근거: C 1463행 설명.

2. [심각도: 보완] S 209행 "P 권능", P 616행 "P(권능)" — rpm의 P는 파일 capabilities다. "권능"은 GLOSSARY에 없는 번역어이고, s15는 "capability"로 쓴다(s15 548~550행 .deep). — 두 곳을 "P capability(파일 권한 분할)"로 고친다. 개념편 그림 17-25(1214행 SVG) "P 권능"도 "P capability"로 고친다. 이 용어를 GLOSSARY에 올린다면 "capability / Capability"(s15 첫 등장)로 등록하도록 메인에 권고한다. — 근거: rpm(8) verify 출력 "P caPabilities differ"(기억 근거), GLOSSARY.

3. [심각도: 보완] S 85행 "형식: 시각(연도 없음)" — 그대로 맞다. 다만 C 그림 17-9 캡션의 "시간대도 없다" 주의가 요약본에 없다. — "시각(연도·시간대 없음)"으로 고친다. — 근거: C 437행.

## 의견 (확신 없음, 반영은 집필자 판단)

1. P 126행·C 373행의 X 플래그: GNU acct의 lastcomm(1) 설명서는 X를 "terminated with the signal SIGTERM"으로 적는 것으로 기억한다. 국내 수험서도 이 표현을 따랐을 수 있다. acct(5)와 커널 구현(PF_SIGNALED)은 "신호로 종료"가 정확하다. 본문은 "신호로 종료"로 쓰고 함정 상자에 "설명서에 따라 SIGTERM으로 적기도 한다"를 둘지 판단한다.
2. C 720~741행 그림 17-16 "sshd 로그인 실패 = authpriv.notice" — sshd의 "Failed password" 줄은 info 등급으로 남는다(sshd LogLevel INFO, logit). notice는 pam_unix의 "authentication failure" 줄이다. 결과(R1 제외, R2 기록)는 같으므로 판정에 영향이 없다. 바꾸려면 "authpriv.info"로 고친다(기억 근거).
3. P 899행 36번 채점 "grep " 404 "로 거른 뒤 awk … 인정" — 응답 크기가 404바이트인 줄도 잡히는 오탐 가능성이 있다. 인정은 유지하되 해설에 "응답 크기 칸의 404도 걸릴 수 있어 $9 비교가 정확하다"를 한 줄 둘 만하다.
4. C 604~611행 그림 17-13의 "9 cron" — RFC 5424 표는 9를 "clock daemon"으로 적는다. 리눅스 구현은 9를 cron에 쓰므로 시험 관용대로 둬도 된다. 각주 수준.

---

상태: 완료
담당 파일: book/reports/s17-review.md (원고 C·P·S는 읽기만 했다)
한 일: C 1~12절(그림 32개 SVG 글자 포함), P 36문제(정답 유일성 재풀이, 계산 재검산), S 10절 검수. 지적: 오류 0, 부정확 13(C 9, P 3, S 1. P 2·3은 C 2·3과 같은 사실), 보완 13(C 9, P 2, S 2), 의견 4. .deep 후보 6개 제시.
검사 결과: 정답표 36행과 정답 분포 이상 없음. 복수 정답 없음. PRI·awk 필드·URL 디코딩·요일 계산 모두 일치. 그림 17-21 wtmp 순서, pacct 플래그 의미, "사용자가 끌 수 없다" 과장, 원격 서버 `*.*` 규칙의 범위, "확장 속성" 오용(s15·GLOSSARY까지 걸림)이 주요 지적이다.
확인 필요: (1) 「개인정보의 안전성 확보조치 기준」 2026-9호(2026-07-01 시행) 제8조 본문 미확인. s30 수치(1년/2년, 점검 주기)를 현행으로 재대조할 것. (2) GNU lastcomm(1)의 X 플래그 문구(의견 1). (3) chattr 속성을 "확장 속성"으로 쓰는 s15 890행과 GLOSSARY 행의 처리(P 부정확 1).
다음 사람에게: section-author는 C 부정확 1~9, P 1~3, S 1을 먼저 반영하고 .deep 6개 가운데 4~6개를 넣는다. "확장 속성" 건은 s15와 GLOSSARY에 걸리므로 메인 세션이 결정한 뒤 반영한다. 다른 장 원고는 고치지 않았다.
