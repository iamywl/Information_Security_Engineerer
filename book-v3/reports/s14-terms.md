상태: 완료
담당 파일: book/vol2-concepts/s14-windows-security-concept.html, book/vol2-concepts/s14-windows-security-problems.html, book/vol1-summary/s14-windows-security.html
한 일:
- 병기 추가: 개념편 약 57건, 문제편 약 36건(해설 첫 등장 우선. 해설에 없는 용어만 선택지·문제 문장에 병기), 요약본 약 19건.
- 번역어 통일(5절 A, SVG 제외): 접근 제어/접근 통제 → 접근통제(개념 9, 문제 7, 요약 1), 책임 추적성 → 책임추적성(개념 1), 레인보우 테이블 → 레인보 테이블(개념 2, 문제 3), ACL은 "접근통제 목록(ACL, Access Control List)"로. 다중 인증은 개념편 첫 등장을 "다중 요소 인증(MFA, Multi-Factor Authentication, 다중 인증)"으로 고침. 접근 통제(띄어쓰기형)도 함께 접근통제로 통일했다(5절 목록에는 없는 표기).
- 약어 풀이(5절 D): LSA·SAM·SID·RID·DACL·SACL·FEK·PAC·TGT·KDC·AS·TGS·DC·EFS·ADS·TPM·SMB·RDP·UDP·TCP·SIEM·GPO·MFA 등 세 파일에서 각각 첫 등장에 풀이름을 붙였다.
- 장 개요(lead)의 용어 나열 문장에도 첫 등장 병기를 넣었다.
검사 결과:
- html.parser 태그 짝 검사: 3개 파일 모두 이상 없음.
- 정규식 `\([A-Za-z][^()<]*\)\(`: 병기로 생긴 건 0건. 남은 건 icacls 출력의 `(OI)(CI)(F)` 권한 플래그(pre, 수식류)뿐.
- 괄호 안 용어는 대괄호 병기: 예 `(인증[Authentication])`, `(피싱[Phishing], …)`, `(RID[Relative Identifier] 502)`, `(레인보 테이블[Rainbow Table])`.
확인 필요: 없음(사실 문장은 덧붙이지 않았다). 단 아래 판단은 검수자가 봐 주기 바란다.
- HMAC-MD5 병기를 "HMAC-MD5(Keyed-Hash Message Authentication Code, Message-Digest Algorithm 5)"로 합쳐 썼다.
- 개념편 "보안 참조 모니터[Reference Monitor]"는 GLOSSARY 표제어(참조 모니터)에 맞췄고, SRM 약어는 "SRM, Security Reference Monitor"로 따로 풀었다.
- 문제편 채점 기준의 정답 키워드 "RDP"에는 병기하지 않았다.
GLOSSARY 추가 후보: 사용자 모드(User Mode), 복구 에이전트(Recovery Agent), 대칭키(Symmetric Key; GLOSSARY는 비밀키의 이칭으로만 둠), 키 분배 센터 KDC 외 AS-REQ 등 메시지 이름, krbtgt, MFT(Master File Table), Winlogon.
병기하지 않고 둔 GLOSSARY 용어(문장에서 일반어이거나 목차·표 머리글·헤딩에만 있거나 문제 정답 힌트가 되는 곳): 역할, 객체(개념편 lead), 주체(문제편 "토큰을 만드는 주체"), 가장(부사), 위험, 노출, 영역, 바인딩, 래티스, 인가("누구인가"), 식별(식별자), 부인(일반어), 커널(마이크로커널), 상태 코드, 지속성 외; LM 해시(개념편 h3 제목), 그룹 정책(h3), 문제편 사용자 인증서(사용자 인증 오탐).
다음 사람에게: 요약본의 "사용자 인증서(공개키[Public Key])"에는 공개키 인증서(Public-key Certificate) 원어를 따로 붙이지 않았다. 문제편 문제 번호 390(공격 이름)의 "Masquerade" 오탐은 일반어 "가장"이다.
