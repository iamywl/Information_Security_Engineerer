# s17 검수 반영(fix)

상태: 완료
완료 지점: C·P·S 전부 반영, 검사·렌더 끝
남은 일: 없음

입력: book/reports/s17-review.md(Opus 대체 검수), book/reports/s17-qa.md
대상: vol2-concepts/s17-logs-audit-tools-concept.html(C), vol2-concepts/s17-logs-audit-tools-problems.html(P), vol1-summary/s17-logs-audit-tools.html(S)

## 지적별 반영 결과

| 지적 | 반영 | 내용 |
|---|---|---|
| C 부정확 1 그림 17-21 wtmp 순서 | 반영 | 변조 전: root 03:16 → (로그아웃) pts/2 03:58 → user1 09:12 → user2 09:30 → 로그아웃 09:40. 변조 후: 앞 두 자리를 "[0으로 채운 빈 레코드]"로. 제목에 "(파일 순서 = 시간 순서)", viewBox 300→336. 탐지 단서 2번째 줄을 "0으로 채운 레코드가, 시각을 고친 경우에는 시간이 거꾸로 가는 레코드가"로 고침. 캡션에 덧붙이기 순서 설명 추가. 렌더해서 겹침 없음 확인 |
| C 부정확 2 pacct 플래그 S·X | 반영 | 그림 17-8: "S: 슈퍼유저 권한을 사용함 … X: 신호(signal)로 종료". 예시 해설에 "S는 root 실행이 아니라 권한 사용, 그래서 root의 tar에는 S가 없다" 추가. 함정 상자에 X = 신호 종료(acct(5) AXSIG), "교재에 따라 SIGTERM으로 적기도 한다"(의견 1 반영) |
| C 부정확 3 "사용자가 끌 수 없다" | 반영 | 362행 motive "일반 사용자는 끌 수 없다. root는 accton off로 끄거나 pacct를 지울 수 있지만 기록 공백으로 드러나고…", 그림 17-8 캡션 "(root는 끌 수 있다)", 8절 표 "일반 사용자가 끌 수 없는 pacct·auditd 기록 병행, auditd는 auditctl -e 2로 재부팅 전까지 잠금" |
| C 부정확 4 원격≠로컬 단정 | 반영 | 11절 교차 검증: "로컬 변조를 강하게 의심한다. UDP 손실·전송 장애·순환 시점 차이를 먼저 배제한다" |
| C 부정확 5 원격 서버 `*.*` + `& stop` | 반영(방법 가) | 서버 7행을 `if $fromhost-ip != '127.0.0.1' then ?RemoteLogs`로. 해석표를 서버 6(템플릿)·7(원격분만 저장)·8(& stop, 기본 규칙보다 앞에 둠, `*.*`로 쓰면 서버 자신의 로그까지 빠진다)로 다시 씀 |
| C 부정확 6 해시 단정 | 반영 | 9절 motive를 제2 역상 저항성(Second Preimage Resistance) 근거 문장으로. 그림 17-24 제목 "시각은 되돌려도 해시는 맞출 수 없다". 정책 속성 설명에 "MD5는 충돌 공격이 알려져 있으므로 SHA-2 계열 해시를 함께 고른다". .deep 추가 |
| C 부정확 7 out-of-tree taint | 반영 | 소스 트리 밖 빌드 모듈, 정상 서드파티 드라이버도 냄, 모듈 이름·`module verification failed`·설치 이력 확인, 이 예에서 의심 근거는 침입 직후 낯선 모듈 |
| C 부정확 8 cron "매시" | 반영 | "04:00에 실행되었다. 주기는 crontab -l -u root, /etc/cron.d 등에서 확인" |
| C 부정확 9 TCP 신뢰성 | 반영 | 그림 17-18 캡션에 "완전하지는 않다(연결이 끊기면 송신 버퍼의 메시지를 잃을 수 있어 rsyslog는 RELP를 따로 둔다)". 5절 표 rsyslog "디스크 큐와 RELP로 손실을 줄임". .deep 추가 |
| C 보완 10 한 문장 정의 | 반영 | 1절 앞 로그(Log)·감사 추적(Audit Trail) 정의(motive 안의 중복 병기 제거), 9절 앞 파일 무결성 점검(File Integrity Checking) 정의, 10절 앞 취약점 스캐너 정의(원어는 앞 절 함정 상자에 이미 있어 생략) |
| C 보완 11 Debian 13 wtmpdb·lastlog2 | 반영(.deep) | 3절 끝 .deep "고정 길이 레코드의 대가: Y2038과 wtmpdb·lastlog2". ut_tv 32비트, 데비안 13이 util-linux에서 last·lastb, login에서 lastlog를 뺌, wtmpdb last·lastlog2·lslogins --failed, 시험은 전통 파일 기준 |
| C 보완 12 ctime | 반영 | 그림 17-24 캡션 끝, 8절 표 "ctime 대조", 해시 .deep에 utimensat이 ctime을 설정하지 못한다는 설명 |
| C 보완 13 s28 연결 | 반영 | 8절 motive 끝 "안티 포렌식(Anti-Forensics)의 한 형태(SECTION 28)", 11절 h3 아래 "디지털 포렌식(Digital Forensics)의 타임라인 분석(Timeline Analysis, SECTION 28)의 일부" |
| C 보완 14 접속기록 근거 | 반영 | 1절 표: "개인정보처리시스템의 접속기록(Access Record) 보관·점검 의무는 「개인정보의 안전성 확보조치 기준」이 정하며, 기간은 SECTION 30에서 다룬다". 수치·조문 번호는 쓰지 않음(제8조 미확인) |
| C 보완 15 탐지 통제 | 반영 | C 9절 함정, P 22번 ③ 모두 "탐지 통제(Detective Control)" |
| C 보완 16 병기 | 반영 | C 그림 17-10 캡션 무차별 대입 공격(Brute-force Attack). C 그림 17-29 캡션은 GLOSSARY 주표기대로 "Apache(Apache HTTP Server)"로 두고 HTTP(HyperText Transfer Protocol)는 11절 첫 문단 "HTTP 요청 한 줄"에서 병기(검수안 "Apache HTTP(…) Server"는 check_terms가 Apache 누락으로 잡아 이렇게 바꿈) |
| C 보완 17 괄호 안 마침표 | 반영 | "심각도(Severity, syslog.conf에서는 …)" |
| C 보완 18 .deep | 반영(6개) | 3절 Y2038·wtmpdb, 4절 auditd 규칙의 정확한 의미(-w → -a always,exit 변환, execve argv, -e 2), 6절 전송 신뢰성 UDP→TCP→RELP→TLS(상호 인증), 8절 순방향 보안(해시 체인·키 갱신, journald Forward Secure Sealing), 9절 해시 비교의 근거와 한계(제2 역상 vs 충돌, 공급망, ctime), 10절 교차 관점 탐지가 LKM 루트킷에 약한 이유 |
| P 부정확 1 / 메인 결정 chattr | 반영 | 20번 ① 해설 "chattr 속성, 곧 파일 속성(File Attribute)은 ls -l이 아니라 lsattr로 확인". 관련 개념에 확장 속성(Extended Attribute, xattr, getfattr·setfattr)과 다르다는 설명 추가. 정답 ③ 유지 |
| P 부정확 2 X(SIGTERM) | 반영 | 5번 관련 개념: S(권한 실제 사용, root 실행과 다름), X(신호로 종료, 교재에 따라 SIGTERM). acct(5) ASU·AFORK·ACORE·AXSIG |
| P 부정확 3 끌 수 없음 | 반영 | 21번 ② 선지 "일반 사용자가 끌 수 없는", ② 해설에 root·auditctl -e 2 추가, 5번 관련 개념 수정. 21번 ① 해설에 제2 역상 저항성·ctime 추가. 정답 ① 유지 |
| P 보완 4 | 반영 | 22번 ③ "탐지 통제(Detective Control)" |
| P 보완 5 병기 | 반영 | 33번 "SSH 무차별 대입 공격(Brute-force Attack)", 16번 ④ "HTTP(HyperText Transfer Protocol)를 TLS 위에서 쓰는 HTTPS(HTTP over TLS)"(검수안의 대괄호형은 check_terms가 HTTPS 누락으로 잡아 문장으로 풂), 28번 해설의 HTTP 풀이 삭제 |
| S 1 Combined 9필드 | 반영 | "Combined 논리 9필드, 공백 분할 시 awk $9 = 상태 · $10 = 바이트" |
| S 2 P 권능 | 반영 | S "P capability(파일 권한 분할)", P 25번 "P(파일 capability, root 권한을 나눈 단위)", C 그림 17-25 "P capability"(겹침 피하려 "설정 파일" 라벨을 y=114로 내림, 렌더 확인), C 그림 17-25 뒤 문단에 P 칸 설명 한 문장(SECTION 15 참조) |
| S 3 시간대 | 반영 | "시각(연도·시간대 없음)" |
| 의견 1 lastcomm X 문구 | 반영(완화형) | "교재에 따라 SIGTERM으로 적기도 한다"로만 씀. lastcomm(1) 원문은 로컬에 없어 확인 못 함 |
| 의견 2 sshd 실패 = authpriv.info | 반영 | 그림 17-16 라벨을 authpriv.info로. 판정(R1 제외, R2 기록)은 같음. 렌더 확인 |
| 의견 3 grep " 404 " 오탐 | 반영 | 36번 채점 포인트에 "$9 비교가 더 정확" 한 문장 |
| 의견 4 "9 cron" | 미반영 | 리눅스 구현·시험 관용대로 둠 |
| qa 누락 3건 | 반영 | 위 C 16·P 5와 같음 |
| qa .deep 0개 | 반영 | C에 6개 |

검수 밖에서 고친 것: 8절 motive "흔적 지우기 단계를 반드시 넣는다" → "넣는 경우가 많다"(단정 완화). 요약본 원격 로그 카드에 fromhost-ip 원격분 분리 한 줄, 로그 보호 카드에 "pacct·auditd는 일반 사용자가 못 끈다, root는 끌 수 있어 auditctl -e 2", 바이너리 로그 표 pacct 행에 플래그 S·F·D·X.

## 검사 결과

- 태그 짝·SVG XML 파싱·id 중복: 세 파일 모두 위반 없음. C SVG 32개, S 6개, P 1개.
- 문제편 36문제, 정답 ①②③④ 각 7. 정답 번호 변경 없음, 빠른 정답표 손대지 않음(바뀐 정답 없음).
- check_terms.py(누락), --parens, --splits: 세 파일 모두 0.
- .deep: C 6개.
- 렌더(rsvg-convert, scratchpad): 그림 17-8, 17-16, 17-21, 17-24, 17-25. 글자 넘침·겹침 없음.

## 확인 필요

- 「개인정보의 안전성 확보조치 기준」(개인정보보호위원회고시 제2026-9호, 2026-07-01 시행) 제8조 접속기록 보관 기간·점검 주기 — 이 장에는 수치·조문을 쓰지 않았다. s30에서 현행 고시로 대조할 것 (C 1절 표 "규정 준수" 행).
- GNU acct lastcomm(1) 설명서의 X 플래그 문구가 "SIGTERM"인지 — C 3절 함정, P 5번 관련 개념에서 "교재에 따라"로만 썼다.
- 기억 근거로 쓴 것(검수자도 기억 근거): auditd `-w`의 내부 변환(`-a always,exit -F path= -F perm=`), `-e 2` 동작, RELP의 애플리케이션 수준 확인 응답, journald Forward Secure Sealing의 `--setup-keys`·`--verify`, rsyslog `$fromhost-ip`가 로컬 메시지에서 127.0.0.1인 점, sshd "Failed password" 줄의 info 등급.

## GLOSSARY 추가 후보

| 한글 | 원어 | 약어 | 이칭 | 원어풀이 | 첫등장장 |
|---|---|---|---|---|---|
| 파일 속성 | File Attribute | | chattr 속성 | inode 플래그(a, i 등). 확장 속성(xattr)과 다르다 | s15(메인 결정 사항) |
| 파일 무결성 점검 | File Integrity Checking | FIM | 무결성 점검 | | s17 |
| 순방향 보안(로그) | Forward Security | | | 침입 전에 쓰인 기록은 침입 후에도 변조 탐지 가능. 전방향 안전성(PFS)과 이름이 비슷하나 로그·서명 문맥 | s17 |
| RELP | Reliable Event Logging Protocol | RELP | | | s17 |
| 2038년 문제 | Year 2038 Problem | Y2038 | | 32비트 부호 있는 초 카운터의 넘침 | s17 |
| capability(리눅스) | Capability | | | root 권한을 나눈 단위. s15 첫 등장 | s15 |

## 다음 사람에게

- "확장 속성 / Extended Attribute" GLOSSARY 행과 s15 890행 h3은 메인 결정에 따라 따로 처리해야 한다(이 작업에서 손대지 않음).
- s30 수치 대조 때 위 고시 제8조를 함께 본다.
