# s15 유닉스·리눅스 서버 보안: 검수 반영(fix)

상태: 완료
담당 파일: vol2-concepts/s15-unix-linux-security-concept.html(C), vol2-concepts/s15-unix-linux-security-problems.html(P), vol1-summary/s15-unix-linux-security.html(S)
입력: reports/s15-review.md(Opus 대체 검수, 지적 23 + 의견 4), reports/s15-qa.md

## 완료 지점
- 전부 끝났다. C 지적 19건(.deep 7개 포함), P 2건, S 2건, 의견 4건 판단, qa 병기 지적 처리, 검사까지 마쳤다.

## 지적별 반영 결과

| 번호 | 지적 | 반영 |
|---|---|---|
| C1 | 그림 15-26 D열 ④ pam_deny 실행 여부 | 반영. D③을 "성공이나 / 무시→계속", D④를 "실패(실행됨)"(t-sb)로 고쳤다. 캡션에 "D에서는 ③이 성공해도 ① 실패가 남아 ④ pam_deny까지 실행된 뒤 실패" 문장을 넣었다. 제어 플래그 표의 sufficient 성공 칸에 "(앞선 required 실패가 있으면 성공은 무시되고 다음 모듈로 계속)"을 붙였다. 6절 함정은 "…성공이 아니고, 스택은 끝까지 실행된다(그림 15-26 D)"로 고쳤다. 렌더해 겹침이 없음을 확인했다. |
| C2 | /etc/hosts 기준 600 → 644 | 반영. 10절 점검표 "hosts root·644 이하", 점검 스크립트 "→ 취약 (chmod 644)". 9절 설정 파일 표 /etc/hosts 행에도 "644 이하"를 넣었다. 옛 기준(2021년판 600 이하)은 10절 .trap에 한 줄 남겼다. |
| C3 | 비밀번호 관리정책 통합 | 반영. "패스워드 복잡성"과 "패스워드 사용 기간" 두 행을 "비밀번호 관리정책" 한 행으로 합쳤다(8자 이상·영문·숫자·특수, 최소 1일·최대 90일, 최근 패스워드 기억 4회 이상, pam_pwhistory/pam_unix remember). 항목명은 공식 항목명 그대로, 칸 안 서술은 GLOSSARY 주표기 "패스워드". |
| C4 | umask "숫자가 클수록 엄격" | 반영. "끄는 비트가 많을수록 엄격. 숫자 크기가 아니라 자리별 비트로 비교(030 예)"로 고쳤다. |
| C5 | UID_MIN/MAX와 SYS_UID_MIN/MAX | 반영. 일반 사용자 범위 UID_MIN·UID_MAX, 시스템 계정 범위 SYS_UID_MIN·SYS_UID_MAX로 나눠 썼다. |
| C6 | 그림 15-30 ro 상태에서 passwd 실패 | 반영. 그림의 커널 인자를 `root=/dev/sda2 rw`(rw를 붉은 글자로)로 바꾸고, 캡션에 "ro를 그대로 두면 읽기 전용이라 passwd가 실패하므로 rw로 바꾸거나 먼저 `mount -o remount,rw /`" 문장을 넣었다. P36 모범답안에도 같은 내용을 넣었다. 렌더 확인. |
| C7 | pwquality root 동작 | 반영. "root가 패스워드를 바꿀 때는(대상이 누구든) 검사 실패 메시지만 출력하고 통과, 옛 패스워드 비교도 안 함"으로 고쳤다. |
| C8 | 한눈에 정리 sufficient 조건 | 반영. "sufficient(앞선 required 실패가 없을 때 성공하면 즉시 성공)". |
| C9 | 가이드 판 명시 | 반영. 10절 motive 뒤에 "기준: KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」(유닉스 서버 67항목, U-01~U-67)" 한 줄. 개념편 lead 끝에도 "점검 기준값은 한국인터넷진흥원(KISA) 상세가이드 2026년판을 따른다(10절)". 10절 .trap에 2021→2026 주요 변화 한 줄(hosts 600→644, 복잡성·사용 기간 통합, 해시 알고리즘·sudo 항목이 따로 있음). "신설"이라고 단정하지 않고 "옛 교재 목록에는 없을 수 있다"로 썼다. |
| C10 | U-13 해시 알고리즘 행 추가 | 반영. "안전한 해시 알고리즘 / SHA-2 이상($5$·$6$ 등), $1$(MD5) 취약 / shadow ② 접두어, ENCRYPT_METHOD / 바꾼 뒤 passwd로 재설정해야 적용" 행을 넣었다. |
| C11 | U-37 cron·at | 반영. 10절 행을 "cron·at 파일 권한 / crontab·at 명령 750 이하(일반 사용자 실행 제거), cron·at 관련 파일 root·640 이하"로 고쳤다. 9절 표 cron 행에도 at.allow·at.deny와 "crontab·at 명령 750 이하"를 넣었다. |
| C12 | sudoers 440 / U-63 640 | 반영. 9절 표 "440(배포판 기본)이며, 점검 기준은 root 소유·640 이하". 10절 점검표에 sudo 설정 파일 행도 추가했다. |
| C13 | /etc/securetty 없는 배포판 | 반영(완화). 2절 목록과 9절 표에 "최근 배포판에는 기본으로 없는 경우가 많고 … 실무 통제는 SSH(Secure Shell)의 PermitRootLogin이 중심". 검수자가 쓴 "CentOS 8, Ubuntu 20.04 이후"라는 구체적 버전은 확신이 없어 쓰지 않았다. |
| C14 | Debian shadow 640 판정 | 반영. "문자 그대로 적용하면 취약, 점검자는 shadow 그룹 운용 사유를 확인해 판단" 문장을 덧붙였다. |
| C15 | ping과 capability | 반영. SetUID 필수 목록에서 ping을 빼고 "최근 배포판의 ping은 SetUID 대신 파일 capability, getcap으로 확인"을 넣었다. 원리는 .deep 2. |
| C16 | yescrypt memory-hard | 반영. "많은 메모리를 요구하는 설계(memory-hard)를 더해 GPU 같은 병렬 하드웨어 대입도 어렵게 한다". |
| C17 | 스티키 비트 표기 | 반영. 세 파일의 본문·표·캡션·태그의 "Sticky bit"/"Sticky"를 "스티키 비트"로 통일했다. 첫 등장 병기: C lead "스티키 비트[Sticky Bit]"(괄호 안이라 대괄호), P lead 동일, S 숫자 카드 "스티키 비트(Sticky Bit) 1000". SVG 안은 "스티키"로 줄였고, 비트 배치 고정폭 라벨 "SUID SGID Sticky"(C 그림 15-17, S 그림)는 그대로 뒀다. 공식 항목명 "SUID, SGID, Sticky bit 설정 파일 점검"은 원고에 없었다. |
| C18 | 레이스 컨디션 이칭 | 반영. C lead와 P 303행(SetUID 문제 ③ 해설)을 "레이스 컨디션(Race Condition, 경쟁 조건)"으로. |
| C19 | .deep 0개 | 반영. 후보 7개를 모두 넣었다(아래). |
| P1 | P30 ③ shadow 640 판정 | 반영. "RHEL 기본값 000은 기준 안. Debian 기본값 640 root:shadow는 문자 그대로는 기준 초과라 운용 사유를 확인해 판단". 채점 기준(400)은 그대로. |
| P2 | P20 ② 해설과 그림 15-26 D 일치 | 반영. "③의 성공은 무시되어 스택이 끝나지 않고 ④ pam_deny까지 실행된 뒤 실패로 끝난다"를 넣었다. ④ 해설의 "안전장치"는 "마지막 차단 장치"로 바꿔 check_terms 옛 표기 오탐도 없앴다. |
| S1 | 요약 hosts 644 | 반영. "644 이하 · 600 이하 · 644 이하". |
| S2 | 요약 cron.allow·deny 규칙 | 반영. 행을 "cron·at 파일과 명령 / 관련 파일 root·640 이하, crontab·at 명령 750 이하. allow 있으면 목록만, allow 없고 deny 있으면 deny 목록 제외 전부, 둘 다 없으면 구현에 따름"으로 고쳤다. |

### 요약본 추가 반영(C 지적과 맞추기)
- 머리에 "기준: 한국인터넷진흥원(KISA) 상세가이드 2026년판(유닉스 서버 U-01~U-67)" 한 줄.
- 7절 표에 비밀번호 관리정책, 해시 알고리즘(SHA-2 이상, MD5 취약), /etc/sudoers(root·640 이하, 배포판 기본 440) 행 추가.
- 7절 표 뒤 .trap "옛 교재와 다른 기준": 2021년판 hosts 600·복잡성/사용 기간 별도 → 2026년판 644·한 항목.
- 함정 8에 "그때 스택은 pam_deny까지 끝까지 실행된다".
- 크기 22.7KB(기준 20~30KB 안).

### .deep 7개(개념편)
1. 실제·유효·저장 UID와 권한 내리기 — 4절 RUID/EUID 표 뒤. saved set-user-ID, seteuid/setuid, privilege drop, bash -p 근거.
2. root는 capability 묶음 — 3절 그림 15-13 뒤. CAP_DAC_OVERRIDE 등, 그림의 "EUID=0이면 허용"이 단순화임, setcap/getcap, find -perm에 안 잡힘.
3. 스티키 비트가 막지 못하는 /tmp 링크 공격 — 4절 스티키 비트 뒤. fs.protected_symlinks·protected_hardlinks(리눅스 3.6), mkstemp/O_EXCL.
4. umask가 실제로 작동하는 자리 — 5절 umask 함정 뒤. 최종 = mode AND NOT umask, 666·777은 관례적 요청값, 기본 ACL이 있으면 umask 대신 적용.
5. ACL 검사 순서와 mask — 5절 getfacl 예 뒤. 검사 순서 4단계, mask는 지정 사용자·소유 그룹·지정 그룹의 상한, ls -l 그룹 자리 = mask. getfacl 주석도 "지정 사용자·소유 그룹·지정 그룹 항목의 상한"으로 바로잡았다.
6. PAM 제어 플래그의 실제 문법 — 6절 제어 플래그 표 뒤. 대괄호 문법 4줄, ok/bad/die/ignore/done 동작, done이 앞 실패가 있으면 끝내지 않는다는 구현 동작(그림 15-26 D 근거), [success=1 default=ignore] 건너뛰기.
7. NFS AUTH_SYS 신뢰 모델과 root_squash 한계 — 9절 NFS 뒤. 클라이언트 UID를 그대로 믿음, 다른 UID로 바꾸면 접근 가능, all_squash, sec=krb5/krb5i/krb5p.

### 의견 판단
| 의견 | 판단 |
|---|---|
| P35 ③ "user = root로 실행 … root 권한이 넘어감" | 반영. "user = root로 기동되고 … tftp 데몬이 스스로 권한을 내리기(예: -u nobody) 전 단계에 취약점이 있으면 root 권한으로 악용"으로 다듬었다. 채점 포인트는 그대로. |
| check_terms의 TCP·사용자 모드·안전장치·ESP 오탐 | TCP(TCP 래퍼 안), 사용자 모드(단일 사용자 모드), ESP(EFI 시스템 파티션)는 오탐으로 두었다. "안전장치"는 표현을 바꿔 없앴다. |
| P03 ④ "7월 5일 이후" | 반영. 선지를 "7월 5일부터는"으로, 해설을 "계정을 쓸 수 없게 되는 날은 20274(7월 5일)"로. 정답(④)은 그대로. |
| 패스워드/비밀번호 항목명 | 10절 점검표에서 통합된 행 하나만 공식 항목명 "비밀번호 관리정책"으로 썼고 나머지 행은 "대표적 표현"대로 뒀다. 그림 15-38의 "패스워드 복잡성" 라벨도 그대로 뒀다(가이드 분류를 정리한 대표 항목). 전체 전환 여부는 메인 세션 결정 사항. |

### qa 지적
- 형식 위반 0. 원어 병기 후보 5건: TCP 3건·사용자 모드·ESP는 오탐, 안전장치는 표현 변경. .deep 0개 → 7개.
- 이번 수정으로 새로 생긴 병기 누락(KISA, SSH, EUID, 심볼릭 링크 공격, 무결성, 기밀성, SHA-2, MD5, 암호화, BIND 오탐)은 모두 처리했다. EUID 첫 등장이 .deep 2로 앞당겨져 병기를 거기로 옮기고 그림 15-16 캡션의 병기는 뺐다. SSH 병기도 434행(새 문장)으로 옮기고 440행 병기를 뺐다. capability 이름은 `<code>`로 감쌌다.

## 검사 결과
- 태그 짝 오류 0, 미닫힘 0, id 중복 0(세 파일).
- SVG XML 파싱 오류 0(C 38, P 3, S 전부).
- 문제 36(필기 28 + 실기 8), 필기 정답 분포 ①7 ②7 ③7 ④7. 정답 번호 변경 없음. 빠른 정답표는 손대지 않았다(정답 불변).
- .deep: C 7개.
- check_terms: C 누락 1(TCP 오탐)·보류 1(ESP), P 누락 2(TCP·사용자 모드 오탐), S 누락 1(TCP 오탐). 옛 표기 0, 비괄호 0.
- --parens: 잇댐 0, 겹침 0(세 파일). --splits: 0.
- 렌더: 그림 15-26, 15-30을 rsvg-convert로 렌더해 글자 겹침·넘침이 없음을 확인했다.

## 확인 필요
- 2021년판 상세가이드의 /etc/hosts 기준 "600 이하"와 "패스워드 복잡성·사용 기간이 별도 항목"은 기억 근거다 — C 10절 .trap, S 7절 뒤 .trap.
- 2026년판에서 해시 알고리즘·sudo 항목이 "신설"인지는 단정하지 않았다(2021년판 목록 미대조) — C 10절 .trap.
- SYS_UID_MIN/SYS_UID_MAX(login.defs) — C 2절 passwd 필드 표 ③. 기억 근거(검수자도 기억 근거).
- cron.allow·cron.deny가 둘 다 없을 때의 동작("구현에 따름") — S 7절 표. 기억 근거.
- fs.protected_symlinks·protected_hardlinks가 리눅스 3.6부터라는 버전 — C .deep 3. 기억 근거.
- yescrypt memory-hard 설명, capability 목록·ping의 파일 capability 사용 — C 2절, .deep 2. 기억 근거.
- Linux-PAM done 동작(앞 실패가 있으면 종료하지 않음)은 검수자가 pam_dispatch.c로 대조한 내용을 따랐다 — C 그림 15-26, .deep 6, P20.

## GLOSSARY 추가 후보
- 저장 UID — Saved Set-User-ID (이칭: saved UID) — s15
- 권한 내리기 — Privilege Drop — s15
- 케이퍼빌리티(리눅스) — Capabilities (파일 capability: File Capability). 기존 "자격 목록(Capability List)"과 구분 필요 — s15
- 메모리 하드 함수 — Memory-Hard Function — s15
- AUTH_SYS — (이칭 AUTH_UNIX) — s15
- mask(ACL) — ACL Mask — s15
- 기본 ACL — Default ACL — s15

---

상태: 완료
담당 파일: vol2-concepts/s15-unix-linux-security-concept.html, vol2-concepts/s15-unix-linux-security-problems.html, vol1-summary/s15-unix-linux-security.html
한 일: 검수 지적 23건 전부 반영(C 19, P 2, S 2), 의견 4건 중 3건 반영·1건 메인 결정으로 남김. .deep 7개 추가, 그림 2개 수정(15-26, 15-30), 문제 4개 해설 수정(P03·P20·P30·P35, P36 모범답안). KISA 2026판 기준 한 줄과 옛 기준 .trap을 C·S에 넣었다. 스티키 비트 표기 세 파일 통일, 레이스 컨디션 이칭 2곳.
검사 결과: 태그·SVG·id 이상 없음, 36문제 ①~④ 각 7, check_terms 남은 항목은 오탐(TCP·사용자 모드·ESP)뿐, parens·splits 0, 그림 15-26·15-30 렌더 확인.
확인 필요: 2021년판 hosts 600·항목 구성, SYS_UID_MIN/MAX, cron 둘 다 없을 때 동작, protected_symlinks 3.6 등(위 목록, 모두 기억 근거).
다음 사람에게: 그림 15-38과 다른 표의 "패스워드"를 가이드 원문 "비밀번호"로 바꿀지는 메인 세션이 정한다. GLOSSARY 추가 후보 7건 검토.

추가 정정: 개념편 소제목·문제편 18번 문제와 ③ 해설의 "확장 속성(Extended Attribute)"을 chattr 속성 뜻으로 "파일 속성(File Attribute)"로 바꿨다(정오 판정 불변, 진짜 xattr 문장 없음).
