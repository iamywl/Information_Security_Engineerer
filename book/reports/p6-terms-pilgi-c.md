상태: 완료
담당 파일: pilgi/vol1-summary, vol2-concepts의 s17~s24 (요약본 8, 개념편 8, 문제편 8)
한 일: 90줄 수정(21개 파일). 원어 병기 추가 약 75건, 옛 표기 치환 6건(master secret 4·pre-master 5 등 s21 개념·문제편 전부 마스터 비밀/사전 마스터 비밀로), 비괄호 병기 정리 6건(TLD·FQDN·ESN·화이트리스트·JSONP·정적 분석·TOCTOU·내용 의존 접근통제), 괄호 겹침 해소, HSTS 프리로드 → HSTS 사전 등록 목록 통일(요약 s21:171, 개념 s21:1179·1198).
검사 결과(check_terms 기본, 전 → 후, 누락/옛표기/보류/비괄호 합계): 전 74/7/29/8 → 후 12/0/9/0. --parens 잇댐 0·겹침 0(s20 문제편 수식 2건은 기존 수식), --splits 0건, html.parser 태그 짝·id 중복 이상 없음.
남긴 항목과 이유:
- 누락 12건 모두 일반어·복합어·다른 뜻 오탐: 프레임(s23·s24 개념, HTTP/2·프레임워크), 인라인(s23 요약·개념, CSP의 인라인 스크립트, GLOSSARY 인라인은 IPS용 — 요약 s23:187에 넣었던 병기는 되돌림), 경로 구성(s23 개념 1224, 파일 경로 뜻), 암호학(암호학적 난수·CSPRNG, 3건), 자원 관리(s24 개념 1118 일반어), 변조 방지(위·변조 방지 복합어), 에이전트(s18 개념, DHCP 릴레이 에이전트(DHCP Relay Agent)로 이미 병기), BIND(CAP_NET_BIND_SERVICE 오탐), 
- 보류 9건: TLS(스레드)·LSA 충돌(LSA(Link State Advertisement) 병기는 있으나 GLOSSARY에 OSPF LSA 행이 없어 도구가 확인 못 함), BCP 38(s19 문제편은 "BCP는 Best Current Practice"로 풀이돼 있음), 보안 경계(s18 개념, VLAN 맥락이라 Perimeter/Boundary 어느 쪽도 아님), 순방향 보안(로그)(s17 개념 1139는 소제목이 첫 등장이고 본문 1140에 병기), PAD(X.25)(표 머리글 한계, 7.2 지침대로), ESP(s18 문제편)·재바인딩은 해결.
- 삽입 공격·회피 공격은 s20 개념 소제목(1022)에 원어 병기를 두고 본문 불릿은 원래의 "(Insertion)"·"(Evasion)"로 되돌림.
GLOSSARY 추가 후보: LSA(Link State Advertisement, 링크 상태 광고) 행(약어 LSA 충돌, s18 요약 279·개념 2173·문제편 749에서 필요).
확인 필요: 없음
다음 사람에게: 병기 형식은 "TLD(Top-Level Domain, TLD)"처럼 한글 표제어 뒤에 "원어, 약어"로 맞추면 도구가 비괄호로 보지 않는다("(TLD, Top-Level Domain)" 순서는 비괄호로 판정됨). 공유 scratchpad의 ed.py 같은 이름은 다른 에이전트가 덮어쓰니 하위 폴더를 쓸 것.
