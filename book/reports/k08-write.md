상태: 완료

# k08 vpn-tls-wireless 신규 집필 보고서

담당 파일: book/silgi/concepts/k08-vpn-tls-wireless.html, book/silgi/problems/k08-vpn-tls-wireless-problems.html

## 완료 지점
- 개념(실습)편 완료: 12절(보안 프로토콜 캡처 틀, ESP·AH 덤프, IKE 캡처, IPsec 설정·상태 점검(strongSwan swanctl·ip xfrm·시스코 IOS), 원격 접속·SSL VPN 운영 점검, TLS 레코드·핸드셰이크 덤프, Wireshark TLS 분석·복호화, openssl·nmap 점검, 아파치 TLS 설정·HSTS, 무선랜 점검과 흔적 읽기(방어 관점), 무선 설정과 점검 기준, 한눈에 정리). 그림 21개(K8-1~K8-21), .deep 6개, 약 151KB.
- 문제편 완료: 단답형 18, 서술형 7, 실무형 5(총 30), 빈출 태그 10, 모든 문제에 모범답안·인정 답안(단답)·채점 기준·해설. 빠른 정답표 포함. 약 59KB.

## 한 일
- 16진수 덤프 4종(ESP 터널 116B, AH 전송 80B, AH 터널 76B(문제 26), TLS 1.3 ClientHello 189B·ServerHello 127B)을 스크립트로 생성해 IP 체크섬·TCP 체크섬·길이 필드·오프셋을 맞췄다. 키·난수 바이트는 설명용 값.
- 원어 병기: 개념편 약 75건, 문제편 약 55건 추가(파일 단위 첫 등장).
- 그림 21개 전부 렌더 확인. 겹침 2건(K8-5 상자-생명선, K8-8 화살표-상자) 수정, K8-17 연결선 추가.
- 무선 절은 공격 도구 실행 절차(인증 해제 주입·크래킹 명령)를 싣지 않고, 방어자가 보는 화면(nmcli 주변 AP 목록, Wireshark 인증 해제·EAPOL 프레임)과 대응 설정 중심으로 썼다.

## 검사 결과
- 태그 짝·SVG XML 파싱·id 중복·style 속성: 두 파일 모두 통과(SVG 21개 오류 0).
- check_terms: 두 파일 누락 0, 옛 표기 0, 비괄호 0(보류: ESP/TLS/MIC/CBC 동형이의 표제어만).
- --parens: 잇댐 0, 겹침 0(개념편 수식 겹침 1건은 식 `(4 + 2) × 4` 계열로 허용 범주). --splits: 0.
- 문제 수: 단답 18 / 서술 7 / 실무 5. 전 문제 재풀이로 수치(AH 길이 28·16, SPI 10768, 순서 28, IKE 길이 0x130=304 등) 검산.

## 분량
- 개념편 151KB로 AUTHORING-silgi 기준(60~120KB)을 넘는다. SVG가 큰 비중이며 "분량을 줄이지 않는다" 원칙에 따라 유지. 줄여야 하면 5절(원격 접속 VPN)과 9절(웹 서버 TLS, k12와 일부 겹침)을 먼저 검토.

## 확인 필요
- tcpdump IKE 출력 표기(`parent_sa ikev2_init[I]`, `child_sa  ikev2_auth[I]`, `NONESP-encap`, `UDP-encap`, `isakmp-nat-keep-alive`, IKEv1 `phase 1 I ident[E]`·`agg`·`phase 2/others I oakley-quick[E]`) — 개념편 3절, 문제 07·27. 버전별 띄어쓰기·표기 차이 가능(본문에 "버전에 따라 조금 다르다" 명시).
- `swanctl --list-sas` 출력 행 형식, `ip xfrm policy`의 out 템플릿에 spi가 표시되는지 — 개념편 4절.
- 시스코 `show crypto ipsec sa` 출력 배치와 `MM_KEY_EXCH`=PSK 불일치 경향 — 개념편 4절, 문제 08·28.
- ike-scan 공격적 모드 출력 형식 — 개념편 4절("출력 일부"로 표기).
- `openssl s_client -brief` 출력 행, OpenSSL 3의 TLS 1.1 거부 오류 문자열(`0A00042E … SSL alert number 70`) — 개념편 8절, 문제 11.
- nmap ssl-enum-ciphers 경고 문구("64-bit block cipher 3DES vulnerable to SWEET32 attack", "Broken cipher RC4 is deprecated by RFC 7465") — 개념편 8절, 문제 29.
- Wireshark 정보 열 표기(`IKE_SA_INIT MID=00 Initiator Request`, `Key (Message 1 of 4)`, TLS 1.3의 `Server Hello, Change Cipher Spec, Application Data…`), 필드명 `tls.handshake.version` — 개념편 3·7·10절.
- nmcli `dev wifi list` 열 구성과 보안 없음 표기 `--` — 개념편 10절.
- WESP(Wrapped ESP) 언급 — 개념편 2절 심화.

## 필기 정정 후보
- 없음(필기 SECTION 21과 충돌하는 사실은 찾지 못함). 참고: 필기 21절의 `ip xfrm state` 예와 이 장 4절의 SPI 값은 다른 예다(의도).

## GLOSSARY 추가 후보
- 패스워드 스프레잉(Password Spraying) — k08 5절
- 분할 터널링(Split Tunneling) — k08 5절
- 원격 접속 VPN(Remote Access VPN) — k08 5절(필기 s21 표에는 영문 소문자로 있음)
- 이블 트윈(Evil Twin), 악성 AP(Rogue AP) — k08 10절(필기 s21에서 쓰지만 GLOSSARY에 없음)
- 인증 해제 공격(Deauthentication Attack) — k08 10절
- SNI(Server Name Indication), ECH(Encrypted Client Hello) — k08 6절
- 트래픽 선택자(Traffic Selector, TS) — k08 3·4절
- 의사난수 함수(PRF)는 이미 있음. RSN(Robust Security Network) — k08 문제 18

## 다음 사람에게
- 검수 시 위 "확인 필요"의 도구 출력 형식을 실제 도구로 대조하면 된다. 덤프 값은 scratchpad 스크립트로 재생성 가능(보고서에 생성 규칙만 남김: IP·TCP 체크섬 계산, 키·난수 자리는 SHA-256 기반 고정 시드).
- 링크: 필기 s21 앵커(#s1, #s3~#s8, #s10, #s11), 실기 k06 파일. CHAPTER 12·19는 파일이 아직 없어 텍스트로만 가리켰다.
