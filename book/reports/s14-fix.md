# s14 윈도우 서버 보안: 검수 반영(fix)

상태: 완료
담당 파일: vol2-concepts/s14-windows-security-concept.html, vol2-concepts/s14-windows-security-problems.html, vol1-summary/s14-windows-security.html
입력: reports/s14-review.md(Opus 대체 검수), reports/s14-qa.md

## 완료 지점
- 개념편 완료(지적 1~19, 의견 1·4, .deep 7개, QA 잇댐 1건).
- 문제편 완료(11·12·20·21·25·30·31·34·35번 해설·지문, QA 겹침 1·비괄호 2).
- 요약본 완료(HKU, 최대 기간 0, 4672, NTLM 현행, LSA 보호, UAC 보안 경계, 마이크로커널·ALPC 캡션).
- 검사 완료. 남은 일 없음.

## 지적별 반영 결과

| # | 지적 | 반영 | 위치·내용 |
|---|---|---|---|
| 1 | 4672 감사 범주 오류 | 반영 | C 감사 정책 표: 로그온 이벤트 행에 4672 추가, 권한 사용 행을 4673·4674로. 표 아래 "4672 = 할당, 4673·4674 = 사용" 한 문단. P25 관련 개념, P34 (2) 모범답안에 범주 설명 추가. S 이벤트 ID 카드에 한 줄. P25 정답(③) 영향 없음 |
| 2 | HKU "모든 사용자" | 반영 | C 루트 키 표(로드된 하이브, 로그오프 사용자는 NTUSER.DAT), C 11절 시험 함정(정확한 표현 + 교재 관용 한 줄 추가), C 한눈에 정리 표. P20 ① 해설, P21 ① 선지·해설·관련 개념, P31 (다) 지문·해설. S 루트 키 표, 함정 10. P21·P31 정답 불변 |
| 3 | 그림 14-18 캡션 | 반영 | "토큰에는 패스워드도 해시도 없다. lsass는 SSO를 위해 NT 해시·Kerberos 키를 메모리에 남긴다 → 7절 표적" |
| 4 | 복잡성 요건 | 반영 | 다섯 범주 중 세 범주, 계정 이름·전체 이름 3자 이상 조각, 최소 길이는 별도 정책. "네 가지 중 세 가지"는 교재 관용임을 한 줄로 |
| 5 | P30 RID 빈칸 단정 | 반영 | 1000·1003·1004 부재, 로컬 그룹과 RID 공유, net localgroup·4726 확인으로 교체 |
| 6 | LPC → ALPC | 반영 | C 관리자 모듈 표, S 그림 2 캡션. 그림 안 "LPC" 글자는 교재 이름으로 유지 |
| 7 | WMIC 제거 | 반영 | C 8절 출력 해석에 "폐기 예정 공지 뒤 윈도우 11 24H2 이상에서 제거, 현행은 Get-LocalUser·Get-CimInstance". P30 지문 앞에 "구 버전 윈도우 서버" + 괄호 안내(의견 3 방식) |
| 8 | NTLM 현행 지위 | 반영 | C 6절 LAN Manager 인증 수준 뒤 한 문단(2024 폐기 예정, NTLMv1 24H2·서버 2025 제거, Negotiate 권고). C 12절 NTLM V1 로그 해석에 "서버 2022 이하의 예". P12 관련 개념, S Pass the Hash 상자 |
| 9 | 최대 암호 사용 기간 0 | 반영 | C 계정 정책 표 기준 칸(0, secedit -1 = 만료 없음 → 취약), C 9절 시험 함정 한 줄(.trap), C 한눈에 정리. P35 관련 개념. S 기준값 표 |
| 10 | 최근 암호 기억 기준값 | 부분 반영 | 지시에 따라 수치(4개)를 쓰지 않고 "권고 개수는 적용하는 점검 기준이 정한다"로. 표 아래 "주요정보통신기반시설 기술적 취약점 분석·평가 기준 같은 국내 점검 기준이 권고값을 정한다" 문단 |
| 11 | 잠금 기간·초기화 기준값 | 부분 반영 | 위와 같은 방식(60분 수치 미기재). secedit 30/30 해설에 "관계(초기화 ≤ 잠금 기간)는 맞고, 길이는 점검 기준 권고값과 비교해 판정" |
| 12 | UAC 보안 경계 아님 | 반영 | C UAC 동기 상자 마지막 문장 교체(보안 경계 아님, UAC 우회, 동의한 악성코드, 관리자 계정 일상 사용 금지). S UAC 카드 한 줄 |
| 13 | 마이크로커널 관용 | 반영 | C 1절 시험 함정 한 줄(혼합형 커널), P11 관련 개념, S 그림 2 캡션. 그림·문제 이름은 유지 |
| 14 | SMBv1 기본 미설치 | 반영 | C 10절 SMBv1 출력 해석 끝 |
| 15 | LSA 보호, NTLM 릴레이 | 반영 | C PtH 대책 표에 RunAsPPL 행. C 8절 SeDebugPrivilege 줄에 연결 문장. NTLM 릴레이·SMB 서명·EPA는 .deep(NTLMv2)에. S PtH 대응에 LSA 보호 |
| 16 | Everyone과 익명 로그온 | 반영 | C 잘 알려진 SID 표 Everyone 행(XP·2003부터 익명 제외, 9절 보안 옵션 연결) |
| 17 | NT 해시 = NTLM 해시 | 반영 | C NT 해시 그림 뒤 정의 문단("NTLM 해시라고도 부른다", 해시이자 응답 키 재료). P12 ③ 해설 |
| 18 | 국외 지침과의 관계 | 반영 | C 9절 복잡성 문단 뒤 한 문단(NIST SP 800-63B, SECTION 09 참조, 시험은 국내 기준) |
| 19 | Administrator 잠금 변경 | 반영 | C 잠금 정책 tip: 2022년 10월 보안 업데이트로 「관리자 계정 잠금 허용」 추가, 윈도우 11 22H2 이후 새 설치는 기본 켜짐. KB 번호는 쓰지 않음(확인 필요) |
| 의견1 | "최소 6자" | 반영 | 삭제(4번과 함께) |
| 의견2 | manage-bde XTS-AES 128 | 미반영 | 예시 출력이고 형식 단순화 표시가 이미 있음 |
| 의견3 | P30 wmic 유지 | 반영 | 지문 유지, "구 버전" 표기 + 현행 명령 안내 |
| 의견4 | SYSKEY | 반영 | 그림 14-19 캡션: syskey.exe는 윈도우 10 1709에서 제거, 부트 키 구조는 유지 |
| QA | 잇댐 "계정 잠금(Account Lockout)(…)" | 반영 | "계정 잠금(Account Lockout, 시도 횟수를 제한)" |
| QA | P 겹침 "패치 관리 시스템(…)" 괄호 안 | 반영 | 문장으로 분리 |
| QA | P 비괄호 RID·FEK | 반영 | "RID(Relative Identifier, 상대 식별자)", "FEK(File Encryption Key, 파일 암호화 키)" |
| QA | S 비괄호 레지스트리 | 반영 | 루트 키 표 머리 "레지스트리(Registry) 루트 키" |
| QA | P 무차별 대입 공격(Brute Force) | 반영 | GLOSSARY 원어 "Brute-force Attack"으로 통일 |

## .deep 7개 (검수 후보 6절 그대로)
1. 3절 SRM 접근 검사 알고리즘과 참조 모니터 조건(접근 마스크, 정규 순서, NULL DACL과 빈 DACL, 완전한 중재·변조 방지·검증 가능성 대응)
2. 4절 EFS 개인키와 DPAPI(재설정과 변경의 차이, 도메인 백업 키)
3. 4절 TPM 봉인과 TPM 단독 모드의 한계(PCR, 버스 엿보기, 콜드 부트, TPM+PIN)
4. 6절 LM 해시 탐색 공간(69^7 ≈ 7.4×10^12 ≈ 2^42.8, 두 조각 ≈ 1.5×10^13, 95^14 ≈ 4.9×10^27 ≈ 2^92; 직접 계산)
5. 6절 NTLMv2 응답 계산과 한계(NTOWFv2, NTProofStr, PtH, NTLM 릴레이, SMB 서명, EPA)
6. 7절 PAC 서명과 골든·실버 티켓, krbtgt 두 번 재설정
7. 8절 무결성 수준(MIC)과 UAC, 보안 경계

## 검사 결과
- 태그 짝 오류 0, 미닫힘 0, id 중복 0(세 파일).
- SVG 파싱: 개념편 48, 문제편 5, 요약본 6 모두 오류 0. SVG 본문은 고치지 않았다(캡션만 수정) → 렌더 재확인 생략.
- 문제편 42문제(필기 28 + 실기 14), 필기 정답 분포 ①7 ②7 ③7 ④7. 정답 번호 변경 0, 빠른 정답표 변경 불필요(31번 모범답안 불변).
- check_terms --parens: 세 파일 잇댐 0·겹침 0. --splits: 0.
- check_terms 누락 잔여(오탐·GLOSSARY 충돌): C LAN(줄 13, "LAN Manager"), DoS(줄 39, "MS-DOS"), 사용자 인증(줄 2914, 표 일반어), 보안 경계(줄 1750); P LAN(줄 335); S 사용자 인증(97), LAN(157), TCP(226, "TCP/IP"), 보안 경계(191).
- 보안 경계: GLOSSARY는 "보안 경계 = Security Perimeter"(s08)인데, 여기 쓰인 것은 Microsoft의 "security boundary"(넘으면 취약점으로 다루는 격리 경계)로 다른 개념이다. 원고에는 "보안 경계(Security Boundary)"로 썼다. GLOSSARY 판단 필요.
- .deep 7개(기준 3~8).

## 확인 필요
- 관리자 계정 잠금: 「관리자 계정 잠금 허용」 정책 도입 시점(2022년 10월 보안 업데이트)과 "윈도우 11 22H2 이후 새 설치 기본 켜짐" — C 9절 tip "잠금 정책의 부작용". 검수자도 기억 근거(KB5020282).
- SMBv1 기본 미설치 범위(윈도우 10 1709·윈도우 서버 2019 이후 새 설치) — C 10절 SMBv1 출력 해석. 검수자 기억 근거.
- Everyone에서 익명 로그온 기본 제외 시점(XP·서버 2003) — C 8절 잘 알려진 SID 표.
- syskey.exe 제거 버전(윈도우 10 1709) — C 그림 14-19 캡션.
- KISA 기준값: 원고의 기존 수치(최소 길이 8자 이상, 최대 기간 90일 이하, 최소 기간 1일 이상, 잠금 임계값 5 이하)는 그대로 두었다 — C 9절 계정 정책 표·시험 함정·한눈에 정리, P35, S 기준값 표. 현행 주요정보통신기반시설 기술적 취약점 분석·평가 기준과 대조 필요. 검수자가 제시한 "최근 암호 기억 4개 이상", "잠금 기간·초기화 60분 이상"은 수치를 쓰지 않았다.
- MIC 프로세스 객체의 읽기 상향 금지(No-Read-Up) 기본 적용 — C .deep "무결성 수준과 UAC". 기억 근거.
- DPAPI 도메인 백업 키로 재설정 뒤 마스터키 복구 — C .deep "EFS 개인키". 기억 근거.

## GLOSSARY 추가 후보
- NT 해시 / NT Hash / 이칭: NTLM 해시 / s14
- ALPC / Advanced Local Procedure Call / ALPC / s14 (LPC 행도 검토: Local Procedure Call)
- 혼합형 커널 / Hybrid Kernel / s14, 마이크로커널 / Microkernel / s14
- 보안 경계(Microsoft 의미) / Security Boundary / s14 — 기존 "보안 경계 = Security Perimeter"(s08)와 충돌. 별도 표제어(예: "보안 경계(격리)")나 비고 필요
- UAC 우회 / UAC Bypass / s14
- LSA 보호 / LSA Protection (RunAsPPL) / s14
- NTLM 릴레이 / NTLM Relay / s14
- 인증 확장 보호 / Extended Protection for Authentication / EPA / s14
- DPAPI / Data Protection API / DPAPI / s14
- 콜드 부트 공격 / Cold Boot Attack / s14
- 접근 마스크 / Access Mask / s14
- 골든 티켓 / Golden Ticket / s14, 실버 티켓 / Silver Ticket / s14
- UIPI / User Interface Privilege Isolation / UIPI / s14
- 무결성 수준 / Integrity Level / s14

## 다음 사람에게
- 정답·문제 수·분포는 바뀌지 않았다. 커밋 전 QA는 check_terms 누락 잔여(위 목록, 오탐)만 보면 된다.
- KISA 수치는 사용자가 현행 기준 원문을 주면 한 번에 대조할 것(개념편 9절 표, 13절, 한눈에 정리, P12 ④·P24·P35, 요약본 기준값 표).
