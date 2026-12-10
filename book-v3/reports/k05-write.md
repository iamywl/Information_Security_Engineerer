# k05 윈도우 서버 취약점 점검: 실기편 신규 집필(write)

상태: 완료
담당 파일: book/silgi/concepts/k05-windows-vuln-check.html, book/silgi/problems/k05-windows-vuln-check-problems.html
한 일: 개념(실습)편 9절(141KB, 그림 K5-1~K5-24 24개, .deep 7개, tip·trap 절마다), 문제편 30문제(단답 18·서술 7·실무 5, 모두 모범답안·채점 기준·해설·빠른 정답표). 원어 병기는 파일 단위 첫 등장 기준으로 개념편 약 35건, 문제편 약 13건 추가.
검사 결과: 두 파일 태그 짝 오류 0, 미닫힘 0, id 중복 0. SVG 24개 XML 파싱 오류 0. check_terms 누락: 개념편 1(LAN — "NT LAN Manager" 안의 오탐), 문제편 2(취약점 — 공식 가이드 이름 안의 첫 등장, LAN 오탐). --parens 잇댐 0·겹침 0(문제편 빈칸 1은 "( ① )" 빈칸 표시). --splits 0.
확인 필요: 아래 "확인 필요" 절(12건).
다음 사람에게: 개념편이 141KB로 실기편 기준(60~120KB)을 넘는다. 약 40KB가 SVG 마크업이라 본문은 기준 안쪽이지만, 줄여야 하면 7절(DB)과 6절 "그 밖의 보안 옵션" 표를 K14·K01로 넘기는 것이 후보. 그림 K5-14~K5-24는 렌더 대신 좌표 검산만 했으므로 QA에서 렌더 확인이 필요하다.

## 완료 지점
- 개념편 1~9절, 문제편 30문제, 검사 전부 완료. 남은 일 없음(아래 확인 필요·렌더 확인은 QA·검수 몫).

## 진행 중 사건
- 세션 도중 scratchpad가 사라졌다는 환경 통지가 와서 이후 임시 파일을 만들지 않았다. K5-1~K5-13은 rsvg 렌더로 겹침 확인·수정(K5-4·K5-7·K5-13 수정). K5-14~K5-24는 메모리 안 스크립트로 글자 폭 추정·상자 넘침·글자 겹침만 검산(K5-15 겹침 1건 수정). 추정 검사에서 K5-2·K5-11 하단 문구가 넘침으로 잡혔으나 렌더로 정상 확인한 그림이다.
- 코디네이터 추가 지시(p4-law-check.md 기준 2026판 값·판 표시) 반영: 머리 "기준: KISA 「2026 …상세가이드」 Windows 서버 64항목(W-01~W-64)", 최근 암호 기억 4개 이상(W-09), 잠금 기간·초기화 60분 이상(W-08), W-01 양호 문구(이름 변경 또는 강화된 비밀번호), W-36(30분), W-40 감사 권고, W-42(10,240KB, 90일), W-47(10분, 해제 시 암호), W-56(15분), W-59. 그에 따라 net accounts 예의 30/30을 취약으로 판정했다.
- 항목 번호는 p4-law-check.md에서 한 항목에 한 번호로 확인된 것만 썼다. 여러 항목을 한 행에 묶은 매핑(W-07/12/51, W-16/17/20, W-44/46/52, W-48/50)은 순서 대응이 명시되지 않아 번호를 쓰지 않았다.

## 확인 필요
1. 감사 정책 권고(계정 로그온·로그온·권한 사용·정책 변경 성공/실패, 계정 관리·DS 액세스 실패) — p4 검수자가 "PDF 236쪽 눈 확인" 단서를 달았다. C 5절 감사 정책 문단, C 9절 표, P23, P28.
2. P28 (3) 판정: `retention: false`(필요한 경우 덮어쓰기)를 가이드 "90일 이후 이벤트 덮어씀"과 다르다고 취약 판정. 가이드 판단 문구가 보존 방법까지 요구하는지 원문 확인 — P28 해설, C 5절.
3. RDP 암호화 수준(MinEncryptionLevel)의 가이드 양호 기준 수준 — C 3절에 "1(낮음)은 취약, 가이드가 요구하는 수준 이상"으로만 씀.
4. SynAttackProtect가 비스타·서버 2008 이후 TCP/IP 스택에서 쓰이지 않는다는 서술(공급사 문서 기억 근거, "알려져 있다"로 완화) — C 6절 .deep.
5. 보안 로그 channelAccess SDDL 예 `(A;;0xf0005;;;SY)(A;;0x5;;;BA)(A;;0x1;;;S-1-5-32-573)` — C 5절 wevtutil 출력(기억 근거).
6. `C:\Windows\System32\winevt\Logs` 기본 ACL의 `NT SERVICE\EventLog` 항목 — C 5절 icacls 출력(기억 근거, Everyone 줄은 취약 예시로 추가한 것).
7. 원격 로그 접근 항목의 대상 경로(`%SystemRoot%\System32\config`, `…\LogFiles`) — C 5절(2021판 기억 근거).
8. DB 관리 분야(SQL Server Windows 인증 모드)가 2026판 64항목에 있는지 — C 7절, 그림 K5-2.
9. 2026판의 분야 구성(계정·서비스·패치·로그·보안 관리) 이름 — 그림 K5-2(캡션에 "판에 따라 다르다" 단서).
10. `secedit /export /mergedpolicy` 옵션 — C 1절.
11. Get-HotFix가 응용 프로그램 업데이트를 다 보여 주지 않는다는 서술 — C 4절.
12. PrintNightmare(CVE-2021-34527), HiveNightmare(CVE-2021-36934)의 CVE 번호와 조치 명령(`icacls … /inheritance:e`, `vssadmin delete shadows`) — C 3·6절, P17·P22·P29(기억 근거, 확신 높음).

## 필기 정정 후보
- 없음(s14 기준값 보완은 p4-law-check.md B절이 이미 다룬다).

## GLOSSARY 추가 후보
- 기본 공유 / Administrative Share / 이칭: 관리 목적 공유 / k05
- 감사 정책 / Audit Policy / k05
- 로컬 보안 정책 / Local Security Policy / k05
- 네트워크 수준 인증 / Network Level Authentication / NLA / k05
- CredSSP / Credential Security Support Provider / CredSSP / k05
- 세분화된 암호 정책 / Fine-Grained Password Policy (PSO, Password Settings Object) / k05
- SDDL / Security Descriptor Definition Language / SDDL / k05
- 동적 업데이트(DNS) / Dynamic Update / k05
- 예약 작업 / Scheduled Task / k05
- 자동 로그온 / Automatic Logon (AutoAdminLogon) / k05
- NetBIOS / Network Basic Input/Output System / NetBIOS / k05
- UBR / Update Build Revision / UBR / k05
- 원격 레지스트리 / Remote Registry / k05
- 패스워드 스프레이(이미 있으면 생략) / Password Spraying / k05
- KISA 표제어의 원어 칸은 그대로 사용(Korea Internet & Security Agency).
