상태: 완료
담당 파일: vol2-concepts/s24-secure-coding-db-concept.html, vol2-concepts/s24-secure-coding-db-problems.html, vol1-summary/s24-secure-coding-db.html
한 일:
- 병기 추가(편집 지점 수, 한 지점에 용어 여럿 포함): 개념편 약 72곳, 문제편 55곳(해설·리드·푸는 요령에만, 문제 문장·보기·태그 제외), 요약본 34곳.
- 번역어 통일(전 파일 일괄): 다중 수준 → 다중 등급(개념 8, 문제 5, 요약 1; 첫 등장에 "다중 등급 보안(MLS, Multi-Level Security, 다중 수준 보안)" 병기), 레인보우 → 레인보(개념 2, 문제 1, 요약 1), 전수조사 → 전수 조사(개념 1, 병기 Brute-force Attack), 내용 기반 접근통제 → 내용 의존 접근통제(첫 등장에 이칭 병기), 문제편 "경쟁 조건" → 레이스 컨디션(2곳, KISA 항목명 "경쟁조건"은 유지하고 첫 등장에 Race Condition 병기), 다중 인증 → 다중 요소 인증(MFA, Multi-Factor Authentication) 1곳, "정수형 오버플로우(Integer Overflow, 정수 오버플로와 같은 항목)" 병기.
- 그대로 둔 것(판정 C·KISA 항목명): 오버플로우(항목명 6+8곳), 해쉬, SQL 삽입, 크로스사이트 스크립트·요청 위조, 경쟁조건, DB 접근제어·접근제어 솔루션(제품군 이름), 허용 목록/화이트리스트·블랙리스트.
검사 결과: html.parser 태그 짝 검사 3개 파일 모두 이상 없음. 정규식 `\([A-Za-z][^()<]*\)\(` 및 `)(` 잇댐 0건(SVG·pre 제외). 이미 괄호 안의 용어는 대괄호 병기(예: "(캡슐화[Encapsulation])", "(단일 장애점[SPOF, Single Point of Failure])").
확인 필요: 없음(사실 문장 추가 없음).
다음 사람에게:
- 헤딩(h1~h4)·목차·표 머리글·SVG에는 병기하지 않았다. 헤딩에만 나오는 용어(예: DB 감사, 한눈에 정리)는 본문에 병기가 없다.
- 개념편 STRIDE 표 등 영문이 이미 소문자로 병기된 곳(authentication, integrity, non-repudiation 등)은 건드리지 않았다.
- GLOSSARY 추가 후보: 메르센 트위스터(Mersenne Twister), 퍼징(Fuzzing), 데이터 흐름도(DFD, Data Flow Diagram), DREAD, 심볼릭 링크(Symbolic Link), 원자성(Atomicity), 임계 구역(Critical Section), 스택 트레이스(Stack Trace), TDE(Transparent Data Encryption), 서블릿(Servlet), 키 스트레칭 외 PBKDF2/bcrypt/scrypt/Argon2(고유명이라 병기 불필요).
- SHA-256("SHA-256 이상")은 GLOSSARY의 SHA-2 행에 해당하나 약어가 아니라 병기하지 않았다.
- SVG 안의 "경쟁 조건(TOCTOU)" 라벨은 폭 문제로 그대로 뒀다(개념편 그림 24-21 부근).
