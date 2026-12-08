상태: 완료
담당 파일: book/GLOSSARY.tsv (갱신), book/reports/glossary-supplement.md
한 일: 확정본 1,049행 → 1,438행. 추가 389행(첫등장장 기준 s01~s25 213, s26~s31 176), 기존 행 수정 16건(표제어 변경 0, 이칭·원어풀이만), 삭제 0. 미결 판정 14건 결론, 원고 치환 목록 26종 작성.
검사 결과: 전 행 6열, 표제어 중복 0, 원어 빈칸 0, 정렬 첫등장장→한글(코드포인트), 이칭이 다른 표제어와 겹치는 행 0. 약어 충돌 13종은 의도적으로 남김(3절). 원어 중복은 대소문자만 다른 SEED/시드(Seed) 1쌍.
확인 필요: (1) 접속기록 = Access Record, 가명정보 = Pseudonymized Information은 법령 영문본 원문 대조 없이 기억으로 정했다. (2) AXFR은 공식 풀이름이 없어 원어를 AXFR 그대로 뒀다. (3) 국내 법률 이름의 영문명은 등재하지 않았다(원어가 한국어). (4) 첫등장장은 여전히 문자열 일치 기준이고 일반어형 표제어 40여 건은 손으로 지정했다(5절).
다음 사람에게: 일괄 정리는 4절 표를 그대로 쓰면 된다. 횟수는 장별 3개 파일(요약·개념·문제) 합계이고 태그를 뗀 텍스트 기준이라 SVG 라벨도 들어 있다. check_terms.py는 표제어 끝의 한정 괄호 `(PKI)·(무선랜)·(메모리)·(스케줄링)·(망분리)·(EAP-FAST)·(사고 대응)·(인증 제도)·(제도)·(전자서명법)·(좁은 뜻)`를 떼고 비교해야 하고, 그 11행과 약어 충돌 13종은 문맥을 가려야 하므로 자동 삽입 대상에서 빼야 한다. 임시 파일은 scratchpad의 glossary-supplement/ (cand.txt 후보, build.py 적용 스크립트, GLOSSARY.before.tsv 갱신 전 사본, result.json 변경 내역).

## 완료 지점
- [x] 1. 미결 사항·후보 절 취합(s01~s25 terms, s26~s31 write)
- [x] 2. 후보 약 480건을 GLOSSARY·원고 문자열과 대조
- [x] 3. GLOSSARY.tsv 갱신·검사
- [x] 4. 보고서
남은 일: 없음.

## 1. 미결 판정 결과

| 미결 항목 | 판정 | GLOSSARY 반영 | 원고 영향 |
|---|---|---|---|
| 대칭키 원어(Secret Key) | 오기는 아니지만 병기가 어긋난다. 대칭키 = Symmetric Key, 비밀키 = Secret Key로 행을 나눈다 | `대칭키 / Symmetric Key` 신설. `비밀키`의 이칭 "대칭키" 삭제 | "대칭키(비밀키, Secret Key)" s07(2) s22(1), "대칭키[비밀키, Secret Key]" s22(1), "대칭키(Secret Key" s06(1) → 4절 |
| 인증기관 CA / Certification Body | 행 분리 | `인증기관(인증 제도) / Certification Body / CB`, `인정기관 / Accreditation Body`, `인증(제도) / Certification`, `인정(인증 제도) / Accreditation` 신설. 기존 `인증기관 = CA` 유지 | 없음. s26·s29가 이미 Certification Body로 병기(3회) |
| "인증 기관" 띄어쓰기 | 붙여 쓴다(전자서명법·KISA 표기). 등록기관·검증기관·인정기관도 같다 | 표제어 그대로 | 인증 기관 8회, 등록 기관 3회, 검증 기관 6회, 인정 기관 1회 → 4절 |
| 상호 인증 vs 교차 인증(Cross-certification) | "상호 인증"을 주표기로 유지한다. 시험·KISA가 "상호인증"으로 쓰고, 원고가 이미 4곳 모두 "상호 인증(Cross-certification, 교차 인증)"으로 병기했다 | `상호 인증(PKI)` 유지, 원어풀이에 Mutual Authentication과 다르다는 비고 추가 | 치환 없음. s06 개념편 첫 등장에 "사용자와 서버가 서로를 확인하는 상호 인증(Mutual Authentication)과 다른 말"이라는 한 문장을 두라고 권고. s21 "상호인증" 1회는 "상호 인증"으로 |
| TEMPEST 병기 | TEMPEST는 약어가 아니라 코드명이다. Emanation Security는 "방사 보안"의 원어다. 둘을 괄호로 묶으면 틀린다 | `TEMPEST / TEMPEST` 신설(원어풀이에 코드명 설명). `방사 보안`의 이칭에서 TEMPEST 삭제 | s11 "TEMPEST[Emanation Security]" 1회 → "TEMPEST[누설 전자파 대책의 코드명]". 방사 보안(Emanation Security) 병기 3회는 그대로 |
| 이중 사용 / 이중 지불 | "이중 사용" 유지. 전자화폐 요구조건의 시험 표기는 "이중 사용 방지"다. 블록체인 문맥의 통용 표기가 "이중 지불"이므로 이칭으로 허용한다 | 원어풀이에 문맥 구분 추가 | 치환 없음(이중 사용 s25 37회, 이중 지불 0회). s25 블록체인 절 첫 등장에 "이중 사용(Double Spending, 이중 지불)" 권고 |
| 위험 평가 Assessment / Evaluation | 두 행. 단독 "위험 평가"는 넓은 뜻(Risk Assessment), 좁은 뜻은 한정어를 붙인다. s27 표기와 같다 | `위험 평가 / Risk Assessment`, `위험 평가(좁은 뜻) / Risk Evaluation` 신설 | s27 요약의 "위험 평가(Risk Evaluation) = DoA와 비교·판단" 2곳은 "좁은 뜻의 위험 평가(Risk Evaluation)"로. "위험평가" s29(24) s31(1) → "위험 평가" |
| 취약점 / 취약성 | "취약점" 유지, 이칭에 "취약성" 추가. CC의 AVA "취약성 평가·분석"은 공식 번역이라 그대로 둔다 | 이칭 추가 | s29 13회는 CC·ISMS 문맥이라 유지. s10(1) s26(2) s27(2) s28(1)은 "취약점"으로 |
| 접속기록 / 접근 로그 | 다른 말로 본다. 접근 로그 = 웹 서버 등의 Access Log, 접속기록 = 안전성 확보조치 기준의 법정 용어 | `접속기록 / Access Record` 신설. `접근 로그 / Access Log` 유지 | s30 "접속기록(Access Log)" 2회 → "접속기록(Access Record)". s30 "접속 기록" 1회 → "접속기록" |
| "인증" 이중 의미 | `인증 = Authentication` 유지, `인증(제도) = Certification` 신설 | 위와 같음 | s29의 "인증(Certification" 병기 4회는 맞다 |
| 전자서명 법률 개념 | 표제어 `전자서명 = Digital Signature` 유지. 법률 개념은 별도 행 | `전자서명(전자서명법) / Electronic Signature` 신설 | 없음. s31이 이미 구별해 썼다 |
| 허용 목록 단독 표제 | 행 분리 | `허용 목록 / Allowlist`, `차단 목록 / Denylist` 신설. 화이트리스트·블랙리스트의 이칭 비움 | 치환 없음. 장 첫 등장에 허용 목록(Allowlist) 병기 대상(71회 9개 장) |
| MIC 충돌 | 행 분리 | `MIC(무선랜) / Message Integrity Code` 신설. `강제 무결성 통제 / MIC` 유지 | s21 MIC 56회, 병기 0. 첫 등장에 "MIC(Message Integrity Code)" 필요 |
| PAC 충돌 | 행 분리 | `PAC(EAP-FAST) / Protected Access Credential` 신설 | s21 1회. 원고의 "PAC(보호용 자격 증명)"에 원어 추가 |
| UAF 충돌 | 행 분리 | `UAF / Universal Authentication Framework` 신설(s09). `해제 후 사용 / UAF`(s16) 유지 | 없음 |
| NAPT / PAT | 원어가 다르다. NAPT = Network Address Port Translation(RFC 2663·3022), PAT = Port Address Translation(시스코 용어). 기능은 같다 | `NAPT` 행 신설, PAT 이칭에서 NAPT 삭제 | s21의 NAPT(Network Address Port Translation) 병기 2회는 맞다. s18·s20의 NAPT(5회)에 PAT의 원어를 붙이지 말 것 |
| ACS 병기(s25) | Access Control Server가 맞다(3-D Secure). "인증 서버"는 기능 설명이지 번역어가 아니다 | 변경 없음 | 없음 |
| 스케줄링의 "비선점" | 교착 상태 조건 No Preemption과 원어가 다르다 | `비선점형 / Non-preemptive`, `선점형 / Preemptive` 신설 | s12 요약 "스케줄링 비선점(No Preemption): FCFS…" 1곳 → "비선점(Non-preemptive)". 교착 상태 쪽 1곳은 그대로 |
| 변조 방지 tamperproof(s12) | 참조 모니터 조건의 고전 표현이라 허용 | 이칭에 "부정 조작 방지(Tamperproof)" | 없음 |
| MAC 플러딩·SPAN 이칭 칸 괄호 | 행 분리 | `MAC 플러딩 / MAC Flooding`, `SPAN / Switched Port Analyzer` 신설. 스위치 재밍·포트 미러링 이칭 비움 | 없음 |
| nonce / 논스 | 기존 결정(논스) 유지 | 변경 없음 | nonce 56회 → 4절(코드·필드명 제외) |
| 일반어 표제어(범주·영역·객체 등) | 삭제하지 않는다. 시험 용어다. 도구가 자동 삽입에서 빼는 것으로 처리 | 변경 없음 | 없음 |

## 2. 기존 행 수정 16건 (표제어 변경 없음)

| 표제어 | 열 | 전 → 후 |
|---|---|---|
| 비밀키 | 이칭 | 대칭키 → (비움). 원어풀이에 "대칭키 암호의 키를 가리키는 다른 이름. 개인키(Private Key)와 다르다" |
| 화이트리스트 / 블랙리스트 | 이칭 | 허용 목록(Allowlist) / 차단 목록(Denylist) → (비움, 별도 행) |
| 스위치 재밍 | 이칭 | MAC 플러딩(MAC Flooding) → (비움, 별도 행) |
| 포트 미러링 | 이칭 | SPAN(Switched Port Analyzer) → (비움, 별도 행) |
| 방사 보안 | 이칭 | TEMPEST → 방출 보안 |
| PAT | 이칭 | 포트 주소 변환, NAPT → 포트 주소 변환 |
| 취약점 | 이칭 | + 취약성 |
| 시스템 호출 | 이칭 | + 시스템 콜 (s16 14회, s17 1회가 이 표기) |
| C&C | 이칭 | + C2 (s28 2회) |
| 디지털 워터마킹 | 이칭 | + 워터마킹 |
| 변조 방지 | 이칭 | + 부정 조작 방지(Tamperproof) |
| 비간섭 모델 | 이칭 | + 고건-메세거 모델(Goguen-Meseguer Model) |
| 이중 사용 | 원어풀이 | 문맥 구분 비고 |
| 상호 인증(PKI) | 원어풀이 | Mutual Authentication과 다르다는 비고 |
| 비선점 | 원어풀이 | 스케줄링의 비선점형과 원어가 다르다는 비고 |

원고 영향은 모두 0회다(표제어를 바꾸지 않았다).

## 3. 추가 389행

첫등장장별: s01 22, s02 16, s03 5, s04 7, s05 7, s06 11, s07 5, s08 3, s09 8, s10 1, s11 10, s12 11, s13 18, s14 3, s15 4, s16 6, s18 9, s19 12, s20 7, s21 20, s22 8, s24 7, s25 13, s26 43, s27 31, s28 59, s29 13, s30 24, s31 6.

표제어를 정한 방식:
- 원고에 한글 표기가 있으면 한글 표제어 + 약어 칸(평가 보증 등급/EAL, 보호 프로파일/PP, 정보보호 최고책임자/CISO, 적용성 보고서/SoA).
- 원고가 사실상 약어로만 쓰면 약어 표제어, 한글은 이칭(HSM, PRF, PCB, UAC, MFT, KPI·KRI, SLE·ARO·ALE, BCM·BCP·DRP·BIA·RTO·RPO·MTD·WRT·SDO, MTBF·MTTR, TSF, CSAP, TCSEC·ITSEC, ISMS-P 등). 한 묶음은 같은 방식으로 맞췄다.
- 약어·한글이 기존 행과 겹치면 한정 괄호를 붙였다: RR(스케줄링), BSS(메모리), BSS(무선랜), MIC(무선랜), PAC(EAP-FAST), CBC(망분리), 격리(사고 대응), 인증(제도), 인정(인증 제도), 인증기관(인증 제도), 전자서명(전자서명법), 위험 평가(좁은 뜻).

약어 충돌(둘 다 남김) 13종: MAC, OTP, DLP, AS, PAP, ESP(기존 6종) + CBC(Cipher Block Chaining / Client Based Computing), NFS(Number Field Sieve / Network File System), PAC, UAF, MIC, BSS, RR(Round Robin / Resource Record). 등재하지 않은 동형 약어: s16 요약의 TLS(Thread-Local Storage, 1회), s19의 BCP 38(Best Current Practice), s27의 AV(자산 가치)와 s20의 AV(안티바이러스), s21의 EF(DSCP)와 s27의 EF(노출 계수), s14의 CI(icacls 상속 플래그)와 s31의 CI(연계정보).

원고의 병기에 맞춰 원어를 정한 것(치환을 줄이려고): ISPN = Involutional SPN, ITIL = IT Infrastructure Library, MAC 시각 = MAC Time, 시나리오법 = Scenario Analysis, 질문서법 = Questionnaire, 퍼지 행렬법 = Fuzzy Matrix. 과거자료 분석법·수학공식 접근법·확률 분포법·점수법·순위결정법은 국내 수험서 분류의 대역어라는 비고를 원어풀이에 넣었다.

넣지 않은 후보와 이유:
- 이미 있음: TOE, SEED, ECC, DSA, 순서 번호, 키 스트레칭, 암묵적 거부, 권한 분리, 재전송 공격, TFTP, FTP, IDS, 오탐·미탐, 권한 누적, 접근 삼중항, OAEP, DRBG, FDE, 웹셸, 망분리, 책임추적성, 테일게이팅.
- 일반어: 프라이버시, 정보보호 관리, 표준·지침·절차·훈련·교육, 접근, 처리, 식별자, 추가 정보, 경보, 복구, 교훈, 재해 선언, 복구 사이트, 다중 사이트, 로그 서버, 오프라인 백업, 상관분석, 정규화, 임계값, 인라인.
- 원어 그대로인 고유명·명령·메시지 이름: Rijndael, FIDO2, Telnet, STARTTLS, SMTPS·POP3S·IMAPS, DNSKEY·DS·NSEC3, ChangeCipherSpec, FALLBACK_SCSV, ICMPv6, Echo Request, MASQUERADE, 802.1X, krbtgt, kinit, Winlogon, TCP Wrapper, StackShield, mkstemp, YARA, PowerShell, sendmail·Postfix·procmail, Tripwire·Nessus·Nmap, ANSI X9.17, EMVCo, PInitReq 등 SET 메시지, PIMD·OIMD·POMD.
- 원어가 한국어인 법령 용어: 법률 이름 7건(개인정보 보호법, 정보통신망법 등), 고유식별정보, 결합전문기관, 결합키관리기관, 형벌·과태료·과징금. 영문 병기를 하지 않는 것이 맞다.
- 원어가 불안정하거나 원고에 1~3회뿐인 묶음: 포렌식 원칙의 정당성·재현성·신속성(국내 대역어, 원고가 이미 그렇게 밝힘), 전자투표 요구사항(건전성·공정성·영수증 없음·이중 투표 방지), 공모 허용 코드, 비대칭 핑거프린팅, 변경 불가 저장소, 사고 후 활동, TP·TN, 제1자 쿠키, P2P 봇넷, 자동 실행, 매체 제어, 봉투 주소, PoD, ping sweep.
- 원고에 없음: 일반화 Feistel "구조"(표제어를 원고 표기 "일반화 Feistel"로), 인그레스·이그레스 필터링(원고 표기 "Ingress 필터링" "Egress 필터링"으로), 준정량 분석(원고 표기 "준정량"으로), 라운드 로빈·메시지 무결성 코드(약어 표제어의 이칭으로).

## 4. 원고에서 바꿀 표기 (다음 단계 일괄 정리용)

횟수는 장별 요약·개념·문제 3개 파일 합계다.

### A. 띄어쓰기·철자 통일 (기계적 치환)
| 바꿀 문자열 → 새 문자열 | 장별 횟수 | 주의 |
|---|---|---|
| 인증 기관 → 인증기관 | s02(5) s05(1) s06(2) | |
| 등록 기관 → 등록기관 | s06(3) | |
| 검증 기관 → 검증기관 | s02(3) s06(2) s29(1) | |
| 인정 기관 → 인정기관 | s29(1) | |
| 접근 통제 → 접근통제 | s05(1) s07(2) s08(1) s09(1) s12(1) s14(1) s15(9) s18(1) s19(1) s26(1) s29(3) s30(11) | glossary-review 5절 A의 잔여 |
| 접근 제어 → 접근통제 | s18(1) | "매체 접근 제어"(MAC 주소)면 그대로 |
| 해시 함수 → 해시함수 | s09(9) s12(2) s13(1) s29(1) s31(1) | |
| 망 분리 → 망분리 | s20(1) s26(4) s31(1) | |
| 세션 키 → 세션키 | s11(1) s19(1) | |
| 침해 사고 → 침해사고 | s01(1) s08(1) s09(1) s11(2) s13(4) s15(1) s16(1) s20(4) s22(1) s23(1) | 법령 표기 |
| 위험평가 → 위험 평가 | s29(24) s31(1) | SVG 라벨 폭 확인 |
| 정보보호최고책임자 → 정보보호 최고책임자 | s31(2) | 정보통신망법 표기 |
| 가명 처리 → 가명처리 | s30(2) | 개인정보 보호법 표기 |
| 재해복구 → 재해 복구 | s28(1) s29(7) | |
| 상호 인정 → 상호인정 | s02(3) | CCRA 문맥. s29(24)가 이 표기 |
| 상호인증 → 상호 인증 | s21(1) | |
| 모의해킹 → 모의 해킹 | s14(1) s24(1) s31(1) | |
| 보안 목표 명세서 → 보안목표명세서 | s02(5) | CC 공식 표기, s29(8)와 맞춤 |
| 암호 모듈 → 암호모듈 | s02(10) | KCMVP 표기, 전권 72회가 붙여 씀 |
| 접속 기록 → 접속기록 | s30(1) | s01·s08·s15·s17·s20의 7회는 일반어라 그대로 |
| nonce → 논스 | s01(3) s03(5) s04(1) s05(8) s06(4) s07(16) s09(5) s11(14) | 코드·프로토콜 필드명은 그대로 |

### B. 주표기 변경
| 바꿀 문자열 → 새 문자열 | 장별 횟수 | 주의 |
|---|---|---|
| 접근 삼중 → 접근 삼중항 | s10(6) | "접근 삼중항" 7회는 이미 맞다 |
| 시스템 콜 → 시스템 호출 | s16(14) s17(1) | 이칭으로 허용하므로 선택 사항. 바꾸지 않으면 장 첫 등장에 "시스템 콜(System Call, 시스템 호출)" |
| 취약성 → 취약점 | s10(1) s26(2) s27(2) s28(1) | s29(13)는 CC·ISMS 용어라 그대로 |

### C. 병기(원어) 수정
| 바꿀 문자열 → 새 문자열 | 장별 횟수 |
|---|---|
| 대칭키(비밀키, Secret Key) → 대칭키(Symmetric Key, 비밀키) | s07(2) s22(1) |
| 대칭키[비밀키, Secret Key] → 대칭키[Symmetric Key, 비밀키] | s22(1) |
| 대칭키(Secret Key → 대칭키(Symmetric Key | s06(1) |
| TEMPEST[Emanation Security] → TEMPEST[누설 전자파 대책의 코드명] | s11(1) |
| 접속기록(Access Log) → 접속기록(Access Record) | s30(2) |
| 비선점(No Preemption): FCFS → 비선점(Non-preemptive): FCFS | s12(1, 요약본 스케줄링 행) |
| 위험 평가(Risk Evaluation) → 좁은 뜻의 위험 평가(Risk Evaluation) | s27(2, 요약본·개념편 정의 문장. "위험 평가(좁은 뜻)(Risk Evaluation)" 표 머리는 "위험 평가(좁은 뜻, Risk Evaluation)"로 괄호를 합친다) |
| 가명정보(Pseudonymous Information → 가명정보(Pseudonymized Information | s30(4). s29(1)는 이미 맞다. 확인 필요 (1) |
| 소산(Off-site → 소산(Off-site Storage | s28(1) |
| 침투 테스트(Penetration Test) → 침투 테스트(Penetration Testing) | s11(1) |

### D. 병기 추가가 필요한 곳 (치환 아님)
- s21 MIC 첫 등장: MIC(Message Integrity Code). 56회 중 병기 0.
- s21 "PAC(보호용 자격 증명)" → "PAC(Protected Access Credential, 보호용 자격 증명)".
- s12 RR·PCB·SRT, s16 SFP·GOT·RELRO·PIE·LKM·DKOM, s21 PMF·PTK·GTK·KCK·GRE·MPPE·WPS·WIPS·KRACK·PEAP, s22 TSIG·KSK·ZSK·RRSIG·NSEC·AXFR, s25 TSP·PAN·LUK·MST·TEE·DPoS·PBFT 등 이번에 표제어가 된 약어는 장 첫 등장 병기를 다시 돌려야 한다.
- 허용 목록(Allowlist): s01 s08 s10 s12 s15 s22 s24의 첫 등장. s13·s23은 이미 병기.
- s06 개념편: 상호 인증(Cross-certification)과 상호 인증(Mutual Authentication)을 구별하는 한 문장.
- s25 블록체인 절: "이중 사용(Double Spending, 이중 지불)".

## 5. 첫등장장을 손으로 지정한 행
일반어형이거나 약어가 다른 뜻으로 먼저 나오는 행은 문자열 일치 결과를 쓰지 않고 실제 도입 장을 적었다: 시드 s05, 기아 s12, 정찰 s13, 에뮬레이션 s13, 프록시 s18, 기준선·부적합·자원 관리·성과 측정 s26, 노출 계수 s27, 미러링·근절·소산·패리티·미러 사이트·BCP·보안 관제 센터·격리(사고 대응) s28, 집적정보통신시설 s29, 마스킹·연결 공격·연계정보 s30, NFS s15, CBC(망분리) s20, BSS(무선랜)·MIC(무선랜)·PAC(EAP-FAST)·ESS·GRE s21, DOI·CAS·TSP·PAN·MST s25, 인증기관(인증 제도) s26, 위험 평가(좁은 뜻) s27, 인증(제도)·인정(인증 제도) s29, 전자서명(전자서명법) s31, 인정기관 s06, 선점형·비선점형·RR(스케줄링)·BSS(메모리) s12, SPAN s19, UAF s09.

## 의견 (확신 없는 것)
- 모의 해킹 / 침투 테스트: 법령·KISA 표기에 맞춰 표제어를 "모의 해킹", 이칭을 "침투 테스트"로 뒀다. s11은 "침투 테스트"를 25회 쓴다. 이칭으로 허용했으므로 치환은 요구하지 않는다. 한쪽으로 통일하려면 s11을 바꾸는 편이 수정량은 많지만 시험 표기와 맞는다.
- 격리(사고 대응) = Containment: 원고 s28이 "격리"로 쓴다. 망 격리·프로세스 격리(Isolation)와 한글이 같아 "봉쇄"가 더 안전한 번역이지만 원고 표기를 따랐다.
- 위험 평가(좁은 뜻)의 이칭 "위험 판정"은 KS 번역어를 대조하지 못하고 적었다.
- 접속기록의 원어를 Access Log로 두어도 틀린 것은 아니다. 다만 접근 로그와 원어가 같아지면 도구가 두 표제어를 구별하지 못한다.
