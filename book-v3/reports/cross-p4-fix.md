상태: 완료

# 교차 정정 (P4) — PROMISC · Nikto UA · 루트 KSK

입력 근거: `p4-rereview-s18.md`(PROMISC 추가 판정·다른 장 점검), `k07-review.md` 판정 3(실측 확정), `p4-rereview-s23.md` 지적 2·3(Nikto UA, nikto.conf.default 2.5.0 태그·master 대조), `p4-rereview-s22.md` 지적 8(KSK-2024 교체 2026-10-11).
근거 보고서 밖의 사실은 넣지 않았다.

## 반영 결과

| # | 지적 | 파일·위치 | 반영 |
|---|---|---|---|
| 1 | PROMISC 단서 | s17 C 504행(messages 1행 풀이) | "ip link의 PROMISC 표시로도 확인한다" → 플래그로 직접 켜면 PROMISC가 보이지만 libpcap(tcpdump·Wireshark)이 캡처 소켓으로 켠 것은 플래그에 없고 `ip -d link show eth0`의 `promiscuity`로만 보인다, 없다고 안심하지 않는다 |
| 2 | PROMISC 단서 | s17 C 1380행(루트킷 점검 풀이) | "스니퍼가 돌고 있다는 신호다" → 누군가 플래그로 직접 켰다는 뜻, 관리자가 아니면 스니퍼 의심. 반대 방향(PROMISC 없음 = 안전)은 성립하지 않고 promiscuity 값을 본다. 예시 출력(플래그 PROMISC)은 시나리오상 공격자가 직접 켠 경우로 그대로 둠 |
| 3 | PROMISC 단서 | k06 C 1484행 | "패킷 캡처 도구가 돌고 있을 수 있다는 신호" → 플래그로 직접 켰을 때 나타난다. "나타나지 않을 수 있다"를 k07 실측 확정에 따라 "나타나지 않고 내부 카운터만 올린다"로 단정. 시험 통용 답 문장은 유지 |
| 4 | PROMISC 단서 | k06 C 1617행(정리) | 괄호에 "libpcap이 켠 것은 플래그에 안 보이므로 `ip -d link`의 promiscuity" 명시 |
| 5 | PROMISC 단서 | k99 451행 | "libpcap이 켠 것은 플래그에 안 보이고 promiscuity에만 보인다" 추가 |
| 6 | Nikto UA 꼬리 | s17 C 1441·1442행 로그 | UA에 `(Evasions:None) (Test:000416)`·`(Test:000729)` 추가(번호는 예시라고 1456행에 밝힘) |
| 7 | Nikto "2.5.0부터는" | s17 C 1456행 | "2.1.x의 기본값", Test 번호가 요청마다 달라짐, "2.5.0 배포본은 브라우저 문자열", "기본값은 판마다 바뀌었다" |
| 8 | 같음 | s17 S 256행 | "2.1.x 기본값. 2.5.0 배포본은 브라우저 문자열, 판마다 다름" |
| 9 | 같음 | k12 C 1278행 | "2.5.0 배포본 … 주석 예시로만 남았다(이후 개발판에서는 다시 Nikto 형식이 기본값)" |
| 10 | 같음 | k17 C 426·432·472·1462행 | "2.1.x까지는/2.5.0부터는" → 판 한정. 432에 master의 기본 형식 `Mozilla/5.00 (Nikto/판) (Evasions:…) (Test:…)` 한 줄. 472 "(옛 판·옛 설정이면)" → "(판·설정에 따라)" |
| 11 | 같음 | k99 659·903행 | "2.5.0 배포본 기본은 브라우저 문자열, 판마다 다름" |
| 12 | 루트 KSK 교체 | 담당 파일 전부 | `grep -rn "롤오버\|KSK" book/pilgi book/silgi`(s22 제외) 결과 0건. k09·k99에 KSK 교체 서술 없음. 고칠 곳 없음 |

용어: 새 문장의 Wireshark는 해당 파일의 기존 표기(영문)에 맞췄다.

## 검사 결과
- 태그 짝: 6개 파일 모두 오류 0. SVG·그림은 고치지 않아 렌더 불필요.
- `check_terms.py --parens`·`--splits`: 6개 파일 모두 0.
- `check_terms.py`: 수치가 HEAD 원본과 같다(k99 41·k12 1 등 기존 값, 이번 수정으로 늘지 않음).

## 확인 필요
- k17 C 1144·1396행, k99 922행: chkrootkit `ifpromisc` 출력 예 `eth0: PROMISC PACKET SNIFFER(/usr/sbin/tcpdump[2210])`. ifpromisc가 플래그를 SIOCGIFFLAGS로 읽는다면 tcpdump만 돌 때는 `PROMISC` 없이 `PACKET SNIFFER(...)`만 찍힐 가능성이 있다(커널 dev_get_flags 판정에서 미루어 본 것, ifpromisc 소스 미확인). 근거 보고서 밖이라 고치지 않음.
- k17 C 1294행 rkhunter "Checking for promiscuous interfaces": rkhunter가 플래그만 보는지 미확인. 같은 이유로 손대지 않음.
- s17 C 499행 커널 메시지 `device eth0 entered promiscuous mode`는 구형 형식(6.8 실측 `eth0: entered promiscuous mode`, k07-review 판정 1). 틀린 것은 아니어서 그대로 둠. "버전에 따라 형식이 다르다" 한 줄 추가를 다음 보강 때 검토.

## 담당 밖 위치(다른 에이전트 몫)
- s19 C 639~660행, s19 P 304행: PROMISC 단서(p4-rereview-s18.md 51·52행).
- s23 C 1689~1695행: Nikto UA 꼬리·"2.5.0부터는"(p4-rereview-s23.md 지적 2·3).
- s22 C 1593행: KSK 두 번째 교체(p4-rereview-s22.md 지적 8).

## GLOSSARY 추가 후보
없음.

```
상태: 완료
담당 파일: pilgi s17 개념편·요약본, silgi k06·k12·k17·k99 (k09는 해당 서술 없음)
한 일: PROMISC 단서 5곳, Nikto UA 판 한정·Test 꼬리 11곳, KSK 서술 점검(담당 파일 0건)
검사 결과: 태그 짝 0, --parens 0, --splits 0, check_terms 기준선과 같음
확인 필요: chkrootkit ifpromisc 출력 예의 PROMISC 표기(k17 1144·1396, k99 922), rkhunter 무차별 모드 검사 방식
다음 사람에게: s19·s23·s22의 같은 지적은 해당 장 담당이 반영. 커밋 대상은 위 6개 파일
```
