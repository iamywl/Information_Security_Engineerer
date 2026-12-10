상태: 완료
담당 파일: book/silgi/concepts/k01-windows-ops.html, book/silgi/problems/k01-windows-ops-problems.html
한 일: 개념(실습)편 신규 13절(약 138KB, 그림 23개 K01-1~23, .deep 4개, 절마다 명령·출력 → 줄 단위 해설 → 판정·조치 → 답안 쓰는 법 .tip → .trap). 문제편 28문제(단답 16, 서술 7, 실무 5; 난이도 하 7·중 15·상 6, 빈출 10), 전 문제 모범답안·채점 기준·해설·관련 개념, 빠른 정답표. 필기 SECTION 14(3·5·6·8·9·11·12·13절)·SECTION 17로 링크해 원리 중복을 피함.
검사 결과: 두 파일 태그 짝 이상 없음, SVG 23개 XML 파싱 통과, id 중복 없음, style 속성·fill/stroke 직접 지정 없음. check_terms: 문제편 누락 0, 개념편 누락 1(LAN — "NTLM(NT LAN Manager)" 안의 LAN을 잡는 오탐). --parens 잇댐 0·겹침 0(수식 분류 8건은 (OI)(CI) 같은 icacls 표기), --splits 0. 그림 렌더: K01-1~12는 rsvg-convert로 렌더해 겹침을 고침(그림 3·4·6·9 수정). K01-13~23은 작업 중 scratchpad를 더 쓰지 말라는 환경 통지가 와서 렌더하지 못하고, 글자 폭 추정 스크립트로 상자 넘침만 검사(그림 16 한 곳 수정). qa-checker가 13~23을 렌더 확인해 주기 바람.
확인 필요:
- 분량: 개념편 약 138KB로 실기 기준 상한 120KB 초과(그림 23개 포함). 줄이지 않고 둠 — 메인 판단 필요.
- "보안 로그는 관리자와 Event Log Readers 그룹만 읽는다" — 개념편 1절, 문제편 17번(Security 채널 기본 접근 권한의 Event Log Readers 포함 여부).
- WMIC 상태: 개념편은 "폐기, 최신 윈도우 11에서는 기본 미설치 또는 제거"로만 씀. 정확한 버전별 상태(24H2 기본 비활성, 이후 제거) 미확인.
- icacls /save 파일을 /restore할 때 "저장한 폴더의 부모에서 실행" — 개념편 4절 소유권과 백업.
- 그룹 정책 설정 이름은 영문 「Include command line in process creation events」로만 적음(한글 UI 이름 미확인) — 개념편 9절.
- 고급 감사 하위 범주의 한글 이름(「보안 시스템 확장」「기타 개체 액세스 이벤트」) — 개념편 6·7절 그림 캡션, 문제편 11·26번.
- fc 출력의 파일 이름 대소문자 표시 — 개념편 5절(본문에 "출력 형식은 단순화" 명시).
- 점검 기준 판(KISA 상세가이드 연도)은 이 장에서 밝히지 않고 K05로 넘김.
필기 정정 후보: s14 8절 "WMIC는 … 윈도우 11 24H2 이상에서는 제거되었으므로" — 24H2에서는 기본 비활성(선택적 기능)이고 제거는 그 이후로 알려져 있음, 확인 뒤 "폐기되어 최신 버전에서 기본 제공되지 않는다" 수준으로 완화 권고.
GLOSSARY 추가 후보: 서비스 제어 관리자(Service Control Manager, SCM) / 예약 작업(Scheduled Task) / 감사 정책(Audit Policy) / ACE(Access Control Entry, 접근통제 항목) / 보안 서술자(Security Descriptor) / 하이브(Hive) / WMIC(WMI Command-line) / CIM(Common Information Model) / WinRM(Windows Remote Management) / DCOM(Distributed COM) / SDDL(Security Descriptor Definition Language) / 따옴표 없는 서비스 경로(Unquoted Service Path) / 약한 서비스 권한(Weak Service Permissions) / 스크립트 블록 로깅(Script Block Logging) / 윈도우 이벤트 전달(WEF, Windows Event Forwarding) / 특권(Privilege) / 레지스트리 리디렉션(Registry Redirection) / 로그온 유형(Logon Type).
다음 사람에게: 그림 번호 체계는 "그림 K01-n"(문제편은 문제에 그림 없음, 쓰게 되면 K01-Pn). book-head는 "실기편 개념(실습) · PART 1 시스템 · K01", "실기편 문제 · PART 1 시스템 · K01". 다른 실기 장과 형식을 맞출지 메인이 정하면 sed로 바꿀 수 있다. 사례(helpdesk 계정, WinUpdSvc 서비스, UpdateCheck 예약 작업, 타임라인 02:03~02:31)는 2·6·7·8·9·12절에 걸쳐 이어지므로 한 곳을 고치면 나머지 시각·이름도 맞춘다. K05(윈도우 취약점 점검)에 판정 기준 전체를 넘겼으므로 K05 작가는 이 장 11절과 중복되지 않게 링크만 하면 된다.
