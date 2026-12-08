상태: 완료

# 최종 QA 반영 — 실기 k01~k10 (section-author, fix)

입력: book/reports/final-qa-silgi.md
담당 파일: book/silgi/concepts/k01~k10, book/silgi/problems/k01~k10 (20개)
완료 지점: 전부(1~5)
임시 파일: /tmp/claude-1000/final-fix-k1/ (toc.py, edits.py, ctx.py, where.py, tags.py, terms0.txt)

## 1. 문제편 형식

| 항목 | 반영 |
|---|---|
| nav.toc 없음 (k01·k02·k09) | 세 파일 lead 단락 뒤에 k03과 같은 형식의 `<nav class="toc">`(순서: 단답형·서술형·실무형·빠른 정답표)를 넣고 h2에 id p1~p4를 붙였다. id 중복 0 |
| k09 머리 | "실기편 문제 · PART 2 네트워크 · K09" → "실기편 · PART 2 네트워크 · K09" |
| 정답 상자 라벨 | `ans-key`는 k01~k10 모두 이미 "모범답안"이었다. `<summary>정답과 해설</summary>`를 k01·k02·k04·k05·k07·k09·k10에서 "모범답안과 해설"로 바꿔 k01~k10 전부 "모범답안과 해설"(306개)로 맞췄다. 단답 포함 ans-key 라벨도 306개 모두 "모범답안"(조정자 지시와 같은 문구) |

## 2. 원어 병기 누락 (보고서 목록 중 담당 파일)

| 파일·위치 | 판정 | 반영 |
|---|---|---|
| k01 개념 13 LAN | 오탐(NTLM의 "NT LAN Manager" 안) | 유지 |
| k01 개념 67 관리자 승인 모드 | 실제 누락(정책명 「」 안) | 「…관리자 승인 모드」(User Account Control: Admin Approval Mode for the Built-in Administrator account) — 영문 정책 이름 병기 |
| k03 개념 488·문제 454 BIND | 오탐(BIND_NOW 동적 태그) | 유지 |
| k04 개념 1119 SSL | 실제 누락(파일 유일 등장) | FTPS(FTP over SSL/TLS, SSL은 Secure Sockets Layer, TLS는 Transport Layer Security) |
| k05 개념 536 CVE | 실제 누락 | PrintNightmare(CVE-2021-34527, CVE는 Common Vulnerabilities and Exposures의 공개 취약점 식별 번호) |
| k05 개념 878 LAN | 오탐(NT LAN Manager) | 유지 |
| k08 개념 693 지시자 | 실제 누락 | "설정 줄의 지시자(Directive)마다 …" |
| k08 개념 926 SCSV | 실제 누락 | (TLS_FALLBACK_SCSV, SCSV는 Signaling Cipher Suite Value) |
| k10 개념 15 주요정보통신기반시설·취약점 | 실제 누락(가이드 제목 「」 안만 있음) | 제목 뒤에 "주요정보통신기반시설(CII, Critical Information Infrastructure)을 점검할 때 항목마다 취약점(Vulnerability)의 양호·취약 판단 기준을 정한 문서다." 추가. check_terms는 제목 속 "취약점"을 첫 등장으로 세어 계속 1건 표시(공식 제목이라 유지) |
| k10 개념 101 SSH·SSL | 실제 누락(대괄호 안이라 병기 불가) | 문장을 풀어 "FTP는 SSH(Secure Shell) 위의 SFTP(…)나 SSL(Secure Sockets Layer)·TLS(Transport Layer Security) 위의 FTPS(…)로, HTTP는 HTTPS(…)로, SNMP는 SNMPv3 authPriv로, DNS 질의 전송은 DoT(…)·DoH(…)로 바꾼다"로 고침 |
| k10 개념 1008 지시자 | 실제 누락 | 편의 지시자(Directive) |
| k10 개념 1260 LAN | VLAN(Virtual LAN) 펼침 안의 약어 | VLAN(Virtual LAN, LAN은 Local Area Network) |
| k01 문제 109 ACE | 모범답안 줄. 같은 문항 "관련 개념"에 ACE(Access Control Entry, 접근통제 항목) 이미 있음 | 유지(원어는 해설에) |
| k03 문제 128 RELRO | 모범답안 줄. 바로 아래 해설에 RELRO(Relocation Read-Only) 있음 | 유지 |
| k04 문제 37 지시자 | 채점 기준(해설 쪽) | (1) 2점(지시자[Directive] 1.5점, …) — 괄호 안이라 대괄호 |
| k04 문제 656 SSL | 채점·해설 표 | FTPS(FTP over SSL/TLS, SSL은 Secure Sockets Layer) |
| k05 문제 13 취약점 | 오탐(같은 lead 문장에 취약점(Vulnerability) 이미 있음, 첫 등장이 가이드 제목 안) | 유지 |
| k05 문제 136 LAN | 오탐(NT LAN Manager) | 유지 |
| k05 문제 218 CVE | 해설 | CVE-2021-36934(CVE는 Common Vulnerabilities and Exposures의 공개 취약점 식별 번호) |
| k10 문제 13 주요정보통신기반시설·취약점 | lead(문제 문장 아님) | "이 가이드는 주요정보통신기반시설(CII, …)을 점검할 때 취약점(Vulnerability)마다 양호·취약 판단 기준을 정한다." 추가. 같은 줄 `&` → `&amp;` |
| k10 문제 146 지시자 | 채점 기준 | 지시자(Directive) |
| k10 문제 296 ARP | 해설(DAI 펼침 안) | DAI(Dynamic ARP Inspection, ARP는 Address Resolution Protocol) |
| k10 문제 542 SSH | 모범답안 대응 목록(인정 답안 아님) | SFTP(SSH File Transfer Protocol, SSH는 Secure Shell) |
| k10 문제 626 LAN | 채점 기준 | VLAN(Virtual LAN, LAN은 Local Area Network) |

실제 반영 15곳(개념 9, 문제 7 — k10 개념 15·문제 13은 두 용어를 한 문장으로). 오탐·의도 유지 9곳.

## 3. 옛 표기

| 위치 | 반영 |
|---|---|
| k08 개념 968·1121·1161 "발급자" | 발행자로. 첫 등장 968에 발행자(Issuer) 병기 |
| k08 문제 207 "발급자" | 발행자(Issuer)로(치환 후 파일 첫 등장이라 병기) |
| k05 개념 1170 "디지털 서명" | 유지 — 윈도우 보안 옵션 공식 이름(「도메인 구성원: 보안 채널 데이터를 디지털 암호화 또는 서명」) |
| k04 개념 1121·문제 662, k10 개념 704 "접근 제어" | 유지 — KISA 항목명 "U-56 FTP 서비스 접근 제어 설정" |
| k10 개념 1034 "접근 제어" | 유지 — KISA U-61 판단 기준 칸 원문 |
| k03 문제 81·240, k10 문제 36 | 유지 — 인정 답안 줄 |

## 4. k01 문제편 괄호 겹침 (q26 채점 기준)
"조치 명령 7점(① 2점, ② 3점(계정 비활성화와 그룹 제거 두 명령), ③ 2점)" → "조치 명령 7점(① 2점, ② 계정 비활성화와 그룹 제거 두 명령 3점, ③ 2점)". 점수 변화 없음.

## 5. 문항 수 (639 vs 642)
`<section class="q">`·`q-no`·`<details class="ans">`를 21개 문제편에서 셌다: 셋 다 **642**.
k01 28, k02 32, k03 30, k04 30, k05 30, k06 31, k07 32, k08 32, k09 30, k10 31, k11 30, k12 31, k13 30, k14 30, k15 30, k16 30, k17 30, k18 30, k19 31, k20 33, k21 31.
차이 원인: 최종 QA 보고서의 장별 표 값은 위와 모두 같고 표를 더하면 642다. "합계 639"는 합산 오기다(문항이 빠지거나 바뀐 것 아님). k01~k10 유형 수(단/서/실)도 QA 표와 일치.

## 검사 결과 (담당 20개 파일)
- 태그 짝(html.parser): 위반 0, id 중복 0.
- check_terms --parens: 잇댐 0·겹침 0(수식·빈칸 예외 잇댐 12·겹침 7은 규칙 예외, 변화 없음).
- check_terms --splits: 0.
- check_terms 기본: 누락 28 → 9. 남은 9건은 모두 위 2절 오탐·의도 유지(LAN 3[NT LAN Manager], BIND 2[BIND_NOW], 취약점 3[가이드 제목 안, 같은 문장에 병기 있음], ACE 1·RELRO 1[모범답안 줄, 해설에 병기]) — 실제 10건 표시 중 k01 문제 ACE 포함. 옛 표기 남은 것은 3절의 공식 항목명·인정 답안.
- 그림은 고치지 않아 렌더 생략.

상태: 완료
담당 파일: book/silgi/concepts/k01~k10, book/silgi/problems/k01~k10
한 일: nav.toc 3개 추가(k01·k02·k09), k09 머리 통일, summary 라벨 "모범답안과 해설"로 7개 파일 213곳, 원어 병기 15곳, 발급자→발행자 4곳, 괄호 겹침 1곳, 문항 수 642 확인(639는 QA 합산 오기)
검사 결과: 태그 짝 0, id 중복 0, --parens 잇댐·겹침 0, --splits 0, 기본 누락 9(전부 오탐·의도 유지)
확인 필요: 없음
다음 사람에게: check_terms가 「…기술적 취약점…」 같은 공식 제목 속 용어와 "NT LAN Manager"·"BIND_NOW" 속 약어를 첫 등장으로 세므로, 이 9건은 다시 고치지 않아도 된다. 작업 중 git diff에 다른 에이전트의 k11~k21·필기 변경이 함께 보였다(내 담당 아님).

## GLOSSARY 추가 후보
없음.
