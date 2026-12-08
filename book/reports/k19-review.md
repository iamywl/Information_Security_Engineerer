상태: 완료

# k19 major-vulns 검수 보고서

대상: book/silgi/concepts/k19-major-vulns.html(개념편), book/silgi/problems/k19-major-vulns-problems.html(문제편)
검수 범위: 개념편 1~13절 전부, 문제 01~31 전부, k19-write.md "확인 필요" 전 항목. 줄 번호는 검수 시점 파일 기준.

## 완료 지점
- 전 구간 판정 완료. 남은 일 없음(반영은 집필자 몫).

## 집계
- 오류 1건(4곳 + 문제편 1곳 연동), 부정확 8건, 보완 9건, 의견 4건.
- CVE 11건: 전부 NVD와 일치(오기 0).
- 증폭 배수: 필기 s19 그림 19-32와 같은 출처·같은 값(불일치 0).
- 익스플로잇 코드·페이로드 작성법: 없음(아래 "익스플로잇·페이로드 판정").

## 1. CVE 11건 전수 대조 (NVD API 2.0 원문, 2026-12-08 조회)

| CVE | 원고의 대상·설명 | NVD 기술 요지 | 판정 |
|---|---|---|---|
| CVE-2014-6271 | Shellshock, GNU Bash, 함수 정의 뒤 명령 실행 | GNU Bash through 4.3, trailing strings after function definitions, "ShellShock" | 일치 |
| CVE-2014-7169 | 6271의 불완전 수정 후속 | incomplete fix for CVE-2014-6271 (bash43-025까지) | 일치 |
| CVE-2014-0160 | Heartbleed, OpenSSL 1.0.1~1.0.1f, 1.0.1g 수정 | OpenSSL 1.0.1 before 1.0.1g, Heartbeat buffer over-read | 일치 |
| CVE-2014-3566 | POODLE, SSL 3.0 CBC 패딩 | SSL protocol 3.0, nondeterministic CBC padding, padding-oracle | 일치 |
| CVE-2011-3389 | BEAST, 연쇄 IV | CBC mode with chained initialization vectors, "BEAST" | 일치 |
| CVE-2012-4929 | CRIME, TLS 압축 길이 | TLS 1.2 and earlier, compressed data length, "CRIME" | 일치 |
| CVE-2015-0204 | FREAK, (OpenSSL) 클라이언트 구현 결함 | OpenSSL client code만 해당, RSA-to-EXPORT_RSA downgrade | 일치(원고의 "(OpenSSL)" 한정 표기도 NVD 범위 주석과 맞음) |
| CVE-2015-4000 | Logjam, DHE_EXPORT, 규격 결함 | TLS protocol 1.2 and earlier, DHE_EXPORT, "Logjam" | 일치 |
| CVE-2016-0800 | DROWN, SSLv2 RSA 복호 오라클 | SSLv2 protocol, Bleichenbacher RSA padding oracle, "DROWN" | 일치 |
| CVE-2016-2183 | Sweet32, 3DES 64비트 블록 생일 공격 | DES and Triple DES, birthday bound, "Sweet32" | 일치 |
| CVE-2013-5211 | NTP monlist, 4.2.7p26 이후 제거 | ntpd before 4.2.7p26, REQ_MON_GETLIST(_1), exploited Dec 2013 | 일치 |

공개 연도(그림 K19-2)도 NVD 게시일·공개 시점과 어긋나지 않는다(CVE-2013-5211의 NVD 게시일은 2014-01-02로, 원고 109~111행의 "번호 연도 ≠ 공개 연도" 설명과 부합).

## 2. 증폭 배수 출처 대조

- CISA(US-CERT) TA14-017A 원문 표: NTP 556.9, SSDP 30.8, Memcached 10,000 to 51,000, DNS 28 to 54, CharGEN 358.8, SNMPv2 6.3. 원고 값(개념편 1050·1192·1296~1310·1434행, 문제 15·17·18·23·29) 전부 일치.
- 필기 s19 개념편 그림 19-32(1440~1472행)도 같은 경보(TA14-017A)·같은 값(NTP 556.9, SSDP 30.8, Memcached ~51,000). k19와 불일치 없음.
- 계산 재검산: 100×556.9=55,690Mbps, 10,000÷30.8≈324.7Mbps, 750,000÷15=50,000, 44,000÷234≈188.0, 50×556.9=27,845Mbps(문제 29), Heartbleed 16,403=16,384+19·TCP 16,413, 65,554→레코드 5개→65,579(문제 27), Sweet32 2³²×8=2³⁵B=32GiB, id 출력 48바이트, Snort distance/within·byte_test 오프셋 — 모두 맞다.

## 3. 지적 사항

### 오류

- [심각도: 오류] 개념편 11절 그림 K19-24(1271행 "IP 단편 다수"), 그림 K19-25(1309행 "하나의 거대한 응답(단편화)"), 자주 틀리는 점(1326행 "Memcached 응답은 IP 단편으로 쪼개져 오므로 뒤 단편에는 포트가 없다. 포트 11211로만 거르면 단편이 남는다"), 13절 표(1422행 "거대한 단편 응답") — Memcached의 UDP 응답은 IP 단편이 아니다. memcached는 UDP 프레임 헤더(8바이트: 요청 ID·순번·총 데이터그램 수·예약)를 붙여 응답을 최대 약 1,400바이트짜리 **독립된 UDP 데이터그램 여러 개**로 나눠 보낸다. 각 데이터그램은 MTU 이내라 단편화되지 않고 모두 출발지 포트 11211을 갖는다. 따라서 "뒤 단편에는 포트가 없어 포트 필터에 안 걸린다"는 진술은 Memcached에 대해 틀렸다(DNS·CLDAP처럼 한 데이터그램이 MTU를 넘는 벡터에만 맞는 말). — 수정안: K19-24 "약 1,400B UDP 수백 개", K19-25 "약 1,400바이트 데이터그램 수백 개(모두 src 11211)", 1422행 "출발지 포트 11211, 1,400바이트 UDP 연속", 1326행은 삭제하거나 "Memcached 응답은 IP 단편이 아니라 약 1,400바이트 UDP 데이터그램 여러 개로 온다. 모두 출발지 포트 11211이라 포트로 고를 수 있다. 뒤 단편에 포트가 없는 문제는 DNS·CLDAP처럼 응답 하나가 MTU를 넘어 단편화되는 벡터의 이야기다"로 교체. — 근거: Cloudflare "Memcrashed" 분석(2018-02) tcpdump `IP x.x.x.x.11211 > …: UDP, length 1400`, "The majority of packets are 1400 bytes in size"; memcached protocol.txt의 UDP 프레임 헤더(기억 근거).

### 부정확

- [심각도: 부정확] 문제 31 해설(문제편 574행) "큰 응답의 뒤 IP 단편에는 포트가 없어 이 줄에 걸리지 않는다는 한계" — 이 문제의 벡터는 NTP monlist(440바이트)와 SSDP(수백 바이트)로 둘 다 단편화되지 않는다. 문맥상 틀린 한계를 적은 셈이다. — 수정안: "이 ACL은 공격 중의 임시 조치다. (참고: DNS·CLDAP처럼 응답이 MTU를 넘어 단편화되는 벡터에서는 뒤 단편에 포트가 없어 포트 조건 줄에 걸리지 않는다. NTP·SSDP 응답은 단편화되지 않아 해당 없다.)" — 근거: monlist 응답 UDP 440바이트, SSDP 응답 300바이트 안팎(원고 자체 수치).
- [심각도: 부정확] 개념편 10절 tcpdump 출력 1108행 `UDP, length 72`와 1113행 "마지막이 짧은(72) 것" — monlist 응답 패킷은 모드 7 헤더 8바이트 + 항목(72바이트)×n이다(440 = 8 + 72×6). 마지막 패킷도 8 + 72k라서 72는 나올 수 없는 크기다. — 수정안: `length 80`(항목 1개) 또는 `length 152`(항목 2개)로 바꾸고 해설에 "440 = 헤더 8 + 항목 72바이트 × 6"을 한 줄 추가. — 근거: ntp_request.h의 info_monitor_1 72바이트, 항목 6개/패킷(원고의 "440바이트 × 100개 = 600항목" 계산과도 같은 전제).
- [심각도: 부정확] 개념편 10절 ntp.conf 예(1147~1151행)와 1158행 "disable monitor: 목록 수집 자체를 끈다", 문제 16 해설(242행), 문제 23 조치(367행), 문제 29 (3)(519행) — `restrict … limited`가 한 줄이라도 있으면 ntpd는 빈도 제한용으로 모니터링을 계속 켜 두므로, `limited`와 `disable monitor`를 함께 쓴 권장 설정에서는 "목록 수집이 꺼진다"가 성립하지 않는다. 이 조합에서 monlist를 실제로 막는 것은 `noquery`다. — 수정안: 1158행에 "단, restrict에 limited가 있으면 빈도 제한을 위해 목록 수집이 유지되므로 disable monitor만 믿지 않는다. 외부 질의 차단은 noquery가 맡는다"를 추가. 문제 16 (나) 정답 `disable monitor`는 그대로 두되 해설에 같은 단서를 한 문장 추가. — 근거: ntp.conf(5) "A history of clients is kept using the monitoring capability of ntpd. Thus, monitoring is always active as long as there is a restriction entry with the limited flag."(FreeBSD 10.0 man 원문 확인), ntp_monitor.c의 mon_start/mon_stop(MON_RES 비트가 남으면 mon_enabled 유지, 소스 확인).
- [심각도: 부정확] 개념편 8절 nmap sslv2-drown 출력 898행 `|     State: VULNERABLE` — 이 스크립트는 ssl-heartbleed·ssl-poodle과 달리 vulns 보고 형식이 아니라 구조화 출력이어서 소문자 `state:`이고 계층도 다르다. — 수정안:
  ```
  | sslv2-drown:
  |   ciphers:
  |     …(생략)
  |   vulns:
  |     CVE-2016-0800:
  |       title: OpenSSL: Cross-protocol attack on TLS using SSLv2 (DROWN)
  |       state: VULNERABLE
  |       …(생략)
  ```
  그림 K19-20(996~997행)의 sslv2-drown 칸은 "SSLv2 supported"로 적혀 있어 수정 불필요. — 근거: nmap/scripts/sslv2-drown.nse의 @output(원문 확인).
- [심각도: 부정확] 문제 01 로그(문제편 30행, `"() { :;}; echo; /usr/bin/id"` 응답 200·48)와 해설 37행 "48바이트(id 한 줄 크기)", 문제 26 ③(417행, 200·86)과 모범답안 424행 "크기 86바이트가 uname -a 한 줄 출력 크기와 맞다" — 개념편 274행은 "exit가 없으면 주입한 명령 뒤에 스크립트가 평소대로 돌아 그 출력까지 본문에 붙는다"고 설명한다. 두 문제의 문자열에는 exit가 없으므로 응답 크기가 "명령 한 줄 크기"와 같을 수 없다. 개념편과 문제편이 서로 어긋난다. — 수정안(택1): (a) 문제 지문에 "평소 status.cgi(hello.cgi) 응답 크기는 N바이트"를 주고 근거를 "평소 크기보다 명령 출력 한 줄만큼 크다"로 바꾼다(권장, 문자열을 더 다듬지 않아도 됨). (b) 개념편 2행과 같은 문자열(끝에 exit)로 맞춘다. — 근거: 개념편 3절 274행 자체 설명, bash는 환경 파싱 뒤 스크립트를 계속 실행.
- [심각도: 부정확] 개념편 7절 심화 700행 "요청마다 IV와 키 흐름이 달라" — CBC 블록 암호에는 키 흐름(Keystream)이 없다. 같은 파일 918행에서는 RC4의 키 흐름을 옳게 쓰고 있어 혼동을 준다. — 수정안: "시도마다 연결이 새로 맺어져 세션 키와 IV가 달라지므로". (거절되면 연결이 끊겨 새 핸드셰이크가 일어난다는 점이 1/256 독립 시행의 근거다.) — 근거: POODLE 원 논문(Möller·Duong·Kotowicz, 2014)의 설명(기억 근거).
- [심각도: 부정확] 개념편 12절 그림 K19-26(1343행 "BCP 38 Egress"), 문제 24 모범답안 ③(문제편 384행 "BCP 38, Egress 필터링") — BCP 38(RFC 2827)의 제목과 내용은 "Network Ingress Filtering", 곧 ISP가 가입자 쪽에서 **들어오는** 패킷의 출발지를 검증하는 것이다. 자기 망 경계에서 나가는 쪽을 거르는 Egress 필터링은 같은 목적의 다른 자리(가입자 망 관점)다. 개념편 1392행은 둘을 함께 적어 맞고, 필기 s19 834행·GLOSSARY 1226행도 "Ingress 필터링"으로 적는다. 그림과 문제 24만 Egress 하나로 적어 어긋난다. — 수정안: 그림 "BCP 38(Ingress 필터링)·uRPF", 문제 24 "[BCP 38 Ingress 필터링(Ingress Filtering), 자기 망 경계의 Egress 필터링(Egress Filtering), uRPF]". 개념편 1400행 "BCP 38은 자기 망에서 나가는 위조 출발지를 막는 것"은 "ISP가 가입자 쪽에서 들어오는 위조 출발지 패킷을 받는 자리에서 버리는 것(가입자 망에서 보면 나가는 쪽)"으로 다듬는다. — 근거: RFC 2827 제목·2절(기억 근거), 필기 s19 834행.
- [심각도: 부정확] 개념편 3절 error_log 예(279행)와 4절 점검 환경(344~347행 bash-4.1.2-15.el6_4, 즉 RHEL 6·httpd 2.2) — 279행의 `[cgi:error] [pid …] [client IP:port] malformed header from script 'status.cgi': Bad header: …`는 Apache **2.4** 형식으로는 정확하다(아래 5절 판정). 그러나 같은 사고의 서버로 이어지는 4절은 RHEL 6(httpd 2.2)이고, 2.2는 형식이 다르다. — 수정안: 281행 해설에 "위는 Apache 2.4 형식이다. 2.2에서는 `[Thu Sep 25 03:12:44 2014] [error] [client 203.0.113.66] malformed header from script. Bad header=uid=48(apache) gid=48(apache): status.cgi` 꼴로 찍힌다"를 한 줄 추가하거나, 4절 패키지 예를 2.4 계열 배포판(el7 bash 패키지)으로 바꾼다. — 근거: httpd 2.4.x server/util_script.c 원문 확인, 2.2 문구는 기억 근거.

### 보완

- [심각도: 보완] 개념편 12절 계산 표 1385행 "요청 패킷 234바이트(예시)" 대 "440바이트 응답" — 234는 ntpdc monlist 요청의 이더넷 프레임 크기(UDP 페이로드 192 + UDP 8 + IP 20 + 이더넷 14)이고 440은 UDP 페이로드다. BAF는 요청·응답을 같은 계층(통상 UDP 페이로드)으로 재야 한다. — 수정안: "요청 UDP 페이로드 192바이트(예시)"로 바꿔 44,000 ÷ 192 ≈ 229배로 고치거나, 표 아래에 "BAF는 요청·응답을 같은 기준(UDP 페이로드)으로 잰다"를 한 줄 추가. write 보고서의 검산 항목(188배)도 함께 바뀐다. — 근거: Rossow, "Amplification Hell"(NDSS 2014)의 BAF 정의(UDP 페이로드 비, 기억 근거).
- [심각도: 보완] 개념편 1절 표 88·93·95행과 8절 902행 "OpenSSL도 수정판으로" — 실기 답안에서 요구되는 패치 버전이 Heartbleed(1.0.1g)·NTP(4.2.7p26)만 적혀 있다. — 수정안: Shellshock "Bash 4.3 이하 전 판(NVD: through 4.3), 배포판 보안 업데이트로 수정", FREAK "OpenSSL 0.9.8zd·1.0.0p·1.0.1k에서 수정", DROWN "OpenSSL 1.0.1s·1.0.2g에서 SSLv2 기본 비활성화"를 표나 해당 절에 추가. — 근거: NVD CVE-2014-6271·CVE-2015-0204·CVE-2016-0800 기술문(원문 확인).
- [심각도: 보완] 개념편 6절 ssl-heartbleed 출력 583행 `|_      https://cve.mitre.org/…` — 실제 출력은 References 아래 3줄이고 마지막 줄(`|_`)은 cvedetails 주소다. — 수정안: `|       https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-0160` 다음에 `|_      …(생략)`. 581행 생략 표시 앞에 `|     Description:`을 두면 실물과 같다. — 근거: ssl-heartbleed.nse @output(원문 확인).
- [심각도: 보완] 개념편 10절 ntp-monlist 출력 1137~1138행 — "목록이 나오면 취약"만 있어 판독 연습이 안 된다. — 수정안: 실제 형식 두 줄을 넣는다. `|   Public Clients (597)` / `|       4.79.17.248     68.70.72.194 …(생략)`. 마지막 줄 형식 `|_      127.0.0.1 seen 1949869 times. last tx was unicast v2 mode 7`도 문제 소재가 된다. — 근거: ntp-monlist.nse @output(원문 확인).
- [심각도: 보완] 개념편 10절 1111행 `-q` 설명 — `-q` 없이 잡으면 tcpdump는 monlist 응답을 `NTPv2, Reserved, length 440`으로 찍는다(로컬 합성 pcap으로 확인). 시험 지문이 이 꼴일 수 있다. — 수정안: "-q가 없으면 같은 패킷이 `NTPv2, Reserved, length 440`처럼 찍힌다(모드 7을 tcpdump가 Reserved로 표시)" 한 줄 추가.
- [심각도: 보완] 개념편 8절 859행 `SSLOpenSSLConfCmd DHParameters` "(Apache 2.4.8 이상)" — OpenSSL 1.0.2 이상과 함께 빌드된 경우에만 쓸 수 있다. — 수정안: "(Apache 2.4.8 이상 + OpenSSL 1.0.2 이상)". — 근거: mod_ssl 문서 SSLOpenSSLConfCmd 호환성 항목(기억 근거).
- [심각도: 보완] 개념편 7절 정의 646행 "세 공격 모두 공격자는 중간자 위치에…" — 이 문장 앞에서 이름이 나온 공격은 POODLE·BEAST 둘뿐이다(Lucky 13은 절 제목과 뒤 표에만 있음). — 수정안: 정의에 "Lucky 13은 CBC 레코드의 MAC 검사 시간 차를 쓰는 타이밍 부채널 공격이다" 한 문장을 넣고 "세 공격 모두"를 유지.
- [심각도: 보완] 개념편 7절 표 754행 BEAST 서버 조치 — 실제로 BEAST를 무력화한 것은 브라우저의 1/n−1 레코드 분할이었다. 서술형에서 "클라이언트 쪽 완화"를 묻는 경우에 대비해 한 구절을 둔다. — 수정안: 772행 끝에 "브라우저는 레코드를 1바이트와 나머지로 나눠 보내는 1/n−1 분할로 완화했다" 추가. — 근거: 기억 근거.
- [심각도: 보완] 개념편 4절 395행 `ss -tnp` 출력 `users:((".x",pid=6630,fd=3))` — RHEL 6의 iproute는 `users:((".x",6630,3))` 꼴이다. 위 error_log 형식 지적과 같은 원인(예시 환경의 판 혼합)이므로 환경을 2.4 계열로 통일하면 함께 해소된다.

### 용어

- [심각도: 보완] "스크러빙 센터"(개념편 1347행 그림, 문제편 383행)와 "세척 센터"(개념편 1392행)가 한 장 안에서 섞여 있다. GLOSSARY에 행이 없다. 다른 장 현황: 필기 s19 개념편 "스크러빙 센터" 3회, 실기 k07 "세척 센터" 1회. — 수정안: 주표기 "스크러빙 센터(Scrubbing Center)", 이칭 "세척 센터"로 GLOSSARY에 한 행 추가하고 k19 1392행을 "스크러빙 센터"로. k07의 1곳은 담당 밖(메인 세션 반영). "세척 요청"(동사형, 1177행·383행)은 그대로 둬도 된다.
- GLOSSARY 추가 후보 중 약어 풀이(집필자가 확신 없어 보류한 것, 기억 근거): BEAST = Browser Exploit Against SSL/TLS, CRIME = Compression Ratio Info-leak Made Easy, BREACH = Browser Reconnaissance and Exfiltration via Adaptive Compression of Hypertext, FREAK = Factoring RSA Export Keys. Logjam·Sweet32·Lucky 13은 약어가 아니다. GLOSSARY 확정은 이번 작업 범위가 아니므로 쓰지 않았다.

## 4. k19-write.md "확인 필요" 판정

| 항목 | 판정 | 근거 |
|---|---|---|
| Apache error_log `malformed header from script '…': Bad header: …` | 2.4 형식으로 정확. AH 코드가 없는 것도 맞다(소스에 "Intentional no APLOGNO"). 헤더 값은 `%.30s`로 30자에서 잘리는데, 원고의 `uid=48(apache) gid=48(apache)`가 정확히 30자(끝 공백 포함) 이내라 실물과 같다. 단 2.2 형식은 다름(위 부정확 항목) | httpd 2.4.x util_script.c 원문 |
| `ntpdc -n -c monlist` 머리줄 | 정확(공백 수까지 일치) | ntpdc_ops.c 2001~2003행 원문 |
| `192.0.2.10: timed out, nothing received` / `***Request timed out` | 정확 | ntpdc.c 687·1097행 원문 |
| tcpdump `-q`의 `UDP, length N` | 정확 | 합성 pcap을 로컬 tcpdump로 재현 |
| nmap ssl-heartbleed 출력 | 줄 내용 정확, 끝줄 표시만 보완 | nse @output |
| nmap ssl-poodle `State: VULNERABLE` (그림 K19-20) | 정확 | nse @output |
| nmap sslv2 `SSLv2 supported` / `ciphers:` | 정확 | nse @output |
| nmap sslv2-drown | 부정확(소문자 state, vulns 계층) | nse @output |
| nmap ntp-monlist | 틀린 줄 없음, 실물 줄 추가 권장 | nse @output |
| ssl-enum-ciphers `(dh 1024) - A` | 정확. 현행 스크립트 채점식 0.43×kex(1024비트=0.8) + 0.57×cipher(128비트=0.8) = 0.80 → A(경계값). 3DES·RC4의 C도 일치. 본문의 "판에 따라 다를 수 있다" 단서는 유지 | ssl-enum-ciphers.nse score_cipher·letter_grade 원문 |
| `BASH_FUNC_hello%%=() {  echo …`(공백 두 칸) | 정확 | 로컬 bash로 재현 |
| 1단계 패치 경고 `bash: warning: x: ignoring function definition attempt` / `bash: error importing function definition for `x'` | 정확(기억 근거: bash43-025 적용판의 알려진 출력, Red Hat 공지 예시와 같음). 원문 재현은 못 함 | 미확인(재현 불가), 기억 근거 |
| 취약 bash가 값의 처음 네 글자 `() {`를 검사 | 정확(기억 근거: variables.c `STREQN ("() {", string, 4)`) | 기억 근거 |
| US-CERT TA14-017A 수치 | 정확 | CISA 원문 |

## 5. 익스플로잇·페이로드 판정

- 익스플로잇 코드, 공격 도구 사용법, 페이로드 조립 절차는 없다. 지적 대상 없음.
- 공격 문자열·바이트가 나오는 곳은 다음뿐이고 모두 공개 권고·IDS 시그니처 수준이다: (1) 배포판이 공지한 Shellshock 시험 명령(개념편 169행, 문제 02), (2) 접근 로그에 찍힌 형태의 헤더 문자열(id·uname·echo만, 다운로드 줄은 "(이하 생략)"), (3) Heartbleed 하트비트 요청 레코드 8바이트(532행, 문제 06·27), (4) monlist 요청 앞 4바이트(그림 K19-21), (5) M-SEARCH 표준 메시지(1220행). 핸드셰이크 구성, 위조 송신 방법, 반사기 수집 방법은 없다.
- 의견으로 한 가지만 아래에 둔다(274행).

## 6. 범위(실기 SECTION 16, OUTLINE)

- GNU Bash(Shellshock), SSL/TLS 취약점(Heartbleed·POODLE·BEAST·CRIME·BREACH·FREAK·Logjam·DROWN·Sweet32), NTP DDoS, SSDP DDoS 모두 원리·탐지·대응이 있다. 빠진 세부 주제 없음.
- 문제 정답 유일성: 31문제 모두 정답이 하나로 정해지거나 인정 답안으로 열려 있다. 논란 선지 없음. 문제 01·26·31은 위 부정확 항목 반영 필요.

## 의견 (확신이 낮거나 선택 사항)

- 개념편 3절 274행: "echo;로 빈 줄을 먼저 찍어 헤더를 끝낸 뒤…, 끝의 exit는…"은 로그 판독에 필요한 설명이지만 "결과가 응답 본문으로 나오게 하는 법"에 가장 가까운 대목이다. 공개 권고에 다 있는 내용이라 삭제를 요구하지는 않는다. 줄이고 싶으면 "exit" 설명을 "응답 크기가 명령 출력 크기와 같아지는 이유" 한 문장으로 줄일 수 있다(이 경우 문제 01·26은 수정안 (a)를 택한다).
- 개념편 6절 594~595행 lsof 예의 프로세스 이름 `postfix`: 실제 Postfix 프로세스 이름은 master·smtpd 등이다. `master`로 바꾸면 실물에 가깝다(문제 07도 같은 출력).
- 개념편 1절 111행 "CVE 번호의 연도는 번호가 할당된 해": CVE 규칙상 "ID가 예약(할당)된 해 또는 공개된 해"다. 현재 문장도 시험 답으로는 문제없다.
- 문제 08: ㅁ(세션 무효화·비밀번호 변경)을 한 항목으로 묶어 두어 "세션 무효화는 재시작 직후"라는 답(ㄷ→ㄹ→ㅁ→ㄴ→ㄱ)이 나올 수 있다. 채점 기준이 ㄷ·ㄹ<ㄴ, ㄴ<ㄱ만 보므로 감점은 없지만, 인정 답안에 한 줄 적어 두면 분쟁이 없다.

## 다른 장에 걸리는 것(고치지 않음)

- 실기 k07 개념편 "세척 센터" 1곳 — 주표기 통일 시 변경 대상.
- 필기 s19 개념편 834행(BCP 38 = Network Ingress Filtering)·그림 19-32(증폭 계수)는 k19와 일치. 정정 필요 없음.
- Memcached "IP 단편" 표현은 s19·k07에는 없다(k19에만 있음).

상태: 완료
담당 파일: book/reports/k19-review.md (검수 대상: book/silgi/concepts/k19-major-vulns.html, book/silgi/problems/k19-major-vulns-problems.html)
한 일: CVE 11건 NVD 전수 대조(오기 0), TA14-017A·s19 증폭 배수 대조(불일치 0), 도구 출력 14항목 원문·소스·로컬 재현으로 판정, 계산 13건 재검산, 지적 오류 1·부정확 8·보완 9·용어 1·의견 4
검사 결과: 오류 1건(Memcached 응답을 IP 단편으로 서술, 개념편 4곳), 부정확 8건(문제 01·26·31 해설, tcpdump length 72, limited+disable monitor, sslv2-drown 출력, 키 흐름, BCP 38 Egress, error_log 판 혼합). 익스플로잇·페이로드 없음
확인 필요: bash 1단계 패치 경고 문구와 `() {` 4글자 검사는 기억 근거(재현 불가). Apache 2.2 error_log 문구, memcached UDP 프레임 헤더, BAF 정의(UDP 페이로드 기준)도 기억 근거
다음 사람에게: 집필자는 오류 1건과 부정확 8건을 먼저 반영(문제 01·26은 수정안 (a) 권장). GLOSSARY에 "스크러빙 센터" 행과 BEAST·CRIME·BREACH·FREAK 풀이 추가는 메인 세션/GLOSSARY 검수에서 처리. k07 "세척 센터" 1곳은 통일 시 함께 변경
