상태: 완료

# SECTION 09 학생 독자 검토 반영 (입력: reports/s09-student.md)

완료 지점: 지적 1~18 전부 처리, 검사 완료.

담당 파일: `pilgi/vol2-concepts/s09-authentication-concept.html`, `pilgi/vol2-concepts/s09-authentication-problems.html`, `pilgi/vol1-summary/s09-authentication.html`

## 지적별 반영 결과

| 번호 | 반영 | 내용 |
|---|---|---|
| 1 | 반영 | 색 규칙 통일: **빨강 = FAR, 노랑 = FRR**. 그림 9-28: 두 분포 곡선을 모두 검은 선으로 바꿈(본인 분포의 빨간 선과 빨간 글씨 제거). FRR·FAR 지시 라벨은 축 아래 각 칸 바로 밑으로 옮겨 타인 곡선을 가로지르지 않게 함("노란 칸 FRR…", "빨간 칸 FAR…"). 유사도 방향 표시는 위로 옮김. 캡션에 색 규칙 명시. 그림 9-29: FAR 곡선을 빨강, FRR을 검정으로 바꾸고 라벨 옆에 빨간·노란 견본 칸 추가, CER 점은 중립색으로. 캡션에 "빨간 곡선 = 앞 그림 빨간 칸 넓이" 연결. 요약본 그림 4도 같은 규칙(FAR 빨강)으로 바꿈. 문제편 그림 9-P2는 색이 정답 힌트가 되거나 규칙과 어긋나지 않게 두 곡선을 모두 검정으로(정답 ① 그대로). 네 그림 모두 렌더해 겹침 없음 확인 |
| 2 | 반영 | 그림 9-37 하단 문장: "서비스 서버도 AP-REQ(그림 9-34의 ⑤)를 받으면 같은 순서로 검증한다…"로 바꿔 그림 속 단계 ⑤와 구분. 렌더 확인 |
| 3 | 반영 | OAuth 코드 해설의 ⑥ 항목에 기밀 클라이언트(Confidential Client, client_secret을 서버에 안전하게 둘 수 있는 웹 서버 앱)와 공개 클라이언트(Public Client, 모바일·브라우저 앱) 정의를 PKCE 앞에 넣음. 표의 "공개/기밀 클라이언트"보다 앞 |
| 4 | 반영 | 그림 9-42 캡션에 ACS(Assertion Consumer Service): SP가 어설션을 받으려고 열어 둔 주소, IdP는 메타데이터에 등록된 이 주소로 응답 |
| 5 | 반영 | 그림 9-51 캡션에 LCP(Link Control Protocol, 링크 제어 프로토콜)·NCP(Network Control Protocol, 네트워크 제어 프로토콜)·IPCP(IP Control Protocol) 풀이와 역할 |
| 6 | 반영 | PAM 제어 플래그 문단 끝에 "대괄호 `[값=동작]`은 결과별 동작을 직접 정하는 확장 문법, `[default=die]`는 결과가 무엇이든 즉시 실패로 끝냄" 추가 |
| 7 | 반영 | invalid user 해설을 그림 9-9와 연결: 계정 축으로 넓히는 형태 = 패스워드 스프레이(+계정 열거 겸함), 계정 고정이면 무차별 대입·사전 공격, 판정에는 계정별·출발지별 실패 수를 세야 함 |
| 8 | 반영 | 본문에는 "시험에서는 HOTP = Truncate(HMAC-SHA-1(K, C))로 적어도 같은 뜻"만 남기고 RFC 표기 차이 설명은 같은 절 끝 심화 상자(OTP 자릿수와 추측 확률)로 옮김 |
| 9 | 반영 | OIDC 동기 상자에 토큰 대체 장면 한 줄과 "받는 쪽(aud)까지 담는 ID 토큰이 필요했다"는 결론을 당겨 옴. 심화 상자는 유지 |
| 10 | 반영 | 첫 등장(PBKDF2 표)의 HMAC 병기에 "해시에 키를 섞어 계산하는 메시지 인증 코드. SECTION 05" 덧붙임 |
| 11 | 반영 | EMV(국제 카드 브랜드들이 정한 IC 카드 결제 규격), USIM(휴대전화 가입자 식별 카드), keytab(그림 9-33 캡션: 서버의 장기 키 Kv를 담는 파일, 서비스 등록 때 생성), ASN.1(Abstract Syntax Notation One, 자료 구조를 기술하는 표기법)로 정의하고 DER로 인코딩 |
| 12 | 반영 | SESAME 동기 상자 첫 문장을 "두 가지 한계: 첫째 KDC가 모든 비밀키를 앎, 둘째 인가 정보를 담는 표준 형식이 없음" 두 문장으로 나누고 괄호(authorization-data) 삭제 |
| 13 | 반영 | 그림 9-10의 "환원 함수"를 GLOSSARY 주표기 **축소 함수**로 바꾸고, 캡션에 "축소 함수(Reduction Function, 환원 함수라고도 함): 해시 값을 패스워드 후보 문자열로 바꾸는 임의의 함수, 역함수가 아님" 추가. 문제편 06번 선지·해설도 축소 함수(환원 함수)로 맞춤(정답 영향 없음) |
| 14 | 반영 | 개념편 2절 shadow·login.defs 뒤에 초기·임시 패스워드 첫 로그인 강제 변경 문단(이유: 관리자도 아는 값 → 책임추적성 훼손)과 `chage -d 0 hong` 예 추가. 요약본 실기 카드에도 한 줄 |
| 15 | 반영 | PAM 해설 6단계(remember=5) 뒤에 "이력 검사는 최소 사용 기간(shadow 넷째 필드, chage -m, PASS_MIN_DAYS)과 함께 걸어야 의미, 0일이면 연달아 바꿔 이력을 밀어내고 원래 패스워드로 복귀" 추가. 요약본 실기 카드에도 한 줄 |
| 16 | 보류 | 11번(개념 서술형)과 12번(그림 9-P1을 보고 저장 값 갱신 단계를 따지는 도해형)은 묻는 층위가 달라 유지. 16·20번은 빈출 유형 확인용으로 유지. 정답·분포 변경 없음 |
| 17 | 반영 | 요약본 숫자 암기 카드 옆에 "재전송·토큰 방어 한 줄" 카드 추가: 재전송 3수단(시각/난수/번호), state = CSRF·논스 = 재전송·PKCE = 코드 가로채기, Kerberos 추측 공격 → v5 사전 인증. 예시는 개념편 그림 9-13과 같은 분류 |
| 18 | 반영 | 1절 "생체 템플릿" 뒤에 [생체에서 뽑아 저장해 둔 특징값, 5절] (괄호 안이라 대괄호) |

좋았던 것 5가지(그림 9-17·9-19, 9-35·9-36, 9-13, 9-9, 9-30·9-21·9-50)는 손대지 않음(9-9는 본문에서 참조만 늘림).

## 검사

- 태그 짝, SVG XML 파싱, id 중복: 세 파일 모두 오류 0.
- 렌더 확인: 그림 9-10, 9-28, 9-29, 9-37(개념편), 9-P2(문제편), 그림 4(요약본). 겹침 없음.
- `check_terms.py`: 이번 수정으로 생긴 누락은 모두 해소(책임추적성[Accountability], Password Spraying, Authorization Code, Reduction Function 병기 추가). 남은 항목은 기존 것(프레임·비동기화 누락, JWS·JWT·TOTP 비괄호, "ID 제공자" 옛 표기)과 아래 ACS 건.
- `--parens`: 잇댐 0, 겹침 0(수식 항목만 기존대로). `--splits`: 0.
- 문제 정답·빠른 정답표 변경 없음(필기 분포 그대로).
- 요약본 크기 25,835바이트.

## 확인 필요

없음(새로 쓴 사실: `chage -d 0`이 다음 로그인 때 변경을 강제한다는 것, shadow 넷째 필드가 최소 사용 기간이라는 것은 man 페이지 수준의 확정 사실).

## GLOSSARY 추가 후보

- ACS — GLOSSARY에는 `Access Control Server`(s25) 하나뿐. s09의 ACS는 `Assertion Consumer Service`(SAML)라 checker가 누락으로 잡는다. 약어 동음이의 처리(두 번째 행 추가) 필요.
- 축소 함수 — 이칭 열에 "환원 함수" 추가 제안(문제편·교재에서 쓰임).
- 기밀 클라이언트(Confidential Client), 공개 클라이언트(Public Client) — s09.
- LCP(Link Control Protocol, 링크 제어 프로토콜), NCP(Network Control Protocol, 네트워크 제어 프로토콜), IPCP(IP Control Protocol) — s09.
- Assertion Consumer Service(ACS) — s09.
- ASN.1(Abstract Syntax Notation One) — 기존 행 유무 확인 후.

## 다음 사람에게

- 기존 checker 잔여(프레임·비동기화 누락, JWS·JWT·TOTP 비괄호, "ID 제공자" 옛 표기)는 이번 범위 밖이라 그대로 둠.
- ACS 약어 충돌은 GLOSSARY 결정 뒤 재검사.
