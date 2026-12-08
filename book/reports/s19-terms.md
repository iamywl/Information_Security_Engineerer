상태: 완료
담당 파일: book/vol2-concepts/s19-network-attacks-concept.html, book/vol2-concepts/s19-network-attacks-problems.html, book/vol1-summary/s19-network-attacks.html
한 일: 작업 B(P2 병기 패스) 완료.
- 병기 추가: 개념편 93건, 문제편 64건(해설·lead·tip 기준, 문제 문장 제외), 요약본 45건. 합계 202건.
- 번역어 통일(5절): s19 해당분 없음(grep으로 부인 방지, 해시 함수, 접근 제어, 다중 인증, 경쟁 조건 등 확인, 해당 문자열 0건). 6절 판정도 s19 해당 없음. 개념편에서 "Cache Control attack"을 GLOSSARY 표기 "Cache-Control Attack"으로 고친 1건만 표기 정리.
- 괄호 규칙(1-6): 이미 괄호 안인 용어는 대괄호(예: 포트 스캔[Port Scan], SIEM[Security Information and Event Management]), 뒤에 괄호가 붙은 용어는 합침(예: 초기 순서 번호(ISN, Initial Sequence Number, seq), 마스터(핸들러[Handler]) → 에이전트(Agent, 데몬), VPN(Virtual Private Network, IPsec[...]·SSL[...] VPN)).
- 병기하지 않은 것(의도): (1) 표제어가 "약어+번역어"인 복합어(ARP 스푸핑, ARP 캐시, IP 스푸핑, DNS 스푸핑, ICMP 리다이렉트)는 약어만 풀고 나머지 구성어는 장 안 앞쪽에서 이미 병기한 스푸핑(Spoofing) 등으로 갈음했다. (2) 한글 표제어와 원어가 사실상 같은 공격 이름(Teardrop, Smurf, Fraggle, Slowloris, Land 공격, UDP Flood, ICMP Flood, SYN 프록시, SYN 쿠키, HTTP GET Flood, Slow Read, ACK 스톰)과 "X 스캔"류(FIN·NULL·Xmas·ACK·UDP 스캔, TCP connect 스캔, 디코이 스캔)는 덧붙일 정보가 없어 생략. 일괄 검사기가 이들을 요구하면 보강이 필요하다. (3) 일반어로 쓰인 인증, 노출, 가장, 대책, 위협, 역할, 식별, 바인딩, 격자(공격자 뜻) 등. (4) 코드·SVG·pre·표 머리글·제목·목차.
- 문제편: 문제 문장·보기·덤프에는 넣지 않고 해설·lead·tip의 첫 등장에만 넣었다.
검사 결과: html.parser 태그 짝 검사 3파일 모두 통과. 정규식 `\([A-Za-z][^()<]*\)\(` 및 `)(` 잇댐 0건(3파일). 병기 후 재스캔에서 남은 미병기는 위 의도적 생략뿐.
확인 필요: 없음(사실 문장 추가 없음). 요약본의 "PoD" 병기는 PoD[Ping of Death]로 GLOSSARY에 PoD 이칭이 없어 임의로 풀었다. 이칭 추가 요망.
다음 사람에게:
- GLOSSARY 추가 후보(s19 본문에 나오는데 표제어가 없음): 정찰(Reconnaissance)/풋프린팅(Footprinting), 스캐닝(Scanning), DAI(Dynamic ARP Inspection)(개념편엔 이미 풀어 쓴 곳이 있음), SSH(Secure Shell), HTTPS, NTP(Network Time Protocol), CDN(Content Delivery Network), CAPTCHA, BCP 38, RTBH(Remotely Triggered Black Hole), uRPF(unicast Reverse Path Forwarding), Ingress/Egress 필터링, 텔넷(Telnet), NIC, CAM 테이블, OUI, ping sweep, nmap, RRL(Response Rate Limiting), PoD(Ping of Death 이칭), Echo Request/Reply(영문 그대로 쓰임).
- GLOSSARY 형식 점검: 스위치 재밍 이칭 칸이 "MAC 플러딩(MAC Flooding)", 포트 미러링 이칭 칸이 "SPAN(Switched Port Analyzer)"로 괄호 포함이라 쉼표 분리 파서가 한글/원어를 구별하지 못한다. 표제어 분리 권장.
- 요약본 그림 2 캡션의 "FIN·NULL·Xmas 스캔"은 Xmas 스캔(Xmas Scan) 병기를 하지 않았다(표제어가 "Xmas 스캔"이라 문장 형태를 바꿔야 함).
