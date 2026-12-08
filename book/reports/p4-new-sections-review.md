# P4-5 새로 쓴 절 재검수 (범위 한정)

상태: 완료
검수 모델: Opus 5.5(대체)

범위: (1) s18 C 7절 "DHCP: 주소를 자동으로 받는 네 단계"(1695~1745행), 그림 18-26, 함정 상자, 13절 정리 2381행, s19 575행과 대조. (2) s23 C 11절 "CORS: 동일 출처 정책을 서버가 골라서 푸는 방법"(1506~1600행), 그림 23-33·23-34, 표 2개, .trap, .deep, 14절 1848행, S 181행.
대조 원문: RFC 2131 (4.1, 4.3.2, 4.4.5. WebFetch로 확인), WHATWG Fetch 표준 CORS 규칙(기억 근거. 원문을 열지 않음).

완료 지점: 1·2 모두 끝. 남은 일 없음.

## 1. s18 DHCP

사실 확인 결과: DORA 순서와 주체, 포트 UDP 67/68, Discover 0.0.0.0:68 → 255.255.255.255:67, Request를 브로드캐스트하는 이유(선택받지 못한 서버에게 알림, RFC 2131 4.1·3.1), 서버 응답이 브로드캐스트 플래그에 따라 브로드캐스트/유니캐스트로 갈린다는 그림 캡션(RFC 2131 4.1), NAK, T1 = 임대 기간의 0.5에 같은 서버로 유니캐스트 Request(RENEWING)를 보낸다는 것은 모두 원문과 맞다.

- [보완] C 7절 DHCP 임대 갱신 단락("임대 기간의 절반이 지나면…") — T2(재바인딩)가 없다. T1에 갱신하지 못했을 때 무슨 일이 일어나는지가 빠져 있고, 시험에도 T1/T2 쌍으로 나온다. — "임대 기간의 절반(T1)이 지나면 … 유니캐스트로 보내 임대를 연장한다. 그 서버가 답하지 않은 채 임대 기간의 7/8(T2, 87.5%)이 지나면 아무 서버에게나 Request를 브로드캐스트한다(재바인딩, Rebinding). 임대가 끝날 때까지 응답이 없으면 주소를 내려놓고 Discover부터 다시 한다."로 바꾼다. — RFC 2131 4.4.5 "T1 defaults to (0.5 * duration_of_lease). T2 defaults to (0.875 * duration_of_lease)." 4.4.5 REBINDING 단계의 DHCPREQUEST는 "MUST be broadcast to the 0xffffffff".
- [보완] C 7절 DHCP 절 전체 — 릴레이 에이전트(DHCP Relay Agent)가 없다. 단계 설명이 "브로드캐스트라 같은 LAN에서만 된다"는 점에서 끝나므로 "서버가 다른 서브넷에 있으면 어떻게 받나"라는 당연한 질문이 남는다. — 단계 목록 뒤에 한 단락: "Discover는 브로드캐스트라 라우터를 넘지 못한다. 서버가 다른 서브넷에 있으면 라우터(또는 L3 스위치)의 DHCP 릴레이 에이전트가 브로드캐스트를 받아 서버에게 유니캐스트로 전달하고, 메시지의 giaddr 필드에 자기 인터페이스 주소를 적는다. 서버는 giaddr로 어느 서브넷의 주소 풀에서 줄지 정하고 응답을 릴레이로 돌려보낸다(시스코 장비의 ip helper-address)." 그림 18-26은 고치지 않아도 된다. — RFC 2131 4.1 "If the 'giaddr' field in a DHCP message from a client is non-zero, the server sends any return messages to the 'DHCP server' port on the BOOTP relay agent", 표 1 giaddr "Relay agent IP address".
- [부정확] 13절 정리 2381행 "클라이언트의 Discover·Request는 브로드캐스트" — 갱신(RENEWING)의 Request는 유니캐스트라 무조건 진술이 되면 본문 임대 갱신 단락과 어긋난다. — "처음 임대받을 때 클라이언트의 Discover·Request는 브로드캐스트(갱신 Request는 유니캐스트)"로 바꾼다. — RFC 2131 4.4.5 RENEWING "This message will be unicast".
- [부정확] C 7절 함정 셋째 항목 끝 "스위치의 DHCP 스누핑(Snooping)이 대응책이다" — 가짜 서버(Rogue DHCP)에는 스누핑의 신뢰 포트 규칙이 정면 대책이지만, 고갈(Starvation)은 신뢰 포트 규칙만으로 막히지 않는다(공격 패킷은 클라이언트 메시지라 비신뢰 포트에서도 허용된다). s19 575행도 대책을 "DHCP 스누핑 + 포트 보안(포트당 MAC 수 제한)"으로 적었다. — "가짜 서버에는 DHCP 스누핑(신뢰 포트에서 온 서버 응답만 허용)이, 고갈에는 포트 보안(포트당 MAC 수 제한)과 스누핑의 요청 속도 제한이 대응책이다(SECTION 19)."로 바꾼다. — s19 vol2-concepts/s19-*concept.html 575행과의 일치. 스위치 DHCP 스누핑의 동작(서버 메시지 필터링, rate limit, chaddr 검증)은 기억 근거.
- [보완] C 7절 "왜 등장했나" — RARP에서 바로 DHCP로 넘어가 BOOTP가 빠졌다. 같은 장 2008행 RARP 표에는 "BOOTP를 거쳐 DHCP로 대체"라고 적혀 있고, 포트 67/68도 BOOTP에서 물려받은 것이다. — "RARP는 주소 하나만 알려 줄 수 있었다(9절). BOOTP가 이를 보완했고, DHCP는 BOOTP를 확장해(같은 UDP 67/68 사용) 주소를 정해진 기간 동안 임대(lease)해 주고 …"로 한 구절을 넣는다. — RFC 2131 1장 "DHCP is based on the Bootstrap Protocol (BOOTP)", 4.1 포트 67/68은 BOOTP와 같음.
- [보완] 용어 — s18은 "가짜 DHCP 서버(Rogue DHCP)", s19 575행은 "DHCP 스푸핑(DHCP Spoofing)"·"위조 DHCP 서버"로 쓴다. GLOSSARY에 둘 다 없다(s18-fix 제안 행 미반영). — GLOSSARY에 "가짜 DHCP 서버 / Rogue DHCP Server"를 주표기로 넣고 "DHCP 스푸핑"은 공격 이름으로 별도 행(같은 개념의 동의어가 아니라 공격 기법 대 장비이므로 이칭으로 묶지 않음)을 권한다. 원고는 s19 쪽 "위조 DHCP 서버"를 "가짜 DHCP 서버"로 맞추는 1곳. — 장 간 표기 일치.

## 2. s23 CORS

사실 확인 결과: 출처 = 스킴·호스트·포트, CORS가 SOP의 읽기 제한을 푸는 장치라는 정의, 단순 요청의 메서드(GET·HEAD·POST)와 Content-Type 세 값, 사전 요청의 OPTIONS + Access-Control-Request-Method/-Headers와 응답의 Allow-Methods/-Headers, 사전 요청이 거부되면 실제 요청을 보내지 않음, Max-Age 캐시, 자격 증명 포함 요청에서 ACAO `*` 불가 + Allow-Credentials: true, Allow-Methods·Allow-Headers의 `*`도 자격 증명 요청에서는 와일드카드가 아님, Vary: Origin, null 출처(샌드박스 iframe·file:), CORS ≠ 접근통제, CORS ≠ CSRF 대책, .deep의 "단순 요청 = 폼으로 보낼 수 있던 요청 / 사전 요청은 하위 호환용 동의 절차"는 Fetch 표준의 설명과 맞다(기억 근거). 14절 1848행·S 181행·s13 2026행과도 어긋나지 않는다.

- [부정확] 11절 CORS 표 "단순 요청" 행 "헤더는 몇 가지 기본 헤더뿐이며" — 어떤 헤더인지 흐려 문제의 선지 판단 근거가 되지 못한다. — "헤더는 CORS 허용 목록 헤더(Accept, Accept-Language, Content-Language, Content-Type, 단순 Range)만이며"로 바꾼다. — Fetch 표준 "CORS-safelisted request-header"(기억 근거).
- [보완] 11절 CORS 표 또는 설정 실수 표 — Access-Control-Expose-Headers가 없다. ACAO가 맞아도 스크립트는 기본적으로 허용 목록 응답 헤더(Cache-Control, Content-Language, Content-Length, Content-Type, Expires, Last-Modified, Pragma)만 읽는다는 점은 "응답을 읽는다"의 범위를 정하는 규칙이다. — 표 아래 한 줄: "응답을 넘겨받아도 스크립트가 읽을 수 있는 응답 헤더는 기본 몇 개뿐이고, 나머지는 서버가 Access-Control-Expose-Headers로 열어 줘야 한다." — Fetch 표준 "CORS-safelisted response-header name"(기억 근거).
- [보완] 11절 .trap 첫째 항목("CORS는 접근통제가 아니다 … curl 같은 비브라우저 클라이언트는 CORS 헤더를 무시") — 왜 서버가 Origin 헤더를 믿어도 브라우저 경로에서는 되는지가 빠져 있다. — 끝에 "브라우저 안의 스크립트는 Origin 헤더를 바꿀 수 없지만(금지 헤더), 비브라우저 클라이언트는 아무 값이나 넣을 수 있다."를 덧붙인다. — Fetch 표준 "forbidden request-header"에 Origin 포함(기억 근거).
- [보완] 11절 .trap 둘째 항목("CORS는 CSRF 대책이 아니다") — 진술은 맞지만 반대 방향의 함정이 빠졌다. JSON 본문·사용자 지정 헤더 요청은 사전 요청 때문에 교차 출처에서 보낼 수 없는데, 출처 반사 + Allow-Credentials 설정은 이 사전 요청을 통과시켜 JSON API에 대한 CSRF까지 열어 준다. — 항목 끝에 "거꾸로 느슨한 CORS 설정(출처 반사 + 자격 증명 허용)은 사전 요청을 통과시켜, 원래 교차 출처에서 보낼 수 없던 PUT·JSON 요청까지 공격자 페이지가 피해자 세션으로 보내게 만든다."를 덧붙인다. — Fetch 표준 CORS-preflight fetch 절차(기억 근거).

## 의견 (확신 낮음, 반영 여부는 집필자 판단)

- 그림 23-33 ② 사전 응답에 `Access-Control-Max-Age`를 한 줄 넣으면 표의 "Max-Age 동안 캐시" 서술과 그림이 이어진다. 브라우저마다 상한이 다르다(Chromium 2시간, Firefox 24시간, 기억 근거). 상한 수치는 원고에 넣지 않는 편이 안전하다.
- 그림 23-34 캡션의 SameSite=None 가정은 정확하다. 덧붙인다면 "최근 브라우저는 SameSite를 지정하지 않은 쿠키를 Lax로 다뤄 이 공격의 ①에 쿠키가 실리지 않는다(Chrome 기준)"를 .deep (c)와 교차참조로 연결할 수 있다.
- s18 DHCP 단계 목록에 DHCPDECLINE(받은 주소가 ARP로 이미 쓰이는 것을 확인하면 거절)과 DHCPRELEASE를 한 줄로 언급하면 "메시지 종류" 문제에 대비된다. 필수는 아니다.

---

상태: 완료
담당 파일: book/reports/p4-new-sections-review.md (원고 수정 없음)
한 일: s18 DHCP 절·그림 18-26·함정·13절 정리, s23 CORS 소절·그림 23-33/34·표·.trap·.deep 재검수. 지적 10건(부정확 3, 보완 7), 의견 3건. RFC 2131 원문 대조(T1 0.5·T2 0.875, 4.1 응답 경로, RENEWING 유니캐스트/REBINDING 브로드캐스트, giaddr).
검사 결과: DORA 순서·포트·방향·NAK·T1, CORS 정의·단순/사전/자격 증명 규칙·`*` 금지·Vary: Origin·CSRF 관계에 오류 없음. 빠진 것은 T2 재바인딩, 릴레이 에이전트, Expose-Headers, 허용 목록 헤더 명시.
확인 필요: WHATWG Fetch 표준은 원문을 열지 않고 기억으로 대조(허용 목록 요청·응답 헤더 목록, Origin 금지 헤더). 브라우저 Max-Age 상한은 미확인.
다음 사람에게: s18 수정 시 13절 2381행도 함께 고칠 것. Rogue DHCP 표기는 s19 575행과 GLOSSARY를 함께 맞출 것(메인 세션 판단).
