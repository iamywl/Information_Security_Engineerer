# k02 유닉스·리눅스 시스템 관리 실무: 검수 반영(fix)

상태: 완료
담당 파일: book/silgi/concepts/k02-unix-ops.html, book/silgi/problems/k02-unix-ops-problems.html
입력: book/reports/k02-review.md(오류 4·부정확 3·보완 8·의견 4), book/reports/k02-qa.md(그림 2-18 라벨)

## 완료 지점
- 지적 전부 반영. 검사 통과. 남은 일 없음.

## 지적별 반영 결과

| 지적 | 반영 | 위치·내용 |
|---|---|---|
| A-1 ausearch -ui/-ul | 반영 | 개념편 14절 옵션 표: `-ua`, `-ul`(auid만), `-ui`=uid·`-ue`=euid 괄호, 예 `-ul 1001`. 문제 32 해설에 `ausearch -ul 1002 -i` 추가 |
| A-2 RHEL 9 umask | 반영(안 가) | 7절 출력을 `grep -H umask /etc/bashrc /etc/login.defs \| grep -v '#'` → bashrc의 ``[ `umask` -eq 0 ] && umask 022``, login.defs `UMASK 022`로 교체(줄 번호는 빼서 판 차이 회피). 해설: RHEL 9·Ubuntu는 login.defs UMASK를 로그인 과정(pam_umask 등)에서 적용, RHEL 8 이하의 "UID 199 초과·개인 그룹이면 002" 조건문은 옛 형태로 한 줄, 점검 조치 한 줄 |
| A-3 stat 시각·inode | 반영 | 그림 K02-7 Access를 08:40:12로(admin 로그인 때 읽힘). 캡션을 "Birth=Modify는 rename으로 새 inode, 03:18 열람은 감사 로그로만 확인" 취지로 교체. 14절 PATH 레코드 inode 3407934 → 3407921(옛 inode) |
| A-4 atq 지난 작업 | 반영 | atq를 `Tue Dec  8 04:30:00 2026`으로, 15절 표 "8일 04:30 at 작업". 그림 K02-21 "03:58 last · atq"는 유지 |
| B-1 passwd -l 출력 | 반영 | RHEL 형식으로 통일: shadow `kim:!!$6$…`, `passwd -S` → `kim LK 2026-11-01 1 90 7 30 (Password locked.)`. 해설: RHEL passwd -l은 `!!`, usermod -L·Debian 계열은 `!`(배포판·판에 따라 다를 수 있다), 판정은 같음. -S 표기 설명을 RHEL(PS·LK·NP)/Debian(P·L·NP)로 정리. trap의 `!!`에 "passwd -l로 잠근 계정" 추가. 그림 K02-3 캡션에 괄호 한 줄. 문제 02 해설 보강 |
| B-2 secure 로그 순서 | 반영 | 첫 명령을 `grep 'sshd.*203.0.113.45' … \| head -3` + `grep 'Accepted.*203.0.113.45'` 두 개로 분리, Accepted 출력 순서를 03:17:40 → 08:40:12로 |
| B-3 Name(comm) | 반영 | 8절: Name도 prctl로 바뀜, 가장 믿을 근거는 /proc/PID/exe, 셋 불일치면 위장 의심. 16절 요약 "cmdline·status Name·exe 링크 불일치". 문제 30 해설 같은 취지 |
| C-1 UID 0 userdel 거부 | 반영 | 2절 trap 한 줄(`userdel -f`, `vipw`). 1절 답안 예는 그대로. 문제 28 채점 기준에 인정 답안 추가, 해설에 한 줄 |
| C-2 스티키 비트 정의 | 반영 | 6절 첫 문단 "파일 소유자·디렉터리 소유자·root만 지우거나 이름을 바꿀 수 있게" |
| C-3 -e 2 위치 | 반영 | 14절 예를 50-k02.rules + 99-finalize.rules(`-e 2`)로 분리, 해설에 augenrules 이름순 결합 설명. 문제 32 모범답안도 "마지막에 읽히는 규칙 파일의 끝" |
| C-4 4자리→세 자리 | 반영 | 5절 trap |
| C-5 chattr·lsattr | 반영(한 줄) | 15절 trap: lsattr로 i 확인, chattr -i 후 삭제, a 속성, ls -l에 안 보임, 필기 s15 링크 |
| C-6 셸 이력 | 반영(한 줄) | 15절 trap: .bash_history 기본 시각 없음(HISTTIMEFORMAT), 종료 때 기록, history -c, 보조 증거 |
| C-7 faillock | 반영 | 출력에 "(이하 생략)", 해설을 Valid V/I 설명으로 |
| C-8 문제 03 채점 | 반영 | 하루 차이(경계일 해석)는 정답 인정, 해설에 경계일 구현 차이 한 줄 |
| D-1 sudo-i PAM | 반영(완화) | 로그는 그대로 두고 1행 해설을 `sudo bash`로, "sudo -i면 RHEL에서 PAM 서비스명이 sudo-i로 찍힐 수 있다"(단정하지 않음). 그림 K02-21 라벨 "sudo -i" → "sudo bash" |
| D-2 sh -c 트리 | 미반영 | 관용 예시라는 검수 의견에 따름 |
| D-3 telnet.socket *:23 | 반영 | ss 출력 `*:23 / *:*` |
| D-4 pam 1.5.1 by (uid=0) | 반영 | 문제 29 로그 `by (uid=0)` |
| QA 그림 2-18 라벨 | 반영 | 두 로그 줄을 필드별 text로 나눠 끝에서부터 같은 x에 정렬, $(NF-3)~$NF 라벨을 각 필드 아래에 둠. 고정 좌표가 글꼴 폭에 덜 의존하도록 함. 캡션에 "끝에서부터 맞춰 벌려 적었다" |
| 번호·머리 형식 | 반영 | 그림 2-n → 그림 K02-n(21개), book-head "· K02"(두 파일). 본문 안 그림 교차 참조는 없었음 |

문제편 정답 변경 0건. 실기 문제편이라 정답 번호 분포 해당 없음. 빠른 정답표는 바뀐 핵심 답이 없어 그대로 일치.

## 검사 결과
- 태그 짝 오류 0(두 파일), SVG 21개 XML 파싱 통과, id 중복 0, figure·figcaption 21/21.
- check_terms 누락·옛 표기·보류·비괄호 0, --parens 0, --splits 0(문제편 `PR_SET_NAME`이 SET으로 오탐돼 code로 감쌈).
- 렌더 확인: 그림 K02-7, K02-18, K02-21(rsvg-convert, style.css svg 규칙 주입). 겹침·넘침 없음.
- 개념편 148KB(이전 144KB). 상한 느슨 결정에 따라 보완은 한 줄씩만 넣음.

## 확인 필요
- RHEL 9의 `passwd -l` 뒤 shadow 접두가 `!!`인지 — 개념편 2절 예시·그림 K02-3 캡션·문제 02 해설("배포판·판에 따라 다를 수 있다"로 완화해 둠)
- RHEL 9에서 `sudo -i`의 PAM 서비스명 sudo-i — 개념편 4절 1행 해설("찍힐 수 있다"로 완화)
- pam 1.5.1(RHEL 9)의 `by (uid=0)` 형식 — 문제 29 로그
- faillock Valid 열 V/I 의미 — 개념편 12절
- RHEL 9에서 login.defs UMASK를 적용하는 주체(pam_umask 여부) — 개념편 7절("pam_umask 등"으로 완화)

## GLOSSARY 추가 후보
- 불변 속성 — immutable (chattr +i). 이번에는 "i(immutable, 변경 불가)"로 적음.

## 다음 사람에게
- k04 개념편 865~866행의 /etc/profile·/etc/bashrc `umask 002` 출력이 "RHEL 9 기본값"으로 설명돼 있다면 k04 검수에서 같은 정정 필요(검수 보고서 A-2 메모).
- 개념편의 k18 링크는 k18 파일이 생겨 해소됐는지 확인 대상(이번 작업 범위 밖).
