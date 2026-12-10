상태: 완료

# K01 학생 검토 반영 (P5)

입력: reports/k01-student.md (지적 20건)
담당 파일: silgi/concepts/k01-windows-ops.html (142→150KB), silgi/problems/k01-windows-ops-problems.html (65→75KB)
원본 사본: scratchpad/k01-student-fix/ (비교용)

## 지적별 반영 결과

| # | 지적 | 결과 | 내용 |
|---|---|---|---|
| 1 | 그림 K01-1 캡션 vs PowerShell `sc` 함정 | 반영 | 캡션에 "단, Windows PowerShell 5.1에서 sc는 별칭이므로 sc.exe로 — 이 절 끝의 함정" 추가 |
| 2 | 1절에서 필터링된 토큰·거부 전용을 먼저 씀, 67행 과밀 | 반영 | 1절 UAC 문단을 정의 한 줄(토큰 = 신분증, 필터링 = 관리자 권한을 뺀 것, deny only의 뜻)과 3절 링크로 줄임. RID 500·관리자 승인 모드 예외 문단은 3절 RID 판정 뒤로 옮기고 SRV02 srvop 예와 이음. 1절 tip의 "거부 전용"에 (deny only, 3절 링크) 추가. RID의 첫 등장(2절 DefaultAccount)에 원어 병기 이동 |
| 3 | AD 풀이 없음 | 반영 | "액티브 디렉터리(AD, Active Directory)" (GLOSSARY 주표기) |
| 4 | net accounts 출력 없음 | 반영 | 11절에 net accounts 출력 6줄 + 해설(Maximum password age 42 → 계정의 Never는 계정 플래그 탓). 2절 trap에서 11절로 링크 |
| 5 | lsass 풀이 없음 | 반영 | 3절 trap에 "lsass.exe(로그온한 사용자의 자격 증명을 메모리에 들고 있는 LSA 프로세스)" |
| 6 | krbtgt 풀이 없음 | 반영 | 그림 K01-6 캡션에 "(Kerberos 티켓에 서명하는 키를 가진 내장 계정)" |
| 7 | LSA 보호가 무엇을 막는지 없음 | 반영 | 5절 steps 4에 한 문장 정의(lsass를 보호된 프로세스로 실행해 메모리 읽기·코드 주입 차단, 꺼지면 자격 증명 덤프가 쉬워짐) |
| 8 | SRM 풀이 없음 | 반영 | 그림 K01-19 캡션에 SRM(Security Reference Monitor, 보안 참조 모니터) 풀이, SCM은 6절 링크 |
| 9 | 1102 사례가 그림 21보다 먼저 | 반영 | 주석에 "(전체 흐름은 아래 그림 K01-21)" |
| 10 | 그림 15와 21의 4672 위치 불일치 | 반영 | 실제 동작(관리자급 계정은 로그온마다 4624+4672)에 맞춰 그림 21의 02:13·02:20 유형 10 줄에 "+ 4672" 추가, 그림 15·21 캡션에 같은 설명. 문제 27 표의 01:11:02 유형 10 줄도 "4624, 4672"로 맞추고 모범답안 ④에 반영(점수 변화 없음). 그림 21 렌더 확인(겹침 없음) |
| 11 | 메모리 확보 수단이 없음 | 반영 | 8절 trap에 ProcDump(`procdump -ma PID`), 작업 관리자 덤프, 전체 메모리는 수집 도구(PART 4) 한 줄. 문제 26 해설에도 같은 예 |
| 12 | systeminfo 본문 예 없음 | 반영 | 11절 코드에 `systeminfo | findstr /i "KB"` 출력 + steps에 설명(설치 날짜는 안 나옴) |
| 13 | 11절 동기 약함 | 반영 | 11절 `.motive` 추가: 사례 서버의 LockoutBadCount = 0 → 312회 실패에도 잠기지 않음 → 12절 조치 "계정 잠금 임계값 설정" |
| 14 | 문제 27이 개념편 밖 코드·잠금 동작에 기댐 | 반영 | 9절에 4625 실패 코드 표(0xc0000064 없는 계정, 0xc000006a 패스워드 틀림, 0xc0000234 잠김, 0xc0000072 비활성)와 "계정 잠금과 실패 코드" 문단(존재하는 계정만 셈, 4740, 이후 0xc0000234, 이름 추측·스프레이에 약함, RID 500 예외는 버전마다 다름). 10절 steps에 4740은 User Account Management에 남음 추가. 13절 정리에 4740·코드 추가 |
| 15 | 문제 23의 "Run 등록은 기본 기록 없음"이 개념편에 없음 | 반영 | 5절 "기준선과 비교" 앞에 `.motive`: Run 등록은 기본 설정에서 이벤트 없음, 4657은 Registry 하위 범주 + 키 SACL이 둘 다 있어야 남음, 그래서 기준선 비교가 주된 방법 |
| 16 | 03 (나) 자기 답 노출 | 반영 | (나)를 "관리자 권한 창에서 두 줄이 각각 어떻게 바뀌는가(Attributes 값, 레이블 이름과 SID)"로 변경. 채점 1+1+1점 |
| 17 | 28이 개념편 출력의 받아쓰기 | 반영 | 전면 재작성: Special Logon(4672)·Security Group Management(4732) No Auditing을 양호한 줄(Logon S&F, Process Creation, UAM S&F) 사이에서 가려내기 + 4688의 빈 Process Command Line과 4104 부재 판단 + retention: true/autoBackup: false의 "가득 차면 기록 중단" 판단. 6+5+5 = 16점 |
| 18 | 같은 지식 중복 출제 | 반영 | q10(start= disabled, q18과 중복) → PowerShell 5.1 `sc` = Set-Content 함정. q25(3)((I) 상속, q05와 중복) → `/deny Everyone:(OI)(CI)F` 제안의 결과(거부 우선, 모두 차단, 허용 줄은 남음). q26(3)(7045 회상, q11과 중복) → 7045 XML의 UTC 시각을 한국 시각으로 환산 + 이어서 볼 4624·4672/4697. q28의 7045·4697·4720 재출제 제거. q02(`/active:no`, q24 ①과 중복) → secedit 출력 판정 |
| 19 | 미출제 영역 | 반영 | reg query 해석과 `reg delete` /v 누락(q09 신규, 기존 값 형식 문제 대체), 부모 프로세스 판정 w3wp → cmd(q16 (나) 추가), UTC 환산(q26(3)), 4104·명령줄 정책(q28(2)), secedit·net accounts·gpresult(q02), PowerShell sc 함정(q10). 남은 미출제: whoami /priv Disabled 특권, 서비스 실행 계정 종류, schtasks -enc 디코딩, wevtutil XPath 작성(다음 개편 후보) |
| 20 | 의심: retention true + autoBackup true = 보관? | 보류(현행 유지) | 현행 서술이 맞다. 그룹 정책 「가득 차면 로그 자동 백업」은 「이벤트 유지(덮어쓰지 않음)」가 사용일 때만 적용되고, 이벤트 뷰어의 "가득 차면 로그 보관"이 retention: true + autoBackup: true 조합이다. 대신 10절 steps에 `/rt:`·`/ab:` 옵션과 retention: true + autoBackup: false의 위험(기록 중단)을 보강 |

좋았던 것(사례 관통, 그림 14·8·9, pay.xlsx DENY 예, steps와 tip·trap 상자)은 모두 유지했다.

## 정정(검토 지적 외)
- 반영 중 10절 steps에 "Account Lockout Success → 잠긴 계정의 4625가 남는다"를 넣었다가 뺐다. 이 하위 범주의 4625는 실패 감사로 남는 것으로 알고 있어 Success만으로는 남는 것이 없을 수 있다. 원고에는 쓰지 않았다(아래 확인 필요).

## 문제편 배점·정답표
- 문항 수와 유형 그대로(단답 16, 서술 7, 실무 5 = 212점). 바꾼 문항의 채점 합: q02 1.5+1.5, q03 1+1+1, q09 1.5+(0.5+1), q10 1.5+1.5, q16 1.5+1.5, q25 6+5+(2+2+1), q26 4.5+7.5+(2+2), q28 6+5+(2+1+2). 모두 만점과 같음.
- 빠른 정답표 02·03·09·10·16·25·26·28 행 갱신(자리 이동 없음).
- 4지선다 답 배치 규칙은 실기라 해당 없음.

## 검사
- 태그 짝: 두 파일 오류 0. SVG XML 파싱: 23/23 통과. id 중복 0.
- 그림 렌더: K01-21(변경) rsvg로 확인, 글자 넘침·겹침 없음. K01-1·15·19는 캡션만 변경.
- check_terms.py: 개념편 누락 1(LAN, 기존부터 있던 "NT LAN Manager" 오검출), 문제편 0(보류 1 MIC, 기존). 원본 대비 새 누락 0.
- --parens: 잇댐 0·겹침 0. --splits: 0.

## 확인 필요
- 기본 제공 Administrator(RID 500)의 계정 잠금 적용 여부 — 원고는 "버전·업데이트마다 다르다"로만 씀(개념편 9절 "계정 잠금과 실패 코드" 문단).
- Audit Account Lockout 하위 범주가 Success 설정만으로 기록하는 이벤트가 있는지 — 원고에 쓰지 않음.
- net accounts 출력의 줄 이름·정렬(서버 2022 영문판): "Lockout threshold: Never" 표기 — 개념편 11절.
- PowerShell 5.1에서 `sc config … start= disabled`가 Set-Content로 해석될 때의 실제 오류 문구 — 문제 10은 오류 문구를 보여 주지 않고 "시작 유형이 그대로였다"로만 씀.

## GLOSSARY 추가 후보
- 보안 참조 모니터 / Security Reference Monitor / SRM — 지금은 "참조 모니터" 행의 원어풀이에만 있음. (스크립트 블록 로깅·패스워드 스프레이는 이미 있음)

## 다음 사람에게
- 미출제로 남은 것: whoami /priv의 Disabled 특권, 서비스 실행 계정(LocalService·NetworkService), schtasks -enc 디코딩, wevtutil XPath 작성.
- 문제 27은 개념편 9절의 코드 표와 잠금 문단만으로 풀린다. 문제 23은 5절 motive로 풀린다.
