상태: 완료

# 교차 정정(k17 검수 근거) — fix 보고서

근거: book/reports/k17-review.md 5절(필기 s17 정정 3건), 오류 1번 "같은 사실이 걸린 다른 장"(Nikto UA), 부정확 K03 항목.
완료 지점: 전부 반영, 남은 일 없음.

## 지적별 반영 결과

| 지적 | 파일·위치 | 반영 |
|---|---|---|
| s17 ReadOnly "모두 본다"(오류) | pilgi/vol2-concepts/s17-logs-audit-tools-concept.html 1208행 | 수정안대로 "권한·소유자·inode·크기·수정 시각(mtime)·CRC-32·MD5를 본다(ctime·atime·SHA는 빠져 있다)". CRC 첫 등장이라 원어 병기. |
| s17 Tripwire SHA-2 속성(오류) | 같은 파일 1211행 | 속성 글자 "M·S(MD5·SHA)" → "C·M·S·H(CRC-32·MD5·SHA-1·Haval 해시)", "SHA-2 계열을 함께 고른다" 삭제 → "둘 이상 함께 고른다. S는 SHA-1이고 Tripwire에는 SHA-2 속성이 없으므로 SHA-256·SHA-512는 AIDE 같은 도구". SHA-1·AIDE 원어 병기(check_terms 누락 해소). |
| s17 chkproc 문구(부정확) | 같은 파일 1365행 | `1 process hidden for ps command` → `You have     1 process hidden for ps command`. 검수 수정안의 둘째 줄(`chkproc: Warning: Possible LKM Trojan installed`)은 검수자가 "기억 근거"로 둔 옛 판 문구라 넣지 않음. |
| s17 Nikto UA | 같은 파일 1441~1442행, 그림 17-30 뒤 | 판 숫자 2.5.0 → 2.1.6. 그림 뒤에 문단 추가: 2.1.x까지의 기본값, 2.5.0부터는 브라우저 문자열, 옵션으로 바꿀 수 있으니 대량 요청·404 연속으로 판정. SVG는 건드리지 않음(문구 "UA에 Nikto"는 2.1.6 로그와 맞음). |
| s17 요약본 | pilgi/vol1-summary/s17-logs-audit-tools.html 256행 | "UA에 Nikto·sqlmap" → "UA에 sqlmap·Nikto(2.1.x까지. 2.5.0은 브라우저 문자열)". |
| s17 문제편 | s17-logs-audit-tools-problems.html 586행 | 검수 판정대로 유지("대부분의 속성"). Nikto UA 문항 없음. 정답·분포 변화 없음. |
| s23 Nikto UA | pilgi/vol2-concepts/s23-web-security-concept.html 1689~1693행 + 해설 li | 5줄 판 숫자 → 2.1.6. 해설에 "2.1.x까지 기본값, 2.5.0부터 브라우저 문자열, 이름이 없어도 요청 속도·404 비율로 판단" 추가. s23 문제편에 Nikto UA 문항 없음. |
| k12 Nikto UA | silgi/concepts/k12-web-server-sec.html 1270행, 1278행 해설 | 1270행 → 2.1.6. ⑥ 해설 "Nikto는 기본 UA 끝에 (Test:…)" → "Nikto 2.1.x는", 끝에 "2.5.0부터 기본값이 브라우저(Chrome) 문자열이고 옛 형식은 nikto.conf 예시로만 남음, ②·③의 404 수·분당 요청 수로 판정" 추가. |
| K03 chkrootkit 출력(부정확) | silgi/concepts/k03-system-hacking.html 1136~1137행, 1143행 | 명령은 `chkrootkit | grep INFECTED` 유지, 출력 줄을 60칸 정렬 형식으로(INFECTED 앞 공백). "nothing found" → "not found". 해설에 "일반 모드는 60칸 정렬, -q 모드에서는 공백 없이 붙어 나온다" 한 문장 추가. |

## 검사 결과
- 5개 파일 태그 짝·id 중복 이상 없음. SVG 변경 없음(렌더 불필요).
- check_terms.py(기본·--parens·--splits): 수정 전후 비교, 새 문제 없음(s17 새 누락 3건은 병기로 해소. 남은 "보류 1"은 기존 항목).
- 문제 정답·분포·정답표 변경 없음.

## 확인 필요
- 옛 판 chkrootkit lkm 둘째 줄 문구(검수자 기억 근거) — 원고에 넣지 않음.

## GLOSSARY 추가 후보
- 없음(CRC·SHA-1·AIDE는 GLOSSARY에 있음).

## 다음 사람에게
- k17 파일은 손대지 않음(다른 에이전트 담당). s17 1179행 "해시를 SHA-2 계열로 바꾸는 이유"는 Tripwire 한정 서술이 아니라 일반론이라 그대로 둠.
