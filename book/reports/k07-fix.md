상태: 완료

# k07 검수 반영 보고서

담당 파일: book/silgi/concepts/k07-network-attack-analysis.html(C), book/silgi/problems/k07-network-attack-analysis-problems.html(P), book/silgi/concepts/k06-protocol-analysis.html(ICMP 커널 설정 pre와 accept_redirects 설명 한 항목만)
입력: book/reports/k07-review.md(오류 2·부정확 8·보완 4·의견 5), book/reports/k07-qa.md(경미 3)

## 완료 지점
- 지적 14건 전부, 의견 5건 전부, QA 경미 사항 1·2(머리·그림 번호) 반영. 검사 통과. 남은 일 없음.

## 지적별 반영 결과

| # | 구분 | 위치 | 반영 |
|---|---|---|---|
| 1 | 오류 | C 4.2절 pre·설명, 4.1 심화, 답안 골격, 11절 묶음, 정리표, P Q08 해설, k06 ICMP 설정 | 반영. pre에 `default`·`eth0`(쓰는 인터페이스마다) 줄 추가, send_redirects도 all·default·eth0. 설명: "포워딩하지 않는 호스트는 all과 인터페이스 값 중 하나라도 1이면 받는다, default는 새 인터페이스 초깃값". 4.1 심화에 결합 규칙 명시(accept_redirects: 호스트 OR, 포워딩 시 AND / send_redirects OR). 11절 묶음에 default·eth0 줄과 주석. Q08 해설 "all과 각 인터페이스 모두 0, default도 0". k06 pre에 default·eth0 4줄, 설명 항목을 같은 규칙으로 고침 |
| 2 | 오류 | C MAC 플러딩 해설 | "2행 목적지 61:b2" → "4행 목적지 61:b2" |
| 3 | 부정확 | C DRDoS 주체별 대응 표, P Q25 | BCP 38(RFC 2827, 'Network Ingress Filtering') = ISP가 고객망에서 들어오는 패킷 출발지 검사. 예 칸 "Ingress 필터링(ISP 쪽, BCP 38), uRPF. 고객망 쪽에서 보면 같은 필터가 Egress". Q25 모범답안을 같은 내용으로 고치고 "Ingress·Egress 어느 쪽으로 써도 인정" |
| 4 | 부정확 | C 그림 K07-13 캡션, P Q13 해설 | "코드 0·1·2·9·10·13"으로 통일(TCP 코드 3 언급은 유지) |
| 5 | 부정확 | C 4.2 secure_redirects | "리다이렉트가 안내하는 새 게이트웨이가 기본 게이트웨이 목록에 있을 때만 받는다. 보낸 쪽 검사가 아니고 accept_redirects를 끄면 효과 없음. 점검 항목은 보통 함께 0". pre에 default.secure_redirects도 추가 |
| 6 | 부정확 | C ARP 해설, P Q05 문장 | "짧은 시간에" 삭제, "직전의 옛 MAC(두 번째로 최근에 본 MAC)으로 되돌아갔을 때(시간 간격과는 상관없다)" |
| 7 | 부정확 | C SYN Flood 증거 | netstat -s 출력을 `grep -i 'cookies'`로 바꾸고 listen overflow·LISTEN dropped 두 줄을 `TCPReqQFullDoCookies: 48213`으로 대체. 해설에 TcpExt 카운터, 쿠키가 꺼지면 TCPReqQFullDrop 설명. 행 번호 15~20 → 15~19 |
| 8 | 부정확 | C DRDoS 플로 표 | 출발지 "200여 곳", (단편) 행 "1,620,000 / 1.25G", 해설 "수천 곳" → "수백 곳". 단편 해설에 "세 조각(1,500 + 1,500 + 40바이트)" 추가. 검산: 810,000 응답/초 × 3,040B × 8 ≈ 19.7 Gbps(그림 K07-22의 20 Gbps와 일치) |
| 9 | 부정확 | P Q32 지문 | 패킷/초 9,800·9,750·9,820 → 2,300·2,280·2,310. 검산 2,297 × 468 × 8 × 1,400 ≈ 12.0 Gbps. (3)의 200.0배·100배와 정답 불변 |
| 10 | 부정확 | P Q04 해설 | "동적(DTP 협상) 상태의 포트에는 걸 수 없으므로 switchport mode access로 고정한 뒤 켠다(정적 트렁크에도 걸 수는 있다)" |
| 11 | 보완 | C 9절, P Q26 | 9.1 끝에 소절 "Hulk DoS와 Hash DoS" 추가(접근 로그 예 3줄, 흔적·대응; `/?r=4821` 설명 연결). 9.2·9.3 제목에 Slow HTTP Header/POST/Read DoS 병기, 9절 정의 문단에 명칭 대응 한 문장. Q26에 인정 답안(통용 명칭, WAF·IPS 규칙, Nginx 타임아웃) 신설 |
| 12 | 보완 | C SYN 메시지 해설, P Q30 해설 | 최근 커널 형식(주소 붙음, Check SNMP counters 없음)과 쿠키 꺼짐 시 "Dropping request." 추가. Q30 해설에 현재 상태(쿠키 0)에서 남는 메시지와 LISTEN dropped 카운터의 뜻(여러 사유의 합, 지금은 대부분 대기열 가득) 추가 |
| 13 | 보완 | C ip -d link 해설 | "iproute2 버전에 따라 allmulti 0 같은 항목이 더 보인다" 추가(예시 출력은 유지) |
| 14 | 보완 | C 10절 정의 | Trinoo·TFN·TFN2K·Stacheldraht를 들고 필기 SECTION 19 8절(#s8, DDoS 도구 표가 있는 절) 링크. 검수자가 적은 "7절"은 반사·증폭 절이라 8절로 연결 |

## 의견 반영

| 의견 | 반영 |
|---|---|
| 그림 K07-5 "두 번째 새 MAC" | 반영: "허용 개수(2)를 넘는 MAC이 나오는 순간 차단된다". 렌더 확인(넘침 없음) |
| 3,000바이트 응답의 단편 헤더 | 반영: 그림 K07-22 캡션에 "단편화로 붙는 IP 헤더는 무시했다" |
| Q32 요청·응답 크기 기준 차이 | 미반영. 문제가 주어진 값으로 풀리고 정답 영향 없음 |
| Q17 "35개 이상" 올림 사유 | 반영: 인정 답안에 사유 한 문장 |
| PROMISC "나타나지 않을 수 있다" 단정 | 반영: C 그림 K07-4 캡션, P Q02·Q22 해설을 "나타나지 않는다"로. k06·s18의 같은 표현은 담당 밖이라 그대로 둠 |

## QA 경미 사항
- 페이지 머리: 두 파일 `실기편 · PART 2 네트워크 · K07`.
- 그림 번호: K7-n → K07-n(개념편 23, 문제편 K07-P1·P2). k06 그림 참조 "K6-6" → "K06-6"(k06이 이미 K06 체계). 다른 html에서 K7- 참조 0건.

## 검사 결과
- 태그 짝·미닫힘 0, id 중복 0, SVG 파싱 C 23·P 2·k06 23 오류 0. 문제 32개 유지(실기라 정답 분포 해당 없음).
- check_terms: C·P 누락·옛표기·보류·비괄호 0. --parens 0, --splits 0. k06은 기존 보류 1건(ESP, 이번 수정과 무관).
- 그림 렌더: 수정한 K07-5 렌더 확인, 겹침 없음.

## GLOSSARY 추가 후보
- Hulk DoS — HTTP Unbearable Load King
- Hash DoS — (원어 같음, 해시 충돌 DoS)
- Slow HTTP Header DoS / Slow HTTP POST DoS / Slow HTTP Read DoS
- TFN — Tribe Flood Network (s19에 이미 쓰였다면 등록 여부만 확인)

## 확인 필요
- accept_redirects의 포워딩 시 AND 규칙: 커널 소스의 IN_DEV_RX_REDIRECTS 정의(기억 근거)로 썼다. 검수자도 커널 문서를 기억 근거로 들었다.
- Hash DoS 대응 예 `max_input_vars`(PHP)·`maxParameterCount`(톰캣): 기억 근거.
- Hulk가 User-Agent·Referer를 바꿔 보낸다는 서술: 도구 구현 기억 근거.

## 다음 사람에게
- k06·필기 s18의 "PROMISC가 나타나지 않을 수 있다"를 단정으로 바꿀지는 메인 판단(검수 실측으로 확정됨).
- k06은 ICMP 설정 pre와 한 항목만 고쳤다. k06 다른 곳은 건드리지 않았다.
