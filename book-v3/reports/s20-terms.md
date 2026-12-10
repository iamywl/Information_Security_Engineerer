상태: 완료
담당 파일: vol2-concepts/s20-network-security-devices-concept.html, vol2-concepts/s20-network-security-devices-problems.html, vol1-summary/s20-network-security-devices.html
한 일:
- 개념편: 편집 73곳(원어 병기 약 90개 용어, 번역어 표기 3곳 + 괄호 겹침 1곳 정리). 리드 문단의 첫 등장부터(방화벽·IDS·IPS·WAF·HTTP·NAC·ESM·SIEM·오탐·미탐·VPN), 그림 캡션(라우터·NIDS·DMZ·배스천 호스트·듀얼홈드/스크린드 게이트웨이), 표 셀(TAP·UTM·허니팟 등), 본문 순서. 이미 원어가 있는 곳(NGFW, 침입 탐지 시스템(IDS...), 웹 방화벽(WAF...), 심층 방어, 4.x 제목)은 건드리지 않았다.
- 요약본: 편집 32곳(원어 병기 약 45개). 괄호 안 용어는 대괄호 병기(예: `(방화벽[Firewall]·IPS[Intrusion Prevention System]…)`).
- 문제편: 편집 49곳(원어 병기 약 60개). 리드에 장비 약어 일괄 병기, 나머지는 해설의 첫 등장에 붙였다. 문제 문장에만 나오는 용어(DoS, 쿠키, XSS, DNS, URL 인코딩, SQL 인젝션, 허니넷, 공인 IP, 커널, 감사 추적, FTP)는 정답 힌트가 되지 않는다고 보고 문제 문장·보기에 붙였다.
- 번역어 통일(5절 A): 접근 제어 → 접근통제(개념편 1곳), "접근 통제" → "접근통제"(개념편 2곳, 문제편 1곳). 5절 B·6절 해당분은 s20에 없음(함정 수사는 s11 해당).
검사 결과:
- 태그 짝: 3개 파일 모두 미닫힘 0, 오류 0(html.parser, python3 -I).
- 괄호 잇댐 정규식 `\([A-Za-z][^()<]*\)\(`(SVG·pre·code 제거, 태그 제거 후): 요약본 0, 문제편 0, 개념편은 병기로 생긴 건 0. 기존에 있던 `인라인(in-line)</strong>(방화벽…)`·`수동(passive, out-of-band)</strong>(NIDS)` 2건은 `인라인(in-line, 방화벽·IPS·WAF)`, `수동(passive, out-of-band, NIDS)`로 합쳤다. 문제편 본문의 `False Negative(미탐)　(가)` 등은 문제 번호·보기 사이 전각 공백으로 괄호가 이어진 것이라 잇댐이 아니다.
- 모든 치환은 수정 전 문자열이 파일 안에서 정확히 1회임을 확인하고 적용했다(실패 0).
확인 필요: 없음(사실 문장은 추가하지 않았다).
다음 사람에게:
- GLOSSARY에 있지만 일반어로 보아 붙이지 않은 것: 위협, 인증, 인가, 식별, 감사, 노출, 유인, 가장, 위험, 역할, 영역, 범주, 확산, 자산, IP 주소(일반), 대책, 시간 초과, 사용자 인증(문제편 보기), 바이러스(안티바이러스의 일부), 변조 방지('위·변조 방지'의 일부).
- 약어 오일치로 붙이지 않은 것: CBC(SBC·CBC는 Client Based Computing), TP(문제편 True Positive 약어, GLOSSARY의 TP는 Transformation Procedure), MAC(개념편 NAC 표는 Media Access Control 주소로 보아 "MAC(Media Access Control)"만 병기).
- GLOSSARY 추가 후보: SOAR(Security Orchestration, Automation and Response), SBC/CBC(망분리 가상화 방식의 약어. 현재 GLOSSARY의 CBC와 충돌), 허니월(Honeywall), 미러 포트/SPAN(포트 미러링 이칭에 있음), TP·FP·FN·TN(True Positive 등 혼동 행렬 용어, 문제편 19번), 인라인/수동(passive), 상관분석, 정규화, 리버스 프록시, fail-open/fail-close(고장 시 안전 이칭에 있음), SNAT·DNAT·MASQUERADE, 802.1X(IEEE 802.1X는 있으나 "802.1X" 단독 표기 매칭 안 됨), VLAN, PPPoE, IP 포워딩, 임계값(threshold), 프록시.
- 개념편의 NAT는 5절 본문에 이미 "NAT(Network Address Translation)"이 있고, 4절 함정 상자의 첫 등장에도 병기를 넣었다(표의 행 머리글 th는 제외). 4절 이전 첫 등장이 마음에 들지 않으면 해당 병기를 5절로 되돌려도 된다.
- 개념편 DMZ는 그림 20-1 캡션에 "DMZ(DeMilitarized Zone, 비무장지대)"를 넣었고, 4.5절의 기존 병기는 그대로 둔다(중복이지만 규칙상 무해).
