# P4-5 새로 쓴 절 검수 반영 (s18 DHCP, s23 CORS)

상태: 완료
입력: book/reports/p4-new-sections-review.md (지적 10건 + 의견 3건)
완료 지점: 전부 끝. 남은 일 없음(아래 "다음 사람에게"의 s19·GLOSSARY 건은 범위 밖).

## 지적별 반영 결과

| # | 위치 | 지적 | 반영 |
|---|---|---|---|
| 1 | s18 C 7절 임대 갱신 단락 | T2 재바인딩 누락 | 반영. "T1(절반) 임대해 준 서버에 유니캐스트 Request(갱신, Renewing) → T2(7/8, 87.5%) 아무 서버에 브로드캐스트(재바인딩, Rebinding) → 임대 만료 시 주소 내려놓고 Discover부터" |
| 2 | s18 C 7절 단계 목록 뒤 | 릴레이 에이전트 누락 | 반영. 새 단락: 브로드캐스트는 라우터를 못 넘음 → 라우터/L3 스위치의 DHCP 릴레이 에이전트(DHCP Relay Agent)가 유니캐스트로 전달, giaddr에 자기 인터페이스 주소, 서버는 giaddr로 풀 선택·응답은 릴레이로, 시스코 `ip helper-address`. 그림 18-26은 그대로 |
| 3 | s18 C 13절 정리 | "Discover·Request는 브로드캐스트" 무조건 진술 | 반영. "처음 임대받을 때 … 브로드캐스트(T1 갱신 Request는 유니캐스트, T2 재바인딩은 브로드캐스트). 다른 서브넷의 서버는 릴레이 에이전트(giaddr)로 닿는다" |
| 4 | s18 C 7절 함정 셋째 항목 | 고갈 대책을 스누핑만으로 적음 | 반영. 가짜 서버 → DHCP 스누핑(신뢰 포트의 서버 응답만 허용), 고갈 → 포트 보안(Port Security, 포트당 MAC 수 제한) + 스누핑의 요청 속도 제한. "고갈의 Discover는 클라이언트 메시지라 신뢰 포트 규칙만으로는 걸러지지 않는다" 한 문장 추가. s19 575행과 일치 |
| 5 | s18 C 7절 "왜 등장했나" | BOOTP 누락 | 반영. "BOOTP(Bootstrap Protocol)가 UDP 위에서 부팅 정보를 내려 주도록 보완했지만 MAC마다 주소를 미리 정해 두는 방식이었다. DHCP는 BOOTP를 확장한 것으로(같은 UDP 67/68)…" |
| 6 | s18 용어 | Rogue DHCP 표기 | s18 안에서 통일: "가짜 DHCP 서버(Rogue DHCP Server)", "DHCP 고갈[DHCP Starvation]". s19 575행 "위조 DHCP 서버" 정정과 GLOSSARY 행 추가는 담당 범위 밖 → 메인 세션 |
| 7 | s23 C 11절 CORS 표 단순 요청 행 | "몇 가지 기본 헤더" 모호 | 반영. "스크립트가 직접 붙인 헤더는 Accept·Accept-Language·Content-Language·Content-Type 같은 CORS 허용 목록 헤더(CORS-safelisted request-header)뿐". 검수자가 기억 근거로 든 "단순 Range"는 단정하지 않으려고 "같은"으로 열어 둠 |
| 8 | s23 C 11절 표 아래 | Access-Control-Expose-Headers 누락 | 반영. 표와 설정 실수 표 사이에 한 단락: 기본 응답 헤더(Content-Type·Cache-Control 등 몇 개)만 읽힘, 나머지는 Expose-Headers로 공개. 목록 전체는 나열하지 않음(기억 근거) |
| 9 | s23 C 11절 .trap 첫째 | Origin을 스크립트가 못 바꾼다는 점 | 반영. "브라우저 안의 스크립트는 Origin 헤더를 바꿀 수 없지만(브라우저가 채우는 금지 헤더[Forbidden Header]), 비브라우저 클라이언트는 아무 값이나 넣을 수 있다. 그래서 Origin 검사는 브라우저를 거친 요청에서만 의미가 있다" |
| 10 | s23 C 11절 .trap 둘째 | 느슨한 CORS → JSON API CSRF | 반영. 출처 반사 + 자격 증명 허용은 사전 요청을 통과시켜 PUT·JSON 요청까지 피해자 세션으로 보내게 함 → 사전 요청에 기대던 JSON API의 CSRF 방어가 무너진다 |
| 요약본 | S s18 262행, S s23 181행 | 본문 변경 반영 | s18: 첫 임대 브로드캐스트, T1(50%) 유니캐스트 → T2(87.5%) 재바인딩, 릴레이 에이전트(Relay Agent)·giaddr, 대책 DHCP 스누핑(Snooping)·포트 보안. s23: 출처 반사 + 자격 증명은 JSON API CSRF까지 연다, Expose-Headers, Origin은 브라우저 스크립트만 못 바꾼다 |

## 의견 처리

| 의견 | 반영 | 이유 |
|---|---|---|
| 그림 23-33 ②에 Max-Age 줄 추가 | 미반영 | 상자 높이와 아래 요소 좌표를 모두 밀어야 하고, 표에 이미 "Max-Age 동안 캐시"가 있다. 브라우저 상한 수치는 넣지 않음 |
| 그림 23-34 캡션에 SameSite 기본 Lax 언급 | 반영(완화) | 캡션 끝에 "SameSite를 지정하지 않은 쿠키를 Lax로 다루는 브라우저에서는 스크립트가 보내는 ①에 쿠키가 실리지 않는다". 특정 브라우저 이름은 쓰지 않음. 그림 자체는 손대지 않음 |
| DHCPDECLINE·DHCPRELEASE 한 줄 | 반영 | 임대 갱신 단락 끝: "받은 주소를 이미 다른 호스트가 쓰고 있음을 ARP로 확인하면 Decline으로 거절하고, 더 쓰지 않을 때는 Release로 반납한다"(RFC 2131 대로) |

---

상태: 완료
담당 파일: book/vol2-concepts/s18-network-basics-concept.html(7절·13절), book/vol1-summary/s18-network-basics.html(DHCP 줄), book/vol2-concepts/s23-web-security-concept.html(11절), book/vol1-summary/s23-web-security.html(CORS 줄)
한 일: 지적 10건 중 9건 원고 반영, 1건(#6)은 s18 안에서만 통일하고 s19·GLOSSARY는 메인으로 넘김. 의견 3건 중 2건 반영. 병기 추가 5건(BOOTP, DHCP Relay Agent, Rogue DHCP Server, Port Security, CORS-safelisted request-header / Forbidden Header, 요약본 Relay Agent·Snooping). 그림 SVG 수정 0개(캡션만 1개).
검사 결과: 4개 파일 태그 짝 오류 0, SVG 파싱 전부 통과, id 중복 0. check_terms --parens·--splits 0건. check_terms 기본 검사의 누락 건수는 수정 전과 같음(s18 C BIND 1, s23 C 6건, s23 S 1건 모두 기존 것, 이번 수정으로 생긴 누락 없음). 그림 좌표는 바꾸지 않아 렌더 불필요.
확인 필요: Fetch 표준의 허용 목록 요청 헤더에 Range 포함 여부, 허용 목록 응답 헤더 전체 목록(원고는 "같은"·"등"으로 열어 둠). 브라우저별 Max-Age 상한(원고에 넣지 않음).
다음 사람에게: s19 575행 "위조 DHCP 서버" → "가짜 DHCP 서버" 1곳 정정 필요(담당 밖). GLOSSARY 추가 후보: 가짜 DHCP 서버/Rogue DHCP Server(s18), DHCP 고갈/DHCP Starvation(s18, 기존 "기아/Starvation"과 구분), DHCP 스푸핑/DHCP Spoofing(s19, 공격 이름 별도 행), DHCP 릴레이 에이전트/DHCP Relay Agent(s18), BOOTP/Bootstrap Protocol(s18), 포트 보안/Port Security(s18), 재바인딩/Rebinding(s18), CORS 허용 목록 헤더/CORS-safelisted request-header(s23), 금지 헤더/Forbidden Header(s23).
