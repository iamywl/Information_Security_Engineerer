상태: 완료
담당: P6 남은 결정 3건(전자서명법 제2조 대조, 디지털 증거 "취약성" 표기, CC ACE·AVA 표기)
작업일: 2026-12-09

## 1. 전자서명법 제2조 대조

열람한 출처
- https://www.law.go.kr/법령/전자서명법 — 본문은 JS로 채워져 껍데기만 받음. 이 페이지 hidden input에서 lsiSeq=236201, efYd=20221020을 얻었다.
- https://www.law.go.kr/LSW/lsInfoR.do?lsiSeq=236201&efYd=20221020&chrClsCd=010202&ancYnChk=0 — 조문 본문을 HTML 조각으로 돌려준다. 이 URL로 전문을 읽었다. 현행 전자서명법은 [시행 2022. 10. 20.] [법률 제18479호, 2021. 10. 19., 일부개정]이다.
- 안 된 것: law.go.kr DRF lawService.do(OC 미등록이라 "사용자 정보 검증에 실패"), lsInfoP.do(JS 껍데기).

확인한 제2조(정의) 현행 문언, 10개 호: 1 전자문서, 2 전자서명(가. 서명자의 신원, 나. 서명자가 해당 전자문서에 서명하였다는 사실을 나타내는 데 이용하려고 전자문서에 첨부되거나 논리적으로 결합된 전자적 형태의 정보), 3 전자서명생성정보(전자서명을 생성하기 위하여 이용하는 전자적 정보), 4 전자서명수단, 5 전자서명인증(전자서명생성정보가 가입자에게 유일하게 속한다는 사실을 확인하고 이를 증명하는 행위), 6 인증서, 7 전자서명인증업무, 8 전자서명인증사업자, 9 가입자, 10 이용자. **전자서명검증정보는 없다.**
같은 본문에서 q23 해설 속 다른 서술도 대조했다. 제3조 제1항(효력 부인 금지), 제6조 제2항(특정 수단만 쓰게 제한 금지), 제8조~제10조(평가기관 평가 → 인정기관 KISA 인정, 인정은 선택), 제19조(생성정보 도용·누설 금지, 인정받은 사업자 인증서의 부정 발급·양도·대여 금지), 제24조(제19조 제1항·제2항 제1호 위반 시 3년 이하 징역 또는 3천만원 이하 벌금)가 모두 맞는다.

판정: s31 문제편 q23(550·552줄)은 P6 앞 단계에서 이미 현행법에 맞게 고쳐져 있었다. "구법은 이를 전자서명검증정보라 불렀고, 현행법 정의에는 전자서명생성정보만 남아 있다"도 맞는다. 정답 ④는 그대로 유효하다.
고친 것: 552줄 끝 문장 하나. 제19조 제2항이 "운영기준 준수사실의 인정을 받은 전자서명인증사업자가 발급하는 인증서"로 대상을 한정하므로 그 한정을 넣고 조 번호를 붙였다.
- pilgi/vol2-concepts/s31-it-security-laws-problems.html:552 "…타인 명의로 인증서를 발급받는 행위를 금지한다(위반 시 …)" → "…운영기준 준수사실의 인정을 받은 사업자의 인증서를 거짓 등 부정한 방법으로 타인 명의로 발급받는 행위를 금지한다(제19조, 위반 시 3년 이하 징역 또는 3천만원 이하 벌금, 제24조)."

다른 장: `grep -rn 전자서명검증정보 pilgi silgi`에서 나온 것은 s31 문제편 550줄(구법 설명이라 맞음) 하나다. s06 개념 1782, s31 개념 920, k21 개념 959의 정의 표도 제2조 문언과 맞아 고치지 않았다. 공인전자서명·공인인증서는 모두 개정 전 제도를 설명하는 문맥이다.
GLOSSARY 전자서명생성정보 행(제2조 제3호, 구법 검증정보 삭제 설명)도 맞아 그대로 두었다.

## 2. 디지털 증거의 "취약성" 표기

열람한 출처
- 웹 검색 "디지털 증거 특성 매체독립성 비가시성 취약성 대량성 …"의 결과 요약(국내 논문 목차와 초록): https://koreascience.kr/article/JAKO202223540273189.pdf , https://koreascience.kr/article/JAKO201712835099892.pdf , https://s-space.snu.ac.kr/bitstream/10371/133287/1/000000136282.pdf , https://core.ac.uk/download/300157992.pdf — 특성 목록은 매체독립성, 비가시성(비가독성), 취약성(변개 용이성), 대량성, 전문성, 네트워크 관련성이다.
- 보안뉴스 국과수 연구사 기사 https://m.boannews.com/html/detail.html?idx=134540 (검색 결과 요약) — "삭제 및 위·변조, 전송이 용이한 취약성".
- 영문 대응어: 국내 문헌은 원어를 거의 적지 않는다. 영어권 포렌식 문헌의 "fragile/fragility of digital evidence" 관용을 따라 Fragility로 했다(기억 근거, 공식 대역 없음).

결정: 국내 문헌과 시험은 이 특성을 "취약성"이라 부른다. 그런데 이 책의 GLOSSARY에서 취약성은 취약점(Vulnerability)의 이칭이고, CC 한글판도 Vulnerability를 취약성으로 쓴다. 그래서 주표기는 **변조 용이성(Fragility)**으로 하고, 시험 용어인 "취약성"은 괄호 안에 덧붙인다.
- `취약성(디지털 증거)` 한정 행도 시험해 보았다. 이 행을 두면 s26·s27·s29·k20의 취약성(Vulnerability) 발생마다 "보류"가 새로 생겨 버렸다.
- GLOSSARY 새 행의 이칭 칸은 비웠다. 취약성을 이칭으로 넣으면 취약점 문맥의 취약성까지 옛 표기로 잡힌다.

GLOSSARY.tsv
- 2094 신규: `변조 용이성 | Fragility | | | 디지털 증거가 흔적 없이 쉽게 바뀌거나 지워진다는 특성. 국내 문헌·시험은 흔히 "취약성"이라 부르나 … 이 책은 변조 용이성을 주표기로 하고 취약성은 괄호로 덧붙인다 … | s28`
- 289 취약점 행의 원어풀이를 채웠다. CC 한글판은 취약성으로 쓴다(AVA 취약성 평가)는 점과, 디지털 증거의 변조 용이성(Fragility, 흔히 취약성)과 다른 말이라는 점이다. 이칭 칸(취약성)은 그대로 두었다.

원고
- pilgi/vol2-concepts/s28-bcp-incident-concept.html:1044 표 머리 "취약성(변조 용이성)" → "변조 용이성(Fragility)". 뜻 칸에 "(국내 문헌과 시험은 흔히 취약성이라 부르며, 시스템의 약점인 취약점과는 다른 말이다)"를 더했다.
- pilgi/vol2-concepts/s28-bcp-incident-problems.html:619 q27 선지 ② "취약성:" → "변조 용이성(취약성):". 정답 ③은 바뀌지 않는다.
- 같은 파일 631: "취약성(변조 용이성)" → "변조 용이성(Fragility, 흔히 취약성이라 부른다)", "예를 들어 취약성은" → "예를 들어 변조 용이성은".
- pilgi/vol1-summary/s28-bcp-incident.html:265 "취약성 →" → "변조 용이성(Fragility, 흔히 취약성) →".
- silgi(k18, k20 포함)에서 디지털 증거 특성으로 취약성을 쓴 곳은 없었다. k20:160의 취약성은 Vulnerability 뜻이라 손대지 않았다.

## 3. CC 보증 클래스 ACE·AVA 표기

열람한 출처
- IT보안인증사무국 자료실 https://itscc.kr/bbs/listC.do → 게시물 "정보보호시스템 공통평가기준(CC/CEM 2022 Errata V1.2, 한글판 수정본)"(2026-02-13). 첨부 https://itscc.kr/file/download.do?rFileId=BBS300000000059 (POST)에서 BBS137.zip을 받았다. 그 안의 `CC_2022_R1_3부-한글(260213)_정오표반영.pdf`와 `CC_2022_R1_1부-한글(260213)_정오표반영.pdf`를 텍스트로 뽑아 대조했다.
  - 3부 목차: 7 클래스 APE: 보호프로파일(PP) 평가 / **8 클래스 ACE: 보호프로파일 합성 평가** / 9 ASE: 보안목표명세서(ST) 평가 / 10 ADV: 개발 / 11 AGD: 설명서 / 12 ALC: 생명주기 지원 / 13 ATE: 시험 / **14 AVA: 취약성 평가** / 15 ACO: 합성
  - 본문: "보호프로파일 합성 평가(ACE, Protection Profile Configuration Evaluation)", "취약성 평가(AVA, Vulnerability assessment)", "12.6 결함 교정(ALC_FLR)"(GLOSSARY 결함 교정 행 확인됨)
  - 1부: PP-Configuration은 "PP-합성"으로 옮긴다.
- CC v3.1 R5 Part 3 영문 https://www.commoncriteriaportal.org/files/ccfiles/CCPART3V3.1R5.pdf — "11 Class ACE: Protection Profile Configuration evaluation"이 있다. 원고의 "CC 3.1 R5와 CC:2022에는 … ACE 클래스도 있다"가 맞다.
- 참고: 정보보호학회지 31권 4호(2021) "CC 평가‧인증 기술 ISO/IEC 국제 표준화 동향" https://koreascience.kr/article/JAKO202125761251598.pdf — "ACE(보호프로파일합성평가)", AVA_VAN(취약성 평가).

결정
- 공식 한글명은 "보호프로파일 합성 평가"다. 띄어쓰기는 이 책의 `보호 프로파일` 행에 맞춰 표제어를 **보호 프로파일 합성 평가**로 하고, 약어 ACE의 별도 행(동음이의)으로 넣었다. 기존 `ACE`(Access Control Entry) 행은 그대로 두었다(PAC·SPN 분리와 같은 방식). 과제 문안의 "구성 평가"는 공식 번역이 아니어서 이칭으로만 남겼다.
- AVA는 공식 번역 그대로 **취약성 평가**(Vulnerability Assessment)로 하고 새 행을 만들었다. s29의 "취약성 분석"(AVA_VAN 문맥)도 CC 한글판 용어라 바꾸지 않았다.

GLOSSARY.tsv
- 2123 신규: `보호 프로파일 합성 평가 | Protection Profile Configuration Evaluation | ACE | 보호 프로파일 구성 평가, PP 구성 평가 | CC 보증 클래스. 여러 PP와 PP-모듈을 묶은 PP-합성(PP-Configuration)이 완전하고 일관한지 평가 … 합성(ACO) 클래스와 다르고, 접근통제 항목 ACE와 약어만 같다(별도 행) | s29`
- 2124 신규: `취약성 평가 | Vulnerability Assessment | AVA | | CC 보증 클래스 … (AVA_VAN). CC 한글판 명칭 | s29`
- 1164 ACE(Access Control Entry) 행 원어풀이 끝에 "CC 보증 클래스 ACE(보호 프로파일 합성 평가)와 약어만 같다(별도 행)"를 더했다.

원고
- pilgi/vol2-concepts/s29-certification-concept.html:921 `<td>취약성 평가</td>` → `<td>취약성 평가(Vulnerability Assessment)</td>`
- 같은 파일 925: "PP 구성(PP Configuration)을 평가하는 ACE 클래스" → "여러 PP와 PP-모듈을 묶은 PP-합성(PP-Configuration)을 평가하는 <strong>보호 프로파일 합성 평가</strong>(Protection Profile Configuration Evaluation) 클래스도 있다. 약어는 ACE로, 윈도우 ACL의 ACE(Access Control Entry)와 약어만 같다. 이름은 IT보안인증사무국이 배포하는 CC:2022 한글판을 따랐다. 이름에 "합성"이 들어가지만 이미 평가된 TOE를 조합하는 ACO(합성)와는 다른 클래스다." 뒤 문장(수험서는 보통 8개로 정리…)은 그대로다.
- s29 문제편 487("보증 클래스 AVA, 취약성 평가")과 vol1 s29:165("AVA 취약성 평가")는 이미 공식명과 같아 고치지 않았다. 다른 장에서 CC 클래스 ACE를 쓴 곳은 없다. s14·k01·k09·k99의 ACE는 모두 Access Control Entry다.

## 검사
- 바뀐 HTML 6개(s28 개념·문제·요약, s29 개념, s31 문제, 그리고 대조용 s29 요약): html.parser 태그 짝 오류 0, 닫히지 않은 태그 0, SVG XML 파싱 실패 0
- GLOSSARY.tsv: 2172줄, 모두 6열, 표제어 중복 0
- check_terms, 파일별 작업 전→후(누락/옛표기/보류/비괄호):
  - s28 개념 1/6/1/7 → 1/6/1/7
  - s28 문제 0/6/1/0 → 0/4/1/0
  - s28 요약 0/1/4/1 → 0/0/4/1
  - s29 개념 5/7/2/3 → 4/6/2/3. ACE 누락 해소. 남은 취약성 6회는 CC 공식 용어 "취약성 분석" 등으로, 원래 있던 것이다.
  - s29 요약 0/1/0/1 → 0/0/0/1
  - s29 문제·s31 문제: 변화 없음
- `--parens`·`--splits`: 바뀐 파일 모두 작업 전과 같음(새 문제 0)
- 전체 실행 합계(같은 원고, GLOSSARY 전→후): 65/105/90/58 → 65/103/90/57. k09:586의 ACE 비괄호 1건이 빠졌다. ACE 약어가 두 행이 되어 보류 규칙으로 넘어간 것이고, 원문은 "(ACE, Access Control Entry)"라 원래 오탐이었다.

확인 필요: Fragility는 국내 공식 대역이 없다(영어권 관용, 기억 근거).
