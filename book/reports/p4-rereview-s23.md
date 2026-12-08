# s23 웹 보안 — P4 Fable 재검수

상태: 완료
대상: pilgi/vol2-concepts/s23-web-security-concept.html(C), pilgi/vol2-concepts/s23-web-security-problems.html(P), pilgi/vol1-summary/s23-web-security.html(S). 원고는 고치지 않았다.
입력: reports/s23-review.md(Opus 대체 검수), s23-fix.md, p4-new-sections-review.md(CORS), k11-review.md, k12-review.md
완료 지점: C 1~14절, P 01~36·빠른 정답표, S 1~10절, k11·k12 교차 대조까지 끝. 남은 일 없음.
행 번호는 2026-12-08 작업 트리(커밋 21c32f4 이후) 기준.

## 0. 확인 방법

| 대상 | 방법 | 결과 |
|---|---|---|
| OWASP Top 10:2025 범주·순위 | WebFetch top10.owasp.org/2025, 같은 사이트 Introduction | A01 Broken Access Control / A02 Security Misconfiguration / A03 Software Supply Chain Failures / A04 Cryptographic Failures / A05 Injection / A06 Insecure Design / A07 Authentication Failures / A08 Software or Data Integrity Failures / A09 Security Logging and Alerting Failures / A10 Mishandling of Exceptional Conditions. SSRF는 A01에 통합. 2021 대비 보안 구성 오류 5→2, 암호화 실패 2→4, 인젝션 3→5, 안전하지 않은 설계 4→6 |
| Nikto 기본 User-Agent | GitHub sullo/nikto의 nikto.conf.default를 태그 2.5.0과 master에서 직접 받아 대조 | 2.5.0: 브라우저 문자열(Chrome/74…)이 기본, Nikto 형식은 주석 예시. master: `Mozilla/5.00 (Nikto/@VERSION) (Evasions:@EVASIONS) (Test:@TESTID)`가 다시 기본 |
| Apache Options 부호 규칙 | 실기 k12 개념편 286~299행(Fable 검수 통과본)과 대조 | 부호 없는 `Options FollowSymLinks`는 옵션 전체를 대체하므로 Indexes가 꺼진다 |
| 계산·동작 | 직접 재계산 | P10(83='S'), P29 필드 번호·컬럼 수, P33 3행 7바이트(`tomcat`+LF), P34(31,536,000), P36 경로, 그림 23-13 이진 탐색, 그림 23-12 해시 앞자리(md5 password·123456), C 714행 본문 길이 117바이트 모두 일치 |
| 그 밖(RFC 9110 상태 코드, RFC 6797, Fetch CORS 규칙, IMDSv2, hstspreload 요건, OWASP 세션 ID 64비트) | 기억 근거 | 어긋난 곳 없음 |

OWASP 2021·2017 대응, 401/403/405, 쿠키 속성(HttpOnly·Secure·SameSite, Lax의 최상위 GET 예외), CSP(`script-src 'self'`의 인라인 차단, frame-ancestors 우선, Report-Only), CORS(단순 요청 조건, 자격 증명과 `*`, Vary: Origin, Expose-Headers), HSTS, nosniff, Combined 필드, `%b`의 `-` 표기(k12 5장 정정 반영 확인: C 1693·1705, P 784)는 오류가 없다.

## 1. 지적

### 오류

1. [심각도: 오류] P 556~569행(문제 24, 선지 ④ `Options FollowSymLinks`와 해설 ④) — 복수 정답이다. Apache에서 부호(+/-) 없이 쓴 `Options FollowSymLinks`는 그 디렉터리의 옵션 전체를 FollowSymLinks 하나로 대체하므로 Indexes가 꺼져 디렉터리 리스팅이 막힌다. KISA 가이드의 조치 예도 "Options Indexes FollowSymLinks → Indexes 제거" 형태이고, 개념편 C 1211행 스스로 "Options -Indexes(또는 Options에서 Indexes를 빼기)"라고 적었다. 따라서 ②와 ④가 모두 "막는 설정"이다. 해설 ④("FollowSymLinks는 심볼릭 링크를 따라갈지 정하는 옵션이다")는 이 효과를 놓쳤다 — 수정안: 선지 ④를 `Options +FollowSymLinks`(상속된 Indexes가 그대로 남는다)로 바꾸고, 해설 ④를 "틀리다. +FollowSymLinks는 심볼릭 링크 추적 옵션을 더할 뿐 Indexes에는 영향이 없다. 참고로 부호 없이 `Options FollowSymLinks`라고만 쓰면 옵션 전체가 대체되어 Indexes도 꺼진다"로 고친다. 선지 ①도 같은 이유로 `Options +Indexes` 그대로 둔다. 정답 번호 ②·빠른 정답표는 유지 — 근거: Apache core 문서 Options 지시자("옵션에 +/-가 없으면 현재 설정을 대체"), 실기 k12 개념편 291~297행("부호가 없으면 통째로 대체 → 리스팅 꺼짐"). 필기 s23과 실기 k12가 직접 부딪치는 유일한 곳이다.

### 부정확

2. [심각도: 부정확] C 1689~1693행(12절 ⑤ 스캐닝 로그 5줄의 User-Agent `Mozilla/5.00 (Nikto/2.1.6) (Evasions:None)`) — Nikto 2.1.x의 기본 User-Agent는 끝에 `(Test:시험ID)`가 붙어 요청마다 값이 다르다. 실기 k12 1278행은 이 사실을 본문에 적었는데 s23의 로그에는 그 토큰이 없다 — 수정안: 각 줄을 `… (Evasions:None) (Test:000003)`처럼 시험 ID가 서로 다른 값으로 끝나게 하거나, 1695행에 "실제 로그에는 끝에 (Test:시험 번호)가 더 붙어 요청마다 달라진다(여기서는 줄였다)"를 덧붙인다 — 근거: nikto.conf 기본 USERAGENT 형식(원문 확인), k12 1278행.
3. [심각도: 부정확] C 1695행 "이 형식은 Nikto 2.1.x까지의 기본값이고, 2.5.0부터는 기본 User-Agent가 일반 브라우저 문자열이라 이름이 남지 않는다" — 2.5.0 배포본은 맞지만 개발 본선(master)의 기본값은 다시 Nikto 형식이다. "부터는"이 이후 판 전부로 읽혀 틀릴 수 있다 — 수정안: "2.5.0 배포본은 기본 User-Agent가 일반 브라우저 문자열이라 이름이 남지 않는다. 기본값은 판마다 바뀌었고 설정으로도 바꿀 수 있으므로" — 근거: nikto.conf.default 2.5.0 태그와 master 대조(원문 확인). 참고: k12-review C-7의 "2.5.0 기본 UA가 Nikto 형식"이라는 기억 근거 판정은 2.5.0 태그와 맞지 않는다. k12 원고는 이미 2.1.6으로 고쳐져 있어 추가 조치는 필요 없다.
4. [심각도: 부정확] C 829행(5절 문맥별 인코딩 표 "URL 파라미터 | `<a href="/go?u=[입력]">` | URL 인코딩 + javascript: 스킴 차단") — 입력이 쿼리 파라미터 값 자리에 들어가는 이 예에서는 스킴이 이미 고정되어 있어 `javascript:` 차단이 해당하지 않는다. 스킴 검사는 `href="[입력]"`처럼 URL 전체가 입력일 때의 처리다(같은 절 심화 상자가 그 경우를 따로 설명한다). 두 문맥이 한 행에 섞였다 — 수정안: 행을 둘로 나눈다. "URL 파라미터 값 | `<a href="/go?u=[입력]">` | URL(퍼센트) 인코딩", "URL 전체(href·src) | `<a href="[입력]">` | 스킴을 http·https로 제한(javascript: 차단) + 속성 인코딩". S 그림 4 아래 표의 "JS 문자열 / URL" 행도 같은 구분으로 맞춘다 — 근거: OWASP XSS Prevention Cheat Sheet의 URL 문맥 규칙(기억 근거), 원고 5절 심화와의 정합.
5. [심각도: 부정확] C 1548행(CORS 표 "사전 요청이 필요한 요청" 행 "`Authorization` 같은 사용자 지정 헤더") — Authorization은 표준 헤더다. 사전 요청을 부르는 조건은 "사용자 지정"이 아니라 "CORS 허용 목록 밖"이다 — 수정안: "`Authorization`이나 `X-`로 시작하는 사용자 지정 헤더처럼 허용 목록 밖의 헤더" — 근거: Fetch 표준 CORS-safelisted request-header 정의(기억 근거).

### 보완

6. [심각도: 보완] C 401~403행(3절 "최신판에 대하여") — 2025판을 "접근통제 실패 1위 유지, SSRF 흡수, 새 범주 둘"로만 적었다. 오늘 기준 2025판이 현행 판인데 순위가 크게 바뀐 사실(보안 구성 오류 5→2위, 인젝션 3→5위, 암호화 실패 2→4위)과 개명(A07 Authentication Failures, A09 Security Logging and Alerting Failures)이 없다. 같은 절 함정 "인젝션은 2021판에서 3위"만 외운 수험생이 "최신판 인젝션 순위"를 틀린다 — 수정안: 상자 안에 2025판 10개 범주를 한 줄 목록이나 3열 표(2025 / 영문 / 2021에서)로 넣는다. 값은 0절 표의 원문 확인 결과를 쓴다. S 3절 표 아래에도 "2025판: A02 보안 구성 오류, A03 소프트웨어 공급망 실패, A05 인젝션, A10 예외 상황 처리 미흡, SSRF는 A01로" 한 줄 — 근거: top10.owasp.org/2025(원문 확인).
7. [심각도: 보완] C 14절 앞 또는 1절 표 아래 — 이 장은 KISA 보안약점 항목명과 기반시설 가이드 항목명을 한 번도 쓰지 않는다(grep 0건). 시험 지문과 실기 답안은 그 이름으로 나오고, GLOSSARY 비고(사이트 간 요청 위조·경로 조작·명령 삽입·크로스 사이트 스크립팅 행)도 "항목명을 인용할 때는 원문대로"라고 정했다. 실기 k11 13절에는 대응표가 있는데 필기에는 없다 — 수정안: "이 장의 이름 / 행안부 보안약점 항목명 / 2026판 기반시설 가이드 항목명" 3열 대응표를 넣는다. SQL 인젝션=SQL 삽입 / SQL 인젝션, XSS=크로스사이트 스크립트 / 크로스사이트 스크립트, CSRF=크로스사이트 요청 위조 / 크로스사이트 요청 위조(CSRF), SSRF=서버사이드 요청 위조 / 서버사이드 요청 위조(SSRF), 명령 삽입=운영체제 명령어 삽입 / 코드 인젝션(운영체제 명령 실행), 업로드=위험한 형식 파일 업로드 / 악성 파일 업로드, 경로 조작=경로 조작 및 자원 삽입 / 파일 다운로드(경로 추적), 열린 리다이렉트=신뢰되지 않는 URL 주소로 자동접속 연결, 세션 계열=불충분한 세션 관리(2026판은 세션 예측·만료·고정을 한 항목으로 묶음). 세부는 SECTION 24와 실기 K11로 넘긴다 — 근거: k11-review 0절(2026판 항목표 원문), B-1·C-2·C-3·C-4. 보안약점 항목명은 기억 근거 + s24 표기.
8. [심각도: 보완] C 2절 표(244행 부근 "열린 리다이렉트(open redirect)", 127행 "HTTP 응답 분할, CRLF 인젝션")와 3절 표(A03 LDAP 인젝션, A08 안전하지 않은 역직렬화) — 이름만 나오고 한 문장 정의와 대책이 없다. 출제 범위 기준표 33·38행 "웹 위협·대응", "애플리케이션 보안위협"에서 단골인 항목이다 — 수정안: 10절 뒤나 3절 표 아래에 "이름만 나온 취약점" 4~5행 표(이름 / 한 문장 정의 / 대책)를 둔다. 열린 리다이렉트: 이동할 주소를 입력에서 받아 검증 없이 Location에 쓰는 것, 피싱에 악용, 대책은 이동 대상 허용 목록. HTTP 응답 분할: 응답 헤더에 들어가는 입력의 CR·LF를 제거. 안전하지 않은 역직렬화: 신뢰할 수 없는 직렬화 데이터를 객체로 복원하다 임의 코드가 실행되는 것, 대책은 서명 검증·허용 클래스 제한. LDAP·XPath 인젝션: 질의 문법 문자 이스케이프·매개변수화. 깊은 설명은 SECTION 24로 넘긴다 — 근거: 출제 범위 기준표, 판정 기준 6.
9. [심각도: 보완] C 1170행(파일 포함 문단 "PHP는 allow_url_include를 끄면(기본값 Off) …") — RFI의 전제가 allow_url_include 하나로만 적혀 있다. 실기 k11 1073행은 Fable 검수(C-7)에 따라 "allow_url_fopen도 켜져 있어야 동작한다. 기본값은 allow_url_fopen On, allow_url_include Off"로 고쳤다 — 수정안: "PHP는 `allow_url_include`(기본값 Off. `allow_url_fopen`이 On일 때만 동작한다)를 끄면" — 근거: PHP 설명서 allow_url_include 항목(기억 근거), k11 1073행.
10. [심각도: 보완] C 785행(DOM XSS 코드 설명 3행 "문자열을 HTML로 해석하는 innerHTML, document.write, eval 같은 곳을 sink") — eval은 문자열을 HTML이 아니라 자바스크립트 코드로 실행한다 — 수정안: "문자열을 HTML이나 코드로 해석하는" — 근거: 정의의 정확성.
11. [심각도: 보완] C 714~718행(저장형 XSS 요청 예) — 본문이 있는 POST인데 Content-Length가 없다. 그림 23-2는 길이를 계산해 보이므로 같은 장 안에서 형식이 다르다 — 수정안: 3행 뒤에 `Content-Length: 117` 한 줄을 넣고 아래 설명의 "5행"을 "6행"으로 바꾼다(본문 117바이트, 직접 계산). 또는 "(일부 헤더 생략)" 주석 — 근거: RFC 9112 메시지 본문 길이 규칙.

## 2. 의견(확신이 낮거나 선택 사항)

- C 402행 "OWASP는 2025년 11월에 2025판을 공개했다" — 11월 공개분은 릴리스 후보였고 확정판은 그 뒤에 나왔다고 기억한다(미확인: OWASP 사이트는 "현재 판은 2025"라고만 하고 날짜를 적지 않는다). "2025년 말에"로 누그러뜨리면 안전하다.
- C 955행(6절 함정 "사용자가 로그인한 상태가 CSRF의 전제 조건이다") — 피해자를 공격자 계정으로 로그인시키는 로그인 CSRF는 예외다. 시험 수준에서는 현재 표기로 충분하고, 덧붙인다면 "(로그인 폼 자체를 노리는 로그인 CSRF는 예외)" 정도.
- C 1451행 부근 그림 23-32(avatar.jpg가 image/jpeg로 선언된 예) — 현대 브라우저에서 스니핑이 주로 문제 되는 것은 Content-Type이 없거나 text/plain 같은 일반 형식일 때다. 캡션이 "여지"라고 낮춰 적었으므로 수정은 선택.
- P 24번을 1번 지적대로 고칠 때, 관련 개념에 "부호 있는 옵션과 없는 옵션을 섞어 쓰면 2.4에서는 문법 오류"(k12 299행)를 한 줄 넣으면 실기와 이어진다.

## 3. k11·k12 Fable 검수 결과와의 대조

| 항목 | s23 | 실기 | 판정 |
|---|---|---|---|
| Apache Options 부호 없는 형식 | P24 ④를 "리스팅을 못 막는 설정"으로 취급 | k12 291~297행 "통째로 대체, 리스팅 꺼짐" | 충돌. 지적 1 |
| Nikto User-Agent | C 1689~1695행, (Test:…) 없음 | k12 1270·1278행 | 어긋남. 지적 2·3 |
| RFI 전제 설정 | allow_url_include만 | k11 1073행 fopen도 필요 | 어긋남. 지적 9 |
| `%b`의 0바이트 표기 | C 1693·1705, P 784 모두 `-` | k12 5장 | 반영됨 |
| Combined 필드 번호, 404 본문 196바이트 | 일치 | k12 4장 | 일치 |
| `|id` 파이프의 응답 크기 | C 12절 ④ 2행 412바이트(작음) | k11 B-6 | 일치 |
| SameSite(Lax의 최상위 GET, 하위 도메인 한계) | C 6절 표·심화 | k11 C-6 | 일치 |
| SSRF 차단 대역 | 0.0.0.0/8·IPv6 포함 | k11 C-10 | 일치(s23이 더 넓다) |
| 이중 인코딩 우회의 성립 조건 | "한 번만 디코딩하고 검사" 조건 명시 | k11 B-7 | 일치 |
| 위험 메서드 범위 | PUT·DELETE·TRACE(+CONNECT·OPTIONS) | k12 C-1 | 일치 |
| 항목명(2026판 가이드·보안약점) | 없음 | k11 13절 대응표 | 누락. 지적 7 |

## 4. 다른 장 위치(고치지 않음)

- k12-review.md C-7의 Nikto 2.5.0 판정은 기억 근거였고 원문과 다르다(지적 3 참고). k12 원고는 2.1.6 기준으로 이미 맞다.
- k12 5장이 든 s28(concept 916·917, problems 724·726)과 k18(287행)의 `200 0` 표기 반영 여부는 이 검수 범위 밖이라 보지 않았다.

---

상태: 완료
담당 파일: book/reports/p4-rereview-s23.md
한 일: C·P·S 세 파일 재검수, 문제 36개 정답 유일성 재판정, k11·k12 교차 대조 11항목. 지적 11건(오류 1, 부정확 4, 보완 6), 의견 4건. OWASP 2025와 Nikto 설정은 원문 확인.
검사 결과: 필기 28문제 가운데 24번이 복수 정답(②·④). 나머지 27문제와 실기형 8문제는 정답 유일·계산 일치. HTTP 상태 코드·쿠키 속성·CSP·CORS·HSTS 사실 오류 없음.
확인 필요: OWASP 2025 확정판 공개 시점(미확인), 보안약점 항목명(기억 근거 + s24 표기), Fetch·PHP 설명서 인용(기억 근거).
다음 사람에게: 지적 1(P24 선지 ④와 해설)을 먼저 고친다. 지적 2·3은 한 문단에서 함께, 지적 4는 C 표와 S 표를 같이 고친다. 지적 6·7·8은 표 추가라 그림 번호에는 영향이 없다. 지적 11을 반영하면 아래 설명의 행 번호(5행→6행)도 바꾼다.
