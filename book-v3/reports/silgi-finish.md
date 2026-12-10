상태: 완료
담당 파일: book/silgi/concepts/k99-command-ref.html, book/silgi/concepts/k01-windows-ops.html, book/silgi/build_index.py(신규), book/silgi/index.html(생성), book/index.html(신규), book/pilgi/index.html(재생성)
한 일: k99 행 18곳을 반영 후 k16~k21·k12 원고에 맞춰 고침(새 사실 없음, 모두 장 본문 문장에서 가져옴). k01 12절 끝에 k18 링크 한 줄. 실기 색인 생성기·색인(22장, PART 6개 + 부록), 책 첫 페이지(필기·실기 두 입구, 읽는 순서 3단계). 필기 색인 재실행(31섹션, 변경 없음 = 이미 최신).
검사 결과: 바꾼·만든 5개 HTML 태그 짝 0 오류·미닫힘 0·id 중복 0, 내부 링크·앵커 끊김 0(k99 632개, 실기 색인 45개, 필기 색인 94개, 첫 페이지 2개, k01 27개). check_terms: k99 0/0/0/0, 실기 색인·첫 페이지 0, k01 누락 1(기존, 아래), --parens 잇댐·겹침 0, --splits 0.
확인 필요: 없음(새 사실을 만들지 않음).
다음 사람에게: 필기 색인(pilgi/index.html)에 책 첫 페이지로 돌아가는 링크가 없다(pilgi/build_index.py 템플릿에 한 줄 넣으면 됨. 이번 지시 범위 밖이라 손대지 않음). 필기 색인 머리 "정보보안기사 필기·실기 3권 세트"도 첫 페이지가 생겼으니 "필기편 · 색인"으로 바꿀지 판단.

## 1) k99 재대조 — 고친 행

| k99 위치(절·행) | 근거 장 | 바꾼 것 |
|---|---|---|
| 3절 커널 모듈 루트킷 흔적 | K18-4(C-11) | "서명 없는 모듈" → "서명 검증을 통과하지 못한 모듈" |
| 7절 Logjam DHParameters | K19-8 | "(Apache 2.4.8 이상)" → "(Apache 2.4.8 이상 + OpenSSL 1.0.2 이상)" |
| 7절 웹 로그 awk 행 | K12-8(cross-k17-fix) | Nikto UA `(Nikto/2.5.0)` → `Nikto 2.1.x의 UA (Nikto/2.1.6)(2.5.0 기본은 브라우저 문자열)` |
| 10.1 Snort 변수 | K16-2(B-1) | HOME_NET any + EXTERNAL_NET !$HOME_NET → !any로 설정 오류, 둘 다 any |
| 10.1 dsize·fragbits 행 | K16-5(B-3·C-4) | dsize는 개별 패킷 기준·재조립 스트림 패킷엔 안 맞음, Tiny fragment 예 `alert ip … fragbits:M; dsize:<25;`(ip로 두어 TCP·UDP 무관) |
| 10.2 conntrack 행 | K16-10(C-2) | 옛 문법 `-m state --state ESTABLISHED,RELATED`도 같은 뜻 |
| 11.1 Nessus | K17-2(보완 1) | CVSS 구간에 "v3 이상 기준", v2면 Critical 10.0뿐·High 7.0~9.9 |
| 11.1 nikto 옵션 | K17-3(보완 2·3) | -Tuning에 2.5.0의 d 웹 서비스·e 관리 콘솔, -Format에 csv·json·txt·xml |
| 11.1 Nikto 흔적 | K17-3(오류 1) | UA 판 2.5.0 → 2.1.6, "2.1.x까지 기본값, 2.5.0부터 브라우저(Chrome) 문자열이라 UA만으로 판정하지 않음", 근거를 대량 요청·404로 |
| 11.1 NSE 스크립트 | K19-8 | sslv2-drown은 `vulns:` 아래 소문자 `state: VULNERABLE` |
| 11.1 ntpdc monlist | K19-10 | disable monitor 단서: restrict에 limited가 있으면 목록 수집 유지, 실제 차단은 noquery |
| 11.2 Tripwire | K17-5(오류 2) | `-t` 보고 수준 0~4, 기본 REPORTLEVEL 3은 Object Summary 생략·Object Detail에 * 줄만 |
| 11.3 rkhunter 설정 | K17-9(오류 3) | `ALLOW_SSH_PROT_V1=2` 추가와 0/1/2 뜻(데비안 기본 2) |
| 13절 strace | K18-7(C-8) | `trace=process,file,network` → `trace=%process,%file,%network`, %는 호출 묶음(옛 표기 동작하나 비권장) |
| 13절 ls -lZ | K20-4(보완 12) | RHEL 8 이상 형식, RHEL 7 이하는 크기·시각 없이 컨텍스트 |
| 13절 심화(루트킷 교차 관점) | K18-4(의견 2) | "시스템의 ss에는 연결 0개" → "시스템의 netstat에는" |

- 대조했으나 그대로 맞아 두지 않은 것: twprint `-t 4`, AIDE 종료 코드·NORMAL·PERMS, Tripwire 종료 코드(8 오류), http_uri 정규화, recent hitcount·connlimit, busybox netstat 행, Squid IOC 검색, xferlog·vsftpd, lastlog, 라이브 수집(ss -antup)·dd 행, rpm changelog·lsof DEL, env x Shellshock 시험, 'udp src port 123'.
- AIDE LOG 그룹(+sha256)은 k99에 행이 없어 추가하지 않았다(지시: 다른 값만 고침). 필요하면 11.2 AIDE 규칙 행에 `LOG = p+u+g+n+i+ftype+growing+s+sha256` 한 항목을 더할 수 있다.
- K21은 k99에 행이 없다(그대로).

## 2) k01 → k18 링크
- k01 12절(침해가 의심되는 서버의 초동 점검 시나리오) 끝, .trap 뒤 13절 앞에 한 문단: 이 절의 이벤트 ID·명령 출력을 엮어 다섯 시나리오를 재구성하는 연습은 실기 18장에서. 다섯 시나리오 이름은 장 첫 등장이라 원어 병기(4건).

## 3) 색인
- book/silgi/build_index.py: concepts/kNN-*.html·problems/kNN-*-problems.html을 모아 페이지 머리(`실기편 · PART n 파트명 · Knn`)의 파트명으로 묶고, 부록은 맨 뒤. 열: 장·제목·개념(실습)편·문제편. 머리에 책 첫 페이지·필기편 색인 링크.
- book/silgi/index.html: 22장(K01~K21, K99), 7묶음. 기존 클래스만(book-head, lead, tbl-wrap, td.c/th.c).
- book/index.html: book-head, lead, .cards/.card 두 개(.tag.pilgi·.tag.silgi), ol.steps 읽는 순서. 기존 클래스만.
- book/pilgi/build_index.py 재실행: 31섹션, 결과 파일 변경 없음.

## 기존 경고(이번에 손대지 않음)
- k01 13행(도입 lead) LAN 원어 병기 누락 1건 — 이번 작업 전부터 있음.
- pilgi/index.html check_terms 누락 11·옛표기 1·보류 2 — 섹션 제목을 그대로 나열한 색인이라 생긴 것(생성기 산출물, 이전과 같음).

## 필기 정정 후보
없음.

## GLOSSARY 추가 후보
없음.
