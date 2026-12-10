# 작업 원장 (PROGRESS)

세션이 끊겨도 여기만 읽으면 이어서 할 수 있게 유지한다.
**규칙: 작업 단위 하나가 끝날 때마다 즉시 갱신한다. 세션 끝에 몰아서 하지 않는다.**
서브에이전트는 이 파일을 직접 고치지 않는다. 자기 보고서를 `reports/`에 쓰고, 메인 세션(오케스트레이터)이 여기에 반영한다.

## 현재 단계

- **2026-12-08 P4 완료 — 필기 31장 + 실기 21장·부록 전부 집필·검수·반영·최종 QA 통과, 커밋·푸시.**
  - 필기: s01~s05·s26~s31 Fable 검수, s06·s07·s18·s19·s22·s23 Fable 재검수·반영(신설 VLAN·STP 절 포함), 나머지 s08~s17·s20·s21·s24·s25는 Opus 대체 검수(위험 낮음으로 Fable 재검수 보류 — 여유 있을 때 후보).
  - 실기: k01~k21 집필→QA→Fable 검수→반영, k99 부록(검수본 발췌), 색인(book/silgi/index.html)·책 첫 페이지(book/index.html). 642문항 배점 3·12·16점 통일, 채점 기준 합 = 만점.
  - GLOSSARY 1,952행(P4-2·3·4), 전권 치환·병기 sweep 완료. 최종 QA(final-qa-*.md) 필수 위반 0 → 경미 항목 반영(final-fix-*.md).
  - 원문 대조: ISMS-P 고시 별표 7·CSAP 고시(p4-ismsp-names.md), 법령(k21-review·p4-law-check), NVD CVE(k19), CISA 증폭 배수, RFC 9989·1858·9293, NIST IR 8547.
- **남은 일(우선순위)**:
  1. 3권(기출) — 사용자가 book/sources/에 기출을 넣어 주면 착수. 지금은 sample 1개뿐.
  2. Opus 대체 검수 장(s08~s17·s20·s21·s24·s25) Fable 재검수 — 선택.
  3. 미결 사항 중 "확인 필요"(기억 근거) 항목 원문 대조 — 아래 목록.


## P5 학생 독자 검토·개선 (2026-12-09 착수 — 같은 날 완료)

**완료**: 필기 31장·실기 21장 학생 검토→반영→커밋. 필기 31장 정답 배치 패스(정답 최장 비율 전 장 30% 이하, 4문항 순열 묶음 제거, 극단어 오답·그림 title 노출 제거) 완료. 실기 k18은 2차 검토까지. 전권 태그 짝·SVG 파싱 이상 0. 남은 것: 아래 "확인 필요" 목록 원문 대조, GLOSSARY 후보 일괄 반영, 필기 문제편 실기형 배점 표기 결정, PDF 형식(정답 위치) 결정.

사용자 요청: 모든 원고를 학부 4학년 페르소나(student-reviewer)로 검토받고 개선. 장마다 `reports/<장>-student.md`(검토) → `reports/<장>-student-fix.md`(반영, section-author) → 커밋·푸시.
반영 원칙: 독자 경험 개선(정의 순서, 갑툭튀 용어, 예시 일관성, 문제가 묻는데 본문에 없는 내용, 과밀 문단, 그림 겹침). 정답이 바뀌는 수정·사실 '의심' 항목은 원문 확인 후에만, 불확실하면 보고서에 남김. 문제편 빠른 정답표 위치는 장별로 바꾸지 않음(전권 형식 결정 대기).
대상: 필기 s01~s31, 실기 k01~k21 (k99 부록 제외).

| 장 | 검토 | 반영 |
|---|---|---|
| s01 | d | d |
| s02 | d | d |
| s03 | d | d |
| s04 | d | d |
| s05 | d | d |
| s06 | d | d |
| s07 | d | d |
| s08 | d | d |
| s09 | d | d |
| s10 | d | d |
| s11 | d | d |
| s12 | d | d |
| s13 | d | d |
| s14 | d | d |
| s15 | d | d |
| s16 | d | d |
| s17 | d | d |
| s18 | d | d |
| s19 | d | d |
| s20 | d | d |
| s21 | d | d |
| s22 | d | d |
| s23 | d | d |
| s24 | d | d |
| s25 | d | d |
| s26 | d | d |
| s27 | d | d |
| s28 | d | d |
| s29 | d | d |
| s30 | d | d |
| s31 | d | d |
| k01 | d | d |
| k02 | d | d |
| k03 | d | d |
| k04 | d | d |
| k05 | d | d |
| k06 | d | d |
| k07 | d | d |
| k08 | d | d |
| k09 | d | d |
| k10 | d | d |
| k11 | d | d |
| k12 | d | d |
| k13 | d | d |
| k14 | d | d |
| k15 | d | d |
| k16 | d | d |
| k17 | d | d |
| k18 | d | d |
| k19 | d | d |
| k20 | d | d |
| k21 | d | d |


## P7 개념별 문제 보강 (2026-12-09 시작)
기준: REVISION.md 2026-12-09 결정(필기 h3마다 4지선다 2개 이상, 실기 h3마다 1·h2마다 2 이상). 지시문 scratchpad/p7/PROB-BRIEF.md, 규칙 section-author.md "문제 보강". 시작 전: 필기 h3 943개·문제 1179(필기형 927), 실기 문제 655.
**완료(2026-12-09)**: 52장 전부 보강·커밋. 필기 문제 1179→2374(4지선다 927→2122, 장당 48~88), 실기 655→835(장당 34~47). 전 장 정답 배치 기준 충족(분포 차이 1, 최장 정답 ≤30%, 순열 묶음 ≤15%; 측정 scratchpad/p7/measure.py). 후속: s30 개념편 처리방침 표 정정(s30-concept-fix.md), 실기 k07·k08·k12·k14 사실 대조(p7-silgi-followups.md). PDF pilgi-20261209-0644.pdf 2610쪽, silgi-20261209-0645.pdf 1539쪽.
남은 것: 각 장 보고서의 GLOSSARY 추가 후보 일괄 반영, 난이도 '하' 비율이 낮은 실기 장(k16·k18·k19·k21) 조정 여부, P7 새 문제 학술 검수(academic-reviewer).

## P6 사실 확인·GLOSSARY·PDF (2026-12-09 완료)

- 사실 확인: 확인 필요 434건 원문 대조(reports/p6-fact-*.md) — 틀림 2(k13 Postfix awk, s31 해설 개정 연도), 부분 28, 확인 불가 82(원고 비단정, 유지). 전부 반영(p6-fact-*-fix.md). 정답 변경 0.
- 법령 예고: 2027-01-01 정보보호 공시 기준 "전년도 일일평균"으로 변경 — s31·k21에 날짜와 함께 병기. 개인정보 보호법 제21910호(2027-03-09 시행) 내용 미확인.
- GLOSSARY: 216행 추가·11행 수정, 동음이의 분리(p6-glossary.md). 전권 원어 병기 sweep(p6-terms-*.md).
- PDF: tools/build_pdf.py (헤드리스 Chrome 인쇄+pypdf, 산출물 book/pdf/ — git 제외). 2권(파일명 <권>-<시각>.pdf, 기존 PDF 삭제·덮어쓰기 금지): 필기 2221쪽(요약본·개념편·문제편 2단 조판·답지), 실기 1434쪽(실습편·문제편·답지). 문제편은 정답·해설 제거, 답지는 문제 번호별 정답·해설+빠른 정답표. 책갈피는 편→장 2단. (2026-12-09 WeasyPrint에서 교체: WeasyPrint 70은 인라인 SVG에 CSS 클래스·변수를 적용하지 않아 그림이 검게 나왔다. 빌드 시간 실기 42초·필기 76초)

## 실기편 상태표 (book/silgi/, 2026-12-08 착수)

| KNN | 개념(실습)편 | 문제편 | QA | 검수 | 비고 |
|---|---|---|---|---|---|
| k01 | d | d | d | r | 138KB |
| k02 | d | d | d | r | 144KB |
| k03 | d | d | d | r | |
| k04 | d | d | d | r | 155KB |
| k05 | d | d | d | r | 141KB |
| k06 | d | d | d | r | 154KB |
| k07 | d | d | d | r | 160KB |
| k08 | d | d | d | r | 151KB, 문제 32 |
| k09 | d | d | d | r | 169KB |
| k10 | d | d | d | r | 141KB |
| k11 | d | d | d | r | 127KB |
| k12 | d | d | d | d → w 반영(재개) | 174KB |
| k13 | d | d | d | r | 151KB |
| k14 | d | d | d | r | 148KB |
| k15 | d | d | d | w | 163KB, 검수 재개 |
| k16 | d | d | d | r | 184KB |
| k17 | d | w | - | - | 문제편 이어 쓰기(재개 2026-12-08) |
| k18 | d | w | - | - | 문제편 집필 재개(2026-12-08) |
| k19 | d | w | - | - | 문제편 집필 재개(2026-12-08) |
| k20 | d | w | - | - | 문제편 집필 재개(2026-12-08) |
| k21 | d | w | - | - | 문제편 집필 재개(2026-12-08) |
| k99 | d | - | d | 생략(검수본 발췌) | 206KB, 반영본 재대조 완료 |

## 단계 정의

| 단계 | 내용 | 주 모델 |
|---|---|---|
| P0 | GLOSSARY 초안·확정, `tools/check_terms.py` | Sonnet → Fable |
| P1 | **26~31장 신규 집필** (섹션마다 집필→검사→검수→커밋) | Opus / Sonnet / Fable |
| P2 | 1~25장 원어 병기 패스 (P1과 병행) | Sonnet |
| P3 | 1~25장 엄밀성 보강(틀린 단순화 수정, `.deep` 추가) — 검수 보고서가 지적한 곳 위주 | Fable 검수 → Opus 수정 |
| P4 | 3권(사용자 제공 기출 자료 기반), 전권 교차 검수, index 재생성 | Opus / Sonnet |

## 섹션 상태표

기호: `-` 미착수, `w` 진행 중(세션명), `d` 완료(보고서 있음), `r` 검수 통과, `!` 문제 있음(보고서 참조)

| SEC | 원고 | 원어 병기 | 엄밀성 보강 | 검수 | 비고 |
|---|---|---|---|---|---|
| 01 | 3종 완 | d(sweep) | 반영 d | r | |
| 02 | 3종 완 | d(sweep) | 반영 d | r | |
| 03 | 3종 완 | d(sweep) | 반영 d | r | 견본 |
| 04 | 3종 완 | d(sweep) | 반영 d | r | |
| 05 | 3종 완 | d(sweep) | 반영 d | r | |
| 06 | 3종 완(qa d) | d(sweep) | 반영 d | r(Fable 재검수·반영) | |
| 07 | 3종 완(qa d) | d(sweep) | 반영 d | r(Fable 재검수·반영) | 문제 34 |
| 08 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | 문제 32 |
| 09 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 10 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 11 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | 원어 병기 4회(최저) |
| 12 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 13 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 14 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 15 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | 원어 병기 4회 |
| 16 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 17 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 18 | 3종 완(qa d) | d(sweep) | 반영 d | r(Fable 재검수·반영, 신설 절 검수·반영) | |
| 19 | 3종 완(qa d) | d(sweep) | 반영 d | r(Fable 재검수·반영) | |
| 20 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 21 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 22 | 3종 완(qa d) | d(sweep) | 반영 d | r(Fable 재검수·반영) | |
| 23 | 3종 완(qa d) | d(sweep) | 반영 d | r(Fable 재검수·반영) | |
| 24 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 25 | 3종 완(qa d) | d(sweep) | 반영 d | r(Opus 대체) | |
| 26 | 3종 완(d) | d(sweep) | 반영 d | r | |
| 27 | 3종 완(d) | d(sweep) | 반영 d | r | |
| 28 | 3종 완(d) | d(sweep) | 반영 d | r | |
| 29 | 3종 완(d) | d(sweep) | 반영 d | r | |
| 30 | 3종 완(d) | d(sweep) | 반영 d | r | 법규: 조문·시행일 Fable 검수 필수 |
| 31 | 3종 완(d) | d(sweep) | 반영 d | r | 법규: 조문·시행일 Fable 검수 필수 |

## 미결 사항 ("확인 필요" 누적)

보고서에서 나온 확인 필요 사실을 여기 모은다. 해결하면 줄을 지우지 말고 `[해결]`을 붙인다.

- [해결] [GLOSSARY] 첫등장장은 문자열 일치로 계산 — 짧은 일반어형 용어(키, 객체, 역할, 권한, 로그 등)는 실제 도입 장보다 앞설 수 있음
- [해결] [GLOSSARY] s18~s25 초안은 제목·강조·괄호 기준 추출 — 본문에 없는 용어 섞였을 수 있음(배너 그래빙, NTP 증폭 등), 본문 grep으로 거를 것
- [해결] [GLOSSARY] 에이전트가 붙인 번역어·이칭 추정(오스, 웹오센, 래티스, 설비, 비밀키, 능력 목록, 키 배포 문제 등) 확정 필요
- [원고] 원어 표기 확인: TGS가 "Server"로 병기, CER=EER 동치 표기, RSAES-OAEP·no DES 괄호, DoA 정의 (s01~s17 보고서 참조)
- [해결] [GLOSSARY] MAC 약어 충돌(Message Authentication Code / Mandatory Access Control), 같은 원어·다른 표제어 20건, 같은 표제어·다른 원어 3건 (glossary-merge.md)

## 세션 로그 (최근 5개만, 오래된 것은 지운다)

- 2026-12-08 · 진단 완료, REVISION.md·PROGRESS.md·CLAUDE.md·에이전트 4종 작성, style.css에 `.deep` 추가. 사용자 결정: 참고문헌·표준 인용·계보 제외, 기출 수집은 사용자가 직접, 26~31장 이어서 집필. 커밋 전.
- 2026-12-08 · s26~s31 집필·QA·검수·반영 완료(법령 기준일 2026-12-08 결정), GLOSSARY 1,438행 보강, check_terms.py 작성, 전권 sweep, index 재생성.
- 2026-12-08 · GLOSSARY 초안: term-annotator ×3 → 병합 1,129개. Fable 확정 진행 중(reports/glossary-review.md). 사용자 요청으로 s26~s31 집필을 GLOSSARY 확정과 병렬로 동시 착수(section-author ×6, 보고서 reports/sNN-write.md) — 용어 표기 차이는 확정 후 P2 패스에서 맞춘다.

- [해결] LEA=Lightweight Encryption Algorithm, HIGHT=HIGh security and light weigHT, SEED는 약어 아님(s03-review). DoA는 s01-review에서 판정. 원래: (glossary-review.md)
- [P2] 스크립트 병기로 괄호 겹침 "X(Orig)(설명)" 발생(s01 4, s02 9) → 정리 지시. s06부터 프롬프트에 규칙 포함. [해결] REVISION 규칙 1-6으로 반영(괄호 안 병기는 대괄호)
- [P2] 일반어로 쓰인 GLOSSARY 항목(범주·영역·객체·추론·노출 등)은 병기 생략 — GLOSSARY 정리 검토(s01-terms.md)
- [해결] [GLOSSARY] 각 reports/sNN-terms.md의 "GLOSSARY 추가 후보"를 P2 끝난 뒤 취합해 Fable 확정 (예: TOE·EAL·SEED·LEA·Rijndael·ARX·ISPN)
- [P2] "인증 기관"(원고) vs "인증기관"(GLOSSARY) 띄어쓰기 불일치 — 전권 일괄 통일 필요 (s05-terms.md)
- [원고] s08 그림 8-17 캡션 "XACML, eXtensible Access Control Markup Language의 용어" 문장 어색 — P3 손질 (s08-terms.md)
- [원고] s06 "상호 인증(cross-certification)" — 상호 인증(mutual authentication)과 혼동 우려, "교차 인증"을 주표기로 할지 검수 판정 (s06-terms.md)
- [해결] [GLOSSARY] UAF 약어 충돌(Universal Authentication Framework / Use-After-Free), FIDO 계열(U2F·CTAP·FIDO2·PKCE) 추가 후보 (s09-terms.md)
- [P2] s07 개념편은 "nonce"(17곳), 문제편·GLOSSARY는 "논스" — 개념편 표기 통일 필요 (s07-terms.md)
- [원고] s11 "TEMPEST[Emanation Security]" — TEMPEST는 약어가 아닌 코드명, Emanation Security는 EMSEC. 병기 방식 검수 판정 (s11-terms.md)
- [P2] P2 끝난 뒤 전권 번역어 잔여 일괄 점검 필요: 5절 목록 밖 장에 옛 표기 남음(s15 "접근 통제" 5회, 인증 기관/인증기관, nonce/논스 등)
- [해결] [GLOSSARY] "인증기관"이 Certification Authority(PKI)와 Certification Body(인증 제도) 두 뜻 — 행 분리 필요 (s29-write.md)
- [해결] [GLOSSARY] "위험 평가" Risk Assessment(넓은 뜻)/Risk Evaluation(좁은 뜻) 표기 결정, 취약점↔취약성 이칭 (s27-write.md). s26·s27 DoA·잔여 위험 서술 교차 확인
- [해결] [GLOSSARY] "대칭키" 행 원어가 Secret Key로 돼 있어 s22에 "대칭키(비밀키, Secret Key)"로 병기됨 — Symmetric Key로 고칠지 판정 (s22-terms.md)
- [해결] [GLOSSARY] 법률상 "전자서명"(기술 중립)과 Digital Signature 구분 비고 (s31-write.md)
- [해결] [충돌] ISMS-P 3영역 항목 수 → 확정 16/64/21, ISMS 80, ISMS-P 101 (개인정보위 인증제도 페이지, s26-review.md). 원래 기록:: s26은 22개(합계 102), s29는 2023 개정 후 21개 — s26·s29 검수에서 원문으로 하나로 확정 후 두 장 모두 반영
- [P2] s20 문제편: 문제 문장에만 나오는 용어는 문제 문장·보기에 병기함(규칙상 해설 우선) — 정답 힌트 여부 검수 때 확인 (s20-terms.md)
- [해결] [GLOSSARY] 약어 충돌 추가: MIC(Message Integrity Code / Mandatory Integrity Control), PAC(Protected Access Credential / Privilege Attribute Certificate), NAPT vs PAT 원어 (s21-terms.md)
- [s29] QA: 원어 병기 누락(기밀성·무결성·가용성, SHA-2, LSH, 부채널 공격, 블록 암호 등) — 검수 반영 때 함께 보강 (s29-qa.md)
- [s27] QA: 괄호 안 괄호 2건(개념 676 EDR, 요약 92 점수법), 병기 누락 소수 — 검수 반영 때 함께 (s27-qa.md)
- [해결] [GLOSSARY] s25 "이중 지불"→"이중 사용"(Double Spending) 통일됨 — 통용 표기는 "이중 지불"이 더 흔함, 판정. ACS 병기(인증 서버 vs 접근통제 서버) (s25-terms.md)
- [s28] QA: 괄호 안 괄호 병기 4건(방화벽·웹셸·백도어·타임스톰핑) → 대괄호, 병기 누락 후보 — 검수 반영 때 함께 (s28-qa.md)
- [s26] QA: 괄호 안 괄호 5건(개념 13·311·472, 문제 63·292) → 대괄호 — 검수 반영 때 함께 (s26-qa.md)
- [s31] QA: 괄호 안 괄호 5건, 장 단위 병기 누락(정보통신서비스 제공자·전자서명 등, 문제편 전반), 그림 31-2·14·16·33 겹침 수정 — 검수 반영 때 함께 (s31-qa.md)
- [s27] 검수 미확인: ISMS-P 1.2.3 원문, ISO/IEC 27005:2022 원문 접속 실패(기억 근거) — 2022판 명칭은 본문 미언급으로 처리 (s27-review.md)
- [해결] [GLOSSARY] "접속기록"(s30)과 "접근 로그"(s17) 둘 다 Access Log; "인증" certification/authentication 이중 의미 (s30-write.md)
- [법규] 정보통신망법 제48조의3 제1항(2026.3.31. 개정) 침해사고 신고 "24시간 이내" — s28·s31 반영. 부칙 시행일 미확인 (s28-review.md)
- [법규] CISO 겸직 제한 시행령 제36조의7 현행(시행 2026.10.2.) 수치는 s31 검수에서 확정 (s26-review.md)
- [s29] 검수 미확인: 보안적합성 검증 사전 요건, KCMVP 알고리즘 목록, CSAP 등급·유효기간, ISO/IEC 27701:2025 성격 (s29-review.md)
- [s30] QA: 괄호 안 괄호 3건(개념 788·878·1049), 병기 누락 2건(문제 418 사전 공격, 802 일방향 함수), .motive 6/16절 — 검수 반영 때 함께 (s30-qa.md)
- [법규] 방송통신위원회 → 방송미디어통신위원회(2025.10.1) — 전권 일괄 점검. 침해사고 신고 24시간 시행일 2026.10.1(부칙 공포 후 6개월, 법률 제21500호). "통신자료"→"통신이용자정보" (s31-review.md)
- [법규] 시행령 제49조②"전년도 일일평균 100만명" 개정 시점(2024.7.23 vs 2026.10) 미확인 — s29·s31 시행 시점 표기 맞출 때 주의 (s31-review.md H절)
- [s26] 반영 후 확인 필요: ISO/IEC 38500:2024 원칙 구성, 27701:2025 독립 표준 여부, ISMS-P 3부 22→21 개정 사유·연도 (s26-fix.md)
- [s28] 반영 후 확인 필요: 국내 재해복구센터 구축·운영 형태(지침 원문 미대조). 24시간 시행일은 s31 검수에서 2026.10.1. 확인됨 — s28에 시행일 표기 시 일치시킬 것 (s28-fix.md)
- [s30] 검수 미확인: 시행령 별표 1(보호책임자 경력), 전자상거래법·통비법 보존기간 원문, 종전 지침 "5일" (s30-review.md)
- [s29] 반영 후 확인 필요: 3영역 항목명 일부 고시 별표 7과 글자 대조, 차등적용 세부 대상 (s29-fix.md)
- [s31] 반영 후 확인 필요 8건(s31-fix.md): "전남광주통합특별시" 문구, 100만명 기준 변경 시점, 2026 CISO 신설 업무, 나목 개정일, 이용자 통지 "2시간" 근거 등. C-8 제11조 "대행" 범위 미확정(부분 반영)
- [s30] 반영 후 확인 필요 7건(s30-fix.md): 제34조①7호 위임, 시행령 별표 1 경력, 국내대리인 시행일 2025-10-02, 제58조 삭제 호, EU 적정성 결정 2021-12, 옛 표시 제한 출처
- [해결] [GLOSSARY] BCP 약어 충돌(Business Continuity Plan / Best Current Practice, s19). FCS 약어 충돌(Frame Check Sequence / CC 기능 클래스 FCS: Cryptographic Support) — 행 분리 (sweep-s25-s29.md)
- [해결] [GLOSSARY 재검토] sweep에서 GLOSSARY 주표기로 바꾼 것 중 시험 관용과 다를 수 있음: 경로 순회→경로 조작(s17; path traversal은 보통 경로 순회/디렉터리 트래버설, "경로 조작"은 KISA 항목명), 확인 응답 번호→확인 번호(s18), 시도-응답→챌린지-응답(s14). 추가 후보 RIP·TLS(Thread Local Storage)·SPF 약어 충돌 (sweep-s13-s18.md)
- [해결] [GLOSSARY] 이칭 칸이 넓어 check_terms 옛 표기 오탐 다수(인증서, 해시값, 충돌 내성 계열, 이동 암호, 우선순위, 마스터 등) — 이칭 칸 좁히기 (sweep-s01-s06.md)
- [해결] [GLOSSARY 재검토] s11 "침투 테스트" vs 주표기 "모의 해킹" (sweep-s07-s12.md)
- [전권] 괄호 겹침 검사가 원문 정규식이라 태그 사이 겹침을 놓침(s01: 태그 벗기면 겹침 12·잇댐 5 등) — check_terms --parens 추가 후 전권 재점검 (s01-review.md)
- [해결 P4-2] [GLOSSARY 제안] P3 검수에서 나온 GLOSSARY 변경 제안은 각 sNN-review.md에 있음(s01: MTTF·위험 수용 기준, 논스 이칭; s02: 3건) — P3 끝난 뒤 일괄 판정
- [암호 현행] NIST IR 8547 최종(2026-10): RSA·DH·ECC 2030 이후 자제(deprecated)·2035 이후 금지 — s02·s04·s06·s07 키 길이 서술 일치 확인. PQC 표준 2024 확정(FIPS 203/204/205) (s04-review.md)
- [전권] P2 자동 병기가 합성어를 쪼갠 곳 발견(공유 비밀(Shared Secret)키, 사용자 인증(User Authentication)서, 도청(Eavesdropping)자 등) — check_terms --splits 추가 후 전권 정리 (s06-review.md)
- [s09] 반영 때 새로 쓴 미확인 사실 3건(AD 사전 인증 기본 요구, 동기화 패스키 서명 카운터 0, Argon2id 구성) — Fable 재검수 때 확인 (s09-fix.md)
- [s08] 미반영 1건: 안전성 확보조치 기준 제5조(C-14) 원문 대조 후 반영. BlastRADIUS·TACACS+ over TLS 기억 근거 서술 (s08-fix.md)
- [해결 P4-2] [GLOSSARY] KEK 약어 충돌(Key Encryption Key / 보안 부팅 Key Exchange Key) (s12-review.md)
- [기준] KISA 주요정보통신기반시설 기술적 취약점 분석·평가 상세가이드 2026판(U-xx 항목 재편) — s15 검수는 원문 대조, s14(윈도 W-xx)는 기억 근거. P4에서 s14·s15·s17 기준값을 2026판으로 교차 확인 (s15-review.md)
- [교차] 참조 모니터 요건 "변조 방지(Tamper Resistance)" vs "부정 조작 불가(Tamperproof)" — s12 기준으로 s02·s08·s11 용례 통일 확인(P4) (s12-fix.md)
- [해결 P4-2] [GLOSSARY] 보안 경계: Security Boundary(s14 UAC·프로세스) vs Security Perimeter 구분 행 필요 (s14-fix.md)
- [해결 P4-2] [GLOSSARY] 패스워드/비밀번호 — 본문은 기존 "패스워드" 유지, KISA·법령 항목명은 원문 "비밀번호"(공식 항목명 규칙). GLOSSARY에 행 추가 (s15-fix.md)
- [해결 P4-2] [GLOSSARY] 매체 접근 제어(Medium Access Control) 행 — check_terms "접근 제어" 오탐 원인 (s18-review.md)
- [해결 P4-2] [GLOSSARY] 반환 주소 vs 리턴 주소 주표기(s16 검수자는 리턴 주소 권고), 섀도 스택 행 추가 (s16-review.md)
- [해결: 원고 s15·s17] [GLOSSARY 남음] chattr 속성은 확장 속성(xattr)이 아니라 파일 속성(inode 플래그) — 결정: "파일 속성(File Attribute)"으로. s17은 반영 중, s15 원고와 GLOSSARY "확장 속성" 행은 P4에서 정정 (s17-review.md)
- [해결 P4-1] 망분리 대상 100만 명 기준이 안전성 확보조치 기준 고시 제2026-9호에서도 같은지(s20·s30), 고시 제5·6·8조 원문 대조 — s08·s17·s20 검수가 모두 미확인으로 넘김. P4 최우선
- [해결 P4-2] [GLOSSARY] SPI 원어 Security Parameters Index(복수형, RFC 4301 표기) 확정. [교차] TLS 1.3 "항상 PFS" 서술 — PSK 단독·0-RTT 예외, s22·s04·s07에도 같은 서술 있는지 P4 확인 (s21-review.md)
- [해결 P4-2] [GLOSSARY] SET CCA·MCA·PCA 행(선택 암호문 공격 CCA, 정책 인증 기관 PCA와 약어 충돌), CAS 이칭 "제한 수신 시스템" (s25-review.md)
- [표준 현행] DMARC RFC 9989(2026-05, RFC 7489 대체), OpenPGP RFC 9580(RFC 4880 대체) — 다른 장(s06 PGP 등)에 옛 번호 있는지 P4 확인 (s22-review.md)
- [P4 사전 점검 완료] 옛 RFC 번호·TLS 1.3 PFS·방송통신위원회 잔존 표기 전권 grep — 모두 의도한 안내 문장, 정정 불필요(2026-12-08)
- [방향 확정 2026-12-08] 필기 → book/pilgi/, 실기 → book/silgi/(OUTLINE 21장+부록, AUTHORING-silgi). 병렬 적극 활용. 원래 기록: 사용자: 필기/실기 분리 + 기출문제 반영 요청. 실기 목차(6 PART·18 SECTION + 문제편 6영역·부록 명령어 요약)를 받음. 현재 원고 키워드 대조 결과 실기 공백: Shellshock 0, SecaaS 0, 검색엔진 노출(robots.txt) 0, DRDoS 용어 0, 그 밖에 SNMP·라우터 보안·nessus·chkrootkit·침해사고 시나리오·MySQL 점검은 얕음. 기출은 CLAUDE.md 규칙대로 사용자가 book/sources/에 넣으면 분석(외부 사이트 수집 안 함). 구성안 확정 대기.
- [범위] 필기·실기 출제 범위 기준표는 에이전트 정의(section-author·academic-reviewer·qa-checker)에 하드코딩. 공백: 리버스 엔지니어링(s16), 모바일 보안·WAP·RFID·기기 인증(s21), AI 보안(s25), 클라우드컴퓨팅법(s31), 자바 보안(s24) — P4에서 해당 장 보강
- [실기] 그림 번호·페이지 머리 형식이 장마다 다름 — 규칙 확정(AUTHORING-silgi "번호·머리 형식"), 전 장 집필 후 일괄 정리 (k03-qa.md)
- [해결 기각 k01-review] s14 WMIC 서술
- [해결 p4-glossary-2] [GLOSSARY] DORA 행 원어 칸 정리 필요("Discover, Offer, Request, Ack, DORA") (p4-sweep-s13-s18.md)
- [해결 p4-glossary-2] [GLOSSARY] EUF-CMA 원어(adaptive 유무), 신청자·전자서명 알고리즘·사용자 인증 행 용도 점검 (p4-sweep-s01-s06.md)
- [기준 자료] KISA 상세가이드 2026판 게시물 URL은 postSeq=22 (k05-review.md). 원문 사본은 임시 폴더라 보존되지 않음
- [교차] k13이 RFC 9989 원문으로 pct·rf·ri 삭제를 확인 — 필기 s22(rf·ri 미확인으로 둠)에 반영 후보 (k13-write.md)
- [필기·실기 정정 결정] PROMISC: k07 검수 실측 — libpcap으로 켠 무차별 모드는 ip link의 PROMISC 플래그로 안 보이고 `ip -d link`의 promiscuity 카운터만 오른다. s18 개념편 12절·k06 서술을 이 구체 사실로(P4 교차 정리) (k06-review.md, k07-review.md)
- [해결 p4-pilgi-fix-s14-s29.md] s14 2658행 W-42 인용에 "서버 2008 이후 덮어쓰기 날짜 지정 불가" 단서 (k05-fix.md)
- [범위] 필기 s22에 SNMP 서술 없음(필기 SECTION 24 네트워크 관리) → s22 범위 보강 진행 (k10-review.md). [교차] U-58 판정 해석 k04·k10 통일
- [해결 P4 범위 보강 반영 완료(p4-scope-fix.md)] s16(리버스 엔지니어링·자원 고갈), s21(WAP·RFID·모바일), s22(SNMP, 진행 중), s24(자바 보안), s25(AI 보안) 신설 절. 확인 필요: 보안 관리자 JDK 24 비활성 — 보강 끝나면 Fable 1회로 묶어 검수. 확인 필요: 저작권법 역분석 조항, root nproc 한도 (s16-scope.md)
- [해결 p4-glossary-2] [GLOSSARY] 디인증(s21) vs 인증 해제(k08) — Deauthentication 표기 확정 (k08-review.md)
- [교차] KISA 2026판 DBMS 분야 D-01~D-26(4분야), SQL Server 인증 모드 = D-16 — k05 7절 "가이드 밖" 서술 정정(k14 fix에 포함) (k14-review.md)
- [해결: s23·s28, k18 남음] %b 규칙("200 0"→"-") 실제 위치: s23 개념 1693·1705, s23 문제 784, s28 개념 916·917, s28 문제 724·726, k18 개념 287 (k12-review.md)
- [해결 rescore-k01-k07·k08-k14·k15-k21.md] 실기 배점 통일 642문항(자동 합계 검사 대기)
- [결정 2026-12-08] 주표기 "공동 책임 모델"(이칭 책임 공유 모델·공유 책임 모델) — AWS·MS 한국어 공식 표기 근거(k15-review.md). GLOSSARY 9행·1524행 합치기, 필기 6곳(s26 개념·문제·요약, s29, s31 2곳) 치환은 P4 교차 정리에서
- [범위] 필기 s25에 클라우드 보안 절 없음, 필기편에 제로 트러스트·SASE 없음 — 필기 SECTION 18·30 대응 보강 후보 (k15-write.md)
- [해결 p4-glossary-2] [GLOSSARY] 1416행 비고 "경로 추적" 정리 여부 (k11-fix.md)
- [해결 p4-glossary-2] [GLOSSARY] STS: Security Token Service(k15)와 기존 STS 행 구분 (k15-qa.md)
- [k07-fix] PROMISC "나타나지 않을 수 있다"→"나타나지 않는다"로 k07에서 단정 — k06·s18도 맞출지 판단 필요. GLOSSARY 후보: Hulk DoS, Hash DoS, Slow HTTP Header/POST/Read DoS (k07-fix.md)
- [필기 정정 후보] s17: Tripwire ReadOnly 마스크 "모두 본다" 오류, Tripwire SHA-2 선택지 서술, chkrootkit 출력 문구 (k17-write.md)
- [실기 교차] k01에서 k18(침해사고 시나리오)로 가는 링크 없음 — 일괄 정리 때 1줄 추가 후보 (k18-qa.md)
- [해결 p4-glossary-2] [GLOSSARY] SSP 약어 충돌(Secure Simple Pairing / Stack Smashing Protector) (p4-scope-fix.md). [필기 정정 후보] s29 그림 29-33 "국내 소재" 표현 (k15-fix.md)
- [해결 cross-k17-fix.md] Nikto 2.5.0 기본 UA(Chrome 문자열) — k12·s17·s23; s17 정정 3건; k03 chkrootkit -q 출력 (k17-review.md)
- [해결(원문 대조 대기) p4-pilgi-fix-s14-s29.md] s29 표(299행 부근) ISMS-P 2영역 "계약 만료 시 보안" 약칭 → "외부자 계약 변경 및 만료 시 보안" 확인 (k20-review.md, ISMS-P 항목명은 기억 근거)
- [해결 p4-glossary-2] [GLOSSARY] 스크러빙 센터/세척 센터 혼용 — 주표기 결정 후 k07 1곳 맞춤 (k19-review.md)
- [해결 cross-k21-fix.md] 겸직 제한 금액·제48조의3 제4항·유출 72시간은 k21 기재 기준 — k21 검수 결과로 재대조 (k20-fix.md)
- [옛 표기] s31 개념편 860행 "디지털 서명" 2건 (cross-k21-fix.md)
- [색인] pilgi/build_index.py: 머리글 "필기·실기 3권 세트" → "필기편", 책 첫 페이지(../index.html) 링크 추가. k99 11.2절 AIDE LOG 그룹(+sha256) 항목 추가 여부 (silgi-finish.md)
- [해결 sweep3-*.md] [P4-3] GLOSSARY 1,705→1,912행, 원고 치환·병기 sweep 완료. 부록 k99는 병기 대상 제외(REVISION 결정).
- [해결 p4-glossary-3.md] 전자서명 행 비고(법적 전자서명 vs 디지털 서명 구분) 비어 있음 — s31 4곳 판단 근거 (sweep3-s16-s31.md)
- [해결 p4-ismsp-names.md, p4-fix-ismsp.md] ISMS-P 항목명 2.2.4·2.3.2·2.3.4(s29·k20 기억 근거) — 인증 고시 별표 7 원문으로 확인 필요. CSAP 등급별 국내 소재 요건 (p4-pilgi-fix-s14-s29.md)
- [해결 cross-p4-fix.md (s23은 p4-fix-s23)] Nikto UA: 브라우저 문자열은 2.5.0 판만 해당(master는 다시 Nikto 형식), 2.1.x UA에 `(Test:…)` 꼬리 — s17·s23·k12·k17·k99 "2.5.0부터" 표현 정정 (p4-rereview-s23.md)
- [해결 p4-fix-s22, cross-p4-fix] DNS 루트 KSK 두 번째 교체(2026-10-11, IANA) — s22 외 k09 등 다른 장 확인 (p4-rereview-s22.md)
- [해결 p4-leftovers.md] "인증 기관" 띄어쓰기 3곳(vol1 s25 73, vol2 s01 445, s25 450), vol3 sample-symmetric "nonce" 11곳, s30P 803 "변조 방지" 병기, k03 q10 채점 기준 없음 (p4-audit.md)
- [해결 p4-fix-s18.md] 필기 SECTION 22 VLAN 구성·관리(트렁크·액세스, 802.1Q, VLAN 호핑) 공백 → s18 1절 소절 신설 (p4-rereview-s18.md)
- [확인 필요] chkrootkit ifpromisc 출력 `PROMISC PACKET SNIFFER` 예(k17 1144·1396, k99 922) — libpcap만 돌 때 출력 형태, rkhunter 무차별 모드 검사 방식 (cross-p4-fix.md)
- [해결 p4-glossary-3.md] 패스워드 기반 KDF·키 기반 KDF 후보, HKDF 첫 장 s21→s07 (p4-fix-s07.md)
- [해결 p4-glossary-3.md] RMON·프로브·폴링 후보 (p4-fix-s22.md)
- [해결 p4-glossary-3.md] HTTP 응답 분할·열린 리다이렉트·XPath 인젝션 후보. [원문 확인] KISA 보안약점 항목명 대응표(s23 지적 7 보류) (p4-fix-s23.md)
- [해결 p4-leftovers.md] s31 개념편 1262행 CSAP 유형 IaaS·SaaS·DaaS → 현행 IaaS·SaaS·PaaS·복합(종전 유형은 경과조치) (p4-fix-ismsp.md)
- [해결 p4-fix-new-s18-s19.md] s19 7절 ntp.conf 예시를 k19 반영본(limited·disable monitor 단서)과 맞출지 (p4-fix-s19.md)
- [실기 후보] VLAN 호핑이 실기 k07·k09에 없음 — 넣을지 검토 (p4-fix-s18.md)
- [해결 score-qa·score-fix.md] k01 q02·q23 섞임 없음, k02 q14 "disable만 쓰면 1점"과 항목 배점 불일치 (rescore-k01-k07.md)
- [해결 p4-glossary-3.md] 누적 추가 후보: STP·BPDU 등 16개(p4-fix-new-s18-s19), s18 13행(p4-fix-s18), RMON·프로브·폴링, HTTP 응답 분할·열린 리다이렉트·XPath 인젝션, 패스워드/키 기반 KDF, 전자서명 비고
- [P5 GLOSSARY 후보] 예약 작업(Scheduled Task) (k18-student-fix.md)
- [P5 GLOSSARY 후보] EDNS0, MPM, GeoIP 차단 (s19-student-fix.md)
- [P5] 요약본 30KB 초과: s03 31.0KB, s06 32.4KB — PDF 단계에서 분량 점검 (student-fix 보고서)
- [P5 확인 필요] s01 DoA = Degree of Assurance 1차 출처 미확인(관용 약어로 표기) / GLOSSARY 후보: DR, UPS (s01-student-fix.md)
- [P5] 요약본 30KB 초과 추가: s01 32.2KB
- [P5 GLOSSARY 후보] 와이드 파이프(Wide-Pipe) (s05-student-fix.md)
- [P5] 요약본 30KB 초과 추가: s02 31.2KB / GLOSSARY 후보 4 (s02-student-fix.md)
- [P5 GLOSSARY 후보] 위수, 군 (s04-student-fix.md)
- [P5 GLOSSARY 후보] SCTP, AVP, XTACACS, Privilege Level, 보안 커널 데이터베이스 (s08-student-fix.md)
- [P5 전권 점검 필요] 문제편 그림의 SVG <title>(마우스오버 문구)이 정답을 드러내는 경우(s13 Q06에서 발견) — 전 문제편 일괄 점검 (s13-student.md)
- [P5 GLOSSARY 후보] ACS 두 번째 뜻 Assertion Consumer Service (s09-student-fix.md)
- [P5 GLOSSARY 후보] 통제자(controller), 맹목적 쓰기(Blind Write) (s10-student-fix.md)
- [P5 의견] s07 HKDF를 KBKDF 아래 둔 분류가 느슨함 — 검토 후보 (s07-student-fix.md)
- [P5 확인 필요] s11 레인보 테이블 명명 유래(열마다 다른 축소 함수=무지개, Oechslin 2003) / GLOSSARY 후보: 웨어 레벨링, 미탐·오탐 / 요약본 32.7KB (s11-student-fix.md)
- [P5 전권 문제] 필기 정답 선지가 가장 긴 비율 장마다 ~50%(우연 25%), s15·s22 등 정답 번호 주기 반복. s12 이후 반영분은 FIX-BRIEF에 포함, s01~s11·s19는 별도 일괄 패스 필요 (2026-12-09 측정)
- [P5 확인 필요] s14 PAC 티켓 서명·전체 PAC 서명 도입 시기("2020년 이후"로만 기술) / GLOSSARY: SPN 동음이의(Service Principal Name) (s14-student-fix.md)
- [P5 GLOSSARY 후보] 정형 기법, 실제/유효 사용자 ID, 평문 키 보호기, 플랫폼 키 (s12-student-fix.md)
- [P5 전권 문제] 필기 23개 장에서 01부터 4문항 묶음이 모두 ①~④ 순열(세 개 알면 네 번째 확정). FIX-BRIEF (b)에 포함. s01~s14·s19는 장별 반영이 끝난 뒤 별도 "정답 배치 패스"(선지 재배열 + 정답 최장 비율 30% 이하 + title 점검) 필요
- [P5 확인 필요] s15 pam_securetty 파일 없을 때 판정, 27③ ruserok .rhosts 권한 검사 / GLOSSARY 후보: EUID, POST, initramfs, 단일 사용자 모드, cgroup (s15-student-fix.md)
- [P5 확인 필요] s16 저작권법 제101조의3 호 번호 원문 대조 (s16-student-fix.md)
- [P5 확인 필요] s17 KISA U-21/U-67/U-65 공식 항목명, 30번 해설 "SetUID passwd에 S 플래그" (s17-student-fix.md)
- [P5 확인 필요] s20 Snort 2 within 기준점(이전 일치 끝 vs 끝+distance), 개념 8.3 (s20-student-fix.md)
- [P5 결정 필요] 필기 문제편 실기형 채점 기준이 분수(1/3 등) 표기 — 실기편 배점 규칙(3·12·16점)을 필기편에도 적용할지 (s21-student-fix.md)
- [P5 GLOSSARY 후보] Bearer 토큰, ORM, CI/CD, 출처 반사 (s23-student-fix.md)
- [P5 GLOSSARY 후보] 오용 사례, 흐름 통제, 추론 통제, SAST, DAST, DTD, 스택 검사 (s24-student-fix.md)
- [P5 GLOSSARY 후보] IXFR, EDNS0, PXE, SDID, PSD, TLD, FQDN, WebDAV, 응용 프로그램 풀 (s22-student-fix.md)
- [P5 확인 필요] s26 ISO/IEC 38500 최신판 원칙 구성, ISMS-P 1.2.3 "수용 가능한 위험 수준" 원문 / GLOSSARY: 위험 선호, PBRM (s26-student-fix.md)
- [P5 확인 필요] s29 ISO/IEC 27701:2025 현황, 보안기능 확인서 세부(국정원 지침), CMVP 시험기관 구조 (s29-student-fix.md)
- [P5 GLOSSARY 결정] s28 "비가시성"(포렌식) vs 워터마크 비가시성(Imperceptibility) 동형이의 (s28-student-fix.md)
- [P5 전권 점검] 실기 문제 머리 태그가 공격명 등 정답을 드러냄(k07에서 발견) — k01~k06은 규칙 추가 전 반영, 정답 배치 패스 때 함께 점검
- [P5 확인 필요] k01 RID 500 잠금 적용, net accounts 출력 형식 / GLOSSARY: SRM (k01-student-fix.md)
- [P5 정답 배치 패스 때 점검] 쉬운 문제 교체로 난이도 하 비율이 목표(20%)보다 낮아진 장 있음(s31 12.5%) — 전 장 난이도 분포 재측정
- [P5 GLOSSARY 후보] 양벌규정, 아이핀(i-PIN), 전자서명검증정보, 통신제한조치 (s31-student-fix.md)
- [P5 확인 필요] k06 nmap 기본 SYN 윈도우 1024 판별 / k03 28번 해설 FORTIFY의 %n 거부 문장 (student-fix 보고서)
- [P5 확인 필요] k05 텔넷 서버 2016 제거, ForceKeyProtection 값, W 항목 번호 (k05-student-fix.md)
- [P5 확인 필요] k04 sshd -T without-password 표기, RHEL /var/spool/cron 700, 공개 읽기 sudoers.d 처리, chrony 소스 선택 (k04-student-fix.md)
- [P5 확인 필요] k09 %SEC-6-IPACCESSLOGNP 메시지명 / GLOSSARY: GTSM, ECMP, Zone-Based Firewall, bogon, LSRR/SSRR (k09-student-fix.md)
- [P5 확인 필요] k07 nmap 재전송 시 포트·seq 변경, martian source 기록 조건, Tomcat maxPostSize (k07-student-fix.md)
- [P5 GLOSSARY 후보] 모니터 모드, U/L 비트, MODP, MDM (k08-student-fix.md)
- [P5 확인 필요] k12 TRACE 응답 내부 단계, 기본 핸들러·mod_dav 405/204 동작 (k12-student-fix.md)
- [P5 확인 필요] k13 DMARC 트리 탐색 라벨 생략 지점, bits= = {auth_ssf}, 큐 보관 5일 (k13-student-fix.md)
- [P5 확인 필요] k14 MySQL 오류 1290/1045/1143 문구, world-writable 옵션 파일 무시, 일반 로그 Execute 줄 (k14-student-fix.md)
- [P5 확인 필요] k20 ISMS-P 2영역 항목 번호·이름 고시 대조 (k20-student-fix.md)
- [P5 의견] k18 strace EINPROGRESS가 문제에서 빠짐 — 다음 개정 때 실무형에 한 줄 추가 검토 (k18-student-fix2.md)
- [P5 GLOSSARY 결정] PAC 동음이의(Proxy Auto-Config vs Privilege Attribute Certificate), 포워드 프록시, 리전, 인증서 투명성 (k15-student-fix.md)
- [P5 확인 필요] k17 rkhunter ALLOW_SSH_ROOT_USER 비교 방식·PKGMGR 기준값 저장 시점, chkrootkit -s/-n, AIDE X 묶음 구성 (k17-student-fix.md)
- [해결 2026-12-09, p6-final-items.md] s31 q23 전자서명법 제2조 현행 용어(전자서명검증정보 서술 교체) — law.go.kr 직접 대조 필요 (p6-terms-pilgi-d.md)
- [해결 2026-12-09: 변조 용이성(Fragility), ACE=보호프로파일 합성 평가] 취약성(디지털 증거 특성) vs 취약점 이칭 칸, ACE(CC 클래스) vs Access Control Entry (p6-terms-pilgi-d.md)

## v3 개정판(2026-12-10~) — `book-v3/`
사용자 요구: 원본 `book/` 동결, 별도 디렉토리에 반영본. ① 개념서·문제집 분리(PDF 4권) ② 필기 문제를 "옳은 것/옳지 않은 것" 서술형 4지 택일로, 해설 선지별 ③ 도해 보강(PKI·X.509 지적).
- [x] book-v3 사본, build_pdf 4권 분할(c11f970)
- [x] v3-문제 s01~s31: 전 장 옳지 않은 것 ≥45%·옳은 것 ≥35%·기타 ≤15%, 낱말 선지 0, 모든 4지 문항 선지별 해설("바르게 고치면"). 정답 번호는 그대로(정답 배치 규칙 유지)
- [x] v3-도해 필기 개념편 31장 + 실기 개념서 21장(k01~k21): h3 감사로 그림 대폭 추가(예: s06 37→63, PKI·X.509 전면). 그림 번호 재매김에 따른 문제편 참조는 원본 대조 스크립트로 전수 점검(불일치 0)
- [x] PDF: pilgi-concept 1869쪽, pilgi-problems 988쪽(20261210-0546), 실기 2권 빌드
- [ ] 검수 필요(academic-reviewer): s20 conntrack "연결 없는 ACK" INVALID/NEW 서술 충돌, k21 제25조②(목욕실 등) 예외 단서, k08 IKE_AUTH 알림 서술 정정 확인, k17 Tripwire 단계별 패스프레이즈, s21 PRESENT 제원, s15 q13 비활성 기간 하루 차이
- [ ] GLOSSARY 후보(각 보고서 book-v3/reports/v3/*): 메시지 스케줄, 불투명 술어, 루트/지정 포트, 큐 ID, 능력 교환 요청(CER 동음 약어) 등
