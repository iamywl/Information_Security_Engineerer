상태: 완료
담당 파일: book/silgi/concepts/k16-security-devices.html, book/silgi/problems/k16-security-devices-problems.html
완료 지점: 개념편·문제편 모두 완료, 검사 통과(2026-12-08)

한 일:
- 개념(실습)편 16절, 약 184KB, 그림 K16-1~K16-26(26개), .deep 7개. 절: 1 보안장비 운영 지도 / 2 Snort 실행·snort.conf / 3 룰 헤더 작성 / 4 페이로드 옵션(content·offset/depth·distance/within·HTTP 버퍼·정규화·pcre) / 5 비페이로드 옵션(flow·flags·dsize·itype·sameip·fragbits) / 6 빈도 조절(threshold·detection_filter·event_filter·suppress) / 7 요구 사항→룰 작성 실습 6개 / 8 경보·alert_full 읽기와 대응 / 9 iptables 패킷 경로(DNAT 값 추적) / 10 규칙 작성(OUTPUT 통제 서버, 3구역 게이트웨이) / 11 확장 모듈(limit 토큰 버킷·hashlimit·recent·connlimit·time·iprange) / 12 -S·-L 목록, iptables-save, LOG 해석, nftables·firewalld·ufw 대응표 / 13 보안 솔루션 종류(+ModSecurity 룰 해석) / 14 운영(fail-open/close, 이중화, 정책 생명주기, 로그) / 15 장비 자체 취약점·탐지 회피 / 16 한눈에 정리.
- 예시 규칙 검산: 오프셋 창(그림 K16-4: A·B 일치, C·D 불일치), distance/within(그림 K16-5: P1 일치, P2·P3 불일치), flags 6패킷×5표기 일치표(K16-9), 빈도 4종(12건 → 3·4·1·9건, K16-10), FTP 익명 룰 5패킷 판정(K16-11), alert_full 페이로드 길이 412−20−32=360, limit 1/s·burst 5 토큰 시뮬레이션(13개 중 8개 허용, K16-17), recent hitcount 4(4번째부터 차단, --update 추가 기록 반영), 게이트웨이 5패킷 판정(K16-16), grep 집계 출력. 필기 s20 반영본과 일치: depth·within ≥ 패턴 길이(미만이면 로드 오류), offset 0부터, 창 = 끝 다음 위치 + distance부터 within 바이트, sid 범위, activate/dynamic 비권장, nat의 INPUT 체인.
- 문제편 30문제: 단답형 18(01~18), 서술형 7(19~25), 실무형 5(26~30). 난이도 하 5·중 16·상 9, 빈출 11. 그림 K16-P1 1개. 모든 문제에 모범답안·채점 기준·해설, 단답형 인정 답안, 단답형 빠른 정답표. 전 문제 재풀이로 정답 확인(03 depth 최솟값 7, 04 일치/불일치, 08 4건/14건, 14 4개·초당 2개, 15 5번째 40초, 27 삭제·삽입 뒤 번호 이동, 30 창 2~9).
- 원어 병기: 개념편 69건, 문제편 45건 보강(첫 등장 기준). "존 전송"→주표기 "영역 전송", "SYN 플러딩"→"SYN Flood", "커뮤니티 문자열"→"커뮤니티 스트링", "다중 인증"→"다중 요소 인증"으로 GLOSSARY 주표기에 맞춤.
- 머리 형식 "실기편 · PART 4 침해사고 분석 및 대응 · K16", 그림 번호 "그림 K16-n"/"그림 K16-Pn", svg id 접두 k16f·k16p.

검사 결과: 두 파일 html.parser 태그 짝 이상 없음, SVG 27개 XML 파싱 통과, id 중복 없음, style 속성·fill/stroke 직접 지정·script 없음. check_terms 누락 0·옛 표기 0·비괄호 0(개념편 보류 0, 문제편 보류 0), --parens 잇댐 0·겹침 0, --splits 0. 그림 27개 전부 rsvg-convert로 렌더해 눈으로 확인(K16-2·6·7·8·11·17·18 넘침·겹침 수정).

확인 필요:
- Snort 2.9 flags 수식어 위치 — 개념편 5.2절 표: 설명서 형식 "+S"와 옛 룰의 "S+"가 모두 읽힌다고 적음(파서가 문자 위치와 무관하게 처리한다는 기억 근거).
- HOME_NET any + EXTERNAL_NET !$HOME_NET — 개념편 2.2절 trap: "설정 오류가 나거나 의도대로 동작하지 않는다"로 완화해 씀(!any를 오류로 처리하는지 원문 미확인).
- alert_full 플래그 칸 — 개념편 8.2절: CWR·ECE가 켜지면 "1·2"로 찍힌다고 씀(Snort 2.9 출력 코드 기억 근거).
- 상대 content 재시도(재귀 검색) — 개념편 4.3절 .deep: 횟수 제한 설정 이름은 쓰지 않음.
- classtype 이름·우선순위: policy-violation(1), unsuccessful-user(1), successful-recon-limited "Information Leak"(2), bad-unknown(2), attempted-recon(2), attempted-dos(2) — 개념편 5·6·7·8절, 문제 28(classification.config 기억 근거).
- DNS AXFR 룰 offset 14 — 개념편 7.4절: TCP 길이 2 + 헤더 12에서 직접 유도한 예시 룰(배포 룰과 다를 수 있음).
- KISA 상세가이드(2026판)의 보안장비 항목 번호·공식 항목명은 대조하지 못해, 15.1절 점검표는 "점검 항목(일반)"으로 번호 없이 씀. 가이드 원문을 받으면 항목명·번호 대조 필요.

GLOSSARY 추가 후보: 룰 헤더(Rule Header), 페이로드 옵션(Payload Option), 비페이로드 옵션(Non-payload Option), 사후 처리(Post-detection), 빠른 패턴(Fast Pattern), 스티키 버퍼(Sticky Buffer), 토큰 버킷(Token Bucket), 확장 모듈(Match Extension), 갈고리(Hook, Netfilter), Netfilter, nftables, firewalld, 탐지 회피(Evasion), 작은 조각(Tiny Fragment), 정탐(True Positive), 정상 무경보(True Negative), fail-open(페일 오픈), 바이패스(Bypass — 이미 행이 있으면 이칭 확인), VRRP(Virtual Router Redundancy Protocol), ECH(Encrypted Client Hello), 하트비트(Heartbeat), pcre(Perl Compatible Regular Expressions), ECE(ECN-Echo), CWR(Congestion Window Reduced).

필기 정정 후보: 없음(s20 그림 20-34의 "S+" 표기는 옛 룰 형식으로 읽히므로 오류는 아님. 설명서 형식 "+S"를 함께 적을지는 선택).

style.css 부족한 점: 없음.

다음 사람에게: qa-checker는 개념편 그림 26개 중 텍스트가 많은 K16-12(alert_full)·K16-16(판정표)·K16-20(LOG)의 고정폭 글자 공백 보존(t-m의 white-space: pre)이 브라우저에서 어떻게 보이는지 한 번 확인해 주면 좋다(rsvg 렌더에서는 연속 공백이 하나로 보였다). 검수자는 위 "확인 필요"의 Snort 출력·파서 동작 세 건을 Snort 2.9 설명서로 대조해 주기 바람.
