상태: 완료

# K10 학생 검토 반영 (P5)

입력: `reports/k10-student.md`(지적 29건). 대상: `silgi/concepts/k10-app-protocols.html`(144,072 → 159,744바이트), `silgi/problems/k10-app-protocols-problems.html`(64,606 → 72,660바이트). 원본 사본: scratchpad `k10-student-fix/`.

완료 지점: 전부 완료(개념편 #1~#18, 문제편 #19~#29, 정답표, 그림 렌더, 검사)

## 지적별 반영 결과

| # | 지적 | 결과 | 반영 내용 |
|---|---|---|---|
| 1 | tcpdump DNS 응답 표기(`*`, `-`, `1/0/0`) | 반영 | 4절 표 앞에 "tcpdump의 DNS 표기" 문단: `+`=rd, `[1au]`, `*`=aa, `-`=ra 꺼짐, `a/b/c`=답·권한·추가 수, 괄호=메시지 바이트, 오류 rcode 위치 |
| 2 | TTL 217 단정 근거 | 반영 | 장면 B: 출력 한 번으로는 알 수 없음 → 몇 초 뒤 재질의(TTL 감소) 또는 권한 서버에 직접 물어 비교. aa 부재도 근거로 |
| 3 | "언제나 포트 53" 단정 | 반영 | 캡처에 목적지가 다른 사전 질의 2줄 추가(길이 45·40 검산), 표에 "여러 질의로 판단, 가능하면 query-source 설정으로 확인" |
| 4 | RRSIG 화살표 정렬 | 반영 | 화살표 줄 삭제, ①~⑨ 필드 표(타입·알고리즘 13=ECDSA P-256/SHA-256·라벨 수·원래 TTL·만료·시작·키 태그·서명자·서명값)로 교체 |
| 5 | 그림 K10-6 ID 훑기 위치 | 반영 | 축 위 0.3~0.8ms 붉은 괄호 + 점선 연결, 상자 문구에 "0.3~0.8 ms", 캡션에 눈금 비율 아님 명시. 렌더 확인 |
| 6 | 1절 예시가 SNMP | 반영 | 그림 K10-2 아래 줄과 4줄 골격 예시를 2절 DNS 열린 리졸버로 교체. 렌더 확인 |
| 7 | aa·ad 갑툭튀 | 반영 | 2절 정의에 qr·rd·ra·aa 풀이, ad는 4절에서 쓴다고 예고 |
| 8 | TLS·DTLS 10161/2 | 반영 | 7절 PDU 표 뒤 한 문단(10161 요청·10162 트랩, 실무 드묾) |
| 9 | DAI 1절 | 반영 | 그림 K10-1 캡션에 "DHCP 열의 방어 기능들은 10절" (원어 병기는 10절 첫 등장 유지) |
| 10 | expose_php·WebDAV | 반영 | 그림 K10-10 캡션에 ServerSignature Off, X-Powered-By=PHP의 expose_php = Off, SameSite=CSRF 완화. WebDAV 괄호 풀이 |
| 11 | pid 괄호 문장 | 반영 | 괄호 빼고 "주의:" 문단으로 분리 |
| 12 | systemctl stop 이유 | 반영 | 주석: 실행 중이면 종료 시 영속 파일을 다시 써서 createUser 줄이 사라짐 |
| 13 | U-58 답안 예 | 반영 | 9절에 U-58 4줄 골격 tip 신설 |
| 14 | AXFR·IXFR | 반영 | AXFR(전체 영역 전송), IXFR(Incremental Zone Transfer, 증분 영역 전송) |
| 15 | DS·DNSKEY | 반영 | DNSKEY=영역 공개키 레코드, DS(Delegation Signer)=부모 영역의 그 키 해시, 신뢰 사슬 한 문장 |
| 16 | TCP Wrapper·trap2sink | 반영 | 각각 괄호 풀이 |
| 17 | 그림 K10-13 위 여백 | 반영 | viewBox 0 68 720 150. 렌더 확인 |
| 18 | 10절 동기 | 반영 | `.motive` "왜 DHCP에는 인증이 없나"(인증 옵션은 표준에 있으나 거의 안 쓰임 명시) |
| 19 | Q19 재귀/반복 구간 | 반영 | 2절에 "두 가지 질의" 문단: 정의 + 스텁→캐시=재귀(rd 켬), 캐시→루트·TLD·권한=반복(rd 끔) |
| 20 | Q22 수동 모드 서버 방화벽 | 반영 | 그림 K10-12 캡션과 6절 tip에 능동=클라이언트 쪽, 수동=서버 쪽(수동 포트 범위), pasv_min_port·pasv_max_port |
| 21 | Q21 NSEC·가용성 | 반영 | 4절 함정에 출처 인증·무결성·NSEC/NSEC3 부재 증명, 기밀성·가용성 미제공 |
| 22 | Q28 HSTS·ServerSignature | 반영 | 5절 curl 해설에 HTTPS·리다이렉트·HSTS(Strict-Transport-Security), 캡션에 ServerSignature Off. tip·핵심 정리에도 |
| 23 | Base64·ASCII 손 디코딩 | 반영 | 5절 `.deep` "도구 없이 Base64와 ASCII 16진 읽기"(예: YWRt → adm, 문제 답과 다른 값), 7절 덤프 해설에 ASCII 연결 |
| 24 | Q26 개념 예시 재사용 | 반영(교체) | 새 서버·영역(hanbit.example, 198.51.100.153). [A] ra 없이 캐시 답 + 10초 뒤 TTL 감소 → allow-query-cache 개방·캐시 스누핑, [B] 외부 nsupdate 성공 → U-51, [C] AXFR(새 값). 근거로 개념편 2절에 캐시 스누핑·allow-query-cache 조치, 3절에 nsupdate 성공/REFUSED 예시 추가. 배점 5×3+1=16 유지 |
| 25 | Q6 정의 문장 재사용 | 반영(교체) | tcpdump 7줄(새 이름 kd81·p0zw, mall.example)을 주고 ㉠ 공격 이름 2점 ㉡ 위조 응답 `0/1/1`이 심는 것(NS 위임) 1점. 길이 35·46·73 검산 |
| 26 | Q15가 Q17과 정답 중복 | 반영(교체) | msgFlags 읽기: (가) 05=authNoPriv, (나) 03=authPriv(응답이라 04 꺼짐), ㉢ 평문으로 읽히는 쪽 (가). 근거로 8절에 Reportable 비트(요청만 켬)·하위 2비트로 판정·02 단독 불가 추가 |
| 27 | Q31·Q27 구조 동일 | 반영 | Q31에 dhcp01 고갈 로그(무작위 MAC 3,862건, 같은 PC Discover에 no free leases) + 가짜 서버 Offer 하나만 → 고갈→가짜 서버 연계 읽기. 채점 3+3+2+3+3+2=16, 조치에 limit rate·포트 보안 추가. Q27은 사전 질의 2줄 추가(#3과 연계) |
| 28 | Q30 10.10.5.10 출처 | 반영 | 지문에 서비스용 203.0.113.30·관리망 10.10.5.10 두 인터페이스 명시, 모범답안 주석 "(주소는 예시)" 삭제 |
| 29 | Q29 public_html | 반영 | Q29 해설과 개념편 6절(주의 문단)에 UserDir·public_html·웹셸 의심 근거 |

추가(검토의 "출제되지 않은 주제"와 브리프 지시):
- 401 vs 403: Q7에 응답 `403 Forbidden`을 붙여 ㉡ "비밀번호 오류인가" 판단 1점(㉠ 2점). 개념편 5절 함정을 RFC 의미대로 정밀화(401=유효한 자격 증명 없음+WWW-Authenticate, 403=접근 거부·자격이 있어도 권한 부족, 인증과 무관한 거부에도 쓰임). Apache는 인가 실패에도 401을 줄 수 있어 해설은 "비밀번호 오류(401)가 아니라 접근 거부"까지만 단정.
- 8절 USM/VACM 명료화: "어느 단계에서 막혔나" 4단계 표(사용자·HMAC/시각·복호화=USM, OID·수준 허용=VACM, 각 오류 표시), access 줄 8칸 중 판정에 쓰는 칸 안내, rocommunity/rouser가 줄이는 줄 정정(rouser는 com2sec 미포함).
- Q1 응답 ID를 개념편 장면 B와 다르게(7744 → 30518). Q24 지문에서 "USM" 이름을 빼 Q23 답 노출 방지.
- 핵심 정리(11절)에 allow-query-cache, nsupdate, HSTS·ServerSignature·expose_php, 401/403, 방화벽 부담, msgFlags 비트 추가.

## 배점·정답표
- 문항 31(단답 18·서술 7·실무 6) 유지. 바뀐 문항 배점 합: Q6 2+1, Q7 2+1, Q15 1×3, Q26 5×3+1, Q27 2+4+(2+2)+6, Q31 3+3+2+3+3+2 — 모두 만점과 일치.
- 빠른 정답표 06·07·15·26·31 값 갱신(위치 유지).

## 검사
- 태그 짝·id 중복: 두 파일 오류 0. SVG XML 파싱: 개념 24개·문제 1개 모두 통과.
- 렌더: 그림 K10-2, K10-6, K10-12, K10-13 확인(겹침 없음).
- `check_terms.py`: 남은 항목은 모두 원본에도 있던 것(개념: 취약점 lead, KISA 비괄호, "접근 제어" 2회[가이드 원문 맥락]; 문제: 취약점 lead, FTP 바운스 비괄호, 인정 답안의 "오픈 리졸버"). 이번 수정으로 생긴 누락 0.
- `--parens`: 개념 0, 문제 수식(겹침) 1(원본부터 있던 것). `--splits`: 0.

## 확인 필요
- 없음(사용한 사실: tcpdump DNS 출력 형식, nsupdate 성공 무출력/`update failed: REFUSED`, BIND allow-query-cache 동작과 ra 비트, SNMPv3 reportableFlag·privFlag 규칙, RFC 9110의 401/403 의미, vsftpd pasv_min_port/pasv_max_port, net-snmp 영속 파일 재작성. 모두 1차 자료 기준으로 기억하나 실제 장비 재확인을 원하면 "BIND에서 allow-recursion 거부·allow-query-cache any일 때 캐시 답의 dig 출력에 WARNING 줄이 함께 찍히는지"가 가장 검증 가치가 큼).

## GLOSSARY 추가 후보
- 캐시 스누핑	DNS Cache Snooping
- 증분 영역 전송	Incremental Zone Transfer	IXFR
- 위임 서명자	Delegation Signer	DS
- 참조(DNS)	Referral

## 다음 사람에게
- Q26의 [A]는 "답이 왔으니 열린 리졸버"라는 함정을 노린 상위 난도 문항이다. 개념편 2절 allow-query-cache 항목이 근거이니 함께 유지할 것.
