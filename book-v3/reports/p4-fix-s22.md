# s22 P4 재검수 반영(fix)

상태: 완료
입력: book/reports/p4-rereview-s22.md (부정확 3 · 보완 9 · 의견 4)
담당 파일: book/pilgi/vol2-concepts/s22-internet-services-concept.html(C), -problems.html(P), book/pilgi/vol1-summary/s22-internet-services.html(S)
완료 지점: 지적 12건, 의견 4건 모두 처리했고 검사까지 끝냈다.

## 지적별 반영 결과

| # | 지적 | 반영 | 위치·내용 |
|---|---|---|---|
| 1 | Relaying denied 로그가 k13과 다름 | 반영(안 가) | C maillog 3행 끝을 `... Relaying denied. IP name lookup failed [198.51.100.66]`로 바꿨다(k13 961행과 같은 형식). 3행 해설에는 "relay=[IP]만 있으면 역방향 이름이 없는 접속이고, 이때 sendmail이 `IP name lookup failed [IP]`를 덧붙인다. 이름이 확인되면 `Relaying denied`로 끝난다"를 넣었다. P·S의 `Relaying denied` 서술은 그대로 맞으므로 두었다. |
| 2 | FTP "웹 브라우저 기본값" | 반영 | C 능동·수동 비교표 "오늘날" 칸: "대부분의 FTP 클라이언트 기본값(주요 웹 브라우저는 몇 해 전 FTP 지원 자체를 없앴다)". 기억 근거라 연도와 버전은 넣지 않았다. |
| 3 | DKIM relaxed "공백·대소문자" | 반영 | C DKIM c= 주석: "relaxed는 연속 공백·줄 끝 공백 차이(헤더는 필드 이름의 대소문자 차이까지)를 같은 것으로 본다. 헤더 값·본문의 대소문자가 바뀌면 서명은 깨진다. 생략하면 simple/simple". RFC 절 번호는 넣지 않았다. |
| 4 | DMARC 삭제 태그 pct·rf·ri | 반영(4곳) | C .trap: 검수 보고서 문구대로(pct·rf·ri 삭제, np·psd·t 추가, 모르는 태그는 무시). ri 기본값 86400은 기억 근거라 "집계 보고 주기(초 단위)"까지만 썼다. C pct 주석 끝에 "(rf·ri도 함께 삭제)". C 16절 핵심 정리는 "pct·rf·ri 삭제, 시험 모드는 t=y". S DMARC 칸은 "pct·rf·ri 삭제". |
| 5 | sp와 np | 반영 | C sp= 주석을 두 줄로: 실제로 존재하는 하위 도메인에 적용, 존재하지 않는 하위 도메인은 np(없으면 sp, 그것도 없으면 p). |
| 6 | RMON 없음 | 반영 | C 15절 키 지역화 `.deep` 뒤, "SNMP 보안 대책" h3 앞에 RMON 문단 하나(정의, mib-2 16번 가지, 프로브, 폴링 부담 감소, RMON1/RMON2 범위). S 6절 포트 카드 SNMP 줄 아래에 "RMON = 프로브가 트래픽 통계를 스스로 모아 두는 MIB 확장" 한 줄. 그림·문제는 추가하지 않았다. |
| 7 | 그림 22-41 VACM 거부 | 반영(캡션) | 그림은 두고 캡션 끝에 "USM 단계의 실패는 Report로, VACM 거부는 Response의 오류 상태(authorizationError)로 돌아온다. 허용된 뷰 밖의 OID를 읽은 경우에는 오류 대신 noSuchObject 값이 온다." SVG는 바꾸지 않았다. |
| 8 | 루트 KSK 두 번째 교체 | 반영 | C 13절 `.deep`: "첫 교체는 2018년 10월(KSK-2010 → KSK-2017), 두 번째 교체는 2026년 10월 11일(KSK-2017 → KSK-2024)에 있었다." (검수자가 IANA 원문으로 확인한 사실) |
| 9 | 15절 신설 뒤 장 지도·포트 그림·요약 머리 | 반영 | C 1절 포트 표에 `SNMP(15절) 161(요청)·162(통지) UDP / SNMPv3 authPriv`, `텔넷(15절) 23 TCP / SSH(22)로 대체` 두 행 추가. 그림 22-1 캡션에 "네트워크 관리(SNMP)와 원격 접속(텔넷·SSH)은 15절에서 따로 다룬다." 그림 22-42에 넷째 줄(23 텔넷, 512~514 r 계열, 161 SNMP 요청, 162 SNMP 통지) 추가, viewBox 높이 230→290, 캡션을 "이 장의 주요 포트 … 맨 아랫줄은 15절의 원격 접속·네트워크 관리 포트"로 바꿨다("15개" 숫자 삭제). S 머리글(lead)에 SNMP와 원격 접속 서비스를 넣고, S 그림 1 캡션에 "SNMP·원격 접속은 6절 포트 카드에 정리했다". C 머리글(lead)은 이미 15절을 언급하고 있어 두었다. |
| 10 | IXFR UDP 가능 | 반영 | C 영역 전송 정의, C 1절 "왜 등장했나"의 DNS 항목, C 16절 핵심 정리 DNS 항목에 "(IXFR은 응답이 작으면 UDP로도 할 수 있다)"를 넣었다. S 23행은 SVG 상자 안 글자라 폭이 부족해 두었다(S 본문에는 영역 전송 전송 계층 서술이 따로 없다). |
| 11 | vsftpd chroot 홈 쓰기 권한 | 반영 | C 4절 vsftpd.conf 예시의 chroot_local_user 주석 아래 줄: "(가둘 홈은 사용자에게 쓰기 권한이 없어야 로그인된다. 쓰기는 하위 디렉터리에서)". 버전 번호(2.3.5)와 allow_writeable_chroot는 기억 근거라 넣지 않았다. P34 해설은 검수 의견대로 두었다. |
| 12 | r 계열 포트 순서 | 반영 | C 15절 표: "rlogin TCP 513 · rsh 514 · rexec 512". |

## 의견 처리

| 의견 | 판단 | 내용 |
|---|---|---|
| Timeout 60과 느린 연결 공격 | 반영 | C Apache 설정 예시 Timeout 주석 아래에 "(본격 대응은 mod_reqtimeout의 RequestReadTimeout, SECTION 19·23)". |
| DoT·DoH 뒤 구간 "여전히 평문" | 반영 | "대부분 여전히 평문"으로 바꿨다. |
| P11 ④ 반송 | 반영 | 해설 ④: "5xx는 영구 오류라 재시도하지 않는다(이미 큐에 맡아 둔 메일이면 발신자에게 반송 통지를 보낸다)". 보기 문장과 정답은 그대로. |
| v1 authenticationFailure 트랩 | 반영 | C 15절 v1·v2c 위험 문단에 "설정에 따라 에이전트가 관리자에게 authenticationFailure 트랩을 보내므로, 이 트랩이 쏟아지면 대입 시도의 단서다". |

## 덧붙여 고친 것(check_terms 결과)

- C 그림 22-2 캡션 `(대역 외 제어, out-of-band control)` → `(대역 외[Out-of-Band] 제어)` (기존 비괄호 1건).
- C 카민스키 공격 `.deep` 제목에 `(Kaminsky Attack)` 병기(기존 누락 1건).
- 이번에 넣은 문구에서 생긴 첫 등장 병기: 실패 보고서[Failure Report], 세그먼트[Segment], 요약본 MIB(Management Information Base).

## 문제편

- 문항·보기·정답은 바꾸지 않았다(P11 해설 한 구절만). 필기 32문항 정답 분포 ①8 ②8 ③8 ④8, 빠른 정답표 그대로.

## 검사 결과

- 태그 짝 오류 0, 열린 태그 0 (C·P·S 모두). SVG 파싱 C 42개·P 2개·S 7개 모두 통과. id 중복 0.
- 그림 22-42 렌더 확인(넷째 줄 상자 4개, 겹침·잘림 없음, 범례가 아래로 내려감). 그림 22-1·22-41은 캡션만 바꾸고 SVG는 그대로.
- check_terms: 누락 0, 옛 표기 0, 비괄호 0. S에 TLS 보류 2건은 이전부터 있던 것(다의어 보류). --parens 0, --splits 0.

## 확인 필요

- 주요 웹 브라우저 FTP 지원 제거 시기(크롬 95·파이어폭스 90, 2021년 무렵) — 원고는 "몇 해 전"으로만 썼다.
- RFC 6376 relaxed 정규화 세부, RFC 2819·4502(RMON1·RMON2 분석 범위), RMON OID 1.3.6.1.2.1.16 — 검수 보고서 문구를 따랐으나 기억 근거.
- vsftpd가 쓰기 가능한 chroot 루트를 거부하는 동작(2.3.5 이후)과 allow_writeable_chroot — 원고에는 버전·옵션 없이 원칙만 썼다.
- RFC 7489 ri 기본값 86400 — 원고에 넣지 않았다.

## GLOSSARY 추가 후보

- RMON	Remote Network Monitoring	RMON	원격 네트워크 감시	s22
- 프로브	Probe	(RMON 프로브, 감시 장치)	s22
- 폴링	Polling (이미 있으면 무시)

## 다음 사람에게

- 메인 세션: 검수 보고서의 "다른 장과 걸리는 사실"(다른 장의 "KSK 롤오버 2018" 서술 grep)은 s22 범위 밖이라 하지 않았다.
- 실기 k10에는 RMON이 없다. 필요하면 s22 15절로 링크만 걸면 된다.
- 작업 트리에 다른 에이전트가 고친 파일(s06·s18·s19·s23·s26, k01·k07·k08·k15, GLOSSARY)이 섞여 있으니 커밋할 때 s22 세 파일과 이 보고서만 묶을 것.
