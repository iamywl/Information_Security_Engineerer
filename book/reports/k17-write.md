상태: 완료
담당 파일: book/silgi/concepts/k17-check-tools.html, book/silgi/problems/k17-check-tools-problems.html
한 일: 개념(실습)편 11절(147KB, 그림 K17-1~21, .deep 5, .motive·.trap·.tip 절마다) / 문제편 30문제(단답형 18·서술형 7·실무형 5, 난이도 하 6·중 15·상 9, 빈출 10, 모든 문제에 모범답안·채점 기준·해설). 원어 병기는 check_terms 누락 0이 될 때까지 개념편 46건·문제편 38건 추가.
검사 결과: 두 파일 모두 태그 짝 오류 0, id 중복 0, SVG 21개 XML 파싱 통과, 21개 전부 rsvg-convert로 렌더해 겹침 확인(그림 3·8·11·15·21 겹침·넘침 수정), check_terms 누락 0·옛 표기 0(보류 4: TLS 동형이의 2, 인증기관 동형이의 2 — 도구 보류 규칙), --parens 0, --splits 0. 문제 문장(q-body)에 원어 괄호 없음. 내부 링크 확인(K03 8절, K07 6절, K10, K12 3·7·8절, 필기 s17 9절·s28).
확인 필요: 아래 표
다음 사람에게: 아래 "필기 정정 후보" 3건은 s17 담당이 판단. 실기 장 사이 링크는 K03(rpm -Va·교차 비교 손 점검)과 역할을 나눴다 — K17은 도구 설정·결과 해석만, 손 점검 명령은 K03을 링크.

## 완료 지점
- 개념편 1~11절 전부, 문제편 01~30과 빠른 정답표 전부. 남은 일 없음.

## 사실 확인 근거
Ubuntu noble 패키지(tripwire 2.4.3.7, aide 0.18.6, chkrootkit 0.58b, rkhunter 1.4.6, nikto 2.1.5)를 apt-get download로 받아 압축만 풀고(실행하지 않음) man 페이지·README·기본 설정·스크립트 소스·메시지(i18n) 문자열·바이너리 문자열을 직접 대조했다. 이 근거로 확정한 것:
- Tripwire: 모드(-m i/c/u/p/t), twadmin 모드(F/f/P/p/G 등), 미리 정의 마스크 값(ReadOnly +pinugtsdbmCM-rlacSH 등), 속성 글자, 정지점·rulename·severity·recurse 문법, 기본 경로(/etc/tripwire, /var/lib/tripwire/<host>.twd, report/<host>-<date>.twr), 보고서 머리말·섹션 이름(Report Summary, Rule Summary, Object Summary, Object Detail, Error Report, Expected/Observed, "*** End of report ***"), 투표 상자 문구, 데비안 cron(--check --quiet --email-report), severity 이름(Low 33, Medium 66, High 100).
- AIDE 0.18: 명령(--init/-i, --check/-C, --update/-u, --compare/-E, --config-check/-D), 종료 코드(1/2/4 합, 14~23 오류), 기본 그룹 R·L·>, 규칙 문법(정규식 ^ 암묵, !, =), growing·I·compressed 속성, 요약 문자열 형식 YlZbpugamcinHAXSEC, 보고서 문구("AIDE found differences between database and filesystem!!", Summary 줄, "Detailed information about changes", Start/End timestamp), base64 기본·report_base16.
- chkrootkit 0.58: 옵션(-q -x -d -e -s -p -r -n -l -h -V), 메시지(INFECTED / not infected / not tested / not found / INFECTED but disabled / WARNING), printf "%-60s" 정렬, bindshell 포트 목록(1524·31337 포함), -r이면 sniffer·bindshell not tested, ifpromisc 출력 문구, chkproc "You have % 5d process hidden for ps command", "Searching for for …"(원문 그대로), chkdirs가 링크 수 1 이하 디렉터리를 빼는 코드.
- rkhunter 1.4.6: 명령·옵션(--check/-c, --propupd, --update, --versioncheck, --list, --config-check, --cronjob, --sk, --rwo, --bindir), 결과 라벨(OK, Warning, Found, Not found, None found, Skipped, Not set …), 화면·요약·로그 문구, 데비안 기본 DISABLE_TESTS, ALLOW_SSH_ROOT_USER 기본 no, backdoorports.dat의 1524·31337 설명 문구.
- Nikto: 옵션(-h -p -ssl -nossl -o -Format -Tuning -evasion -id -no404 -Display), Tuning 0~9·a·b·c·x, evasion 1~8, db_tests의 /icons/README 줄, User-Agent 형식 "Mozilla/5.00 (Nikto/@VERSION) (Evasions:@EVASIONS) (Test:@TESTID)", 출력 머리말(Target IP/Hostname/Port, Start Time (GMT…), Server:), TRACE 문구, "Directory indexing found.", "Apache default file found.".

## 확인 필요
| 조문/수치/형식 | 원고 위치 |
|---|---|
| Nikto 2.5의 맺음 줄이 "N requests: … item(s) reported on remote host"인지(2.1.5 소스는 "N items checked: …"), 보안 헤더 두 줄의 정확한 문구, "(GMT9)" 표기 | 개념편 3절 "결과 읽기" pre |
| Nikto 2.5에서 OSVDB 접두어가 빠졌다는 서술 | 개념편 3절 pre 아래 문단 |
| Nessus 플러그인 ID ↔ 이름(41028 SNMP public, 10079 Anonymous FTP, 11213 TRACE/TRACK, 10107 HTTP Server Type, 19506 Scan Information)과 예시 위험도(High/Medium), CSV에서 Info의 Risk가 "None"으로 찍히는지 | 개념편 2절 CSV pre |
| Nessus 2005년 3.0 비공개 전환, OpenVAS가 마지막 공개판에서 분기 | 개념편 2절 .motive |
| Tripwire Object Detail의 속성 표시 이름(UID·Size·Blocks·MD5 등)과 바뀐 속성 앞 '*' 표시 | 개념편 5절 보고서 pre, 그림 K17-12, 문제 26 |
| Tripwire --check 종료 코드 2의 의미(man 페이지가 2·4 모두 "modified"로 적은 오기. 원고는 "추가 1, 변경 4 등, 8 오류"만 씀) | 개념편 5절, 문제 07 해설 |
| AIDE 요약 문자열의 실제 칸 배치(문서의 YlZbpugamcinHAXSEC 규칙대로 구성했고, 확장 속성 칸 수는 컴파일 옵션에 따름) | 개념편 6절 보고서·그림 K17-15, 문제 08·27 |
| chkrootkit 0.58 lkm 블록의 실제 줄 순서(소스 코드에서 재구성) | 개념편 8절 pre |
| RHEL httpd 패키지 changelog 줄 형식("- Resolves: #… - CVE-2021-44790 …")은 예시 | 그림 K17-7, 문제 30 |
| Nikto `-Format`이 2.5에서 json 등 추가 형식을 지원(원고는 "csv, htm, txt, xml 등"으로만 씀) | 개념편 3절 |

## 필기 정정 후보 (book/pilgi/vol2-concepts/s17-logs-audit-tools-concept.html — 고치지 않음)
1. 9절 정책 해설 "$(ReadOnly): … 권한·소유자·크기·시각·해시 등을 모두 본다" → 설명서 값은 +pinugtsdbmCM-rlacSH로 ctime·atime·SHA·Haval이 빠진다. "모두"는 $(IgnoreNone)이다.
2. 9절 "MD5는 충돌 공격이 알려져 있으므로 SHA-2 계열 해시를 함께 고른다"(Tripwire 속성 문맥) → Open Source Tripwire 2.4 설명서의 해시 속성은 C(CRC-32)·M(MD5)·S(SHA)·H(Haval)뿐이다. Tripwire에서 고를 SHA-2 속성은 설명서에 없다(확인 필요). SHA-2 계열 선택은 AIDE(sha256·sha512)에 해당한다.
3. 10절 chkrootkit 출력 예 "Checking `lkm'... 1 process hidden for ps command" → chkproc의 실제 문구는 "You have N process hidden for ps command"이고, 0.58은 WARNING 블록으로 따로 찍는다.

## GLOSSARY 추가 후보
| 한글 | 원어 | 약어 | 이칭 | 원어풀이 |
|---|---|---|---|---|
| 플러그인 | Plugin | | | Nessus에서 취약점 하나를 점검하는 스크립트 |
| NASL | Nessus Attack Scripting Language | NASL | | |
| 인증 점검 | Credentialed Scan | | 자격 증명 점검, 인증 스캔 | |
| 백포트 | Backport | | | 상위 판의 수정만 떼어 현재 판 패키지에 넣는 것 |
| CVSS | Common Vulnerability Scoring System | CVSS | | |
| CVE | Common Vulnerabilities and Exposures | CVE | | |
| VPR | Vulnerability Priority Rating | VPR | | Tenable의 우선순위 지표 |
| 정책 파일 | Policy File | | | Tripwire의 twpol.txt / tw.pol |
| 속성 마스크 | Property Mask | | | |
| 정지점 | Stop Point | | | Tripwire 정책의 `! 경로 ;` |
| 사이트 키 / 로컬 키 | Site Key / Local Key | | | Tripwire 서명 키 |
| 패스프레이즈 | Passphrase | | | |
| 투표 상자 | Ballot Box | | | tripwire --update의 [x] 목록 |
| 파일 무결성 점검 | File Integrity Checking | FIM | | |
| 소프트 404 | Soft 404 | | | 없는 자원에 200과 오류 화면을 주는 응답 |
| 스캔 정책 | Scan Policy | | | |
| 안전 점검 | Safe Checks | | | Nessus 설정 이름 |
| 하드닝 지수 | Hardening Index | | | Lynis 결과 |
| Nessus, OpenVAS, Nikto, Lynis, chkrootkit, rkhunter | (도구 이름, 원어=표제어) | | | 장 첫등장 k17 기록용 |

## style.css
부족한 점 없음(기존 클래스만 사용).
