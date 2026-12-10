상태: 완료

# k19 검수 반영 보고서

입력: book/reports/k19-review.md(오류 1·부정확 8·보완 9·용어 1·의견 4), book/reports/k19-qa.md(경미 2)
대상: book/silgi/concepts/k19-major-vulns.html, book/silgi/problems/k19-major-vulns-problems.html

## 완료 지점
- 지적 전 항목 반영·판단 완료. 검사 통과. 남은 일 없음.

## 지적별 반영 결과

### 오류
| 지적 | 반영 |
|---|---|
| Memcached 응답을 IP 단편으로 서술(K19-24·K19-25·11절 trap·13절 표) | 반영. K19-24 "약 1,400B UDP 수백 개", K19-25는 한 덩어리 상자를 작은 데이터그램 상자 9개 + "… 수백 개"로 다시 그림, 캡션에 "IP 단편이 아니라 약 1,400바이트 UDP 데이터그램 수백 개, 모두 출발지 포트 11211" 추가. trap은 "IP 단편으로 온다고 쓰면 틀린다 → 8바이트 프레임 헤더, 독립 데이터그램, MTU 이내라 단편화 없음, 포트로 고를 수 있음. 뒤 단편에 포트가 없는 문제는 DNS처럼 응답이 MTU를 넘는 벡터 이야기"로 교체. 13절 표 "출발지 포트 11211, 약 1,400바이트 UDP 연속". 문제 31 해설도 같은 내용으로 맞춤 |

### 부정확
| 지적 | 반영 |
|---|---|
| 문제 31 "뒤 IP 단편에는 포트가 없다" | 반영. NTP 440B·SSDP 수백 B는 단편화되지 않아 모든 패킷에 포트가 있음 + DNS처럼 MTU를 넘는 벡터에서만 생기는 한계, Memcached는 해당 없음으로 교체 |
| tcpdump `length 72` | 반영. `length 152`(8 + 72×2)로 바꾸고 해설에 "440 = 8 + 72 × 6, 152 = 8 + 72 × 2, 길이−8이 72의 배수인지로 확인" 추가 |
| `limited` + `disable monitor` | 반영. 개념편 10절 disable monitor 설명에 "limited가 있으면 목록 수집 유지, 실제 차단은 noquery" 단서. 문제 16 해설(정답 그대로), 문제 23 조치 ②에 괄호 단서, 문제 29 (3)에 "이 설정엔 limited가 없어 disable monitor가 실제로 꺼짐, 고친 설정처럼 limited를 함께 쓰면 noquery가 차단" 추가 |
| sslv2-drown 출력 형식 | 반영. `ciphers:` / `vulns:` / `CVE-2016-0800:` / `title:` / 소문자 `state: VULNERABLE` 계층으로 교체. 그림 K19-20은 수정 불필요(검수 의견대로) |
| 문제 01·26 응답 크기 근거 | 수정안 (b) 채택: 문자열 끝에 `; exit`를 붙여 개념편 3절 2행과 같게 함(문제 01, 문제 26 ③). 해설에 "exit로 원래 스크립트가 돌지 않아 본문이 명령 출력 한 줄뿐 → 크기가 맞음"을 명시. 문제 01은 id 출력 48바이트 재검산(14+1+14+1+17+1=48). (a)는 스크립트 자체 출력·헤더까지 계산해야 해 지문이 복잡해져 택하지 않음 |
| 7절 심화 "키 흐름" | 반영. "시도가 틀리면 연결이 끊겨 새로 맺어지므로 시도마다 세션 키와 IV가 달라져"로 교체 |
| BCP 38 Egress 표기 | 반영. 그림 K19-26 "BCP 38(Ingress)", 문제 24 ③ "BCP 38 Ingress 필터링 — ISP가 가입자 쪽에서 들어오는 위조 출발지를 버림, 자기 망 경계의 Egress 필터링, uRPF". 12절 trap 문장을 "ISP가 가입자 쪽에서 들어오는 … 받는 자리에서 버림, 가입자 망에서 보면 나가는 쪽이라 가입자 경계에서 하면 Egress 필터링"으로 다듬음. 렌더 확인 |
| error_log 형식과 예시 환경 판 혼합 | 반영. 4절 점검 환경을 httpd 2.4 계열인 RHEL 7로 통일: `bash --version` 4.2.45, `rpm -q bash` → `bash-4.2.45-5.el7.x86_64`, 설명의 상류 판 번호도 4.2.45. error_log 해설에 "Apache 2.4 형식, 2.2는 꼴이 조금 다르지만 핵심 문구 malformed header from script는 같다" 한 구절 추가 |

### 보완
| 지적 | 반영 |
|---|---|
| BAF 234 대 440(측정 기준 불일치) | 반영. 계산표를 "요청 UDP 페이로드 192바이트, 44,000 ÷ 192 ≈ 229배"로 고치고 표 아래에 "같은 기준(UDP 페이로드)으로 잰다, 프레임 전체 234로 재면 작게 나온다" 문단 추가. 문제편에는 이 계산이 없어 변경 없음 |
| 패치 버전 | 반영. 1절 표 Shellshock 대상 "GNU Bash 4.3 이하 전 판", 표 아래에 수정판 기준 한 문단(Heartbleed 1.0.1g, ntpd 4.2.7p26, FREAK 0.9.8zd·1.0.0p·1.0.1k, DROWN 1.0.1s·1.0.2g, Shellshock은 배포판 변경 기록으로 판정). 8절 DROWN 조치 "OpenSSL 수정판(1.0.1s·1.0.2g 이상)" |
| ssl-heartbleed 출력 끝줄 | 반영. `Description:` 줄 추가, cve.mitre 줄을 `|`로, 마지막 `|_      …(생략)` |
| ntp-monlist 출력 실물 줄 | 반영. `Public Clients (597)`과 주소 줄, `|_ …(생략)` 추가 + 판독 설명 한 줄. 검수자가 예시로 든 마지막 줄(`127.0.0.1 seen … mode 7`)은 형식 확신이 부족해 넣지 않음 |
| tcpdump `-q` 없을 때 | 반영. "`NTPv2, Reserved, length 440`처럼 찍힌다(모드 7을 Reserved로 표시)" 추가 |
| SSLOpenSSLConfCmd 조건 | 반영. "(Apache 2.4.8 이상 + OpenSSL 1.0.2 이상)" |
| 7절 정의 "세 공격 모두" | 반영. Lucky 13 한 문장 정의 추가[타이밍 부채널(Timing Side Channel) 병기] |
| BEAST 클라이언트 완화 | 반영. 7절 trap BEAST 항목 끝에 1/n−1 분할(1/n−1 Record Splitting) 한 문장 |
| `ss -tnp` 출력 형식(RHEL 6) | 반영. 판별 문제 자체를 피하려 판에 따라 형식이 덜 달라지는 `netstat -tnp` 출력(`ESTABLISHED 6630/.x`)으로 교체, 설명에 "ss -tnp도 같은 정보" 병기. 문제 26 (3)도 "ss -tnp·netstat -tnp" |

### 용어
| 지적 | 반영 |
|---|---|
| 스크러빙 센터 / 세척 센터 혼용 | GLOSSARY에 행이 없어(결정 전) 장 안에서만 통일: 12절 tip "세척 센터" → "스크러빙 센터(Scrubbing Center)"(본문 첫 등장 병기), 문제 24에도 병기. 그림 K19-26은 원래 "스크러빙 센터". 동사형 "세척 요청"(10절 tip, 문제 24)은 검수 의견대로 유지. GLOSSARY 결정이 "세척 센터"로 나면 2곳만 되돌리면 됨 |
| BEAST·CRIME·BREACH·FREAK 풀이 | 본문 변경 없음(GLOSSARY 확정 대상). 아래 후보에 적음 |

### 의견
| 의견 | 판단 |
|---|---|
| 3절 exit 설명 축약 | 미반영. 문제 01·26을 (b)안(exit 포함)으로 맞췄으므로 응답 크기 근거로 이 설명이 필요함. 공개 권고 수준이라는 검수 판정도 같음 |
| lsof `postfix` → `master` | 반영. 개념편 6절과 문제 07 출력의 COMMAND를 `master`로, 설명·모범답안에 "master(Postfix 메일 서버의 주 프로세스), COMMAND 열은 프로세스 이름", 문제 07 인정 답안에 "httpd와 Postfix" 추가. 정답 취지 불변 |
| CVE 연도 문장 | 미반영(검수자도 시험 답으로 문제없다고 판정) |
| 문제 08 ㄷ→ㄹ→ㅁ→ㄴ→ㄱ | 반영. 인정 답안에 추가(채점 기준 충족, 감점 없음) + "비밀번호 변경은 새 키·인증서 뒤가 안전" 한 문장 |

### QA(k19-qa.md)
| 지적 | 반영 |
|---|---|
| K19-14 맨 아래 글줄을 수명선이 가로지름 | 반영. 수명선 끝 y 240 → 216(마지막 화살표 206 아래). 렌더 확인 |
| K19-17 맨 아래 글줄을 수명선이 가로지름 | 반영. 수명선 끝 y 350 → 304(양방향 화살표 296 아래). 위의 Finished 줄도 함께 해소. 렌더 확인 |

## 문제편 점검
- 문항 수·유형 변화 없음(31 = 단답 18·서술 7·실무 6). 실기편이라 정답 번호 분포 해당 없음. 빠른 정답표 31행 — 바뀐 문제(01·07·08·16·23·24·26·29·31)의 핵심 답은 그대로라 정답표 수정 불필요(재확인).

## 검사 결과
- 태그 짝 오류 0, 미닫힘 0, 중복 id 0, SVG 26+1 XML 파싱 통과.
- check_terms: 두 파일 누락 0·옛 표기 0·비괄호 0(보류 7은 기존과 같은 동형이의). --parens 0(작업 중 겹침 2건 생겨 문장 재구성으로 해소), --splits 0.
- 렌더: K19-14·17·24·25·26 확인, 겹침·넘침 없음.
- 익스플로잇·페이로드 추가 없음(추가한 것은 로그 문자열의 `; exit`뿐, 개념편 기존 문자열과 동일).

## 확인 필요
- RHEL 7.0 기본 bash 패키지 `bash-4.2.45-5.el7.x86_64` — 기억 근거(Shellshock 당시 RHSA 수정판이 4.2.45-5.el7_0.x 계열). 개념편 4절 첫 코드 블록.
- Apache 2.2 error_log에도 `malformed header from script` 문구가 들어 있다는 점 — 기억 근거(검수 보고서도 2.2 문구는 기억 근거). 개념편 3절 error_log 해설.
- memcached UDP 프레임 헤더 8바이트·약 1,400바이트 분할 — 검수 보고서 근거(Cloudflare 분석, protocol.txt 기억 근거). 개념편 11절 trap.
- ntp-monlist `Public Clients (597)` 줄 형식 — 검수 보고서의 nse @output 원문 확인에 따름.

## GLOSSARY 추가 후보
- 스크러빙 센터 | Scrubbing Center | 이칭 세척 센터(k07 1곳, k19 동사형 "세척 요청") — 주표기 결정 필요
- 1/n−1 분할 | 1/n−1 Record Splitting
- 타이밍 부채널 | Timing Side Channel(이미 있으면 무시)
- BEAST = Browser Exploit Against SSL/TLS, CRIME = Compression Ratio Info-leak Made Easy, BREACH = Browser Reconnaissance and Exfiltration via Adaptive Compression of Hypertext, FREAK = Factoring RSA Export Keys(검수 보고서 후보 그대로)

## 필기 정정 후보
- 없음.

상태: 완료
담당 파일: book/silgi/concepts/k19-major-vulns.html, book/silgi/problems/k19-major-vulns-problems.html
한 일: 오류 1(Memcached 단편 서술 4곳+문제 31)·부정확 8·보완 9 전부 반영, 용어 1 장 내 통일(GLOSSARY 결정 전), 의견 4 중 2 반영·2 미반영(사유 기재), QA 수명선 2건 수정. 그림 4개 수정(K19-14·17·24·25)·1개 글줄 수정(K19-26), 문제 9개 지문·해설 수정
검사 결과: 태그·SVG·id 0 오류, check_terms 누락 0·--parens 0·--splits 0, 수정 그림 5개 렌더 확인
확인 필요: RHEL 7 bash 패키지명, Apache 2.2 error_log 문구, memcached UDP 프레임 헤더(모두 기억 근거)
다음 사람에게: GLOSSARY에서 "스크러빙 센터/세척 센터" 주표기를 정하면 k19 2곳·k07 1곳을 맞출 것
