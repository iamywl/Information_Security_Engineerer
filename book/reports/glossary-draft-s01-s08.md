상태: 완료
담당 파일: book/vol2-concepts/s01~s08 개념편 (읽기 전용)
한 일: 용어 379개를 book/reports/glossary-draft-s01-s08.tsv에 작성(6열, 정의출처 열 없음). 원어 칸 `?`는 0건. 완료 지점: s01~s08 전부.
방법: 각 장의 괄호 병기 쌍과 절 제목을 스크립트로 추출한 뒤 용어를 정리했다. 첫등장장은 원고 텍스트(태그 제거) 검색으로 구했고, 짧은 용어(키·확산·주체 등)는 수동으로 보정했다. 그래도 일반어와 겹치는 짧은 용어는 검수 때 확인이 필요하다.
검사 결과: 모든 행이 6열임을 확인했다.

## 번역어 불일치 (이칭 칸에 기재)
- 접근통제 / 접근 제어: s01 "접근통제 목록(ACL)", s01 X.800 표 "접근 제어", s08 "접근 제어 행렬·목록". 서비스·개념은 "접근통제", 표·ACL 쪽은 "접근 제어"로 갈라져 있다.
- 접근통제 목록(s01) / 접근 제어 목록(s08): 같은 ACL.
- 부인 방지(s01~s04, s06~s08) / 부인방지(s05): 띄어쓰기 불일치.
- 전수 조사(s02, s05) / 전수조사(s03, s04) / 전수 공격(s07): brute force.
- 곱 암호(s02) / 합성 암호(s03): product cipher.
- 충돌 저항성(s02, s05 일부, s06, s07) / 충돌 내성(s05): collision resistance. s05는 "약한/강한 충돌 내성"과 "역상·제2역상·충돌 저항성"을 함께 쓴다.
- 키 배송(s02~s05, s07) / 키 배포(s03, s04, s07): key distribution. 센터는 "키 배포 센터(KDC)".
- 전치: s02는 transposition, s03 DES·AES 문맥은 permutation(P-box). 같은 한글에 영어가 둘이다.
- 전방향 안전성(s04) / 완전 순방향 비밀성(s07) / 순방향 비밀성: PFS.
- 논스(s03, s04, s07) / 비표(s05) / 난수(s06): nonce. s06은 "일회용 값"도 쓴다.
- 쇄도 효과(s03) / 눈사태 효과(s05): avalanche effect.
- 대합(s03) 한 곳만 쓰고 나머지는 involution 표기.
- 공개키 암호 / 비대칭키 암호(s04): 같은 개념. s02는 "비대칭키".
- 전자서명(s06 등) / 디지털 서명(s01 X.800 표): digital signature.
- 고장 시 안전(s01 fail-secure, fail-closed) / 고장 안전(s08 fail-safe, fail-open): 두 용어가 대립 개념이다. s01은 "안전한 기본값 = Fail-safe defaults"이고 s08은 "기본 거부"로 부른다.
- 권한 누적(s01) / privilege creep, authorization creep(s08): 원어 둘.
- 약어 충돌: MAC = Message Authentication Code(s05) / Mandatory Access Control(s08). 검사 도구가 약어로 처리할 때 주의.
- 암호화: 일반 의미 Encryption(s02)과 X.800 메커니즘 Encipherment(s01)가 다르다. TSV에서 "암호화(보안 메커니즘)"으로 분리했다.

## 확인 필요 (원고의 기존 원어 표기)
- s04 "RSAES-OAEP", s06 "no DES"처럼 괄호 안 영어가 원어가 아닌 경우가 있다. 병기 삽입 때 원고 문맥을 확인할 것.
- s01 "위험 수용 수준 (DoA, Degree of Assurance)": 일반적으로 쓰이는 정보보호 용어와 다를 수 있어 정의 출처 검수가 필요하다.
- s03 DES "약한 키 / 준약한 키": 원어 Weak Key, Semi-weak Key는 맞아 보인다. 이상 없음.
- s03 "대합(involution)"을 키 스케줄 절에서 쓴 곳은 용어 선택(대합 / 자기 역함수)을 검수에서 확인할 것.
- TSV 이칭 칸에 넣은 항목 중 "비밀키", "능력 목록", "키 배포 문제"는 원고에 없는 내 추정이다. 검수 때 삭제 가능.
- s05 SHA-3 제원표: 원고에 "SHA3-224" 등 표기와 "Keccak" 표기가 섞여 있다.
- 원어풀이 칸은 nonce(number used once) 외에는 비어 있다.

## GLOSSARY 추가 후보 (이번에 못 넣은 것)
- s06 인증서 폐지 사유: keyCompromise, cACompromise, affiliationChanged, superseded, cessationOfOperation, certificateHold (필드값이라 원어 그대로 쓴다).
- s03 SubBytes 등은 AES 단계 이름이라 TSV에 넣었다. RC4 KSA/PRGA(키 스케줄링/의사 난수 생성)는 약어만 있어 보류.
- s06 POMD(Payment Order Message Digest), pathLenConstraint, Cryptoki.
- s08 Lampson(접근 제어 행렬 제안자), 억제 통제는 포함, 보완 통제도 포함.

다음 사람에게: GLOSSARY.tsv가 아직 없다. 이 초안을 검수자(academic-reviewer)가 합쳐 확정한 뒤 병기 삽입(작업 B)으로 넘어가면 된다.
