상태: 완료

# k08 vpn-tls-wireless 검수 보고서

담당 파일: book/reports/k08-review.md (원고는 고치지 않음)
검수 대상: book/silgi/concepts/k08-vpn-tls-wireless.html(이하 C), book/silgi/problems/k08-vpn-tls-wireless-problems.html(이하 P)
대조 기준: 필기 book/pilgi/vol2-concepts/s21-vpn-wireless-concept.html(반영본), book/GLOSSARY.tsv, 실제 도구(tcpdump 4.99.4, OpenSSL 3.0.13), nmap ssl-enum-ciphers.nse 원문(GitHub master)

## 완료 지점
- 개념편 1~12절, 문제편 01~30 전부 판정 완료. 남은 일 없음.

## 1. 집필 보고서 "확인 필요" 판정

| 항목 | 판정 | 근거 |
|---|---|---|
| tcpdump IKE 표기(`parent_sa ikev2_init[I]`, `child_sa  ikev2_auth[I]`(공백 2칸), `NONESP-encap:`, `UDP-encap: ESP(...)`, `isakmp-nat-keep-alive`, `phase 1 I ident`, `ident[E]`, `phase 1 I agg`, `phase 2/others I oakley-quick[E]`) | 전부 맞음 | 같은 헤더 값으로 pcap을 만들어 tcpdump 4.99.4 `-nn -r`로 출력 대조. 글자·공백까지 일치. C 3절, P 07·27 수정 불필요 |
| tcpdump ESP 줄(`ESP(spi=0xc3a10f5e,seq=0x7), length 96`) | 맞음 | 원고 덤프를 그대로 넣어 같은 출력 확인 |
| tcpdump AH 줄(C 165행) | **틀림** | 아래 오류 2 |
| `swanctl --list-sas` 행 형식 | 맞음(기억 근거, 도구 미설치) | strongSwan 문서 예시와 행 구성 동일. 수명 값도 기본값과 정합(312 + 3648 = 3960 = 3600 × 1.1). 초기 Child SA에 DH 그룹이 표시되지 않는 것도 실제 동작과 맞음 |
| `ip xfrm policy` out 템플릿의 `spi 0x…` | 맞음(기억 근거) | strongSwan 5.x 후반부터 out 정책 템플릿에 SPI를 넣어 설치한다. `ptype main` 생략은 "(일부 생략)" 표기로 충분 |
| 시스코 `show crypto isakmp sa`·`show crypto ipsec sa` 배치, `MM_KEY_EXCH` = PSK 불일치 경향 | 맞음(기억 근거) | 열 구성 `dst src state conn-id status`, 카운터 행 형식 일치. MM_KEY_EXCH 정체 = PSK 불일치는 시스코 문제 해결 문서의 통상 설명 |
| ike-scan 공격적 모드 출력 | 맞음(기억 근거) | `-M` 다중 행 출력의 페이로드 순서·표기(`SA=(Enc=3DES Hash=SHA1 Group=2:modp1024 Auth=PSK LifeType=Seconds LifeDuration=28800)`) 일치. `--pskcrack`, `psk-crack` 실재 |
| `openssl s_client -brief` 출력 | 맞음 | 로컬 s_server로 재현: 8행이 원고와 글자 단위로 같다(끝에 `DONE` 한 줄이 더 나오나 생략 가능) |
| OpenSSL 3 TLS 1.1 거부 문자열(`0A00042E … tlsv1 alert protocol version … SSL alert number 70`) | 맞음. 단 예시 명령과 짝이 안 맞음 | 재현 결과 `-tls1_1`만 주면 `0A0000BF … no protocols available`(로컬 오류)이고, `-cipher 'DEFAULT:@SECLEVEL=0'`을 붙여야 원고의 70번 경고가 나온다. 아래 보완 10 |
| `openssl x509 -noout -subject -issuer -dates -ext subjectAltName` 출력, verify 20·21 머리 부분 | 맞음 | 로컬 재현으로 형식 일치 확인 |
| nmap 경고 문구 2건 | 맞음 | ssl-enum-ciphers.nse 원문: "64-bit block cipher %s vulnerable to SWEET32 attack", "Broken cipher RC4 is deprecated by RFC 7465". 필드명 `cipher preference`, `compressors`, `least strength`도 일치 |
| Wireshark 정보 열(`IKE_SA_INIT MID=00 Initiator Request`, `Key (Message 1 of 4)`, TLS 1.3의 `Server Hello, Change Cipher Spec, Application Data, …`, `Encrypted Handshake Message`), 필드 `tls.handshake.version`·`tls.handshake.extensions_server_name`·`tls.handshake.ciphersuite`·`wlan.fc.type_subtype` | 맞음(기억 근거, tshark 미설치) | 수정 불필요 |
| nmcli `dev wifi list` 열 구성, 보안 없음 `--`, `WPA2 WPA3` | 맞음(기억 근거, 로컬 nmcli 1.46은 무선 장치가 없어 출력 대조 불가) | 열 머리 `IN-USE BSSID SSID MODE CHAN RATE SIGNAL BARS SECURITY`는 현행 기본 |
| WESP 언급 | 맞음 | RFC 5840 Wrapped ESP for Traffic Visibility |

## 2. 16진수 덤프 재계산(스크립트로 전수)

- ESP 터널(C 2절): 116바이트 = 전체 길이 0x0074, IP 헤더 체크섬 검증 통과(합 0xffff). 20 + 4 + 4 + 8 + 64 + 16 = 116 맞음. SPI 0xc3a10f5e = 3,282,112,350 맞음.
- AH 전송(C 2절): 80바이트 = 0x0050, IP 체크섬 통과, TCP 체크섬 통과(의사 헤더 포함), 페이로드 16바이트 = "GET / HTTP/1.1\r\n" 맞음.
- AH 터널(P 26): 76바이트 = 0x004c, 바깥·안쪽 IP 체크섬 통과, ICMP 체크섬 통과, SPI 10768·순서번호 28·ICV 16바이트(오프셋 32~47)·안쪽 10.2.0.9 → 10.1.0.5 에코 요청 맞음. tcpdump도 같은 해석을 낸다.
- IKE 헤더(C 3절 0x158 = 344, P 04 0x130 = 304): 28바이트, 필드 값 맞음.
- ClientHello 189바이트: 레코드 184 = 4 + 180, 오프셋(0x09, 0x0b, 0x2b, 0x4c, 0x58, 0x5a) 전부 맞음, 확장 합계 24 + 10 + 12 + 9 + 42 = 97(0x61) 맞음. 스위트·그룹·서명 알고리즘 코드값 맞음.
- ServerHello 127바이트: 레코드 122 = 4 + 118, 본문 72 + 확장 46 = 118, 스위트 오프셋 0x4c, 세션 ID 에코가 ClientHello와 바이트 일치. 0x0a4c = 2,636 맞음.
- Alert 3종, 코드표(0·20·40·42·45·48·70·86·112)와 16진수 병기 맞음.
- 덤프·계산 오류 0건.

## 3. 필기 s21 반영본과의 일치

- AH/ESP 보호 범위, SPI·순서번호 평문(인증됨), SA 단방향, SPD/SAD 역할, IKEv1 6/3/3·IKEv2 4메시지, NAT-T 500 → 4500: 일치.
- SPI 원어: s21·GLOSSARY는 Security Parameters Index. C 120행 한 곳만 단수형(오류 1).
- TLS 1.3 PFS 예외: s21은 "TLS 1.3은 항상 PFS는 지나친 단순화, PSK 단독 재개와 0-RTT 데이터는 PFS 없음"을 명시. k08은 서버 개인키 기준 진술이라 틀리지는 않으나 예외 언급이 한 번도 없다(보완 11).
- WPA3(SAE, PMF 필수), KRACK(대응은 패치), WPS 11,000회, 802.1X 역할, RADIUS 1812/1813: 일치.
- 용어 불일치: s21은 "디인증", k08은 "인증 해제"(보완 14).

## 4. 지적

### 오류 (2건)

1. [심각도: 오류] C 120행(2절 ESP 덤프 해설) — SPI 원어를 "Security Parameter Index"(단수)로 적었다. 같은 파일 1절(C 본문 "SPI(Security Parameters Index)")·문제편·GLOSSARY 1352행과 다르다 — 수정안: "SPI(Security Parameters Index, 보안 매개변수 색인)". 파일 단위 첫 등장은 1절이므로 이 자리는 원어를 빼고 "SPI(보안 매개변수 색인)"만 남겨도 된다 — 근거: RFC 4301·4302·4303 표기, GLOSSARY 비고("원문 표기는 복수형 Parameters").

2. [심각도: 오류] C 165행(2절 AH 패킷 tcpdump 요약 줄) — `AH(spi=0x00001001,seq=0x1): 192.0.2.10.49200 > 192.0.2.20.80: Flags [P.] …`는 실제 출력이 아니다. tcpdump는 IP 프로토콜 필드가 TCP가 아닐 때(여기서는 51) 안쪽 TCP를 주소 없이 포트만 찍는다 — 수정안: `IP 192.0.2.10 > 192.0.2.20: AH(spi=0x00001001,seq=0x1,icv=0xac36bcfccfcf192d767ff431): 49200 > 80: Flags [P.], … length 16: HTTP: GET / HTTP/1.1`. `icv=…`는 4.99 계열에서 나오고 옛 판(4.9 계열)에는 없으므로 "버전에 따라 icv 표시가 없다"를 한 구절 붙인다. 이 줄을 근거로 한 해설(ICV 12바이트)에 "tcpdump 4.99는 icv 값도 직접 보여 준다"를 더하면 덤프 해석과 맞물린다 — 근거: 원고 덤프를 pcap으로 만들어 tcpdump 4.99.4로 읽은 실제 출력.

### 부정확 (6건)

3. [심각도: 부정확] C 528행(4절 ip xfrm policy 해설) — "정책에 걸리지 않는 트래픽은 IPsec 없이 그대로 나간다(BYPASS)"는 리눅스 xfrm의 구현 동작이지 IPsec 구조 표준의 BYPASS 정의가 아니다. RFC 4301 모델에서는 SPD에 일치 항목이 없으면 폐기이고, 통과시키려면 명시적 BYPASS 항목이 있어야 한다. s21 4절의 "PROTECT/BYPASS/DISCARD" 설명과 섞이면 "일치 항목 없음 = BYPASS"로 외우게 된다 — 수정안: "리눅스 xfrm에서는 일치하는 정책이 없는 패킷이 IPsec 처리 없이 그대로 나간다(결과만 보면 BYPASS와 같다). 표준 모델(RFC 4301)은 SPD에 일치 항목이 없으면 폐기하고, 통과는 명시적 BYPASS 항목으로 허용한다. 특정 트래픽을 막으려면 `action block` 정책을 둔다(DISCARD)." — 근거: RFC 4301 4.4.1절.

4. [심각도: 부정확] C 1433행(10절 심화 PMF) — "연결된 단말이 보호되지 않은 연결 요청을 받으면 … SA Query"는 주체가 뒤바뀌었다. 연결 요청(Association Request)을 받는 쪽은 AP다 — 수정안: "이미 연결된 단말의 주소로 (위조일 수 있는) 연결 요청이 오면 AP는 기존 연결을 바로 끊지 않고 SA Query 절차로 원래 단말이 아직 살아 있는지 확인한다. 단말도 보호되지 않은 인증 해제·연결 해제 프레임을 받으면 같은 절차로 AP에 확인한다." 같은 문장의 "무결성 보호가 붙고"는 "PTK로 암호화·무결성 보호되고"가 정확하다(유니캐스트 관리 프레임은 CCMP로 암호화된다) — 근거: IEEE 802.11w(802.11-2012 이후 본문 통합)의 SA Query 절차(기억 근거).

5. [심각도: 부정확] C 1518행(11절 hostapd 기업용 예의 주석 `# hostapd.conf (WPA2/WPA3-Enterprise)`) — 제시된 설정(`wpa_key_mgmt=WPA-EAP`, `ieee80211w=1`)은 WPA2-Enterprise에 PMF를 선택으로 켠 구성이다. WPA3-Enterprise는 PMF 필수(`ieee80211w=2`)와 SHA-256 계열 AKM(`WPA-EAP-SHA256`)을 요구하고, 전환 모드는 두 AKM을 함께 광고한다 — 수정안: 주석을 "WPA2-Enterprise(PMF 선택)"로 바꾸거나, 설정을 `wpa_key_mgmt=WPA-EAP WPA-EAP-SHA256`(전환 모드)로 고치고 "WPA3-Enterprise 전용은 `wpa_key_mgmt=WPA-EAP-SHA256` + `ieee80211w=2`"를 한 줄 덧붙인다. 같은 표기가 필기 s21 개념편 1677행("`key_mgmt=WPA-EAP` … (WPA2/WPA3-Enterprise)")에도 있다(그 장 원고는 고치지 않음) — 근거: Wi-Fi Alliance WPA3 Specification의 WPA3-Enterprise 모드 요건(기억 근거, 원문 미확인).

6. [심각도: 부정확] C 27행(장 순서 목록) — 목차 항목이 "무선랜 정찰과 공격 흔적 읽기"인데 실제 h2(C 1326행)는 "무선랜 점검과 공격 흔적 읽기"다 — 수정안: 목차를 "무선랜 점검과 공격 흔적 읽기"로 맞춘다 — 근거: 같은 파일 안 불일치.

7. [심각도: 부정확] C 1016~1023행(7절 키 로그 예) — 다섯 줄 모두 같은 클라이언트 난수(`2b3ecdcc…`)를 쓰고 "각 줄의 둘째 칸은 6절 덤프의 Random"이라고 했는데, 한 세션은 TLS 1.2(`CLIENT_RANDOM`)이거나 1.3(`…_TRAFFIC_SECRET`) 가운데 하나다. 6절 덤프는 TLS 1.3 세션이므로 그 난수로 `CLIENT_RANDOM` 줄이 생기지 않는다 — 수정안: `CLIENT_RANDOM` 줄의 난수를 다른 값(예: `7f1a…(64자)`)으로 바꾸고 "첫 줄은 다른(TLS 1.2) 세션, 나머지 네 줄은 6절의 TLS 1.3 세션"이라고 밝힌다 — 근거: NSS Key Log Format(세션별 레이블 구성).

8. [심각도: 부정확] C 204행(그림 K8-3 캡션) — "'+2'는 길이를 8바이트 단위로 세는 IPv6 확장 헤더 규칙과 맞추려고"는 이유의 핵심이 빠졌다. 맞추려는 규칙은 "첫 8옥텟을 길이에 세지 않는다"이다(8옥텟 = 32비트 워드 2개). 문제편 P 59행(문제 03 해설)의 "8바이트 단위에서 1을 빼 적는 규칙"이 더 정확하므로 두 곳을 같은 문장으로 맞춘다 — 수정안: "'+2'는 IPv6 확장 헤더가 첫 8바이트를 길이에 세지 않는 규칙을 AH가 그대로 따랐기 때문이다(8바이트 = 4바이트 단위 2개)." — 근거: RFC 4302 2.2절.

### 보완 (8건)

9. [심각도: 보완] C 309·311·313행(그림 K8-5의 "NAT-D") — NAT-D는 IKEv1(RFC 3947)의 페이로드 이름이고, IKEv2에서는 본문에 쓴 대로 NAT_DETECTION_SOURCE_IP·NAT_DETECTION_DESTINATION_IP 알림(Notify)이다 — 수정안: 그림 글자를 "N(NAT_DETECTION_*)" 또는 "NAT 감지 알림"으로 바꾼다 — 근거: RFC 7296 2.23절.

10. [심각도: 보완] C 8절 "낮은 버전을 받아들이는지"의 예시 명령(`… -tls1_1 </dev/null`) — 현행 배포판 OpenSSL 3(보안 수준 2 기본)에서는 이 명령 그대로면 서버에 닿기 전에 `no protocols available` 로컬 오류로 끝나 아래에 실은 70번 경고가 나오지 않는다(재현 확인). 본문 셋째 항목이 이를 설명하지만 예시 명령과 출력이 짝이 맞지 않는다 — 수정안: 예시 명령에 `-cipher 'DEFAULT:@SECLEVEL=0'`을 붙여 싣고, 로컬 오류 문자열(`error:0A0000BF:SSL routines:tls_setup_handshake:no protocols available`)을 "판정에 쓰지 않는 출력"의 예로 한 줄 보여 준다. P 문제 11 해설은 그대로 두어도 된다 — 근거: OpenSSL 3.0.13 재현.

11. [심각도: 보완] C 1033행(그림 K8-14 "(EC)DHE · TLS 1.3 전부"), P 303행(문제 23 모범답안 "불가능: (EC)DHE 스위트와 TLS 1.3 전체 … 전방향 안전성") — 서버 개인키로 풀 수 없다는 결론은 맞다. 다만 필기 s21 7절은 "TLS 1.3은 항상 PFS"를 지나친 단순화로 규정했으므로, 실기편이 예외를 한 번도 언급하지 않으면 두 책이 어긋나 보인다 — 수정안: 그림 캡션 또는 심화 상자 끝, 그리고 문제 23 해설에 한 문장: "여기서 장기 비밀은 서버 개인키다. 세션 티켓 암호화 키가 유출되면 TLS 1.2의 티켓 재개 세션과 TLS 1.3의 PSK 단독 재개·0-RTT 데이터는 풀릴 수 있다(필기 SECTION 21의 7절 심화)." 문제 23 채점 기준은 바꿀 필요 없다 — 근거: RFC 8446 2.2·2.3절, s21 반영본.

12. [심각도: 보완] C 8절 nmap 출력 예(TLSv1.0 블록) — 블록 안 스위트가 모두 RSA 키 전송이면 최근 판 nmap은 "Forward Secrecy not supported by any cipher" 경고도 함께 낸다(nse 원문에 문자열 있음). 본문이 `(rsa 2048)` = PFS 없음을 설명하므로 이 경고 줄을 더하면 근거가 출력에 직접 보인다 — 수정안: TLSv1.0 블록 warnings에 해당 줄 추가(또는 "경고 일부 생략" 표기) — 근거: ssl-enum-ciphers.nse 원문.

13. [심각도: 보완] 범위(실기 기준표 SECTION 05 VPN, SECTION 04 무선랜) — 실기 단답으로 자주 묻는 두 가지가 본문·문제 어디에도 없다. (가) 터널링 프로토콜의 계층 분류(PPTP·L2TP·L2F = 2계층, IPsec = 3계층, SSL VPN = 4계층 이상): k08에는 L2TP가 한 번도 나오지 않고 PPTP는 5절 표에 "사용 = 취약"으로만 나온다. (나) WEP가 깨진 이유(24비트 IV 재사용, RC4, CRC-32 무결성): 10·11절은 WEP를 "깨진 방식"이라고만 한다 — 수정안: 원리는 s21로 넘기는 장 방침을 유지하되 12절 한눈에 정리에 각 한 줄을 넣고, 단답형에 한 문제씩(예: "L2TP가 동작하는 계층과 기밀성을 위해 함께 쓰는 프로토콜", "WEP의 IV 길이와 그 때문에 생기는 문제")을 추가하거나 난이도 하 문제 하나와 교체한다 — 근거: 판정 기준 6, 출제 범위 기준표 실기 SECTION 04·05.

14. [심각도: 보완] 용어(Deauthentication) — k08은 "인증 해제(프레임·공격)"로 일관(개념편·문제편 전체), 필기 s21은 "디인증"으로 일관(개념편 1545·1551·1556·1713행 등, 문제편 649·654·657·661·897·908·914·952행, 1권 요약 s21 224행 부근)이고 GLOSSARY에는 표제어가 없다 — 수정안: GLOSSARY에 "인증 해제 공격 / Deauthentication Attack / 이칭: 디인증 공격"을 올리고 주표기를 "인증 해제"로 한다(관리 프레임 이름의 번역어로 KISA 무선랜 가이드류가 쓰는 표기, 기억 근거). k08은 바꿀 것이 없고 s21 쪽이 영향을 받는다(확정은 GLOSSARY 검수에서). 집필 보고서의 GLOSSARY 추가 후보(패스워드 스프레잉, 분할 터널링, 이블 트윈, 악성 AP, SNI, ECH, 트래픽 선택자, RSN)는 모두 타당하다. "원격 접속 VPN"은 일반어 조합이라 표제어 필요성이 낮다 — 근거: 판정 기준 3.

15. [심각도: 보완] C 1212·1229행 등 "실기 CHAPTER 12", "실기 CHAPTER 19" — 집필 당시 파일이 없어 글자로만 가리켰으나 지금은 book/silgi/concepts/k12-web-server-sec.html, k19-major-vulns.html이 있다 — 수정안: 두 곳을 링크로 바꾼다 — 근거: 집필 보고서 "다음 사람에게".

16. [심각도: 보완] C 1469행 "TKIP … WPA2 이후 표준에서 퇴출되었다" — 시점이 모호하다. WPA2(802.11i, 2004)에서는 TKIP가 선택 사항으로 남아 있었다 — 수정안: "RC4 기반이고 IEEE 802.11-2012에서 사용 중단(deprecated)으로 지정되었다" — 근거: IEEE 802.11-2012(기억 근거).

### 문제편 판정

- 30문제 전부 정답 유일성 문제 없음. 계산 문제(03, 04, 26) 재계산 일치. 덤프(04, 26)·도구 출력(07, 27, 28, 29) 형식 확인 완료.
- 문제 23: 보완 11의 한 문장만 해설에 추가.
- 문제 03 해설과 C 그림 K8-3 캡션의 "+2/−2" 설명을 같은 문장으로 통일(부정확 8).
- 난이도 배분(하 5, 중 약 17, 상 약 8)은 무난하다. 범위 보완(13)을 반영하면 단답 2문제가 늘거나 교체된다.

## 5. 의견 (확신이 낮아 분리)

- 의견: C 131행 그림 K8-2 "인증 범위 20–99". AES-GCM ESP에서 AAD는 SPI·순서번호뿐이고 IV(오프셋 28~35)는 AAD에 들어가지 않는다(RFC 4106). IV가 바뀌면 태그 검증이 실패하므로 "보호된다"는 결론은 같아 수정이 꼭 필요하지는 않다. 엄밀히 하려면 캡션에 "GCM에서 IV는 논스 입력으로 간접 보호된다"를 붙인다.
- 의견: C 9절 자주 틀리는 점 "`SSLProtocol all -SSLv2`는 SSL 3.0과 TLS 1.0·1.1을 그대로 허용". 아파치 2.4 현행판의 기본값은 `all -SSLv3`이고 SSLv2는 2.4에서 지원 자체가 없어져 `-SSLv2` 표기가 옛 설정 예라는 점을 괄호로 밝히면 좋다.
- 의견: P 문제 18 인정 답안 "sae 소문자는 인정하지 않는 것이 원칙이나 채점 재량". 실제 시험 채점 관행을 알 수 없으므로 "hostapd는 대소문자를 구분하므로 SAE로 쓴다" 정도로만 두는 편이 안전하다.

## 6. 마무리

```
상태: 완료
담당 파일: book/reports/k08-review.md
한 일: 집필 보고서 확인 필요 9묶음 판정(실측 5, 기억 근거 4), 16진수 덤프 6종 길이·체크섬 전수 재계산, s21·GLOSSARY 대조, 지적 16건(오류 2, 부정확 6, 보완 8) + 의견 3건
검사 결과: 덤프·계산 오류 0. tcpdump IKE/ESP 표기, openssl -brief·x509·verify 출력, nmap 경고 문구는 실제와 일치. AH tcpdump 줄 1건과 SPI 원어 1건이 오류
확인 필요: WPA3-Enterprise AKM·PMF 요건(Wi-Fi Alliance 원문 미확인, 기억 근거), SA Query 절차 문구(802.11 원문 미확인), swanctl·시스코·ike-scan·Wireshark·nmcli 출력(도구 미설치, 기억 근거로 일치 판정)
다음 사람에게: 오류 1·2와 부정확 3~8은 개념편만 고치면 된다(문제편은 문제 23 해설 한 문장, 문제 03 해설 문구 통일). 범위 보완 13을 받으면 문제 수가 바뀌므로 빠른 정답표·머리말 문제 수도 함께 고친다. "디인증/인증 해제" 주표기는 GLOSSARY 검수에서 확정하고 s21 영향 위치는 보완 14에 적어 두었다. s21 1677행의 "WPA2/WPA3-Enterprise" 표기도 같은 판정 대상이다
```
