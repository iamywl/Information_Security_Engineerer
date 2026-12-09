상태: 완료

# P7 실기 후속 정리 4건 (k14·k08·k12·k07)

작업일: 2026-12-09. 입력: k07·k08·k12·k14-problems-add.md의 "확인 필요"·검수 메모.

## 1. k14 — MySQL 8.0 계열 지원 종료

확인 출처
- Oracle Lifetime Support Policy: Oracle Technology Products(유효일 2026-12-04, oracle.com PDF)의 "Oracle MySQL Releases" 표: MySQL Database 8.0 — GA Apr 2018, Premier Support Ends Apr 2025, Extended Support Ends Apr 2026, Sustaining Indefinite. 8.4는 Premier Apr 2029·Extended Apr 2032. 같은 문서: Sustaining Support는 "New updates, fixes, security alerts … critical patch updates"를 포함하지 않는다.
- dev.mysql.com 8.0 릴리스 노트 목록: 마지막 판 "Changes in MySQL 8.0.46 (2026-04-21)".

반영
| 위치 | 변경 |
|---|---|
| 개념편 6절 "패치: 버전 확인" 해설 목록 | "기준일(2026-12) 주석" 항목 추가: 8.0 확장 지원 2026년 4월 종료, 마지막 판 8.0.46(2026-04-21), 지속 지원 단계엔 새 보안 패치 없음 → 출력 예 8.0.36은 지원 종료(EOL, End of Life) 계열로 취약, 조치는 지원 계열(8.4 등) 업그레이드. 장 안 다른 출력 예는 형식 학습용으로 8.0 형식 유지한다고 밝힘 |
| 문제편 14번 해설 | 기준일 현재 8.0.39도 지원 종료 계열이라 공지 비교 전에 취약이라는 문장 추가(문제의 핵심은 판정 과정의 두 잘못임을 명시) |
| 문제편 14번 인정 답안 | ㉠(2) 대신 "8.0은 지원 종료 계열이라 양호가 아님"을 쓴 답 인정 추가. 배점·정답표 변경 없음 |

## 2. k08 — `openssl s_client -brief`, `swanctl --list-sas` 출력 형식

확인 출처: OpenSSL 소스 apps/lib/s_cb.c(print_ssl_summary·ssl_print_tmp_key·print_verify_detail)의 openssl-3.0/3.3/3.4/3.5/3.6/master 브랜치, apps/s_client.c("CONNECTION ESTABLISHED"), doc/man3/SSL_get_peer_signature_nid.pod(3.5). strongSwan 소스 src/swanctl/commands/list_sas.c, src/libcharon/plugins/vici/vici_query.c.

| 항목 | 결과 | 반영 |
|---|---|---|
| 19번 `Ciphersuite:` 행 | `SSL_CIPHER_get_name()` 출력이라 TLS 1.2에서는 OpenSSL 이름(ECDHE-RSA-AES256-GCM-SHA384)이 맞다 | 변경 없음 |
| 19번 `Hash used: SHA256`, `Signature type: RSA-PSS`, `Verification: OK`, `Server Temp Key: X25519, 253 bits` | OpenSSL 3.0~3.4 형식과 일치. 3.5부터는 `Signature type`이 IANA 서명 방식 이름(rsa_pss_rsae_sha256 등), 임시 키 행 이름이 `Peer Temp Key`(TLS 1.3에서 임시 키를 못 얻으면 `Negotiated TLS1.3 group:`) | 문제편 19번 해설에 판 차이 설명 추가, 인정 답안에 "Peer Temp Key" 인정 추가. 개념편 8절 해설 목록에 같은 판 차이 항목 추가(개념편 예는 3.0~3.4 형식으로 정확) |
| 19번 행 구성 | TLS 1.2에서 서버가 ec_point_formats 확장을 보내면 `Supported Elliptic Curve Point Formats:` 행이 임시 키 행 앞에 더 찍힌다(서버에 따라 다름) | 해설에 한 문장으로 밝힘. 출력 예는 그대로 |
| 10번 `swanctl --list-sas` | 머리 줄·local/remote·알고리즘·established·Child SA·installed 줄 형식 일치. 패킷 0이면 use-in이 없어 "…s ago"가 붙지 않는 것도 맞다(vici_query.c `if (t)`). **틀린 곳**: 패킷 칸은 `%5s`인데 문제의 in·out 줄이 6칸 폭이었다 | 10번 출력의 in·out 줄 공백 한 칸씩 고침. 개념편 4절 예는 폭이 맞아 변경 없음 |

## 3. k12 — Tomcat RemoteAddrValve, nginx TRACE

확인 출처: Tomcat 소스 java/org/apache/catalina/valves/RequestFilterValve.java(isAllowed), webapps/docs/config/valve.xml. nginx 소스 src/http/ngx_http_request.c.

| 항목 | 결과 | 반영 |
|---|---|---|
| 29번 정규식 해석 | `allow.matcher(property).matches()` — 주소 문자열 전체 일치. `192.168.10.*`이 192.168.100.7 등을 허용한다는 해설은 맞다 | 해설에 "전체 일치(부분 일치가 아님), 거부 시 403" 보강 |
| 29번 채점 기준 "allow 값을 지우면 Valve가 제한 없이 동작" | **틀림**. isAllowed는 allow·deny가 모두 없으면 `deny != null && allow == null` → false, 즉 모든 요청 거부 | "allow와 deny가 모두 없으면 모든 요청을 거부해 관리망에서도 못 쓰고, Valve 줄까지 지우면 주소 제한이 사라진다"로 고침(0점 판정은 유지) |
| 44번 nginx TRACE 405 | ngx_http_process_request_header에서 TRACE면 NGX_HTTP_NOT_ALLOWED(405)로 끝낸다. 설정과 무관한 하드코딩 | 사실 맞음. "기본 설정에서" → "설정과 관계없이 요청 헤더 처리 단계에서"로 정밀화 |

## 4. k07 문제편 — 중복 원어 병기 제거

- P7 보고서가 남긴 24개 용어 중 뒤쪽 중복 21건 제거: SYN·ARP·FIN 스캔·RST·세그먼트·TCP·방화벽·NULL 스캔·Xmas 스캔·ACK·FIN·DoS·반사 공격·순서 번호(SEQ만 남김)·DRDoS(한글 풀이만 남김)·스크러빙 센터·RUDY·ACK 스톰·세션 하이재킹·TTL·초기 순서 번호(ISN만 남김)·Smurf 2곳.
- ICMP 리다이렉트: 첫 등장(해설 173행)이 `ICMP(…) 리다이렉트(ICMP Redirect)`의 중간 병기 꼴이라 검사기가 첫 병기로 세지 못했다. "ICMP(Internet Control Message Protocol) 메시지 가운데 ICMP 리다이렉트(ICMP Redirect)는"으로 바꾸고 뒤쪽(785행) 중복과 283행 ICMP 중복을 지움.
- 같은 방식으로 찾은 기존 중복 16건도 제거: Hulk DoS·스니핑·무차별 모드·중간자 공격(MITM만 남김)·NTP 2곳·MAC 플러딩·MSS·라우터·포트 도달 불가 2곳·증폭 공격·Ingress 필터링 2곳·uRPF·IP 포워딩.
- 남은 다중 매치(스푸핑·프록시·증폭 공격·방화벽·순서 번호)는 ARP/IP/DNS 스푸핑, SYN/리버스 프록시, NTP 증폭 공격, 웹 방화벽, 초기 순서 번호처럼 서로 다른 합성어라 그대로 둠.
- 제거 합계 38건(+ ICMP 첫 병기 재배치 1건).

## 검사 결과
- 태그 짝: 수정한 6개 파일 모두 오류 0, 미닫힘 0. id 중복 0.
- 정답표: k14 39/39, k08 41/41, k12 44/44, k07 42/42 — 문항 번호와 정답표 행 일치. 정답 내용 변경 없음(19번 핵심 답 그대로).
- check_terms(기본): k07 문제편 누락 0·옛 표기 0·비괄호 0. 다른 파일의 옛 표기 3·보류 2·비괄호 2는 HEAD와 같은 기존 값(이번 작업과 무관).
- `--parens`: 잇댐 0·겹침 0(수식 열 2는 기존). `--splits`: 0.

## 확인 필요
- 없음. (OpenSSL 3.5의 하이브리드 그룹 협상 시 어느 행이 찍히는지는 소스 분기만 보고 "나오기도 한다"로 단정하지 않게 썼다.)

## GLOSSARY 추가 후보
- 확장 지원 / Extended Support, 지속 지원 / Sustaining Support — Oracle 지원 단계 이름. k14 개념편 한 곳에서만 쓰여 등재 필요성은 낮음.

## 다음 사람에게
- k12 개념편 1728행 "Nginx는 … 기본 설정에서 TRACE 요청을 처리하지 않고 405"는 틀리지 않았으나 "설정과 관계없이"가 더 정확하다(이번 범위 밖이라 두었다).
- Tomcat 문서(valve.xml)의 allow 설명("지정하지 않으면 deny에 걸리지 않는 한 모두 허용")은 deny도 없을 때의 소스 동작(전부 거부)과 다르다. 원고는 소스 동작을 따랐다.
