상태: 완료
담당 파일: book/vol2-concepts/s12-secure-os-concept.html, book/vol2-concepts/s12-secure-os-problems.html, book/vol1-summary/s12-secure-os.html
한 일:
- 병기 추가(P2, 파일별 첫 등장 기준): 개념편 53건, 문제편 31건(해설·머리글 문단·푸는 요령 위치. 문제 문장·선지·q-box에는 넣지 않음), 요약본 31건(요약본에서 격리성 3개 병기는 표 머리에 이미 있어 되돌림).
- 번역어 통일(5절 B): 완전한 조정 → 완전한 중재(개념편 13곳+SVG 텍스트 포함, 문제편, 요약본). 장 첫 등장은 "완전한 중재(Complete Mediation, 완전한 조정)"(개념편 도입부는 괄호 안이라 대괄호). 잔여 정보 → 잔류 정보(개념편 3·문제편·요약본, 첫 등장은 "잔류 정보(Data Remanence, 잔여 정보…)"). 완전성(Completeness)은 그대로.
- 표기 통일(5절 A): 접근 제어 → 접근통제(개념편 1: 네트워크 접근통제), 망 분리 → 망분리(개념편 2).
- 괄호 규칙 1-6: 괄호 안 용어는 대괄호(개념편 도입부의 보호 링[…], 참조 모니터[…] 등, 요약본 lead의 참조 모니터[Reference Monitor], 은행원 알고리즘[…], 프레임[Frame]; 문제편 교착 상태[Deadlock], 트랩[Trap], 부트로더[Bootloader]); 이어 붙는 설명은 합침(트랩(Trap, ②), 보안 커널(Security Kernel, 구현), 스푸핑(Spoofing, …)).
검사 결과: 정규식 \([A-Za-z][^()<]*\)\( 병기 때문에 생긴 건 0건. 중첩 괄호 0건(수정 후). html.parser 태그 짝 검사 3파일 모두 스택 비어 있음, 오류 0. 남은 ")(" 는 원문의 "(페이지 번호, 오프셋)(세그먼트 번호, 오프셋)"(표)과 문제편 빈칸 "( A )(이)라고"뿐.
확인 필요: 없음(사실 문장 추가 없음).
다음 사람에게:
- 일부러 건드리지 않은 것: 개념편·문제편에 이미 있던 소문자 병기(object reuse protection, complete mediation, FCFS(First Come First Served) 등)는 그대로(GLOSSARY 표기와 대소문자·하이픈이 다름. 첫 병기 뒤에 같은 용어의 이전 병기가 중복으로 남은 곳 있음).
- GLOSSARY 추가 후보/표기 문제: (1) "비선점"은 GLOSSARY가 교착 상태 조건(No Preemption)이고 스케줄링은 Non-preemptive라 요약본 스케줄링 행에 "비선점(No Preemption)"을 넣었음(스케줄링 쪽 원어를 따로 둘지 판단 필요). (2) RR(Round Robin), SRT(Shortest Remaining Time), PCB(Process Control Block), UEFI, 요구 페이징(Demand Paging), 호위 효과(Convoy Effect), 기아(Starvation)는 GLOSSARY에 없음. "RR"은 GLOSSARY에서 리소스 레코드로 잡혀 있어 병기하지 않음. (3) 변조 방지는 본문이 tamperproof로 병기돼 있어 GLOSSARY 원어(Tamper Resistance)와 다름. (4) 개념편 "페이징" 첫 등장이 "요구 페이징" 합성어라 단독 병기는 트랩 박스(해당 표 아래)에 넣음.
- 일반어로 쓰여 생략: 객체·영역·위험·위협·자산·대책·노출·역할·가장·도청·스위치(및 MAC 약어 충돌: 메시지 인증 코드/MAC 주소).
