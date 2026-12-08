상태: 완료
담당 파일: book/vol2-concepts/s16-system-attacks-concept.html, book/vol2-concepts/s16-system-attacks-problems.html, book/vol1-summary/s16-system-attacks.html
완료 지점: 3개 파일 모두 끝. 남은 일 없음.

한 일(P2 병기 패스, 기준 GLOSSARY.tsv 확정본)
- 개념편: 병기 추가 약 33건, 표기 정리 4건(buffer overflow→Buffer Overflow, heap overflow→Heap Buffer Overflow, backdoor→Backdoor, race condition→Race Condition. GLOSSARY 대소문자에 맞춤).
  - 리드에 스택·리턴 주소·스택/힙 버퍼 오버플로·포맷 스트링·레이스 컨디션·루트킷·백도어·스택 카나리·ASLR·DEP/NX·악성코드를 병기했다. 이 첫 등장은 나중 정의 위치의 기존 병기와 겹친다. 정의 위치의 기존 병기는 건드리지 않았다.
  - 본문 첫 등장에 셸코드, 정수 오버플로, 권한 상승, 커널, DoS, 심볼릭 링크 공격(h3), 스티키 비트, RUID/EUID, 최소 권한, 무결성 점검 도구, 시그니처, 심층 방어, SSP, 가용성, RTL·ROP, SEH, UAF, 모리스 웜 병기.
  - 6절 판정 반영: W^X에 "(W^X, Write XOR Execute: 쓰기와 실행을 동시에 허용하지 않는다)". DEP·NX 풀이름은 이미 본문 7절 motive에 있었고 리드에 DEP/NX 풀이름을 추가했다.
- 문제편: 병기 추가 약 35건, 표기 정리 1건(NOP sled→NOP Sled). 문제 문장·보기·q-head에는 넣지 않고 리드·푸는 요령·해설·관련 개념의 첫 등장에 붙였다.
- 요약본: 병기 추가 약 33건(리드, h2 제목 4개, 카드·표·함정 박스). 행 머리글 th(스택 카나리, ASLR, DEP / NX)에는 원어가 처음 눈에 띄는 자리라 병기하고, 첫 td/본문 등장에도 한 번 더 붙였다(중복 3건).
- 번역어 통일(5절): s16 해당분은 "경쟁 조건" 1곳뿐이며, "레이스 컨디션(Race Condition, 경쟁 조건)"으로 이미 주표기+이칭 형태여서 그대로 두었다. 다른 통일 대상(오버플로우, 접근 제어, 부인 방지 등)은 s16에 없다.
- 6절 판정 중 s16 해당은 DEP/NX/W^X 건뿐이며 반영했다.

검사 결과
- html.parser 태그 짝 검사: 3개 파일 모두 불일치 0, 미닫힘 0.
- 정규식 `\([A-Za-z][^()<]*\)\(`(SVG·pre·code 제외): 3개 파일 모두 0건. 삽입분에 중첩 괄호 없음(괄호 안 용어는 대괄호 사용).
- SVG, title, pre, code 안은 수정하지 않았다.

GLOSSARY 추가 후보·일반어로 보고 병기하지 않은 것
- 후보: "BOF"(스택 BOF, 요약본 약어; 이번에 h4에서 Buffer Overflow로 풀었다), "SFP(Saved Frame Pointer)", "서식 문자열 = Format String", "프로세스 메모리 구조", "시스템 콜(System Call)", "LKM", "DKOM", "GOT", "RELRO", "PIE", "StackShield", "mkstemp" 등은 GLOSSARY에 없다. 개념편은 pre 안에서 SFP를 풀었지만 본문 첫 등장에는 없다.
- GLOSSARY의 TLS(Transport Layer Security)는 요약본 "TLS 보관: gs:0x14"에서 Thread-Local Storage 뜻이라 병기하지 않았다(동음이의 주의).
- 일반어로 쓰여 병기하지 않음: 영역, 프레임, 대책, 객체, 취약점, 위험, 노출, 무결성, 패딩, 치환, 뷰, 쿠키, 가장, 에이전트(데몬 이칭 오매칭), 인증 우회, 암호화.
- 같은 이유로 EFI 시스템 파티션/Encapsulating Security Payload와 겹치는 약어 ESP는 문맥상 Stack Pointer로만 병기했다. RIP는 Routing Information Protocol이 아니라 64비트 레지스터이므로 병기하지 않았다.

확인 필요: 없음(사실·수치 문장은 추가하지 않았다. "모리스 웜(Morris Worm)"은 고유명 병기다).
다음 사람에게: 개념편 리드 병기와 정의 위치 기존 병기가 겹친다. 중복을 줄이려면 정의 위치 쪽을 뺄지 결정이 필요하다. check_terms가 th(행 머리글)를 건너뛰는지 확인하면 요약본의 중복 3건을 정리할 수 있다. 임시 스크립트는 scratchpad s16-terms 아래에 있다.
