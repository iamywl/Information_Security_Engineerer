상태: 완료
담당 파일: book/vol2-concepts/s25-ecommerce-app-tech-concept.html, book/vol2-concepts/s25-ecommerce-app-tech-problems.html, book/vol1-summary/s25-ecommerce-app-tech.html
완료 지점: 3개 파일 모두 끝. 남은 일 없음.

한 일(P2 병기 패스, 작업 B)
- 병기 추가: 개념편 약 45건, 문제편 약 34건(문제 문장은 피하고 해설 첫 등장에 붙임. 문제편 도입 문단의 주제 나열과 Q06 문제 문장의 기호 정의 괄호는 예외), 요약본 약 24건.
- 번역어 통일(표기만): 개념편·문제편 "합의 방식" -> "합의 알고리즘"(개념편 첫 등장에 "합의 알고리즘(Consensus Algorithm, 합의 방식)" 병기, 표 머리글·h3·문제편 태그와 문제 문장 포함). 개념편 "이중 지불 시도" -> "이중 사용 시도". 개념편 SVG(그림 25-13 계열 ACS 박스) "접근 제어(인증) 서버" -> "접근통제(인증) 서버".
- 5절 목록의 다른 항목(부인방지, 해시함수, 접근통제 행렬 등)은 이 장에 옛 표기가 없었다. 6절 판정 중 이 장 해당분도 없다. "디지털 화폐"는 GLOSSARY 이칭이 아니라 일반어라 그대로 뒀다.
- 괄호 안 용어는 대괄호 병기(예: 인증서[Public-key Certificate], 작업 증명[PoW, Proof of Work], 해시 체인[Hash Chain]). 병기가 문장 구조를 바꾸는 곳은 원어를 괄호 안에 풀이와 합쳤다(예: 사회공학(Social Engineering, 피싱, 메신저 사칭)).
- 제외한 것: SVG, th, code/pre, nav 목차. 일반어로 쓰인 위협·위험·역할·주체·대책·노출·가장 등은 붙이지 않았다.

검사 결과
- html.parser 태그 짝 검사: 3개 파일 모두 미닫힘·짝 불일치 0.
- 정규식 `\([A-Za-z][^()<]*\)\(`(병기로 생긴 괄호 잇댐): 3개 파일 모두 0건.

확인 필요
- 문제편 첫 등장 규칙: 도입 문단에 나열된 주제어는 거기서 병기하고, 같은 용어가 해설에서 다시 나오면 병기하지 않았다.
- 개념편 s3 "SET(Secure Electronic Transaction)"과 DRM·FDS·보안 요소(SE)·FIDO·전자봉투 등은 도입 문단과 본문에 병기가 두 번씩 남았다(기존 병기를 지우지 않음). 규칙상 문제는 없으나 중복을 줄이려면 후속 정리가 필요하다.
- 문제편 Q03 선지의 "acquirer·issuer·payment gateway"는 소문자라 GLOSSARY 대소문자(Acquirer 등)와 다르다. check_terms가 대소문자를 구분하면 표기를 맞춰야 한다.
- "ACS"는 GLOSSARY에 Access Control Server(이칭 접근통제 서버)로 있고 s07 "인증 서버(Authentication Server, AS)"와 별개다. 본문은 "인증 서버(ACS, Access Control Server)"로 병기했다. 3D Secure의 ACS를 "인증 서버"라 부르는 표기가 괜찮은지 검수자 확인이 필요하다.

GLOSSARY 추가 후보
- 프라이버시(Privacy), CIA 삼요소(CIA triad), 건전성(Soundness, 전자투표), 공정성(Fairness), 영수증 없음(Receipt-freeness), 이중 투표 방지(Unreusability)
- 은닉 해제(Unblinding), 비밀 분할(Secret Splitting), 머클 트리(Merkle Tree), DPoS(Delegated Proof of Stake), PBFT(Practical Byzantine Fault Tolerance), 51% 공격(51% Attack), 스마트 컨트랙트(Smart Contract)
- 보안 컨테이너(Secure Container), 권리 표현 언어(REL, Rights Expression Language), DOI(Digital Object Identifier), CAS(Conditional Access System)
- PIMD·OIMD·POMD(Payment/Order/Purchase-Order Message Digest), PInitReq 등 SET 메시지 이름
- 워터마킹(Watermarking, 현재는 "디지털 워터마킹"만 표제어), 비가시성(Imperceptibility), 공모 허용 코드(Collusion-secure Code), 비대칭 핑거프린팅
- TSP(Token Service Provider), PCI DSS, TEE(Trusted Execution Environment), MST(Magnetic Secure Transmission), LUK(Limited Use Key), PAN(Primary Account Number), EMVCo

다음 사람에게
- 위 "확인 필요" 세 건과 GLOSSARY 추가 후보를 검수자가 판단한다. 문장 내용·수치는 바꾸지 않았다.
