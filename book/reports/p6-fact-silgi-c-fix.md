# P6 사실 확인 반영 — silgi-c (k15~k21)

상태: 완료

입력: `reports/p6-fact-silgi-c.md` 수정 지시 1~5. 기준일 2026-12-09.

## 지시별 반영 결과

| # | 지시 | 파일·위치 | 결과 | 내용·이유 |
|---|---|---|---|---|
| 1 | k16 recent `ip_pkt_list_tot` 기본값 | `silgi/concepts/k16-security-devices.html` 1235행 | 반영 | 지시 문구대로 바꿨다. "기본 20"은 설명서 표기로 한정하고, 요즘 커널은 매개변수를 지정하지 않으면 hitcount에 맞춰 보관 개수를 잡고 상한만 둔다고 썼다. 상한 숫자(255·65535)는 판마다 달라 적지 않고 `modinfo xt_recent`로 확인하라고 했다 |
| 2 | k17 `--rwo` 화면 출력 | `silgi/concepts/k17-check-tools.html` 9절 결과 읽기 | 반영 | "화면에는 무엇이 경고인지만…"을 "화면에는 경고 줄과 그 세부 줄(File, Current hash, Stored hash 등)이 나온다. 시각이 붙은 전체 기록과 경고가 아닌 검사 결과는 로그에 있다"로 바꿨다. 예시 출력에 세부 줄 `Current hash: 9f2c4d0b…e71a` 한 줄을 더했다(뒤의 로그 예와 같은 값) |
| 3 | k17 PROMISC 표기 | k17 개념 8·9·10절, k17 문제 12, `silgi/concepts/k99-command-ref.html` 922행 | 반영(수정안 (나) 계열) | 아래 "지시 3 세부" 참조 |
| 4 | k17 AIDE 요약 문자열 판 한정 | k17 그림 K17-15 캡션, 11절 요약 | 반영 | 캡션 끝에 "(0.18 기준. 0.19부터는 끝에 한 칸이 더 붙어 YlZbpugamcinHAXSECF다)", 요약에 "(0.19부터 끝에 F 칸 추가)". 문제 468행 해설은 판과 무관해 그대로 |
| 5 | k21 광고 표시 ⓑ | `silgi/concepts/k21-laws.html` 843행 | 반영 | "ⓑ 전송자의 명칭과 연락처(문자 등은 전화번호 또는 주소, 전자우편은 본문에 전자우편주소·전화번호·주소를 모두)" |

### 지시 3 세부 — 수정안 선택과 반영 위치

수정안 (가)(시나리오에 "누군가 `ip link set eth0 promisc on`으로 직접 켰다"를 끼워 PROMISC 출력을 살림)는 버렸다. tcpdump가 도는 상황에서 PROMISC 글자를 설명하려고 별도 수동 조작을 가정해야 하고, 학습 요점(플래그는 libpcap이 켠 무차별 모드를 못 본다)이 흐려진다. 수정안 (나)를 택하되 rkhunter 줄은 지시대로 `packet capturing applications [ Warning ]`으로 바꾸지 않았다. 같은 절의 설정 예 8행 `DISABLE_TESTS=… packet_cap_apps …`(rkhunter.conf 기본값과 같음, 대조 사본 `rkh.conf` 356행)가 그 검사를 꺼 두었으므로 그 줄은 화면에 나올 수 없다. 대신 promiscuous 검사 결과를 실제 동작대로 `[ None found ]`로 바꾸고, 왜 rkhunter가 이 스니퍼를 놓쳤는지 해설에 썼다.

| 위치 | 바꾼 것 |
|---|---|
| k17 개념 8절 chkrootkit 출력(옛 1172행) | `eth0: PROMISC PACKET SNIFFER(…)` → `eth0: PACKET SNIFFER(/usr/sbin/tcpdump[2210])` |
| k17 개념 8절 해설(옛 1180행, 32~36행 설명) | "tcpdump가 eth0에 패킷 소켓을 열고 있다"로 시작. PROMISC가 없는 것은 인터페이스 플래그가 꺼졌다는 뜻일 뿐이고, libpcap이 켠 무차별 모드는 `ip -d link show eth0`의 `promiscuity`나 커널 로그 "entered promiscuous mode"로 확인한다(K07 2절과 같은 사실) |
| k17 개념 8절 `.trap` | 한 줄 추가: ifpromisc의 PROMISC는 직접 켠 인터페이스 플래그이므로 "PROMISC가 없으니 스니퍼가 아니다"는 틀린 답 |
| k17 개념 9절 rkhunter 출력(옛 1327행) | `Checking for promiscuous interfaces [ Warning ]` → `[ None found ]` |
| k17 개념 9절 해설(옛 1364행) | 백도어 포트는 Warning, promiscuous 검사는 None found. 이 검사는 `ifconfig`·`ip link`의 PROMISC 플래그만 보고(rkhunter 16281~16296행), 패킷 소켓 검사 `packet_cap_apps`는 설정 8행에서 꺼져 있어 이 서버의 스니퍼는 chkrootkit만 잡았다 |
| k17 개념 10절 통합 시나리오(옛 1429행) | `[chkrootkit] eth0: PACKET SNIFFER(/usr/sbin/tcpdump[2210])` |
| k17 문제 12 모범답안·해설 | 답(오탐 판정, dhclient, `-s`)과 배점은 그대로. 근거 문구를 "인터페이스에 무차별 모드 플래그(표시 PROMISC)가 없고"로 정확히 하고, 해설에 "PROMISC 없음은 보조 근거이며 libpcap이 켠 무차별 모드는 나타나지 않으므로 판정 중심은 패킷 소켓을 연 프로세스"를 한 문장 더했다. 빠른 정답표 582행 "PROMISC 아님"은 그대로 유효 |
| k99 922행 | "ifpromisc의 PACKET SNIFFER·PROMISC. PROMISC는 인터페이스 플래그라 tcpdump 등 libpcap이 켠 무차별 모드는 안 보이고 PACKET SNIFFER만 뜬다" |

그림 K17-21(타임라인)의 "tcpdump 스니핑"·"chkrootkit: 교체된 명령·스니퍼"와 그림 K17-12 계열의 "PROMISC 플래그, 패킷 캡처 소켓"은 그대로 맞아 고치지 않았다. `/sys/class/net/*/flags`는 이 책 다른 장에 근거가 없고 이번 대조 자료에도 없어 쓰지 않았다.

## 검사

- 태그 짝·SVG 파싱(XML)·id 중복: 바꾼 5개 파일 모두 오류 0.
- `tools/check_terms.py`: k16·k17 개념·k17 문제·k21 누락 0(보류는 기존 동음이의 항목). 추가한 trap 줄의 "스니핑" 첫 등장 누락 1건은 "스니퍼"로 바꿔 해소. k99 누락 40은 HEAD 판과 같은 수(이번 변경과 무관, 부록 특성).
- `--parens` 잇댐·겹침 0, `--splits` 분할 0(5개 파일).
- 그림은 고치지 않아 렌더는 하지 않았다.

## 확인 필요

없음. (지시 1의 상한 숫자는 판마다 달라 원고에 넣지 않았다.)

## GLOSSARY 추가 후보

없음.

```
상태: 완료
담당 파일: silgi/concepts/k16-security-devices.html, k17-check-tools.html, k21-laws.html, k99-command-ref.html, silgi/problems/k17-check-tools-problems.html
한 일: 수정 지시 5건 모두 반영. 지시 3은 (나) 계열(PROMISC 삭제)로 k17 개념 6곳·문제 12·k99 1곳을 맞췄고, rkhunter 줄은 packet_cap_apps가 설정에서 꺼져 있어 [ None found ]로 고침
검사 결과: 태그·SVG·id 오류 0, check_terms 새 누락 0, parens·splits 0
확인 필요: 없음
다음 사람에게: 정답·배점 변경 없음. 문제 12는 근거 문구만 정밀화
```
