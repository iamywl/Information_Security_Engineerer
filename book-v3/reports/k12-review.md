상태: 완료

# k12 web-server-sec 검수 보고서 (academic-reviewer, Fable)

담당 파일(읽기 전용): book/silgi/concepts/k12-web-server-sec.html, book/silgi/problems/k12-web-server-sec-problems.html
대조 자료: KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 텍스트 사본(scratchpad/k04-write/guide.txt, 웹 서비스 WEB-01~26 전 항목의 대상·판단 기준·Apache 조치 사례, Web Application 21개 항목 목록과 WM·IL 항목), Apache 2.4 공식 문서(core, mod_log_config, mod_alias, mod_access_compat, mod_dav, mod_allowmethods — WebFetch로 원문 확인), 로컬 OpenSSL 3.0.13 실행 결과.
행 번호는 원고 HTML의 줄 번호다.

완료 지점: 개념편 1~11절, 문제편 01~30, 집필자 "확인 필요" 9건, "가이드와 다르게 쓴 곳" 4건, 필기 정정 후보 전부 판정 완료. 남은 일 없음.

집계: 오류 1(문제편), 부정확 10(개념 9, 문제 1), 보완 12(개념 9, 문제 3), 의견 5.

---

## 1. WEB-01~WEB-26 대조 결과

개념편 1절 지도 표(74~110행)의 26개 항목 코드·항목명·중요도·대상 제품·Apache 조치 요지는 가이드 원문과 전부 일치한다(중요도 상 15·중 9·하 2, 대상 한정 항목 WEB-01 Tomcat·JEUS, WEB-02·03·13·15 Tomcat·IIS·JEUS, WEB-23 Tomcat). 본문에 인용한 판단 기준 문구(WEB-03 "600 이하", WEB-04, 07, 09, 14, 16, 18, 21, 22, 26)와 조치 예(WEB-08 `LimitRequestBody 5000000`, WEB-21 Redirect permanent·RewriteRule, WEB-24 `Require all denied`·750)도 원문과 일치한다. 표 자체의 수정 사항은 없다.

## 2. "가이드 예시와 다르게 쓴 곳" 4건 판정

1. ServerTokens 위치(가이드 WEB-16은 `<Directory/>` 안) — **집필자 판단이 맞다.** Apache 2.4 core 문서: `ServerTokens` Context는 `server config` 하나뿐이고 "This setting applies to the entire server, and cannot be enabled or disabled on a virtualhost-by-virtualhost basis". 원고대로 전역에 둔다. 단 오류 문구 서술은 아래 [부정확 C-2].
2. ServerTokens 기본값(가이드 표는 OS에 "기본값") — **집필자 판단이 맞다.** 공식 문서 `Default: ServerTokens Full`. 가이드 표의 "기본값"은 옛 CentOS 배포 httpd.conf의 값이다. 아래 [보완 C-12]처럼 수험생이 가이드 표를 볼 때 혼동하지 않게 한 줄을 더 둘 것.
3. 설정·웹 루트 소유자(가이드 WEB-09 Step 2, WEB-14는 웹 실행 계정으로 chown) — **집필자 판단이 타당하다.** Apache Security Tips의 "ServerRoot 디렉터리는 root만 쓸 수 있어야 한다" 원칙과 맞고, 판단 기준 문구(불필요한 권한 제거)와도 충돌하지 않는다. 다만 시험 답안이 가이드 예를 그대로 쓸 수 있으므로 [보완 C-13].
4. Tomcat 사용자 정의 파일(가이드 WEB-01은 server.xml) — **집필자 판단이 맞다.** `<user …roles="manager-gui"/>`는 conf/tomcat-users.xml(UserDatabaseRealm)의 요소다. (기억 근거, Tomcat 문서 미열람)

## 3. 집필자 "확인 필요" 9건 판정

1. %u와 실패한 기본 인증 — **맞다.** mod_log_config 원문: "%u Remote user if the request was authenticated. May be bogus if return status (%s) is 401 (unauthorized)." 실패한 시도의 사용자 이름이 남는다. 단 "기본 인증"에 한정한 표현은 [부정확 C-6], 문제 27 로그의 07행은 [오류 P-1].
2. AH01276·AH01630·AH01071 문구 — **형식 타당.** AH01276 `Cannot serve directory …: No matching DirectoryIndex (…) found, and server-generated directory index forbidden by Options directive`, AH01630 `client denied by server configuration: 경로`, AH01071 `Got error 'PHP message: …'` 모두 실제 문구와 같다(기억 근거, 소스 미열람). 수정 불요. 단 AH01071(proxy_fcgi=PHP-FPM)과 5절 Server 헤더의 `PHP/8.3.15` 토큰(mod_php일 때만 붙음)이 한 서버 설정으로는 양립하지 않는다 → [보완 C-14].
3. OPTIONS의 Allow 문자열 — **형식 타당, 순서는 빌드 의존.** 기본 처리기의 Allow는 쉼표로만 잇고 TraceEnable이 꺼져 있지 않으면 TRACE가 맨 뒤에 붙는다. GET·POST·OPTIONS·HEAD의 나열 순서는 판·빌드마다 다르다(`OPTIONS,HEAD,GET,POST` 등). mod_dav의 컬렉션 응답 `OPTIONS,GET,HEAD,POST,DELETE,TRACE,PROPFIND,PROPPATCH,COPY,MOVE,LOCK,UNLOCK`과 "컬렉션에는 PUT이 빠진다"는 서술은 mod_dav 동작과 일치한다(기억 근거: dav_method_options가 비컬렉션일 때만 PUT 추가). 문제 07·09·28은 순서에 의존하지 않으므로 수정 불요. 개념편 319~323행에 "나열 순서는 버전에 따라 다르다" 한 구절 추가 권고(보완 C-15).
4. 최신 OpenSSL 클라이언트와 TLS 1.1 이하 — **맞다.** OpenSSL 3.0부터 TLS 1.0·1.1은 보안 수준 0에서만 동작한다(3.0 변경 기록, 기억 근거). 로컬 OpenSSL 3.0.13에서도 `MEDIUM`·`3DES` 문자열이 "no cipher match"로 비어 있음을 확인했다. "환경 의존"이 아니라 일반 사실로 써도 된다.
5. Nginx의 TRACE 405 — **맞다.** Nginx는 TRACE를 코어에서 405로 거부한다(기억 근거).
6. Tomcat manager RemoteAddrValve 정규식, allowLinking — **맞다.** `allow="127\.\d+\.\d+\.\d+|::1|0:0:0:0:0:0:0:1"`은 8.5 이후 manager/META-INF/context.xml 배포 값, allowLinking은 8.0부터 `<Resources>` 속성(기본 false)이다(기억 근거).
7. IIS W3C 기본 필드 — **맞다.** IIS 8.5~10 기본 선택 필드와 순서가 일치한다(기억 근거). time-taken 단위가 밀리초라는 설명을 1319~1321행에 덧붙이면 좋다.
8. 데비안 security.conf의 `ServerTokens OS` — **맞다**(기억 근거).
9. nmap ssl-enum-ciphers 형식·3DES 등급 C — **맞다.** TLS 1.3 이름 `TLS_AKE_WITH_…`, `(ecdh_x25519)`, `least strength`, 3DES C 등급 모두 실제 출력 형식이다(기억 근거). s_client의 `verify error:num=20 … num=21`, `Verify return code: 21`도 중간 CA 누락 때의 실제 출력과 같다.

## 4. Combined 로그·%b 판정

- LogFormat 문자열, CLF 7필드 + Referer·User-Agent = 9필드, `%>s`와 `%s`의 차이, awk 필드 번호($1, $4·$5, $6~$8, $9, $10, $11, $12~), `substr($4,2,17)`(17글자 재계산 일치), `-F'"'`의 $2·$4·$6, 408 줄의 필드 밀림($7=408) — 전부 맞다.
- `%b` 규칙 — **맞다.** 원문: "In CLF format, i.e. a '-' rather than a 0 when no bytes are sent." `%B`는 0을 찍는다.
- 사례 로그 재계산: 01:58:12~02:43:55 = 45분 43초("45분" 일치), ④→⑤ 6초, 18874368바이트 = 18MiB, 4절 02:13:58~02:31:55 = 약 18분, IIS 17:40:31 UTC = 12월 8일 02:40:31 KST, 2026-12-08은 화요일 — 모두 일치. 401 본문 381바이트, 404 본문 196바이트도 Apache 기본 오류 페이지 크기와 맞는다.

## 5. 필기 정정 후보("200 0" → "-") 판정

**정정이 맞다(심각도 부정확).** Apache Combined(%b)는 본문 0바이트를 `-`로 찍는다. `0`이 찍히는 것은 Nginx($body_bytes_sent)나 `%B`를 쓴 형식이다. 해당 절이 Apache Combined를 전제로 하므로 `-`로 고친다. 집필자가 든 s22에는 해당 줄이 없고, 실제 위치는 아래 8곳이다(다른 장 원고는 고치지 않았다).

- pilgi/vol2-concepts/s23-web-security-concept.html 1693행 `"OPTIONS / HTTP/1.1" 200 0` → `200 -`
- 같은 파일 1705행 `"POST /login.php HTTP/1.1" 302 0` → `302 -`
- pilgi/vol2-concepts/s23-web-security-problems.html 784행 `…img_204.jsp?c=tar… 200 0` → `200 -`
- pilgi/vol2-concepts/s28-bcp-incident-concept.html 916·917행 `…thumb_0412.php?c=… 200 0` → `200 -`
- pilgi/vol2-concepts/s28-bcp-incident-problems.html 724행 `302 0`, 726행 `200 0` → `-`
- silgi/concepts/k18-incident-scenarios.html 287행 `…ping.php?host=… 200 0` → `200 -`

고칠 때 각 줄의 해설이 "응답 크기 0"을 숫자로 인용하고 있으면 "응답 본문 없음(-)"으로 함께 바꾼다. 서버가 Nginx로 명시된 지문이면 0을 그대로 둔다.

---

## 6. 지적 — 개념편

### 오류
(개념편에는 없음. 문제편 P-1 참조)

### 부정확
- [심각도: 부정확] C-1. 3절 344행 "2026판 가이드의 웹 서비스 항목에는 TRACE만 따로 다루는 항목이 없지만, 일반적인 웹 서버 보안 설정 권고는…" — 같은 2026판 가이드의 Web Application(웹) 분야에 "21. 불필요한 Method 악용(WM, 상)" 항목이 있고 PUT·DELETE·TRACE·CONNECT를 명시하며 Apache 조치 예로 dav 모듈 비활성화와 `<LimitExcept>`를 든다. "항목이 없다"로 읽히면 틀린다 — 수정안: "웹 서비스 분야(WEB-nn)에는 WebDAV 비활성화 항목만 있고, 메서드 자체는 같은 가이드의 Web Application 분야 '불필요한 Method 악용(WM)' 항목이 다룬다(판단 기준: 불필요한 메서드로 변조한 요청으로 악용이 가능하면 취약)." 3절 자주 틀리는 점(445행)과 문제 22 해설에도 항목명을 한 번 적는다 — 근거: guide.txt 33874행 이하.
- [심각도: 부정확] C-2. 5절 694행 "`<Directory>`나 `<VirtualHost>` 안에 넣으면 문법 검사에서 'not allowed here' 오류가 난다" — `<Directory>` 안은 "ServerTokens not allowed here"가 맞지만 `<VirtualHost>` 안은 "ServerTokens cannot occur within <VirtualHost> section"이다 — 수정안: "`<Directory>` 안에 넣으면 'not allowed here', `<VirtualHost>` 안에 넣으면 'cannot occur within <VirtualHost> section' 오류로 문법 검사에서 걸린다" 또는 문구 인용을 빼고 "문법 검사에서 거부된다" — 근거: Apache core 문서 Context: server config (오류 문구는 기억 근거).
- [심각도: 부정확] C-3. 7절 1054행 "2.2까지의 접근통제는 mod_access(2.4에서는 호환 모듈 mod_access_compat)의 세 지시자로 썼다", 1095행 표 머리 "2.2(mod_access_compat)" — Order·Allow·Deny를 제공한 모듈은 2.0까지 mod_access, 2.2는 mod_authz_host, 2.4는 mod_access_compat다 — 수정안: 1054행 "2.2까지의 접근통제는 Order·Allow·Deny 세 지시자로 썼다(2.0은 mod_access, 2.2는 mod_authz_host가 제공. 2.4에서는 호환 모듈 mod_access_compat)", 표 머리 "2.2 문법(2.4에서는 mod_access_compat)" — 근거: Apache 2.2 mod_authz_host 문서(기억 근거), 2.4 mod_access_compat 문서("compatibility module with previous versions").
- [심각도: 부정확] C-4. 5절 623행 "이 가운데 중요 파일이나 관리 기능이 어디에 있는지가 드러나는 것을 위치 공개라고 부르기도 한다", 763행 "관리자 경로(위치 공개)" — KISA 옛 판(2021판) 웹 항목 "위치 공개(PL)"의 뜻은 "예측 가능한 폴더·파일 위치에 백업·임시·테스트 등 불필요한 파일이 있어 직접 요청으로 노출되는 것"이다. 주석에 적힌 관리자 URL은 이 항목이 아니라 정보 누출·관리자 페이지 노출 쪽이다. 또 2026판 Web Application 항목(21개)에는 위치 공개가 없고 "정보 누출(IL)"에 흡수되었다 — 수정안: 623행을 "예측 가능한 위치에 남은 백업·임시·테스트 파일이 직접 요청으로 내려가는 것을 옛 판 가이드와 수험서는 '위치 공개'라는 항목으로 따로 불렀고, 2026판은 이를 Web Application 분야 '정보 누출(IL)' 항목에 넣었다"로, 763행의 "(위치 공개)"는 삭제. ③④⑤ 소절(731행) 제목 옆에 "위치 공개"를 붙이는 편이 기준표 SECTION 09의 "위치 공개"와 대응이 분명하다 — 근거: guide.txt 29345행 이하 항목 목록, 30733행 IL 항목.
- [심각도: 부정확] C-5. 6절 859행 "와일드카드(*, $) 해석은 주요 검색엔진의 방식을 따랐다. 로봇 배제 표준은 … 2022년에 인터넷 표준 문서로 정리되었다" — RFC 9309(2022년 9월)는 표준 트랙의 Proposed Standard이며 "인터넷 표준(Internet Standard)" 등급이 아니다. 또 `*`와 `$`, 최장 일치 우선, 동률이면 Allow 우선은 RFC 9309 본문이 정한 규칙이다 — 수정안: "경로 일치 규칙(최장 일치, 동률이면 Allow, 특수 문자 *와 $)은 2022년에 IETF 표준 트랙 문서(RFC 9309)로 정리되었다. Sitemap 줄은 이 문서 밖의 확장이다" — 근거: RFC 9309 2.2.2·2.2.3절(기억 근거).
- [심각도: 부정확] C-6. 8절 1159행 표 "%u … 기본 인증을 쓰는 경로에서만 값이 있다", 4절 601행 — 다이제스트 인증 등 다른 HTTP 인증에서도 값이 남는다 — 수정안: "HTTP 인증(Basic·Digest)이 걸린 경로에서만 값이 있다. 401로 실패한 시도에도 보낸 이름이 남는다(값이 거짓일 수 있다)" — 근거: mod_log_config %u 설명.
- [심각도: 부정확] C-7. 8절 1210~1213행 ⑥ 출력 `2903 Mozilla/5.00 (Nikto/2.5.0) (Evasions:None)` — Nikto 기본 User-Agent는 끝에 `(Test:시험ID)`가 붙어 요청마다 달라지므로 `uniq -c`로 한 줄 2,903건이 되지 않는다 — 수정안: 출력을 `2903 Mozilla/5.00 (Nikto/2.5.0) (Evasions:None) (Test:…)`로 두고 주석에 "실제로는 Test ID가 요청마다 달라 여러 줄로 갈린다. `grep -c Nikto`로 센다"를 넣거나, UA가 고정인 도구(sqlmap/1.8, python-requests 등)로 바꾼다 — 근거: nikto.conf 기본 USERAGENT(기억 근거). 같은 표기가 s23 개념편 1693행에도 있다.
- [심각도: 부정확] C-8. 7절 1045행 문맥 표 "Alias — 전역·가상 호스트" — 2.4.19부터 디렉터리 문맥(`<Location>` 안)에서도 쓸 수 있다(미확인: WebFetch 요약은 "server config, virtual host"만 돌려주었고 기억과 다르다). 시험 범위로는 현재 표기로 충분하므로 수정은 선택.
- [심각도: 부정확] C-9. 3절 376행 "`Dav Off` ← WebDAV 끄기(Dav On 줄 삭제와 같은 효과)" — mod_dav 문서: 한 위치에서 DAV를 켜면 하위 위치에서 끌 수 없다("it cannot be disabled for sublocations"). 상위 블록에 `Dav On`이 있을 때 하위 블록의 `Dav Off`는 효과가 없다 — 수정안: 주석을 "Dav On을 쓴 바로 그 블록에서 Off로 바꾸거나 줄을 지운다. 상위에서 켠 것을 하위 블록의 Dav Off로 끌 수는 없다"로 — 근거: Apache mod_dav 문서 Dav 지시자.

### 보완
- [심각도: 보완] C-10. 7절(963~1047행) — 실기 httpd.conf 해석 문제의 단골인 가용성·기본 지시자가 빠졌다. 원고에는 Timeout, KeepAliveTimeout만 있고 `KeepAlive On|Off`, `MaxKeepAliveRequests`, `MaxClients`(2.4 이름 `MaxRequestWorkers`), `Listen`, `ServerRoot`, `DirectoryIndex`(지시자로서의 뜻), `ServerAdmin`의 풀이가 없다(책 전체에도 MaxClients/MaxRequestWorkers가 없다) — 수정안: 줄별 해석 블록에 5~6줄 추가하고 문맥 표에 행 추가. "MaxRequestWorkers: 동시에 처리할 요청 수의 상한(2.2 이름 MaxClients). 너무 크면 메모리 고갈, 너무 작으면 연결 점유 공격에 쉽게 찬다" 수준. 문제편에 단답 1문제 추가 권고 — 근거: 출제 범위 기준표 SECTION 09 "기타 웹서버 보안 대책(아파치)".
- [심각도: 보완] C-11. 2·4·5·6절 — 2026판 가이드의 Web Application 분야 대응 항목(디렉터리 인덱싱 DI, 관리자 페이지 노출 AE, 정보 누출 IL, 에러 페이지 적용 미흡 EP, 데이터 평문 전송 SN, 불필요한 Method 악용 WM)을 1절 지도 표 아래에 한 줄 표로 연결할 것. 특히 6절 robots.txt는 IL 항목의 조치 1번("robots.txt … META 태그로 검색엔진 인덱싱 차단")이 근거 조문이다. 실기 답안의 용어 "디렉터리 인덱싱"·"관리자 페이지 노출"은 이쪽 항목명이다 — 근거: guide.txt 29345행 목록, 30817행.
- [심각도: 보완] C-12. 5절 669~676행 ServerTokens 표 — 가이드 WEB-16 표는 OS 행에 "기본값"이라고 적는다. 수험생이 가이드를 대조할 때 혼동하므로 비고에 "가이드 표는 OS를 기본값으로 적는다(옛 RHEL 계열 배포 설정 기준). Apache 자체 기본값은 Full" 한 줄 추가.
- [심각도: 보완] C-13. 7절 1116~1121행 — 가이드 WEB-09 Step 2(`chown -R www-data:www-data /etc/apache2/ /var/www/ /var/log/apache2/`)와 WEB-14(`chown <Apache 계정>`·`chmod 750`)의 조치 예가 원고의 권고(root 소유)와 다르다는 사실을 한 문장으로 밝힐 것: "가이드 조치 예는 소유자를 실행 계정으로 바꾸지만, 판단 기준은 '불필요한 권한 제거'이며 실행 계정에 쓰기 권한이 남지 않게 하는 쪽이 원칙에 맞다." 문제 23 해설에도 같은 단서.
- [심각도: 보완] C-14. 5절 645·653행 Server 헤더 `Apache/2.4.62 (Rocky Linux) OpenSSL/3.2.2 PHP/8.3.15`와 8절 1294행 `[proxy_fcgi:error] … AH01071` — Server 헤더의 PHP 토큰은 mod_php가 붙이고, AH01071은 PHP-FPM(proxy_fcgi) 구성에서 나온다. 한 서버의 출력으로는 맞지 않는다 — 수정안: Server 헤더 예에서 `PHP/8.3.15`를 빼고(X-Powered-By는 FPM에서도 나온다) "mod_php를 쓰는 서버는 PHP 버전도 여기에 붙는다"를 주석으로. 문제 28 (나) 줄도 같이.
- [심각도: 보완] C-15. 3절 319~323행 — Allow 헤더의 메서드 나열 순서는 Apache 판·빌드마다 다르다는 구절 추가(3장 판정 3번).
- [심각도: 보완] C-16. 4절 549행 `-rw-r-----. 1 root apache 122 …` — bcrypt 해시 한 줄은 "이름:" + 60자 + 줄바꿈이므로 webadmin·opsadmin 두 줄이면 140바이트다 — 수정안: 122 → 140.
- [심각도: 보완] C-17. 8절 "오류 로그로 보완하기"(1291~1303행) — 4절과 문제 27의 인증 무차별 대입을 오류 로그로 확인하는 줄이 없다. `[auth_basic:error] … AH01617: user admin: authentication failure for "/admin/": Password Mismatch`, `AH01618: user … not found` 한 줄씩 추가하면 "접근 로그의 %u + 오류 로그의 실패 사유" 대조가 완성된다(문구는 기억 근거, 넣기 전 확인).
- [심각도: 보완] C-18. 8절 1321행 — IIS `time-taken` 단위(밀리초)와, Nginx는 0바이트를 `0`으로 찍는다는 점(10절 접근 로그 행 1596의 "combined와 같은 필드" 옆)을 적어 둘 것. 5장 정정 판정의 근거가 독자에게도 보인다.

## 7. 지적 — 문제편

### 오류
- [심각도: 오류] P-1. 문제 27 로그 07행(446행) `192.0.2.77 - manager […] "GET /files/notice/2026/ HTTP/1.1" 200 1530` — 해설(476행)은 "08행 이후 %u가 -인 것은 업로드 경로에 인증이 걸려 있지 않기 때문"이라고 하는데, 07행도 같은 업로드 경로(/files/notice/2026/)다. 인증이 걸리지 않은 경로에서는 Apache가 Authorization 헤더를 해석하지 않으므로 %u는 `-`다. 지문 자료가 해설과 모순된다 — 수정안: 07행의 `manager`를 `-`로 바꾸고, 해설을 "07행 이후 %u가 -인 것은 /files/ 경로에 인증이 걸려 있지 않기 때문이다"로 고친다. 모범답안 (2)의 "탈취한 관리자 계정으로 … 업로드 경로를 요청해"는 "(인증 없이 열리는) 업로드 경로를 요청해"로 — 근거: mod_log_config %u("if the request was authenticated"), 인증 모듈은 Require·AuthType이 걸린 범위에서만 r->user를 채운다.

### 부정확
- [심각도: 부정확] P-2. 문제 30 모범답안 3번(594행) "MEDIUM을 넣은 스위트 문자열 때문이다", 채점 기준(601행) "3DES·MEDIUM 제거" — 3DES가 MEDIUM으로 분류된 것은 OpenSSL 1.1.0부터이고 그 전에는 HIGH였다. 또 1.1.0 이후 기본 빌드는 3DES를 아예 포함하지 않는다(로컬 3.0.13에서 `openssl ciphers MEDIUM`·`3DES` 모두 no cipher match). 원인을 MEDIUM 하나로 단정하면 버전에 따라 틀린다 — 수정안: 모범답안을 "스위트 문자열이 3DES를 명시적으로 빼지 않았기 때문이다(`HIGH:MEDIUM`은 OpenSSL 판에 따라 3DES를 포함한다)"로, 채점 기준을 "SSLCipherSuite에서 3DES 제외(!3DES 또는 ECDHE+AEAD만 나열) 2점"으로 — 근거: OpenSSL 1.1.0 변경 기록(기억 근거), 로컬 실행 결과.

### 보완
- [심각도: 보완] P-3. 문제 26 9행 수정안 "AllowOverride None" — 가이드 WEB-06 조치 예는 `AllowOverride AuthConfig`다. 채점 기준에 "AuthConfig(인증만 위임)도 정답" 명시.
- [심각도: 보완] P-4. 문제 28 (나) Server 헤더의 `PHP/8.3.15` — C-14와 같이 처리.
- [심각도: 보완] P-5. 문제 22·06 해설 — C-1에 따라 "가이드 Web Application 분야 '불필요한 Method 악용' 항목" 명칭을 한 번 적을 것.

정답 유일성: 30문제 재풀이 결과 P-1 외에 정답이 흔들리는 문제 없음. 검산: 문제 16 Base64(`webadmin:Qwer1234`) 일치, 문제 10·29 Order 판정 6칸 mod_access_compat 문서 표와 일치, 문제 27 시간 차 17분 35초·`whoami` 7바이트("apache\n")·상대 경로 세 단계 일치, 문제 15 필드 번호 일치, 문제 30 수정 스위트 문자열은 로컬 OpenSSL에서 ECDHE-GCM·CHACHA20 6종 + TLS 1.3 3종으로 해석됨.

## 8. 의견(확신 낮음, 반영은 선택)

- 의견 1. 9절 1383·1403·1491행 등 `C = KR, O = …` 표기는 OpenSSL 1.1.1~3.1 출력 형식이다(로컬 3.0.13과 일치). 3.2 이상은 `C=KR, O=…`로 등호 양쪽 공백이 없는 것으로 기억한다(미확인). 5절 예시 서버가 OpenSSL/3.2.2라 어긋날 수 있다. "출력 형식은 판에 따라 조금 다르다" 한 구절이면 충분하다.
- 의견 2. 문제 02 인정 답안 `Options None` — 지문이 "목록 자동 생성 기능만 끄도록"이라 None은 "만"에 어긋난다는 이의가 가능하다. 지문에 "심볼릭 링크 설정은 고려하지 않는다"가 있어 방어는 되지만, None은 인정 답안에서 빼거나 "다른 옵션도 함께 꺼짐"을 채점 기준에 적는 편이 깔끔하다.
- 의견 3. 7절 ⑭(994행) `<FilesMatch "\.(php|phtml|phar|jsp|cgi|pl|py)$">`는 `shell.php.jpg`(다중 확장자 + AddHandler)나 `.php5`·`.pht`를 놓친다. "확장자 나열은 차단 목록이라 빠짐이 생긴다. 근본은 그 경로에서 처리기를 끄는 것(`SetHandler none`·`php_admin_flag engine off`, FPM은 해당 경로를 넘기지 않기)" 한 줄을 권한다.
- 의견 4. 기준표 SECTION 09 "기타 웹서버 보안 대책"에 웹 방화벽(ModSecurity)을 기대하는 독자가 있을 수 있다. k16(보안장비)으로 넘긴다는 한 줄 링크면 족하다.
- 의견 5. 9절 1406행 인증서 유효기간 90일 예시는 타당하다. CA/B 포럼의 최대 유효기간 단축 일정(2026-03-15부터 200일, 2027-03-15부터 100일, 2029-03-15부터 47일. 기억 근거)을 "만료 관리와 자동 갱신" 옆에 한 구절로 넣으면 자동 갱신 권고의 이유가 선다.

## 9. GLOSSARY 관련(확정 작업 아님, 참고)

- 집필자 추가 후보 중 "접근 로그"는 이미 있음(1069행, 이칭 없음). "액세스 로그" 이칭 추가는 OUTLINE 표기와 맞아 타당.
- "디렉터리 리스팅/이칭 디렉터리 인덱싱"(1390행): 2026판 가이드는 웹 서비스 분야에서 "디렉터리 리스팅", Web Application 분야에서 "디렉터리 인덱싱"을 쓴다. 현행 주표기·이칭 유지가 맞다.
- "로봇 배제 표준"(7행): RFC 9309 제목이 Robots Exclusion Protocol이라 이칭 "로봇 배제 프로토콜" 유지가 맞다.

---

상태: 완료
담당 파일: book/reports/k12-review.md (원고 2개는 읽기만 함)
한 일: WEB-01~26 전 항목 대조(지도 표 26행 불일치 0), 가이드와 다르게 쓴 4곳 판정(4곳 모두 집필자 판단 타당), 확인 필요 9건 판정(9건 모두 사실상 맞음, 단서 2건), Combined·%b 규칙 판정, 필기 정정 후보 위치 8곳 특정, 문제 30개 재풀이. 지적 오류 1·부정확 10(개념 9[C-8은 미확인·선택], 문제 1)·보완 12(개념 9, 문제 3)·의견 5.
검사 결과: Apache 공식 문서 6종 WebFetch 대조(ServerTokens Context/Default, ServerSignature, TraceEnable 405, Limit의 TRACE·HEAD, Options 혼용 오류, LimitRequestBody 기본값, AllowOverride, ErrorDocument, %b·%u·%s, Order 판정표, Dav, AllowMethods), 로컬 OpenSSL 3.0.13으로 CSR·x509·modulus 해시 출력 형식과 스위트 문자열 확인.
확인 필요: 기억 근거로 판정한 것 — AH 메시지 문구, mod_dav 컬렉션 Allow, Nginx TRACE 405, Tomcat 기본값, IIS 기본 필드, nmap 등급, VirtualHost 안 ServerTokens 오류 문구, Nikto UA 형식, OpenSSL 3.2 DN 표기, CA/B 포럼 일정, RFC 9309 절 번호. Alias 문맥(C-8)은 WebFetch 결과와 기억이 달라 미확인.
다음 사람에게: 먼저 고칠 것은 P-1(문제 27 07행 %u)과 C-1·C-3·C-4. C-10(MaxRequestWorkers·KeepAlive 등 지시자 풀이)은 분량이 느는 보강이라 집필자에게 따로 맡길 것. 필기 정정 8곳(s23 개념 2·문제 1, s28 개념 2·문제 2, k18 1)은 각 장 담당이 해설의 "0바이트" 인용과 함께 고친다. 집필자 보고서의 "s22 14절 예시"에는 해당 줄이 없다.
