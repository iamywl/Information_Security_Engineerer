상태: 완료
담당 파일: book/vol2-concepts/s08-access-control-overview-concept.html, book/vol2-concepts/s08-access-control-overview-problems.html, book/vol1-summary/s08-access-control-overview.html
한 일:
- 원어 병기 추가(파일별 첫 등장, 스크립트 후 수동 보정): 개념편 약 70건(약어만 있던 "(ACL)", "(DAC)", "(MAC)", "(RBAC)", "(DLP)", "(NAS)", "(SPOF)" 등 확장 6건 포함), 문제편 약 45건(문제 문장·선택지는 제외하고 lead·tip·해설에서 첫 등장), 요약본 약 38건.
- 5절 번역어 통일(전 파일, SVG 포함): 접근 제어→접근통제(개념 20·문제 23·요약 3), 권한 목록→자격 목록(25·21·7), 부인 방지→부인방지(개념 2), 벨-라파둘라→벨-라파듈라(개념 2), 상태 기반 검사→상태 검사(개념 1), 다중 인증→다중 요소 인증(개념 3). 첫 등장에 이칭 병기: 자격 목록(Capability List, 권한 목록), 상태 검사(Stateful Inspection, 상태 기반 검사), 다중 요소 인증(MFA, Multi-Factor Authentication, 다중 인증). 문제편·요약본의 "자격 목록"은 해당 파일 첫 등장에 이칭 병기. 개념편 "접근통제(access control, 접근제어)"의 "접근제어"는 기존 병기 안의 이칭이라 그대로 둠.
- 6절 판정 중 s08 해당분 없음.
- 괄호 처리: 괄호 안에 용어가 들어간 경우 한 괄호로 합침(예: 누가(주체, Subject), (최소 권한, Least Privilege), UDP(User Datagram Protocol, 인증 1812, 과금 1813), 자격 목록(Capability List, 권한 목록, 주체 기준)). 개념편 "벨-라파듈라(BLP, Bell-LaPadula Model)", 그림 8-17 캡션 "(XACML, eXtensible Access Control Markup Language의 용어, 단순화)"는 수동. 요약본 "한 곳(AAA 서버)"는 "한 곳, 곧 AAA(Authentication, Authorization, Accounting) 서버"로 문장 안으로 풀었다(표현 변경 1곳).
- 병기 제외: lead 문단·h1~h4·표 머리글(thead)·SVG·title·code. 일반어로 쓰인 영역·역할·위험·노출·대책·가장·범주·암호학·신청자·봉인·권한 분리, 약어와 겹쳐 오탐인 SYN은 제외. 개념편 "직무 분리"는 이미 "(separation of duties, SoD)" 병기가 뒤에 있어 괄호 속 첫 등장은 건드리지 않음. 요약본 "패킷"은 "(패킷 구조는 단순화)" 한 곳뿐이라 제외.
검사 결과: html.parser 태그 짝 검사 3파일 오류 0·열린 태그 0. 정규식 `\([A-Za-z][^()<]*\)\(` 0건(3파일). 괄호 안 괄호 신규 발생 0건. 병기 후 "접근 제어"·"권한 목록" 잔존 0(권한 목록은 이칭 병기 파일당 1건).
확인 필요:
- 개념편 그림 8-17 캡션 "XACML의 용어" 문장은 풀이름이 길어져 어색하다. 저자 확인 바람(내용은 그대로).
- 개념편 "핵심 자원(로그인, 메일, VPN 등)"의 VPN은 괄호 안이라 병기를 못 붙였다(GLOSSARY "가상 사설망"). 문장 개편이 필요해 그대로 둠.
- 개념편은 병기 위치가 설명 표의 "왜 등장했나" 전 본문 첫 등장이라, 같은 절의 정의문에서 소문자 병기("access control", "reference monitor" 등)가 한 번 더 나오는 중복이 있다.
- 문제편 일부 용어는 문제 문장·선택지에만 먼저 나오고 해설 첫 등장에 병기했다(의도대로).
GLOSSARY 추가 후보: 접근(Access), 직무 분리 SoD 약어 확인, 암묵적 deny any(Implicit Deny), 로그인 실패 경보 등은 후보 아님, 권한 분리(Privilege Separation 또는 직무 분리 이칭?)
다음 사람에게: 병기 스크립트는 scratchpad s08-terms/ins.py. check_terms 작성 후 lead 문단과 SVG 밖 첫 등장을 재검사 권장.
