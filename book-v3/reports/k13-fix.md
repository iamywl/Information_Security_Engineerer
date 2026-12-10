# k13 이메일 보안: 검수 반영(fix)

상태: 완료
담당 파일: silgi/concepts/k13-email-sec.html, silgi/problems/k13-email-sec-problems.html
입력: reports/k13-review.md(오류 1·부정확 4·보완 10·의견 5), reports/k13-qa.md(권고 4)

## 완료 지점
- review 지적 전부와 qa 권고(K13-16·20) 반영, 검사 통과. 남은 일 없음.

## 지적별 반영 결과 — review

| 구분 | 지적 | 반영 |
|---|---|---|
| A 오류 | 989·1002행 AUTH=server에 큐 ID | 두 줄 모두 큐 ID 삭제(`sendmail[4999]: AUTH=server, …`). 02:58 해설에 "이 줄에는 큐 ID가 없으므로 같은 프로세스 번호로 뒤따르는 from= 줄로 잇는다" 추가 |
| A 부정확 | 987·996행 user=와 8.15.2 불일치 | (가)+(나) 절충. 로그 도입 문장에 "U-45 조치로 8.16.1 이상으로 올린 서버라고 하자" 명시. 그림 K13-13 뒤에 새 h3 "버전에 따른 인증 실패 로그 차이": 8.15.2 형식 줄(user= 없음) 대비, 8.15.2용 IP별 집계 명령(`grep -o 'relay=\[[0-9.]*\]'`), LogLevel 조건(8.15 이하 10 이상, 8.16 이후 9 이상, 기본 9). 6절 .tip에도 LogLevel 한 줄 |
| A 부정확 | 986행 Relaying denied (역방향 이름 없음) | maillog 줄을 `… Relaying denied. IP name lookup failed [198.51.100.90]`로. 같은 이유로 6절 telnet 릴레이 시험 응답(198.51.100.66, `Hello [IP]`)도 같은 형태로 고치고, 이름 유무에 따른 문구 차이 한 단락 추가. 그림 K13-12(일반 모형)는 그대로 |
| A 부정확 | 431행 Verify return code 0 = 이름 일치 | "신뢰 체인 검증 통과만 뜻한다. 이름은 CN·SAN을 눈으로 대조하거나 -verify_hostname"으로 수정 |
| A 부정확 | 877행 postconf -n | "main.cf에 명시한 설정만(기본값과 같아도 적었으면 나온다)"으로 수정 |
| B 보완 | 847행 -d0 | "디버그 범주 0(수준 1, -d0.1과 같다)으로 버전·컴파일 옵션·시스템 식별 정보" |
| B 보완 | 974행 Postfix 554 조건 | 554는 reject_unauth_destination일 때, 2.10 이상 기본값(defer_unauth_destination)은 454 4.7.1, 둘 다 중계 차단 — 개념편 6절 bullet과 문제 28 해설에 추가 |
| B 보완 | 그림 K13-11 VRFY 응답 | 캡션에 GECOS 전체 이름 노출(`250 2.1.5 전체이름 <주소>`, root는 보통 `root <…>`) 추가 |
| B 보완 | U-46 양호 기준 문구 | 표 칸을 원문 "일반 사용자의 메일 서비스 실행 방지가 설정된 경우"(q 옵션 제한)로 |
| B 보완 | opendkim-genkey .txt 주석, 키 태그 h=·s= | .txt 예 끝에 `; ----- DKIM key s2025 for example.com` 추가와 주석 설명. `-h sha256`을 주면(배포판에 따라 옵션 없이도) h=sha256이 들어간다고 조건부로 서술(배포판 기본값은 단정하지 않음). 태그 표에 h=, s= 두 줄 추가 |
| B 보완 | 집계 보고서 XML 발췌 표시 | 코드 앞에 "(발췌, version·report_id 등과 첫 record의 auth_results 생략)" 문장 추가 |
| B 보완 | RBL(DNSBL) 조회 없음 | 6절에 h3 "RBL(DNSBL) 조회" 신설: 정의(원어 병기), 역순 IP dig 질의(A·TXT, 미등재 NXDOMAIN, 127.0.0.2 시험 항목), sendmail `FEATURE(`dnsbl')`, Postfix `reject_rbl_client`와 거부 로그 예, IP 평판 축·자기 IP 등재 확인, SpamAssassin 점수(기본 5.0)·X-Spam 헤더. 필기 s22 #s6 링크 |
| B 보완 | 메일 큐 점검·정리 없음 | 6절에 h3 "메일 큐 점검과 정리" 신설: 정의, `mailq`(=`sendmail -bp`) 출력 예, /var/spool/mqueue·clientmqueue, qf·df, `-qS/-qR/-qI`, sendmail은 전용 삭제 명령 없음(qf·df 삭제), Postfix `postqueue -p`(* active, ! hold), `postsuper -d 큐ID`, 발신자별 일괄 삭제 파이프, `postsuper -d ALL deferred`, 삭제 전 `postsuper -h` 보류. U-46·restrictmailq와 연결 |
| 문제편 보완 | 문제 28 (3) grep 패턴 | 모범답안을 `grep -oE '\[[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+\]'`로, 기존 `unknown\[…\]`은 인정 답안으로. 점 없는 패턴이 `smtpd[3502]`까지 잡는다는 해설 한 줄 |
| 문제편 보완 | 문제 28 해설 554/454 | 추가. 관련 개념에 큐 정리 절차(postqueue -p → postsuper -d -, 보류 -h)와 개념편 6절 링크 |

## 의견 반영 여부
| 의견 | 판단 |
|---|---|
| U-48 goaway에 nobodyreturn(KISA 참고란) | 반영. 5절 .trap의 goaway 항목에 "가이드 참고란은 nobodyreturn까지 넓게 적지만 어느 쪽이든 restrictqrun은 미포함" 한 문장 |
| "p=를 반드시" 어조 | 반영. "p=를 명시하고(빠지면 누락 처리 규칙에 따라 none으로 취급될 수 있어 …)" |
| s_client -quiet .tip | 반영. 3절 openssl 해설 뒤 .tip "실습 팁" |
| MIME 구조 예 | 미반영. 분량이 이미 기준 초과, 우선순위 낮음 |
| 큐 ID와 시각 불일치 | 미반영. 시험과 무관(검수자도 고칠 필요 없다고 판단) |

## 지적별 반영 결과 — qa
| 권고 | 반영 |
|---|---|
| K13-16 점선이 검증 상자 테두리를 스침 | 경로를 꺾은선(공개키 게시 오른쪽 → x=475 위로 → y=147 가로 → DNS TXT 조회 상자 아래)으로 바꿔 검증 상자를 비킴. 렌더 확인 |
| K13-20 화살촉이 상자에 맞붙음 | 네 상자 간격 10→18px, 화살표 길이 8→15px, 아래 두 줄 글자 18px 내림(viewBox 안). 렌더 확인 |
| K13-1, K13-14 | 미반영(QA도 오해 소지 없음·내용 문제 아님) |
| book-head 형식 | 개념편을 `실기편 · PART 3 애플리케이션 · K13`으로 고침. 문제편의 `실기편 문제 · …` 접두는 일괄 정리 대상이라 그대로 둠 |

## 기타 정합
- 11절 한눈에 정리: 로그 항목에 "AUTH=server 줄 큐 ID 없음, user=는 8.16.1부터" 추가, "큐·RBL" 항목 신설.
- 문제편: 서술·실무형이라 정답 분포 해당 없음. 문제 28 빠른 정답표 행("grep | grep -o | sort | uniq -c")은 새 답과도 맞아 그대로.

## 검사 결과
- 태그 짝·미닫힘 0, id 중복 0, 미정의 클래스 0(두 파일). SVG 22개 파싱 통과, figure/figcaption 22/22, `.deep` 6.
- 그림 K13-16·K13-20 rsvg-convert 렌더 확인: 겹침 없음.
- check_terms: 개념편 누락 1(STS = MTA-STS 오탐, 기존과 같음)·보류 2(TLS 동형이의, 기존), 문제편 누락 1(같은 STS 오탐). 새 글에서 잡힌 "IP 주소", "서비스 유형"(TOS 오탐)은 문구를 바꿔 해소. `--parens` 0, `--splits` 0.

## 확인 필요
- RBL Postfix 거부 로그 문구 `554 5.7.1 Service unavailable; Client host [IP] blocked using bl.example.org;` — 개념편 6절 RBL 코드 블록(기억 근거, postconf default_rbl_reply와 대조 권장).
- DNSBL 시험 항목 127.0.0.2 상시 등재 — 개념편 6절 RBL 코드 블록(기억 근거, DNSBL 운영 관례 문서와 대조 권장).
- SpamAssassin 기본 기준 5.0·`X-Spam-Status`/`X-Spam-Flag` 헤더 형식 — 개념편 6절 RBL 목록 셋째 항목(기억 근거).
- sendmail `mailq` 출력 머리줄 형식, `-qS/-qR/-qI`, clientmqueue 경로 — 개념편 6절 큐 블록(기억 근거, 형식만 예시).
- Postfix `postqueue -p` 출력과 일괄 삭제 파이프 — postsuper(1) 예제와 같은 형태로 기억함(대조 권장).
- 검수자에게서 이어받은 것: opendkim 배포판 패키지의 h=sha256 기본 출력 여부(원고는 조건부 서술), RFC 8301 키 길이 문구(8절, 원고 수정 없음).

## GLOSSARY 추가 후보
- 메일 큐	Mail Queue	—	MTA가 배달 전 메일을 보관하는 디렉터리	k13
- (RBL 행의 별칭 DNSBL은 이미 있음)

```
상태: 완료
담당 파일: book/silgi/concepts/k13-email-sec.html, book/silgi/problems/k13-email-sec-problems.html
한 일: review 지적 15건 전부 반영(오류 1·부정확 4·보완 10), 의견 5건 중 3건 반영, qa 그림 권고 2건(K13-16·20) 반영. 6절에 h3 3개 신설(버전별 인증 실패 로그, 메일 큐 점검·정리, RBL 조회), 문제 28 모범답안·해설 수정, book-head K13 형식
검사 결과: 태그·SVG 22·id·클래스 이상 없음, 그림 2개 렌더 확인, check_terms 실제 누락 0(STS 오탐만), --parens·--splits 0
확인 필요: RBL Postfix 거부 문구, DNSBL 127.0.0.2, SpamAssassin 5.0·헤더, mailq/postqueue 출력 형식(모두 6절, 기억 근거), opendkim h= 기본값·RFC 8301 문구(검수자 이월)
다음 사람에게: 필기 s22 개념편 1063행 부근 Relaying denied 로그도 역방향 이름 없는 형태(검수자 참고 사항, 필기라 미수정). 문제편 book-head 접두 '실기편 문제'는 일괄 정리 때 처리
```
