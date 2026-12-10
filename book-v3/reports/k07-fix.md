상태: 완료

# k07 검수 반영 보고서

담당 파일: book/silgi/concepts/k07-network-attack-analysis.html(C), book/silgi/problems/k07-network-attack-analysis-problems.html(P), book/silgi/concepts/k06-protocol-analysis.html(681~689행 accept_redirects만)
입력: book/reports/k07-review.md, book/reports/k07-qa.md

## 완료 지점
- 지적 1~14, 의견 5건 모두 처리 완료. 검사 완료. 남은 일 없음.
- (이어받기 메모) 앞 세션이 대부분 반영해 두고 보고서를 갱신하지 못한 채 끊겼다. 이번 세션은 `git diff`로 반영 상태를 하나씩 확인하고, 빠진 1곳(C 1298 "수천 곳")만 고친 뒤 검사했다.

## 지적별 반영 결과

| # | 지적 | 반영 | 위치·내용 |
|---|---|---|---|
| 1 | accept_redirects all·default만으로 부족(오류) | 반영 | C 4.2절 pre에 default·eth0 줄(accept·send·secure), 설명 li를 "all과 인터페이스 값 OR, default는 초깃값" 규칙으로 수정. 심화 상자(rp_filter 결합 규칙)에 accept_redirects 규칙 명시. 11절 묶음 pre에 default·eth0 줄과 주석, 답안 골격·정리표에 "(all·default·각 인터페이스 모두)". P Q08 해설 수정. send_redirects도 같은 방식 |
| 2 | C 214 "2행" → "4행"(오류) | 반영 | 4행 목적지 61:b2:… |
| 3 | BCP 38 방향 | 반영 | C 대응 표: Ingress 필터링(ISP 쪽, BCP 38 = RFC 2827 'Network Ingress Filtering')·uRPF, 고객망 쪽에서 보면 Egress. P Q25 모범답안 동일 취지, 둘 다 인정 |
| 4 | ICMP 유형 3 코드 0 누락 | 반영 | C 그림 K07-13 캡션 "0·1·2·9·10·13(TCP는 코드 3도)", P Q13 해설 "0·1·2·9·10·13" |
| 5 | secure_redirects 설명 | 반영 | "안내하는 새 게이트웨이가 기본 게이트웨이 목록에 있을 때만 받는다. 보낸 쪽 검사가 아니며 accept_redirects를 끄면 효과 없음" |
| 6 | flip flop 정의 | 반영 | C·P Q05: "직전의 옛 MAC(두 번째로 최근에 본 MAC)으로 되돌아갔을 때", 시간 조건 삭제 |
| 7 | listen queue overflowed 카운터 | 반영 | 예시 출력을 `TCPReqQFullDoCookies: 48213`으로 교체, grep 패턴 'cookies'로, 해설에 TCPReqQFullDrop 언급 |
| 8 | DNS 플로 표 수치 불일치 | 반영 | 출발지 200여 곳, (단편) 1,620,000 / 1.25G, 본문 "수백 곳", 단편 3조각(1,500+1,500+40) 설명. 이번 세션에서 C 1298 trap의 "수천 곳"도 "수백~수천 곳"으로 맞춤 |
| 9 | Q32 지문 합계 불일치 | 반영 | 패킷/초 2,300·2,280·2,310(2,300×468×8×1,400 ≈ 12.1 Gbps). (3) 정답 불변 |
| 10 | Q04 포트 보안 액세스 포트 한정 | 반영 | "동적(DTP 협상) 포트에는 걸 수 없으므로 access로 고정, 정적 트렁크에는 걸 수 있다" |
| 11 | Hulk·Hash DoS, Slow HTTP 명칭 | 반영 | C 9.1에 "Hulk DoS와 Hash DoS" 소제목(h4)·예시 로그·흔적·대응, 정의 문단에 Slow HTTP Header/POST/Read DoS 명칭, 9.2·9.3 제목 병기. P Q26 인정 답안에 통용 명칭 |
| 12 | 최근 커널 SYN flooding 메시지 | 반영 | C 13~14행 설명에 주소 붙는 형식·"Check SNMP counters" 없음·"Dropping request." 추가. P Q30 해설에 쿠키 0 상태의 "Dropping request." |
| 13 | iproute2 allmulti(선택) | 반영 | "버전에 따라 allmulti 0 같은 항목이 더 보인다" |
| 14 | DDoS 도구 이름 | 반영 | 10절 정의 끝에 Trinoo·TFN·TFN2K·Stacheldraht → 필기 s19 8절 링크(앵커 #s8 존재 확인) |
| 의견 1 | K7-5 "두 번째 새 MAC" | 반영 | "허용 개수(2)를 넘는 MAC이 나오는 순간" — 렌더 확인, 겹침 없음 |
| 의견 2 | 3,000바이트 단편 헤더 | 반영 | 그림 K07-22 캡션 "단편화로 붙는 IP 헤더는 무시했다" |
| 의견 3 | Q32 요청/응답 크기 기준 | 미반영 | 주어진 값으로 풀리고 정답 영향 없음 |
| 의견 4 | Q17 "35개 이상" 사유 | 반영 | 인정 답안에 올림 사유 한 문장 |
| 의견 5 | PROMISC "나타나지 않을 수 있다" | 반영 | P Q02·Q22 해설을 "나타나지 않는다"로 단정(실측 확정) |
| k06 | 681~685 accept_redirects | 반영 | pre에 default·eth0 accept/send 줄, 설명에 OR 규칙. 다른 줄은 손대지 않음 |
| qa 1·2 | 페이지 머리 `K07`, 그림 번호 `K07-n` | 반영(앞 세션) | 두 파일 머리 `· K07`, 그림 K07-1~23, K07-P1~P2. C 안의 k06 그림 참조도 K06-6으로 맞춤(k06 원고는 이미 K06-n) |

## 검사 결과
- 태그 짝·미닫힘 0, id 중복 0(C·P·k06), SVG 파싱 C 23·P 2·k06 23 오류 0.
- check_terms: C·P 누락·옛표기·보류·비괄호 0, --parens 0, --splits 0. k06은 보류 1이나 HEAD 원고에서도 같음(이번 수정과 무관).
- 그림 K07-5 렌더 확인(글자 넘침 없음). 다른 그림은 텍스트 변경 없음(캡션만).
- 문제 수 32(단답 20·서술 7·실무 5) 변동 없음, 정답 변경 없음.

## 확인 필요
- 기억 근거로 남은 것(검수 보고서와 같음): 커널 문서의 accept_redirects·secure_redirects 문구, Cisco 포트 보안의 정적 트렁크 허용, Hash DoS 대응 예(PHP max_input_vars) 등 9.1 신설 문단의 세부 설정명.

## GLOSSARY 추가 후보
- Hulk DoS(HTTP Unbearable Load King), Hash DoS, Slow HTTP Header DoS / Slow HTTP POST DoS / Slow HTTP Read DoS — 이미 GLOSSARY에 있는지 메인이 확인.

---
상태: 완료
담당 파일: book/silgi/concepts/k07-network-attack-analysis.html, book/silgi/problems/k07-network-attack-analysis-problems.html, book/silgi/concepts/k06-protocol-analysis.html(accept_redirects 부분)
한 일: 검수 지적 14건 전부 반영(오류 2·부정확 8·보완 4), 의견 5건 중 4건 반영, k06 accept_redirects 보강, 머리·그림 번호 K07 형식 통일. 정답 변경 0
검사 결과: 태그·SVG·id·check_terms(--parens·--splits 포함) 모두 0. k06 보류 1은 기존 것
확인 필요: 위 "확인 필요" 참조(기억 근거 설정명)
다음 사람에게: k06·s18의 PROMISC "나타나지 않을 수 있다" 단정 여부는 메인 판단. k07은 단정으로 바꿨다
