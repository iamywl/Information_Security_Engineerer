상태: 완료
담당 파일: book/silgi/concepts/k08-vpn-tls-wireless.html, book/silgi/problems/k08-vpn-tls-wireless-problems.html
한 일: 태그·SVG·id·그림번호·figcaption·문제 구성·원어 병기·괄호·링크 검사, 그림 21개 전부 렌더 확인(style.css 규칙을 SVG에 인라인해 rsvg-convert, var() 치환).
검사 결과:
1. 태그 짝: 두 파일 오류 0. SVG 21개 XML 파싱 오류 0. id 중복 0. 통과.
2. 그림 K8-1~K8-21 연속, figure 21 = figcaption 21 = svg 21. 누락 없음. (표기 `K8-n`은 k06 `K6-n`과 같은 기존 장 형식. AUTHORING-silgi의 `K03-1` 형식과 다르므로 일괄 정리 대상.) 문제편은 그림 없음.
3. 문제편: 총 30 = 단답 18 / 서술 7 / 실무 5(기준 충족). 난이도 하5·중17·상8, hot 10. 전 문항 모범답안·채점 기준·해설 있음(누락 0). 빠른 정답표(#p4) 있음. 선지형 아님이므로 선지 해설 항목은 해당 없음.
4. check_terms: 개념편·문제편 누락 0, 옛 표기 0, 비괄호 0. 보류(동형이의 표제어)만: ESP/TLS/MIC(개념편), CBC(문제편) — 오탐으로 판단. --parens: 잇댐 0, 겹침 0(개념편 수식 겹침 1건은 `(4 + 2) × 4` 계열로 허용). --splits 0.
5. .deep 6개(실기편이라 3~8 기준 내). style.css에 없는 클래스 0.
6. 렌더: 글자 넘침·상자 밖 삐져나옴 없음. 사소한 사항 2건(수정 권고 수준, 가독성 영향 작음):
   - 그림 K8-5(NAT-T 타임라인): 가운데 NAPT 생명선이 ③④⑤ 라벨 글자와 NAT-D 상자를 세로로 가로지름.
   - 그림 K8-14(RSA/DHE 분기): 분기 화살표 선이 라벨 "RSA 키 전송 (TLS 1.2)" 끝과 "(EC)DHE · TLS 1.3 전부" 첫 글자에 닿음.
   나머지 19개는 겹침·가로지름 없음.
7. 실기편: 링크 확인 — 필기 s21 앵커 #s1,#s3,#s4,#s5,#s6,#s7,#s8,#s10,#s11 전부 실존. k06-protocol-analysis.html, 문제편→개념편 링크 유효.
8. 구조: 머리 `실기편 · PART 2 네트워크 · CHAPTER 08`(k06 계열과 같은 형식), 장 내 목차(nav.toc), 꼬리 동일. 네비게이션 링크 별도 없음(k06과 동일).
9. 범위(k08 = 참고 SECTION 05 VPN·IPsec·SSL/TLS, 무선랜 보안): VPN·IPsec·IKE·TLS·무선랜 모두 본문에 다룸. 0건 주제 없음.
확인 필요: 사실·수치는 판정하지 않음. 집필 보고서의 도구 출력 형식 목록(tcpdump IKE, swanctl, ike-scan, openssl s_client, nmap ssl-enum-ciphers, nmcli)은 검수자 몫. 개념편 151KB는 기준(60~120KB) 초과이나 "줄이지 않는다" 결정에 따라 허용.
다음 사람에게: K8-5·K8-14 라벨 위치 미세 조정은 선택 사항. 그 외 수정 필요 없음.
