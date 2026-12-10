상태: 완료

# s28 bcp-incident 신규 집필(P3) 보고서

담당 파일:
1. book/vol2-concepts/s28-bcp-incident-concept.html
2. book/vol2-concepts/s28-bcp-incident-problems.html
3. book/vol1-summary/s28-bcp-incident.html

## 완료 지점
- 개념편 완료(15절, 그림 36개, .deep 8개, 약 165KB). 태그·SVG 파싱·렌더 검사 통과, 겹침 수정 완료.
- 문제편 완료: 36문제(필기 28, 실기 8 = 단답 3·서술 2·실무 3), 정답 분포 ①②③④ 각 7, 난이도 하6/중20/상10, 빈출 9, 그림 28-P1~P3. 전 문제 재풀이 검산 완료. 태그·SVG 검사 통과.
- 요약본 완료: 그림 7개, 약 23.6KB, 숫자 카드·함정 TOP 10 포함. 검사 통과.
- 세 파일 모두 완료.

## 계획(개념편 절 구성)
1 업무 연속성 관리 개요(BCM·BCP·DRP) / 2 BCP 수립 절차 / 3 사업 영향 분석(BIA) / 4 복구 목표 지표(RTO·RPO·MTD·WRT, 가용성) /
5 복구 사이트 / 6 백업과 이중화(전체·증분·차등, RAID, 복제) / 7 BCP 테스트·훈련·유지보수 /
8 침해사고 대응 개요(이벤트·사고, CERT/CSIRT) / 9 침해사고 대응 절차(7단계·NIST 4단계·SANS 6단계) / 10 격리·근절·복구 실무 /
11 디지털 포렌식 원칙 / 12 포렌식 절차와 휘발성 순서 / 13 증거 획득과 무결성(이미징·해시·연계보관성) / 14 분석 기법(타임라인·슬랙·카빙·아티팩트) / 15 한눈에 정리

## 남은 일
- 없음(검수 단계로 넘김)

## GLOSSARY 추가 후보
(한글 / 원어 / 약어 / 이칭 / 원어풀이)
- 업무 연속성 관리 / Business Continuity Management / BCM
- 업무 연속성 계획 / Business Continuity Plan / BCP / 사업 연속성 계획
- 재해 복구 계획 / Disaster Recovery Plan / DRP
- 사업 영향 분석 / Business Impact Analysis / BIA / 업무 영향 분석, 사업영향평가
- 목표 복구 시간 / Recovery Time Objective / RTO
- 목표 복구 시점 / Recovery Point Objective / RPO
- 최대 허용 중단 시간 / Maximum Tolerable Downtime / MTD / MTPD(Maximum Tolerable Period of Disruption)
- 업무 복구 시간 / Work Recovery Time / WRT
- 서비스 제공 목표 / Service Delivery Objective / SDO
- 평균 고장 간격 / Mean Time Between Failures / MTBF
- 평균 수리 시간 / Mean Time To Repair / MTTR
- 복구 사이트 / Recovery Site ; 미러 사이트 / Mirror Site ; 핫 사이트 / Hot Site ; 웜 사이트 / Warm Site ; 콜드 사이트 / Cold Site
- 상호 지원 협정 / Reciprocal Agreement ; 이동식 사이트 / Mobile Site ; 다중 사이트 / Multiple Sites
- 재해 선언 / Declaration
- 전체 백업 / Full Backup ; 증분 백업 / Incremental Backup ; 차등 백업 / Differential Backup ; 아카이브 비트 / Archive Bit
- 소산 / Off-site Storage ; 변경 불가 저장소 / Immutable (Storage) ; GFS 순환 / Grandfather-Father-Son / GFS
- 전자 볼팅 / Electronic Vaulting ; 원격 저널링 / Remote Journaling ; DB 섀도잉 / Database Shadowing
- 동기식 복제 / Synchronous Replication ; 비동기식 복제 / Asynchronous Replication
- RAID / Redundant Array of Independent Disks / RAID / (원래 Inexpensive) ; 스트라이핑 / Striping ; 미러링 / Mirroring ; 패리티 / Parity
- 체크리스트 테스트 / Checklist Test ; 구조적 워크스루 / Structured Walk-through / 탁상 훈련(Tabletop Exercise) ; 시뮬레이션 테스트 / Simulation Test ; 병행 테스트 / Parallel Test ; 완전 중단 테스트 / Full-Interruption Test
- 보안 이벤트 / Security Event ; 침해사고 / Security Incident ; 경보 / Alert ; 오탐 / False Positive ; 미탐 / False Negative (기존 장 표기와 대조 필요)
- 침해사고 대응팀 / Computer Security Incident Response Team / CSIRT / CERT(Computer Emergency Response Team)
- 보안 관제 센터 / Security Operations Center / SOC
- 보안 오케스트레이션·자동화·대응 / Security Orchestration, Automation and Response / SOAR
- 격리 / Containment ; 근절 / Eradication ; 복구 / Recovery ; 사고 후 활동 / Post-Incident Activity ; 교훈 / Lessons Learned
- 체류 시간 / Dwell Time
- 웹셸 / Web Shell (GLOSSARY에 이미 있으면 무시) ; C2 / Command and Control / C2 / 명령·제어
- 디지털 포렌식 / Digital Forensics / / / 라틴어 forensis(포럼의 = 법정의)
- 연계 보관성 / Chain of Custody / CoC / 관리 연속성, 증거 보관의 연속성
- 정당성 / Legitimacy ; 재현성 / Reproducibility ; 신속성 / Promptness (포렌식 5원칙. 원어는 교재마다 다를 수 있음)
- 독수독과 원칙 / Fruit of the Poisonous Tree
- 휘발성 순서 / Order of Volatility
- 라이브 포렌식 / Live Forensics / / 활성 시스템 분석 ; 사후 분석 / Post-mortem Analysis / / Dead Analysis
- 쓰기 방지 장치 / Write Blocker ; 디스크 이미징 / Disk Imaging
- MAC 시각 / MAC Time ; 타임스톰핑 / Timestomping / / / timestamp + stomp ; 타임라인 분석 / Timeline Analysis
- 미할당 영역 / Unallocated Space ; 슬랙 공간 / Slack Space ; 램 슬랙 / RAM Slack ; 드라이브 슬랙 / Drive Slack
- 파일 카빙 / File Carving / / / carve = 잘라 내다
- 아티팩트 / Artifact ; 프리페치 / Prefetch ; 점프 목록 / Jump List ; 볼륨 섀도 복사본 / Volume Shadow Copy ; 마스터 파일 테이블 / Master File Table / MFT
- 안티 포렌식 / Anti-Forensics
- 전체 디스크 암호화 / Full Disk Encryption / FDE (GLOSSARY에 있음 — 표기 일치 확인)
- 제2 역상 / Second Preimage

## 확인 필요
- 정보통신망법 침해사고 정의(제2조): 개념편 8절은 "해킹, 컴퓨터바이러스, 논리폭탄, 메일폭탄, 서비스 거부 또는 고출력 전자기파 등의 방법으로 … 공격하는 행위로 발생한 사태"만 옮김. 최근 개정으로 '보호·인증 절차를 우회하는 프로그램·장치 설치' 방법이 별도 목으로 추가됐는지 확인 필요. 조문 번호는 쓰지 않았다.
- 침해사고 신고 기한(정보통신망법, 24시간 이내 여부)과 개인정보 유출 통지·신고 기한(72시간): 본문에 수치를 쓰지 않고 SECTION 30·31로 넘김. s30·s31 집필자와 맞출 것.
- 복구 사이트별 복구 시간 수치(핫=수 시간 이내 등): 교재마다 달라 범위로만 쓰고 trap에 명시.
- 포렌식 5원칙의 영문 표기(Legitimacy, Reproducibility, Promptness): 국내 교재 관용 번역. 국제 표준 용어가 아니므로 검수자 확인 권장.

## 최종 보고

상태: 완료
담당 파일: book/vol2-concepts/s28-bcp-incident-concept.html, book/vol2-concepts/s28-bcp-incident-problems.html, book/vol1-summary/s28-bcp-incident.html
한 일: 신규 집필. 개념편 15절·그림 36개(28-1~28-36)·.deep 8개·원어 병기 약 120건(약 165KB). 문제편 36문제(필기 28: 정답 ①②③④ 각 7, 난이도 하6/중20/상10, 빈출 9 / 실기 8: 단답 3·서술 2·실무 3), 그림 3개(28-P1~P3), 로그·mmls·stat 지문 문제 3개. 요약본 그림 7개·카드·함정 TOP 10(약 23.6KB).
검사 결과: 세 파일 html.parser 태그 짝 오류 0, SVG XML 파싱 오류 0, 중복 id 0, marker 참조 누락 0, inline style·script 없음. rsvg-convert로 전 그림 렌더해 겹침 수정(그림 28-8·12·13·16·17·23·26·33·36). 문제 전부 재풀이·계산 검산(가용성, RAID XOR, 슬랙, 오프셋 2,097,152 / 30GiB 등).
확인 필요: 위 "확인 필요" 절 4건(정보통신망법 침해사고 정의의 최근 개정 범위, 침해사고·개인정보 유출 신고 기한 수치 미기재, 복구 사이트 시간 수치, 포렌식 5원칙 영문 표기). 그 밖에 개념편 14절 "프리페치는 서버 운영체제 등에서 꺼져 있을 수 있다"는 일반화로 적음.
다음 사람에게: GLOSSARY 추가 후보(위 목록)를 확정하면 표기 대조 필요(특히 오탐/미탐, 연계 보관성 이칭, 웹셸·FDE 기존 표기). SVG 화살표 일부에 orient="auto-start-reverse"(SVG2)를 썼다(그림 28-7, 요약 그림 3). rsvg에서는 정상 렌더. style.css에 부족한 점 없음. s17 로그 분석·s14 이벤트 로그·s16 루트킷·s30/31 신고 의무와는 연결 문장만 두었다.
