# s27 risk-management 신규 집필(P3) 보고서

상태: 완료
담당 파일: book/vol2-concepts/s27-risk-management-concept.html, book/vol2-concepts/s27-risk-management-problems.html, book/vol1-summary/s27-risk-management.html
한 일: 3개 파일 신규 작성.
- 개념편(150KB): 14절. 그림 27-1~27-33(33개), .motive 8, .deep 6(위험 정의와 곱셈 모형, 통제 격차, 서열척도 곱셈의 한계, ALE = 기댓값, 델파이 익명성과 수렴의 한계, 처리 전략 명칭 변화), .trap 13, .tip 3. 장 단위 원어 병기 약 60건(GLOSSARY에 없는 용어 포함).
- 문제편(85KB): 36문제. 필기 28(정답 ①②③④ 각 7), 실기 8(단답 3·서술 2·실무 3). 난이도 하 9·중 17·상 10, 빈출 10. 도해·표를 보고 푸는 문제 4(q03 그림 27-P1, q22 그림 27-P2, q10·q23 표). 모든 선지 해설 4개, 관련 개념에 원리와 원어 병기.
- 요약본(21KB): 그림 6개(지도 포함), 비교표 2, 암기 카드 6, 함정 TOP 10.
- 계산 검산: 개념편 ALE 예(2억×0.6×0.5=6,000만, 대책 후 400만, 가치 4,100만, ROSI≈2.73), 다중 위협 표(1,000만+2,500만+2,000만=5,500만), 세 점 추정((0.1+1.6+1.3)/6=0.5), 쌍대 비교 합계, 위험도 표(27·18·9·6·4, DoA 8). 문제 q17(5,000만), q18(0.2, 12), q19(60%), q20(4,000만), q22, q23(12·18·18·9·9), q29(2억·0.4·8,000만), q32(6,000만 / X 1,200만·2,300만 / Y 1,500만·3,500만 / 병행 300만·2,200만), q35(8·6·8·7·5, R3→R1→R4). 전 문제 재풀이로 정답 유일성 확인.
검사 결과: 3개 파일 모두 html.parser 태그 짝 오류 0, SVG XML 파싱 오류 0, id 중복 0, style/fill/stroke 속성 0, 그림 번호 연속. rsvg-convert로 41개 그림 전부 렌더 확인(겹침 5곳 수정 완료). 원어 병기 첫 등장 검사(자체 스크립트) 통과(남은 경고는 제목·일반어 오탐).
확인 필요:
1. ISMS-P 인증 기준의 "위험 평가 연 1회 이상" 요구(개념편 2·13절 trap, 문제 q28, 요약 카드). 확신은 높으나 조문 원문 대조 권장.
2. 위험 처리 옵션의 국제 표준 명칭(수정·보유·회피·공유)을 "2010년대 판"으로 한정해 썼다. 2022년 판의 명칭 변경 여부는 확인하지 않았다(개념편 12절 deep, 문제 q26 ④).
3. 국내 수험서 기법명의 영문(Historical Data Analysis, Mathematical Formula Approach, Probability Distribution Method, Scoring Method, Ranking Method)은 표준 원어가 없어 직역했다. GLOSSARY 확정 시 판단 필요.
4. 점수법의 정량/정성 분류가 교재마다 갈린다고 적고 국내 수험서는 정량 쪽이 많다고 썼다(개념편 9절 trap). 사용자가 준 기출 자료로 확인 권장.
5. DoA = Degree of Assurance는 GLOSSARY(s01)를 따랐다. 국제 문헌의 일반 용어(risk acceptance criteria, risk appetite)는 아니고 국내 수험서 관행이다.
다음 사람에게: 기존 장 관례대로 이전/다음 장 링크는 넣지 않았다(s25 등에 없음). 개념편 2절에서 "위험 평가"의 넓은 뜻(Risk Assessment)·좁은 뜻(Risk Evaluation)을 구분했으니 s26(관리체계)·s29(인증)와 용어를 맞출 것. 위험 처리·DoA·잔여 위험 승인 서술은 s26 집필자와 교차 확인 권장. style.css 부족한 점 없음.

## 완료 지점
- 개념편·문제편·요약본 모두 완료, 검사 완료.

## 남은 일
- 없음(메인 세션: PROGRESS 반영, GLOSSARY 확정 반영 후 표기 재확인).

## GLOSSARY 추가 후보
(한글 / 원어 / 약어 / 이칭 / 원어풀이)
- 위험 관리 / Risk Management
- 위험 식별 / Risk Identification
- 위험 분석 / Risk Analysis
- 위험 평가 / Risk Assessment / / 넓은 뜻(식별+분석+평가). 좁은 뜻은 Risk Evaluation — 같은 한글에 원어 둘. GLOSSARY에서 "위험 평가(좁은 뜻)" 별도 행 또는 이칭 처리 결정 필요
- 위험 처리 / Risk Treatment
- 위험 감소 / Risk Reduction / / 위험 완화(Mitigation), 위험 수정(Modification)
- 위험 회피 / Risk Avoidance
- 위험 전가 / Risk Transfer / / 위험 공유(Sharing)
- 위험 수용 / Risk Acceptance / / 위험 보유(Retention)
- 내재 위험 / Inherent Risk / / 총 위험(Total Risk)
- 위험 소유자 / Risk Owner
- 자산 소유자 / Asset Owner
- 자산 관리자 / Custodian
- 기준선 접근법 / Baseline Approach / / 베이스라인 접근법
- 비정형 접근법 / Informal Approach / / 전문가 판단법
- 상세 위험 분석 / Detailed Risk Analysis
- 복합 접근법 / Combined Approach / / 혼합 접근법
- 정량적 위험 분석 / Quantitative Risk Analysis
- 정성적 위험 분석 / Qualitative Risk Analysis
- 준정량 분석 / Semi-quantitative Analysis
- 자산 가치 / Asset Value / AV
- 노출 계수 / Exposure Factor / EF / 노출 요소
- 단일 손실 예상액 / Single Loss Expectancy / SLE / 단일 예상 손실
- 연간 발생률 / Annualized Rate of Occurrence / ARO / 연간 발생 빈도
- 연간 손실 예상액 / Annualized Loss Expectancy / ALE / 연간 예상 손실
- 보안 투자 수익률 / Return on Security Investment / ROSI
- 과거자료 분석법 / Historical Data Analysis (원어 비표준)
- 수학공식 접근법 / Mathematical Formula Approach (원어 비표준)
- 확률 분포법 / Probability Distribution Method (원어 비표준)
- 점수법 / Scoring Method (원어 비표준)
- 델파이법 / Delphi Method / / / 고대 그리스 델포이 신탁에서 딴 이름
- 시나리오법 / Scenario Method
- 순위결정법 / Ranking Method (원어 비표준)
- 퍼지 행렬법 / Fuzzy Matrix
- 질문서법 / Questionnaire
- 위험 매트릭스 / Risk Matrix
- 위험 등록부 / Risk Register / / 위험 관리 대장
- 통제 격차 / Control Gap
- 모의 해킹 / Penetration Testing / / 침투 테스트
- 변경 관리 / Change Management
- (기존 행 수정 제안) 취약점 / Vulnerability — 이칭에 "취약성" 추가(OUTLINE이 "취약성" 표기)
