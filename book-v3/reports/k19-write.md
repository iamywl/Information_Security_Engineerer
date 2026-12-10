상태: 완료

# k19 major-vulns 신규 집필 보고서

담당 파일: book/silgi/concepts/k19-major-vulns.html, book/silgi/problems/k19-major-vulns-problems.html

## 완료 지점
- 개념(실습)편 완료: 13절, 그림 K19-1~26, 약 148KB.
- 문제편 완료: 단답 18·서술 7·실무 6 = 31문제, 그림 K19-P1, 약 71KB.
- 검사 완료(아래). 남은 일 없음.

## 한 일
- 개념편 절: 1 취약점 사례를 읽는 틀(구현/설계/노출 분류, CVE 표) / 2 Shellshock 원리 / 3 공격 경로·접근 로그·error_log·Snort / 4 점검(시험 명령, changelog, CGI 탐색)·WAF·침해 확인 / 5 Heartbleed 원리(필드 배치, 계산 예) / 6 패킷 판독·Snort·nmap·lsof DEL·대응 순서 / 7 POODLE·BEAST·Lucky 13(하향 재시도, 블록 바꿔치기 식, SCSV, s_client -fallback_scsv) / 8 CRIME·BREACH·FREAK·Logjam·DROWN·Sweet32(dhparam, Postfix·Dovecot 설정) / 9 ssl-enum-ciphers 판독 → 사례 → Apache 지시어, 설정 전후 / 10 NTP monlist(모드 7 바이트 배치, 피해자 tcpdump, 반사기 쪽 ntpdc monlist 해석, ntp.conf, Snort, hashlimit) / 11 SSDP(M-SEARCH, 응답 판독, ss, iptables)·Memcached(-U 0, -l) / 12 공통 대응(주체별, 상위 ACL, uRPF, 계산) / 13 한눈에 정리.
- `.deep` 3개(Shellshock 패치 이력과 공격 표면 축소, Heartbleed 로그 무흔적·64KB, POODLE 식과 비용). `.motive` 6개, 절마다 `.tip`·`.trap`.
- 익스플로잇 코드·페이로드 작성법은 넣지 않음. 공격 문자열은 로그에 찍힌 형태(무해한 id/uname/echo)와 탐지 시그니처 수준만, 다운로드 명령은 "(이하 생략)"으로 잘랐다.
- 원어 병기: 개념편 첫 등장 누락 40 → 0, 문제편 25 → 0(해설에만 병기, 문제 문장에는 없음).
- 문제 난이도: 하 5·중 16·상 10. 빈출(hot) 10개. 로그·덤프·설정을 주는 문제 다수(01, 02, 04, 06, 07, 10, 26~30), 그림 문제 1(21).
- 수치 검산: Heartbleed 응답 16,403B(16,384+19, TCP 16,413B), 65,535 주장 시 65,554B → 레코드 5개 → 65,579B; Sweet32 2³²블록×8B=2³⁵B=32GiB; NTP 100Mbps×556.9≈55.7Gbps, 50Mbps×556.9=27,845Mbps; SSDP 10Gbps/30.8≈324.7Mbps; NTP 예시 44,000/234≈188배; ASCII 덤프(GET /mypage, <!DOCTYPE html>); NTP 첫 바이트 0x17/0xd7/0x97 비트 분해; Snort content/distance/within·byte_test 오프셋.

## 검사 결과
- 태그 짝: 두 파일 오류 0(처음에 `</dev/null`이 종료 태그로 파싱되어 `&lt;/dev/null`로 수정).
- SVG XML 파싱: 개념 26개·문제 1개 모두 통과. id 중복 0. 인라인 style·script 없음.
- 렌더(rsvg-convert): 27개 전부 렌더해 확인. 겹침 2곳(K19-14 서버 상자 글자 넘침, K19-22 라벨이 화살표와 겹침) 수정 후 재확인.
- check_terms.py: 누락 0 / 옛 표기 0 (두 파일). 보류 7은 CBC·마스킹·BCP·확장 ACL 동형이의어로, 문맥상 맞는 쪽(Cipher Block Chaining, Best Current Practice 등)을 썼다.
- --parens: 잇댐 0·겹침 0(POODLE 식은 Dᵢ 표기와 p.eq로 정리). --splits: 0.
- 문제 수: 단답 18, 서술 7, 실무 6. 빠른 정답표 31행, 해설과 일치 재확인.

## 확인 필요
- Apache error_log의 `malformed header from script '…': Bad header: …` 문구는 형식 예시로 썼다(AH 코드 생략, 실제는 헤더 값이 짧게 잘려 찍힐 수 있음) — 개념편 3절, 문제 04.
- nmap 스크립트 출력(ssl-heartbleed, ssl-poodle, sslv2-drown, ntp-monlist)은 확신 있는 줄만 두고 나머지는 "(생략)" 처리. ssl-enum-ciphers의 `(dh 1024) - A` 등급은 스크립트 판에 따라 다를 수 있다고 본문에 밝힘 — 개념편 9절, 문제 28.
- `ntpdc -n -c monlist` 출력 머리줄(remote address / port / local address / count / m / ver / rstr / avgint / lstint)과 시간 초과 메시지(`***Request timed out`)는 기억에 의존 — 개념편 10절, 문제 29.
- tcpdump `-q`가 UDP 123 패킷을 NTP로 해석하지 않고 `UDP, length N`으로만 찍는다는 점 — 개념편 10절, 문제 29.
- `env | grep -A1 hello` 출력의 `BASH_FUNC_hello%%=() {  echo …`(공백 두 칸) 형식 — 개념편 2절.
- 패치 1단계 bash 경고 문구(`bash: warning: x: ignoring function definition attempt`, `bash: error importing function definition for `x'`) — 개념편 2절.
- 취약 bash가 값의 처음 네 글자 `() {`를 정확히 검사했다는 서술 — 개념편 2절 심화.
- CVE 번호(본문 사용): 2014-6271, 2014-7169, 2014-0160, 2014-3566, 2011-3389, 2012-4929, 2015-0204, 2015-4000, 2016-0800, 2016-2183, 2013-5211. 모두 확신하는 값이지만 검수 때 한 번 대조할 것을 권한다.
- US-CERT TA14-017A 수치(NTP 556.9, SSDP 30.8, Memcached 10,000~51,000)는 필기 SECTION 19 그림과 같은 값을 썼다.

## 필기 정정 후보
- 없음. (k08 개념편의 그림 번호 "K8-n"과 "실기 CHAPTER 19" 표기는 일괄 정리 대상이고 담당 밖이라 고치지 않았다.)

## GLOSSARY 추가 후보
- CVE(Common Vulnerabilities and Exposures; 이미 한 행에 언급), CVSS(Common Vulnerability Scoring System), CGI(Common Gateway Interface)
- BEAST, CRIME, BREACH, FREAK, Logjam, DROWN(Decrypting RSA with Obsolete and Weakened eNcryption), Sweet32, Lucky 13, ROBOT(Return Of Bleichenbacher's Oracle Threat)
  - 원고에는 원어 확장을 DROWN·ROBOT만 썼다. BEAST·CRIME·FREAK의 약어 풀이는 확신이 없어 넣지 않았다(검수자 확인 후 GLOSSARY에서 정할 것).
- TLS_FALLBACK_SCSV(Signaling Cipher Suite Value), 다운그레이드 공격(Downgrade Attack), 하트비트 확장(Heartbeat Extension), 버퍼 과다 읽기(Buffer Over-read), 수출용 암호 스위트(Export Cipher Suite), DTLS(Datagram TLS)
- 코드 주입(Code Injection), 공격 표면(Attack Surface), 파서(Parser), 공유 라이브러리(Shared Library)
- KoD(Kiss-o'-Death), monlist, M-SEARCH, SSDP 증폭 공격(SSDP Amplification Attack), Memcached 증폭 공격
- 스크러빙 센터(Scrubbing Center; 이칭 세척 센터 — k07·필기 s19에서 이미 섞어 씀)

## style.css
- 부족한 점 없음(기존 클래스만 사용).

## 다음 사람에게
- 검수 때 "확인 필요"의 출력 형식 항목을 실제 도구로 대조하면 좋다. 단정하기 어려운 곳은 이미 "(생략)", "형식 예시", "판에 따라 다를 수 있다"로 낮춰 두었다.
- k08 8절 끝의 "실기 CHAPTER 19" 링크 대상이 이 장이다.

상태: 완료
담당 파일: book/silgi/concepts/k19-major-vulns.html, book/silgi/problems/k19-major-vulns-problems.html
한 일: 개념편 13절·그림 26개·.deep 3개, 문제편 31문제(단답 18·서술 7·실무 6, 그림 1), 원어 병기 누락 65 → 0
검사 결과: 태그·SVG 27개·id·렌더 통과, check_terms 누락 0/옛 표기 0, --parens 0, --splits 0
확인 필요: 도구 출력 형식 몇 가지(error_log 문구, ntpdc monlist 머리줄, nmap 스크립트 출력 세부, bash 경고 문구), CVE 번호 대조
다음 사람에게: 검수 시 위 출력 형식을 실제 도구로 대조, GLOSSARY 추가 후보 반영
