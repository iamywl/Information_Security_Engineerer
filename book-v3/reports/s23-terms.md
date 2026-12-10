상태: 완료
담당 파일: vol2-concepts/s23-web-security-concept.html, vol2-concepts/s23-web-security-problems.html, vol1-summary/s23-web-security.html
한 일 (P2 원어 병기 + 번역어 통일):
- 개념편: 병기 추가 49건(줄 단위. 한 줄에 여러 용어를 넣은 곳 포함). 접근 통제 → 접근통제 8건. 다중 인증 → 다중 요소 인증(MFA, Multi-Factor Authentication, SECTION 11) 1건(병기와 함께 처리).
- 문제편: 병기 추가 33건(문제 문장·보기·q-box에는 넣지 않고 해설·모범답안·도입부의 첫 등장에 붙임). 접근 통제 → 접근통제 2건.
- 요약본: 병기 추가 27건. 접근 통제 → 접근통제 2건.
- 규칙 1-6: 이미 괄호 안에 있는 용어는 대괄호 병기(SQL 인젝션[SQL Injection], 경로 조작[Path Traversal] 등). X(Orig)(설명)은 합침: 경로 조작(Path Traversal, 디렉터리 트래버설), IDOR(Insecure Direct Object Reference, 다른 사람 번호로 조회), 클릭재킹(Clickjacking, frame-ancestors), 클릭재킹(Clickjacking; CSP[…] …), 다중 요소 인증(MFA, …, SECTION 11).
- 목차(nav)와 h1~h4 제목은 첫 등장으로 세지 않았다. 제목에만 나오는 용어(요약본 HTTP, OWASP, SQL 인젝션, 보안 헤더, WAF / 개념편 UNION 기반 SQL 인젝션, 파일 업로드 취약점)는 제목에 병기했다. 허용 목록(Allowlist)은 GLOSSARY 이칭이라 첫 등장에 Allowlist만 붙였고, 화이트리스트(Whitelist)는 그 단어의 첫 등장에 붙였다.
- 의도적으로 건너뜀(일반어·다른 뜻·고유명): 대책, 위험, 노출, 인증, 식별, 무결성, 범주, 객체, 역할, 확산, 주체, 가장, 프레임, 핸들러, 인라인, 치환, 암호학, 래티스(격자 아님), 키 전송, 함정, 명령(C&C 아님), 파일 시그니처, 인증서 오류, Apache(고유명), 동사형 "암호화한다".
검사 결과:
- 괄호 검사 정규식 `\([A-Za-z][^()<]*\)\(` 세 파일 모두 0건. (`)　(`처럼 전각 공백이 낀 곳이 모범답안에 한 군데 있다: UNION 기반 SQL 인젝션(...)　(3) 시간 기반 …)
- html.parser 태그 짝 검사 세 파일 모두 미닫힘·불일치 0.
- git diff 추가 줄 수: 개념편 53, 문제편 34, 요약본 28(통일 치환 줄 포함).
확인 필요:
- 개념편 24807 부근에 OWASP 풀이름이 이미 있고(예전 이름 설명 포함) 도입부에도 새로 붙여 풀이름이 두 번 나온다. 필요하면 뒤쪽을 줄일 것.
- 개념편의 WAS, XST, HSTS, XSS 등은 뒤쪽 절에 이미 병기가 있다. 첫 등장(도입부·표)에 따로 붙여서 중복이다.
- "보안약점(Weakness)": GLOSSARY 원어를 그대로 썼다. CWE의 Weakness 의미와 맞는지 검수자 확인.
- OTP는 이 장 맥락(이체 인증)에 맞춰 One-Time Password 행을 골랐다.
- IP 주소(Internet Protocol Address) 행은 일반어 취급해 병기하지 않았다.
GLOSSARY 추가 후보: 허용 목록은 이칭 칸에 "허용 목록(Allowlist)"으로 묶여 있어 도구가 단독 표제로 못 찾는다. 이칭 칸을 "허용 목록" / Allowlist처럼 분리하면 좋다.
다음 사람에게: 개념편 시그니처(WAF 부정 모델 절)는 파일 시그니처와 의미가 달라 첫 등장 병기를 보류했다. WAF 부정 보안 모델 표 셀에서 시그니처(Signature)를 붙일지 검토.
