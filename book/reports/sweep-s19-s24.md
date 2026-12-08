상태: 완료
담당 파일: vol1-summary·vol2-concepts의 s19~s24 세 파일씩 18개
한 일: check_terms.py 누락 병기 삽입(괄호, 괄호 안은 대괄호, 뒤에 괄호가 붙으면 `X(원어, 설명)`로 합침) 약 210건. 옛 표기·약어 보완 수정 약 15건.
검사 결과: 전 18개 html.parser 태그 짝 0 오류, 괄호 정규식 `\([A-Za-z][^()<]*\)\(` 0건.
확인 필요: 없음. 단 s19의 BCP는 Best Current Practice(RFC 2827/BCP 38)라 GLOSSARY의 Business Continuity Plan으로 병기하지 않았다. GLOSSARY 추가 후보: BCP(Best Current Practice).
다음 사람에게: 병기는 스크래치패드 도구(check_terms 복사본)로 첫 본문 위치에 자동 삽입한 뒤 사람이 훑어 건너뛸 항목을 골랐다.

## 장별 전후 (누락 / 옛 표기), 3개 파일 합
| 장 | 누락 전 → 후 | 옛 표기 전 → 후 |
|---|---|---|
| s19 | 113 → 16 | 22 → 20 |
| s20 | 61 → 22 | 16 → 14 |
| s21 | 97 → 18 | 42 → 40 |
| s22 | 46 → 9 | 7 → 7 |
| s23 | 44 → 16 | 10 → 10 |
| s24 | 44 → 9 | 44 → 44 |
(s21 보류 11 → 0, 비괄호 s21 1·s22 1·s23 1·s24 3은 그대로)

## 개별 수정
- s21: MIC(Message Integrity Code) 개념 1362·문제 592·요약 218 병기, PAC(Protected Access Credential, 보호용 자격 증명), BSS(Basic Service Set), MAC 주소(Media Access Control Address), 사설 주소 → 사설 IP.
- s22: 대칭키(비밀키, Secret Key) 및 [비밀키, Secret Key] → 대칭키(Symmetric Key, 비밀키) 2건. 허용 목록(Allowlist) 병기.
- s20: CBC[Client Based Computing] 2건 추가, SYN 플러딩 → SYN Flood, 침해 사고 → 침해사고.
- s19: 세션 키 → 세션키, 물리 주소 → MAC 주소, SYN 플러딩 → SYN Flood, 접근 통제 → 접근통제.
- 남긴 것: s20 "내부망 분리"(자연스러운 어절이라 그대로), s24의 KISA 보안약점 공식 항목명(SQL 삽입, 정수형·버퍼 오버플로우, 경쟁조건, 하드코드된 비밀번호 등).

## 일부러 남긴 오탐·보류 유형
1. 병기 문구 안의 약어: Apache HTTP Server·HTTPS(HTTP over TLS)·PPPoE(PPP over Ethernet)·Wireless LAN·Virtual LAN을 병기하면 그 안의 HTTP·TLS·PPP·LAN이 새 누락으로 잡힌다. 실제 누락 아님.
2. 확장형 안의 약어: FTPS(FTP over SSL/TLS), HSTS(HTTP Strict…), CCMP(CTR mode…), SFTP(SSH File…) 안의 SSL·TLS·SSH·HTTP·CTR. 쪼개 병기하면 읽기 어려워 건너뜀.
3. 일반어형: 프록시, 바인딩, 기준선, 암호학적(형용), 무작위성, 시간 초과, 변조 방지, 부적합, IP 주소, 스위치, 프레임(프레임워크 포함), 인라인, 핸들러(이벤트 핸들러, GLOSSARY는 DDoS 핸들러), 마스킹, 바이러스, 키 스케줄링, 스푸핑(MAC 스푸핑).
4. 암호 스위트 이름 속 약어(TLS_ECDHE_RSA_…)와 3DES[Triple DES]의 DES(중첩 대괄호).
5. 옛 표기 오탐: 인증서, 우선순위, 마스터(DDoS 마스터), 미러 포트, 스텔스 스캔·half-open 스캔(별칭 설명 문장), 제로데이 공격, 비무장지대, CERT(US-CERT 고유명), 요청자.
6. 비괄호: "SA(Security Association, 보안 연관)" 등 한글이 괄호 안에 있는 형태, 화이트리스트=Whitelist 정의 문장.
