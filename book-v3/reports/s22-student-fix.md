상태: 완료

# SECTION 22 학생 검토 반영 (P5)

입력: `reports/s22-student.md`
완료 지점: 전 항목 반영·검사 끝

담당 파일: pilgi/vol2-concepts/s22-internet-services-concept.html(C), pilgi/vol2-concepts/s22-internet-services-problems.html(P), pilgi/vol1-summary/s22-internet-services.html(S)

## 지적별 반영 결과

| 번호 | 반영 | 내용 |
|---|---|---|
| N-01 | 반영 | C 1절 암기 요령: 영역 전송(11절)·IXFR(Incremental Zone Transfer, 증분)·EDNS0(Extension Mechanisms for DNS, 큰 UDP 응답 크기 협상)을 처음 나오는 곳에서 풀이 |
| N-02 | 반영 | C 3절 익명 FTP: .rhosts = 패스워드 없는 rlogin·rsh 신뢰 목록(15절), .forward = 메일 전달·`|명령` 실행. 왜 위험한지(다른 서비스가 그 파일을 믿고 따름) 한 문장 |
| N-03 | 반영 | C FTP/TFTP 표: PXE(Preboot eXecution Environment, 네트워크 부팅 표준) |
| N-04 | 반영 | C vsftpd.conf 주석의 PAM 첫 등장에 원어와 한 줄 뜻 |
| N-05 | 반영 | C chroot_local_user 주석: 쓰기 가능한 chroot 루트 → 가짜 /etc·/lib로 바꿔치기 가능 → "500 OOPS … writable root inside chroot()" 거부 |
| N-06 | 반영 | C 그림 22-12 범례를 ②⑥⑦⑧⑨⑩⑪⑫⑬⑭ 순서로 정렬, ⑧ 줄에 "d 삭제" 합침, ⑦·⑩~⑬을 범례로 옮김. 캡션에 두 i 구분. 렌더 확인 |
| N-07 | 반영 | C 6절 RBL 앞에 한 문장 정의 + A 레코드·NXDOMAIN 짧은 풀이(10절 참조). 역방향 DNS 행에 PTR 풀이, 함정 상자에 in-addr.arpa 이유와 10절 참조 |
| N-08 | 반영 | C 스팸 대응 표: DNSBL(DNS-based Blackhole List) |
| N-09 | 반영 | C SPF 한정자 표 아래에 permerror·temperror 정의 |
| N-10 | 반영 | C DKIM d=: SDID(Signing Domain Identifier, 서명 도메인 식별자) |
| N-11 | 반영 | C DMARC 함정 상자는 "pct = 적용 비율, ri = 보고 주기, 옛 기출 기준"만 남기고, 표준 개정(RFC 7489→9989)·삭제/추가 태그를 심화 상자로 이동. psd = 공개 접미사 도메인(Public Suffix Domain) 표시로 풀이 |
| N-12 | 반영 | C sendmail 배너: $j(FQDN 호스트 이름)·$v·$Z·$b(날짜)를 매크로별로 짝지어 설명 |
| N-13 | 반영 | C PGP 키 ID v3/v4/v6 설명을 기존 압축 심화 상자에 합쳐 이동(심화 상자 수 8개 유지). 본문엔 "시험은 교재 서술대로"만 |
| N-14 | 반영 | C 그림 22-25 뒤에 TLD(Top-Level Domain)·FQDN(Fully Qualified Domain Name) 정의 문단(끝 점 누락 실수 포함). 8절의 FQDN 첫 등장에도 원어 |
| N-15 | 반영 | C 그림 22-27 라벨에 (MNAME)·(RNAME), 캡션에 두 값 정의. 렌더 확인 |
| N-16 | 반영 | C 그림 22-30 다시 배치: 점선 ①②③에 "ZSK로 검증·KSK로 검증·해시 비교" 글자, 번호를 오른쪽 검증 순서와 일치, 부모 영역 라벨과 점선 분리, RRSIG(DNSKEY) 상자 폭 확대, 데이터–서명 짝은 가는 실선. 렌더해 겹침 없음 확인 |
| N-17 | 반영 | C 그림 22-41을 둘로 나눔: 22-41(메시지 보호 범위 + 보안 수준), 22-42(USM→VACM 수신 처리). 옛 22-42(포트 정리)는 22-43으로. 그림 번호 1~43 연속 확인, 렌더 확인 |
| N-18 | 반영 | C IIS: 한 문장 정의 + Apache 대응표 한 장을 본문에, 요청 처리 구조 그림 22-39는 심화 상자 안으로. WebDAV(Web Distributed Authoring and Versioning)·enableParentPaths 뜻 풀이 |
| N-19 | 반영 | C httpd.conf 뒤 목록: TRACE가 요청을 되돌려 주어 HttpOnly 쿠키를 스크립트가 읽던 XST 원리 |
| N-20 | 확인·유지 | Apache 공식 문서(core, LimitRequestBody)에서 "B, K, M, G suffixes are available in 2.4.72 and later", 기본 1073741824, 2.4.53 이하 0 확인. 원고 그대로 |
| N-21 | 반영 | S 그림 2: N+1 표기 삭제 → "PORT로 알린 포트", "227로 알린 포트". 세로 구분선을 174에서 끊고 수식 줄을 내려 관통 해소. 캡션 수정. 렌더 확인 |
| N-22 | 반영 | S TOP 10 재구성: FTP 바운스+TFTP+SFTP/FTPS(2번), DKIM+PGP(6번) 병합, 9번 SNMP(161/162 방향, v2c 평문, noAuthPriv 없음), 10번 SSH(서버 인증 먼저, authorized_keys=공개키, 호스트 키 경고, r 계열 평문) 추가. DMARC "하나만 정렬 통과" 보강 |
| N-23 | 반영 | P 43번(옛 40번) 지시를 "송신과 수신 과정 전체에서 쓰이는 키 다섯 가지"로, 모범답안에 B 개인키 정식 포함, 채점 키당 1/5, 빠른 정답표 갱신 |
| N-24 | 반영 | C httpd.conf 뒤: Options +/- 부호 의미와 "한 줄에 섞으면 2.4에서 시작 거부"(Apache 공식 문서 확인) |
| N-25 | 반영 | C sendmail access 표 아래: IP 키는 옥텟 단위 앞부분 일치(Connect:198.51 = /16) |
| N-26 | 반영 | 정답 번호 재배치(아래 수치) |
| N-27 | 반영 | 05·13·15·19·26·32의 정답·오답 길이 조정(아래 수치) |
| N-28 | 반영 | 상식으로 지워지던 오답 교체: 12(①정답, ②SPF만 게시, ③VRFY·EXPN 차단, ④그레이리스팅), 13(①softfail 혼동, ③From 헤더 검사, ④include 조회 제한), 20(③사설 IP=내부 발송, ④SPF가 From 기준), 23(①UDP 후 TC 재질의, ③serial 감소, ④allow-query 혼동), 24(정답 ①: hosts 파일 변조와 혼동), 26(②version 줄 삭제 시 실제 버전 노출), 32(②서버 인증이 로그인 뒤), 11 ③(반송 감소 명분으로 VRFY 허용), 15 ②(DMARC가 SPF만 본다) |
| N-29 | 반영 | 필기 33(SFTP·FTPS, ③), 34(DoT·DoH와 DNSSEC, ②), 35(xferlog 두 i 구분, ③) 추가. 실기는 36~43으로 번호 이동, 머리·리드·빠른 정답표 갱신 |

## 정답 배치·길이 전후

- 문항: 필기 32 → 35, 실기 8(36~43). 총 43.
- 정답 분포: 전 ①8 ②8 ③8 ④8 → 후 ①9 ②9 ③8 ④9.
- 정답 순서: 전 `③①④②③④①②④①③②④①③②④③①②④③①②④③①②②④①③`(4의 배수 모두 ②, 17~28 ④③①② ×3) → 후 `③①④②③④①④④①③①②④③②④③①①④②②①②③①②②④①④③②③`. 4문항 묶음 반복 0, 4의 배수 위치 ②④①②①①②④, 같은 번호 3연속 없음.
- 선지를 옮긴 문제: 08(②→④), 12(②→①), 13(④→②), 14(①→④), 20(②→①), 22(③→②), 23(①→②), 24(②→①), 25(④→②), 32(③→④). 해설 ①~④ 순서·ans-key·빠른 정답표 일치를 스크립트로 확인.
- 정답이 유일하게 가장 긴 선지인 비율: 전 12/32(38%) → 후 4/35(11%). 남은 4개(03·04·06·22)는 숫자·짧은 보기거나 '옳지 않은 것'의 틀린 서술이 긴 경우.
- 수정·신규 문제는 모두 다시 풀어 정답 유일성 확인.

## 검사

- 태그 짝(html.parser): 세 파일 오류 0.
- SVG XML 파싱: C 43/43, P 2/2, S 7/7 통과. id 중복 0.
- 그림 번호: C 22-1~22-43 연속, P 22-P1·P2, S 1~7.
- 렌더(rsvg-convert): C 22-12, 22-27, 22-30, 22-41, 22-42, S 그림 2 눈으로 확인.
- check_terms.py: 누락 0·옛 표기 0(S 보류 2는 기존과 같음). --parens 0, --splits 0.
- 심화 상자: 8개(규칙 3~8 범위).
- 요약본 크기: 25,335바이트.

## 의견·보류

- 없음(학생 검토 지적 29건 모두 반영 또는 확인 후 유지).

## 확인 필요

- 없음. (N-20 LimitRequestBody 접미사·기본값, N-24 Options 부호 혼용은 Apache 공식 문서로 확인함. 문제 26 ② "version 줄이 없으면 BIND가 실제 버전 응답"은 BIND 기본 동작 기준.)

## GLOSSARY 추가 후보

| 한글 | 원어 | 약어 | 첫등장장 |
|---|---|---|---|
| 증분 영역 전송 | Incremental Zone Transfer | IXFR | s22 |
| DNS 확장 메커니즘 | Extension Mechanisms for DNS | EDNS0 | s22 |
| 네트워크 부팅 표준 | Preboot eXecution Environment | PXE | s22 |
| 서명 도메인 식별자 | Signing Domain Identifier | SDID | s22 |
| 공개 접미사 도메인 | Public Suffix Domain | PSD | s22 |
| 최상위 도메인 | Top-Level Domain | TLD | s22 |
| 완전한 도메인 이름 | Fully Qualified Domain Name | FQDN | s22 |
| 웹DAV | Web Distributed Authoring and Versioning | WebDAV | s22 |
| 응용 프로그램 풀 | Application Pool | | s22 |

## 다음 사람에게

- 문제편 필기는 35문항(①9 ②9 ③8 ④9)이다. 문항을 더 고치면 빠른 정답표 9행 구조(마지막 칸 빈칸)를 유지할 것.
- 개념편 그림 22-42(SNMPv3 수신 처리)가 새로 생겼고 포트 정리 그림은 22-43이다.
