# s16 시스템 공격: 검수 반영(fix)

상태: 완료
담당 파일: vol2-concepts/s16-system-attacks-concept.html(C), vol2-concepts/s16-system-attacks-problems.html(P), vol1-summary/s16-system-attacks.html(S)
입력: reports/s16-review.md(Opus 대체 검수, 지적 22 + 의견 4), reports/s16-qa.md

## 완료 지점
- 모두 끝났다. C·P·S 반영, 의견 4건 판단, qa 병기·괄호 지적 처리, 검사까지 마쳤다.

## 지적별 반영 결과

| 번호 | 지적 | 반영 |
|---|---|---|
| 1 | 카나리 위치 괄호 "SFP(리턴 주소)" | 반영. 7절 .trap 첫 항목을 "버퍼(지역 변수)와 SFP 사이에 둔다. 그래서 SFP·RET보다 먼저 깨진다"로 고쳤다. S 함정 1에도 "카나리는 버퍼와 SFP 사이"를 덧붙였다. |
| 2 | RELRO Partial/Full | 반영. C 보호 기법 표: th "RELRO(Relocation Read-Only)", 막는 것 "재배치 뒤 .got·.dynamic 등 읽기 전용(Partial, -z relro). Full(-z now 추가)은 시작 때 모든 함수 주소를 확정한 뒤 .got.plt까지 읽기 전용 → GOT 덮어쓰기 차단", 막지 못하는 것 "Partial에서는 .got.plt 덮어쓰기". 7절 .trap에 Partial/Full 구분 항목 추가. S 210 "Partial(-z relro)은 .got.plt가 쓰기 가능, Full(-z now 추가)이면 GOT 전체 읽기 전용". 원리는 .deep "GOT·PLT와 RELRO". |
| 3 | %d와 x86-64 인자 전달 | 반영. %d 행 "다음 인자 자리의 4바이트 정수를 10진수로 보여 줌". 표 아래 문단: x86-64(System V)는 정수 인자 6개를 rdi·rsi·rdx·rcx·r8·r9로 넘기고 rdi는 서식 문자열이므로 처음 다섯 %x·%p는 레지스터 값, 여섯 번째부터 스택. %d·%x는 8바이트 칸의 하위 4바이트, %p·%lx는 8바이트. 4절 motive의 "스택에서 값을 꺼낸다"도 "인자 자리(32비트 x86에서는 스택)"로 고쳤다. |
| 4 | 프롤로그 줄 번호 체계 혼재 | 반영. 코드 주석의 ①~⑤를 지웠고, 해설을 "push ebp·mov ebp, esp·sub esp 세 줄이 프롤로그(그림 16-3의 ③·④), leave·ret 두 줄이 에필로그", "본문 주석 줄(buf는 [ebp-0x40]부터):", "ret 줄:"처럼 명령 이름으로 가리키게 바꿨다. 그림 16-3 캡션은 그대로(그림 번호 체계와 맞음). |
| 5 | fs.protected_symlinks 가정 | 반영. 그림 16-17 캡션 끝 "fs.protected_symlinks = 0을 가정했다. 현행 주요 배포판은 대개 1이 기본값이라, 스티키 공용 디렉터리 안의 남의 링크는 root도 따라가지 못한다", 그림 16-18 캡션에 같은 가정 한 줄. 5절 표 시스템 설정 행에 "(대부분 배포판의 기본값)". S 레이스 표에도 "(대부분 배포판 기본값)". |
| 6 | 부속서 K·strlcpy | 반영(완화). 8절 motive: "strlcpy(BSD에서 시작했고 지금은 glibc 등 리눅스 환경에도 들어왔다)", "부속서 K는 구현이 선택할 수 있는 규정이라 glibc에는 없고 주로 마이크로소프트 C 런타임에서 쓴다". glibc 2.38·POSIX.1-2024라는 구체적 판·연도는 기억 근거라 쓰지 않았다. |
| 7 | 그림 16-11 청크 간격 | 반영. 캡션 "(8바이트 정렬을 쓰던 옛 glibc 32비트에서 16바이트씩 malloc한 경우로 단순화) … 실제 간격은 할당기 버전과 정렬 단위에 따라 다르다". "glibc 2.26 이후 16"은 쓰지 않았다. |
| 8 | 포맷 스트링 정의 | 반영. 4절 motive 뒤 "포맷 스트링 공격(Format String Attack)은 외부 입력이 printf 계열 함수의 서식 문자열 인자로 그대로 쓰일 때, 공격자가 넣은 서식 지정자로 스택과 임의 메모리를 읽거나(%x·%p·%s) 쓰는(%n) 공격이다" + "아래 설명과 그림은 32비트 x86(cdecl) 기준". |
| 9 | 루트킷 정의 | 반영. 6절 motive 뒤 한 문장 정의 + 이름의 뜻(root + kit) + "권한을 얻는 도구가 아니라 지키는 도구". 백도어 정의는 이미 6절 백도어 h3에 있어 중복하지 않았다. |
| 10 | 스택 카나리 정의·비유 순서 | 반영. motive에서 비유를 동작 설명 뒤("이름은 광산에서 가스를 먼저 알려 주던 카나리아에서 왔다")로 옮기고, motive 뒤에 정의 문장(검수 제안문)과 "StackGuard와 SSP는 이 기법을 구현한 컴파일러 확장의 이름" 추가. |
| 11 | RTL·ROP 정의 | 반영. 그림 16-31 앞에 두 정의 문장 + "둘 다 실행되는 코드는 원래 실행 권한이 있는 영역이라 DEP/NX에 걸리지 않는다". |
| 12 | UAF 원인·대책 | 반영. 3절 표 뒤 문단: 댕글링 포인터(Dangling Pointer) 정의, 같은 크기 청크 재사용 경향, 대책(NULL 대입, 스마트 포인터 등 소유권 설계, 할당기 검사). 이중 해제 대책도 한 문장. 표의 th를 "(Use-After-Free, UAF)"로. |
| 13 | 정수 오버플로·off-by-one 정의 | 반영. 2절 요소 표 뒤 문단: 오프 바이 원(off-by-one) 정의와 SFP 최하위 바이트 예, 정수 오버플로 정의와 malloc(n * 4), n = 0x40000001 → 0x1_0000_0004 → 4바이트 예(검산: 0x40000001 × 4 = 0x100000004, mod 2³² = 4). "정수 오버플로 자체는 메모리를 덮지 않고 원인이다". |
| 14 | 반환/리턴 주소 표기 | **GLOSSARY 현재 주표기 "반환 주소"를 따랐다**(메인 지시). 원고의 "리턴 주소"를 모두 "반환 주소"로 바꿨다(기존 원고 기준 C 31곳, P 50곳, S 1곳, SVG 글자 포함). 첫 등장에 이칭을 남겼다: C lead "반환 주소(Return Address, 리턴 주소라고도 한다)", P lead "RET(반환 주소[Return Address], 리턴 주소라고도 한다)", S lead "RET[반환 주소·리턴 주소, Return Address]". "리턴한다", "리턴 직전" 같은 동사형은 그대로 뒀다. 제안은 아래 "GLOSSARY 제안". |
| 15 | h3·C 529의 StackGuard 괄호 | 반영. h3 "스택 카나리(Stack Canary)와 StackGuard·SSP", 3절 .trap "스택 카나리(StackGuard·SSP[Stack Smashing Protector] 등)". |
| 16 | 섀도 스택 | 반영. .deep "제어 흐름 무결성(CFI)과 섀도 스택"에 정의. P24 ③ 해설을 "call할 때 반환 주소 사본을 보호된 별도 스택에 두고 ret할 때 비교, 제어 흐름 무결성(CFI, Control-Flow Integrity)의 하나"로 보강. |
| 17 | P16·P33 문두 가정 | 반영. 두 문두에 "링크 추적 제한 설정(fs.protected_symlinks)은 꺼져 있다"(P17과 같은 문장). P16 관련 개념에 "1이면 ②의 결과가 커널에서 막히지만 TOCTOU 구조는 그대로" 추가. 정답 번호 불변. |
| 17-부 | P33 모범답안 (1) "(또는 미리)" | 추가 수정(검산 중 발견). 미리 /etc/shadow를 가리키는 링크를 두면 stat이 링크를 따라가 0을 돌려주므로 open 분기에 들어가지 않는다. "(미리 만들어 두는 경우는 아직 없는 경로를 가리켜야 stat 검사를 통과한다)"로 고쳐 관련 개념(존재하지 않는 경로를 가리키는 링크)과 맞췄다. |
| 18 | 나머지 34문제 | 확인만. 정답 변경 없음. |
| 19 | 하드웨어/소프트웨어 DEP | 반영. 7절 .trap에 "교재에 따라 하드웨어 DEP와 소프트웨어 DEP로 나눈다. 소프트웨어 DEP는 페이지 실행을 막는 것이 아니라 예외 처리기(SEH) 덮어쓰기를 검사하는 기능". S DEP 행에도 한 줄. |
| 20 | 메모리 4분류/5분류 | 반영. 1절 .trap에 "4영역 분류 교재는 BSS를 데이터에 포함. BSS를 따로 묻지 않으면 '초기값 없는 전역 = 데이터 영역'도 옳다". S 메모리 카드에 "(4영역 분류 교재는 BSS를 데이터에 포함)". |
| 21 | 루트킷 분류 | 반영. 루트킷 표 아래 문단(부트킷·하이퍼바이저·펌웨어 루트킷을 따로 세우는 교재, 커널보다 아래층이라 더 어렵다) + 6절 .trap 항목. |
| 22 | .deep 0개 | 반영. 6개: ① 정수 오버플로에서 힙 오버플로로(3절, 곱셈 예·부호 변환 −1 → 0xffffffff·부호 있는 넘침의 정의되지 않은 동작·SIZE_MAX/size 사전 검사·calloc) ② TOCTOU가 사용자 공간에서 사라지지 않는 이유(5절, 경로 재해석·fstat/openat/O_NOFOLLOW·O_CREAT|O_EXCL·protected_symlinks는 완화, hardlinks는 별도) ③ 카나리와 ASLR의 엔트로피(ASLR 소절 끝, fork 서버 바이트 단위 대입 32비트 최대 768·64비트 최대 1,792) ④ ROP 체인과 64비트에서의 RTL(pop rdi; ret, 비PIE 가젯) ⑤ GOT·PLT와 RELRO(지연 바인딩, %n 표적, Partial/Full, readelf 확인) ⑥ CFI와 섀도 스택(CET 섀도 스택·IBT, ARM 포인터 인증·BTI, -fcf-protection, 윈도우 CFG, 데이터 전용 공격은 못 막음). |

## 의견 4건 판단

| 의견 | 판단 |
|---|---|
| ASLR 0 = "취약점 점검 항목에서 취약"(C 1146, P25 ①) | 반영. 출처를 특정하지 않고 "보안 점검에서 취약으로 판단한다"로 흐렸다(C·P). |
| 그림 16-19 캡션 ④ | 반영. "④는 임시 파일에 한정되지 않는 TOCTOU 일반의 조건이다" 추가. |
| "f로 시작하거나(fgets)" 암기 규칙 | 반영(삭제 대신 수정). 규칙에서 f를 빼고 "fgets는 따로 외운다. f는 FILE* 스트림을 받는다는 뜻이라 fprintf·fscanf처럼 f로 시작하는 취약 함수도 있다"를 붙였다. |
| stat()(링크를 따라감) 괄호 잇댐 | 반영. "링크를 따라가는 stat()으로 확인한 뒤 open()". |

## qa 지적 처리

- 비괄호 6건: C RUID·EUID → "실제 사용자 ID, 곧 RUID(Real UID)", "유효 사용자 ID, 곧 EUID(Effective UID)"; C 심층 방어 → "…원칙을 심층 방어(Defense in Depth)라 한다"; C SEH → "SEH(Structured Exception Handling, 구조적 예외 처리) 예외 처리기 체인"; P RUID → "실제 UID, 곧 RUID(Real UID)"; S W^X → "곧 W^X(Write XOR Execute): …".
- 프레임 누락(C 13, S 75): 이 장의 뜻은 스택 프레임이라 "스택 프레임(Stack Frame)"으로 병기했다.
- 괄호 겹침: C 391 `scanf("%s")` → "폭 지정 없는 scanf의 %s", C 454 `malloc(16)` → "16바이트씩 malloc한 경우", S 280 → "gets의 대체는 fgets. 폭 지정 없는 scanf("%s")도 취약 함수다."
- 새 문단에서 생긴 누락(사용자 모드·커널 모드·하이퍼바이저·SSP, PAC 보류)도 병기로 처리했다. ROP 심화의 대괄호 연쇄는 문장으로 풀었다.

## 검사 결과

- 태그 짝·SVG XML 파싱·id 중복: 세 파일 위반 없음(C SVG 33, P 2, S 6).
- 문제편: 36문제, 필기 정답 ①②③④ 각 7, 정답 변경 없음(빠른 정답표 그대로 일치).
- `.deep`: C 6개.
- check_terms.py: 누락 0, 옛 표기 0, 비괄호 0(보류 C 5·P 2·S 1은 약어 충돌 UAF·ESP·PAC·스택 포인터로 판정 대상 아님).
- `--parens`: 잇댐 0, 겹침 0(수식 분류 C 2·P 1만 남음, 기존 수식). `--splits`: 0.
- 그림 렌더: "반환 주소"로 글자가 바뀐 그림 16-2·16-8·16-12·16-16·16-25를 렌더해 넘침·겹침이 없음을 확인했다. 좌표를 바꾼 그림은 없다.

## GLOSSARY 제안 (직접 고치지 않음)

- **반환 주소/리턴 주소**: 검수자 제안대로 주표기를 "리턴 주소"로 바꾸고 이칭 "반환 주소"를 두는 안을 지지한다(수험 관용). 이번에는 현행 주표기를 따라 원고를 "반환 주소"로 통일했으므로, GLOSSARY를 바꾸면 세 파일에서 `반환 주소` → `리턴 주소` 일괄 치환(첫 등장 이칭 문구만 손질)으로 되돌릴 수 있다. 바꾸지 않더라도 이칭 열에 "리턴 주소"를 넣어 달라.

## GLOSSARY 추가 후보

| 한글 | 원어 | 약어 | 비고 |
|---|---|---|---|
| 섀도 스택 | Shadow Stack | | s16 |
| 제어 흐름 무결성 | Control-Flow Integrity | CFI | s16 |
| 스택 프레임 | Stack Frame | | s16. 지금은 s18 "프레임(Frame)"에 걸려 장마다 병기 검사가 네트워크 프레임으로 판정한다 |
| PLT | Procedure Linkage Table | PLT | s16 |
| 지연 바인딩 | Lazy Binding | | s16 |
| 가젯 | Gadget | | s16, ROP |
| 댕글링 포인터 | Dangling Pointer | | s16 |
| 오프 바이 원 | Off-by-one | | s16 |
| 데이터 전용 공격 | Data-Only Attack | | s16 .deep |
| CET | Control-flow Enforcement Technology | CET | s16 .deep, 인텔 |
| 포인터 인증 | Pointer Authentication | PAC | s16 .deep, ARM. 기존 PAC 두 행(Privilege Attribute Certificate, Protected Access Credential)과 겹친다 |
| BTI | Branch Target Identification | BTI | s16 .deep, ARM |
| CFG | Control Flow Guard | CFG | s16 .deep, 윈도우 |

## 확인 필요

- fs.protected_symlinks가 "현행 주요 배포판에서 대개 1"이라는 점 — C 그림 16-17·16-18 캡션, 5절 표, P16·P33, S 레이스 표(기억 근거, "대개/대부분"으로 흐려 씀).
- 32비트 mmap 무작위 폭("수 비트에서 십여 비트", "수백 번 안팎")과 x86-64 "수십 비트" — C .deep "카나리와 ASLR의 엔트로피". 검수자가 든 8비트/28비트(CONFIG_ARCH_MMAP_RND_BITS 기본값)는 기억 근거라 수치로 쓰지 않았다.
- strlcpy의 glibc 편입(검수자 기억: 2.38) — C 8절 motive는 판 번호 없이 씀.
- 윈도우 소프트웨어 DEP = SEH 검사(Microsoft KB875352, 기억 근거) — C 7절 .trap, S DEP 행.
- 인텔 CET(섀도 스택·IBT), ARM PAC·BTI, GCC -fcf-protection, 윈도우 CFG — C .deep "CFI와 섀도 스택"(일반 지식으로 썼고 원문 대조 안 함).
- KISA 상세가이드에 ASLR 항목이 없다는 검수 의견 — 출처를 지우고 "보안 점검에서 취약으로 판단"으로만 씀.

## 마무리

상태: 완료
담당 파일: vol2-concepts/s16-system-attacks-concept.html, vol2-concepts/s16-system-attacks-problems.html, vol1-summary/s16-system-attacks.html
한 일: 지적 22건 전부와 의견 4건 반영(부정확 3: 카나리 위치·RELRO Partial/Full·%d와 x86-64), 정의 문장 6곳(포맷 스트링·루트킷·카나리·RTL/ROP·UAF·정수 오버플로/off-by-one), .deep 6개 신설, 교재별 분류 .trap 3곳, P16·P33 문두 가정 + P33 모범답안 (1) 오류 1건 추가 수정, "리턴 주소"→"반환 주소" 통일(C 31·P 50·S 1곳, 첫 등장 이칭 병기), qa 비괄호 6건·프레임 2건·괄호 잇댐/겹침 4건 처리. 그림 좌표 변경 0, 문제 정답 변경 0.
검사 결과: 태그·SVG·id 위반 0, 36문제 ①~④ 각 7, check_terms 누락·비괄호 0, --parens 잇댐·겹침 0, --splits 0, 글자 바뀐 그림 5개 렌더 확인.
확인 필요: 위 "확인 필요" 6항(모두 기억 근거라 수치·판 번호 없이 흐려 씀).
다음 사람에게: GLOSSARY 담당은 "반환/리턴 주소" 주표기 결정과 추가 후보 13행을 처리한다. 주표기를 "리턴 주소"로 바꾸면 s16 세 파일을 일괄 치환으로 되돌리면 된다.
