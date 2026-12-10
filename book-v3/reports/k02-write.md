# k02 유닉스·리눅스 시스템 관리 실무: 실기편 신규 집필(write)

상태: 완료
담당 파일: book/silgi/concepts/k02-unix-ops.html, book/silgi/problems/k02-unix-ops-problems.html
한 일:
- 개념(실습)편 16절(관리 명령 지도, 계정 조회·잠금, chage, su·sudo, ls·stat·권한 판정, 특수 권한·find -perm, umask, ps·/proc·lsof, 시그널, systemctl·ss, cron·at, 로그인 기록·secure, journalctl, auditd, 종합 실습, 한눈에 정리). 그림 21개, .deep 6개, .tip 15, .trap 15. 절마다 필기 s15·s17(일부 s28) 링크. 예시 출력은 한 사건(2026-12-07 web01: 03:15 대입 공격 → 03:17:40 kim 로그인 → sudo -i → shadow 열람 → UID 0 sysbak → SetUID bash 사본 → cron.d/sysupd → .k 31337)으로 엮어 15절에서 타임라인으로 묶음. 원어 병기는 check_terms 기준 누락 0.
- 문제편 32문제: 단답형 20, 서술형 7, 실무형 5(계정 파일, secure 로그, ps·ss·/proc, cron 목록, audit.log). 모두 모범답안·인정 답안(단답)·채점 기준·해설, 빠른 정답표. 정답 전부 재계산(날짜: 20758+60=2026-12-31, +14=2027-01-14; umask 0036→640/741; audit 시각 1796612405=2026-12-07 12:00:05 KST).
- 로컬(Ubuntu 24.04)에서 검증: stat·ls 특수 비트 표기(s/S/t/T), find -perm -/、/ 、정확 일치 동작, umask 027·033 결과, /proc/PID/exe "(deleted)"와 lsof txt 행, kill -l 번호, chage -l·passwd -S 형식, passwd -l/usermod -L 설명서, journalctl -p 범위, crontab(5) 일·요일 OR, cron.allow/deny 판정, shadow(5) 만료일 0 비권장, GNU chmod가 디렉터리 SetGID를 755·0755로는 지우지 않음(00755는 지움).
검사 결과: 태그 짝 오류 0, SVG 21개 XML 파싱 통과, id 중복 0, check_terms 누락 0·옛 표기 0·보류 0·비괄호 0(두 파일), --parens 0, --splits 0. 그림 렌더: 작업 중 scratchpad 사용 불가 통지를 받아 rsvg 육안 확인은 못 했고, 대신 글자 폭 추정 스크립트로 상자 넘침·글자 겹침·viewBox 밖을 검사해 4곳을 고쳤다(그림 2-7, 2-9, 2-19의 긴 줄, 2-19 점선이 상자를 가로지르던 것 삭제). qa-checker가 렌더 확인 필요.
확인 필요:
- 분량: 개념편 약 144KB로 AUTHORING-silgi 상한(120KB) 초과. 중복 그림 2개(프로세스 상태도, 시그널 처리도)와 표 2개, .deep 1개를 이미 덜어 냈다. 더 줄이면 그림을 빼야 해서 멈췄다. 메인 판단 필요.
- 예시 출력 형식(RHEL 9 기준, 로컬에서 직접 확인 못 함): passwd -l의 "Locking password for user kim. / passwd: Success" 메시지, passwd -S의 RHEL 표기(PS·LK·NP와 괄호 설명) — 개념편 2절; stat의 "Device: fd00h/64768d" 줄(coreutils 8.32) — 5절 그림 2-7; rpm -qf 결과 "httpd-core-2.4.62-1.el9.x86_64" 버전 문자열 — 10절; ausearch -i의 PATH "mode=file,000" 표기, aureport -au 머리글 형식 — 14절; sudo -i 실행 시 sudo 로그의 COMMAND=/bin/bash — 4절; RHEL /etc/profile·/etc/bashrc의 umask 002/022 조건문(줄 번호는 "판마다 다르다"로 처리) — 7절.
- 링크: 실기 04장(k04-unix-vuln-check.html), 18장(k18-incident-scenarios.html)으로 링크했다. k18은 아직 없을 수 있다.
다음 사람에게:
- 점검 기준값은 필기 s15 10절(KISA 2026판)과 같은 값만 썼다(sudoers 640 이하, cron 파일 640 이하·crontab 750 이하, umask 022 이상, 최소 1일·최대 90일). 항목 번호는 쓰지 않았다(k04 담당).
- 문제편 그림은 없다(실무형 5문제가 모두 출력 해석형이라 pre로 제시). 필요하면 "그림 2-Pn"으로 추가.

## GLOSSARY 추가 후보
| 한글 | 원어 | 비고 |
|---|---|---|
| 프로세스 | Process | 개념편 8절 |
| 시그널 | Signal | 개념편 9절 |
| 섀도 패스워드 | Shadow Password | 이미 원고 여러 장에서 사용 |
| 파일 디스크립터 | File Descriptor | 이칭 파일 기술자(현재 GLOSSARY에 이칭만 있는 듯) |
| 소켓 활성화 | Socket Activation | systemd |
| 지속성 | Persistence | 공격자의 재실행 확보(첫등장 s13 행이 있으면 무시) |
| 감사 UID / 로그인 UID | Audit UID (auid), loginuid | auditd |
| 능력(리눅스) | Capability | CAP_DAC_OVERRIDE 등 |
| 좀비 프로세스 | Zombie Process | 기존 "좀비 PC"와 구별 필요 |
| 고아 프로세스 | Orphan Process | |
| 리버스 셸 | Reverse Shell | GLOSSARY에 있음(확인용). 이칭 "역방향 셸"이 옛 표기로 잡힘 |

## 필기 정정 후보
- 없음(필기 s15·s17의 관련 절과 충돌하는 내용은 발견하지 못했다).
