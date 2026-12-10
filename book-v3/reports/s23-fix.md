# s23 웹 보안 — 검수 반영(fix)

상태: 완료
담당 파일: vol2-concepts/s23-web-security-concept.html(C), vol2-concepts/s23-web-security-problems.html(P), vol1-summary/s23-web-security.html(S)
입력: reports/s23-review.md(Opus 대체 검수, 지적 15 + 의견 4), reports/s23-qa.md
완료 지점: 전부 반영, 검사·렌더 끝.
남은 일: 없음

## 지적별 반영 결과

| # | 지적 | 반영 | 위치·내용 |
|---|---|---|---|
| 1 | C LIKE 코드 설명 행 번호 | 반영 | "7~8행: 허용 목록 컬럼으로 쿼리 준비", "9행: 와일드카드를 값 쪽에 바인딩"으로 나눔. LIKE의 `%`·`_`는 바인딩 값 안에서도 와일드카드라는 한 줄 추가 |
| 2 | C 업로드 수정 코드 설명 행 밀림 | 반영 | 2~4행 / 5행 / 6~7행 / 8행으로 다시 맞춤 |
| 3 | P29 로그 5행 SLEEP 반환값 | 반영 | 로그를 `id=12%20AND%20SLEEP(5)=0`으로 바꿈. 해설 (3)에 "SLEEP()은 0을 돌려주므로 =0이면 5초 뒤 참 → 크기 4210 같음, =0이 없으면 대기는 일어나지만 '공지 없음' 화면" 추가. 빠른 정답표는 그대로 |
| 4 | WAF HTTPS "인증서로 복호화" | 반영 | C WAF 비교표: TLS 종료 후 검사, 인증서엔 공개키뿐, 개인키 수동 복호화는 RSA 키 교환에서만 통하고 ECDHE·TLS 1.3에선 불가(SECTION 20). P28 ③ 선지를 "TLS를 종료하거나 서버의 개인키를 받아 복호화"로 고치고 해설에 같은 한계 추가. 정답 ② 유지 |
| 5 | P27 ① "첫 요청" 문구 | 반영 | "사용자가 http://로 접속할 때 중간자가 HTTPS 링크를 HTTP로 바꿔 계속 평문으로 붙잡아 두는 SSL 스트리핑". 해설에 첫 방문 한계(preload 보완)와 짝 자체는 옳다는 설명 추가. 정답 ④ 유지 |
| 6 | CORS 절 신설(s13 참조 연결) | 반영 | §11 끝에 h3 "CORS: 동일 출처 정책을 서버가 골라서 푸는 방법": 한 문장 정의, .motive(JSONP→CORS), 그림 23-33(사전 요청 메시지 순서), 단순/사전/자격 증명 포함 요청 표, 그림 23-34(출처 반사 + Allow-Credentials 악용), 설정 실수 표(출처 반사·null·접미사 비교·Vary 누락), .trap 4개(접근통제 아님, CSRF 대책 아님, `*`와 자격 증명 불가, SOP 완화), .deep. §14 key와 S 헤더 표에도 한 줄 |
| 7 | SQLi 3분류(대역 외) | 반영 | C 유형 표 위에 두 분류 축 설명 문단, 표에 (인밴드)/(추론형) 표시와 "대역 외" 행(Oracle UTL_HTTP, MSSQL xp_dirtree + UNC), .trap 1줄, §14 key. S 그림 3 캡션에 3분류 한 줄 |
| 8 | 한 문장 정의 3곳 | 반영 | SQL 인젝션(§4 원리 첫머리), 세션 고정(§10 소절 첫머리), 클릭재킹(§11 소절 첫머리, CSRF 토큰으로 안 막히는 이유 포함). 덧붙여 SSL 스트리핑·HSTS 정의 문단도 그림 23-31 뒤에 둠 |
| 9 | XST 주표기 | 반영 | C 표 칸 `교차 사이트 추적(XST, Cross-Site Tracing)`, 본문·trap은 `교차 사이트 추적(XST)`. P01 선지는 병기 없이, 해설에 원어. S 그림 2 캡션은 괄호 안이라 대괄호 |
| 10 | SSRF 차단 대역 | 반영 | C 표: 0.0.0.0/8, IPv6 ::1·fc00::/7·fe80::/10, ::ffff:127.0.0.1. S SSRF 카드에 한 줄 |
| 11 | HSTS preload 조건 | 반영 | C trap에 등록 요건(유효 인증서, HTTP→HTTPS 리다이렉트, max-age ≥ 31536000, includeSubDomains, preload) + "운영 측 요건이며 바뀔 수 있다", 표에 `; preload` 예. S 표에도 한 줄 |
| 12 | 세션 ID "충분히"의 기준 | 반영 | 세션 취약점 표: CSPRNG, OWASP 세션 관리 지침의 최소 64비트 엔트로피 권고, "길이가 아니라 무작위성의 양" |
| 13 | Apache 기본 로그 형식 | 반영 | C §12 motive: "널리 쓰는 Common·Combined 형식은 요청 줄·상태 코드·크기(Combined는 Referer·User-Agent까지)". P03 ② "Apache의 Common·Combined 로그 형식", 해설에 두 형식 차이와 "기본 형식은 배포본·배포판 설정마다 다르다". 정답 ③ 유지 |
| 14 | .deep 0개 | 반영(6개) | (a) §4 Prepared Statement 서버 측 준비와 드라이버 처리·GBK 0xBF27 우회, (b) §5 문맥별 인코딩과 해석 순서·mXSS, (c) §6 SameSite의 사이트 vs 출처·eTLD+1·Lax 기본값, (d) §7 SSRF 검사 시점 차이·DNS 재바인딩·IMDSv2, (e) §8 경로 정규화 함정(디코딩 순서, 8.3 이름, ::$DATA, 심볼릭 링크 TOCTOU), (f) §11 CORS 사전 요청과 자격 증명 규칙 |
| 15 | S 193 괄호 잇댐 | 반영 | "확장자 허용 목록(Allowlist)과 비교, 소문자로 바꾼 뒤" |

## 의견 반영

| 의견 | 반영 | 내용 |
|---|---|---|
| UNION 자료형 | 반영 | 그림 23-12 글자 "컬럼 수 같고 자료형 호환", 캡션에 DBMS별 차이(MySQL 관대, MSSQL·Oracle 엄격, NULL·형 변환으로 맞춤)와 "MySQL 기준". S 그림 3 "컬럼 수 일치·형 호환" |
| RFI와 allow_url_include | 반영 | "URL 래퍼를 통한 RFI"로 범위를 좁히고, 윈도우 UNC 경로로 SMB 공유 파일이 포함된 "사례가 알려져 있다"(단정 아님), 허용 목록 고정 권고 |
| HEAD 우회 예 | 반영 | 메서드별 접근통제에 GET만 적은 경우(Java 웹 애플리케이션 설정)로 예를 들고, Apache `<Limit GET>`은 HEAD도 제한한다고 밝힘 |
| OWASP 2025 A03 | 반영 | "소프트웨어 공급망 실패(2021판 A06 취약·오래된 구성요소를 넓힌 것)" |

## QA 반영

- 괄호 잇댐(S 193) 해소. 원어 실질 누락 4건 해소: C SSL, S SSL·MIME·HTTP(그림 2 캡션).
- hot 12 → 10: 12번(로그 분석, 29번과 겹침), 19번(CSRF 대책, 18번과 겹침)에서 뺐다.
- 새로 쓴 문장의 첫 등장 병기: DNS, 방화벽, IPv6, TOCTOU, TTL, 공인 IP, 리버스 프록시, 홉 제한, 심층 방어, SMB, NTFS, 대체 데이터 스트림, CSPRNG, 엔트로피, 무작위성, 샌드박스, 공개키, 개인키, 미러링, ECDHE, 전방향 안전성(PFS), JSONP.

## 그림

- 신설 2개: 그림 23-33(CORS 사전 요청), 23-34(출처 반사 악용). 기존 23-33~36은 23-35~38로 재번호(본문에 이 번호를 가리키는 참조는 캡션 외에 없었다). 새 그림 id는 f23-c1t·a23-c1, f23-c2t·a23-c2·b23-c2로 중복 없음.
- 수정 2개: 그림 23-12 글자 한 줄, S 그림 3 글자 한 줄.
- 렌더(rsvg-convert) 확인: 23-12, 23-33, 23-34, S 그림 3. 넘침·겹침 없음.

## 검사 결과

- 태그 짝 오류 0, SVG 파싱 오류 0(C 38, P 1, S 6), id 중복 0, 그림 번호 23-1~23-38 연속.
- `check_terms.py --parens` 잇댐 0·겹침 0, `--splits` 0.
- `check_terms.py` 남은 누락: C 7(프레임, 프록시, 핸들러, 인라인, IP 주소, 암호학 — QA가 일반어로 판정한 것들), P 4(핸들러, 인라인, 프록시, 프레임 — 일반어), S 1(인라인 — 일반어). 비괄호 1(화이트리스트, 이미 `허용 목록(화이트리스트, Whitelist)` 형태). 보류 2(TLS 동음이의).
- 문제 36(필기 28 + 실기 8), 필기 정답 ①7 ②7 ③7 ④7, 정답 번호 변경 없음, 빠른 정답표 일치. hot 10.
- .deep 6개. S 25.3KB.

## GLOSSARY 추가 후보

| 한글 | 원어 | 약어 | 이칭 | 원어풀이 | 첫등장장 |
|---|---|---|---|---|---|
| 교차 출처 자원 공유 | Cross-Origin Resource Sharing | CORS | | | s23 |
| 사전 요청 | Preflight Request | | 프리플라이트 요청 | | s23 |
| 단순 요청 | Simple Request | | | | s23 |
| 출처 | Origin | | 오리진 | 스킴·호스트·포트의 조합 | s13 또는 s23 |
| 출처 반사 | Origin Reflection | | | | s23 |
| 대역 외 SQL 인젝션 | Out-of-band SQL Injection | | | | s23 |
| 인밴드 SQL 인젝션 | In-band SQL Injection | | | | s23 |
| 추론형 SQL 인젝션 | Inferential SQL Injection | | 블라인드 SQL 인젝션 | | s23 |
| DNS 재바인딩 | DNS Rebinding | | | | s23 |
| 공개 접미사 목록 | Public Suffix List | PSL | | | s23 |
| 변이 XSS | Mutation XSS | mXSS | | | s23 |
| JSONP | JSON with Padding | JSONP | | JSON을 함수 호출로 감싸 스크립트로 전달 | s23 |
| 무작위성 | Randomness | | | (check_terms가 이미 s07 용어로 인식, 확인만) | s07 |

## 확인 필요

- 기억 근거(검수자도 기억 근거로 둔 것 포함). 모두 단정 수위를 낮추거나 "바뀔 수 있다"를 붙였다.
  - MySQL SLEEP() 반환값 0 — P29 로그 5행·해설 (3).
  - Apache 배포본 기본 CustomLog가 common, 배포판이 combined — P03 해설은 "배포본·배포판 설정마다 다르다"로만 썼다.
  - hstspreload.org 등록 요건 — C §11 trap, S 8절 표("바뀔 수 있다" 명시).
  - OWASP Session Management Cheat Sheet 최소 64비트 엔트로피 — C §10 표.
  - Chrome Lax 기본값과 약 2분 Lax+POST 예외 — C §6 .deep("브라우저마다 다르고 바뀔 수 있다" 명시).
  - AWS IMDSv2: PUT 토큰, X-Forwarded-For 포함 토큰 요청 거부, 응답 홉 제한 기본 1 — C §7 .deep.
  - MySQL Connector/J 기본 클라이언트 측 에뮬레이션(useServerPrepStmts=false) — C §4 .deep("MySQL용 Java 드라이버의 기본 동작"으로 씀).
  - 윈도우 UNC 경로 RFI — C §8 "사례가 알려져 있다".
  - MSSQL·Oracle의 UNION 자료형 엄격성 — 그림 23-12 캡션.

## 다음 사람에게

- s13 C 2026의 "CORS 세부는 SECTION 23" 참조가 이제 §11 CORS 소절로 이어진다. s13은 고칠 필요 없다.
- CORS 소절과 .deep 6개는 새 서술이라 academic-reviewer가 다시 볼 만하다(특히 그림 23-33·34, CORS 표, .deep (b)의 인코딩 서술).
- 임시 파일: /tmp/claude-1000/s/488449008305/scratchpad/s23-fix/ (프로젝트 폴더에는 없음).
