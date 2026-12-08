# s21 VPN·무선 — P3 엄밀성 검수

상태: 완료
검수 모델: Opus 5.5(대체)
담당 파일: book/reports/s21-review.md (원고 3개는 읽기만 했다)
대상: vol2-concepts/s21-vpn-wireless-concept.html(C), vol2-concepts/s21-vpn-wireless-problems.html(P), vol1-summary/s21-vpn-wireless.html(S)
완료 지점: C 1~12절(본문·표·SVG 글자), P 01~36과 빠른 정답표, S 1~7절, GLOSSARY 대조까지 끝났다.
남은 일: 없음. 아래 지적은 section-author가 반영하면 된다.

행 번호는 2026-12-08 현재 HTML 기준(HEAD 1c22140 시점 작업 트리)이다.

## 확인 방법

- 원문 확인(WebFetch): RFC 8446 §2.2("PSKs ... can be used alone, at the cost of losing forward secrecy for the application data"), §2.3(0-RTT data "is not forward secret"); RFC 4301 §4.1("For an SA used to carry unicast traffic, the SPI by itself suffices to specify an SA", SPI+프로토콜은 구현 선택, 목적지 주소 사용 여부는 SAD에 표시).
- 직접 다시 계산했고 원고와 맞았다.
  - AH Payload Len: ICV 96비트 → 3+3=6워드 → 값 4.
  - ESP 패딩: 그림 21-14(37+2=39→48, 패딩 9), P30(54+2=56→64, 패딩 8 / 8바이트 블록이면 0), Next Header 4.
  - 재전송 윈도: 그림 21-17(크기 8, 13~20, 23 수락 후 16~23), P11(85~100, 수락 (나)88·(라)105, 이동 후 90~105).
  - WEP XOR: 그림 21-37(48⊕A7=EF, 49⊕3C=75, 4F⊕A7=E8, 4B⊕3C=77, C1⊕C2=07 02), P24(9E⊕8B=15, 27⊕31=16 → P2=54 55 "TU", 키스트림 DF 64, ④ CA 72).
  - 24비트 IV 생일 한계 √(2ln2·2²⁴)≈4,823 → "약 5천" 맞음. WPS 10⁴+10³=11,000. 2¹⁴=16,384, 20,000−16,384=3,616.
  - PTK(CCMP) 128×3=384비트.
- 기억으로 대조했다(원문 미열람, 어긋난 곳 없음): RFC 4302(AH 가변 필드 TOS/DSCP·ECN, 플래그, 단편 오프셋, TTL, 체크섬; ICV 32/64비트 배수), RFC 4303(패딩 0~255, 기본 패딩 1,2,3…, 윈도 최소 32·기본 64 SHOULD, 첫 패킷 순서번호 1, 수신 측 재전송 검사 선택, ESN), RFC 7296(IKE_SA_INIT·IKE_AUTH 4메시지, CREATE_CHILD_SA), RFC 3948(NAT-T UDP 4500, ESP만), IKEv1 메인 6·공격적 3·퀵 3, TLS 콘텐츠 타입 20~24, Alert 레벨 1/2, Finished 12바이트, RFC 8996(2021), TLS 1.3 스위트 5개·필수 TLS_AES_128_GCM_SHA256, 공격 연도(Heartbleed 1.0.1~1.0.1f), openssl verify 코드 18/20, nginx ssl_ciphers가 1.3 스위트에 미적용, TKIP 2단계 키 혼합·60초 대응책, CCMP MIC 8바이트·PN 48비트, PBKDF2-HMAC-SHA1 4096회, 4-way 메시지 내용, hostapd wpa/ieee80211w 값, 802.1X 메시지 흐름, RADIUS 1812/1813.
- 문제: 필기 28문제 정답 유일성 확인(복수 정답 없음), 빠른 정답표와 본문 일치.

## 지적

### 오류

1. [심각도: 오류] C 957행(TLS 1.2/1.3 비교표 "키 교환" 칸 "(EC)DHE와 PSK만(RSA 키 전송·정적 DH 삭제 → 항상 PFS)"), C 1728행("(EC)DHE만(PFS 항상)"), S 29행 SVG("1.3: 1-RTT · AEAD · 항상 PFS"), S 158행("TLS 1.3은 (EC)DHE만 → 항상 PFS") — TLS 1.3에는 PSK 단독 모드(psk_ke)가 있고, 이 모드와 0-RTT 데이터에는 전방향 안전성이 없다. "항상 PFS"는 틀린 진술이다. C 908행 "(EC)DHE만 남긴"도 같은 단순화. — C 957: "(EC)DHE와 PSK만(RSA 키 전송·정적 DH 삭제 → 인증서 기반 전체 핸드셰이크는 항상 PFS. PSK 단독 재개와 0-RTT 데이터는 PFS 없음)". C 1728: "(EC)DHE만(전체 핸드셰이크는 항상 PFS)". C 908: "RSA 키 전송과 정적 DH를 아예 없애 전체 핸드셰이크에서는 (EC)DHE만 남긴". S 29: "1.3: 1-RTT · AEAD · (EC)DHE". S 158: "TLS 1.3 전체 핸드셰이크는 (EC)DHE만 → PFS(PSK 단독·0-RTT 제외)". P18 해설 ②(428행) "일반 핸드셰이크는 항상"은 맞으므로 유지하되 "PSK 단독 재개는 예외"를 덧붙이면 개념편과 맞는다. — RFC 8446 §2.2, §2.3(원문 확인).

### 부정확

2. [심각도: 부정확] C 1488행 그림 21-42 캡션 "②의 MIC로 "상대도 같은 PMK를 갖고 있음"을 서로 확인한다" — ②의 MIC는 단말→AP 방향 증명뿐이다. AP의 PMK 소유는 ③의 MIC로 단말이 확인한다(본문 1493·1494행은 정확). — "②의 MIC로 AP가 단말의 PMK 소유를, ③의 MIC로 단말이 AP의 PMK 소유를 확인한다(상호 인증)." — IEEE 802.11-2020 12.7.6(기억 근거), C 1494행과의 일관성.

3. [심각도: 부정확] C 1517행(WPA3 동기 상자)과 C 1266행 SVG(WPA2 "남은 문제: … KRACK · 관리 프레임" → WPA3), S 224행(무선 공격 카드 "KRACK … 대응: WIPS, 서버 인증서 검증, WPA3") — KRACK을 WPA3가 해결한 것처럼 읽힌다. KRACK은 802.11 4-way(그리고 그룹 키 핸드셰이크)의 키 재설치 처리 결함이고, WPA3도 SAE 뒤에 같은 4-way를 쓴다(C 1529행). 대응은 구현 패치(C 1690행이 정확)다. KRACK은 비밀번호를 알아내는 공격도 아니다. — C 1517: KRACK 문장 끝에 "(이 결함은 단말·AP 패치로 고쳤고, WPA3도 SAE 뒤에 같은 4-way를 쓴다)"를 넣는다. C 1266 SVG: "KRACK(패치) · 관리 프레임"으로 바꾸거나 KRACK을 빼고 "디인증 · 관리 프레임"으로. S 224: "KRACK: 4-way ③ 재전송 → 키 재설치 → 논스 재사용(대응: 패치)"로 대응을 분리. — Vanhoef & Piessens, CCS 2017(기억 근거).

4. [심각도: 부정확] P 387행(16번 해설 ③) "암호화된 데이터는 압축이 거의 되지 않고" — 선지 ③(단편화 → MAC → 압축 → 헤더 → 암호화)은 압축이 암호화보다 앞에 있으므로 이 해설은 선지와 맞지 않는다. 틀린 점은 MAC이 압축보다 먼저인 것과 헤더 뒤에 암호화하는 것이다. — "③ 틀리다. MAC은 압축된 단편에 대해 계산하므로 압축이 MAC보다 먼저다. 또 헤더는 평문이어야 수신자가 타입과 길이를 읽을 수 있으므로 암호화 뒤 맨 마지막에 붙는다." — RFC 5246 6.2.2~6.2.3(기억 근거).

5. [심각도: 부정확] C 500행(그림 21-15 "SA 식별 = (SPI, 목적지 IP 주소, 보안 프로토콜 AH/ESP)"), C 508행 표, C 728행, S 110행, P 229행(9번 해설 ② "이 세 값의 조합이 SA를 식별한다") — 세 값 식별은 RFC 2401의 정의다. 현행 RFC 4301은 유니캐스트 SA를 SPI 하나로 식별할 수 있고(프로토콜 결합은 구현 선택), 목적지 주소는 멀티캐스트 등에서 쓴다. 시험 관용은 세 값이므로 문제 정답(9번 ④)은 그대로다. — 본문 정의는 유지하고 C 508행 뒤 또는 `.deep`에 "RFC 2401은 (SPI, 목적지 주소, 프로토콜)로 정의했고, RFC 4301(2005)은 유니캐스트에서 SPI만으로도 SA를 찾을 수 있게 했다. 시험은 세 값으로 답한다"를 둔다. — RFC 4301 §4.1(원문 확인).

### 용어

6. [심각도: 부정확] C 273행 SVG "SPI (Security Parameters Index)"와 C 477행·P 181행·S 101행 "SPI(Security Parameter Index)", GLOSSARY "Security Parameter Index" — 장 안에서 원어가 둘로 갈린다. RFC 4301~4303 원문은 "Security Parameters Index"(복수)다. — 원고 3곳(C 477, P 181, S 101)을 "Security Parameters Index"로 통일하고, GLOSSARY SPI 행 원어도 바꾸도록 GLOSSARY 담당에 넘긴다(영향: 위 3곳, 다른 장에는 없음). GLOSSARY를 유지하기로 하면 C 273 SVG만 단수로 바꾼다. — RFC 4301 §4.1 원문 표기.

7. [심각도: 보완] C 509행 표 "SPI 보안 파라미터 색인" — GLOSSARY 이칭은 "보안 매개변수 색인". — "보안 매개변수 색인"으로 바꾼다. — GLOSSARY.tsv SPI 행.

8. [심각도: 보완] C 1414행 "CCMP(CTR mode with CBC-MAC Protocol)" — GLOSSARY 원어 "Counter Mode with CBC-MAC Protocol"(C 1360행·P 550행·S 48행도 이 표기)과 다르다. — "CCMP(Counter Mode with CBC-MAC Protocol)"로 통일. — GLOSSARY.tsv CCMP 행.

9. [심각도: 보완] C 603행 IKEv1 인증 방식 "공개키 암호화(Public-key Cryptography)" — IKEv1의 방식 이름은 공개키로 논스·ID를 암호화하는 "Public Key Encryption"(RFC 2409 5.2, 개정판 5.3)이다. Public-key Cryptography는 공개키 암호 전체를 가리키는 상위어다. — "공개키 암호화(Public Key Encryption)". — RFC 2409 §5(기억 근거).

### 보완

10. [심각도: 보완] C 730행(ip xfrm 해설 "수신용 SA에는 재전송 방지 윈도 크기가 잡혀 있고")과 C 579행·S 113·230행("기본 64") — 예시 출력의 수신 SA가 32인데 본문은 기본 64라 해, 수험생이 둘 중 하나를 틀렸다고 읽을 수 있다. — 730행 끝에 "예시의 32는 strongSwan의 기본값이다. RFC 4303은 최소 32를 요구하고 64를 기본으로 권고한다"를 덧붙인다. — RFC 4303 §3.4.3, strongSwan charon.replay_window 기본 32(기억 근거).

11. [심각도: 보완] C 222행 "IPv6 설계 과정에서 함께 만들어졌고 IPv4에도 쓸 수 있다" — "IPv6에서 IPsec은 필수"라는 보기가 자주 나오는데, 이 장에는 이에 대한 판단 근거가 없다. — 뒤에 "초기 IPv6 노드 요구사항(RFC 4294)은 IPsec 구현을 필수(MUST)로 했지만 RFC 6434(2011)부터 권고(SHOULD)로 낮췄다. 구현 의무와 사용 의무는 다르다"를 한 문장으로 넣는다(또는 trap). — RFC 6434 §11, RFC 8504 §12(기억 근거).

12. [심각도: 보완] `.deep` 0개(규칙 3 기준 3~8개 미달). 다음 후보를 권한다(본문 흐름을 끊지 않는 위치).
    - (a) C 4절 끝: "SA 식별자의 변화" — 위 5번 내용.
    - (b) C 813행 그림 21-23 뒤: "MAC-then-Encrypt와 패딩 오라클" — 복호화 후 패딩을 먼저 검사해야 하므로 패딩 오류와 MAC 오류의 구분(오류 메시지·시간 차)이 오라클이 된다. Encrypt-then-MAC 확장(RFC 7366)과 AEAD가 이를 없앤 이유.
    - (c) C 908행 뒤: "전방향 안전성의 정확한 의미와 TLS 1.3의 예외" — 장기 키 노출 후에도 과거 세션키가 안전하다는 성질, PSK 단독(psk_ke)·0-RTT·세션 티켓 키(STEK)가 이 성질을 깨는 지점.
    - (d) C 1361행 표 뒤: "약한 IV 공격(FMS·PTW)이 가능한 이유" — RC4 KSA 첫 바이트들이 시드 앞부분(IV‖키)에 통계적으로 치우친다. IV가 평문이고 키 앞에 붙어 공격자가 시드 앞 3바이트를 안다는 점.
    - (e) C 1532행 그림 21-44 뒤: "SAE가 오프라인 사전 공격을 막는 이유" — PAKE(Password-Authenticated Key Exchange)의 성질, 교환 기록만으로 후보 비밀번호를 검증할 식이 없다는 것, Dragonblood(타이밍·캐시 부채널, 전환 모드 다운그레이드)와 hash-to-element(H2E) 대응.
    - (f) C 1690행 표 뒤: "KRACK에서 논스 재사용이 낳는 결과" — CCMP는 복호화·재전송, TKIP·GCMP는 위조까지 가능하다. 비밀번호는 드러나지 않는다.

### 의견(확신 낮음, 반영 여부는 집필자 판단)

- O1. C 1258행 SVG·1440행 표 "WEP (1999) 802.11 원 표준" — 802.11 원 표준은 1997년이고 1999년은 802.11-1999 개정판이다. 시험 교재는 대개 1999로 쓰므로 틀렸다고 단정하지 않는다. "802.11(1997/1999)"처럼 두는 방안.
- O2. C 264행 "수출 규제 때문에 … AH가 따로 필요했다" — AH가 분리된 이유로 흔히 드는 설명이지만 표준 문서에 근거가 있는 진술은 아니다. "흔히 드는 이유는"으로 완화하는 방안.
- O3. C 1508행 근처 — 단말 없이 AP의 EAPOL 메시지 1(RSN IE의 PMKID)만으로 오프라인 대입을 하는 PMKID 공격(2018)을 한 줄 덧붙이면 "디인증으로 핸드셰이크를 캡처한다"는 설명이 유일한 경로처럼 읽히지 않는다.
- O4. C 1261행·1440행 WPA3 — 개방망용 OWE(Wi-Fi Enhanced Open)가 WPA3와 함께 나왔다. 출제 빈도는 낮다.

## 다른 장 영향

- "TLS 1.3 → 항상 PFS" 표현은 s04·s07 원고에서는 grep으로 찾지 못했다(검색어: 항상 PFS, PFS 항상, 항상 전방향).
- KRACK은 s21 밖에 등장하지 않는다.
- "Security Parameter(s) Index"는 s21 밖에 등장하지 않는다.

상태: 완료
담당 파일: book/reports/s21-review.md
한 일: C 1~12절, P 36문제(필기 28·실기 8), S 전 절 검수. 지적 12건(오류 1, 부정확 5, 보완 6. 용어 4건 포함), 의견 4건, .deep 후보 6개 제시. RFC 8446·4301 원문 확인, 계산 문제 7종 재계산(모두 일치).
검사 결과: 필기 정답 유일성·정답표 일치 확인, 계산 오류 없음. 사실 오류는 TLS 1.3 "항상 PFS"(C 2곳, S 2곳) 하나.
확인 필요: strongSwan replay_window 기본 32, RFC 6434/8504의 IPsec 요구 수준(기억 근거). GLOSSARY SPI 원어를 복수형으로 바꿀지(GLOSSARY 담당 판단).
다음 사람에게: 오류 1(4곳)과 부정확 2~5를 먼저 반영하고 .deep 6개를 넣는다. 용어 6은 GLOSSARY 결정 후 반영.
