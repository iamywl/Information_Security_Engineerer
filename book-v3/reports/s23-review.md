# s23 웹 보안 — P3 엄밀성 검수

상태: 완료
검수 모델: Opus 5.5(대체)
담당 파일: book/reports/s23-review.md (원고 3개는 읽기만 했다)
대상: vol2-concepts/s23-web-security-concept.html(C), vol2-concepts/s23-web-security-problems.html(P), vol1-summary/s23-web-security.html(S)
완료 지점: C 1~14절(본문·표·코드·SVG 36개 글자), P 01~36과 빠른 정답표, 그림 23-P1, S 1~10절과 그림 1~6, GLOSSARY 대조까지 끝났다.
남은 일: 없음. 아래 지적은 section-author가 반영하면 된다.

행 번호는 2026-12-08 현재 HTML 기준(커밋 1c22140 시점 작업 트리)이다.

## 확인 방법

- 직접 다시 계산했고 원고와 맞았다.
  - 그림 23-2: `id=kim01&pw=pass1234` = 8+1+11 = 20바이트.
  - 그림 23-13: >100 참, >110 거짓, >105 참, >108 거짓, >106 참, >107 거짓 → 107='k', 질문 6번.
  - P10: 65~96 → 81~96 → 81~88 → 81~84 → 83~84 → 83='S'(65+18). 95종 문자에 log2 95≈6.6, 7번.
  - 그림 23-36: %2555 → %55 → 'U'(0x55), %2520 → %20 → 공백.
  - HSTS 31,536,000 = 365×24×3600. P34 계산 맞다.
  - 그림 23-33·P29(4): Combined를 공백으로 나누면 $9 상태, $10 바이트.
  - 코드 설명의 "n행" 번호를 모든 코드 블록에서 셌다. 틀린 곳은 아래 오류 1·2에 적었다.
- 페이로드가 의도대로 동작하는지 따라가 봤다.
  - 그림 23-9·P07: `' OR '1'='1`을 두 칸에 넣으면 `id='' OR '1'='1' AND pw='' OR '1'='1'`. AND가 먼저 묶이고 마지막 OR 항이 참이다. 맞다.
  - 그림 23-10·P06·P30·S 그림 3: `admin'-- `(공백 있음)이 MySQL 주석으로 동작한다. 문제 조건에도 공백이 있다. 맞다. P06 ②(`admin"-- `)는 문자열 안에 들어가 0행이 된다. 맞다.
  - P09 ④: 숫자형 자리에 `'`를 넣으면 닫히지 않는 문자열이 되어 구문 오류가 난다. 맞다.
  - P25 ④: 셸에 `'` 하나가 들어가면 따옴표가 닫히지 않아 sh 구문 오류가 난다. 맞다. ②는 nslookup 옵션만 붙는다. 맞다.
  - 저장형 XSS 본문(C 393~400): URL 디코딩 결과가 맞다. `+`→공백도 맞다.
  - DOM XSS(C 744 그림, C 430~435 코드, P14): 프래그먼트의 `<`는 브라우저가 퍼센트 인코딩하지만 코드가 decodeURIComponent를 거치므로 페이로드가 살아난다. innerHTML로 넣은 `<script>`는 실행되지 않고 onerror는 실행된다는 서술도 맞다.
  - 경로 조작(그림 23-25, P36): /var/www/files(또는 data)에서 `../`를 세 번 올라가면 /. Java `Path.startsWith`는 경로 구성요소 단위로 비교하므로 /var/www/files2를 통과시키지 않는다. 맞다.
  - 명령 삽입(그림 23-27, C 1523~1527): `;`와 `|`가 /bin/sh -c에서 동작한다. 맞다.
  - 그림 23-12·C 1498~1500 로그·P29: ORDER BY 결과와 UNION 컬럼 수가 서로 맞다.
- 원문으로 확인했다.
  - OWASP Top 10:2025(top10.owasp.org/2025, 2025 Introduction): A01 Broken Access Control 유지, SSRF가 A01로 통합, "two new categories and one consolidation"(A03 Software Supply Chain Failures, A10 Mishandling of Exceptional Conditions). C 402 서술과 맞다.
- 기억으로 대조했다(원문을 다시 열지 않았고 어긋난 곳이 없었다).
  - OWASP 2017↔2021 대응(A01~A10). CSRF(CWE-352)·경로 조작(CWE-22)은 A01:2021, XXE(CWE-611)는 A05, 세션 고정(CWE-384)은 A07, CSRF는 2013 A8까지 독립 범주였다.
  - RFC 9110: 401은 WWW-Authenticate가 필수, 403의 의미, Host는 HTTP/1.1 필수, 307·308.
  - RFC 6797: max-age는 초, HTTP 응답의 STS 무시, 인증서 오류 시 사용자가 무시하고 진행할 수 없음.
  - CSP: frame-ancestors가 X-Frame-Options보다 우선하고, ALLOW-FROM은 지원 종료. nosniff는 유일한 값.
  - MySQL `-- ` 뒤 공백, `WAITFOR DELAY '0:0:5'`, pg_sleep.
  - PHP `allow_url_include` 기본 Off, `session_regenerate_id(true)`. Servlet 3.1 `changeSessionId()`. JSTL `c:out`은 escapeXml 기본 true.
  - AWS IMDS 169.254.169.254와 IMDSv2 토큰.

## 지적

### 오류

1. [심각도: 오류] C 639(코드 C 626~634의 설명) — "7~8행: LIKE 검색은 와일드카드(%)를 값 쪽에 붙여 바인딩한다"인데, 코드 블록의 7~8행은 `prepareStatement(` 두 줄이다. 와일드카드를 붙여 바인딩하는 `ps2.setString(1, "%" + q + "%");`는 9행이다(빈 줄 4행 포함). — "9행: LIKE 검색은 …" 또는 "7~9행: 자리표시자 쿼리를 준비하고 LIKE 검색은 와일드카드(%)를 값 쪽에 붙여 바인딩한다"로 고친다. — 코드 블록의 행을 직접 셌다.
2. [심각도: 오류] C 1046~1049(업로드 수정 코드 C 1037~1044의 설명) — 설명이 한 행씩 밀렸다. 코드는 1 `// 수정`, 2 ALLOW, 3 ext 소문자화, 4 허용 목록 비교·크기 제한, 5 시그니처 주석, 6 난수 이름, 7 웹 루트 밖 저장, 8 DB 기록이다. — "2~4행: 마지막 확장자를 소문자로 바꾼 뒤 허용 목록과 비교한다. 크기 제한은 …", "5행: 파일 시그니처 …", "6~7행: 이름을 난수로 바꾸고 웹 루트 밖에 …", "8행: 원래 이름은 DB에만 …"으로 고친다. — 코드 블록의 행을 직접 셌다.

### 부정확

3. [심각도: 부정확] P 669(29번 로그 5행)·P 685(해설 (3)) — `id=12 AND SLEEP(5)`에서 MySQL SLEEP()은 정상 종료하면 0을 돌려준다. 그래서 WHERE 조건이 거짓이 되어 공지가 조회되지 않는다. 응답 크기가 1행과 같은 4210이고 해설이 "응답 크기가 1행과 같아 화면 차이는 없다"고 한 것과 맞지 않는다. — 로그 5행을 `id=12%20AND%20SLEEP(5)=0`으로 바꾼다. 5초 대기 뒤 참이 되어 같은 화면이 나온다. 또는 크기를 "공지 없음" 화면 크기로 바꾸고 해설에 "SLEEP()은 0을 돌려주므로 조건은 거짓이지만 대기는 일어난다"를 적는다. 빠른 정답표는 그대로 둔다. — MySQL 8.0 Reference Manual, Miscellaneous Functions의 SLEEP(): "returns 0"(기억 근거).
4. [심각도: 부정확] C 1653(WAF 비교표 HTTPS 칸 "인증서를 받아 복호화")·P 645(28번 ③ "서버 인증서로 복호화") — 인증서에는 공개키만 들어 있어 그것으로는 복호화할 수 없다. 필요한 것은 서버의 개인키다. 그리고 ECDHE(전방 비밀성) 키 교환이나 TLS 1.3에서는 개인키가 있어도 미러링(수동) 방식으로는 복호화할 수 없다. 이때는 TLS를 종료하는 방식만 남는다. — C: "TLS를 종료(리버스 프록시)해 복호화한 뒤 검사. 개인키만 받아 수동으로 복호화하는 방식은 ECDHE·TLS 1.3에서는 쓸 수 없다". P 28③: "WAF가 TLS를 종료하거나 서버의 개인키를 받아 복호화할 수 있어야 한다". ③은 옳은 선지 그대로이므로 정답은 바뀌지 않는다. — RFC 8446(TLS 1.3, 정적 RSA 키 교환 제거)(기억 근거).
5. [심각도: 부정확] P 622(27번 ①) — "HTTPS 사이트로 가는 첫 요청을 평문으로 가로채 …"는 개념편 C 1439("HSTS는 첫 방문을 보호하지 못한다")와 부딪친다. 수험생이 ①도 옳지 않다고 볼 수 있어 복수 정답 논란이 생길 수 있다. — "사용자가 http://로 접속할 때 중간자가 HTTPS 링크를 HTTP로 바꿔 계속 평문으로 붙잡아 두는 SSL 스트리핑"으로 바꾼다. "첫 요청"을 뺀다. — 개념편 C 1439, 그림 23-31 "한계" 문구.

### 보완

6. [심각도: 보완] C 전체(§11 보안 헤더 또는 §6 CSRF 뒤) — CORS 설명이 장 전체에 0건이다. 그런데 s13 C 2026("다른 출처의 자원을 읽어야 할 때는 서버가 CORS 헤더로 허용한다(세부는 SECTION 23)")이 이 장으로 넘겼다. 참조가 끊긴 상태다. — §11에 소절 "CORS(Cross-Origin Resource Sharing)"를 추가한다. 다룰 내용: SOP를 서버가 선택적으로 완화하는 메커니즘이라는 정의, Access-Control-Allow-Origin/-Credentials/-Methods, 단순 요청과 사전 요청(preflight, OPTIONS). 흔한 설정 오류도 넣는다: 요청의 Origin을 그대로 반사하면서 Allow-Credentials: true를 주는 경우, `null` Origin 허용, 접미사 문자열 비교. `Access-Control-Allow-Origin: *`는 자격 증명(쿠키)과 함께 쓸 수 없다는 점과 "CORS는 접근통제가 아니라 브라우저의 읽기 허용 규칙"이라는 trap도 넣는다. GLOSSARY에 CORS 행을 추가한다. — Fetch Standard(WHATWG) CORS protocol(기억 근거). s13 C 2026.
7. [심각도: 보완] C 578~585(SQL 인젝션 유형 표) — 분류 축이 하나뿐이고 대역 외(Out-of-band) 인젝션이 빠졌다. 흔히 쓰는 분류는 결과를 얻는 통로에 따라 인밴드(In-band: 오류·UNION), 추론형(Inferential, 블라인드: 불리언·시간), 대역 외(Out-of-band: DNS·HTTP로 데이터를 외부에 보내게 함, 예: MSSQL xp_dirtree, Oracle UTL_HTTP, MySQL LOAD_FILE과 UNC 경로)다. 교재마다 이 3분류와 기법 나열식 분류가 갈린다(REVISION 규칙 2-3). — 표에 "대역 외" 행을 추가한다. 표 위나 .trap에 "인밴드/추론(블라인드)/대역 외 3분류와, 오류·UNION·불리언·시간 기법 분류가 함께 쓰인다"를 적는다. 요약본 S 그림 3 캡션 "네 가지 유형"에도 한 줄 덧붙인다. — OWASP Testing Guide WSTG-INPV-05 SQL Injection(기억 근거).
8. [심각도: 보완] C 406~412(§4 도입)·C 1240~1244(세션 고정)·C 1347(클릭재킹) — 한 문장 정의가 없다(REVISION 규칙 2-1). SQL 인젝션은 역사 서술만 있고 "SQL 인젝션은 …이다" 문장이 없다. 세션 고정과 클릭재킹은 그림 캡션의 대비·비유로만 정의된다. — §4 '원리' 첫머리에 "SQL 인젝션은 사용자 입력이 SQL 문장에 데이터가 아니라 문법으로 섞여 들어가 개발자가 의도하지 않은 질의가 실행되는 취약점이다"를 둔다. §10 세션 고정 소절 첫머리에 "세션 고정은 공격자가 미리 알고 있는 세션 ID를 피해자가 인증에 쓰게 만든 뒤, 인증된 그 세션을 공격자가 함께 쓰는 공격이다"를 둔다. §11 X-Frame-Options 소절 첫머리에 "클릭재킹은 대상 페이지를 투명한 프레임으로 겹쳐 사용자가 보는 화면과 실제로 클릭되는 요소를 다르게 만드는 UI 위장 공격이다"를 둔다. — REVISION.md 규칙 2-1.
9. [심각도: 보완] C 198(XST 첫 등장)·P 31·S 65 — GLOSSARY 주표기는 "교차 사이트 추적(Cross-Site Tracing, XST)"이다. 세 파일 모두 "XST(Cross-Site Tracing)"만 쓰고 한글 주표기가 없다. — 파일마다 첫 등장을 "XST(교차 사이트 추적, Cross-Site Tracing)"로 바꾼다. C 198은 표 칸 안 괄호이므로 대괄호를 쓴다: `XST[교차 사이트 추적, Cross-Site Tracing]`. — GLOSSARY.tsv "교차 사이트 추적" 행(s22).
10. [심각도: 보완] C 977(SSRF "내부 대역 차단" 칸)·S 224~227 — 거부 대역이 IPv4 사설·루프백·링크 로컬뿐이다. 실무와 출제에서 흔한 우회 대역이 빠졌다: 0.0.0.0(리눅스에서 로컬로 연결된다), IPv6 ::1·fc00::/7·fe80::/10, IPv4 대응 IPv6(::ffff:127.0.0.1). — 칸에 "0.0.0.0/8, IPv6 루프백(::1)·고유 로컬(fc00::/7)·링크 로컬(fe80::/10), IPv4 대응 IPv6 주소도 함께 거부"를 덧붙인다. — RFC 6890 특수 목적 주소 레지스트리(기억 근거).
11. [심각도: 보완] C 1439(trap "보완책은 preload 목록")·그림 23-31 "한계" — preload 등록 조건이 없다. 조건은 다음과 같다: 유효한 인증서, HTTP→HTTPS 리다이렉트, 헤더에 `max-age` 1년(31536000) 이상, `includeSubDomains`, `preload` 지시어. — trap에 "preload 목록에 올리려면 max-age ≥ 31536000, includeSubDomains, preload 지시어가 모두 있어야 한다"를 덧붙인다. 표 C 1407의 예 값도 preload를 노린다면 `; preload`를 붙인 형태를 함께 보인다. — hstspreload.org 제출 요건(기억 근거).
12. [심각도: 보완] C 1266(세션 예측 대책 "암호학적 난수로 충분히 긴 ID")·C 1216 — "충분히"의 기준이 없다. — "OWASP는 세션 ID 엔트로피를 최소 64비트로 권고한다(CSPRNG로 생성)"를 덧붙인다. — OWASP Session Management Cheat Sheet "Session ID Entropy"(기억 근거).
13. [심각도: 보완] C 1449(§12 "기본 형식은 요청 줄·상태 코드·크기·Referer·User-Agent만 남기므로")·P 72(03번 ② "Apache의 기본 Combined 로그 형식") — Apache 배포본 httpd.conf의 기본 CustomLog는 common이다. Referer·User-Agent를 남기는 combined는 미리 정의된 형식 이름이고 배포판(Debian 계열)이 기본으로 쓰는 것이다. Common에는 Referer·User-Agent가 없다. 정답은 바뀌지 않는다(POST 본문은 두 형식 모두에 없다). — C 1449: "Common·Combined 형식은 요청 줄·상태 코드·크기(Combined는 Referer·User-Agent까지)만 남기므로". P 72: "Apache의 Common·Combined 로그 형식에는". — Apache httpd 2.4 mod_log_config 문서와 기본 httpd.conf(기억 근거).
14. [심각도: 보완] C 전체 — `.deep` 상자가 0개다(REVISION 규칙 3, 장당 3~8). 후보 6개는 다음과 같다.
    - (a) §4 뒤: "Prepared Statement의 내부 — 서버 측 준비와 드라이버 에뮬레이션". MySQL Connector/J는 기본값(useServerPrepStmts=false)에서 클라이언트가 이스케이프해 문장을 완성한다. 그래도 안전한 이유는 드라이버가 연결 문자셋을 알고 이스케이프하기 때문이다. 문자셋이 어긋날 때 멀티바이트 이스케이프 우회(GBK 0xBF27)가 생기는 원리도 다룬다.
    - (b) §5 뒤: "문맥별 인코딩과 HTML 파서의 해석 순서". HTML 파서 → 속성 디코딩 → JS 파서 → URL 파서의 다중 디코딩을 다룬다. 왜 `<a href="javascript:…">`는 HTML 인코딩만으로 막히지 않는지, mXSS 개념도 넣는다.
    - (c) §6 뒤: "SameSite와 사이트(site)의 정의". origin(스킴·호스트·포트)과 site(스킴 + 등록 가능 도메인, eTLD+1)의 차이, 하위 도메인 공격을 막지 못하는 이유, Chrome의 Lax 기본값과 2분 Lax+POST 예외를 다룬다.
    - (d) §7 뒤: "SSRF 검사의 TOCTOU와 DNS 재바인딩, IMDSv2 설계". PUT으로 토큰 발급, X-Forwarded-For가 있는 요청 거부, 응답 홉 제한 1로 컨테이너·프록시를 거친 SSRF를 막는 원리를 다룬다.
    - (e) §8 뒤: "경로 정규화의 함정". 디코딩·정규화 순서, 윈도우의 8.3 짧은 이름, `::$DATA` 대체 데이터 스트림, 검사와 사용 사이의 심볼릭 링크 교체(TOCTOU)를 다룬다.
    - (f) §11 또는 6번 지적의 CORS 소절 안: "CORS 사전 요청과 자격 증명 규칙". 단순 요청 조건과, `*`와 credentials를 함께 쓸 수 없는 이유를 다룬다.
    — REVISION.md 규칙 3.
15. [심각도: 보완] S 193 — 괄호 잇댐 `허용 목록(Allowlist)(소문자 변환 후)`. s23-qa.md 5절에 이미 지적되어 있으므로 여기서는 반영 여부만 확인한다.

## 의견 (확신이 낮거나 선택 사항)

- 그림 23-12 "UNION의 두 SELECT는 컬럼 수·자료형이 맞아야 한다"와 S 그림 3 "컬럼 수·형 일치 필수": 컬럼 수는 모든 DBMS에서 맞아야 한다. 자료형은 MySQL이 암묵 변환으로 관대하고 MSSQL·Oracle은 엄격하다. "자료형은 DBMS에 따라 호환되어야 한다"로 누그러뜨리는 편이 정확하다. 예시(price 칸에 pw 문자열)도 MySQL 기준이라는 점을 캡션에 밝힐 수 있다.
- C 1125 "allow_url_include를 끄면 RFI를 막을 수 있다": 윈도우 서버에서는 UNC 경로(\\host\share)로 원격 SMB 파일을 include할 수 있어 이 설정만으로 막히지 않는 사례가 알려져 있다. "리눅스 기준" 또는 "대부분의 RFI"로 범위를 좁히는 것을 검토한다.
- C 114(HEAD "접근통제를 GET에만 걸면 HEAD로 우회"): Apache의 `<Limit GET>`은 HEAD도 함께 제한한다. 이 우회는 Java EE `security-constraint`에 http-method GET만 적은 경우 같은 프레임워크 설정에서 생긴다. 예를 들면 오해가 줄어든다.
- C 402(OWASP 2025): OWASP 원문은 A03 소프트웨어 공급망 실패를 "A06:2021의 확장"으로 설명하면서도 새 범주 두 개에 넣는다. "(2021 A06을 넓힌 것)"을 괄호로 덧붙이면 2021판과의 대응이 더 분명해진다.

## 다른 장 위치(고치지 않음)

- s13 C 2026: "CORS 헤더로 허용한다(세부는 SECTION 23)". 6번 지적을 반영하지 않으면 이 참조를 s13에서 지우거나 다른 장으로 바꿔야 한다.
- s22: TraceEnable·XST 서술이 있다(교차 사이트 추적 병기). C 226의 SECTION 22 참조는 유효하다.

---

상태: 완료
담당 파일: book/reports/s23-review.md
한 일: C·P·S 세 파일의 본문·표·코드 설명 행 번호·SVG 43개 글자·문제 36개 정답 유일성을 검수했다. 계산과 페이로드 동작 12건을 직접 재현했다. OWASP 2025는 원문으로 대조했다. 지적 15건(오류 2, 부정확 3, 보완 10)과 의견 4건, .deep 후보 6개를 제시했다.
검사 결과: 필기 정답 28개는 모두 유일하다. 27번 ①은 표현 탓에 복수 정답 논란이 생길 수 있어 수정안을 냈다. 실기 29번 로그 5행은 SLEEP 반환값 때문에 해설과 맞지 않는다. 코드 설명 행 번호 오류 2곳.
확인 필요: MySQL SLEEP() 반환값, Apache 기본 CustomLog(common), hstspreload 요건, OWASP 세션 ID 64비트 권고, SQLi 3분류 출처(WSTG)는 기억 근거다. OWASP 2025 구성은 원문으로 확인했다.
다음 사람에게: 오류 1·2와 부정확 3~5를 먼저 반영한다. CORS 소절(6번)은 s13이 넘긴 참조라 빠뜨리면 안 된다. .deep은 14번 후보 중 3~6개를 고른다.
