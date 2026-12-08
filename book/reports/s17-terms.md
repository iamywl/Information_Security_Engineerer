상태: 완료
담당 파일: book/vol2-concepts/s17-logs-audit-tools-concept.html, book/vol2-concepts/s17-logs-audit-tools-problems.html, book/vol1-summary/s17-logs-audit-tools.html
한 일:
- 원어 병기(P2) 추가: 개념편 33건, 문제편 32건, 요약본 13건. 문제편은 문제 문장·보기·q-head를 피하고 해설·요령·리드의 첫 등장에 붙였다.
- 괄호 안 용어는 대괄호 병기(규칙 1-6): 상태 코드[Status Code], PAM[Pluggable Authentication Modules], vsftpd[Very Secure FTP Daemon], 시그니처[Signature], 웹셸[Web Shell], 트랩[Trap], 스니퍼[Sniffer], 무차별 모드[Promiscuous Mode] 등.
- 병기 때문에 괄호가 잇닿은 5곳을 합쳤다: 루트킷(Rootkit, LKM 루트킷), 웹 방화벽(WAF, Web Application Firewall), 가용성(Availability, 디스크 고갈 방지), SNMP(…, 요청·트랩[Trap]), TLS(Transport Layer Security, 6514).
- 번역어 통일(glossary-review 5절): s17 해당 항목 없음(접근 제어·해시 함수 등 대상 표기가 이 장에 없음).
- 6절 판정 반영(개념편 1곳): "발생원(facility)과 심각도(priority)" → "발생원(Facility)과 심각도(Severity. syslog.conf에서는 priority 또는 level이라 부른다)". 이어지는 facility.priority 표기는 syslog.conf 문법이라 그대로 두었다.
- 일반어로 쓰인 GLOSSARY 용어는 붙이지 않았다: 가장(부사), 감사, 무결성, 인증, 커널, 주체, 역할, 인가, 노출, 위험, 암호화, 암호학, 취약점(단독), 대책, 바인딩, 지속성. SVG·title·pre·th·code는 손대지 않았다.
검사 결과:
- 정규식 `\([A-Za-z][^()<]*\)\(` 및 `)(`, `](`, `)[`, `][` 인접: 병기 때문에 생긴 건 0건(남은 것은 원문의 `$(Dynamic)(…)` 수식 표기와 `[종류] [PID]` 목록뿐).
- html.parser 태그 짝 검사 3개 파일 오류 0, 미닫힘 0.
확인 필요: 없음. (참고: 개념편 SVG 안 "priority (심각도)" 라벨은 폭 제약상 그대로 두었다. 그림 17-13 라벨을 Severity로 맞출지는 검수자 판단.)
GLOSSARY 추가 후보: Tripwire·Nessus·Nmap 등 제품명은 원어 그대로라 불필요. 별도 후보 없음.
다음 사람에게: 임시 스크립트와 원본 백업은 scratchpad s17-terms 아래(bak/).
