상태: 완료
담당 파일: vol2-concepts/s15-unix-linux-security-concept.html, vol2-concepts/s15-unix-linux-security-problems.html, vol1-summary/s15-unix-linux-security.html
한 일: P2 원어 병기 + 번역어 통일.
- 개념편: 병기 약 31건(커널·시스템 호출·EUID·백도어·권한 상승·솔트·평문·레인보 테이블·DES·DoS·IP 스푸핑·스니핑·공개키·무결성 점검 도구·ACL·SELinux·MAC·DAC·SFTP·파밍·루트킷·부트로더·ESP·vsftpd·익명 FTP·소켓·방화벽·DNS·인증·OTP·계정 잠금·확장 속성·TCP 래퍼·버퍼 오버플로·레이스 컨디션). 번역어 변경 3건: 다중 인증→다중 요소 인증(MFA, Multi-Factor Authentication, 다중 인증), 책임 추적성→책임추적성(Accountability), 경쟁 조건→레이스 컨디션. 이미 괄호 안인 용어는 대괄호 병기(규칙 1-6).
- 문제편: 해설(details) 안 첫 등장에 병기 15건(백도어·커널·IP 스푸핑·솔트·평문·MD5·인증·ACL·최소 권한·권한 상승·계정 잠금·부트로더·EUID/RUID·확장 속성·버퍼 오버플로·방화벽), 도입 문단에 PAM·TCP 래퍼. 경쟁 조건→레이스 컨디션 2건(첫 곳에 Race Condition 병기).
- 요약본: PAM, TCP 래퍼, 인증, 계정 잠금 병기 3곳(PAM·TCP 래퍼는 한 문장) .
검사 결과: html.parser 태그 짝 3파일 unclosed 0 / bad 0. 정규식 `\([A-Za-z][^()<]*\)\(` 병기 기인 0건(SVG·pre·code 제외). 괄호 잇댐 없음.
확인 필요: 없음
다음 사람에게: 
- 의도적으로 안 붙인 것: 문제 문장에만 나오는 UDP·스니핑(정답 힌트 방지), 일반어(위험·위협·취약점·노출·역할·식별 등), MD5/SHA-256(개념편 `$1$ MD5` 해시 식별자 나열 안), SHA-2 표제어(원고는 SHA-256/512로 표기), SETUID·Sticky(GLOSSARY 표기와 원고 표기가 같거나 별도 병기 불필요), 개념편 PAM(이미 본문에 PAM(Pluggable Authentication Modules) 병기 있음).
- "접근 통제"(띄어쓰기)가 개념편에 5회 남아 있다. 5절 목록에 s15가 없어 두었다. 접근통제로 통일하려면 별도 치환 필요.
- 개념편 "확장 속성"은 h3 제목에만 있어 제목에 병기했다.
- GLOSSARY 추가 후보: FTP, NFS, NIS, SSH(File Transfer Protocol 등 풀이름 없음), tftp.
