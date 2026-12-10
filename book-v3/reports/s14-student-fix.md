상태: 완료

# s14 학생 검토 반영 보고서

입력: reports/s14-student.md (19건)
완료 지점: 전 항목 반영, 검사 끝
담당 파일: pilgi/vol2-concepts/s14-windows-security-concept.html, pilgi/vol2-concepts/s14-windows-security-problems.html, pilgi/vol1-summary/s14-windows-security.html

## 지적별 반영 결과

| 번호 | 반영 | 내용 |
|---|---|---|
| 1 | 반영 | 3절 motive 바로 뒤에 `.key` "이 절에서 미리 쓰는 두 용어(자세히는 8절 링크)": SID·접근 토큰 한 줄 정의 |
| 2 | 반영 | 그림 14-15 캡션에 FVEK(Full Volume Encryption Key)·VMK(Volume Master Key) 풀이. manage-bde 설명 문단에 XTS-AES = 디스크 섹터용 AES 운용 모드(위치마다 다른 값을 섞음) 한 줄 |
| 3 | 반영 | 그림 14-13 캡션에 DDF(Data Decryption Field)·DRF(Data Recovery Field) 풀이 |
| 4 | 반영 | Pass the Hash 대책 표 칸에 LAPS(Local Administrator Password Solution), Credential Guard(가상화 기반 보안으로 NT 해시·Kerberos 티켓을 lsass 밖에 격리), Protected Users 풀이 |
| 5 | 반영 | 그림 14-18 캡션에 MSV1_0(로컬 로그온·NTLM 처리 모듈), 통합 인증(SSO, Single Sign-On) 풀이. 7절의 SSO는 "그림 14-18" 참조 |
| 6 | 반영 | 그림 14-24 캡션에 cifs/SRV01 = 서비스 주체 이름(SPN, Service Principal Name), 인증자(Authenticator) = 세션키로 암호화한 사용자 이름·시각(재전송 방지, SECTION 09) |
| 7 | 반영 | 그림 14-30 캡션에 "거부 전용" 의미(허용 판정에는 안 쓰고 거부 ACE에만 맞댐) |
| 8 | 반영 | 그림 14-2 문구를 "참조 모니터 조건(항상 호출·우회 불가·검증 가능)을 구현하려는 장치 — 검증 가능은 보장 안 됨(심화)"으로. 렌더 확인 |
| 9 | 반영 | 그림 14-15 보호기 다섯 화살표 끝점을 VMK 아래 변 x=290·325·360·395·430으로 분산. 렌더 확인, 화살촉 겹침 없음 |
| 10 | 반영 | LmCompatibilityLevel 표 1·2 의미 칸 채움. 표 아래에 "NTLMv2 응답 ≠ NTLMv2 세션 보안" 구분 문단과 "3 이상 양호, 5 최강" 범위 안내 |
| 11 | 반영 | 그림 14-34 캡션에 RPC(Remote Procedure Call)·끝점 매퍼, WINS(Windows Internet Name Service) 풀이(NetBIOS 바인딩 문단), COM(Component Object Model) 풀이(레지스트리 루트 키 표), IFEO(Image File Execution Options) 원어(자동 실행 표) |
| 12 | 반영 | 그림 14-37 캡션에 이름 있는 파이프(Named Pipe)와 samr(SAM 원격 조회 RPC 통로) 풀이 |
| 13 | 반영(정밀화) | 심화 "PAC 서명": 기본 서명은 둘(서버 서명 = 서비스 키, KDC 서명 = 서버 서명 값에 대해 krbtgt 키)로 명시하고, "2020년 이후 보안 업데이트로 KDC가 krbtgt 키로 만드는 티켓 서명·전체 PAC 서명이 더해졌으나 KDC만 확인 가능 → PAC 확인을 켜지 않는 한 실버 티켓 성격은 그대로"를 추가. MS-PAC 기준(PAC_SERVER_CHECKSUM·PAC_PRIVSVR_CHECKSUM, 이후 Ticket Signature·Full PAC Signature)과 일치하도록 썼다. 연도는 "2020년 이후"로만 적음 |
| 14 | 반영 | 문제 10 그림 14-P2의 A 상자 "lsass.exe" → "자격 증명 검증". 해설 첫 문장에 lsass.exe를 옮김. 렌더 확인. 정답 ③ 유지 |
| 15 | 반영 | 19: 오답 ① (가)ADMIN$ (나)AutoShareServer, ③ (가)IPC$ (나)AutoShareServer로 교체(키 위치·IPC$ 성격 이해 필요), 해설 갱신. 22: 지문 "로그온할 때마다" 추가, 오답 ① HKCU\…\Run, ② HKLM\…\RunOnce, ④ HKLM\SAM\SAM으로 교체, 해설 갱신. 23: ②를 "이름만 바꾸면 활성 상태로 남겨도 기준 충족"으로 바꾸고 해설에 RID 501 근거 추가. 정답 번호 모두 유지(④·③·②) |
| 16 | 반영 | 개념편 그림 14-34 캡션에 "직접 호스팅 = NetBIOS 없이 SMB를 TCP 445 위에서 바로 씀" 추가(문제 40 해설 용어와 연결) |
| 17 | 반영 | "보안 경계" 정의를 8절 motive 본문으로 옮기고 심화 끝의 중복 문장 삭제 |
| 18 | 반영 | 요약본 이벤트 ID 카드에 4732(로컬 그룹 구성원 추가)·4740(계정 잠김)·1102(보안 로그 지워짐) 추가 |
| 19 | 반영 | 요약본 NTLMv2 행에 LmCompatibilityLevel 3 이상(5 최강)·NoLMHash = 1, IPC$ 행에 RestrictAnonymous = 1(0 = 취약) |

좋았던 것(그림 14-7·14-8·14-9, 14-11, 14-27·14-28, secedit 줄별 판정·14-31, 14-43)은 손대지 않았다.

## 검사

- 태그 짝·SVG XML 파싱·id 중복: 세 파일 모두 오류 0 (개념 SVG 48, 문제 5, 요약 6)
- 렌더: 그림 14-2, 14-15, 14-P2 — 겹침 없음
- 정답 분포: ①~④ 각 7, 빠른 정답표 변경 없음
- check_terms: 개념편 누락 4→5. 늘어난 1건은 SPN 오탐(GLOSSARY의 SPN은 Substitution-Permutation Network). 나머지(LAN, DoS, WMI, 사용자 인증, NTLM 해시 옛 표기 등)는 기존부터 있던 것. 문제편·요약본은 기존과 같음
- --parens, --splits: 세 파일 0
- 요약본 크기: 25,984바이트(이전 25,657)

## 확인 필요

- PAC 추가 서명의 도입 시점: Ticket Signature(2020년 11월 업데이트, CVE-2020-17049 대응), Full PAC Signature(2022년 11월 업데이트, CVE-2022-37967 대응)로 알고 있으나 원문 대조를 못 했다. 원고에는 "2020년 이후"로만 적음 — 개념편 7절 심화 "PAC 서명과 티켓 위조"

## GLOSSARY 추가 후보

- 서비스 주체 이름	Service Principal Name	SPN	(약어가 SPN=Substitution-Permutation Network와 충돌 — check_terms 문맥 구분 필요)	s14
- 이름 있는 파이프	Named Pipe		s14
- LAPS	Local Administrator Password Solution	LAPS	s14
- Credential Guard (원어 그대로)	s14
- FVEK	Full Volume Encryption Key / VMK	Volume Master Key	s14
- DDF	Data Decryption Field / DRF	Data Recovery Field	s14
- WINS	Windows Internet Name Service / IFEO	Image File Execution Options / COM	Component Object Model / RPC	Remote Procedure Call	s14

## 다음 사람에게

남은 기존 check_terms 누락(LAN·DoS·WMI·사용자 인증, 옛 표기 "NTLM 해시" 줄 1269, 문제편 줄 360)은 이번 검토 범위 밖이라 그대로 두었다.
