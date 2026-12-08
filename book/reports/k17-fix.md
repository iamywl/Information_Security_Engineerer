상태: 완료
담당 파일: book/silgi/concepts/k17-check-tools.html (C), book/silgi/problems/k17-check-tools-problems.html (P)
입력: book/reports/k17-review.md(오류 4·부정확 6(+K03 1)·보완 5·의견 4), book/reports/k17-qa.md(위반 0)

## 완료 지점
- 전 지적 반영, 검사 완료. 남은 일 없음.

## 지적별 반영 결과

| 구분 | 지적 | 반영 |
|---|---|---|
| 오류 1 | Nikto 2.5.0 기본 User-Agent | C 3절: "2.1.x까지는 기본 User-Agent에 자기 이름도 넣었다", 로그 4줄 판을 `Nikto/2.1.6`으로(10절 웹 로그는 이미 2.1.6). 해설에 "2.1.x까지 기본값, 2.5.0부터 기본은 브라우저(Chrome) 문자열이고 옛 형식은 nikto.conf USERAGENT 예시로만 남음, -useragent로도 바꿈 → 대량 요청·404 다수로 판정" 추가. 답안 골격 ②를 "대량 요청, 404 다수, (옛 판·옛 설정이면) UA의 Nikto 문자열"로. 11절 요약 "옛 판(2.1.x)은 User-Agent에 Nikto(2.5.0 기본은 브라우저 문자열)". P에는 UA 언급 없음. |
| 오류 2 | Tripwire 보고 수준 3/4 혼동 | 수준 4 형식을 유지하고 서술을 고침. C 명령 9행 `twprint --print-report -t 4`, `-t` 설명에 "(0 한 줄, 1 파싱용, 2 요약, 3 간결, 4 전체), REPORTLEVEL 기본 3". 보고서 뒤 문장을 "수준 4 기준… 기본값 수준 3은 Object Summary 생략, Object Detail에 * 줄만, 그 경우 Modify Time 줄이 없다는 것이 곧 mtime이 같다는 뜻"으로. 그림 K17-12 캡션에 "(보고 수준 4 기준. 기본값 수준 3에는 Object Summary가 없다)". P26 지문에 "(보고 수준 4로 출력)". |
| 오류 3 | rkhunter ALLOW_SSH_PROT_V1 | C 설정 `ALLOW_SSH_PROT_V1=2`로. 해설에 "0 불허, 1 허용, 2 Protocol 줄이 없어도 경고 안 함, 데비안 기본 2 → [ Not set ], 0이고 Protocol 줄 없으면 [ Warning ]". 결과 해설 목록에 Not set 줄 설명 1항 추가. |
| 오류 4 | 문제 27 LOG 그룹 | P27 (3) 첫 항을 `LOG = p+u+g+n+i+ftype+growing+s+sha256`으로, 해시가 있어야 growing의 앞부분 해시 비교가 일어난다는 괄호 설명 추가. 채점 기준 불변. |
| 부정확 1 | Object Detail 줄 순서 | C·P26 모두 `Inode Number`를 Object Type 바로 아래로. |
| 부정확 2 | Tripwire 종료 코드 | C "추가 1, 삭제 2, 변경 4를 더한 값, 8은 오류(man의 2 'modified'는 소스 정의와 다름), AIDE와 같은 방식". |
| 부정확 3 | Nikto 2.5.0 TRACE 문구 | C 결과 예·P28 지문 모두 `HTTP TRACE method is active which suggests the host is vulnerable to XST.` |
| 부정확 4 | 41028 위험도 CVSS 판 | C CSV 해설 2행에 "CVSS v2 7.5(High), v3 5.9(Medium), 스캐너 기준 설정에 따라 다름(위 CSV는 v2 기준 예)". 표·그림 K17-4는 유지. P30 해설에 같은 내용 + "우선순위 근거는 실제 확인 여부". |
| 부정확 5 | C AIDE LOG 정의·해설 | C 설정 `LOG = …+growing+s+sha256`, 해설 "시각" 삭제하고 "해시 비교는 그룹에 해시 속성이 있을 때만, s+growing만이면 중간 변경 못 잡음" 추가. |
| 부정확 6 | 문제 05 (2)의 i | 모범답안 예시에서 i를 빼고 "i는 새 파일로 바꿔치기한 경우에만 근거" 한정. 해설에 제자리 수정 시 inode 유지 한 문장. 빠른 정답표 "inode" → "블록 수". |
| 부정확 7 | K03 chkrootkit 출력 | 담당 밖(K03). 반영 안 함 — K03 담당 몫. |
| 보완 1 | CVSS 등급 v3 기준 | C 위험도 문단에 "(CVSS v3 이상 기준. v2 기준이면 Critical 10.0뿐, High 7.0~9.9)". P17 지문에 "CVSS v3 기준", 해설에 v2면 9.1이 High라는 설명. 정답 불변. |
| 보완 2 | -Format json | C·P18 해설 형식 목록에 json. |
| 보완 3 | -Tuning d·e | C 표 아래 "2.5.0에는 d(웹 서비스)와 e(관리 콘솔) 범주가 더 있다". |
| 보완 4 | X-Content-Type-Options 뒷문장 | C 결과 예 10행에 뒷문장을 넣고, "10행처럼 설명 문장이 더 붙는 줄도 있다" 추가. |
| 보완 5 | rkhunter --rwo 화면 형식 | C 로그 예 앞에 `rkhunter --check --sk --rwo`와 `Warning: The file properties have changed:` / `         File: /usr/bin/ls` / `…` 형식 예 추가. |

## 의견 반영 판단
- Nmap 취약점 판정: 반영. "기본 기능으로는 … 판정하지 않는다(스크립트 엔진의 vuln 범주 스크립트를 따로 돌리면 일부 판정도 한다)".
- AIDE summarize_changes DEPRECATED: 반영 안 함(판을 0.18로 밝혔고 0.19 이후 형식 미확인).
- `-id admin:Adm1n!pw` 히스토리 확장: 반영. `-id 'admin:Adm1n#pw'`로.
- Solution "n/a" 미확인: 단정 피함. CSV 머리말을 "위험도·Solution 칸 값은 예시"로.

## 문제편 일관성
- 실기 문제편이라 번호 정답 분포 해당 없음. 문제 수 30(단답 18·서술 7·실무 5) 불변, 정답 바뀐 문제 없음(05 예시 한정, 17 지문 조건 추가, 26·28 지문 형식, 27 수정 줄). 빠른 정답표 05 갱신, 17·26·27 표 문구는 그대로 맞음.

## 검사 결과
- 태그 짝 오류 0, 미닫힘 0, id 중복 0. SVG 21개 XML 파싱 통과. SVG 본문은 고치지 않아(그림 K17-12는 캡션만) 렌더 재확인 불필요.
- check_terms: 누락 0·옛 표기 0·비괄호 0(보류 TLS 동형이의 2씩, 기존과 같음). --parens 0, --splits 0.

## 확인 필요
- Nikto 2.5.0 기본 UA가 Chrome 문자열이라는 것은 검수 보고서의 nikto.conf.default 근거 범위만 썼다(판별 차이 이상은 쓰지 않음).
- rkhunter `--rwo` 화면 출력에서 세부 줄(Current hash 등)이 함께 나오는지는 미확인 — 원고는 첫 두 줄과 "…"만 보이고 "뒷줄 생략"으로 둠.
- Nessus CSV Info "None"·Solution "n/a"(예시로 표시), RHEL changelog 줄 형식(예시) — 검수 보고서와 같음.

## 필기 정정 후보(고치지 않음)
- 검수 보고서 5절(s17 1209·1211·1365행)과 Nikto UA 판 숫자(k12 1270행, s17 1441~1442행, s23 1689~1693행) — 그대로 유효. K03 chkrootkit 출력(검수 부정확 7)도 K03 담당 몫.

## GLOSSARY 추가 후보
- 없음.

상태: 완료
담당 파일: 위 두 파일
한 일: 오류 4·부정확 6·보완 5 전부 반영(K03 1건은 담당 밖), 의견 4 중 3 반영(1 보류). 문제 05·17·26·27·28·30 수정, 정답표 1칸 갱신.
검사 결과: 태그·SVG·id 0 위반, check_terms 누락 0, --parens 0, --splits 0.
확인 필요: rkhunter --rwo 화면 세부 줄 여부, Nessus CSV 값(예시 처리).
다음 사람에게: Nikto UA 판 숫자 교차 정정은 k12·필기 s17·s23 담당에게. K03 chkrootkit 출력 정정도 별도.
