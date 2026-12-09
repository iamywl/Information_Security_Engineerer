상태: 완료

# SECTION 06 전자서명과 PKI — 학생 독자 검토 반영

입력: `reports/s06-student.md`(지적 18건, 의심 1건)
완료 지점: 전부 반영, 검사 끝.

담당 파일: `pilgi/vol2-concepts/s06-signature-pki-concept.html`, `pilgi/vol2-concepts/s06-signature-pki-problems.html`, `pilgi/vol1-summary/s06-signature-pki.html`

## 지적별 반영 결과

| # | 유형 | 결과 | 반영 내용·이유 |
|---|---|---|---|
| 1 | 요약 누락 | 반영 | 요약본 숫자·암기 카드에 "전자서명법 전부개정(2020.12.10 시행)" 카드 추가: 우월한 법적 지위 폐지, 공동인증서로 계속 사용, 지정 → 인정(임의), 평가기관·인정기관(KISA). 리드에 "법령 기준일: 2026-12-08(전자서명법)" 추가. 수치는 개념편 11절과 같은 것만 씀 |
| 2 | 갑툭튀 용어 | 반영 | ElGamal 동기 상자 뒤에 위수(Order)·생성원(Generator)·부분군(Subgroup) 정의 문단 추가. 예제 값으로 확인(5는 법 23의 생성원, 위수 22 / 4¹¹ mod 23 = 1이라 4는 위수 11). 직접 계산 검산함 |
| 3 | 갑툭튀 용어 | 반영 | 첫 등장(CSR 해석 표 Subject 행)에 "식별 이름(DN, Distinguished Name)"과 C·O·OU·CN 원어·뜻 추가. X.509 필드 표 주체 행에도 C 국가·O 조직·OU 부서·CN 일반 이름 |
| 4 | 갑툭튀 용어 | 반영 | 그림 6-26 캡션에 "서명 대상(TBS, To Be Signed: 서명될 부분), 구조 이름 tbsCertificate" |
| 5 | 갑툭튀 용어 | 반영 | 그림 6-21 캡션에 RA·VA 원어와 한글 병기. 구성 요소 표의 PAA·PCA·VA 행 첫머리에 원어(Policy Approving Authority, Policy Certification Authority, Validation Authority) |
| 6 | 갑툭튀 용어 | 반영 | PKCS #5 행: 패스워드 기반 KDF(PBKDF, Password-Based Key Derivation Function, GLOSSARY 주표기). CMC 행: Certificate Management over CMS. 그림 6-36 캡션: DIT(Directory Information Tree). DER 행에 ASN.1(Abstract Syntax Notation One) 한 줄 설명과 DER(Distinguished Encoding Rules) 원어를 옮김(병기 순서를 맞추려고 PEM 행의 병기는 뺌) |
| 7 | 그림 | 반영 | 그림 6-12의 x 계산을 "(63 − 6) × 8⁻¹ mod 11 = 2 × 7 mod 11 = 3"으로 바꾸고, 둘째 줄에 "r = 8의 역원: 8 × 7 = 56 ≡ 1 (mod 11)이므로 r⁻¹ = 7. 이 7은 k가 아니다" 추가. 렌더 확인 |
| 8 | 그림 | 반영 | 그림 6-21의 ③ 화살표를 CA → RA에서 CA → 사용자로 다시 그리고 라벨을 "③ 발급·전달"로(그림 6-22·요약 그림 4와 같은 흐름). 겹침을 피하려고 ① 라벨을 화살표 왼쪽 정렬로 옮김. 캡션에 "RA 창구를 거쳐 전달하는 구성도 있다" 덧붙임. 렌더 확인 |
| 9 | 그림 | 반영 | 요약 그림 6 캡션에 "TBS" 병기와 "고유 식별자 2개를 한 칸으로 합쳐 그렸으므로 필드로 세면 10개" |
| 10 | 그림 | 반영 | 요약 그림 1의 알고리즘 상자를 "RSA — 소인수분해 / 이산대수 계열: ElGamal·Schnorr, DSA·KCDSA / 타원곡선 계열: ECDSA"로 재배치(계열명은 본문 굵기, 알고리즘은 작은 글씨). 렌더 확인 |
| 11 | 순서 | 반영 | 2절 복원형 설명 문단 끝에 Rabin 서명 한 문장(소인수분해 기반, 제곱근을 서명값으로, 제곱 한 번으로 검증, 3절 끝 비교표 참조) |
| 12 | 순서 | 반영 | KCDSA 동기 상자의 "공인인증 체계" 뒤에 "(11절)" |
| 13 | 갑툭튀 용어 | 반영 | 그림 6-31 뒤에 문단 추가: 델타 CRL 위치는 인증서(또는 기준 CRL)의 최신 CRL(Freshest CRL) 확장, 델타 CRL 쪽은 델타 CRL 지시자(Delta CRL Indicator)가 기준 CRL 번호를 가리킴 |
| 14 | 문제 | 반영 | 확장 표 AKI 행에 "하위 인증서의 AKI 값 = 상위(발행자) 인증서의 SKI 값인 짝을 찾아 체인을 잇는다", SKI 행에 짝 관계 한 줄. 문제 32(4) 모범답안과 일치 |
| 15 | 문제 | 반영 | 문제 12 해설 ④에 SPN 한 줄 풀이와 "SECTION 03 참조" |
| 16 | 문제(변별력) | 부분 반영 | 문제 19 ①을 "계층형에서 각 사용자가 자기 하위 CA를 신뢰 앵커로 삼아 다른 하위 CA와 상호 인증서가 필요하다"로 덜 노골적인 오답으로 교체(정답 ① 유지, 해설·핵심 이유 갱신. 근거는 개념편 7절 "모든 사용자가 루트 CA 하나의 공개키만 믿으면"). 01·03·13은 빈출 기본 유형이고 난이도 하로 배정된 문항이라 유지 |
| 17 | 의심 | 반영 | 요약본 RSA 행 "키 교환" → "키 전송(Key Transport)", 함정 6도 "키 전송"으로 바꾸고 "DH 같은 키 합의[Key Agreement]는 아니다" 덧붙임. 개념편 3절 비교표 표현과 일치시킨 것이라 원문 확인이 필요한 사실 변경은 아님 |
| 18 | 동기 | 반영(가벼운 보강) | 검토자는 수정 불요로 적었으나, 브리지 CA 동기 상자에 "브리지가 손상되어도 각 조직 내부 계층 신뢰는 그대로이고 피해는 조직 사이 경로에 그친다" 한 문장 추가(표 내용과 같음) |
| 2절 메모 | 문제 36(1) 근거 | 반영 | 이중 서명 동기 상자에 "합쳐서 한 번에 서명하면 검증자가 두 원문을 모두 받아야 해 상점은 카드 정보, 은행은 주문 내용을 보게 된다" 추가 |

좋았던 것 1~5(그림 6-1·6-2·6-6, 작은 수 예제 묶음, 그림 6-16, CRL·OCSP 날짜 연결, 그림 6-29와 체크리스트)는 건드리지 않았다. 예제 값·키는 그대로다.

## 검사

- 태그 짝(html.parser): 세 파일 오류 0. SVG 파싱: 개념편 37, 문제편 3, 요약본 7 전부 통과. id 중복 0.
- 렌더(rsvg-convert): 그림 6-12, 6-21, 요약 그림 1 — 겹침·넘침 없음. 요약 그림 6은 캡션만 바뀜.
- 정답 분포: ①~④ 각 7(변경 없음). 빠른 정답표 위치 그대로.
- `check_terms.py`: 요약본 누락 0. 개념편 누락 4·문제편 1은 모두 오탐 — EUF-CMA(심화 상자 제목, 바로 아래 병기), 브리지(브리지 CA로 이미 병기), 사용자 인증("일반 사용자 인증서"의 일부), 지시자("델타 CRL 지시자(Delta CRL Indicator)"로 병기, GLOSSARY의 지시자=Directive는 다른 용어). 앞의 셋은 반영 전 원고에도 있던 오탐.
- `--parens`: 잇댐·겹침 0(수식 예외만, 반영 전과 같음). `--splits`: 0.
- 요약본 크기: 31.6KB → 32.4KB. 전자서명법 카드 때문에 약간 늘었다. 30KB를 조금 넘으므로 줄일 후보는 3절 표의 양자 내성 행과 그림 2 캡션(메인 판단).

## GLOSSARY 추가 후보

- 위수 / Order (s06)
- 생성원 / Generator (s06)
- 부분군 / Subgroup (s06)
- 식별 이름 / Distinguished Name / DN (s06)
- 서명 대상 / To Be Signed / TBS (s06)
- 디렉터리 정보 트리 / Directory Information Tree / DIT (s06)
- ASN.1 / Abstract Syntax Notation One (s06)
- CMC / Certificate Management over CMS (s06)
- 최신 CRL / Freshest CRL (s06)
- 델타 CRL 지시자 / Delta CRL Indicator (s06) — check_terms가 "지시자(Directive)"로 오탐하므로 등록 권장

## 확인 필요

없음(새로 쓴 사실은 개념편 기존 내용과 일치하거나 직접 계산한 값이다).

## 다음 사람에게

빠른 정답표 위치는 전권 결정 대기라 그대로 두었다. 요약본 크기(32.4KB) 조정 여부를 메인에서 결정한다.
