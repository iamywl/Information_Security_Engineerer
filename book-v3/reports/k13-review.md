# k13 이메일 보안: 실기편 검수(review)

상태: 완료
담당 파일: book/reports/k13-review.md (검수 대상: silgi/concepts/k13-email-sec.html, silgi/problems/k13-email-sec-problems.html — 원고는 고치지 않음)

## 대조한 원문
- sendmail 소스(8.15.2, 8.16.1, 8.17.1, 8.18.1의 srvrsmtp.c·main.c·sendmail.h·cf/m4/proto.m4, RELEASE_NOTES) — 로그·배너·VRFY·-d0 출력 형식 문자열, PRIV_GOAWAY 비트.
- OpenDKIM opendkim-genkey 스크립트(상류 master).
- Postfix postconf(5) 현행 매뉴얼.
- RFC 9989(DMARC, 2026-05), RFC 9990(집계 보고서) 원문. RFC 7208·6376·8301은 원고 수치와 대조(8301은 기억 근거).
- KISA 「2026 주요정보통신기반시설 기술적 취약점 분석·평가 방법 상세가이드」 PDF(KISA 누리집 postSeq=22)를 내려받아 U-45~U-48, U-62 전문 대조.
- 직접 재계산: base64 5건, DKIM bh 3건(simple·relaxed·빈 본문), 유닉스 시각 3건, /26·/28 대역, SPF 조회 11회 2건, Received 시각 환산 3건. 모두 원고와 일치.

## 1. 집필자 "확인 필요" 6건 판정

| # | 항목 | 판정 | 근거 |
|---|---|---|---|
| 1 | sendmail SASL 로그 | **수정 필요(아래 A-1, A-2)** | 성공 로그는 `sm_syslog(LOG_INFO, NOQID, "AUTH=server, relay=%s, authid=%.128s, mech=%.16s, bits=%d")` — 필드 순서·이름은 원고와 일치하나 **큐 ID가 붙지 않는다**(NOQID). 실패 로그는 8.15.2에서 `"AUTH failure (%s): %s (%d) %s, relay=%.100s"`로 **user= 없음**. `, user=`는 8.16.1에서 추가(RELEASE_NOTES "Log user= for failed AUTH attempts if possible"). 8.16.1 이상에서는 원고의 `…checkpass failed, user=kim, relay=[…]` 순서가 맞다 |
| 2 | VRFY 허용 시 응답 | 조건부 맞음(보완 B-3) | srvrsmtp.c: 전체 이름(GECOS)이 없으면 `250 2.1.5 <user@host>`, 있으면 `250 2.1.5 전체이름 <user@host>`. root는 보통 GECOS가 "root"라 `250 2.1.5 root <root@mx.example.com>` |
| 3 | `sendmail -d0 -bt` 출력 | 맞음 | main.c: `Version %s` → ` Compiled with:` → 빈 줄 → `============ SYSTEM IDENTITY (after readcf) ============` → `(short domain name) $w`, `(canonical domain name) $j`, `(subdomain name) $m`, `(node name) $k` 순. 원고 발췌와 일치 |
| 4 | opendkim-genkey .txt 형식 | 맞음(보완 B-5) | 상류 스크립트 출력: `s2025._domainkey<TAB>IN<TAB>TXT<TAB>( "v=DKIM1; k=rsa; "` 다음 줄부터 `"p=…"`를 250자씩, 끝에 `)  ; ----- DKIM key s2025 for example.com` 주석. `h=`는 `-h` 옵션을 줄 때만 들어간다. 일부 배포판 패키지는 `h=sha256;`을 기본으로 넣는다(기억 근거) |
| 5 | Postfix 릴레이 거부 554 5.7.1 | 조건부 맞음(보완 B-2) | postconf(5): `relay_domains_reject_code` 기본 554는 `reject_unauth_destination`일 때. Postfix 2.10 이상의 `smtpd_relay_restrictions` 기본값은 `permit_mynetworks, permit_sasl_authenticated, defer_unauth_destination`이라 손대지 않은 서버는 `454 4.7.1 … Relay access denied`를 낸다. 원고 883행 설정은 reject_unauth_destination이므로 974행·문제 28의 554와 모순은 없다 |
| 6 | 배너의 ESMTP 자동 삽입 | 맞음 | srvrsmtp.c 주석 `/* output the first line, inserting "ESMTP" as second word */`. `$j`만 남기면 `220 mx.example.com ESMTP`. 그림 K13-11 캡션·문제 08 해설 그대로 둔다 |

부수 확인: `goaway`는 `PRIV_GOAWAY = 0x0000ffff | PRIV_NOREFLECTION`이고 restrictqrun은 0x00020000이므로 **포함되지 않는다**. 원고 812·900행, 문제 05·26의 판정이 맞다. novrfy 252 2.5.2, noexpn 502 5.7.0 문구도 소스와 일치.

## 2. 지적 — 개념편

### A. 오류·부정확
- [심각도: 오류] 개념편 989·1002행(6절 maillog, `AUTH=server` 줄) — `sendmail[4999]: 5251F0D9004999: AUTH=server, …`처럼 큐 ID를 붙였으나 sendmail은 이 줄을 큐 ID 없이 찍는다 — 두 줄 모두 `Mar  5 02:58:31 mx sendmail[4999]: AUTH=server, relay=[198.51.100.90], authid=kim, mech=LOGIN, bits=0`으로 고치고, 1008행 해설에 "이 줄에는 큐 ID가 없으므로 같은 프로세스 번호(sendmail[4999])의 뒤따르는 from= 줄로 발송분을 잇는다"를 한 문장 추가 — sendmail 8.15.2~8.18.1 srvrsmtp.c `sm_syslog(LOG_INFO, NOQID, "AUTH=server, …")`, sendmail.h `#define NOQID ""`.
- [심각도: 부정확] 개념편 987행, 996~1000행(AUTH failure의 `user=kim`과 `grep -o 'user=[^,]*'` 집계) — 이 장의 서버 버전은 8.15.2(164·835행)인데 8.15.2의 실패 로그에는 user= 필드가 없어 996행 명령은 아무것도 세지 못한다 — 택일: (가) 979행 설명에 "sendmail 8.16.1 이상의 형식. 그 이전 버전은 user= 없이 relay=만 남는다"를 덧붙인다(권장, 계정별 집계 실습을 살린다). (나) 8.15.2에 맞춰 user=를 빼고 집계를 `grep -o 'relay=\[[0-9.]*\]'`로 바꾼다. 어느 쪽이든 "AUTH failure는 LogLevel 10 이상(8.15 이하) / 9 이상(8.16 이후, 기본값 9)에서 남는다"를 .tip에 한 줄 — 8.15.2 소스 `"AUTH failure (%s): %s (%d) %s, relay=%.100s"`(LogLevel > 9), 8.16.1 이후 `"…%s%s%.*s, relay=…"` + `LOG_AUTH_FAIL_USER ", user="`(LogLevel >= 9).
- [심각도: 부정확] 개념편 986행(및 2절 196행·그림 K13-12와 무관, 로그 줄만) — `relay=[198.51.100.90]`처럼 역방향 이름이 없는 접속이면 실제 거부 문구는 `550 5.7.1 <b@example.org>... Relaying denied. IP name lookup failed [198.51.100.90]`이다 — 로그 줄을 이 문구로 바꾸거나 relay=를 `relay=host90.isp.example [198.51.100.90]`처럼 이름 있는 형태로 바꾼다. 993행 `grep 'Relaying denied'` 집계는 어느 쪽이든 그대로 동작한다 — cf/m4/proto.m4 `R<FAIL> $#error $@ 5.7.1 $: "550 Relaying denied. IP name lookup failed " $&{client_name}`. (필기 s22 개념편 1063행 부근 maillog 3행도 같은 형태다. 참고만.)
- [심각도: 부정확] 개념편 431행(3절 openssl 해설) — "Verify return code: 0 (ok): 서버 인증서의 이름이 접속한 이름과 맞고 신뢰 체인 검증이 통과했다" — openssl s_client는 기본으로 호스트 이름을 대조하지 않는다. 0 (ok)는 체인 검증 결과뿐이다 — "Verify return code: 0 (ok)는 신뢰 체인 검증 통과를 뜻한다. 이름 일치는 depth=0의 CN·SAN을 눈으로 대조하거나 `-verify_hostname mail.example.com` 옵션을 줘야 검사된다"로 수정 — openssl s_client(1) -verify_hostname 설명.
- [심각도: 부정확] 개념편 877행 — "postconf -n은 기본값과 다르게 바꾼 설정만 보여 주므로" — -n은 main.cf에 명시한 설정을 보여 준다(기본값과 같게 적어도 나온다) — "main.cf에 명시한 설정만"으로 수정 — postconf(1) "-n: Show only configuration parameters that have explicit name=value settings in main.cf".

### B. 보완
- [심각도: 보완] 개념편 847행 — "-d0는 디버그 수준 0으로" — "-d0는 디버그 범주 0(수준 1, -d0.1과 같다)으로 버전·컴파일 옵션·시스템 식별 정보를 찍고"로 — sendmail -d범주.수준 문법, main.c `tTd(0, 1)`.
- [심각도: 보완] 개념편 974행, 883행 — Postfix의 554는 reject_unauth_destination일 때다 — 974행 끝에 "Postfix 2.10 이상의 기본값(defer_unauth_destination)을 그대로 쓰는 서버는 `454 4.7.1 … Relay access denied`로 일시 거부한다. 4xx든 5xx든 250이 아니면 중계는 막힌 것이다" 추가. 문제 28 해설에도 같은 한 줄 — postconf(5) smtpd_relay_restrictions 기본값, relay_domains_reject_code.
- [심각도: 보완] 그림 K13-11(861행) `250 2.1.5 <root@mx.example.com>` — 캡션에 "계정에 전체 이름이 등록되어 있으면 `250 2.1.5 전체이름 <주소>`로 이름까지 나온다"를 덧붙인다(정보 노출 범위를 보여 주는 실기 포인트) — srvrsmtp.c printvrfyaddr.
- [심각도: 보완] 개념편 825행 U-46 "양호 기준" 칸 — "일반 사용자의 q 옵션 실행이 제한됨"은 원문의 점검 내용 문구다. 양호 기준 원문은 "일반 사용자의 메일 서비스 실행 방지가 설정된 경우" — 칸 제목이 양호 기준이므로 원문 문구로 바꾸고 괄호로 "(q 옵션 제한)"을 둔다 — 2026 상세가이드 U-46 판단 기준. (U-45·U-47·U-48 항목명·중요도·양호 기준·조치 예, U-62의 SMTP 포함은 원문과 일치.)
- [심각도: 보완] 개념편 1370~1375행, 1388~1394행(8절 키 레코드) — ① .txt 끝의 `; ----- DKIM key s2025 for example.com` 주석이 실제 출력에 있다는 점, ② 키 레코드 태그 표에 `h=`(허용 해시 알고리즘, 예 h=sha256)와 `s=`(서비스 유형, 기본 *)가 빠졌다. 배포판에 따라 genkey 출력에 `h=sha256;`이 들어가므로 표에 h= 한 줄을 넣는다 — RFC 6376 3.6.1, opendkim-genkey 스크립트.
- [심각도: 보완] 개념편 1621~1645행(집계 보고서 XML) — 필수 요소(version, report_id, 첫 record의 auth_results 등)를 뺀 발췌인데 표시가 없다 — 코드 블록 앞 문장에 "(발췌)"를 넣는다 — RFC 9990 부록 A 스키마. 네임스페이스·testing·discovery_method·disposition pass의 뜻은 원문과 일치.
- [심각도: 보완] 빠진 것 ① RBL(DNSBL) 조회 — 실기 SECTION 10 "이메일 인증 기술(스팸 방지)"에서 SPF·DKIM·DMARC와 함께 묻는 단답 소재인데 개념편에 한 번도 나오지 않는다(문제 21 모범답안에만 RBL 등장). 6절 끝에 역순 IP 질의 실습 한 덩어리(`dig +short 77.100.51.198.zen.example-rbl. A` → 127.0.0.x면 등재, sendmail `FEATURE(dnsbl)`·Postfix `reject_rbl_client`)와 콘텐츠 필터(SpamAssassin 점수) 한 줄을 넣고 필기 s22 6절로 링크.
- [심각도: 보완] 빠진 것 ② 메일 큐 점검·정리 — 문제 28 모범답안이 `postsuper -d`를 쓰는데 개념편에는 큐 조회·삭제 명령이 없다(postsuper는 825행 chmod 예에만). 6절 로그 분석 뒤에 `mailq`(=`sendmail -bp`), 큐 위치 `/var/spool/mqueue`, Postfix `postqueue -p`·`postsuper -d 큐ID` 서너 줄 추가. U-46이 왜 큐를 보호하는지와도 이어진다.

## 3. 지적 — 문제편
- [심각도: 보완] 문제 28 (3) 모범답안 `grep -o 'unknown\[[0-9.]*\]'` — 역방향 이름이 있는 접속(`host.example[IP]`)을 세지 못한다. 문제는 "IP별로"를 묻는다 — `grep 'SASL LOGIN authentication failed' /var/log/maillog | grep -oE '\[[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+\]' | sort | uniq -c | sort -rn`을 모범답안으로 하고 현재 답은 인정 답안으로 내린다(`\[[0-9.]*\]`만 쓰면 `smtpd[3502]`의 PID까지 잡히므로 점 포함 패턴이어야 한다는 점을 해설에 한 줄).
- [심각도: 보완] 문제 28 해설 — 554 5.7.1은 reject_unauth_destination 설정일 때이며 기본값(defer_unauth_destination)이면 454 4.7.1이라는 한 줄(개념편 B 둘째 항목과 같은 내용).
- 정답 유일성: 30문제 모두 재풀이. 01~18 단답의 정답은 유일하다. 03(goaway 인정), 05(restrictqrun,goaway 인정), 06(.db 생략형 인정)은 인정 답안이 적절히 열려 있다. 11(/26 = .0~.63, pass / neutral), 13(11회 → permerror), 26(U-46 취약·U-48 양호), 27(시간 역전 1시간), 29(문제점 5개), 30(정렬 실패 해석) 계산·판정 이상 없음.
- 표준 개정 위험: 17·18·29·30은 RFC 9989 기준임을 문제 문장("현행 표준")과 해설에서 밝히고 있어 문제없다.

## 4. 원문과 일치 확인(수정 불필요)
- DMARC(RFC 9989): 태그 11개와 기본값, sp·np 승계 순서, fo 네 값, t=y 한 단계 낮춤, psd y/n/u, p 누락 시 rua 유효하면 p=none(4.10.1), 트리 탐색 8회 질의와 psd 태그에서 멈춤, 조직 도메인 = 레코드가 있는 가장 짧은 이름, MAIL FROM 신원만 사용(3.2.4), DNS 오류 시 정책 미적용(5.3.6), 표시 이름 공격은 범위 밖(11.4), t=y/n ↔ pct=0/100(A.6), 외부 보고 허락 레코드 `<도메인>._report._dmarc.<수신처>` "v=DMARC1"(RFC 9990).
- SPF(RFC 7208): 기본 결과 neutral, include 결과표(5.2), 조회 10회·void 2회, 레코드 복수 = permerror, TXT 255바이트 분할, SPF 타입 99 폐지.
- DKIM(RFC 6376·8301): c 기본 simple/simple, 단일 값이면 본문 simple, bh 값 3건, 빈 p= = 폐기, t=y·t=s, 과다 서명 설명, 키 길이 요건.
- sendmail: novrfy 252·noexpn 502 문구, 기본 인사말 `$j Sendmail $v/$Z; $b`, goaway 범위, access 조회 순서, check_rcpt 거부 로그 골격, Received의 ESMTPS/A/SA.
- Postfix: smtpd·cleanup·qmgr·lmtp 로그 형식, NOQUEUE reject 형식, sasl_method/sasl_username, master.cf submission 줄.
- MTA-STS·TLS-RPT·DANE(TLSA 3 1 1) 레코드 문법.
- 필기 s22 반영본(5~9절): 포트(465 RFC 8314), RFC 9989·pct 삭제, VRFY/EXPN 응답 문구, Postfix 설정 줄, access 예, maillog 형식 — 충돌 없음.

## 5. 의견(확신 낮음·선택 사항)
- KISA 원문 U-48 참고란은 goaway를 "authwarnings, noexpn, novrfy, noveb(원문 오타), needmailhelo, needexpnhelo, needvrfyhelo, nobodyreturn 통합"으로 적는다. sendmail 소스·op.me는 nobodyreturn을 goaway에서 제외한다. 원고 812행은 "… 등"으로 써서 어느 쪽과도 충돌하지 않으니 그대로 두는 편이 안전하다. 시험이 KISA 문구를 그대로 낼 수 있으므로 .trap에 "가이드는 nobodyreturn까지 적지만 restrictqrun은 어느 쪽에서도 포함되지 않는다" 한 줄을 넣을지는 집필자 판단.
- 개념편 1661행 "p=를 반드시" — RFC 9989에서 p는 RECOMMENDED이고 누락 시 처리 규칙이 있다(1517행 각주에 이미 설명). "p=를 명시한다(빠지면 none 취급)" 정도로 누그러뜨리면 각주와 어조가 맞는다.
- 3절 openssl 실습에 "s_client 대화 중 줄 첫 글자가 R·Q면 재협상·종료로 해석되므로 RCPT TO를 치려면 `-quiet`(또는 `-ign_eof`)를 준다"는 .tip을 넣으면 실습 재현성이 좋아진다.
- "SMTP 메일 형식" 범위에서 MIME 구조(Content-Type: multipart, boundary, base64 첨부)를 읽는 예가 없다. 헤더 분석 문제에서 첨부 확장자 위장(이중 확장자, Content-Disposition filename)을 묻는 경우에 대비해 4절에 짧은 예를 넣을 수 있다. 분량(151KB)이 이미 기준을 넘으므로 우선순위는 낮다.
- sendmail 큐 ID는 시각을 부호화한다(연·월·일·시·분·초 + 일련 2자 + PID 6자리). 548행 `5240C5A1004411`은 시각과 맞지만 186행·981행 등은 시각과 맞지 않는다. 시험과 무관하므로 고칠 필요는 없다.

## 완료 지점
- 확인 필요 6건 판정, 개념편 1~11절, 문제 01~30, KISA·RFC·s22 대조 모두 끝.

```
상태: 완료
담당 파일: book/reports/k13-review.md
한 일: 확인 필요 6건 원문 판정(맞음 2, 조건부 맞음 3, 수정 필요 1), 개념편 지적 13건(오류 1·부정확 4·보완 8), 문제편 지적 2건(보완 2), 의견 5건. 30문제 재풀이, 계산 14건 재계산
검사 결과: SPF·DKIM·DMARC 문법·판정은 RFC 7208·6376·9989·9990과 일치. KISA 2026 U-45~U-48·U-62 원문과 일치(U-46 양호 기준 문구만 보완). 필기 s22와 충돌 없음. 정답 논란 문제 없음
확인 필요: 배포판 opendkim 패키지의 h=sha256 기본 출력 여부(기억 근거), RFC 8301 키 길이 문구(기억 근거)
다음 사람에게: 집필자는 A절 5건(특히 989·1002행 AUTH=server 큐 ID 삭제, 987·996행 user= 버전 주석)을 먼저 고치고, B절의 RBL·메일 큐 보완은 분량을 보아 6절에 넣는다. 필기 s22 개념편 1063행 부근 Relaying denied 로그도 같은 형태(역방향 이름 없음)이니 s22를 다시 손볼 때 참고
```
