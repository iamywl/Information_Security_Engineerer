# k03 검수 반영 보고서

상태: 완료
완료 지점: 지적 26건(오류 3·부정확 9·보완 10·의견 4) 처리, QA 형식 지적 반영, 검사 통과.

담당 파일: book/silgi/concepts/k03-system-hacking.html(C), book/silgi/problems/k03-system-hacking-problems.html(P)
입력: book/reports/k03-review.md, book/reports/k03-qa.md

## 1. 형식(QA)

| 지적 | 반영 |
|---|---|
| 그림 번호 형식 | `그림 K3-n` → `그림 K03-n`(C 19개, 본문 참조 포함 20곳). P는 그림 없음 |
| book-head | 이미 `실기편 · PART 1 시스템 · K03`(AUTHORING-silgi 형식과 일치). 변경 없음 |

## 2. 오류

| 위치 | 지적 | 반영 |
|---|---|---|
| C 5절 로그 3~5행·해설·표 | `%x` 출력에 0 채운 8자리 | 3행 `bffff6a4.80.b7fd1a20.0`, 4행 `0xbffff6a4-0x80-0xb7fd1a20-(nil)`(입력 `%p-%p-%p-%p`, 3행과 같은 칸 값), 5행 `segfault at 80`. 해설: %x는 앞자리 0 없음, 8자리 고정이면 %08x. 입력 로그 예 `%p-%p-%p-%p`로. 표는 `%x`(8자리 이하·0 없음)와 `%08x`(8자리 고정) 행 분리 |
| P 문제 28 | 지문 0 채움, %p 행 값 불일치 | 2행 `bfffe9c0.100.b7fcf5a0.0`, 3행 `0xbfffe9c0-0x100-0xb7fcf5a0-(nil)`. 모범답안·해설에서 0x0804 문장 삭제, "같은 칸이라 값이 같다" 추가. 채점 기준에 "%08x·%lx 등 %x 계열 인정" |
| P 문제 30 [D] | 점 파일은 cron이 읽지 않음, 크기 52 | `/etc/cron.d/sysstat-sync`, 크기 55(한 줄+개행 계산 일치), `rpm -qf` → "not owned by any package" 줄 추가. 모범답안 [D]를 "침입 시각 생성 + 패키지 비소속 + 정상처럼 보이는 이름"으로 |

## 3. 부정확

| 위치 | 반영 |
|---|---|
| C 5절 세 줄 값 불일치 | 위 오류 반영으로 해소(3·4·5행 같은 칸) |
| C 2절 `>` 오프 바이 원 | strcpy면 널 1바이트 넘침, snprintf면 잘린 값 비교로 고침 |
| C 7절 SetUID 셸 | "`-p` 옵션으로 실행하면 EUID 0", bash의 권한 되돌림 설명. P 문제 15 해설·문제 30 [A]에도 한 문장 |
| C 7절 `/etc/cron.d/.sys` | `0sysupd`(55바이트, `cat`으로 내용 표시) + `rpm -qf` 비소속. "ls -a" 문장 삭제. 함정에 "cron.d 점 파일은 읽히지 않으므로 지속성 장치는 정상처럼 보이는 이름" 추가. 표 근거에 "패키지에 속하지 않는 설정 파일" |
| C 5절 정규식 | `'%[0-9$.#-]*(hh|h|ll|l)?[xXpsnd]'`, 해설에 길이 수식어. 표 `%hhn` 추가 |
| C 7절 배포판 혼재 | RHEL 계열로 통일: `0hourly`(128바이트), `crond.service`, `sshd.service`. dpkg 예는 "데비안 계열" 명시 |
| P 문제 30 [A] `/dev/shm` | [A]·[C]·[D] 경로를 모두 `/var/tmp/.p/`로(cron이 재부팅 뒤에도 실행 대상이 남도록 일관). [C]의 `(deleted)`는 [D]가 같은 파일을 다시 실행한다는 설정과 모순이라 삭제, 모범답안 [C] 문장 수정 |
| P 문제 26 suid_dumpable | 지문 머리말을 "관리자가 root 계정으로 같은 입력을 재현해 얻은 코어"로 |
| P 문제 04 / C 3절 dmesg 자릿수 | P 04는 `ip 0000000042424242 sp 00000000ffffcf50`(실제 형식)로, 해설에 이유 한 문장. C는 예시 유지 + 표 아래 "8자리로 줄여 적음, 실제 64비트 커널은 16자리, 최근 커널은 `likely on CPU …`" 문단. 표 sp 칸 "64비트 커널 위 32비트 프로세스의 스택"으로 |

## 4. 보완

| 위치 | 반영 |
|---|---|
| C 64비트 GPF 심화 | "찍힌다" + `traps: … general protection fault ip:… sp:… error:0 in …` 예와 필드 차이 |
| C 코어 명령행 잘림 | "최대 79자, `./vuln `7자 + 'A' 72개" |
| C checksec | 추가 열(심볼·FORTIFY)·하위 명령형 새 판·pwntools 세로 형식 한 문단 |
| C 7절 출력 | `--no-legend`, `ls -la`에 total·`.`·`..` |
| C 8절 교차 비교 | 명령 자신의 PID 차이, "매번 남는 PID만" |
| C 8절 taint | DKMS 정상 모듈 예, "taint 있는데 목록에 없음" 근거, `/sys/module` 비교 줄·`modinfo` |
| C 8절 chkrootkit | `chkrootkit | grep INFECTED`, 실제 출력 줄 종류 설명 |
| C 3절 suid_dumpable | 1~3행 해설에 SetUID 코어 기본 미생성과 대처 |
| C 4절 RTL/ROP | 그림 K03-8 아래 "NX만으로 부족한 이유" 문단(RTL·ROP 이름과 원리 한 줄씩, ASLR·PIE 필요, 판정 예, 필기 s16 #s7 링크). StackGuard·SSP(카나리) / Stack Shield(반환 주소 복사 비교) 한 문단. 공격 코드 없음 |
| C 4절 표 | GNU_STACK 줄 없음 = 실행 가능 스택, `_FORTIFY_SOURCE=3`(GCC 12 이상) |
| C 3절 힙 | 그림 K03-7에 "glibc 중단 메시지 → 힙 관리 정보 변조" 행 추가(viewBox 230→276, 렌더 확인), 아래 문단에 메시지 세 가지·SIGABRT·#0 abort, 필기 s16 #s3 링크 |
| C 2절 grep | `grep -rnE … src/`, 출력에 경로, `-H` 설명 |
| C 6절 setegid | 6~8행 해설에 SetGID면 `setegid(getgid())` 먼저 |
| P 문제 15 | 인정 답안 `-04000`, `-u=s` 추가, `+4000`은 부분 점수 명시 |

## 5. 의견

| 의견 | 판단 |
|---|---|
| `sub esp,0x58` | 반영: 함정에 "버퍼 말고도 지역 변수가 더 있는 함수" 한 구절 |
| dpkg `sshd_config` | 반영: dpkg 예를 `/etc/sudoers`로, 데비안 sshd_config가 나오지 않을 수 있다는 한 문장 |
| `x/s` "abcd" | 반영: "입력이 여기서 끝나 뒤가 종료 널" |
| open() fsuid | 반영: 6절 함정에 괄호 한 구절(답은 EUID) |

## 검사 결과

- 태그 짝 오류 0, id 중복 0, SVG 19개 파싱 통과(문제편 SVG 없음). 그림 K03-7 렌더해 겹침 없음 확인.
- check_terms: 실제 누락 0(BIND는 BIND_NOW 오탐, ESP는 스택 포인터 문맥, UAF 보류는 Use-After-Free로 병기됨). 문제편 옛 표기 3은 인정 답안 목록(의도). `--parens` 잇댐 0(수정 중 생긴 1건 고침), `--splits` 0.
- 문제 수·유형 변화 없음(단답 18·서술 7·실무 5). 단답 정답·빠른 정답표 변경 없음. 바이트 수 재계산: cron 줄 55(C·P), 0hourly 128.

## 확인 필요

- checksec 새 판(Go 재작성)의 `checksec file` 하위 명령 형식과 2.x의 추가 열 이름 — 검수자도 기억 근거. 본문은 "판에 따라" 수준으로만 썼다.
- RHEL `/etc/cron.d/0hourly` 크기 128바이트(cronie 기본 내용 기준 계산, 판에 따라 다를 수 있음).
- `/dev/shm` nosuid, suid_dumpable 기본값, 데비안 cron 이름 규칙 — 검수자 기억 근거(본문은 단정 수위 낮춤).
- chkrootkit 출력 줄 종류·rkhunter 문구 — K17 집필·검수 때 설치본으로 대조.

## GLOSSARY 추가 후보

- 해제 후 사용 (Use-After-Free, UAF) — GLOSSARY의 UAF(Universal Authentication Framework)와 약어 충돌, 문맥 구분 규칙 필요
- Stack Shield, DKMS (Dynamic Kernel Module Support), 파일 시스템 UID (fsuid)

## 다음 사람에게

- 필기 정정 후보 없음.
- K17 집필 시 `k17-check-tools.html` 파일명 유지(본문 링크).
