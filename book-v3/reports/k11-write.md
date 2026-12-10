상태: 완료
담당 파일: book/silgi/concepts/k11-web-app-vuln.html, book/silgi/problems/k11-web-app-vuln-problems.html

## 완료 지점
- 개념(실습)편 완료: 14절, 그림 20개(K11-1~K11-20), 약 127KB, `.deep` 5개.
- 문제편 완료: 단답 18 · 서술 7 · 실무 5 = 30문제, 그림 1개(K11-P1), 빈출 태그 11, 약 64KB.
- 검사 통과. 남은 일 없음.

## 한 일
- 개념편 절: 1 진단의 틀(소스·싱크, 응답 비교 4신호, 답안 골격) / 2 SQL 인젝션(4요청 비교, DBMS별 오류 문구, 시간 기반, JDBC·mysqli·MyBatis `${}` 판별, PreparedStatement·PDO·`#{}`+허용 목록) / 3 XSS(표식 문자열로 문맥별 판정, 문맥별 인코딩 표, 저장형 타임라인, DOM 기반, JSTL·htmlspecialchars, CSP·HttpOnly, 차단 목록 우회) / 4 CSRF(요청 판독, 재현 폼, 토큰 코드, 대책 비교) / 5 SSRF(메타데이터 응답, 우회 표기, 허용 목록·IP 검사 코드, DNS 재바인딩 심화) / 6 OS 명령 실행(셸 파싱 그림, 메타문자 표, ProcessBuilder·escapeshellarg, 인자 삽입 심화) / 7 업로드(multipart 판독, 실행 확인, 저장 위치 전후, 우회 표, 검증 6단계, 코드·아파치 설정) / 8 다운로드·경로 조작(정규화 단계 그림, 인코딩 우회 표, toRealPath·realpath, 정규화 후 검증 심화) / 9 LFI·RFI(php://filter, allow_url_include, 허용 목록 include) / 10 파라미터 변조·IDOR·강제 브라우징·쿠키 변조·프로세스 검증 누락·자동화 공격 / 11 세션(Set-Cookie 속성, 예측·고정·만료 진단, web.xml·php.ini) / 12 정보 누출(Tomcat 오류 화면 판독, error-page·display_errors) / 13 대응의 공통 원리(계층 그림, 근본·보완 대책·KISA 항목명 표, 입력 검증 한계 심화) / 14 한눈에 정리.
- 원어 병기: 두 파일 모두 check_terms 누락 0.
- 그림 21개 전부 rsvg-convert로 렌더해 확인, 겹침 2건(K11-11 글자 넘침·라벨 겹침, K11-20 근본 대책 표시) 수정.

## 검사 결과
- html.parser 태그 짝 오류 0, SVG XML 파싱 21/21 통과, id 중복 0(두 파일).
- check_terms: 누락 0 / 비괄호 0. 옛 표기 4건은 의도적 이칭 병기(REVISION 규칙 1-4): 개념편 "경로 순회, 디렉터리 트래버설", "DNS 리바인딩", 문제편 인정 답안의 "바인드 변수".
- --parens: 잇댐 0, 겹침 0(문제편 "수식·빈칸" 2건은 빈칸 표기). --splits: 0.
- 문제 수: 단답 18, 서술 7, 실무 5(AUTHORING-silgi 범위 안). 모든 문제를 다시 풀어 정답·인정 답안·채점 기준·빠른 정답표 일치 확인.
- 분량: 개념편 127KB로 기준(60~120KB)을 약간 넘는다. 내용 중복은 없어 줄이지 않았다.

## 확인 필요
- KISA 소프트웨어 보안약점 항목명 — 개념편 13절 표, 문제편 21번 해설: "서버사이드 요청 위조", "위험한 형식 파일 업로드", "부적절한 인가", "오류 메시지 정보노출"(띄어쓰기 포함). GLOSSARY로 확인된 것(SQL 삽입, 크로스사이트 스크립트, 크로스사이트 요청 위조, 운영체제 명령어 삽입, 경로 조작 및 자원 삽입)은 제외.
- 주요정보통신기반시설 가이드 웹 항목명 — 개념편 6절 "운영체제 명령 실행", 11절 trap "세션 예측·불충분한 세션 만료·세션 고정", 문제편 9번 인정 답안 "크로스사이트 리퀘스트 변조", 11번 "서버사이드 리퀘스트 변조". 현행 판(2026판 여부)과 항목명 원문 대조 필요. 항목 코드·번호는 쓰지 않았다.
- PDO MySQL 드라이버의 에뮬레이션 기본값과 SET NAMES 관련 사례 서술 — 개념편 2절 심화(사실관계는 널리 알려진 내용이나 원문 미대조).
- `php://filter`가 allow_url_include=Off에서도 include에 쓰인다는 점 — 개념편 9절 표, 문제편 30번 (나) 정답의 근거. PHP 설명서 대조 권장.
- Tomcat 기본 오류 화면 형식(Type/Message/Exception, 하단 버전 표기) — 개념편 12절 예시(줄였다고 명시).

## GLOSSARY 추가 후보
- 소스(오염 분석)	Source / 싱크	Sink — 개념편 1절
- 입력 검증	Input Validation — 13절
- 정규화	Canonicalization — 8절 심화(경로·인코딩 정규화)
- 인자 삽입	Argument Injection — 6절 심화
- DNS 재바인딩은 이미 있음(DNS Rebinding, 이칭 DNS 리바인딩). TOCTOU 표기는 GLOSSARY대로 맞췄다.
- 후보(본문에 원어 없이 씀): HttpOnly 속성(HttpOnly Attribute), SameSite 속성(SameSite Attribute), CSRF 토큰(CSRF Token, 동기화 토큰 Synchronizer Token), 웹 루트(Document Root), 세션 예측(Session Prediction), 불충분한 세션 만료(Insufficient Session Expiration), 블라인드 SSRF(Blind SSRF), 매직 넘버(Magic Number, 파일 시그니처).

## 필기 정정 후보
- 없음(필기 s23·s24는 해당 절 앞부분만 읽었다).

## 다음 사람에게
- K12(web-server-sec) 링크를 개념편 7·12절과 문제편 26번 해설에 걸어 두었다(`k12-web-server-sec.html`, `../concepts/k12-web-server-sec.html`). K12 파일명이 바뀌면 함께 고친다.
- 그림 번호 체계: 개념편 "그림 K11-n", 문제편 "그림 K11-Pn". marker id 접두 k11a.
- 렌더 확인용 스크립트·PNG는 scratchpad의 k11-write/ 아래에 있다(프로젝트 밖).
