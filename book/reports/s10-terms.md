상태: 완료
담당 파일: vol2-concepts/s10-access-models-concept.html, vol2-concepts/s10-access-models-problems.html, vol1-summary/s10-access-models.html
한 일(P2 작업 B):
- 병기 추가: 개념편 약 40건, 문제편 약 30건(해설·리드·팁에만, 문제 문장 제외), 요약본 약 30건. 목차(nav)·제목(h1~h3)·th·SVG는 제외했고 본문 첫 등장에 붙였다.
- MAC·DAC·RBAC(·ABAC)는 리드(요약본은 lead)에서 "강제적 접근통제[MAC, Mandatory Access Control]" 형태로 괄호 안 대괄호 병기. 벨-라파듈라·비바·클락-윌슨·만리장성도 같은 방식.
- 번역어 통일(5절): 접근 행렬→접근통제 행렬(본문 전부, SVG 4곳 중 3곳 포함), 접근 제어 목록→접근통제 목록, 접근 능력 목록→자격 목록(Capability List, 문제편·요약본. 개념편은 이미 자격 목록), 역할 폭발→역할 폭증(6절 판정). 첫 등장에 "접근통제 행렬(ACM, Access Control Matrix, 접근 행렬)", "역할 폭증(Role Explosion, 역할 폭발)" 병기.
검사 결과: 정규식 \([A-Za-z][^()<]*\)\( 병기 유발 0건. 괄호 속 괄호 0건(개념편 TCP는 대괄호로 처리). 3파일 태그 짝 검사 err 0.
확인 필요: 없음
다음 사람에게:
- 개념편 SVG 한 곳(바탕 이론 그림, "접근 행렬(그레이엄-데닝, HRU, Take-Grant)")은 폭 문제로 "접근 행렬"을 그대로 뒀다. 그림 폭을 확인할 수 있으면 바꿔도 된다.
- GLOSSARY 추가 후보: TCSEC(Trusted Computer System Evaluation Criteria), 접근통제 정책(Access Control Policy는 있음), 평온 원칙(Tranquility Principle), 고건-메세거(Goguen-Meseguer), 브루어-내시(Brewer-Nash, 이칭으로만 있음), 접근 삼중(access triple, 요약본 표기).
- 개념편 s2의 "보안 레이블(security label)", 상태 기계 등 소문자 병기 일부는 원래 있던 것이라 그대로 뒀다(대문자 통일은 안 함).
