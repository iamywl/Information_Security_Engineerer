상태: 완료
담당 파일: book/silgi/concepts/k14-db-sec.html(이하 C), book/silgi/problems/k14-db-sec-problems.html(이하 P)
한 일: write 보고서의 확인 필요 6건을 원문으로 판정(확정 4, 수정 필요 2). KISA 2026 상세가이드 PDF를 받아 DBMS 분야 D-01~D-26 전 항목의 대상·판단 기준·MySQL 조치 절을 추출해 C 6절과 대조. C 1~10절 본문·그림 22개의 글자·P 30문제를 읽고 SQL 문법·출력 형식·계산을 재검산. 필기 s24 11~16절과 용어·분류 대조. 지적: 오류 1, 부정확 7, 보완 9, 의견 5, 다른 장 1.
검사 결과: 계산 전부 일치(24,600−18,400=6,200 / 31,500−24,800=6,700 / 57~1289번 = 1,233개 / UTC→KST 날짜 넘김 2건 / 5만×3 = 15만 / 저장 값 *81F5…9E1B = SHA1(SHA1("root")) 직접 계산 일치). SQL 문법 오류 0(서버에서 실행해 보지는 못했다. 로컬에 MySQL 없음. 문법은 매뉴얼 대조·기억 근거). P 30문제 정답 유일성 문제 없음, 정답이 바뀌는 지적 없음.
확인 필요: (1) E-1의 오류 메시지 호스트 표기와 B-5의 CREATE_OPTIONS 따옴표는 실제 8.0 서버에서 한 번 실행해 확정하면 좋다. (2) caching_sha2_password 저장 형식과 일반 로그의 접속 실패 줄은 공식 매뉴얼에 형식이 적혀 있지 않아 기억 근거로 "맞음" 판정.
다음 사람에게: E-1, B-1~B-3을 먼저 고친다. k05 7절의 "가이드 밖" 서술은 2026판 D-16과 어긋난다(맨 아래 "다른 장" 참조, 메인 세션 판단 필요). 6절 표를 가이드 4분야로 다시 짜면 그림 K14-22와 10절 정리의 분야 이름도 같이 맞춘다.

---

## 0. 확인한 원문

| 원문 | 방법 | 확인한 것 |
|---|---|---|
| KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 | https://www.kisa.or.kr/2060204/form?postSeq=22 (등록 2025-12-24) 첨부 PDF 8.4MB 내려받아 pdftotext. 쪽 머리 "2026 …상세가이드 / 08. DBMS" | D-01~D-26 항목명·중요도·대상·판단 기준, MySQL 조치 절 |
| MySQL 8.4 Reference Manual, Native Pluggable Authentication | WebFetch | mysql_native_password 사용 중단·비활성·제거 버전 |
| MySQL 8.0 Manual: caching-sha2-pluggable-authentication, innodb-data-encryption(8.0·8.4), query-log, revoke, grant, validate-password-options-variables, problems-connecting | WebFetch | 아래 판정 표 |

## 1. write 보고서 "확인 필요" 6건 판정

| # | 항목 | 판정 | 근거 |
|---|---|---|---|
| 1 | "KISA … 상세가이드(2026판)"의 실재와 DBMS 항목 구성 | **판 이름은 맞음. 6절 표의 분야 구성은 원문과 다름(B-1)** | 2026판 DBMS는 4분야 26항목: 1. 계정 관리 D-01~09, 2. 접근 관리 D-10~16, 3. 옵션 관리 D-17~24, 4. 패치 관리 D-25~26. 원고의 "패스워드", "파일 관리", "로그·패치" 분야는 원문에 없다 |
| 2 | mysql_native_password: 8.0 사용 중단, 8.4 기본 비활성, 9.0 제거 | **맞음** | 8.4 매뉴얼: "deprecated as of MySQL 8.0.34, disabled by default in MySQL 8.4, and removed as of MySQL 9.0.0". 켜는 법은 mysql_native_password=ON |
| 3 | caching_sha2_password 저장 값 "$A$005$ + 솔트 20 + 해시 43 = 70자", 005 = 5,000회 | **맞음(기억 근거)** | 7+20+43 = 70. 매뉴얼에는 형식이 없고 caching_sha2_password_digest_rounds(기본 5000)만 있다. 형식은 서버 소스 기준 기억 |
| 4 | CREATE_OPTIONS 표기 ENCRYPTION='Y' | **매뉴얼과 다름(B-5)** | 8.0·8.4 매뉴얼의 예시 출력은 둘 다 `ENCRYPTION="Y"`(큰따옴표). 입력 문장만 작은따옴표다. 실제 서버 출력은 미확인 |
| 5 | 일반 로그의 접속 실패 줄 `Connect  Access denied for user …` | **맞음(기억 근거)** | 매뉴얼 query-log 절은 접속 줄의 `using TCP/IP` 등 연결 유형만 적고 실패 줄 형식은 적지 않았다. 8.0 실제 로그는 Connect 줄 다음에 같은 연결 번호로 `Connect	Access denied for user 'x'@'h' (using password: YES)`가 남는 것으로 기억 |
| 6 | MySQL REVOKE는 재위임된 권한을 연쇄 회수하지 않는다, CASCADE·RESTRICT 없음 | **맞음** | 8.0 매뉴얼 GRANT 절 "MySQL and Standard SQL Versions of GRANT": "In standard SQL, when you revoke a privilege, all privileges that were granted based on that privilege are also revoked. In MySQL, privileges can be dropped with DROP USER or REVOKE statements." REVOKE 문법에 CASCADE·RESTRICT 없음 |

참고로 기록된 것: bind_address 기본 `*`, local_infile 기본 OFF, secure_file_priv 비동적, log_timestamps 기본 UTC, ALL PRIVILEGES에 GRANT OPTION·PROXY 미포함, USAGE = 권한 없음, mysqlbinlog --start-datetime의 지역 시각 해석, validate_password MEDIUM·STRONG 검사 범위 — 모두 맞음.

## 2. 오류

1. (E-1) [심각도: 오류] C 99행 출력 `ERROR 1142 (42000): SELECT command denied to user 'kim'@'10.0.2.%' for table 'emp'`, 104행 "메시지에 찍힌 'kim'@'10.0.2.%'는 로그인할 때 맞춰진 계정 행이다(3절의 CURRENT_USER)" — 1142·1044·1045 메시지의 @ 뒤는 계정 행의 host 패턴이 아니라 서버가 본 클라이언트의 실제 호스트 이름·IP다. 'kim'@'10.0.2.%' 계정으로 10.0.2.15에서 들어오면 메시지는 'kim'@'10.0.2.15'로 찍힌다. 지금 서술대로면 수험자가 오류 메시지에서 계정 행을 읽어 내려 한다. — 수정안: 99행 출력을 `… denied to user 'kim'@'10.0.2.15' for table 'emp'`로, 104행을 "메시지의 'kim'@'10.0.2.15'는 인증된 사용자 이름과 접속 출발지다. 어느 계정 행으로 들어왔는지는 메시지가 아니라 SELECT CURRENT_USER();로 확인한다(3절)"로. — 근거: 서버가 이 메시지를 만들 때 넣는 값은 보안 문맥의 사용자 이름과 host_or_ip(클라이언트 호스트)다(기억 근거, 서버 소스). 매뉴얼 problems-connecting 절도 Access denied 메시지의 호스트를 "the client host from which you are trying to connect"로 설명한다. 서버 실측은 하지 못했다.

## 3. 부정확

2. (B-1) [심각도: 부정확] C 14행 "기준: … 상세가이드(2026판)의 DBMS 항목", 683~698행 6절 지도 표(분야: 계정 관리 / 패스워드 / 접근 관리 / 파일 관리 / 로그·패치) — 기준이라고 밝힌 문서의 분야 구성과 다르다. 2026판은 계정 관리(D-01~09)·접근 관리(D-10~16)·옵션 관리(D-17~24)·패치 관리(D-25~26)의 4분야 26항목이고, 패스워드 항목(D-03·05·08·09)은 계정 관리에, 설정 파일 권한(D-14)은 접근 관리에, GRANT OPTION 제한(D-21)은 옵션 관리에, 감사 기록(D-26)은 패치 관리에 있다. — 수정안: 표의 분야 열을 4분야로 바꾸고 항목 코드를 붙인다(예: 계정 관리 — D-01 기본 계정 비밀번호 변경, D-02 불필요 계정 제거·잠금, D-03 사용 기간·복잡도, D-04 관리자 권한 최소화, D-06 사용자별 계정, D-07 root 권한 구동 제한, D-08 안전한 암호화 알고리즘 / 접근 관리 — D-10 원격 접속 제한, D-11 시스템 테이블 접근 제한, D-14 주요 파일 접근 권한 / 옵션 관리 — D-21 GRANT OPTION 제한 / 패치 관리 — D-25 보안 패치, D-26 감사 기록). secure_file_priv·local_infile·TLS처럼 가이드에 없는 것은 "가이드 밖 실무 점검" 줄로 따로 둔다. 14행 "항목 번호는 판마다 다시 매겨지므로 번호 대신"은 "2026판은 D-01~D-26, 4분야"를 한 번 밝힌 뒤로 옮긴다. — 근거: 가이드 594~595쪽 항목표.

3. (B-2) [심각도: 부정확] C 697행 "설정 644 이하(비밀 포함 시 600)", 943행 "서버 설정 파일은 비밀값이 없으면 644로 충분하다", 그림 K14-15 "mysqld.cnf 644 root" — 2026판 D-14의 MySQL 조치는 "설정 파일(my.cnf, my.ini)의 접근 권한을 600 또는 640으로 설정"이다. 판단 기준은 "일반 사용자의 수정 권한 제거"라 644도 취약은 아니지만, 답안에 쓸 조치 값은 가이드의 600·640이다. — 수정안: 697행 "설정 파일: 일반 사용자 쓰기 불가(가이드 조치 값 600 또는 640)", 943행 "판단 기준은 일반 사용자의 수정 권한이 없는 것이므로 644는 취약이 아니다. 가이드의 조치 값은 600 또는 640이므로 답안의 조치에는 chmod 640(또는 600)을 쓴다", 그림 K14-15의 644를 640으로 바꾸거나 캡션에 가이드 값을 덧붙인다. — 근거: 가이드 D-14 MySQL [Unix OS] Step 1.

4. (B-3) [심각도: 부정확] C 103행 "1045는 계정 행은 찾았지만 인증에 실패한 것이다", 112행 "1045는 계정 행은 있지만 인증이 실패할 때다", P 73행(03번 해설) 같은 문장 — 호스트는 어떤 행과 맞지만 그 사용자 이름의 행이 없는 경우에도 1130이 아니라 1045가 난다. 1130은 "그 호스트와 맞는 행이 user 테이블에 하나도 없을 때"뿐이다. 지금 문장대로면 "없는 사용자 이름 → 1130"으로 오해한다. — 수정안: "1045는 호스트 단계는 통과했지만 그 사용자 이름에 맞는 계정 행이 없거나 패스워드(인증)가 틀린 경우다." 세 곳 모두. — 근거: 8.0 매뉴얼 problems-connecting: 1130류 메시지는 "there is no row in the user table with a Host value that matches the client host"일 때. 사용자 불일치는 Access denied(기억 근거).

5. (B-4) [심각도: 부정확] C 922행 `LOAD_FILE('/etc/mysql/debian.cnf')`, 1070·1076행 로그 10행 해설 "결과는 일반 로그에 남지 않으므로 FILE 권한 보유 여부(4절)로 성공 가능성을 판단한다", 그림 K14-17 "원인 … FILE 권한" — 같은 장 937행 출력에서 debian.cnf는 `-rw------- root root`다. mysqld는 mysql 사용자로 돌므로 이 파일을 읽지 못하고 LOAD_FILE은 NULL을 돌려준다. 성공 조건이 FILE 권한 하나인 것처럼 읽히는 점도 틀리다. — 수정안: 1076행을 "성공 여부는 세 조건으로 판단한다: 계정의 FILE 권한(4절), secure_file_priv 범위(6절), mysqld 실행 사용자(mysql)의 파일 읽기 권한. 이 서버의 debian.cnf는 600 root이므로 mysql 사용자는 읽지 못해 NULL이 돌아갔을 것이다. 그래도 시도 자체가 침해 지표다"로. 922행 예시는 mysqld가 읽을 수 있는 파일(예: /etc/passwd)로 바꾸거나 같은 단서를 붙인다. — 근거: 매뉴얼 LOAD_FILE 설명(파일이 서버에서 읽을 수 있어야 하고 FILE 권한·secure_file_priv 적용, 기억 근거), 원고 937행.

6. (B-5) [심각도: 부정확] C 1161~1162행 출력 `ENCRYPTION='Y'` — 8.0·8.4 매뉴얼의 같은 질의 예시 출력은 `ENCRYPTION="Y"`다. — 수정안: 출력의 두 줄을 `ENCRYPTION="Y"`로 바꾸거나, 그대로 두고 "버전에 따라 따옴표 모양이 다르게 보일 수 있으므로 LIKE '%ENCRYPTION%'으로 찾는다"를 5~12행 해설에 덧붙인다. 판정·답안에는 영향 없다. — 근거: MySQL 8.0·8.4 Manual "InnoDB Data-at-Rest Encryption"의 Identifying Encrypted Tablespaces 예시. 실제 서버 출력은 미확인.

7. (B-6) [심각도: 부정확] C 443~449행 `SHOW GRANTS FOR 'app'@'%'` 출력(2행)과 486~492행 mysql.global_grants 출력(app에 SYSTEM_VARIABLES_ADMIN) — 같은 계정인데 앞 출력에 동적 권한 줄이 없다. 동적 권한이 있으면 SHOW GRANTS에 `GRANT SYSTEM_VARIABLES_ADMIN ON *.* TO `app`@`%``가 한 줄 더 나온다. 529행 "8.0의 동적 권한은 … SHOW GRANTS나 global_grants로 본다"와도 어긋난다. 또 486행 제외 목록에 `mysql.infoschema`와 234행 계정 목록에 있는 `debian-sys-maint`가 빠져 있어 실제로는 "1 row"가 나오지 않는다. — 수정안: 443행 출력에 동적 권한 줄을 추가해 3행으로 하고, 486행을 `WHERE USER NOT IN ('root', 'mysql.session', 'mysql.sys', 'mysql.infoschema', 'debian-sys-maint')`로. — 근거: 8.0 기본 계정의 동적 권한(SYSTEM_USER 등) 보유(기억 근거).

8. (B-7) [심각도: 부정확] C 145행 "금지된 질의를 허용된 질의의 조합으로 바꿔 주는 보조 조건(여기서는 hire_year <> 2019)을 트래커라 부른다", P 176행(10번 발문 ㉡) "둘째 질의의 hire_year <> 2020처럼 … 보조 조건" — 개인 트래커는 C = C₁ ∧ C₂일 때 T = C₁ ∧ ¬C₂, 곧 둘째 질의의 조건식 전체(dept = '개발' AND hire_year <> 2019)다. ¬C₂ 조각만을 트래커라 하면 필기 s24 11절 심화의 식 q(C) = q(C₁) − q(C₁ AND NOT C₂)와 맞지 않는다. — 수정안: 145행 "…바꿔 주는 조건식(여기서는 둘째 질의의 dept = '개발' AND hire_year <> 2019)을 트래커라 부른다." P 176행 "둘째 질의의 조건처럼 금지된 질의를 허용된 질의의 조합으로 바꿔 주는 조건식을". 정답(트래커)은 그대로다. — 근거: Denning·Denning·Schwartz(1979)의 개인 트래커 정의, s24 개념편 11절 심화.

## 4. 보완

9. (C-1) [심각도: 보완] C 6절 — 2026판에서 MySQL이 대상인 D-07 "root 권한으로 서비스 구동 제한"이 없다(922행 해설에 "mysqld를 실행하는 운영체제 사용자(mysql)"라는 언급만 있다). — 수정안: "설정·데이터·클라이언트 파일의 권한" 소절 앞이나 뒤에 점검 한 덩어리 추가: `ps -ef | grep mysqld`로 실행 사용자 확인, 설정 파일 [mysqld]의 `user = mysql` 확인. 양호: root가 아닌 전용 계정으로 구동. 취약: root로 구동(DB를 거친 파일 쓰기·명령 실행이 root 권한이 된다). — 근거: 가이드 D-07 판단 기준과 MySQL Step 1~3.

10. (C-2) [심각도: 보완] C 310행 플러그인 표 "이전 대상" — 가이드 D-08의 판단 기준과 잇지 않았다. — 수정안: 판정 관점 칸에 "가이드 D-08: SHA-256 이상이면 양호, 미만이면 취약. mysql_native_password는 SHA-1 기반이므로 취약으로 판정, caching_sha2_password로 변경"을 넣고, 점검 질의 `SELECT user, host, plugin FROM mysql.user;`가 그 항목의 점검 명령임을 밝힌다. P 26번 해설 "지적하면 좋다"도 "가이드 기준으로는 취약"으로 올린다(채점 기준은 그대로 둬도 된다). — 근거: 가이드 D-08 "양호: 해시 알고리즘 SHA-256 이상의 암호화 알고리즘을 사용하고 있는 경우".

11. (C-3) [심각도: 보완] C 688·689행 표의 "사용 기간·재사용 제한", "로그인 실패 잠금" — 2026판에서 D-05(재사용 제약)와 D-09(로그인 실패 잠금)의 대상은 Oracle DB·Altibase·Tibero이고 MySQL은 대상 목록에 없다. MySQL 8.0에 기능이 있으므로 점검하는 것은 옳지만 가이드 항목인 것처럼 읽힌다. — 수정안: 두 줄에 "가이드의 대상 DBMS에는 MySQL이 없으나 8.0은 같은 기능이 있어 같은 관점으로 점검한다"를 붙인다. — 근거: 가이드 D-05·D-09 대상.

12. (C-4) [심각도: 보완] C 760~770행 validate_password 출력(7행) — 973·978행에서 서버를 8.0.36으로 적었는데, 그 버전에는 `validate_password.changed_characters_percentage`(기본 0)가 있어 8행이 나온다. — 수정안: 맨 위에 `| validate_password.changed_characters_percentage | 0 |` 줄을 넣고 "8 rows in set"으로. — 근거: 8.0 매뉴얼 Password Validation Options and Variables(변수 8개). 도입 판(8.0.34)은 기억 근거.

13. (C-5) [심각도: 보완] C 9절 대응 표(1346~1357행)와 1358행 — 가이드 DBMS 분야에는 MySQL 밖 항목이 있고 실기에서 이름으로 묻기 쉽다. — 수정안: 표 아래 한 문단 또는 표 행으로 추가: SQL Server — D-16 Windows 인증 모드 사용(양호: Windows 인증 모드 + sa 비활성화, sa 활성 시 강력한 암호 정책), D-23 xp_cmdshell 사용 제한, D-24 Registry Procedure 권한 제한. Oracle — D-12 리스너 비밀번호, D-17 Audit Table 접근 제한, D-18 DBA 계정 Role의 PUBLIC 설정 금지, D-19 OS_ROLES·REMOTE_OS_AUTHENTICATION·REMOTE_OS_ROLES = FALSE, D-22 RESOURCE_LIMIT = TRUE. 1358행 "K05 7절에서 다룬다"는 "가이드에서는 DBMS 분야 D-16이다. 화면·명령은 K05 7절"로. — 근거: 가이드 항목표, D-16 판단 기준.

14. (C-6) [심각도: 보완] C 5절 "REVOKE와 재위임된 권한" 5행 해설 — 판정은 맞다. 답안에 쓸 근거 한 줄이 있으면 좋다. — 수정안: "가이드 D-21(인가되지 않은 GRANT OPTION 사용 제한)의 MySQL 점검은 `SELECT user, grant_priv FROM mysql.user;`이고 조치는 REVOKE다"를 덧붙인다. — 근거: 가이드 D-21 MySQL Step 1~2.

15. (C-7) [심각도: 보완] C 4절 "위험 권한을 가진 계정을 한 번에 찾기" — 가이드 D-04의 점검 질의는 `SELECT GRANTEE FROM INFORMATION_SCHEMA.USER_PRIVILEGES WHERE PRIVILEGE_TYPE = 'SUPER';`이고 조치 예시는 SUPER 회수 뒤 BINLOG_ADMIN·SYSTEM_VARIABLES_ADMIN 같은 동적 권한으로 좁히는 것이다. 원고는 USER_PRIVILEGES를 답안 상자에서 이름만 든다. — 수정안: 이 질의를 한 번 보이고 "USER_PRIVILEGES는 정적·동적 전역 권한을 함께 보여 준다"를 붙인다. — 근거: 가이드 D-04 MySQL Step 1~2.

16. (C-8) [심각도: 보완] C 163·169·214·1394행, P 197·327·333행 "겹침 제한", "질의 겹침 제한" — 필기 s24 11절 표와 한눈 정리는 "질의 중첩 제한", "중첩 제한"이다. 같은 통제의 이름이 필기·실기에서 다르다. — 수정안: s24에 맞춰 "질의 중첩 제한"으로 통일하고 풀어 쓴 설명(겹치는 레코드 수)은 그대로 둔다. P 19번 채점에서 "겹침 제한"은 인정 답안으로 남긴다. — 근거: s24 개념편 11절 추론 통제 표.

17. (C-9) [심각도: 보완] P 44행(02번 발문) "lee가 DB 서버 콘솔에서 자기 계정으로 접속한 뒤" — 익명 행에 가려지면 인증도 익명 행의 패스워드로 한다. lee가 자기 패스워드를 넣었다면 1045가 나고 이 출력은 나오지 않는다(C 그림 K14-5, P 20번 모범답안이 그렇게 설명한다). — 수정안: "lee가 DB 서버 콘솔에서 패스워드 없이 `mysql -u lee`로 접속했더니 로그인이 되었다. 이어서 다음 질의를 실행했다." — 근거: 같은 책 P 20번, C 그림 K14-5 하단 문구.

## 5. 의견

- 가이드 D-03의 MySQL 주석은 default_password_lifetime 기본값을 "5.7.11 이후 및 8.0: 360"으로 적었으나 사실은 반대다(5.7.4~5.7.10만 360, 5.7.11부터 0). 원고의 "0 = 만료 없음"이 맞으므로 고치지 않는다. 가이드 문구를 옮겨 적지 않도록만 주의한다(기억 근거).
- 가이드의 MySQL 조치 예시는 ALTER USER·DROP USER 뒤에도 FLUSH PRIVILEGES를 붙이고, 호스트 제한을 `UPDATE user SET host = …`로 든다. 원고의 "계정 관리 문장 뒤에는 FLUSH가 필요 없다", RENAME USER 조치가 매뉴얼 기준으로 옳다. 다만 채점 답안이 가이드 꼴일 수 있으므로 P 02·24·26·27의 인정 답안에 "FLUSH PRIVILEGES를 덧붙여도 감점 없음", "UPDATE mysql.user SET host … + FLUSH PRIVILEGES도 인정"을 넣는 것을 권한다.
- P 28번 (2) "집성" — 정상 권한의 대량 조회를 집성으로 부르는 것은 이 책 안에서는 일관된다. 인정 답안에 "권한 오남용(내부자)에 의한 대량 유출"을 명시해 두면 채점 논란이 없다.
- C 1066~1067행 Connect 줄, 1161행 CREATE_OPTIONS, 99행 1142 메시지는 모두 "실제 출력 한 번"으로 확정되는 것들이다. qa 단계에서 MySQL 8.0 컨테이너를 쓸 수 있으면 세 줄만 실행해 본다.
- 분량(148KB)은 판정하지 않았다. 6절 표를 4분야로 다시 짜고 C-1·C-5를 넣어도 2KB 안쪽이다.

## 6. 필기 s24 반영본과의 충돌

- 추론·집성 정의, 결과 크기 제한(k ≤ |결과| ≤ N − k), 교란·셀 은닉, 폴리인스턴스화·겉보기 키, DB 3대 통제, 접근제어 세 배치(게이트웨이·스니핑·에이전트)와 약점: 충돌 없음.
- DB 암호화 분류: C 8절의 "DBMS 암호화 기능 호출"은 s24 14절 "자주 틀리는 점" 뒤 문단의 이름과 같다. API·플러그인·TDE·파일 4분류와 충돌 없음.
- REVOKE CASCADE: s24 12절은 표준 SQL 기준, C 5절은 MySQL 기준으로 구분해 썼고 매뉴얼로 확인됨. 충돌 없음.
- 어긋나는 곳은 용어 1건(C-8 "겹침 제한" ↔ "중첩 제한")과 트래커의 범위(B-7)뿐이다. s24 쪽은 고칠 것이 없다.

## 7. 다른 장(고치지 않음, 메인 세션 판단)

- [심각도: 오류] book/silgi/concepts/k05-windows-vuln-check.html 25행·1280행 "7. 가이드 밖 점검: SQL Server 인증 모드", 77행 그림 K05-2 "가이드 밖(SQL Server가 있을 때): 인증 모드, sa 계정" 및 7절 첫 문단의 "2026판에는 없다" 취지 — 2026판에 있다. Windows 서버 분야(W-01~64)에 없을 뿐, DBMS 분야 D-16 "Windows 인증 모드 사용"(중요도 하, 대상 MSSQL, 양호: Windows 인증 모드를 사용하고 sa 계정이 비활성화되어 있는 경우 / sa 활성화 시 강력한 암호 정책 설정)이다. — 수정안: "가이드 밖"을 "가이드의 DBMS 분야(D-16) 항목"으로 바꾸고 K14 9절로 링크. — 근거: 가이드 594쪽 항목표, D-16 본문. book/reports/k05-review.md 34행의 "가이드 전문에서 'Windows 인증', '인증 모드', '혼합 모드' 검색 0건(DBMS 장 포함)"은 사실과 다르다(pdftotext 추출본에서 D-16 본문에 세 낱말 모두 나온다). 같은 추출본에서 xp_cmdshell(D-23)도 확인된다.

## 8. 문제편 판정 요약

- 01~18 단답: 정답 유일. 03 해설 문구(B-3), 10 발문(B-7), 02 발문(C-9)만 손본다. 정답은 바뀌지 않는다.
- 19~25 서술: 모범답안과 C 일치. 21번의 1141 메시지·partial_revokes 처리 맞음. 25번 비동적 변수 서술 맞음.
- 26~30 실무: 26 행 번호·판정 맞음(C-2 반영 시 해설 한 줄). 27 SHOW GRANTS 권한 나열 순서 실제 형식과 같음. 28 시각·건수 재계산 일치. 29 동적·비동적 변수 구분 맞음. 30 prepare를 써도 키 문자열이 일반 로그에 남는다는 해설 맞음.
- 법·판 개정으로 정답이 바뀔 위험: 14행 기준 판(2026) 표기 외에는 없음. mysql_native_password 관련 서술은 8.4·9.0까지 반영되어 있다.
