상태: 완료
담당 파일: book/silgi/concepts/k01-windows-ops.html, book/silgi/problems/k01-windows-ops-problems.html (검수만, 원고 미수정)
한 일: k01-write.md 확인 필요 8항목 + 필기 정정 후보 1건 판정(Microsoft Learn 원문 7건 대조), 개념편 1~13절 명령·출력·이벤트 ID·레지스트리 경로·그림 23개 글자, 문제편 28문제 모범답안·채점 기준 대조. 지적 오류 0 · 부정확 3 · 보완 11 · 의견 5.
검사 결과: 명령 구문·옵션·이벤트 ID·레지스트리 경로·상태 코드·Base64 예시·시각 환산에서 틀린 값은 찾지 못함. 정답이 바뀌는 문제 없음. 고칠 곳은 WMIC 버전 상태, 사례 정합성 2곳, 조건 누락 몇 곳.
확인 필요: 한글 하위 범주 이름 2개(원문 한글 페이지 없음, 기억 근거), 작업 스케줄러 Operational 로그 기본 비활성(기억 근거), 7045의 Service Name이 표시 이름이라는 점(기억 근거), sc 최근 빌드의 공백 허용 여부(기억 근거). 실기 한글판 실기기에서 한 번 확인 권장.
다음 사람에게: 필기 s14의 WMIC 문장은 현행 원문과 일치하므로 고치지 않는다(집필자의 "정정 후보" 기각). 아래 부정확 3건만 반영하면 통과 가능. 사례 타임라인을 고칠 때는 2·6·7·8·9·12절 시각을 함께 맞춘다.

---

## A. k01-write.md "확인 필요" 판정

| 항목 | 판정 | 근거 |
|---|---|---|
| 보안 로그는 관리자와 Event Log Readers만 읽는다 (개념 1절 L69, 문제 17) | 대체로 맞음, 보완 1건(아래 B-4) | MS Learn "Active Directory Security Groups": Event Log Readers(S-1-5-32-573) "Members of this group can read event logs from local computers". 보안 채널 기본 SDDL `O:BAG:SYD:(A;;0xf0005;;;SY)(A;;0x5;;;BA)(A;;0x1;;;S-1-5-32-573)`은 원문 페이지에서 직접 확인 못 함(기억 근거) — 단 k05 L906·L917이 같은 SDDL을 싣고 있어 장 사이 일치 |
| WMIC 버전별 상태 (개념 1절 L75) | 부정확 — 현행 값으로 확정 가능(아래 B-1) | MS Learn "Deprecated features in the Windows client"(2026-12-02 갱신), "Features and functionality removed in Windows client": 21H1 폐기 공지 → 윈도우 11 22H2·23H2는 FoD로 기본 설치 → **[Update - August 2026] 윈도우 11 24H2 이상에서 제거, FoD로도 제공 안 함** |
| icacls /save → /restore는 저장한 폴더의 부모에서 (개념 4절 L550) | 맞음 | MS Learn icacls 예시: `icacls c:\windows\* /save aclfile /t` ↔ `icacls c:\windows\ /restore aclfile`. 저장 파일에는 지정한 이름부터의 상대 경로가 들어가므로 `D:\Share`를 저장했으면 `D:\`에서 복원 |
| 그룹 정책 설정의 한글 이름 (개념 9절 L1265) | 맞음 | MS Learn(ko-kr) "명령줄 프로세스 감사": 설정 이름 「프로세스 생성 이벤트에 명령줄 포함」, 경로 관리 템플릿\시스템\프로세스 만들기 감사, 하위 범주 한글 이름 「프로세스 만들기 감사」. 원고 표기 그대로 둬도 됨(보완 B-12) |
| 고급 감사 하위 범주 한글 이름 「보안 시스템 확장」「기타 개체 액세스 이벤트」 (개념 6·7절 캡션, 문제 11·26) | 미확인(기억 근거로는 맞음) | 해당 MS Learn 페이지는 한글판이 없어 영문으로만 열림. 하위 범주와 이벤트 대응(4697 ↔ Security System Extension, 4698 ↔ Other Object Access Events)은 원문 확인. 한글 이름은 영문 병기 권고(B-11) |
| fc 출력의 파일 이름 대소문자 (개념 5절 L695~699) | 맞음(기억 근거) | fc는 둘째 파일 이름을 대문자로 표시하는 동작이 있고 원고가 그대로 재현. 본문이 "단순화"를 밝혔으므로 그대로 둠 |
| 점검 기준 판을 K05로 넘김 | 문제없음 | k05가 2026판 W-01~W-64를 명시. k01 L1374의 "8자 이상, 임계값 5 이하"는 k05·s14와 일치 |
| 분량 138KB | 검수 범위 밖(메인 판단). 줄일 후보: 1절 .deep(Get-WmiObject), 6절 .deep(SDDL)은 유지 가치 있음. 삭제 권고 없음 |

필기 정정 후보(s14 8절 L1697 "WMIC는 … 윈도우 11 24H2 이상에서는 제거되었으므로", s14 문제편 L816 "윈도우 11 24H2 이상에서 제거되었다"): **기각. 현행 원문과 일치하므로 고치지 않는다.** 집필자가 기억한 "24H2 기본 비활성"은 2024년 1월 공지 내용이고 2026년 8월 갱신으로 대체됐다. 같은 표현이 있는 다른 위치: book/pilgi/vol1-summary/s14-windows-security.html(24H2 언급 있음 — 문장이 같은 취지면 유지).

## B. 지적

### 부정확

1. [심각도: 부정확] 개념 1절 L75 "최신 윈도우 11에서는 기본으로 설치되지 않거나 제거되었다", 그림 K01-2(L78 상자 "폐기·제거"), 13절 L1485 — 버전을 흐려 써서 필기 s14(24H2 이상 제거)와 서술 수준이 다르다 — 수정안: "윈도우 10 21H1에서 폐기(deprecated)가 공지되었고, 윈도우 11 22H2·23H2에서는 주문형 기능(FoD, Feature on Demand)으로 남아 있다가 24H2 이상에서는 제거되었다(FoD로도 제공되지 않는다)." 윈도우 서버 쪽 상태는 원문에서 확인하지 못했으므로 쓰지 않는다 — 근거: MS Learn Deprecated features / Removed features(2026-08 갱신).

2. [심각도: 부정확] 개념 9절 L1172~1187(Get-WinEvent로 Security에서 최근 24시간 4625 312건, 02:11:56~58 이벤트 출력)과 L1167~1168 — 같은 사례에서 02:31에 1102로 보안 로그가 지워졌고 그림 K01-21 캡션(L1259)이 "1102 이전 이벤트는 SIEM 사본에서 복원"이라고 했으므로, 서버의 Security 로그를 직접 조회해서는 이 출력이 나올 수 없다 — 수정안(택일): (가) 이 절 명령 예시 앞에 "아래 조회는 로그가 지워지기 전에 내보낸 사본·원격 사본(.evtx)을 대상으로 한 것이다"를 넣고 Get-WinEvent 예시를 `-FilterHashtable @{Path='C:\ir\SRV01-Security.evtx'; Id=4625}`로 바꾼다(FilterHashtable의 Path 키로 파일 조회 가능, StartTime 조건은 그대로 사용 가능). (나) 조회 예시를 사례와 분리해 "다른 서버" 출력으로 밝힌다. 12절 L1460의 "4625가 312회"는 그대로 둬도 된다 — 근거: 원고 내부 모순(L1259 ↔ L1172).

3. [심각도: 부정확] 개념 3절 L363~372(Get-LocalUser 출력)·그림 K01-6 — 프롬프트와 컴퓨터 SID(S-1-5-21-3874928736-367528774-1298825141)·kim(1001)이 2절·whoami 예시와 같은 SRV01인데 계정 구성이 다르다(2절: Administrator·Guest·helpdesk·kim·opsadmin, 3절: srvop(500)·visitor(501)·Administrator(1004)·kim, opsadmin·helpdesk 없음). 11절 L1381 `NewAdministratorName = "Administrator"`(이름 미변경, 취약 판정)와도 충돌한다 — 수정안: 3절 출력 앞에 "다른 서버(SRV02)의 출력이다"를 넣고 SID 가운데 세 묶음을 다른 값으로 바꾼다. kim의 RID도 겹치지 않게 바꾸거나 그대로 두되 서버가 다름을 밝힌다 — 근거: 원고 내부 불일치. 독자가 "같은 서버에서 RID 500 이름이 바뀌었는가"를 두고 혼동한다.

### 보완

4. [심각도: 보완] 개념 1절 L69 "보안 로그는 관리자와 Event Log Readers 그룹만 읽는다", 문제 17 모범답안·채점 기준 ③ — SYSTEM이 빠졌고 "읽는다"가 기본 접근 권한이라는 점이 드러나지 않는다 — 수정안: "보안 로그의 기본 접근 권한은 SYSTEM, Administrators, Event Log Readers 그룹에만 있다." 문제 17은 고칠 필요 없음(취지 동일) — 근거: 보안 채널 기본 SDDL(k05 L906과 동일).

5. [심각도: 보완] 개념 1절 L67 "관리자 그룹 계정으로 로그온해도 UAC가 켜져 있으면 보통 창은 … 필터링된 토큰" — 기본 제공 Administrator(RID 500)는 기본 설정에서 관리자 승인 모드 대상이 아니어서 전체 토큰으로 실행된다. 실기에서 "왜 Administrator로는 되는데 다른 관리자 계정으로는 안 되는가"로 나올 수 있다 — 수정안: 한 문장 추가 "기본 제공 Administrator 계정은 기본값에서 예외다(보안 옵션 「사용자 계정 컨트롤: 기본 제공 관리자 계정에 대한 관리자 승인 모드」가 사용 안 함)." 필기 s14 8절에 이미 있으면 링크만 — 근거: UAC 보안 옵션 기본값(기억 근거).

6. [심각도: 보완] 개념 6절 L908~916 이벤트 7045 예시 — `Service Name: Windows Update Helper`로 표시 이름이 나오는데 설명이 없다. 같은 사건을 그림 K01-21(L1248)은 "7045 WinUpdSvc 설치"라고 적어 독자가 어느 쪽이 맞는지 알 수 없다 — 수정안: L916에 "7045의 Service Name에는 표시 이름(DisplayName)이 들어가고, 보안 로그 4697의 Service Name에는 서비스 이름이 들어간다. 7045를 서비스 이름으로 검색하면 놓칠 수 있으므로 Service File Name(경로)으로 찾는다."를 추가하고, K01-21의 해당 줄을 "7045 서비스 설치(winupd.exe)"처럼 경로 기준으로 바꾼다 — 근거: 4697 필드 설명은 MS Learn event-4697에서 확인("the name of installed service", 예시 AppHostSvc). 7045가 표시 이름을 싣는다는 점은 기억 근거 — 실기기 확인 뒤 반영.

7. [심각도: 보완] 개념 7절 그림 K01-16 캡션(L996), 13절 L1492, 문제 23 모범답안 "(3) … 작업 스케줄러 운영 로그 106이 남는다" — Microsoft-Windows-TaskScheduler/Operational 채널은 최근 윈도우 서버에서 기본으로 꺼져 있어(작업 스케줄러의 "모든 작업 기록 사용"을 켜야 함) 106·200·201이 무조건 남는 것처럼 읽히면 틀린 진술이 된다 — 수정안: 캡션과 문제 23 답안에 "(작업 기록을 사용하도록 켠 경우)"를 붙인다. 채점 기준은 변동 없음 — 근거: 기억 근거(미확인). 확인 명령 `wevtutil gl Microsoft-Windows-TaskScheduler/Operational`의 enabled 값.

8. [심각도: 보완] 개념 3절 L299~331 whoami /all 출력 — 실제 출력에는 NT AUTHORITY\Local account and member of Administrators group(S-1-5-114, deny only), NT AUTHORITY\Local account(S-1-5-113), CONSOLE LOGON, This Organization, LOCAL, NTLM Authentication 줄이 더 있다. 다른 출력에는 "(일부 생략)"을 달았는데 여기는 없다 — 수정안: GROUP INFORMATION 끝에 "(일부 그룹 생략)" 한 줄. 여유가 있으면 S-1-5-114 줄 하나를 남기는 편이 "deny only" 설명에 도움이 된다 — 근거: 실제 whoami 출력 형식(기억 근거), 문제 03은 이미 "(일부 생략)" 표기.

9. [심각도: 보완] 개념 9절 L1270·L1275·L1492 "시스템 로그를 지우면 시스템 로그에 104" — 104(원본 Microsoft-Windows-Eventlog)는 보안 로그 이외의 로그(Application 등)를 지워도 시스템 로그에 남는다 — 수정안: "보안 로그 삭제는 보안 로그 1102, 그 밖의 로그(시스템·응용 프로그램 등) 삭제는 시스템 로그 104" — 근거: 이벤트 104 "The <채널> log file was cleared"(기억 근거).

10. [심각도: 보완] 개념 12절 그림 K01-23·표(L1444~1452) — 초동 점검 순서에 공유 확인(net share, net use)이 없다. 기준표 SECTION 01·03에서 공유(C$·ADMIN$·IPC$)는 k05가 다루므로(net share 11회) 본문 추가는 필요 없고, ① 연결·세션 줄에 `net share`를 넣고 "공유 판정은 K05"로 가리키는 정도 — 근거: 실기 범위 기준표 SECTION 03, k05와의 분담.

11. [심각도: 보완] 개념 6절 그림 K01-15 캡션(L903), 7절 K01-16 캡션(L996), 문제 11 해설, 문제 26 (3) — 한글 하위 범주 이름만 적혀 있다. 본문 auditpol 출력(L1297, L1310)은 영문이라 독자가 둘을 이어 보기 어렵고, 한글 이름은 이번 검수에서 원문 확인을 못 했다 — 수정안: 첫 등장에 「보안 시스템 확장(Security System Extension)」, 「기타 개체 액세스 이벤트(Other Object Access Events)」로 병기 — 근거: MS Learn audit-security-system-extension, audit-other-object-access-events(영문만 제공).

12. [심각도: 보완] 개념 9절 L1265 — 「Process Creation」의 한글 이름과 정책 경로가 없다 — 수정안: "감사 정책의 「Process Creation」(프로세스 만들기 감사, 범주: 세부 추적)", 명령줄 설정 경로 "컴퓨터 구성 → 관리 템플릿 → 시스템 → 프로세스 만들기 감사" — 근거: MS Learn(ko-kr) 명령줄 프로세스 감사.

13. [심각도: 보완] 문제 24 채점 기준 — 문제는 "문제점 세 가지"인데 출력에서 뽑을 수 있는 것은 넷이다(Guest 활성, backup01 미승인 관리자, backup01 암호 만료 없음, 기본 관리자 이름 미변경). 모범답안은 둘째·셋째를 ②로 묶었지만 수험자가 따로 세면 정답 조합이 갈린다 — 수정안: 채점 기준에 "backup01의 암호 만료 없음을 별개 문제점으로 쓰고 나머지 둘을 맞힌 답도 세 가지로 인정한다. 단 backup01의 관리자 그룹 소속을 놓치면 최대 70%"를 추가. 또는 발문을 "문제점을 모두 찾아"로 바꾼다 — 근거: 정답 유일성.

14. [심각도: 보완] 문제 13 (나) 발문 "PID 대신 실행 파일 이름까지" — -b는 PID를 대체하지 않는다(-o와 함께 쓰면 둘 다 나온다) — 수정안: "연결을 만든 실행 파일 이름을 함께 보여 주게 하는" — 근거: netstat 옵션 정의(개념 8절 L1111과 일치시킴).

### 의견(확신 낮음, 반영은 선택)

- 개념 6절 L849·L936, 문제 10 채점 기준 "start=disabled … 실제로 구문 오류가 난다" — MS Learn sc.exe config는 "A space is required … If the space is omitted, the operation fails"로 원고와 일치한다. 다만 최근 빌드의 sc.exe는 공백 없이도 받아들이는 것으로 기억한다(미확인). "실제로 구문 오류가 난다"를 "공식 문서 기준으로 실패한다(버전에 따라 받아들이기도 하지만 답안은 공백을 둔다)"로 누그러뜨리면 실기기에서 해 본 독자의 반론을 피한다. k05 L546도 같은 표현.
- 개념 3절 L334 "RID 1001(직접 만든 첫 계정)" — 첫 생성 계정의 RID가 1000인지 1001인지는 판·설치 방식에 따라 다르다. 괄호를 "사람이 만든 계정"으로 바꾸는 편이 안전하다.
- 개념 9절 L1266 스크립트 블록 로깅 — Windows PowerShell 5.x는 정책을 켜지 않아도 의심스러운 스크립트 블록을 경고 수준 4104로 남긴다. "켜면 … 남는다"에 "켜지 않아도 일부 의심 블록은 남는다"를 덧붙일지는 분량과 저울질.
- 개념 9절 L1159 `Limit-EventLog` — Windows PowerShell 5.1 전용이다(PowerShell 7에는 없음). 1절 .deep이 Get-WmiObject에 같은 주의를 달았으므로 맞추려면 주석 한마디.
- MS Learn icacls 문서의 매개변수 표는 `/inheritancelevel: e | d | r`로 적혀 있으나 실제 도구 도움말과 통용 표기는 `/inheritance:e|d|r`이다. 원고 표기(/inheritance)를 유지한다. 누가 문서를 근거로 고치자고 하면 받지 않는다.

## C. 대조해 이상 없던 것(재검수 불필요)

- 명령 구문: net user /active:no, net localgroup /add·/delete, whoami /all, icacls /grant·/grant:r·/deny·/remove[:g|:d]·/inheritance·/setowner·/save·/restore·/reset·/T·/C, takeown /f /a /r, reg query·add·delete·export·/reg:32·64, sc query·qc·config·create·delete·sdshow, schtasks /query /fo LIST /v·/create·/change /disable·/delete, netstat -ano·-b·-p, tasklist /svc /fi, taskkill /pid /f /t, wevtutil gl·sl /ms·qe /q /c /rd /f·epl·cl·el, auditpol /get·/set·/backup, secedit /export /cfg /areas, gpresult /r /scope, Get-HotFix 열 이름.
- 수치: 잘 알려진 SID·RID(500·501·503·502·512, S-1-5-32-544·545·573, S-1-16-8192·12288), 필터링된 토큰의 특권 5개, sc Start 값 0~4, 보안 로그 기본 20971520바이트 = 20 MB, 1073741824 = 1 GB, WinRM 5985·5986, DCOM 135.
- 이벤트: 4624·4625·4672·4688·4697·4698·4720·4732·4740·4663·1100·1102·7045·7036·4104, Keywords 0x8010…(실패)·0x8020…(성공), Status 0xC000006D, SubStatus 0xC000006A·0xC0000064·0xC0000234, 로그온 유형 3·10.
- 계산: UTC 2026-12-06T17:11:57Z → KST 12-07 02:11:57. Base64 SQBFAFgAIAAoAE4AZQB3AC0ATwBiAGoA = UTF-16LE "IEX (New-Obj"(직접 재계산).
- 레지스트리: Winlogon Userinit·Shell, Lsa의 RestrictAnonymous·LmCompatibilityLevel·NoLMHash·LimitBlankPasswordUse·RunAsPPL, LanmanServer\Parameters AutoShareServer·AutoShareWks, Policies\System EnableLUA, Terminal Server fDenyTSConnections, Run·WOW6432Node.
- 사례: HiveNightmare(CVE-2021-36934) 권한·조치 명령, 따옴표 없는 경로의 탐색 순서(문제 19 포함), SDDL 서비스 권한 글자(DC·RP·WP·WD·WO), 빈 DACL과 NULL DACL(문제 07).
- 문제편: 28문제 모범답안·빠른 정답표 일치, 난이도 하 7·중 15·상 6. 문제 27의 잠금 추론(존재하지 않는 계정은 잠기지 않음)과 문제 28의 다섯 항목 모두 개념편과 일치.

## D. 다른 장과 걸리는 사실

- WMIC 제거 버전: 필기 s14 concept L1697, s14 problems L816, vol1-summary s14 — 현행 원문과 일치(수정 불필요). k01만 B-1대로 맞추면 세 곳이 같아진다.
- 보안 로그 접근 권한: k05 L906·L917과 일치.
- sc start= 공백: k05 L546 — 의견 항목을 반영하면 함께 맞춘다.
- GLOSSARY 추가 후보 18건(k01-write.md)은 이번 검수 대상이 아니다(GLOSSARY 확정 작업에서 판정).
