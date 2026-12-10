상태: 완료
담당 파일: book/reports/k17-review.md (검수 대상: book/silgi/concepts/k17-check-tools.html = C, book/silgi/problems/k17-check-tools-problems.html = P. 원고는 고치지 않음)

## 완료 지점
- 확인 필요 10건, 필기 정정 후보 3건, k03 rkhunter·chkrootkit 문구, 개념편 1~11절, 문제 01~30 전부 판정. 남은 일 없음.

## 확인 방법
- 패키지 원문: 집필자가 풀어 둔 Ubuntu noble 패키지(tripwire 2.4.3.7, aide 0.18.6, chkrootkit 0.58b, rkhunter 1.4.6, nikto 2.1.5)의 man·스크립트·i18n·바이너리 문자열을 다시 grep.
- 소스 원문(curl로 받아 grep): Nikto 2.5.0 태그(nikto.pl, nikto_core.plugin, nikto_headers.plugin, nikto_httpoptions.plugin, nikto.conf.default, db_tests), Nikto 2.1.6 nikto.conf, Open Source Tripwire master(twcmdline.cpp, textreportviewer.cpp/.h, fsstrings.cpp, fspropset.h, twstrings.cpp), chkrootkit ifpromisc.c.
- WebFetch: tenable.com 플러그인 5개 페이지, Tenable 문서 RiskMetrics.
- 행 번호는 HTML 파일의 행 번호다.

## 1. "확인 필요" 10건 판정

| # | 항목 | 판정 | 근거 |
|---|---|---|---|
| 1 | Nikto 2.5 맺음 줄, 보안 헤더 문구, (GMT9) | 맞음(헤더 2번째 줄은 뒷문장 생략) | nikto.pl 2.5.0:197 `+ $COUNTERS{'totalrequests'} requests: … error(s) and … item(s) reported on remote host`. nikto_headers.plugin:172 `: The anti-clickjacking X-Frame-Options header is not present.` / :412 `: The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type.` `(GMT$GMTOFFSET)`는 gmt_offset()이 9를 돌려주므로 `(GMT9)`. |
| 2 | 2.5에서 OSVDB 접두어가 빠짐 | 맞음(단서 필요 없음) | 2.5.0은 `+ 메시지 See: 참고`(nikto_core.plugin:3145) 형식. db_tests 2번째 칸이 URL로 바뀜. 다만 일부 시험은 참고 칸에 `OSVDB-561`이 남아 `See: OSVDB-561`로 찍힌다(/server-status). "줄 앞에 붙였다"는 원고 서술은 그대로 옳다. |
| 3 | Nessus 플러그인 ID·이름, 위험도, CSV의 None | ID·이름 5개 모두 맞음. 41028 위험도는 CVSS 판에 따라 다름(아래 부정확 4) | tenable.com/plugins/nessus/41028·10079·11213·10107·19506. 41028: CVSS v2 7.5 High / v3 5.9 Medium. 10079: v2 5.0 / v3 5.3 Medium. 11213: v2 5.0 / v3 5.3 Medium. Solution 문구도 원문과 일치. CSV의 Info = "None"은 기억 근거(미확인)로 적합. |
| 4 | Nessus 2005년 3.0 비공개, OpenVAS 분기 | 적합(기억 근거, 미확인) | 2005년 10월 발표·12월 3.0 출시, OpenVAS는 GPL이던 2.2 계열에서 분기. 원고 문장 유지. |
| 5 | Tripwire Object Detail 속성 이름과 `*` | 이름·`*` 맞음. 표시 순서와 "보고 수준 3" 서술은 틀림(오류 2, 부정확 1) | fsstrings.cpp: Object Type, Device Number, File Device Number, Inode Number, Mode, Num Links, UID, GID, Size, Access Time, Modify Time, Change Time, Block Size, Blocks, CRC32, MD5, SHA, HAVAL. textreportviewer.cpp:1415 바뀐 속성 앞 `*`. |
| 6 | Tripwire --check 종료 코드 2 | 2 = 삭제(removed). man의 "2 modified"는 오기 | twcmdline.cpp:1566 주석 `1 = added files / 2 = removed files / 4 = changed files / 8 = ERROR_IC`. |
| 7 | AIDE 요약 문자열 칸 배치 | 맞음 | aide.conf(5) 0.18.6: YlZbpugamcinHAXSEC, 점검 안 한 속성은 빈칸, 같음 `.`, 새 파일 전부 `+`, 삭제 전부 `-`. C 908~910행·P 415~419행의 문자열을 칸별로 대조해 일치. (참고: 무시된 속성은 `:`로 찍힌다 — 원고에 없어도 무방.) |
| 8 | chkrootkit 0.58 lkm 블록 줄 순서 | 맞음 | 스크립트 lkm(): started → Adore → sebek → knark → `Searching for for hidden processes with chkproc... ` → `_warn "chkproc: Possible LKM Trojan installed:\n$files\n"` → `for hidden directories using chkdirs` → `Checking \`lkm'...` finished. ifpromisc 줄 형식 `eth0: PROMISC PACKET SNIFFER(/usr/sbin/tcpdump[2210])`도 ifpromisc.c ife_print()와 0.58 바이너리 문자열로 확인. |
| 9 | RHEL httpd changelog 줄 형식 | 예시로 무방(미확인) | 실제 RHEL changelog도 `- Resolves: #번호 - CVE-… httpd: …` 꼴. Bugzilla 번호는 예시임을 P30 머리말 "(값은 예시다)"가 덮는다. CVE-2021-44790이 2.4.52에서 고쳐진 mod_lua 취약점이라는 사실은 맞음(기억 근거). |
| 10 | Nikto -Format 2.5 추가 형식 | 맞음 | nikto_core.plugin:2969 csv, json, htm, nbe, sql, txt, xml. "csv, htm, txt, xml 등"은 유지 가능, json을 넣으면 더 정확. |

## 2. 오류 (4건)

- [심각도: 오류] C 426~434행(3절 "Nikto가 남기는 흔적" 문장·로그 4줄·해설), C 472행(답안 골격 ②), C 1385행(10절 웹 로그), C 1457행(11절 "User-Agent에 Nikto") — Nikto 2.5.0의 기본 User-Agent는 `Nikto/2.5.0`이 아니다. 2.5.0부터 기본값이 일반 브라우저 문자열로 바뀌었다. 같은 절의 출력 예는 `- Nikto v2.5.0`인데 로그는 `Mozilla/5.00 (Nikto/2.5.0) (Evasions:None) (Test:…)`라 서로 맞지 않는다. — 수정안: 로그의 판을 `Nikto/2.1.6`으로 바꾸고(4곳 + 1385행), 432행 해설 끝에 "이 형식은 2.1.x까지의 기본값이다. 2.5.0부터는 기본 User-Agent가 일반 브라우저(Chrome) 문자열이고, 옛 형식은 설정 파일 nikto.conf의 USERAGENT 예시로만 남았다. 그래서 User-Agent에 Nikto가 없어도 짧은 시간의 대량 요청과 404 다수로 판정한다. 공격자는 -useragent로도 바꾼다"를 넣는다. 426행 "기본 User-Agent에 자기 이름을 넣는다" → "2.1.x까지는 기본 User-Agent에 자기 이름을 넣었다". 1457행 → "옛 판(2.1.x)은 User-Agent에 Nikto". — 근거: nikto.conf.default 2.5.0:18~19 `# Example: USERAGENT=Mozilla/5.00 (Nikto/@VERSION) (Evasions:@EVASIONS) (Test:@TESTID)` / `USERAGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/74.0.3729.169 Safari/537.36`. 2.1.6 nikto.conf:16은 Nikto 형식.
  - 같은 사실이 걸린 다른 장(고치지 않음): book/silgi/concepts/k12-web-server-sec.html 1270행(`Mozilla/5.00 (Nikto/2.5.0) (Evasions:None)`), book/pilgi/vol2-concepts/s17-logs-audit-tools-concept.html 1441~1442행, book/pilgi/vol2-concepts/s23-web-security-concept.html 1689~1693행. 모두 판 숫자만 `2.1.6`으로 바꾸면 된다.
- [심각도: 오류] C 716행 "형식은 보고 수준 3 기준", C 675~690행(Object Summary), C 699~701·704행(바뀌지 않은 속성 줄), 그림 K17-12(729~733행 "다섯 부분"), P 351~379행(문제 26 지문) — 보고 수준 3(기본값, concise)은 Object Summary를 찍지 않고 Object Detail에는 바뀐 속성만 찍는다. 원고처럼 Object Summary가 있고 `Object Type`·`Mode`·`UID`·`Modify Time` 같은 같은 값 줄이 함께 나오는 것은 수준 4(full)다. "Modify Time은 같은데"라는 핵심 판독(C 722행, P26 (2))이 수준 3 보고서에서는 줄 자체가 없어서 성립하지 않는다. — 수정안: 716행을 "형식은 보고 수준 4(`twprint --print-report -t 4`) 기준이고 일부를 줄였다. 기본값인 수준 3은 Object Summary를 생략하고 Object Detail에 바뀐 속성(* 줄)만 찍는다. 그 경우 Modify Time 줄이 없다는 것이 곧 mtime이 같다는 뜻이다"로. 568행 명령에 `-t 4`를 붙인다. 576행 "-t 0~4" 뒤에 "(0 한 줄, 1 파싱용, 2 요약, 3 간결, 4 전체)" 추가. P26 지문 머리말에 "(보고 수준 4로 출력)"을 넣는다. — 근거: textreportviewer.cpp:366~377(`if (CONCISE_REPORT != mReportingLevel) OutputObjectSummary();`), :1401(`if (FULL_REPORT != mReportingLevel) { if (!pv || !pv->ContainsItem(j)) continue; }`), textreportviewer.h:92 enum(SINGLE_LINE, PARSEABLE, SUMMARY_ONLY, CONCISE_REPORT, FULL_REPORT), twconfig(4) REPORTLEVEL 기본 3.
- [심각도: 오류] C 1255행 `ALLOW_SSH_PROT_V1=0` ↔ C 1305행 `Checking if SSH protocol v1 is allowed [ Not set ]`, C 1263행 해설 — 설정과 출력이 맞지 않는다. 값이 0이고 sshd_config에 Protocol 줄이 없으면 결과는 `[ Warning ]`이다. `[ Not set ]`은 값이 2일 때만 나온다(데비안 기본 설정이 2). — 수정안: 1255행을 `ALLOW_SSH_PROT_V1=2`로 바꾸고 1263행에 "ALLOW_SSH_PROT_V1은 0 불허, 1 허용, 2는 sshd_config에 Protocol 줄이 없어도 경고하지 않음(요즘 OpenSSH는 프로토콜 1 자체가 없어 데비안 기본값이 2)"를 넣는다. — 근거: rkhunter 1.4.6 스크립트 17446~17462행(`elif [ $ALLOW_SSH_PROT_V1 -eq 2 ]; then … --result UNSET … else … --result WARNING`), /etc/rkhunter.conf 323행 `ALLOW_SSH_PROT_V1=2`와 그 위 주석.
- [심각도: 오류] P 429행(문제 27 모범답안 (3) 첫 항) — "덧붙이기만 허용하고 줄어듦·중간 변경은 잡는 그룹: `LOG = p+u+g+n+i+ftype+growing+s`". 이 그룹에는 해시가 없으므로 중간 줄을 고친 변경(크기 그대로)은 잡지 못한다. growing이 "옛 크기까지의 해시가 같을 때만 무시"하는 동작은 해시 속성이 그룹에 있을 때만 일어난다. 채점 기준(수정 줄 1점)의 정답이 설명과 다른 동작을 한다. — 수정안: `LOG = p+u+g+n+i+ftype+growing+s+sha256`으로 바꾸거나, 문장을 "크기 감소를 잡는 그룹(중간 변경까지 잡으려면 +sha256)"으로. C 816행 `LOG` 정의와 C 831행 해설도 같이 고친다(아래 부정확 5). — 근거: aide.conf(5) 0.18.6 571~589행(growing은 size·bcount·atime·mtime·ctime·hashsums 각각에 대해 그 속성이 점검될 때의 변화를 무시).

## 3. 부정확 (7건)

- [심각도: 부정확] C 699~707행(Object Detail 줄 순서), P 373~379행(문제 26) — 속성은 Object Type, (Device Number,) Inode Number, Mode, (Num Links,) UID, (GID,) Size, Modify Time, Blocks, CRC32, MD5 순으로 찍힌다. 원고는 Mode·UID가 Inode Number 앞에 있다. — 수정안: `Inode Number` 줄을 `Object Type` 바로 아래로 올린다(C, P 모두). — 근거: fspropset.h:77~95 enum 순서(PROP_FILETYPE, DEV, RDEV, INODE, MODE, NLINK, UID, GID, SIZE, ATIME, MTIME, CTIME, BLOCK_SIZE, BLOCKS, GROWING_FILE, CRC32, MD5, SHA, HAVAL), textreportviewer.cpp:1398 `for (int j = 0; j < iNumProps; j++)`.
- [심각도: 부정확] C 725행 — "비트를 더한 값(추가 1, 변경 4 등)" → "추가 1, 삭제 2, 변경 4를 더한 값이고 8은 점검 중 오류다(man 페이지에는 2도 'modified'로 적혀 있으나 오기다)". AIDE와 같은 규칙이라는 점을 한 구절로 이어 주면 P07 해설과도 맞는다. — 근거: twcmdline.cpp:1566~1570.
- [심각도: 부정확] C 380행, P 445행(문제 28 지문) — 2.5.0의 TRACE 문구는 `/: HTTP TRACE method is active which suggests the host is vulnerable to XST.`다. 원고의 `…is active, suggesting the host is vulnerable to XST`는 2.1.x 문구다. 문제편 머리말(P 13행)이 "Nikto 2.5의 설명서를 따른다"고 했으므로 맞춘다. — 수정안: 두 곳 모두 2.5.0 문구로. — 근거: nikto_httpoptions.plugin 2.5.0:173.
- [심각도: 부정확] C 275행·282행(41028 "High"), 그림 K17-4 C 206행("High 1 | Medium 2"), P 499행(문제 30 (나) High) — 플러그인 41028은 CVSS v2 기준 7.5(High), v3 기준 5.9(Medium)다. 원고의 등급표(그림 K17-6)는 v3 구간(Critical 9.0~10.0)인데 예시 위험도는 v2 기준이라 한 화면에서 기준이 섞인다. — 수정안: 282행에 "이 플러그인은 CVSS v2 기준 7.5(High), v3 기준 5.9(Medium)다. 스캐너의 위험도 기준 설정에 따라 다르게 보인다"를 넣고, 표는 그대로 둔다(문제 30의 우선순위 판단은 "설정에서 실제 확인됨"이 근거라 영향 없음). — 근거: tenable.com/plugins/nessus/41028 Risk Information.
- [심각도: 부정확] C 816행 `LOG = p+u+g+n+i+ftype+growing+s`, C 831행 "LOG의 growing은 크기·시각이 커지는 변화와 '기존 길이까지의 해시가 같은' 덧붙이기를 무시한다" — 이 그룹에는 시각도 해시도 없어서 해설이 설정과 맞지 않는다. — 수정안: 816행을 `LOG = p+u+g+n+i+ftype+growing+s+sha256`으로 바꾸고 831행은 그대로 두되 "시각" 대신 "크기"만 남긴다(또는 +m+c도 넣는다). — 근거: 오류 4와 같음.
- [심각도: 부정확] P 78~79행(문제 05 모범답안 (2)), P 534행 빠른 정답표 "inode" — 지문은 "내용을 바꾼 뒤 touch로 mtime을 되돌렸다"다. 제자리에서 내용을 고치면 inode 번호는 그대로이므로 i는 "그래도 탐지되는 이유"로 보장되지 않는다. — 수정안: (2) 예시에서 i를 빼거나 "i(새 파일로 바꿔치기한 경우에만)"로 한정하고, 정답표의 "inode"를 "블록 수"로. — 근거: 개념편 C 507행("제자리에 덮어쓰면 유지")과의 일관성.
- [심각도: 부정확] book/silgi/concepts/k03 1136~1143행(K17 원고 아님, 고치지 않음) — `# chkrootkit | grep INFECTED`의 출력을 `Checking \`ps'... INFECTED`로 붙여 적었는데, 일반 모드는 `printf "%-60s"`로 정렬해 `Checking \`ps'...` 뒤에 공백이 길게 들어간다. 붙은 형식은 `-q`의 출력이다. 또 해설의 "nothing found"는 0.58 스크립트에 없는 문구다(있는 것은 not found, not tested, nothing deleted, started/finished, Searching for …). — 수정안: 명령을 `chkrootkit -q`로 바꾸거나 출력에 정렬 공백을 넣고, "nothing found" → "not found". — 근거: chkrootkit 0.58b 스크립트 2774행 printf_fmt, 3040~3045행(quiet 모드 `echo "Checking \`${cmd}'... INFECTED"`).

## 4. 보완 (5건)

- [심각도: 보완] C 250행·그림 K17-6·P 215행(문제 17 해설) — "구간은 CVSS 명세의 정성 등급"은 v3.x·v4 기준이다. Nessus가 v2 기준으로 설정되면 Critical은 10.0뿐이고 High가 7.0~9.9다. — 수정안: 250행에 "(CVSS v3 이상 기준. v2 기준으로 설정된 스캐너는 Critical 10.0, High 7.0~9.9)" 한 구절. 문제 17은 지문에 "CVSS v3 기준"을 넣으면 정답이 유일해진다(v2 기준이면 9.1이 High). — 근거: docs.tenable.com/nessus RiskMetrics 표.
- [심각도: 보완] C 349행, P 226행 — 형식 목록에 json을 넣는다("csv, htm, json, txt, xml 등"). — 근거: nikto_core.plugin 2.5.0:2969~2976.
- [심각도: 보완] C 355~363행 -Tuning 표 — 2.5.0에는 `d` WebService, `e` Administrative Console이 더 있다. 표 아래에 한 줄. — 근거: db_tests 2.5.0 머리말.
- [심각도: 보완] C 377행 — 실제 줄은 "not set." 뒤에 "This could allow the user agent to render the content of the site in a different fashion to the MIME type."가 이어진다. 388행의 "줄 끝에 참고 URL이 붙는다" 옆에 "설명 문장이 더 붙는 줄도 있다"를 넣으면 된다.
- [심각도: 보완] C 1244행 부근 — rkhunter `--rwo`로 화면에 나오는 형식(`Warning: The file properties have changed:` 다음 줄 `         File: …`)을 한 번 보여 주면 K03 8절의 예와 이어진다. 현재는 로그 형식만 있다.

## 5. 필기 정정 후보 3건 판정 (book/pilgi/vol2-concepts/s17-logs-audit-tools-concept.html — 고치지 않음)

- [심각도: 오류] s17 개념편 1209행 "$(ReadOnly): 바뀌면 안 되는 파일. 권한·소유자·크기·시각·해시 등을 모두 본다" — ReadOnly = `+pinugtsdbmCM-rlacSH`로 ctime·atime·SHA·Haval을 보지 않는다. — 수정안: "$(ReadOnly): 바뀌면 안 되는 파일. 권한·소유자·inode·크기·수정 시각(mtime)·CRC-32·MD5를 본다(ctime·atime·SHA는 빠져 있다)". 문제편 586행 "대부분의 속성을 감시한다"는 그대로 두어도 된다. — 근거: twpolicy(4) 2.4 Value 줄, fsstrings.cpp STR_FS_PARSER_READONLY_VAL `+pinugsmtdbCM-raclSH`.
- [심각도: 오류] s17 개념편 1211행 "M·S(MD5·SHA 해시) 등이다. MD5는 충돌 공격이 알려져 있으므로 SHA-2 계열 해시를 함께 고른다" — Open Source Tripwire 2.4의 해시 속성은 C(CRC-32), M(MD5), S(SHA), H(Haval) 넷뿐이고 S는 SHA-1이다. 고를 SHA-2 속성이 없다. — 수정안: "…C·M·S·H(CRC-32·MD5·SHA-1·Haval 해시) 등이다. 해시를 하나만 믿지 않도록 둘 이상을 함께 고른다. SHA-256·SHA-512를 쓰려면 AIDE 같은 도구를 쓴다." — 근거: twpolicy(4) 속성 표(`S SHA hash value`), fspropset.h(PROP_CRC32, MD5, SHA, HAVAL).
- [심각도: 부정확] s17 개념편 1365행 `Checking \`lkm'...   1 process hidden for ps command` — chkproc의 문구는 `You have     1 process hidden for ps command`다. — 수정안: 옛 판 형식을 유지한다면 `Checking \`lkm'...   You have     1 process hidden for ps command`(다음 줄 `chkproc: Warning: Possible LKM Trojan installed`), 0.58 형식으로 바꾼다면 K17 C 1128~1138행처럼. 1364행 `Checking \`sniffer'... eth0: PROMISC`는 옛 판 형식 예로 무방(0.58은 WARNING 블록). — 근거: chkproc 바이너리 문자열 `You have % 5d process hidden for ps command`, 0.58b 스크립트 393행. 옛 판의 둘째 줄 문구는 기억 근거.

## 6. K03 검수 때 기억 근거로 남은 rkhunter 문구

- 확인 완료, 수정 불필요: `Warning: The file properties have changed:` / `File: $1`(i18n/en 290~291행), `Found preloaded shared library: $1`(611행), `--sk`·`--rwo` 뜻, `Current hash:`/`Stored hash :`/`Current inode: … Stored inode: …`/`Current size: … Stored size: …`(301~317행), `Network $1 port $2 is being used${3}. Possible rootkit: $4`와 `Use the 'lsof -i' or 'netstat -an' command to check this.`(585~586행), `Account '$1' is root equivalent (UID = 0)`(478행), SSH 세 줄(519~521행), backdoorports.dat `1524:Possible FreeBSD (FBRK) Rootkit backdoor:TCP:`·`31337:Historical backdoor port:TCP:`. K17 C 1338~1349행, P 474~479행 모두 원문과 일치.
- K03의 chkrootkit 출력 줄은 위 부정확 7번.

## 7. 원문 대조로 맞다고 확인한 것(다시 볼 필요 없음)

Tripwire: 마스크 6개 값, 속성 글자, 정지점·recurse=0·"한 객체에 규칙 하나", -Z high 기본, severity 이름 33/66/100, 사이트 키·로컬 키 역할, 데비안 정책 첫 규칙 "Tripwire Binaries", cron 줄, 보고서 문자열(Report created on, Database last updated on, Total objects scanned, Total violations found, Modified object name, Property/Expected/Observed, No Errors, End of report), 투표 상자 문구, 해시 base64 길이(CRC32 6자, MD5 22자), twprint -h. AIDE: 메시지 문자열 전부, R·L·> 그룹 값, = 규칙의 "/로 끝나면 바로 아래 자식만", 암묵 ^, 종료 코드, growing·compressed. chkrootkit: 옵션, bindshell 포트 목록과 `infected ports: 31337` 형식, -r이면 sniffer·bindshell not tested, -q 출력 형식(P29), chkdirs 링크 수 조건, -s. rkhunter: 결과 라벨 전부, 요약 문구, DISABLE_TESTS 기본, HASH_CMD·PKGMGR 기본, --cronjob 설명, APT_AUTOGEN. Nikto: 옵션·Tuning·evasion, `OPTIONS: Allowed HTTP Methods:` 문구, 시험 번호 003584 /icons/README, 2.1.x db_tests 줄 형식(그림 K17-8). 계산: 1524 = 0x05F4(P29), 종료 코드 6·5(P07·P27·C), 문제 27 요약 문자열 18칸.

## 8. 문제편 정답 유일성

- 문제 17: 지문에 CVSS 판이 없어 9.1이 v2 기준이면 High다 → "CVSS v3 기준" 추가(보완 1).
- 문제 05: (2) 예시의 i 한정(부정확 6).
- 문제 26: 보고 수준·줄 순서(오류 2, 부정확 1). 정답 자체는 바뀌지 않는다.
- 문제 27: 모범답안 (3) LOG 그룹(오류 4). (1)·(2)는 맞음.
- 문제 28: 지문 문구만(부정확 3). 정답 영향 없음.
- 나머지 문제는 정답 유일, 해설과 개념편 일치.

## 9. 범위(실기 SECTION 14 / OUTLINE "다룰 것")

취약점 점검(nessus·nikto), 무결성 점검(tripwire·AIDE), 루트킷 점검(chkrootkit·rkhunter) 모두 설정과 결과 해석까지 다뤘다. 빠진 주제 없음.

## 의견 (확신 없는 것)

- 의견: C 128행 "Nmap은 … 취약점을 판정하지 않는다" — NSE의 vuln 범주 스크립트는 취약점을 판정한다. "기본 기능은"을 넣으면 안전하다.
- 의견: AIDE의 요약 문자열 옵션 `summarize_changes`는 0.17부터 DEPRECATED("0.19에서 옵션 삭제 예정")로 표시되어 있다(aide.conf(5) 211행). 0.19 이후 출력 형식이 바뀌었는지는 미확인. 문제편 머리말이 "AIDE 0.18"로 판을 밝혔으므로 지금은 문제없다.
- 의견: C 344행 `-id admin:Adm1n!pw` — 대화형 bash에서 `!p`가 히스토리 확장에 걸린다. 패스워드 예를 `!` 없는 값으로 바꾸거나 따옴표로 감싼다.
- 의견: C 278~279행 Solution 칸의 "n/a" — 실제 CSV 내보내기에서 Solution이 없는 Info 플러그인의 값이 "n/a"인지는 미확인(플러그인 페이지에는 Solution 절 자체가 없다).

## 마무리

상태: 완료
담당 파일: book/reports/k17-review.md
한 일: 확인 필요 10건 판정(맞음 7, 예시·기억 근거로 적합 2, 일부 틀림 1), K17 지적 16건(오류 4, 부정확 6, 보완 5 + K03 부정확 1), 필기 s17 정정 3건 확정(오류 2, 부정확 1), K03 rkhunter 문구 원문 확인, 의견 4건.
검사 결과: 패키지 원문·소스 대조로 판정. 오류 4건은 Nikto 2.5.0 기본 User-Agent, Tripwire 보고 수준 3/4 혼동, rkhunter ALLOW_SSH_PROT_V1 값과 출력 불일치, 문제 27 모범답안의 해시 없는 growing 그룹.
확인 필요: Nessus 2005년 3.0 비공개·OpenVAS 분기(기억 근거), Nessus CSV의 Info = "None"과 Solution "n/a"(미확인), RHEL changelog 줄 형식(예시), 옛 판 chkrootkit lkm 둘째 줄 문구(기억 근거), AIDE 0.19 이후 요약 문자열(미확인).
다음 사람에게: Nikto User-Agent 판 숫자는 K17 외에 k12 1270행, 필기 s17 1441~1442행, s23 1689~1693행에도 있다(2.5.0 → 2.1.6). Tripwire 보고서는 C와 문제 26을 같은 기준(수준 4, Inode Number가 Mode 위)으로 함께 고친다. AIDE LOG 그룹은 C 816·831행과 문제 27을 함께 고친다. 필기 s17 1209·1211·1365행은 s17 담당이 반영.
