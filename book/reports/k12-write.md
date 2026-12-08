상태: 완료

# k12 web-server-sec 신규 집필 보고서

담당 파일: book/silgi/concepts/k12-web-server-sec.html, book/silgi/problems/k12-web-server-sec-problems.html

## 근거 자료
- KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 웹 서비스 항목(WEB-01~WEB-26). k04 작성자가 내려받은 텍스트 사본(scratchpad/k04-write/guide.txt)에서 웹 서비스 부분만 읽음(사본 수정 없음). 항목명·중요도·판단 기준·Apache 조치 사례를 원문과 대조.
- 필기 s22 14절, s23 2·8·10·11·12절, s21 7·8절, s06, s19와 중복을 피하고 링크.

## 완료 지점
- 개념편 11절 완료, 문제편 30문제와 정답표 완료, 검사 완료.

## 한 일
- 개념(실습)편 173.9KB, 그림 23개(K12-1~23), .deep 5개, 11절: 점검의 틀과 설정 파일(WEB-01~26 지도 표) / 디렉터리 리스팅 / 메서드 제한·WebDAV / 관리자 페이지(Require ip, RequireAll, htpasswd, Tomcat 관리 콘솔) / 정보 노출(배너·오류 페이지·백업·.git·주석) / robots.txt·noindex·검색엔진 해킹 / Apache 지시자 종합(줄별 해석, 문맥 표, 2.2 Order 판정표, 파일 권한) / 접근 로그 분석(LogFormat 필드, awk 필드 번호, 집계 명령 6종, 14줄 사례 타임라인, 오류 로그 대조, IIS W3C) / HTTPS 구축(openssl 명령, 체인, Apache SSL 설정, 리다이렉트·HSTS, s_client·nmap 점검) / Nginx·IIS·Tomcat 대응표 / 한눈에 정리.
- 문제편 69KB: 단답형 18, 서술형 7, 실무형 5(httpd.conf 점검, 11줄 로그 분석, 외부 점검 결과, Order 판정, TLS 점검 결과). 모든 문제에 모범답안·인정 답안(단답)·채점 기준(부분 점수)·해설. 그림 1개(K12-P1). 빈출 태그 7개.
- 분량: 개념편이 지침 상한(120KB)을 넘는다. 한글 UTF-8(3바이트)과 SVG 54KB·pre 26KB 비중 때문이며, 줄이지 않았다(k06도 154KB).

## 검사 결과
- 두 파일 모두 태그 짝 0 오류, SVG XML 파싱 통과, id 중복 0.
- check_terms: 개념편 누락 0·옛 표기 0·비괄호 0, 문제편 누락 0·비괄호 0. 문제편 옛 표기 1건(인정 답안의 "디렉터리 인덱싱")은 GLOSSARY 이칭이자 채점 인정 답안이라 의도적으로 남김. 보류 2건(CBC)은 암호 스위트 이름 TLS_RSA_WITH_3DES_EDE_CBC_SHA 안의 문자열.
- --parens: 잇댐 0·겹침 0. --splits: 0.
- 그림: rsvg-convert로 24개 전부 렌더 오류 없음 확인. scratchpad가 세션 중 사용 불가로 바뀌어 PNG를 눈으로 보지는 못했고, 대신 글자 폭 추정으로 상자 넘침·글자 겹침·뷰박스 이탈을 계산 검사(0건, 1건 발견해 수정).
- 문제 30개 재풀이 검산 완료(Base64 디코딩 검산 포함).

## 확인 필요
- 기본 인증 실패 요청에도 %u에 시도한 사용자 이름이 남는다는 서술 — 개념편 4절 "로그에서 보이는 모양", 문제편 27번 해설.
- 오류 로그 메시지 코드 AH01071(proxy_fcgi), AH01276(autoindex), AH01630(authz_core)의 정확한 문구 — 개념편 2절 그림 K12-4, 8절 "오류 로그로 보완하기", 문제편 03번 해설.
- OPTIONS 응답의 Allow 문자열(기본 `GET,POST,OPTIONS,HEAD,TRACE`, WebDAV 컬렉션의 목록)과 WebDAV 컬렉션 응답에 PUT이 빠진다는 서술 — 개념편 3절, 문제편 07·09번.
- 최신 OpenSSL 클라이언트가 기본 보안 수준에서 TLS 1.1 이하를 쓰지 않는다는 서술(환경 의존) — 개념편 9절 ⑦.
- Nginx가 기본으로 TRACE에 405를 돌려준다는 서술 — 개념편 10절.
- Tomcat manager 기본 RemoteAddrValve 정규식, allowLinking이 Resources 속성이라는 서술 — 개념편 4·10절.
- IIS W3C 기본 필드 목록 — 개념편 8절.
- 데비안 security.conf의 배포 값 `ServerTokens OS` — 개념편 5절 표.
- nmap ssl-enum-ciphers 출력 형식과 3DES 등급 C — 개념편 9절, 문제편 30번.

## 가이드 원문과 다르게 쓴 곳(판단 근거)
- 가이드 WEB-16 Apache 조치 예는 `ServerTokens`를 `<Directory>` 블록 안에 적었으나, 이 지시자는 서버 전역 문맥 전용이라 그대로 쓰면 문법 오류다. 원고는 서버 전역에 쓰고 그 이유를 밝혔다(가이드를 직접 비판하지는 않음).
- 가이드 WEB-16 표는 ServerTokens의 기본값을 OS로 적었으나 Apache 본래 기본값은 Full이다. 원고는 "지시자가 없을 때 Full, 데비안 security.conf는 OS로 배포"로 썼다.
- 가이드 WEB-09·WEB-14 조치 예는 설정·웹 루트 디렉터리 소유자를 웹 실행 계정으로 바꾸는데, 최소 권한 관점에서 실행 계정이 설정과 웹 루트를 쓸 수 있으면 웹셸 하나로 변조가 가능하다. 원고는 판단 기준(불필요한 권한 제거)만 인용하고 조치는 root 소유·실행 계정 읽기 전용·업로드 경로만 쓰기로 썼다.
- 가이드 WEB-01 Tomcat 예는 사용자 정의를 server.xml에 적었으나 실제 파일은 tomcat-users.xml이다. 원고는 tomcat-users.xml로 썼다.

## 필기 정정 후보
- s23 12절 ⑤ 스캐닝 로그 `"OPTIONS / HTTP/1.1" 200 0`, ⑥ 무차별 대입 로그 `"POST /login.php HTTP/1.1" 302 0`과 s22 14절 예시: Combined 형식의 `%b`는 0바이트를 `-`로 찍으므로 `200 -`, `302 -`가 맞다(본문이 실제로 0바이트라면). 사소하지만 실기편은 `%b`의 `-`를 시험 포인트로 다룬다.

## GLOSSARY 추가 후보
- 지시자 / Directive (Apache 설정 한 줄의 명령)
- 가상 호스트 / Virtual Host
- 크롤러 / Crawler (로봇 배제 표준 행에 풀이로만 있음)
- 검색엔진 해킹 / Google Hacking, 이칭 구글 해킹
- HTTP 동사 변조 / HTTP Verb Tampering
- 기본 인증 / Basic Authentication (HTTP)
- 혼합 콘텐츠 / Mixed Content
- HSTS 사전 등록 목록 / HSTS Preload List
- TOFU / Trust On First Use
- SNI / Server Name Indication
- Common 로그 형식 / Common Log Format, CLF
- 허용 목록·차단 목록은 이미 있음(Allowlist/Denylist). 접근 로그의 이칭 "액세스 로그" 추가 제안.

## style.css
- 부족한 점 없음.

## 다음 사람에게
- 검수 때 "확인 필요" 목록의 출력 문자열(AH 코드, Allow 헤더, s_client·nmap 출력)을 실제 도구로 대조하면 좋다.
- 그림은 PNG 눈 확인을 못 했다. qa-checker가 렌더 확인을 해 주면 좋다.
