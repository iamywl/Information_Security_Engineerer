상태: 완료
담당 파일: book/vol2-concepts/s04-asymmetric-concept.html, book/vol2-concepts/s04-asymmetric-problems.html, book/vol1-summary/s04-asymmetric.html
한 일:
- 원어 병기 추가(파일별 첫 등장, 스크립트 계획 후 적용 + 수동): 개념편 약 89건(자동 86 + 수동 3: 비대칭키 암호 도입 문장, 인증·무결성·부인방지, 키 분배 센터 병기 보강 포함), 문제편 약 45건(문제 문장 제외, lead·tip·해설에서 첫 등장), 요약본 약 36건.
- 번역어·표기 통일(5절 A, s04 해당분): 부인 방지→부인방지(개념편 10), 해시 함수→해시함수(개념 1·문제 2), 전수조사→전수 조사(개념 4·문제 2), 키 배포 센터→키 분배 센터(개념 5·문제 2, SVG 포함). 요약본의 "키 배포"는 세션키 배포라 그대로 둠. 합계 약 26건.
- 괄호 처리: 기존 괄호 안에 병기가 들어가는 경우 대괄호로 표기(개념 13, 요약 2, 문제 7곳: 예 ECDSA[Elliptic Curve Digital Signature Algorithm]). "X(Orig)(설명)" 연속 3건은 한 괄호로 합침(IPsec(IKE, Internet Protocol Security), SHA-1(Secure Hash Algorithm 1, 160비트), 중간 일치 공격(Meet-in-the-Middle Attack)). 기존 "(KDC)", "(CRT)" 같은 약어 괄호는 "(KDC, Key Distribution Center)"로 확장.
- 6절 판정 중 RSAES-OAEP(스킴 이름)는 그대로 둠(병기 검사 예외, 문장 변경 안 함).
검사 결과: html.parser 태그 짝 검사 3파일 모두 오류 0, 열린 태그 0. 정규식 `\([A-Za-z][^()<]*\)\(` 검사: 병기 때문에 생긴 건 0건(남은 건 수식 (p−1)(q−1) 등 비병기 6건).
확인 필요:
- 괄호 안 괄호는 대괄호로 처리했다. 한 괄호 합침 방식이 더 낫다면 지시 바람.
- 일반어(암호화·복호화·평문·암호문·도청·기밀성·무결성 등)도 GLOSSARY에 있어 병기했다. 과하면 GLOSSARY에서 삭제 후 되돌려야 한다.
- 오탐 방지로 병기 제외한 GLOSSARY 항목: 가장·위험·노출·대책·역할·인증(동사형)·주체·취약점·암호학(형용)·백도어·트랩·래티스·함정 수사·비밀키(이칭 충돌)·SP/DLP/MAC 약어 충돌 항목·임시 DH. 약어 MAC(메시지 인증 코드 vs 매체 접근 제어)은 개념편 표 안에서 풀이름이 없다.
- "ARIA(Academy·Research Institute·Agency)": GLOSSARY 원어풀이의 (학)(연)(관) 표기는 생략했다.
GLOSSARY 추가 후보: ECC, DSA(전자서명 알고리즘), KDC는 있으나 DH·ECDH·ECIES·OAEP 약어 항목, 오일러 정리, 페르마 소정리, 서로소, 역원, 부분집합 합 문제, 블라이헨바허 공격, 선택 암호문 공격(있음), 공개 지수 (확인 안 함)
다음 사람에게: 개념편 SVG 내부는 병기하지 않았다. check_terms로 재확인 권장. 중간 산출물(scratchpad s04-terms/)은 지워도 된다.
