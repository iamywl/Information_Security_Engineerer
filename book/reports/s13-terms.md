상태: 완료
담당 파일: book/vol2-concepts/s13-client-security-concept.html, book/vol2-concepts/s13-client-security-problems.html, book/vol1-summary/s13-client-security.html
한 일:
- 병기 추가(대략): 개념편 약 85곳(편집 70건), 문제편 약 55곳(편집 44건, 해설·요령 상자의 첫 등장에만. 문제 문장·선지는 건드리지 않음), 요약본 약 26곳(편집 24건).
- 괄호 안의 용어는 대괄호 병기(예: 드라이브 바이 다운로드[Drive-by Download], UDP[User Datagram Protocol]). `직무 분리(개발자가 …)`는 `직무 분리(Separation of Duties, 개발자가 …)`로 합침.
- 5절 번역어 통일(s13 해당분): "다중 인증"(개념편 1회) → "다중 요소 인증(MFA, Multi-Factor Authentication)". 다른 번역어 변경 없음(s13에 해당 표기 없음). 6절 판정 중 s13 해당분 없음.
- 화이트리스트: "허용 목록(Allowlist, 화이트리스트[Whitelist])"로 병행 표기(5절 C).
- 약어 풀이름 병기 확인·보충: MBR, SMB, UDP, TCP, ACL, RDP, DDoS, XSS, CSRF, APT, DGA, TTL, DNS, HTTP, IoC, PE, PMS, FDE, AES, TPM, EDR(기존 병기), TPM 등.
검사 결과: 정규식 `\([A-Za-z][^()<]*\)\(`(SVG·pre 제외) 3파일 모두 0건. html.parser 태그 짝 검사 3파일 오류 0, 열린 태그 0. 처음 등장 재스캔에서 남은 미병기는 아래 의도적 제외뿐.
의도적으로 붙이지 않은 것: 목차(nav) 항목, 표 머리글(thead), 문제 문장·선지, 일반어로 쓰인 GLOSSARY 단어(위협·대책·인증·암호화·복호화·영역·역할·위험·식별·감사·주체·인가·노출·IP 주소·도청·보안 모델 등), `__Host-SID`의 SID(쿠키 이름이라 보안 식별자가 아님), BitLocker(원어가 곧 표제어), 복합어 속 무결성(무결성 검사·무결성 점검 도구는 Integrity Checker로 병기), 스피어 피싱의 피싱, 개념편 6절 파일리스는 앞서 표 셀에서 `파일리스(Fileless)`로 병기.
확인 필요: 없음(사실 문장은 덧붙이지 않음)
GLOSSARY 추가 후보: 스파이웨어(Spyware), 애드웨어(Adware), 드로퍼(Dropper), 다운로더(Downloader), 인젝터(Injector), 휴리스틱 탐지(Heuristic Detection), 에뮬레이션(Emulation), 파워셸(PowerShell), WMI(Windows Management Instrumentation), 사용자 모드(User Mode), 제로데이(Zero-day), 스피어 피싱(Spear Phishing), 패스트 플럭스(Fast Flux), P2P 봇넷, 공급망 공격(Supply Chain Attack), 난독화(Obfuscation), YARA, 악성 광고(Malvertising), 제1자·제3자 쿠키(First-party·Third-party Cookie), 세션 쿠키·지속 쿠키(Session·Persistent Cookie), 좀비 PC(Zombie), UAC(User Account Control), 트랩도어(Trapdoor, 백도어 이칭으로는 있음), 자동 실행(AutoRun), 매체 제어(Media Control), 오프라인 백업. GLOSSARY 첫등장장 s13 항목 중 파일리스 악성코드는 본문에서 "파일리스"로 줄여 쓰는 곳이 많다.
다음 사람에게: 표 행머리글(th)의 첫 등장은 봇(Bot)·혹스(hoax)처럼 일부만 병기했다. 검사 도구가 th를 본문으로 본다면 th의 백도어·논리 폭탄 등은 이미 앞 문단에서 병기돼 있어 문제 없다.
