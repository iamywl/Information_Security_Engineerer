# 전체 목차 — 「도해로 이해하는 정보보안기사」

정보보안기사 출제 5과목(시스템 보안, 네트워크 보안, 애플리케이션 보안, 정보보안 일반, 정보보안 관리 및 법규)을 8개 PART, 31개 SECTION으로 나눈다.
섹션마다 1권 요약본, 2권 개념편, 2권 문제편 세 파일을 만든다. 집필 규칙은 `AUTHORING.md`.

| SECTION | 슬러그 | 제목 | 범위 |
|---|---|---|---|
| **PART 01 정보보호 개요** ||||
| 01 | infosec-overview | 정보보호 개요 | 목표(CIA 등), 보안 공격 분류, 보안 서비스·메커니즘 |
| **PART 02 암호학** ||||
| 02 | crypto-overview | 암호학 개요 | 고전 암호, 암호 분석, 암호 체계 분류 |
| 03 | symmetric | 대칭키 암호 | DES, AES, SEED·ARIA 등, 운영 모드, 스트림 암호 |
| 04 | asymmetric | 공개키 암호 | RSA, DH, ElGamal, ECC |
| 05 | hash-mac | 해시함수와 MAC | 해시 성질, MD5·SHA, MAC·HMAC |
| 06 | signature-pki | 전자서명과 PKI | 전자서명 방식, 인증서, CA, CRL·OCSP |
| 07 | key-random | 키 관리와 난수 | 키 분배·합의, KDC, 난수 생성 |
| **PART 03 접근통제** ||||
| 08 | access-control-overview | 접근통제 개요 | 식별·인증·인가·책임추적, 원칙 |
| 09 | authentication | 사용자 인증 | 패스워드, OTP, 스마트카드, 생체, SSO·Kerberos, PAP·CHAP |
| 10 | access-models | 접근통제 모델 | DAC·MAC·RBAC, BLP·Biba·Clark-Wilson 등 |
| 11 | access-threats | 접근통제 보안위협 및 대응책 | 패스워드 공격, 사회공학, 권한 상승 등 |
| **PART 04 시스템 보안** ||||
| 12 | secure-os | 보안 운영체제 | OS 기초, 참조 모니터, TCB, TPM, 가상화 |
| 13 | client-security | 클라이언트 보안 | 악성코드, 봇넷, 탐지 기법, 브라우저 |
| 14 | windows-security | 윈도우 서버 보안 | 인증 구조, SID, 공유·레지스트리, 이벤트 로그 |
| 15 | unix-linux-security | 유닉스/리눅스 서버 보안 | 계정·passwd/shadow, 권한·SetUID·umask, PAM, 부팅·서비스, 주요 설정 파일, 취약점 점검 |
| 16 | system-attacks | 시스템 공격 기법 | 버퍼 오버플로(스택·힙), 포맷 스트링, 레이스 컨디션, 루트킷·백도어, 메모리 보호(ASLR·DEP·카나리) |
| 17 | logs-audit-tools | 로그 관리와 시스템 보안 도구 | syslog·rsyslog, utmp·wtmp·btmp·lastlog, 무결성 점검(Tripwire), 취약점 스캐너, 로그 분석 |
| **PART 05 네트워크 보안** ||||
| 18 | network-basics | 네트워크 기초 | OSI·TCP/IP, IP·TCP·UDP·ICMP 헤더, ARP, 라우팅, 주요 포트 |
| 19 | network-attacks | 네트워크 공격 | 스캐닝, 스니핑, 스푸핑, 세션 하이재킹, DoS·DDoS |
| 20 | network-security-devices | 네트워크 보안 장비 | 방화벽, IDS·IPS(Snort 룰), NAC, UTM, ESM·SIEM, 허니팟 |
| 21 | vpn-wireless | VPN과 무선 보안 | IPsec(AH·ESP·IKE), SSL/TLS, 무선 LAN 보안(WEP·WPA·802.1X) |
| **PART 06 애플리케이션 보안** ||||
| 22 | internet-services | 인터넷 응용 서비스 보안 | FTP, 메일(SMTP·PGP·S/MIME·스팸), DNS·DNSSEC, 웹 서버 설정 |
| 23 | web-security | 웹 보안 | HTTP, OWASP Top 10, SQL 인젝션, XSS, CSRF, 파일 업로드 등 |
| 24 | secure-coding-db | 시큐어 코딩과 데이터베이스 보안 | 보안약점 7개 분류, DB 접근통제·암호화·추론 공격 |
| 25 | ecommerce-app-tech | 전자상거래와 응용 보안 기술 | 전자지불(SET 등), 전자화폐, DRM, 워터마킹·핑거프린팅, FinTech 보안 |
| **PART 07 정보보안 관리** ||||
| 26 | isms-governance | 정보보호 관리체계와 거버넌스 | 정책·조직, 관리체계 수립 단계, 보안 거버넌스 |
| 27 | risk-management | 위험 관리 | 자산·위협·취약성, 위험 분석 기법(정량·정성), 위험 처리 |
| 28 | bcp-incident | 업무 연속성과 침해사고 대응 | BCP·DRP, 복구 사이트, RTO·RPO, 침해사고 대응 절차, 디지털 포렌식 |
| 29 | certification | 보안 인증·평가 제도 | ISMS-P, CC, 보안적합성 검증 등 국내외 인증 |
| **PART 08 정보보호 관련 법규** ||||
| 30 | privacy-law | 개인정보 보호법 | 수집·이용·제공, 가명정보, 안전성 확보조치, 영향평가 |
| 31 | it-security-laws | 정보통신 관련 법규 | 정보통신망법, 정보통신기반 보호법, 전자서명법 등 |
