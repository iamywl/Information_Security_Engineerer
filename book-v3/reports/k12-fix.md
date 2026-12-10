상태: 완료

# k12 검수 반영 보고서 (section-author, fix)

입력: book/reports/k12-review.md(오류 1·부정확 10·보완 12·의견 5), book/reports/k12-qa.md(위반 2, 관찰 3)
담당 파일: book/silgi/concepts/k12-web-server-sec.html, book/silgi/problems/k12-web-server-sec-problems.html
완료 지점: 전 항목 반영·검사 완료. 남은 일 없음.

## 문제 번호가 바뀌었다
보완 C-10(기본 지시자 단답 1문제 추가 권고)에 따라 단답형 새 문제를 19번으로 넣었다. 그래서 **옛 19~30번이 20~31번으로 한 칸씩 밀렸다**. 검수 보고서의 "문제 22·23·26·27·28·30"은 지금의 23·24·27·28·29·31번이다. 아래 표는 검수 보고서에 적힌 옛 번호로 쓰고 지금 번호를 함께 적었다. 이 파일을 가리키는 바깥 링크는 없다(grep으로 확인). 정답표·차례·머리말 문제 수(단답 19)·그림 K12-P1 캡션("문제 28")도 함께 고쳤다.

## QA 지적 반영
| 지적 | 반영 |
|---|---|
| 페이지 머리 `CHAPTER 12` | 두 파일 모두 `실기편 · PART 3 애플리케이션 · K12`로. 문제편 머리말의 "CHAPTER 12 개념(실습)편" 링크 글도 "K12"로 |
| 그림 K12-22 "HTTP·AJP" 잘림 | "HTTPS"와 "HTTP·AJP" 라벨을 상자 위(y=22)로 옮김. 렌더해 겹침 없음 확인 |
| K12-13 하단 줄 붙음(관찰) | viewBox 높이 262→276, 하단 줄 y 256→266 |
| K12-23 하단 줄 붙음(관찰) | viewBox 높이 378→390, 하단 줄 y 374→382 |
| K12-10 점선(관찰) | 미반영. 읽는 데 지장 없다는 판정에 따름 |

## 검수 지적 반영
| 번호 | 반영 결과 |
|---|---|
| P-1 오류(옛 27 → 지금 28) | 로그 07행 `%u`를 `manager` → `-`. 모범답안 (2)를 "인증 없이 열리는 업로드 경로를 요청해"로. 해설을 "07행 이후 %u가 -인 것은 /files/ 경로에 인증이 걸려 있지 않기 때문"으로 고치고, 인증이 없는 경로에서는 Authorization 헤더를 보내도 %u가 비어 있으며 06·07행은 IP·시각·흐름으로 묶는다는 점을 덧붙임. "기본 인증은 실패에도 남는다"는 "인증이 걸린 경로에서는 401에도 남는다"로 |
| P-2 부정확(옛 30 → 지금 31) | 모범답안 3번을 "스위트 문자열이 3DES를 명시적으로 빼지 않았기 때문(HIGH:MEDIUM은 OpenSSL 판에 따라 3DES를 포함)"으로. 채점 기준을 "3DES 제외 2점(!3DES 또는 ECDHE+AES-GCM·ChaCha20만 나열)"로. 해설에 3DES 분류가 판마다 다르다는 점과 OpenSSL 3 클라이언트가 TLS 1.0·1.1로 접속하지 않는다는 점(확인 필요 4번 판정 반영) 추가. 정답표 핵심 답도 맞춤 |
| P-3 보완(옛 26 → 지금 27) | 채점 기준에 "9행 수정으로 AllowOverride AuthConfig도 정답" 명시 |
| P-4 보완(옛 28 → 지금 29) | (나) Server 헤더에서 `PHP/8.3.15` 제거. 해설에 "PHP-FPM이라 Server 헤더에 PHP 토큰이 없고, mod_php라면 붙는다" 추가 |
| P-5 보완(옛 06·22 → 지금 06·23) | 두 해설에 2026판 가이드 Web Application 분야 "불필요한 Method 악용" 항목명과 판단 방식(변조한 요청으로 실제 악용 가능 여부), 조치 예(dav·dav_fs 비활성화, LimitExcept)를 한 번씩 적음. 23번에는 Dav Off가 하위 블록에서 효과 없다는 점(C-9)도 함께 |
| C-1 부정확 | 3절 ③ 해설을 "웹 서비스 분야에는 WebDAV 항목만 있고, 메서드는 Web Application 분야 '불필요한 Method 악용(WM)'이 다룬다"로 바꾸고 판단 기준·조치 예를 요약. 자주 틀리는 점에 한 줄 추가. 가이드 원문(guide.txt 33874행 이하)으로 확인 |
| C-2 부정확 | 오류 문구 인용을 빼고 "`apachectl -t` 문법 검사에서 거부된다"로 |
| C-3 부정확 | 7절 본문을 "2.0까지 mod_access, 2.2는 mod_authz_host가 제공, 2.4에서는 mod_access_compat가 받아 준다"로. 표 머리 "2.2 문법(2.4에서는 mod_access_compat)" |
| C-4 부정확 | 5절 정의의 "위치 공개"를 "예측 가능한 위치에 남은 백업·임시·테스트 파일이 직접 요청으로 내려가는 것을 옛 판 가이드와 수험서가 '위치 공개'로 따로 불렀고, 2026판은 Web Application 분야 '정보 누출(IL)'에 넣었다. 관리자 URL 노출은 관리자 페이지 노출·정보 누출 쪽"으로. ⑥ 문단의 "(위치 공개)" 삭제. ③④⑤ 소절 제목에 `(옛 항목명 "위치 공개")` |
| C-5 부정확 | 그림 K12-13 캡션을 "경로 일치 규칙(앞부분·최장 일치, 동률 Allow, *와 $)이 2022년에 IETF 표준 트랙 문서(RFC 9309)로 정리되었고 Sitemap은 그 밖의 확장"으로. 표의 Sitemap 행에도 "표준 문서 밖의 확장". RFC 번호는 이 파일에서 처음이자 한 번 |
| C-6 부정확 | 8절 표 %u를 "HTTP 인증(Basic·Digest)이 걸린 경로에서만 값, 401 실패에도 남고(거짓일 수 있음), 인증 없는 경로는 -"로. 4절 해설도 같은 취지로 |
| C-7 부정확 | ⑥ 명령에 `sed 's/ (Test:[^)]*)$//'`를 넣어 Nikto의 Test ID 꼬리를 떼고 세도록 바꿈(출력 2903 한 줄과 일치). 해설에 "Test ID가 요청마다 달라 그냥 uniq -c하면 갈린다, grep -c Nikto로 센다, UA는 위조 가능" 추가 |
| C-8 부정확(선택, 미확인) | **미반영.** 검수자도 미확인으로 둔 사실(Alias의 2.4.19 이후 Location 문맥)이라 단정하지 않음. 현재 표기 "전역·가상 호스트"는 시험 범위에서 틀리지 않음 |
| C-9 부정확 | 3절 설정 주석을 "Dav On을 쓴 바로 그 블록에서 Off로 바꾸거나 줄을 지운다. 상위에서 켠 DAV는 하위 블록의 Dav Off로 끌 수 없다"로 |
| C-10 보완 | 7절에 소절 "기본 지시자: 서버의 뼈대와 가용성" 신설: ServerRoot·Listen·ServerName·ServerAdmin·DirectoryIndex·KeepAlive·MaxKeepAliveRequests·KeepAliveTimeout·MaxRequestWorkers(2.2 MaxClients) 줄별 해석 ⓐ~ⓘ, 해설 6항목, 답안 tip 1개. 문맥 표에 4행 추가. 문제편에 단답 19번(MaxRequestWorkers/MaxClients, KeepAliveTimeout 120) 추가 |
| C-11 보완 | 1절 지도 표 아래에 Web Application 분야 6항목(DI·WM·AE·IL·EP·SN)과 겹치는 웹 서비스 항목·절을 잇는 표 추가. 항목명·코드는 guide.txt 29345행 목록에서 확인 |
| C-12 보완 | ServerTokens 표 OS 행 비고에 "가이드 WEB-16 표는 이 행을 기본값으로 적는데 옛 배포판 기준, Apache 자체 기본값은 Full" |
| C-13 보완 | 7절 파일 권한 해설과 문제 24(옛 23) 해설에 "가이드 조치 예는 실행 계정으로 chown하지만 판단 기준은 불필요한 권한 제거이며, 실행 계정 쓰기 권한 제거가 원칙" 추가 |
| C-14 보완 | 5절 curl 출력과 그림 K12-11의 Server 헤더에서 `PHP/8.3.15` 제거, ServerTokens 표 Full 행 예를 OpenSSL 토큰으로. "이 서버는 PHP-FPM(FastCGI Process Manager)이라 Server 헤더에 PHP 토큰이 없고 mod_php면 붙는다" 해설 추가 → 8절 AH01071(proxy_fcgi)과 양립 |
| C-15 보완 | 3절 ① 해설에 "메서드 나열 순서는 판·빌드마다 다르니 무엇이 들어 있는지를 읽는다, TraceEnable 미설정이면 TRACE가 맨 뒤" |
| C-16 보완 | .htpasswd 크기 122 → 140(70바이트×2) |
| C-17 보완 | 8절 오류 로그에 `[auth_basic:error] … AH01618: user admin not found: /admin/`, `AH01617: user webadmin: authentication failure for "/admin/": Password Mismatch` 두 줄 추가(4절 시나리오의 IP·시각에 맞춤), 해설 "1·2행" 신설, 뒤 줄 번호 3~5행으로 고침 |
| C-18 보완 | IIS 해설에 time-taken 단위 밀리초와 sc-status 3필드 뜻. 10절 대응표 Nginx 접근 로그 칸과 8절 %b 표에 "Nginx는 0바이트를 0으로 찍는다" |

## 의견 반영 판단
| 의견 | 판단 |
|---|---|
| 1 OpenSSL DN 표기 | 반영. 9절 인증서 확인 출력 뒤에 "이름 표기·해시 줄 머리 같은 출력 형식은 OpenSSL 판마다 조금 다르니 값을 읽는다" 한 구절 |
| 2 문제 02 `Options None` | 반영. 인정 답안에서 빼고 채점 기준에 "FollowSymLinks까지 꺼 '만' 조건에 어긋나 오답(실무로는 더 단단)". 정답표 핵심 답도 맞춤 |
| 3 FilesMatch 확장자 나열의 한계 | 반영. 7절 ⑭ 뒤에 ".php5·.pht·다중 확장자 빠짐, 근본은 처리기 비활성화(php_admin_flag engine off, FPM은 그 경로를 넘기지 않기)·웹 루트 밖 저장" 한 항목. `SetHandler none`은 Files 계열 병합 순서 때문에 FPM 설정을 덮지 못할 수 있어 넣지 않음 |
| 4 WAF 링크 | 반영. 7절 끝에 웹 방화벽(WAF)·ModSecurity는 `k16-security-devices.html#s13`에서 다룬다는 한 문장(앵커 실재 확인) |
| 5 인증서 유효기간 단축 | 반영(일정은 한 점만). "CA/B 포럼 결정으로 단계적으로 짧아져 2029년에는 47일이 되는 일정, 변경될 수 있다" 한 구절과 자동 갱신 권고. 중간 단계 날짜(200일·100일)는 쓰지 않음 |

## 정답·분포 재확인
- 문제 31개 = 단답 19(15~20) + 서술 7 + 실무 5. 모범답안 31, 채점 기준 31(+머리말 언급 1), 빠른 정답표 31행, 번호·id·정답표 링크 일치.
- 고친 문제 재풀이: 02(Options -Indexes, None 제외), 06(TraceEnable Off/405), 19 신규(① 동시 처리 요청 상한·MaxClients ② 4행 줄이기 — 3행 100은 기본값, 2행 On은 기본값이라 유일), 23, 24, 27(9행 AuthConfig 인정), 28(07행 - 반영 뒤 해설·모범답안·그림 일치, 시간 차 17분 35초 그대로), 29((나)에 PHP 토큰 없어도 (다)로 PHP 노출 판단 유지, 다섯 항목 이상 그대로), 31(3DES 원인 서술 교체). 정답이 흔들린 문제 없음.
- 난이도: 하 6 · 중 18 · 상 7.

## 검사 결과
- 태그 짝 오류 0(두 파일), SVG XML 파싱 24/24, id 중복 0, 그림 번호 K12-1~23·K12-P1 연속.
- check_terms: 개념편 누락 0·옛 표기 2(줄 112·118 "디렉터리 인덱싱" — 2026판 가이드 Web Application 분야의 공식 항목명이라 원문 유지)·비괄호 0. 문제편 누락 0·옛 표기 1(줄 34 인정 답안, 의도적)·보류 2(CBC — 암호 스위트 이름 안, 문제없음).
- --parens 잇댐 0·겹침 0, --splits 0(두 파일). 수정 중 생긴 겹침 2건(문제 29 해설, 31 채점 기준)은 문장으로 풀어 해소.
- 렌더 확인: K12-11, 13, 22, 23을 style.css 변수 치환 사본으로 rsvg-convert(임시 /tmp/claude-1000/k12-fix/). 라벨 잘림·하단 줄 붙음 해소, 겹침 없음.

## 확인 필요
- AH01617·AH01618 메시지 문구 — 개념편 8절 "오류 로그로 보완하기" 1·2행. 기억 근거(mod_auth_basic 소스 미열람, 검수자도 "넣기 전 확인"으로 둠).
- "server reached MaxRequestWorkers setting" 경고 문구 — 개념편 7절 기본 지시자 ⓘ 해설. 기억 근거.
- Nikto 기본 User-Agent의 `(Test:…)` 꼬리 — 개념편 8절 ⑥. 검수자 기억 근거와 일치하나 nikto.conf 원문 미확인.
- CA/B 포럼 47일(2029년) 일정 — 개념편 9절 인증서 확인 출력 뒤 문단. "변경될 수 있다"로 표기.
- Alias 문맥(C-8) — 미반영, 확인되면 7절 문맥 표에 "(2.4.19부터 Location 안 가능)" 추가 검토.

## GLOSSARY 추가 후보
- 지속 연결 / Persistent Connection / 이칭 KeepAlive (k12 7절, 문제 19)
- MPM / Multi-Processing Module (k12 7절)
- PHP-FPM / FastCGI Process Manager (k12 5절)

## 필기 정정 후보
- 검수 보고서 5장의 "200 0 → 200 -" 8곳(s23 개념 2·문제 1, s28 개념 2·문제 2, k18 1)은 각 장 담당 몫이라 손대지 않음.
- s23 개념편 1693행 Nikto UA 표기(C-7과 같은 문제)도 같은 담당에게.

---

상태: 완료
담당 파일: book/silgi/concepts/k12-web-server-sec.html, book/silgi/problems/k12-web-server-sec-problems.html
한 일: 검수 지적 23건 중 22건 반영(C-8 미확인으로 미반영), 의견 5건 모두 반영, QA 위반 2·관찰 2 반영. 개념편에 소절 1개(기본 지시자)·표 2개(Web Application 항목 대응, 문맥 표 4행)·오류 로그 2줄 추가. 문제편 단답 1문제 추가(30→31문항, 옛 19~30번은 20~31번), 문제 7개 수정. 그림 4개 수정·렌더 확인.
검사 결과: 태그·SVG 24/24·id 중복 0, check_terms 누락 0, --parens 0, --splits 0. 옛 표기 3건은 공식 항목명·인정 답안(의도적).
확인 필요: AH01617·AH01618 문구, MaxRequestWorkers 경고 문구, Nikto UA Test 꼬리, CA/B 47일 일정, Alias 문맥(C-8).
다음 사람에게: 문제 번호가 바뀌었으므로(옛 19~30 → 20~31) 이후 보고서·PROGRESS에서 번호로 가리킬 때 주의. 필기 정정 8곳과 s23 Nikto 표기는 각 장 담당에게 넘길 것.
