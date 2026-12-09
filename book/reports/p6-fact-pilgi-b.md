# P6 사실 확인 — pilgi-b (s09~s16)

상태: 완료
담당 파일: reports/p6-fact-pilgi-b.md (원고·GLOSSARY·PROGRESS는 손대지 않음)
완료 지점: s09~s16 수집 항목 60건 모두 판정
기준일: 2026-12-09

## 요약

| 장 | 항목 | 맞음 | 부분 | 틀림 | 확인 불가 |
|---|---|---|---|---|---|
| s09 | 8 | 8 | 0 | 0 | 0 |
| s10 | 5 | 0 | 0 | 0 | 5 |
| s11 | 6 | 6 | 0 | 0 | 0 |
| s12 | 9 | 7 | 0 | 0 | 2 |
| s13 | 6 | 4 | 0 | 0 | 2 |
| s14 | 9 | 7 | 1 | 0 | 1 |
| s15 | 9 | 7 | 1 | 0 | 1 |
| s16 | 8 | 5 | 0 | 0 | 3 |
| 계 | 60 | 44 | 2 | 0 | 14 |

- 틀림 0건. 문제 정답·채점이 바뀌는 항목 없음.
- 부분 2건: s15 pam_securetty(파일 없을 때 판정을 "버전에 따라 다름"으로 흐린 것 → 현행 소스는 허용), s14 SMBv1 기본 미설치 범위(에디션·클라이언트/서버 구분).
- 맞음 가운데 5건은 원고가 수치·호 번호를 흐려 쓴 것으로, 원문 확인 값을 "수정 지시(선택)"에 적었다.
- 확인 불가 14건은 1차 원문(유료 규격, 삭제된 KB, KISA PDF, MITRE 보고서)을 열지 못한 것이다. 모두 원고가 한정 표현으로 써서 지금 문구로 두어도 틀린 진술은 아니다.

판정 근거 표기: [man] = 이 머신(Ubuntu 24.04)의 man 페이지, [src] = 공개 소스, [RFC]/[MS]/[법] = 원문 열람.

## 항목 표

### s09 사용자 인증

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 09-1 | sshd MaxAuthTries 기본 6 | C 774 | 맞음 | [man] sshd_config(5) "The default is 6." |
| 09-2 | pam_faillock은 기본으로 root를 잠그지 않고 even_deny_root를 주어야 잠금 | C 751, P 1003·1056 | 맞음 | [man] faillock.conf(5) "even_deny_root: Root account can become locked as well as regular accounts." |
| 09-3 | CHAP 응답 = MD5(Identifier ‖ secret ‖ Challenge), Identifier 1바이트, 챌린지마다 변경 | C 2753·2827 | 맞음 | [RFC] 1994 §4.1 "one-way hash calculated over a stream of octets consisting of the Identifier, followed by the secret, followed by the Challenge Value", "Identifier field is one octet", "MUST be changed each time a Challenge is sent" |
| 09-4 | PAM optional = 그 유형 스택에 이 모듈 하나뿐일 때만 결과에 반영 | C 698 | 맞음 | [man] pam.conf(5) "only important if it is the only module in the stack associated with this service+type" |
| 09-5 | Kerberos 포트 88(UDP·TCP), 허용 오차 5분 | C 2846 | 맞음 | [RFC] 4120 §7.2.1·§7.2.2 "SHOULD listen for them on port 88 (decimal)". 5분은 §1.6 "typically on the order of 5 minutes"(규격 기본값이 아니라 통상값. 원고의 "기본 5분"은 AD·MIT 구현 기본값으로는 맞다) |
| 09-6 | AD는 기본으로 사전 인증을 요구 | C 2089 | 맞음 | [MS] UserAccountControl 문서: 일반 사용자 기본값 0x200(NORMAL_ACCOUNT)뿐이며 DONT_REQ_PREAUTH(0x400000)는 따로 켜야 하는 플래그 |
| 09-7 | 동기화 패스키처럼 서명 카운터를 항상 0으로 보내는 경우가 있다 | C 2684 | 맞음 | W3C WebAuthn L3 §6.1.1 "Authenticators that do not implement a signature counter leave the signCount ... constant at zero", RP는 둘 중 하나라도 0이 아닐 때만 비교. "동기화 패스키가 그런 예"라는 부분은 규격이 아니라 제조사 구현 사실(규격 문구로는 "카운터 미구현 인증 장치") |
| 09-8 | Argon2id는 첫 패스의 앞 절반을 Argon2i처럼, 나머지를 Argon2d처럼 | C 365 | 맞음 | [RFC] 9106 §1 "works as Argon2i for the first half of the first pass over the memory and as Argon2d for the rest", §3.4.1.3 |

참고: s09-review가 적은 "개인정보 보호법 시행령 제18조 제3호"는 현재 s09 원고에 문자열이 없다(grep 0건). 대상 없음으로 처리.

### s10 접근통제 보안 모델

| # | 항목 | 원고 위치 | 판정 | 근거·시도 |
|---|---|---|---|---|
| 10-1 | BLP 형식 규칙(접근 모드 e·r·a·w, 최대/현재 등급) | C 1009 | 확인 불가 | MITRE MTR-2997/ESD-TR-75-306 원문을 열지 못함. 원고는 "흔히 다음처럼 정리된다(문헌마다 다르다)"로 한정. 기억으로는 통용 정리와 일치 |
| 10-2 | 표준 이전 NIST 제안안의 "제약(Constrained) RBAC" 명칭 | C 661 | 확인 불가 | Sandhu·Ferraiolo·Kuhn(2000) PDF가 csrc.nist.gov 3개 경로에서 404/빈 응답. CSRC RBAC FAQ에는 이 명칭이 없다(INCITS 359 4구성 요소 Core/Hierarchical/SSD/DSD만 확인 — 이 부분은 맞음). 기억으로는 2000년 논문의 4단계가 Flat·Hierarchical·Constrained·Symmetric |
| 10-3 | 만리장성 원 논문은 상업 정책을 위한 강제적 통제로 제시 | C 1572 | 확인 불가 | Brewer·Nash(1989, IEEE S&P) 원문 미열람. 서지(제목 "The Chinese Wall security policy", 1989)만 2차 출처로 확인. 원고는 "소개된다"로 한정 |
| 10-4 | 직무 분리가 외부 일관성을 지킨다(클락-윌슨) | C 1347·1350 | 확인 불가 | Clark·Wilson(1987) 원문 미열람. 통용 해설과 일치 |
| 10-5 | 그레이엄-데닝·접근 행렬 모델이 BLP보다 앞선다 | C §7(연도는 쓰지 않음) | 확인 불가 | 원 논문 미열람. 원고에 연도·단정이 없어 수정 대상 아님 |

### s11 접근통제 보안위협·대응

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 11-1 | TCSEC C2부터 객체 재사용 방지 | C 1402, S 347 | 맞음 | DoD 5200.28-STD(CSRC 보관본 PDF) §2.2.1.2 Object Reuse가 C2에서 처음 나옴 |
| 11-2 | B2 저장 채널 분석, B3 타이밍 채널까지 | C 1195, P 539, S 349 | 맞음 | 같은 문서 §3.2.3.1.3(B2) "thorough search for covert storage channels", §3.3.3.1.3(B3) "thorough search for covert channels" |
| 11-3 | B2 신뢰 경로 | P 19번 | 맞음 | 같은 문서 §3.2.2.1.1 Trusted Path(B2에서 처음) |
| 11-4 | 은닉 채널 대역폭 기준(100bit/s 높음, 1bit/s 미만 수용) | 원고에 수치 없음 | 맞음(참고) | 같은 문서 §8 Covert Channel Guideline "exceeds a rate of one hundred (100) bits per second is considered high", "less than one (1) bit per second are acceptable". 원고에 넣어도 되는 확정 수치 |
| 11-5 | IPsec 재전송 방지 창 규칙(창 왼쪽·중복은 거부, 창 안의 새 번호는 수용) / syslog UDP 514, TLS 6514 | C 1077 / C 1603 | 맞음 | [RFC] 4303 §3.4.3(창 최소 32, 기본 64 권고), [RFC] 5426 §3.3 "well-known UDP port 514", [RFC] 5425 §4.1 "TCP port 6514 ... default port for syslog over TLS". 평문 TCP 514는 표준이 아니라 관례라는 원고 서술도 맞다(RFC 6587은 포트를 지정하지 않음 — 기억 근거) |
| 11-6 | 암호화 삭제는 조건이 맞으면 Purge 수준 / 레인보 테이블 이름 유래(열마다 다른 축소 함수 = 무지개) | C 1437 / C 251 | 맞음 | NIST SP 800-88r2(2025) §3.2 "purge sanitization technique known as cryptographic erase (CE)", "Under the correct conditions". 레인보 유래는 Oechslin(CRYPTO 2003) 원문을 열지 못했고(iacr·springer·epfl 모두 실패) 2차 출처(위키백과 "Rainbow table", 원 논문 인용)로만 확인 — 통설과 일치 |

참고: TEMPEST 병기 방식(코드명, 약어 아님)은 현재 원고가 이미 "무엇의 약어가 아니다"로 정리(C 1248). 사실 문제 없음.

### s12 보안 운영체제

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 12-1 | 참조 모니터 세 요건 원문 구절(tamperproof / always invoked / small enough to be subject to analysis and tests) | C 1360~ | 맞음 | TCSEC §6.1이 Anderson 보고서를 인용: "must be tamper proof", "must always be invoked", "small enough to be subject to analysis and tests, the completeness of which can be assured" |
| 12-2 | TCSEC 보안 커널 정의(mediate all accesses, be protected from modification, be verifiable as correct) | C 1360~ | 맞음 | TCSEC 용어집 Security Kernel 항 |
| 12-3 | PCR 0 펌웨어 / 4 부트 매니저 / 7 보안 부팅 정책(PK·KEK·db·dbx) | C 1501·1608, P 710, S 237 | 맞음 | [man] systemd-cryptenroll(1) PCR 표: 0 platform-code, 4 boot-loader-code, 7 secure-boot-policy "changes when UEFI SecureBoot mode is enabled/disabled, or firmware certificates (PK, KEK, db, dbx, ...) changes" |
| 12-4 | PCR 보통 24개 | C 1501 | 맞음 | 같은 표가 0~23 범위(16 debug, 23 application-support). TCG PFP 원문은 열지 않음 |
| 12-5 | 일부 PCR은 재시작 없이 초기화 가능(16·23, DRTM 17~22) | C 1499(번호 없이 서술) | 확인 불가 | TCG PC Client PFP PDF 미열람. systemd 표의 16 debug·23 application-support가 방증. 원고는 번호를 쓰지 않아 수정 불요 |
| 12-6 | UEFI KEK = Key Exchange Key, db·dbx는 KEK, KEK는 PK로 갱신 | C 1636·1765, S 184 | 맞음 | [MS] Windows Secure Boot Key Creation and Management Guidance §1.3.4 "Key Exchange Key (KEK)". UEFI 규격 페이지(uefi.org)는 403으로 열지 못함 |
| 12-7 | PK는 하나, KEK는 여럿 가능 | C 1656 | 확인 불가 | [MS] 같은 문서에 "adding multiple KEK"(§1.3.4.5)는 확인. "PK는 하나"의 규격 문구는 UEFI 원문을 열지 못해 미확인(기억으로는 맞음) |
| 12-8 | NX 비트(인텔 표기 XD) / SMAP 예외는 AC 플래그 | C 1000·1002 | 맞음 | [src] linux arch/x86/include/asm/smap.h "CLAC/STAC ... unless the AC bit is set". XD 표기는 인텔 SDM 통용(원문 미열람) |
| 12-9 | Suspend-BitLocker = 키를 평문으로 디스크에 두는 보호기, -RebootCount 기본 1 | C 1755 | 맞음 | [MS] Suspend-BitLocker "makes the encryption key available in the clear", "does not validate system integrity at start up", RebootCount 생략 시 1 |

### s13 클라이언트 보안

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 13-1 | Lax 기본값 브라우저의 "새 쿠키 최상위 POST 임시 예외" | C 1841 | 맞음 | Chromium SameSite FAQ "a cookie that is at most 2 minutes old will be sent on a top-level cross-site POST request", "will be removed in the future". MDN Set-Cookie도 "no more than two minutes" |
| 13-2 | 최근 브라우저는 스킴까지 같아야 같은 사이트 | C 1835 | 맞음 | MDN Set-Cookie SameSite 항 "requests originating from a different site, including the scheme" |
| 13-3 | SameSite=None은 Secure 필수 | C 1969·2415, P 627, S 217 | 맞음 | MDN "The Secure attribute must also be set when using this value". 브라우저별 적용 표는 열지 못했으나 P 627은 "크롬 계열 등 주요 브라우저"로 한정해 정답에 영향 없음 |
| 13-4 | 윈도우 7부터 USB AutoRun 기본 무시, XP·비스타는 업데이트로 배포 | C 2302 | 확인 불가 | KB971029·보안 권고 967940 페이지가 모두 404. 기억으로는 맞음(KB971029, 2011-02 자동 배포) |
| 13-5 | 브레인(1986) = IBM PC 호환 기종 최초 바이러스, 부트 섹터 감염 | C 320 | 확인 불가(2차 출처로는 일치) | 1차 출처 없음. 위키백과 "Brain (computer virus)": 1986-01-19, "first computer virus for the IBM Personal Computer", 부트 섹터 교체 |
| 13-6 | PowerShell 실행 정책은 보안 경계가 아니다 | C 1012 | 맞음 | [MS] about_Execution_Policies "The execution policy isn't a security boundary, it's defense in depth" |

### s14 윈도우 서버 보안

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 14-1 | PAC 추가 서명 도입 시기("2020년 이후") | C 1563 | 맞음(정밀값 확인) | [MS] CVE-2020-17049 관리 문서: 2020-11-10 배포, 12-08 업데이트에서 PerformTicketSignature(서비스 티켓 서명) 지원, 2021-07-13부터 강제. [MS] KB5020805: 2022-11-08 업데이트가 "full PAC signature"를 추가(CVE-2022-37967) |
| 14-2 | 「관리자 계정 잠금 허용」 2022년 10월 추가, 윈도우 11 22H2 새 설치 기본 켜짐 | C 1876 | 맞음 | [MS] KB5020282 "Beginning in the October 11, 2022, or later Windows cumulative updates", "Allow Administrator account lockout", 새 22H2 장비와 초기 설정 전에 2022-10 누적 업데이트가 들어간 새 장비는 기본 적용 |
| 14-3 | 윈도우 10 1709·서버 2019 이후 새 설치에는 SMBv1 기본 미설치 | C 2058 | 부분 | [MS] SMBv1 Availability: 1709부터 기본 미설치이나 에디션별 차이가 있다. Enterprise·Education은 클라이언트·서버 모두 없음, Home·Pro는 서버만 없고 클라이언트는 1709에 남아 있다가 15일 미사용 시 자동 제거(Pro는 1809부터 없음). 서버는 Windows Server 버전 1709와 2019~2025. 원고 문맥(SMB 서버 설정 확인)에서는 맞다 |
| 14-4 | Everyone에서 익명 로그온 기본 제외는 XP·서버 2003부터 | C 1655 | 맞음 | [MS] Special identity groups "On computers running Windows 2000 and earlier, the Everyone group includes the Anonymous Logon group... Beginning in Windows Server 2003 ... no longer includes Anonymous Logon by default". 정책 문서도 기본값 Disabled |
| 14-5 | syskey.exe는 윈도우 10 1709에서 제거 | C 1149 | 맞음 | [MS] "Windows 10, version 1709, Windows Server, version 2004 and later versions of Windows no longer support the syskey.exe utility" |
| 14-6 | MIC 기본 정책은 No-Write-Up, 프로세스 객체는 읽기도 막힘 | C 1794 | 맞음 | [MS] Mandatory Integrity Control "By default, the system creates every object with an access mask of SYSTEM_MANDATORY_LABEL_NO_WRITE_UP". Windows Integrity Mechanism Design: NO_READ_UP은 "used, for example, to restrict read access to the virtual memory address space of a process" |
| 14-7 | 도메인 계정은 DPAPI 백업 키로 재설정 뒤에도 마스터키 복구 | C 876 | 맞음 | [MS] DPAPI backup keys on AD domain controllers "if their password is administratively reset ... the data can still be decrypted using the Backup keys stored on the Active Directory domain controllers" |
| 14-8 | KISA 2026판 윈도우 기준값(길이 8·최대 90일·최소 1일·기억 4개·임계값 5·잠금 60분) | C 1821·1828·2001, S 227 | 확인 불가 | 2026판 상세가이드 PDF를 이번에 입수하지 못함. P4에서 2026판으로 교차 반영된 값(p4-pilgi-fix-s14-s29.md)이며 s15 쪽 2026판 대조 기록과 모순 없음 |
| 14-9 | 이전 판은 2021년판, 항목 번호·구성이 다름 | C 2685, S 219 | 맞음(약함) | s15-review가 2026판 PDF(2025-12-24 게시)를 직접 대조한 기록. 2021년판 항목 수는 원고에 없음 |

### s15 유닉스/리눅스 서버 보안

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 15-1 | /etc/securetty가 없을 때 pam_securetty 판정 | C 437 | 부분 | [src] linux-pam modules/pam_securetty/pam_securetty.c: stat 실패 시 `return PAM_SUCCESS; /* for compatibility with old securetty handling, this needs to succeed. But we still log the error. */` → 현행 Linux-PAM은 파일이 없으면 허용(root 로그인 제한 없음). 빌드에 따라 달라지는 것은 판정이 아니라 대체 경로(vendordir의 securetty)를 먼저 찾는지뿐. [man] pam_securetty(8)도 vendordir 대체 경로를 설명 |
| 15-2 | 다른 사용자가 쓸 수 있는 .rhosts는 신뢰 판단에 쓰지 않는 구현이 일반적 | P 652(27번 ③) | 맞음 | [src] glibc inet/rcmd.c: 소유자가 root·해당 사용자가 아니면 "bad owner", `st_mode & (S_IWGRP|S_IWOTH)`이면 "writeable by other than owner", 하드 링크 수 > 1도 거부. 정답 영향 없음 |
| 15-3 | 시스템 계정 범위는 login.defs의 SYS_UID_MIN·SYS_UID_MAX | C 182 | 맞음 | [man] login.defs(5): "Range of user IDs used for the creation of system users", 기본 SYS_UID_MIN 101, SYS_UID_MAX = UID_MIN-1 |
| 15-4 | cron.allow·cron.deny 둘 다 없으면 구현에 따라 root만 또는 모두 | C 1556, S 226 | 맞음 | [man] crontab(1): "depending on site-dependent configuration parameters, only the super user ... or all users". 데비안 계열은 모두 허용 |
| 15-5 | fs.protected_symlinks·protected_hardlinks는 리눅스 3.6부터 | C 740 | 맞음 | [man] proc(5) "(since Linux 3.6)". 규칙 문구도 커널 sysctl/fs.rst와 일치 |
| 15-6 | yescrypt는 memory-hard 설계 | C 299 | 맞음 | [man] crypt(5): "scalable passphrase hashing scheme ... based on Colin Percival's scrypt", "$y$", 신규 해시 권장 |
| 15-7 | ping에 파일 capability(cap_net_raw+ep) | C 555, P 788 | 맞음 | 이 머신 `getcap /usr/bin/ping` → `cap_net_raw=ep`, SetUID 비트 없음(-rwxr-xr-x). capabilities(7) |
| 15-8 | 2021년판 /etc/hosts 기준 600 이하, 복잡성·사용 기간 별도 항목 | C 1656, S 234 | 확인 불가 | 2021년판 PDF 미입수. 기억으로는 맞음(2021년판 U-09 "600 이하") |
| 15-9 | 2026년판에 해시 알고리즘·sudo 항목이 따로 있음 | C 1656 | 맞음(약함) | s15-review의 2026판 PDF 대조 기록. "신설" 단정은 원고에 없음(grep 0건) |

### s16 시스템 보안위협·대응

| # | 항목 | 원고 위치 | 판정 | 근거 |
|---|---|---|---|---|
| 16-1 | 저작권법 제101조의3: 기능 조사·연구·시험 목적 복제(정당 이용 중 한정) | C 1809, P 442, S 241 | 맞음(호 번호 확인) | [법] 저작권법(law.go.kr 현행, 시행 2026-10-29) 제101조의3 제1항 제6호 "프로그램의 기초를 이루는 아이디어 및 원리를 확인하기 위하여 프로그램의 기능을 조사ㆍ연구ㆍ시험할 목적으로 복제하는 경우(정당한 권한에 따라 프로그램을 이용하는 자가 해당 프로그램을 이용 중인 경우로 한정한다)" |
| 16-2 | 제101조의4 프로그램코드역분석 요건·금지 | C 1808, P 437, S 241 | 맞음 | [법] 제101조의4 제1항(정당 권한자 또는 그 허락을 받은 자, 호환 정보를 쉽게 얻을 수 없고 불가피, 호환에 필요한 부분 한정, 허락 불요), 제2항 제1호(호환 목적 외 이용·제3자 제공 금지), 제2호(표현이 실질적으로 유사한 프로그램 개발·제작·판매 금지). 정의는 제2조 제34호. 18번 정답 ① 유지 |
| 16-3 | dmesg segfault의 error 값은 16진 페이지 폴트 오류 코드, 0x14 = 사용자 0x04 + 명령 인출 0x10 | C 326 | 맞음 | [src] linux arch/x86/mm/fault.c `"segfault at %lx ip %px sp %px error %lx"`(16진), trap_pf.h X86_PF_USER = BIT(2), X86_PF_INSTR = BIT(4). PROT 비트(0x01)가 0이므로 "매핑되지 않은 주소"도 맞다 |
| 16-4 | fs.protected_symlinks는 현행 주요 배포판에서 대개 1 | C 739·762·831, P 400, S 146 | 맞음 | 이 머신(Ubuntu 24.04) /usr/lib/sysctl.d/99-protect-links.conf `fs.protected_symlinks = 1`. 커널 fs.rst 규칙 문구 일치 |
| 16-5 | mmap 무작위 폭: 32비트 "수 비트~십여 비트"·"수백 번 안팎", x86-64 "수십 비트" | C 1199 | 맞음 | [src] linux arch/x86/Kconfig ARCH_MMAP_RND_BITS_MIN 28(64비트)/8(32비트), MAX 32/16. 기본값은 최솟값이므로 32비트 8비트(2^8 = 256), x86-64 28비트 |
| 16-6 | strlcpy가 glibc에도 들어옴 | C 1321 | 맞음 | [src] glibc NEWS Version 2.38 "The strlcpy and strlcat functions have been added." |
| 16-7 | 윈도우 소프트웨어 DEP = SEH 덮어쓰기 검사 | C 1307 | 확인 불가 | KB875352 페이지 404. 현행 MS DEP 문서에는 소프트웨어 DEP 구분이 없다. 기억으로는 맞음(SafeSEH 검사) |
| 16-8 | nproc 한도는 root(CAP_SYS_RESOURCE·CAP_SYS_ADMIN)에 적용되지 않음 | C 9절 trap, P 32번 ④, S 237 | 맞음 | [man] setrlimit(2) "The RLIMIT_NPROC limit is not enforced for processes that have either the CAP_SYS_ADMIN or the CAP_SYS_RESOURCE capability, or run with real user ID 0." |

s16 확인 불가 나머지 2건(표에는 16-7과 함께 3건으로 집계):
- CET(섀도 스택·IBT)·ARM PAC/BTI·윈도우 CFG 서술(C .deep "CFI와 섀도 스택") — [man] gcc(1) -fcf-protection 설명("checking that target addresses of control-flow transfer instructions ... are valid", ENDBR)만 확인. 인텔·ARM·MS 원문은 열지 않음.
- "KISA 상세가이드에 ASLR 항목이 없다" — 2026판 PDF 미입수. 원고에서 출처 표기는 이미 삭제됨.

대상 없음(원고에 해당 문장이 없어 판정하지 않음): glibc 2.26 i386 MALLOC_ALIGNMENT 16(원고는 "정렬 단위에 따라 다르다"), 디스크 쿼터 유예 기간 7일, 엘크 클로너, 보안 관리자 JDK 24(s24 소관).

## 수정 지시

### 필수(부분 판정)

1. pilgi/vol2-concepts/s15-unix-linux-security-concept.html:437
   - 현재: "파일이 없을 때 pam_securetty가 어떻게 판정하는지는 버전과 빌드 설정에 따라 다를 수 있으므로, 점검할 때는 파일이 실제로 있는지와 PAM 설정에 이 모듈이 들어 있는지를 함께 확인한다."
   - 바꿀 문구: "현행 Linux-PAM의 pam_securetty는 /etc/securetty가 없으면 검사를 통과시킨다(root 로그인을 막지 않는다). 그래서 점검할 때는 파일이 실제로 있는지와 PAM 설정에 이 모듈이 들어 있는지를 함께 확인한다."
   - 근거: linux-pam modules/pam_securetty/pam_securetty.c (stat 실패 시 PAM_SUCCESS, 주석 "for compatibility with old securetty handling, this needs to succeed") https://github.com/linux-pam/linux-pam/blob/master/modules/pam_securetty/pam_securetty.c
   - 문제 영향: 없음(P 562·570은 이 판정을 묻지 않음).

2. pilgi/vol2-concepts/s14-windows-security-concept.html:2058
   - 현재: "윈도우 10 1709·윈도우 서버 2019 이후 새로 설치한 시스템에는 SMBv1이 기본으로 설치되지 않는다."
   - 바꿀 문구: "윈도우 10 1709·윈도우 서버 2019 이후 새로 설치한 시스템에는 SMBv1 서버가 기본으로 설치되지 않는다(윈도우 10 Home·Pro의 SMBv1 클라이언트는 1709에는 남아 있다가 쓰지 않으면 자동으로 제거되었다)."
   - 근거: Microsoft Learn "SMBv1 Availability: Windows Server and Windows" https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/smbv1-not-installed-by-default-in-windows
   - 문제 영향: 없음. 괄호는 생략해도 되고 "SMBv1 서버가"만 넣어도 정확해진다.

### 선택(맞음 판정, 흐린 값을 확정값으로 바꿀 수 있는 곳)

3. s16 저작권법 호 번호 — 세 곳에 "제101조의3 제1항 제6호"로 적을 수 있다.
   - pilgi/vol2-concepts/s16-system-attacks-concept.html:1809 (표 머리 "제101조의3" → "제101조의3 제1항 제6호")
   - pilgi/vol2-concepts/s16-system-attacks-problems.html:442 ("별도 조항인 제101조의3이" → "별도 조항인 제101조의3 제1항 제6호가")
   - pilgi/vol1-summary/s16-system-attacks.html:241 ("제101조의3:" → "제101조의3 ① 6호:")
   - 근거: 저작권법 현행(law.go.kr, 시행 2026-10-29) 제101조의3 제1항 제6호. 같은 사실이 걸린 다른 장: `grep -rn "101조의" pilgi silgi`로 s16 외 사용처를 확인해 같은 표기로 맞출 것(이번에 다른 장은 열지 않음).

4. pilgi/vol2-concepts/s14-windows-security-concept.html:1563
   - 현재: "2020년 이후의 보안 업데이트로 KDC가 krbtgt 키로 만드는 서명(티켓 전체에 대한 티켓 서명, PAC 전체에 대한 서명)이 더해졌지만"
   - 바꿀 문구: "2020년 11월(티켓 서명, CVE-2020-17049 대응)과 2022년 11월(PAC 전체 서명, CVE-2022-37967 대응)의 보안 업데이트로 KDC가 krbtgt 키로 만드는 서명 둘이 더해졌지만"
   - 근거: Microsoft "Managing deployment of Kerberos S4U changes for CVE-2020-17049", KB5020805.

5. pilgi/vol2-concepts/s13-client-security-concept.html:1841
   - 현재: "만든 지 얼마 안 된 쿠키에 한해 최상위 POST에도 쿠키를 싣는 임시 예외를 둔 것으로 알려져 있다"
   - 바꿀 문구: "만든 지 2분이 안 된 쿠키에 한해 최상위 POST에도 쿠키를 싣는 임시 예외를 두었다(크롬 기준. 없앨 예정이라고 밝힌 임시 조치다)"
   - 근거: Chromium SameSite FAQ https://www.chromium.org/updates/same-site/faq/ , MDN Set-Cookie.

6. pilgi/vol2-concepts/s16-system-attacks-concept.html:1199
   - 현재: "무작위 폭이 기본 설정에서 수 비트에서 십여 비트 수준에 그치고, 수백 번 안팎의 반복 실행으로 맞힐 수 있다. x86-64는 같은 영역에 수십 비트를 쓸 수 있어"
   - 바꿀 문구: "무작위 폭이 x86 리눅스 기본 설정에서 8비트(2⁸ = 256가지, 설정으로 16비트까지)에 그쳐 수백 번 안팎의 반복 실행으로 맞힐 수 있다. x86-64는 같은 영역에 기본 28비트(최대 32비트)를 써서"
   - 근거: linux arch/x86/Kconfig ARCH_MMAP_RND_BITS_MIN/MAX.

7. pilgi/vol2-concepts/s16-system-attacks-concept.html:1321 — "지금은 glibc 등 리눅스 환경에도 들어왔다" → "glibc에는 2.38부터 들어왔다". 근거: glibc NEWS Version 2.38.

8. pilgi/vol2-concepts/s09-authentication-concept.html:2684 — "동기화 패스키처럼 카운터를 항상 0으로 보내는 경우도 있어" → "카운터를 구현하지 않아 항상 0으로 보내는 인증 장치(동기화 패스키가 흔한 예)도 있어". 근거: WebAuthn L3 §6.1.1. 현재 문구도 틀리지 않다.

9. s11 은닉 채널 대역폭(선택 추가) — C 1195 부근 "대역폭을 허용 수준 아래로"에 TCSEC 지침값(초당 100비트 초과는 높음, 초당 1비트 미만은 대개 수용)을 넣을 수 있다. 근거: DoD 5200.28-STD §8 Covert Channel Guideline.

## 다른 장과 걸리는 사실

- KISA 상세가이드 판(2021 → 2026)과 기준값은 s14·s15·s17·k04·k05가 같이 쓴다. 이번 묶음에서는 2026판 PDF를 입수하지 못했으므로 s17·k04·k05 담당 묶음의 원문 대조 결과를 기준으로 삼을 것.
- TCSEC 등급별 요구(C2 객체 재사용, B2 신뢰 경로·저장 채널, B3 타이밍 채널)는 s10·s11·s12·s29가 공유한다. 이번에 DoD 5200.28-STD 원문으로 확정했으므로 s29 묶음에서 다시 확인할 필요 없다.

---

상태: 완료
담당 파일: reports/p6-fact-pilgi-b.md
한 일: s09~s16의 "확인 필요·기억 근거" 60항목을 1차 출처로 판정(맞음 44, 부분 2, 틀림 0, 확인 불가 14). 수정 지시 필수 2건, 선택 7건.
검사 결과: 원문 열람 — RFC 1994·4120·4303·5425·5426·9106, W3C WebAuthn L3, DoD 5200.28-STD, NIST SP 800-88r2, 저작권법(law.go.kr 현행), Microsoft Learn·KB 11건, 리눅스 커널·glibc·Linux-PAM 소스, 로컬 man 페이지 10종. 원고·GLOSSARY·PROGRESS 수정 없음, 커밋 없음.
확인 필요: 확인 불가 14건 — s10 모델 원 논문 5건(BLP·NIST 2000 제안안·Brewer-Nash·Clark-Wilson·Graham-Denning), s12 TCG PFP 재설정 PCR·UEFI 규격 PK 단일, s13 AutoRun KB971029·브레인(1차 출처), s14 KISA 2026판 윈도우 기준값, s15 KISA 2021년판 hosts 600, s16 소프트웨어 DEP(KB875352)·CET/PAC/CFG 원문·KISA ASLR 항목 유무.
다음 사람에게: 필수 2건(s15 C 437, s14 C 2058)만 반영하면 이 묶음의 사실 오류 소지는 없다. KISA 2026판·2021년판 PDF를 가진 묶음이 있으면 14-8, 15-8, 16의 KISA 항목만 추가 대조하면 된다.
