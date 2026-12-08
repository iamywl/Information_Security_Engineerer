# s24·s25 출제 범위 보강 (P2)

상태: 완료
담당 파일: book/pilgi/vol2-concepts/s24-secure-coding-db-{concept,problems}.html, book/pilgi/vol1-summary/s24-secure-coding-db.html, book/pilgi/vol2-concepts/s25-ecommerce-app-tech-{concept,problems}.html, book/pilgi/vol1-summary/s25-ecommerce-app-tech.html
한 일:
- s24 개념편: 17절 "자바 보안: 실행 환경이 막아 주는 것과 못 막는 것" 신설(정의→motive→그림→표→trap). 세 관문(클래스 로더·바이트코드 검증기·보안 관리자), C 대비 언어 안전성 표(정수형 오버플로우는 못 막음 명시), 부모 우선 위임 worked example, 검증 항목 표, 샌드박스 변천(JDK 1.0→1.1→Java 2), 정책 파일 예와 줄별 해설, 보안 관리자 폐기 경과, 자바 역직렬화(가젯 체인, 형 변환은 늦음, ObjectInputFilter 허용 목록, AC ED 00 05 / rO0AB). 그림 2개(24-45, 24-46), .deep 2개(검증이 정적으로 끝나는 이유, 스택 검사와 혼동된 대리인), trap 1, tip 1. 한눈에 정리는 18절(id s18)로 이동, 자바 보안 key 상자 추가, 8절 역직렬화 끝에 17절 링크, 리드 문장 보강. 11~16절 id는 그대로 둠(실기 k14가 #s11~#s16에 링크).
- s24 문제편: 필기 29~31 추가(자바 보안 구성요소, 샌드박스·스택 검사 ㄱㄴㄷㄹ, 자바 역직렬화 코드 읽기). 실기 29~36 → 32~39 재번호, 리드·h2·빠른 정답표 재작성. 정답 분포 ①8 ②7 ③8 ④8.
- s24 요약본: 암기 카드 "자바 보안" 1장.
- s25 개념편: 12절 "AI 보안" 신설. AI를 이용한 보안 대 AI 자체의 보안 정의, motive, 생명주기 공격 지점 그림, 적대적 예제(회피 공격, 화이트·블랙박스, 전이성, 적대적 훈련), 데이터 오염(가용성·표적·백도어, 공급망), 모델 추출·탈취·멤버십 추론·모델 역전과 대응 표, 프롬프트 주입(직접·간접, 실제 프롬프트 예와 줄별 해설, SQL 삽입과의 차이, 대응 5가지, 탈옥 구분), AI 활용 보안 표, 공격자의 AI(딥페이크·피싱), 랜섬웨어·APT 연결 tip. 그림 2개(25-40 생명주기 공격 지점, 25-41 선형 모델 적대적 예제 계산), .deep 1개(차분 프라이버시 정의 — 기존 7개라 8개 상한에 맞춤), trap 1. 한눈에 정리는 13절(id s13)로 이동, key 2줄 추가.
- s25 문제편: 필기 29~31 추가(공격 이름 연결, 간접 프롬프트 주입 사례, 적대적 예제 ε 계산). 실기 32~39 재번호. 정답 분포 ①8 ②8 ③7 ④8.
- s25 요약본: 암기 카드 "AI 보안" 1장.
- 랜섬웨어·APT: SECTION 13 6절(랜섬웨어·파일리스·APT, 사이버 킬 체인)에 이미 충분히 있어 s25에는 연결 tip만 두었다(s13은 담당 외).
검사 결과: 6개 파일 태그 짝 오류 0, SVG 파싱 오류 0(s24 46개·s25 41개 등), id 중복 0. 새 그림 4개 rsvg-convert 렌더 확인(25-41은 점수 칸 넘침을 고쳐 다시 렌더). check_terms 누락은 작업 전 기준선(s24 5·4·0, s25 3·2·0)과 같고 새로 생긴 누락 0. --parens 잇댐·겹침 0(수식 열은 기준선과 같음), --splits 0. 새 문제 6개 다시 풀어 정답 유일성 검산(q31 s25: ε=0.05에서 s=0, 0.06에서 s=−0.06 확인).
확인 필요:
- 보안 관리자 "JDK 24부터 켤 수 없음" — s24 개념 17절 끝 문단, key 상자, 요약 카드. Java 17 제거 예정 지정은 확실, JDK 24 영구 비활성화도 확신하나 검수자 확인 권장.
- 기존 누락(작업 전부터 있던 것): s24 개념 프레임·IP 주소·암호학·자원 관리·변조 방지, s24 문제 프록시·암호학·IP 주소·스위치, s25 개념 암호 기술·보안 통제·취약점, s25 문제 완전성·부적합. 대부분 일반어 오탐으로 보여 손대지 않음.
GLOSSARY 추가 후보(한글 / 원어 / 약어 / 이칭):
- 자바 가상 머신 / Java Virtual Machine / JVM
- 자바 보안 모델 / Java Security Model
- 바이트코드 / Bytecode
- 바이트코드 검증기 / Bytecode Verifier
- 클래스 로더 / Class Loader
- 부모 우선 위임 / Parent Delegation / / 부모 위임 모델
- 부트스트랩 로더 / Bootstrap Class Loader
- 애플리케이션 로더 / Application Class Loader / / 시스템 로더
- 보안 관리자 / Security Manager
- 보호 도메인 / Protection Domain
- 스택 검사 / Stack Inspection
- 권한(자바) / Permission
- 애플릿 / Applet
- JNI / Java Native Interface / JNI
- 가비지 컬렉션 / Garbage Collection
- 이름공간 / Namespace
- 직렬화 / Serialization
- 가젯 체인 / Gadget Chain
- 인공지능 / Artificial Intelligence / AI
- 기계 학습 / Machine Learning / ML / 머신러닝
- 대규모 언어 모델 / Large Language Model / LLM / 거대 언어 모델
- 적대적 예제 / Adversarial Example / / 적대적 샘플
- 섭동 / Perturbation (통계 DB 맥락의 "교란"과 원어가 같음 — 별도 행 권장)
- 회피 공격 / Evasion Attack
- 전이성 / Transferability
- 적대적 훈련 / Adversarial Training / / 적대적 학습
- 데이터 오염 / Data Poisoning / / 데이터 중독, 데이터 포이즈닝
- 모델 추출 / Model Extraction / / 모델 도용, 모델 탈취(Model Stealing)
- 멤버십 추론 / Membership Inference / / 소속 추론
- 모델 역전 / Model Inversion / / 모델 반전, 모델 인버전
- 과적합 / Overfitting
- 차분 프라이버시 / Differential Privacy / / 차등 프라이버시 (check_terms가 이미 s30 항목으로 인식 — 있으면 무시)
- 프롬프트 주입 / Prompt Injection / / 프롬프트 인젝션
- 간접 프롬프트 주입 / Indirect Prompt Injection
- 시스템 프롬프트 / System Prompt / / 시스템 지시
- 탈옥 / Jailbreak
- 환각 / Hallucination
- 딥페이크 / Deepfake
- 매개변수화 질의 / Parameterized Query (이미 있으면 무시)
다음 사람에게: 검수 때 볼 곳은 s24 17절(그림 24-45·24-46, 검증 항목 표, 정책 파일 문법, ObjectInputFilter 패턴 문자열)과 s25 12절(그림 25-40·25-41, 공격 분류 표). 문제편은 필기 31·실기 8로 늘었으므로 "필기 ①~④ 각 7" 기준은 각 장 ①~④ 7~8로 바뀜(PROGRESS 표 반영 필요). style.css 추가 없음.
