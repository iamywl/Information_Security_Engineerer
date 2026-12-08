상태: 완료

# s22 출제 범위 보강(P2) — 네트워크 관리와 SNMP, 원격 접속

담당 파일: pilgi/vol2-concepts/s22-internet-services-concept.html(C), pilgi/vol2-concepts/s22-internet-services-problems.html(P), pilgi/vol1-summary/s22-internet-services.html(S)
입력: 메인 지시(기준표 필기 SECTION 24: 네트워크 관리, SNMP, 원격 접속 서비스), reports/k10-review.md 107행(필기 s22 SNMP 공백)
완료 지점: 전부 끝. 검사 통과.
남은 일: 없음.

## 한 일

### 개념편(C)
- 새 15절 "네트워크 관리와 SNMP, 원격 접속 서비스"를 웹 서버(14절) 뒤에 넣고, "한눈에 정리"를 16절(id s16)로 옮김. 목차·도입부(lead)에 한 문장 추가. 다른 파일이 링크하는 s22 앵커는 #s7·#s14뿐이어서 깨진 링크 없음.
- 내용: 네트워크 관리의 한 문장 정의와 FCAPS 한 줄 → SNMP 정의와 구성 요소(관리자·에이전트·MIB·OID, sysName.0 OID 해독) → `.motive`(커뮤니티 방식, v2 보안 실패와 v2c) → 그림 22-40 → PDU 표(Get·GetNext·GetBulk·Set·Response·Trap·Inform·Report, 방향·포트·버전) → 버전 비교표 → v1·v2c 위험 세 가지(평문, 기본값·사전 대입, 정보 유출·Set 변경, 증폭은 s19#s7 링크) → v3 USM(HMAC-MD5/SHA-96·SHA-2, DES-CBC·AES-128-CFB, Boots·Time ±150초)·VACM → 보안 수준 표 → 그림 22-41 → `.deep` 키 지역화 → 대책 4단계(`ol.steps`) → 실기 K10 7~9절·K04 9절 링크 → `.trap` 6항.
- 원격 접속: 정의 → 표(텔넷 23, r 계열 513·514·512, SSH 22, RDP 3389) → SSH-2 세 층(`ol.steps`) → 호스트 키 첫 접속·변경 경고 출력과 해석(known_hosts, 중간자) → sshd_config 보안 줄 6개 줄별 해석 → `.trap` 5항(서버 인증 먼저, authorized_keys엔 공개키, SSH-1과 옛 "Protocol 2", SFTP/FTPS, securetty/PermitRootLogin). r 계열 신뢰 관계는 s15#s9로 링크.
- 그림 2개 추가: 22-40(SNMP 메시지 순서도, 포트 161/162, OID 해독), 22-41(v1·v2c와 v3 메시지 보호 범위, USM→VACM 처리 단계, 보안 수준 3단). 기존 요약 그림 22-40 → 22-42로 재번호(본문 참조 없음, title id f40t → f42t). 그림 22-41 캡션에 "처리 순서는 단순화" 명시.
- `.deep` 1개 추가(장 전체 7개). 한눈에 정리에 SNMP·원격 접속 두 줄.
- 기존 원어 병기 누락 4건도 함께 고침(IP 주소, 공개키 인증서 비괄호, 키 지문, 비밀키).

### 문제편(P)
- 필기 4문제 추가: 29 SNMP 메시지·포트(② 정답, 하, 빈출), 30 SNMPv3 USM·VACM·보안 수준 ㄱㄴㄷㄹ(④, 중, 빈출), 31 snmpd.conf 설정 보고 조치 판단(①, 상), 32 원격 접속 rlogin·SSH·known_hosts·authorized_keys(③, 중). 모두 선지별 해설과 "관련 개념"(설계 이유) 포함.
- 실기형 29~36 → 33~40으로 재번호(id·q-no·정답표). h2 "필기형 (01~32)", "실기형 (33~40)", lead "40문제" 갱신.
- 빠른 정답표 8행×4열로 재생성. 필기 정답 분포 ①8 ②8 ③8 ④8. 새 문제 네 개를 다시 풀어 정답 유일성 확인.
- 기존 괄호 겹침 1건(실기 34 채점 기준)과 병기 누락 2건(비밀키, "전역 스위치" 오탐 문구) 정리.

### 요약본(S)
- 숫자 암기 카드 "포트"에 한 줄: SNMP 161/162, v1·v2c 평문 → v3 authPriv(USM+VACM), 텔넷 23·r 계열 512~514 → SSH 22.

## 실기 K10과의 일치 확인
PDU 방향·버전(Inform v2c~, Report v3에서 사용, Inform은 원래 관리자 간 통지), 포트 161/162, msg 버전, USM 알고리즘, ±150초 창, 지역화 키 식 Kul = H(Ku‖engineID‖Ku)와 1MB 해시, 보안 수준 세 이름, VACM 거부 시 authorizationError, "v3도 사용자 이름·엔진 ID 평문" 모두 K10 7~8절과 같게 씀. 점검 항목 번호(U-58~U-61)·snmpd.conf 줄별 판정은 쓰지 않고 실기로 넘김.

## 검사 결과
- html.parser 태그 짝: 세 파일 오류 0. SVG XML 파싱: C 42개·P 2개·S 7개 모두 통과. id 중복 0.
- 그림 22-40·41·42 rsvg-convert 렌더 확인, 글자 넘침·겹침 없음.
- check_terms.py: 누락 0, 비괄호 0(보류 2는 요약본 TLS 기존 다의어 보류). --parens 잇댐 0·겹침 0. --splits 0.
- 분량: C 약 240KB, P 약 98KB, S 약 24KB(요약 기준 20~30KB 안).

## 확인 필요
- 없음. (OpenSSH가 SSH-2만 지원한다는 서술은 버전 번호 없이 썼다. RDP "보통 TLS로 보호"도 단정 수준을 낮춰 씀.)

## GLOSSARY 추가 후보
OID(Object Identifier, 객체 식별자), USM(User-based Security Model, 사용자 기반 보안 모델), VACM(View-based Access Control Model, 뷰 기반 접근통제 모델), NMS(Network Management System), 관리자(Manager, SNMP 뜻), 에이전트(Agent, SNMP 뜻 — 기존 DDoS 뜻 행과 분리), 인폼(Inform), 네트워크 관리(Network Management), FCAPS(Fault·Configuration·Accounting·Performance·Security), 보안 수준(Security Level, SNMPv3), 지역화 키(Localized Key), 텔넷(Telnet), 호스트 키(Host Key), 포트 포워딩(Port Forwarding), 원격 접속 서비스(Remote Access Service), NLA(Network Level Authentication).

## 다음 사람에게
- 그림 22-1(장 지도)과 그림 22-42(포트 15개)에는 SNMP·텔넷을 넣지 않았다(칸이 꽉 참). 필요하면 지도 개정 때 반영.
- 이번 추가분(15절, 문제 29~32)은 아직 검수 전이다. academic-reviewer 차례에 SNMP·SSH 서술 대조 대상.
- 임시 파일: scratchpad/s22-scope/(새 절·문제 원본, 렌더 PNG). 프로젝트 폴더에는 남기지 않음.

```
상태: 완료
담당 파일: s22 개념편·문제편·요약본
한 일: 15절(네트워크 관리·SNMP·원격 접속) 신설, 그림 2개(22-40·41), .deep 1개, 필기 문제 4개(29~32, 정답 ②④①③) 추가·실기 33~40 재번호, 요약본 한 줄, 기존 병기 누락 7건·괄호 겹침 1건 정리
검사 결과: 태그·SVG·id 통과, 렌더 확인, check_terms 누락 0·parens 0·splits 0, 정답 분포 ①~④ 각 8
확인 필요: 없음
다음 사람에게: 신설분 검수 필요, 장 지도 그림에 SNMP 미반영
```
