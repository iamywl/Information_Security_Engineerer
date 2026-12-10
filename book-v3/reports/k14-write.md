상태: 완료
담당 파일: book/silgi/concepts/k14-db-sec.html, book/silgi/problems/k14-db-sec-problems.html
한 일:
- 개념(실습)편 10절, 그림 22개(K14-1~22), .deep 4개, 약 148KB. MySQL 8.0 기준으로 요청 처리 단계와 오류 번호(2003/1130/1045/1044/1142), 추론·집성 SQL worked example과 고정 집계 뷰, 'user'@'host' 계정과 일치 순서(익명 계정 그림자, USER()/CURRENT_USER()), 인증 플러그인과 저장 형태, 권한 5수준과 권한 테이블·SHOW GRANTS·global_grants·위험 권한, CREATE USER/GRANT/REVOKE(CASCADE 없음)/ROLE(SET DEFAULT ROLE)/VIEW(DEFINER·INVOKER), 점검 항목(mysql_secure_installation, validate_password, 사용 기간·재사용·실패 잠금, bind_address·방화벽·host 세 겹, secure_file_priv·local_infile·INTO OUTFILE 웹셸 시나리오, 파일 권한, 버전), 로그와 감사(일반 로그로 사건 재구성, log_timestamps UTC, mysqlbinlog, 감사 플러그인), 암호화(InnoDB TDE 2단계 키·로그 암호화, AES_ENCRYPT 기본 ECB와 CBC+IV, TLS 강제·ssl-mode), DB 접근제어 우회 차단, Oracle·SQL Server 대응 뷰 표, 답안 골격·한눈에 정리.
- 문제편 30문제: 단답형 18, 서술형 7, 실무형 5(hot 10). 모든 문제에 모범답안·인정 답안(단답)·채점 기준·해설·관련 개념. 그림 K14-P1 1개. 문제 문장에는 원어 없음, 해설·머리말에 병기. 빠른 정답표 포함. 다 쓴 뒤 30문제 재풀이 검산(계산 10번 6,700, 28번 UTC→KST 11-28 00:40~00:46, 15만 건).
- 원어 병기: 개념편 약 30건, 문제편 약 20건 추가(check_terms 기준 누락 0).
검사 결과:
- 두 파일 태그 짝 오류 0, SVG 23개 XML 파싱·rsvg-convert 렌더(종료 코드) 통과, id 중복 0, style·fill·stroke 속성 0.
- 글자 폭 추정으로 상자 넘침·텍스트 겹침 검사(넘침 3건 수정 후 0). 스크래치패드가 중간에 사용 불가로 공지되어 PNG를 눈으로 보는 확인은 하지 못했다. 다음 qa-checker가 렌더 이미지 육안 확인 필요.
- check_terms: 누락 0. 문제편 옛 표기 2건(12번 인정 답안의 "다중 인스턴스화", "다중 사례화")은 인정 답안 목록이라 의도적. 개념편 수식(겹침) 1건은 심화 상자의 S = SHA1(SHA1(P)) 수식. --parens 겹침·잇댐 0, --splits 0.
- 분량: 개념편 148KB로 실기 기준 60~120KB를 넘는다(그림 22개의 SVG가 큰 몫). 줄이지 않았다.

확인 필요:
- 점검 기준 판 이름 "KISA … 상세가이드(2026판)" — K05와 같은 표기를 따랐으나 2026판의 실재와 DBMS 항목 구성을 확인하지 못함. 개념편 6절 표의 항목명은 요지로 적었다(개념편 머리 "기준:" 줄, 6절 첫 표).
- mysql_native_password: 8.0 사용 중단 예고, 8.4 기본 비활성, 9.0 제거 — 개념편 3절 플러그인 표.
- caching_sha2_password 저장 형태 "$A$005$ + 솔트 20자 + 해시 43자 = 70자", 005 = 반복 5,000회 — 개념편 그림 K14-6.
- information_schema.TABLES의 CREATE_OPTIONS 표기가 ENCRYPTION='Y'(작은따옴표)인지 — 개념편 8절 출력. 5.7은 큰따옴표였던 것으로 기억.
- 일반 질의 로그에 실패한 접속이 "Connect … Access denied for user …" 줄로 남는지(8.0) — 개념편 7절 로그 예시. 에러 로그의 접속 실패 기록은 log_error_verbosity에 따라 다르다고만 썼다.
- MySQL REVOKE가 재위임된 권한을 연쇄 회수하지 않는다는 서술 — 개념편 5절 "REVOKE와 재위임된 권한".
- skip-grant-tables 관련은 쓰지 않음. 8.0 bind_address 기본값 '*', local_infile 서버 기본 OFF(8.0), secure_file_priv 비동적 — 개념편 6절(확신 높음, 참고로 기록).
- PrivateTmp 언급(문제 28 해설)은 "일 수 있다"로 완곡하게 씀.

GLOSSARY 추가 후보:
- 익명 계정 / Anonymous Account (MySQL user가 빈 계정)
- 인증 플러그인 / Authentication Plugin
- 권한 테이블 / Grant Table
- 동적 권한 / Dynamic Privilege (MySQL 8.0)
- 결과 교란 또는 교란 / Perturbation (s24는 "데이터·결과 교란(perturbation)")
- 셀 은닉 / Cell Suppression
- 키링 / Keyring (MySQL TDE 마스터 키 저장소)
- 바이너리 로그 / Binary Log (이칭 이진 로그, binlog)
- 일반 질의 로그 / General Query Log
- 부분 회수 / Partial Revokes
- 겉보기 키 / Apparent Key 는 이미 있음(참고)

style.css 부족한 점: 없음.

필기 정정 후보: 없음(s24 11~16절과 충돌하는 서술 없음. s24 12절의 CASCADE 설명은 표준 SQL 기준이며, 실기편에서 MySQL에는 CASCADE가 없다고 구분해 둠).

다음 사람에게: qa-checker는 그림 22+1개를 실제 렌더해 육안 확인해 줄 것(특히 K14-5, K14-8, K14-13, K14-16의 화살표·글자 배치). 링크 대상 k04·k11 파일은 다른 작가가 집필 중이며 k05#k7, s24#s5·s11~s16 앵커는 존재 확인함.
