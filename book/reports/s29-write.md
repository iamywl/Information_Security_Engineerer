상태: 완료

# s29 certification 신규 집필(P3) 보고서

담당 파일:
1. book/vol2-concepts/s29-certification-concept.html — 완료
2. book/vol2-concepts/s29-certification-problems.html — 완료
3. book/vol1-summary/s29-certification.html — 완료

## 완료 지점
- 개념편 완료(13절, 그림 35개, .deep 8, .motive 9, .trap 12, 약 155KB). 태그·SVG XML·id 중복·marker 참조 검사 통과, 그림 전부 렌더 확인.
- 문제편 완료: 36문제(필기 28: 정답 ①7 ②7 ③7 ④7, 난이도 하6·중20·상10, 빈출 9 / 실기 8: 단답3·서술4·실무1), 그림 29-P1~P3. 검사 통과.
- 요약본 완료: 그림 7개, 카드 4묶음, 함정 TOP 10, 약 22KB. 검사 통과, 그림 렌더 확인.

## 개념편 절 구성
1 인증·평가 제도의 지도 / 2 ISMS-P의 등장과 추진 체계 / 3 ISMS-P 인증기준 / 4 의무 대상·절차·사후관리 / 5 ISO/IEC 27001 / 6 TCSEC·ITSEC / 7 CC 구성·PP·ST·TOE / 8 SFR·SAR·EAL / 9 CC 평가·인증 절차와 CCRA / 10 보안적합성 검증 / 11 KCMVP·CMVP / 12 CSAP·기타 / 13 한눈에 정리

## 확인 필요 (Fable 원문 검수용, 개념편에 쓴 수치·사실)
ISMS-P
1. 인증기준 항목 수: 1영역 16(분야 6·4·3·3), 2영역 64(12분야: 3·6·4·7·6·7·2·6·7·9·5·2), 3영역 제정 당시 22(7·5·4·3·3) → 2023년 개정 고시 21, 합계 102 → 101. 특히 "2023년 개정으로 21개"와 삭제·통합된 항목(본문은 항목명 미기재, 제정 당시 표에 '휴면 이용자 관리' 포함)을 확인.
2. 2영역 각 분야의 항목 이름(개념편 표)이 2023 개정 고시 기준과 같은지(개정으로 명칭이 바뀐 항목이 있을 수 있음).
3. 1.2.3 위험평가 "연 1회 이상", 1.4.2 관리체계 점검 "연 1회 이상".
4. 정책기관 = 과기정통부·개인정보보호위원회, 인증기관 = KISA·금융보안원, 심사원 등급 4단계(심사원보·심사원·선임심사원·책임심사원).
5. 통합 시점 2018년 11월. 근거 법: 정보통신망법 제47조, 개인정보 보호법 제32조의2. 고시명 「정보보호 및 개인정보보호 관리체계 인증 등에 관한 고시」.
6. 의무 대상(정보통신망법 시행령): ISP(서울특별시 및 모든 광역시), IDC(소규모 IDC 예외 규정 유무 확인), 연간 매출액·세입 1,500억 원 이상인 상급종합병원·재학생 1만 명 이상 대학(직전 연도 12월 31일 기준), 정보통신서비스 부문 전년도 매출 100억 원 이상 또는 전년도 말 기준 직전 3개월 일평균 이용자 100만 명 이상.
7. 미인증 과태료 3천만 원 이하.
8. 신청 전 최소 2개월 운영, 보완조치 40일 + 재조치 60일(최대 100일), 유효기간 3년, 사후심사 매년, 범위 중요 변경 시 최초심사.
9. 인증 취소 사유(거짓·부정, 기준 미달, 사후관리 거부·방해).
ISO/IEC 27001
10. 2013년판 Annex A 14영역(A.5~A.18) 114개, 2022년판 4주제 93개(37·8·14·34). 통제 번호 8.24 암호 사용, 7.2 물리적 출입. 27006(인증기관 요구사항), 27701, 27017·27018 역할 기술.
TCSEC·ITSEC·CC
11. TCSEC 등급별 요구(B2 저장 채널, B3 타이밍 채널 포함 은닉 채널 분석), D 등급 정의.
12. ITSEC E0~E6, 4개국(영·프·독·네), F-C1~F-B3·F-IN·F-AV. CC–TCSEC–ITSEC 대략 대응표(EAL2≈C1≈E1 … EAL7≈A1≈E6)는 "대략적 대응"으로 표기함.
13. CC 3.1 구성(1·2·3부), CC:2022 5부 구성, CEM = ISO/IEC 18045.
14. SFR 11 클래스, SAR 클래스(APE·ASE·ADV·AGD·ALC·ATE·AVA·ACO), EAL 영문 명칭, EAL6에서 정형 보안 정책 모델(ADV_SPM), AVA_VAN.1~5와 공격 잠재력 대응, FIA_UAU.2의 계층(FIA_UAU.1)·의존(FIA_UID.1), FIA_AFL.1 문장 뜻.
15. CCRA: 우리나라 인증서 발행국, 현행 협정 상호인정 범위(공동 PP 기반 + 낮은 EAL, 본문은 구체 등급 미기재).
16. 국내 CC 인증기관 "IT보안인증사무국", 국내용·국제용 구분.
보안적합성·암호모듈·CSAP
17. 보안적합성 검증 근거(전자정부법, 국가 정보보안 기본지침), 사전 요건(CC 인증 또는 보안기능 확인서, 검증필 암호모듈), 목록 등재 제품의 검증 생략·간소화.
18. KCMVP 검증 주체 국가정보원, 요구사항 KS X ISO/IEC 19790, 검증대상 알고리즘 목록(ARIA·SEED·LEA·HIGHT, SHA-2·LSH, HMAC, Hash/HMAC/CTR_DRBG, RSAES-OAEP·RSA-PSS·KCDSA·EC-KCDSA·ECDSA, DH·ECDH). 유효기간은 본문에 쓰지 않음.
19. CMVP: NIST + 캐나다 사이버보안센터, FIPS 140-3(ISO/IEC 19790 참조), 보안 수준별 요구(2 변조 흔적·역할 기반 인증, 3 변조 대응·신원 기반 인증·경로 분리, 4 완전 보호막·환경 이상 보호/시험).
20. CSAP: 근거법(클라우드컴퓨팅법), 과기정통부·KISA, IaaS·SaaS(표준·간편)·DaaS, 상·중·하 등급의 대상 정의.
21. PCI DSS 12개 요구사항, SOC 2 기준 5가지, 정보보호 공시 의무 대상 존재.

## GLOSSARY 추가 후보
(한글 / 원어 / 약어 / 이칭 / 비고)
- 정보보호 및 개인정보보호 관리체계 / Personal Information & Information Security Management System / ISMS-P
- 개인정보보호 관리체계 / Personal Information Management System / PIMS
- 정보보호 최고책임자 / Chief Information Security Officer / CISO
- 개인정보 보호책임자 / Chief Privacy Officer / CPO
- 인증(제도) / Certification — 사용자 인증(Authentication)과 구분
- 인정 / Accreditation
- 인증기관(제도) / Certification Body — 현재 GLOSSARY의 "인증기관 = Certification Authority(CA)"와 충돌. PKI용과 구분 표기 필요
- 적용성 보고서 / Statement of Applicability / SoA / 적용성 선언서
- 보호 프로파일 / Protection Profile / PP
- 보안목표명세서 / Security Target / ST / 보안 목표 명세서
- 보안 기능 요구사항 / Security Functional Requirement / SFR
- 보증 요구사항 / Security Assurance Requirement / SAR / 보안 보증 요구사항
- 평가 보증 등급 / Evaluation Assurance Level / EAL
- TOE 보안 기능 / TOE Security Functionality / TSF
- 공통평가방법론 / Common Evaluation Methodology / CEM
- 공통평가기준 상호인정협정 / Common Criteria Recognition Arrangement / CCRA
- 신뢰 컴퓨터 시스템 평가 기준 / Trusted Computer System Evaluation Criteria / TCSEC / 오렌지북
- 정보기술 보안 평가 기준 / Information Technology Security Evaluation Criteria / ITSEC
- 평가 기술 보고서 / Evaluation Technical Report / ETR
- 조직 보안 정책 / Organizational Security Policy / OSP
- 보증 유지 / Assurance Continuity
- 클라우드 서비스 보안인증 / Cloud Security Assurance Program / CSAP
- 암호모듈 / Cryptographic Module
- 결정론적 난수 발생기 / Deterministic Random Bit Generator / DRBG (GLOSSARY에 있는지 재확인)
- 하드웨어 보안 모듈 / Hardware Security Module / HSM (GLOSSARY에 있는지 재확인)
- 개인정보 영향평가 / Privacy Impact Assessment / PIA (s30과 표기 맞출 것)
- PCI DSS / Payment Card Industry Data Security Standard
- 위험 수용 수준(DoA)은 GLOSSARY 원어가 "Degree of Assurance"로 되어 있어 그대로 따름(ISMS-P 실무 용어). 원어 자체의 적절성은 검수 대상.

## style.css
- 부족한 점 없음. SVG 안 t-m(공백 보존)은 rsvg에서 공백이 접혀 열 정렬 표에는 쓰지 않고 text 요소를 열별로 배치함.

## 마무리

상태: 완료
담당 파일: book/vol2-concepts/s29-certification-concept.html, book/vol2-concepts/s29-certification-problems.html, book/vol1-summary/s29-certification.html
한 일: 신규 집필. 개념편 13절·그림 35개·.deep 8·.motive 9·.trap 12(약 155KB). 문제편 36문제(필기 28: 정답 ①②③④ 각 7, 난이도 하6·중20·상10, 빈출 9 / 실기 8: 단답3·서술4·실무1), 그림 29-P1~P3(약 77KB). 요약본 그림 7개·카드·함정 TOP 10(약 22KB). 장 단위 원어 병기 적용(문제편은 해설에).
검사 결과: 세 파일 모두 html.parser 태그 짝, SVG XML 파싱, id 중복, marker 참조, style/fill/stroke 속성 없음 통과. 그림 45개 전부 rsvg-convert로 렌더해 겹침·넘침 수정. 문제 전부 재풀이해 정답 유일성 확인.
확인 필요: 위 "확인 필요" 1~21(ISMS-P 항목 수와 2023 개정, 의무 대상 기준, 보완 40/60일, 과태료, 27001 통제 수, EAL·SAR 세부, CCRA 범위, 국내 CC 인증기관 명칭, 보안적합성 사전 요건·목록 등재, KCMVP 알고리즘, CSAP 등급). 문제편 11번 ④(범위 중요 변경 시 최초심사)·32번 항목 번호(2.2.5, 1.2.3, 2.9.3, 2.5.1, 2.5.6)도 같은 고시로 확인.
다음 사람에게: ISMS-P 3 영역 항목 수는 본문·문제·요약 모두 "제정 22(합계 102) → 2023년 개정 21(합계 101)"로 병기했다. Fable 검수에서 개정 값이 다르면 세 파일의 해당 숫자를 함께 고쳐야 한다(개념편 그림 29-5·표·trap·한눈에 정리, 문제편 lead·04·29, 요약본 그림 2·카드). GLOSSARY의 "인증기관 = Certification Authority"는 이 장의 Certification Body와 충돌하므로 구분 항목이 필요하다. index.html은 건드리지 않았다.
