# k13 이메일 보안: 실기편 신규 집필(write)

상태: 완료
담당 파일: silgi/concepts/k13-email-sec.html, silgi/problems/k13-email-sec-problems.html

## 근거 자료
- RFC 9989(DMARC, 2026-05, Standards Track) 원문을 확인했다. 현행 태그는 v·p·sp·np·adkim·aspf·fo·rua·ruf·t·psd이고, 삭제된 태그는 pct·rf·ri다(부록 C.5.2). 그 밖에 확인한 내용: DMARC는 SPF 결과 중 MAIL FROM 신원만 쓴다(3.2.4). p가 없어도 rua가 유효하면 p=none으로 처리한다(4.10.1). DNS 트리 탐색은 최대 8회 질의한다(4.10). t=y는 정책을 한 단계 낮춘다(4.7). 표시 이름 공격은 DMARC 범위 밖이다(11.4). DNS 실패 시에는 정책을 적용하지 않는다(5.3.6). 집계 보고서 XML 예시(testing, np, discovery_method)는 RFC 9990 부록 B에서 확인했다.
- RFC 7208에서 확인한 것: 조회 제한 10회, void lookup 2회 권고(4.6.4).
- RFC 6376에서 확인한 것: c= 기본값 simple/simple, "c=relaxed"는 relaxed/simple, 빈 본문 simple 해시 frcCV1k9…
- RFC 8301에서 확인한 것: RSA 키는 1024비트 이상 의무, 2048비트 이상 권고. rsa-sha1 서명 금지.
- KISA 2026 상세가이드 Unix U-45~U-48 원문과 U-62를 대조했다. k04 작가가 scratchpad에 내려받은 원문 텍스트를 읽기만 했다. 대조한 항목: 항목명·중요도·양호 기준, sendmail/Postfix/Exim 조치 예, `restrictqrun, goaway` 예.
- 직접 계산한 값: base64 3건(Username:/Password:, AUTH PLAIN, jhlee/Spring@24), DKIM bh 3건(simple·relaxed·빈 본문, openssl로 재확인), 유닉스 시각 3건, Received 시간대 환산, SPF 대역 /26·조회 11회 계산.

## 완료 지점
- 개념편, 문제편, 검사까지 모두 끝냈다.

## 결과
- 개념(실습)편 `silgi/concepts/k13-email-sec.html`
  - 11절, 151KB(SVG가 59KB). 다른 실기 장 110~155KB와 같은 수준이다. AUTHORING-silgi의 60~120KB보다는 크다.
  - 그림 K13-1~K13-22(22개). 다룬 장면: 메일 경로·포트, MX 우선순위, SMTP 시퀀스, 응답 코드 구조, 봉투/편지지, AUTH LOGIN 도청, STARTTLS 스트리핑 전후, Received 누적, 위조 판별 절차, sendmail 설정 반영 경로, 조치 전후 응답, 릴레이 판정, 로그 공격 타임라인, SPF 평가 예, 조회 횟수 계산, DKIM 흐름, 정규화 예, 키 교체, DMARC 판정, DNS 트리 탐색, DMARC 단계 도입, BEC 타임라인.
  - `.deep` 6개: MTA-STS와 DANE의 신뢰 근거, Authentication-Results의 신뢰, 큐 처리·별칭 점검 이유, include는 조건이라는 점, l=와 과다 서명, DMARC 정책은 희망이라는 점(표시 이름·유사 도메인 포함).
  - 절마다 정의, 필기 s22 링크(#s5~#s9), 실제 명령·설정·로그·헤더, 줄별 해설, 판정 기준, `.tip`, `.trap`을 두었다.
- 문제편 `silgi/problems/k13-email-sec-problems.html`
  - 30문제: 단답 18(01~18), 서술 7(19~25), 실무 5(26~30). 빈출 표시 11개.
  - 난이도: 하 7, 중 11, 상 12.
  - 모든 문제에 모범답안, 채점 기준, 해설, 관련 개념을 넣었다. 단답형에는 인정 답안도 적었다. 빠른 정답표 30행.
  - 문제 문장에는 원어를 병기하지 않았다. 원어는 해설·관련 개념에만 있다.
  - 다 쓴 뒤 30문제를 모두 다시 풀었다. 확인한 계산·판정: 09 시각 환산, 11 /26 대역, 13 조회 11회, 26 goaway와 restrictqrun 판정, 27 시간 역전, 30 정렬 해석.
- 원어 병기: 장 단위 첫 등장 규칙을 적용했다. 개념편 리드에서 DNS·KISA·CII·취약점·SMTP·SPF·DKIM·DMARC를 병기하는 등이다.

## 검사 결과
- 태그 짝: 두 파일 모두 오류 0, 닫히지 않은 태그 0.
- SVG: 22개 모두 XML 파싱 통과. rsvg-convert로 PNG 렌더에도 22개 모두 성공했다(stdout으로만 받음).
- id 중복 0. 내부 앵커(#s1~#s11)와 필기 링크 파일이 모두 존재한다. style·fill 속성은 쓰지 않았다.
- 그림 기하 검사: 그림을 작성 표기에서 SVG로 변환하는 스크립트로 확인했다.
  - 글자가 상자를 넘치는지(폭 추정), 글자 간 겹침, 글자가 상자 경계에 걸치는지, 상자 간 부분 겹침, 선분이 글자를 지나가는지를 보았다.
  - 1건(그림 K13-9 상자 폭)을 고친 뒤 경고는 0이다.
- **육안 렌더 확인은 하지 못했다.** 작업 도중 scratchpad 사용이 중단되어 PNG 파일을 저장할 곳이 없었다. 위 기하 검사로 대신했다. qa-checker가 렌더 확인을 해야 한다.
- check_terms
  - 기본 검사: 개념편은 누락 1, 보류 2. 문제편은 누락 1.
    - 누락 2건은 모두 `MTA-STS` 안의 "STS"를 STS(Station-to-Station)로 잡은 오탐이다.
    - 보류 2건은 TLS 표제어 중복(전송 계층 보안 / 스레드 로컬 저장소)이다.
  - `--parens`: 두 파일 모두 0.
  - `--splits`: 두 파일 모두 0.

## 확인 필요
- sendmail의 SASL 로그 문자열 형식: 실패 `AUTH failure (LOGIN): authentication failure (-13) SASL(-13): … user=kim, relay=[…]`, 성공 `AUTH=server, relay=[…], authid=kim, mech=LOGIN, bits=0`. 버전에 따라 다를 수 있다 — 개념편 6절.
- sendmail에서 VRFY가 허용될 때의 응답 문자열 `250 2.1.5 <root@mx.example.com>`. 실제로는 전체 이름이 들어갈 수 있다 — 그림 K13-11.
- `sendmail -d0 -bt < /dev/null` 출력의 "SYSTEM IDENTITY (after readcf)" 블록 형식 — 개념편 5절. 첫 줄 `Version x.y.z`는 확실하다.
- opendkim-genkey가 만드는 .txt의 정확한 형식(`h=sha256;` 포함 여부 등) — 개념편 8절.
- Postfix 릴레이 거부의 기본 응답 코드 554 5.7.1(relay_domains_reject_code) — 개념편 6절, 문제 28.
- sendmail이 배너의 첫 낱말 뒤에 "ESMTP"를 자동으로 넣는 동작 — 그림 K13-11 캡션, 문제 08.

## 필기 정정 후보
- 없음. s22 5~9절과 서로 어긋나는 사실은 찾지 못했다.

## GLOSSARY 추가 후보
| 한글 | 원어 | 약어 | 비고 |
|---|---|---|---|
| 메일 제출 에이전트 | Mail Submission Agent | MSA | 본문 표기는 MSA |
| 봉투 | Envelope | | SMTP 봉투 주소 |
| 기회적 암호화 | Opportunistic Encryption | | STARTTLS |
| 암묵적 TLS | Implicit TLS | | 465·993·995 |
| STARTTLS 스트리핑 | STARTTLS Stripping | | |
| MTA-STS | SMTP MTA Strict Transport Security | MTA-STS | check_terms가 STS로 오탐함 |
| TLS-RPT | SMTP TLS Reporting | TLS-RPT | |
| DANE | DNS-Based Authentication of Named Entities | DANE | |
| 첫 사용 신뢰 | Trust On First Use | TOFU | |
| 확장 상태 코드 | Enhanced Status Code | | SMTP 5.7.1 등 |
| 배너 그래빙 | Banner Grabbing | | |
| 그레이리스팅 | Greylisting | | 필기 s22에도 나옴 |
| 정규화 | Canonicalization | | DKIM. "정규화(Normalization)"와 구별 필요 |
| 식별자 정렬 | Identifier Alignment | | 원고 표기는 "정렬", "정렬 관계" |
| 작성자 도메인 | Author Domain | | DMARC |
| 공개 접미사 도메인 | Public Suffix Domain | PSD | DMARC psd 태그 |
| 집계 보고서 | Aggregate Report | | DMARC rua |
| 실패 보고서 | Failure Report | | DMARC ruf |
| 디렉터리 수집 공격 | Directory Harvest Attack | DHA | |
| 비즈니스 이메일 침해 | Business Email Compromise | BEC | |
| 인코딩 | Encoding | | base64 |

## 다음 사람에게
- qa-checker는 그림 22개를 렌더해 육안으로 확인해야 한다. 이번에는 기하 검사만 했다.
- 특히 볼 그림: 글자가 촘촘한 K13-3(SMTP 시퀀스), K13-7(스트리핑), K13-11(조치 전후 고정폭 글자), K13-19(DMARC 흐름).
- check_terms의 STS 오탐은 도구 쪽에서 `MTA-STS` 예외로 처리하는 것이 좋겠다.
