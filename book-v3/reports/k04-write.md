# k04 유닉스·리눅스 서버 취약점 점검: 실기편 신규 집필(write)

상태: 완료
담당 파일: silgi/concepts/k04-unix-vuln-check.html, silgi/problems/k04-unix-vuln-check-problems.html

## 근거 자료
- KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 PDF(KISA 누리집 > 법령·가이드라인 > 가이드라인, postSeq=22, 2025-12-24 등록)를 내려받아 Unix U-01~U-67의 항목명·중요도·판단 기준·조치 방법·LINUX 조치 사례를 원문 대조했다. 사본은 scratchpad에만 두었고 프로젝트에 넣지 않았다(그 scratchpad는 작업 중 사라짐).
- s15-fix.md의 기준값(hosts 644, U-02 통합 기준 8자·1일·90일·4회, U-13 SHA-2, U-37 750/640, U-63 640)이 원문과 일치함을 확인했고 그대로 썼다.
- s15-fix.md에 없던 수치도 모두 이 원문에서 확인한 것만 썼다: U-03 10회 이하, U-12 600초(csh autologout=10), U-16 passwd 644, U-18 shadow 400, U-20 (x)inetd.conf 600, U-21 (r)syslog.conf 640(root·bin·sys), U-22 services 644(root·bin·sys), U-27 600·"+" 금지, U-29 hosts.lpd 600, U-30 umask 022 이상, U-40 NFS 설정 파일 644, U-56 ftpusers 640(조치 예), U-59 v3 이상, U-60 영문·숫자 10자 또는 영문·숫자·특수 8자, U-67 로그 파일 root·644.

## 완료 지점
- 전부 끝났다. 개념편 12절, 문제편 30문제, 검사까지.

## 결과
- 개념(실습)편: 12개 h2(점검의 틀 / 계정 ①② / 파일 ①② / 서비스 ①~④ / 패치·로그 / 스크립트·보고서 / 한눈에 정리). 67항목 모두를 다룬다(항목마다 점검 명령·출력·판단·조치). 그림 25개(K4-1~K4-25), .deep 8개, .tip·.trap 절마다. 약 155KB.
- 문제편: 30문제 = 단답형 18 + 서술형 7 + 실무형 5. 난이도 하 8·중 14·상 8. hot 12. 모든 문제에 모범답안·인정 답안(단답)·채점 기준·해설·관련 개념. 빠른 정답표. 약 72KB.
- 그림 번호는 "그림 K4-n"(문제편은 그림 없음). book-head는 "실기편 개념(실습) · PART 1 시스템 · K04", "실기편 문제 · PART 1 시스템 · K04". 다른 실기 장과 형식이 다르면 메인 세션이 통일한다.

## 검사 결과
- 태그 짝 오류 0, 미닫힘 0, id 중복 0(두 파일). SVG 25개 XML 파싱 오류 0.
- 그림 렌더: K4-1~K4-11은 rsvg-convert로 렌더해 겹침 없음을 눈으로 확인했다. 작업 중 scratchpad가 사라져 K4-12~K4-25는 렌더하지 못했고, 글자 폭 추정 스크립트(파일 없이 stdin 실행)로 상자 넘침·화면 밖·글자 겹침 0을 확인했다. K4-1~11에서 이 추정이 렌더 결과와 맞았다. qa 단계에서 K4-12~25 렌더 확인을 권한다.
- check_terms: 개념편 누락 1(SSL — FTPS 풀이 "FTP over SSL/TLS" 안, 오탐)·옛 표기 1(공식 항목명 "U-56 FTP 서비스 접근 제어 설정"의 "접근 제어", 원문 유지 규칙)·보류 3(NFS, TLS 2 — 오탐). 문제편 누락 1(SSL 같은 오탐)·보류 2(TLS).
- --parens: 잇댐 0, 겹침 0(두 파일. 수식 분류 1건씩은 "(r)syslog.conf"·빈칸 표기). --splits: 0.

## 분량
- 개념편이 155KB로 실기 기준(60~120KB)을 넘는다. 67항목 전부에 명령·출력·판정·조치를 두고 그림 25개를 넣은 결과다. 줄이려면 그림 K4-13(기준값 묶음)·K4-17(umask 표)·11절 스크립트를 1권 요약이나 k99로 옮기는 방법이 있다. 메인 세션 판단.

## 확인 필요(모두 기억 근거, 원고 위치)
- 2021년판이 72항목이었다는 것 — 개념편 1절 .trap(s15 검수자도 기억 근거).
- faillock 출력 형식(When/Type/Source/Valid), fail_interval 기본 900초, root는 even_deny_root 없으면 잠기지 않음 — 개념편 2절 그림 K4-8·.deep.
- sha-crypt($5$·$6$) 기본 5,000회, md5-crypt 1,000회 — 개념편 3절 .deep.
- RHEL 8 이후 TCP 래퍼 지원이 빠졌다는 것 — 개념편 5절 U-28(“RHEL 8 이후 등”으로 완화).
- RHEL /etc/profile·bashrc의 umask 002/022 분기 조건 — 개념편 5절 U-30(“배포판 버전에 따라 다르다”로 완화).
- /etc/exports에서 호스트와 괄호 사이 공백이면 옵션이 모든 호스트에 적용된다는 동작 — 개념편 7절 그림 K4-22, 문제 29. 확신은 높으나 원문(exports(5)) 미대조.
- sendmail VRFY 252·EXPN 502 응답 — 개념편 9절(“문구는 버전마다 다르다”로 둠).
- sshd_config "첫 값 우선"과 최근 배포판의 Include 줄 — 개념편 2절 그림 K4-5, 문제 01·20·30. 확신 높음, sshd_config(5) 미대조.
- chronyc sources 기호(^*, ^-, ^?)·Reach 8진수 — 개념편 10절, 문제 18.

## 가이드 원문의 주의점(검수자 참고, 원고에는 옮기지 않음)
- U-37 판단 기준의 취약 문구가 "640 이상"으로 적혀 있다(양호 "640 이하"와 겹침). 원고는 "640 이하/초과"로 썼다.
- U-40 Linux 조치 예가 `/home/example host1 (ro, root_squash)`로 호스트와 괄호 사이에 공백이 있다. 이 공백은 옵션을 모든 호스트에 적용시키는 흔한 실수라 원고는 붙여 쓰도록 가르쳤다(그림 K4-22).
- U-20 systemd 조치 예의 `chmod -R 600 /etc/systemd/`는 디렉터리 실행 비트까지 지워 실무에 그대로 쓰기 어렵다. 원고는 "system.conf와 /etc/systemd 아래 파일도 같은 기준(root, 600)으로 본다"까지만 썼다.
- U-02 Redhat 조치 예에 PASS_MIN_DAYS 0(Step 1)과 1(Step 5)이 함께 있다. 원고는 조치 기준값 1을 썼다.
- U-26 "점검 내용" 칸이 U-28 문구로 잘못 들어가 있다. 원고는 판단 기준만 썼다.

## 필기 정정 후보
- 없음. s15 10절의 기준값은 이번 원문 대조와 모두 맞았다.

## GLOSSARY 추가 후보
- 사용자 기반 보안 모델 — User-based Security Model — USM — (SNMPv3) — k04
- 지원 종료 — End of Life — EOL — — k04
- 동적 업데이트(DNS) — Dynamic Update — — — k04
- world writable 파일 — World-Writable File — — 전체 쓰기 가능 파일 — k04

---

상태: 완료
담당 파일: book/silgi/concepts/k04-unix-vuln-check.html, book/silgi/problems/k04-unix-vuln-check-problems.html
한 일: KISA 2026 상세가이드 원문(U-01~U-67) 대조 후 개념편 12절(그림 25, .deep 8, 67항목 전부 명령·출력·판정·조치)과 문제편 30문제(단답 18·서술 7·실무 5, 모범답안·인정 답안·채점 기준·해설) 신규 집필. 원어 병기는 파일 단위 첫 등장 기준으로 개념편 약 50건·문제편 약 40건.
검사 결과: 태그·SVG·id 이상 없음, check_terms 남은 항목은 오탐(SSL·TLS·NFS)과 공식 항목명 원문 유지 1건, parens·splits 0. 그림 K4-1~11 렌더 확인, K4-12~25는 scratchpad 소실로 좌표 추정 검사만.
확인 필요: 2021년판 72항목, faillock 출력·기본값, sha/md5-crypt 반복 횟수, RHEL 8 TCP 래퍼, exports 공백 동작, sendmail 응답 코드 등(위 목록, 모두 기억 근거).
다음 사람에게: qa에서 K4-12~25 렌더 확인. 개념편 155KB로 실기 분량 기준(120KB) 초과 — 유지/분산 결정 필요. book-head·그림 번호 형식(K4-n)을 다른 실기 장과 맞출 것.
