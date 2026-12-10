상태: 완료
담당 파일: vol2-concepts s13~s18 개념편·문제편 12개, vol1-summary s13~s18 6개
한 일: (1) 기계 치환(해시 함수→해시함수, 침해 사고→침해사고, 접근 통제→접근통제[s15 포함, "매체 접근 제어" 유지], 모의해킹→모의 해킹, 시스템 콜→시스템 호출). (2) check_terms 누락의 첫 등장에 괄호 병기 삽입(괄호 안이면 대괄호), 약어 충돌 행은 문맥에 맞게 처리(s16 RIP=Instruction Pointer, TLS=Thread Local Storage, SPF=Shortest Path First, s15 ESP는 이미 EFI 시스템 파티션으로 병기). (3) 옛 표기 통일: s14 시도-응답→챌린지-응답, s17 경로 순회→경로 조작(첫 등장에 Path Traversal), s18 확인 응답 번호→확인 번호, SYN 플러딩→SYN Flood(조사 정리). (4) s16 요약본 th 병기 3곳(스택 카나리·ASLR·DEP/NX) 제거(td의 카나리·ASLR·DEP 병기가 남음, 도구 재검사 누락 0). (5) s16 BSS(Block Started by Symbol) 3파일, RELRO 병기 보강.
수치(장별 누락/옛 표기, 전 → 후; 세 파일 합계):
 s13 80/56 → 5/56, s14 30/16 → 7/8, s15 27/1 → 4/1(보류 2→1), s16 42/79 → 4/73(보류 11→5), s17 33/20 → 2/16, s18 40/21 → 7/6
검사 결과: html.parser 태그 짝 18개 모두 0건. 괄호 정규식 `\([A-Za-z][^()<]*\)\(` 0건(s14 개념편 6건은 icacls 출력 <pre> 안 "(OI)(CI)(F)"로 오탐).
일부러 남긴 오탐 유형:
 - 누락 오탐: 상위 용어의 구성요소(NTLM/VLAN/OSPF 안의 LAN, HTTPS(HTTP over TLS) 안의 HTTP·TLS, "TCP 래퍼" 안의 TCP, FTPS 안의 SSL/TLS, 사용자 인증서 안의 "사용자 인증"), 일반어(프레임: 스택 프레임·HTML 프레임, 부적합, 단일 사용자 모드의 "사용자 모드"), 약어 충돌(s14 DoS 줄 39는 원문에 없어 도구 오탐, s16 RIP는 x86-64 명령 포인터라 Routing Information Protocol 아님, s16 TLS는 스레드 로컬 저장소, s18 SPF는 최단 경로 우선).
 - 옛 표기 오탐: 줄임말(다형성·은폐형·갑옷형·다중 분할·카나리), 넓은 이칭(인증서, 우선순위, 안전장치, 해시값, 트랩도어 병기 문장), 이름 변종(OSI 참조 모델, StackGuard·ProPolice·NX 비트, 유효 UID·실제 UID, 링크 로컬 주소, Tripwire, 제로데이 공격, 한국인터넷진흥원(KISA)), "무차별 대입 공격"(시험 표준 용어라 전수 조사로 바꾸지 않음), 시험에서 같이 쓰는 "접근 제어"(매체 접근 제어).
 - 비괄호 병기(RID, FEK, 스니핑, HTTP, RUID, EUID, 심층 방어, SEH, 지속성, 레지스트리, W^X 등)는 괄호 안 쉼표·콜론 형태라 그대로 둠.
 - 보류(UAF, ESP, BSS(무선랜) 등)는 s16에서 실제 병기 확인.
GLOSSARY 추가 후보: RIP(Instruction Pointer, x86-64; EIP 행의 64비트판), TLS(Thread Local Storage, s16 요약본), SPF(Shortest Path First, OSPF 계산; 현재 SPF 행은 Sender Policy Framework), HTTPS 원어를 Hypertext Transfer Protocol Secure로 두면 HTTP 누락 오탐이 사라짐.
확인 필요: s14 "시도-응답" 6건·s18 "확인 응답 번호"를 GLOSSARY 주표기대로 바꿨다. 시험 문제 원문 용어와 다를 수 있으니 검수자 확인.
다음 사람에게: ins.py 자동 삽입 도구는 scratchpad 안이라 지워질 수 있음. 도구 재검사는 `python3 -I book/tools/check_terms.py <파일>`.
