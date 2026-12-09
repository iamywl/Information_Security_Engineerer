상태: 완료

# SECTION 21 학생 독자 검토 반영 (입력: reports/s21-student.md)

완료 지점: 지적 1~24 모두 처리, 정답 길이·주기 편향 처리, 필기 3문항 추가·재번호, 요약본 보완, 검사 완료.

담당 파일
- `pilgi/vol2-concepts/s21-vpn-wireless-concept.html`
- `pilgi/vol2-concepts/s21-vpn-wireless-problems.html`
- `pilgi/vol1-summary/s21-vpn-wireless.html` (29,952바이트)

## 지적별 반영 결과

| 번호 | 반영 | 내용 |
|---|---|---|
| 1 | 반영 | IKEv1 인증 방식 표 첫 등장에 "논스[Nonce, 한 번만 쓰는 값]"(GLOSSARY 풀이대로 "난수"가 아니라 "값"). 그림 21-18 캡션에 HDR·KE·Ni/Nr·IDi/IDr·HASH_I/HASH_R·i/r 범례 |
| 2 | 반영 | 그림 21-20 캡션에 SAi1/SAr1·SAi2/SAr2·KEi/KEr·Ni/Nr·CERTREQ·CERT·AUTH·TS·[ ] 풀이 |
| 3 | 반영 | 동기 상자에서 Oakley(DH 기반 키 결정 프로토콜)·SKEME(공개키 암호로 인증하고 키를 빠르게 갱신하는 기법)의 뜻을 문장으로 풀고, 5절 함정에 "IKEv1 = ISAKMP(틀) + Oakley·SKEME(키 교환 방식), 이름 조합만 묻는다" 한 줄 |
| 4 | 반영 | "64비트 확장 순서번호(ESN, Extended Sequence Number)" + "헤더에는 하위 32비트만, 상위 32비트는 양쪽이 세어 ICV에만 넣는다". 요약본 숫자 카드도 원어 병기 |
| 5 | 반영 | 그림 21-34 캡션에 RSN IE(Robust Security Network Information Element, 지원 암호·인증 방식 목록) 풀이와 "RSN은 10절" |
| 6 | 반영 | RTS[Request To Send], CTS[Clear To Send] |
| 7 | 반영 | 그림 21-39 캡션에 TA·TSC·TTAK·MSDU 풀이. "상위 32비트" 글자를 1단계로 가는 화살표 위(x 292 끝맞춤, y 60)로 옮김. 렌더 확인 |
| 8 | 반영 | 그림 21-40 캡션에 AAD(Additional Authenticated Data) 풀이 |
| 9 | 반영 | WPA 비교표 아래 문단: GCMP(Galois/Counter Mode Protocol), 192비트 모드(WPA3-Enterprise 선택 모드, 192비트 보안 강도 알고리즘 묶음 강제, 고보안 망용) |
| 10 | 반영 | 그림 21-41 캡션에 MSK(Master Session Key)와 "PMK는 MSK 앞부분(보통 256비트)" |
| 11 | 반영 | FMS[발견자 Fluhrer·Mantin·Shamir의 머리글자], PTW(발견자 Pyshkin·Tews·Weinmann의 머리글자) |
| 12 | 반영 | 그림 21-48 캡션에 WIPS 첫 풀이를 두고 아래 표의 중복 병기 삭제 |
| 13 | 반영 | 2계층 비교표 아래 문단: 터널과 세션의 뜻, 수험서의 비교 방식(PPTP 단일 터널 / L2TP 다중 터널·다중 세션), "다른 행이 더 자주 나온다" |
| 14 | 반영 | "패킷(Packet)이 지나는 중간 라우터(Router)에서는 누구나 그것을 읽고 고칠 수 있다" |
| 15 | 반영 | 그림 21-17 예시 18 상자를 범례와 같은 초록(bx-proc)으로. 캡션에 "예시 상자 색 = 범례 상태, 판정은 글자(붉은 글자 = 폐기)" 규칙 명시. 렌더 확인 |
| 16 | 반영 | "SAE(…, 비밀번호 기반 키 교환 방식인 Dragonfly를 고친 것)" |
| 17 | 반영 | 개념편 4절 SA·SPI·SAD·SPD 표에 PAD(Peer Authorization Database, "누구와 맺는가") 행 추가. 문제 10의 PAD 오답이 개념편 용어 짝이 됨(보기 그대로) |
| 18 | 반영 | 정답이 유일하게 가장 긴 보기인 문항: **15/33(45%) → 5/36(14%)**(동률 포함 6). 정답 문장을 줄이고 오답에 같은 수준의 조건·이유절을 붙임(2, 3, 4, 17, 18, 20, 21, 22, 25, 26, 27, 29, 30, 33, 34번). 특히 26번 83자 대 32~48자 → 62 대 48~58, 29번(구) 94자 → 61자, 32번(구) 89자 → 60자. 사실은 바꾸지 않음 |
| 19 | 반영 | 문구만으로 지워지던 오답을 개념편 혼동 짝으로 교체: 22(SSID 숨김이 요청 프레임까지 숨긴다 / MAC 필터링 = 기기 인증 / ESS·IBSS 정의 맞바꿈), 27(AP가 직접 판정 / EAP-TLS에 PEAP 동작 / PEAP에 EAP-TLS 동작), 28(악성 AP–WIPS·포트 802.1X / 재밍–채널 이동 / PSK 사전 공격–긴 패스프레이즈: 짝은 맞지만 사례와 다름), 33(구 31: NAC / 루팅 탐지+저장소 암호화, 정답 보기의 "선택적 초기화" 문구를 "앱 단위 원격 삭제"로 바꿔 지문과의 글자 대응 제거), 34(구 32: 이중 단정 삭제), 18(④ "기본으로…안전하다" 두 단정 → "PSK로 암호화되므로 재전송 보호가 보장된다"), 19(③ 서명=암호화 오해, ④ Random 값 비밀 오해) |
| 20 | 반영 | 문제 37(구 34) 그림 21-P2 아래 힌트 문구를 "왼쪽이 패킷의 앞쪽이다"(21-P1과 같은 중립 문구)로 교체. (나)가 ESP 헤더와 TCP 사이에 있다는 배치만으로 터널 모드를 추론할 수 있어 문제 성립. 렌더 확인 |
| 21 | 반영 | 개념편 TLS 버전 표: TLS 1.0 "CBC의 예측 가능한 IV(BEAST), MD5·SHA-1을 섞어 쓰는 PRF", TLS 1.1 "명시적 IV로 BEAST는 막았지만 PRF는 MD5·SHA-1 기반". 문제 42(구 39) 관련 개념의 OCSP 스테이플링에 한 줄 풀이와 SECTION 06 연결 |
| 22 | 반영 | 필기 3문항 추가(아래). 기기 인증·PUF, RFID 중계 공격·해시 체인, KRACK 대응, WPS PIN, PMKID, 블루투스 페어링/Just Works를 다룸. 11절 함정에 KRACK·WPS·PMKID 세 줄 추가 |
| 23 | 반영 | 개념편 hostapd 설명에 "1812는 인증, 과금(Accounting)은 UDP 1813(acct_server_port=1813)". 요약본 카드 "1812(인증)·1813(과금)" — GLOSSARY 주표기 "과금" 사용 |
| 24 | 반영(확인) | 의심 항목 검증: KRACK 공식 사이트 FAQ "Do we now need WPA3? No, … implementations can be patched in a backwards-compatible manner"와 Wi-Fi Alliance의 "인증 시험에 이 취약점 검사 의무화"를 확인. 원고 결론(대응은 패치)은 맞음. 표현을 "WPA3라는 규격이 해결한 것이 아니라 구현 패치, Wi-Fi Alliance가 인증 시험에 검사를 넣어 인증 기기는 패치를 갖추고 나온다"로 다듬음(동기 상자·심화 상자). 요약본 문구는 그대로 맞아 유지 |

### 추가한 필기 문항 (번호는 재번호 후)
- 29 KRACK·WPS·PMKID(옳은 것, 정답 ③ WPS 11,000번). 오답: KRACK 대응 = WPA3 전환 / KRACK으로 PMK·비밀번호 노출 / PMKID도 4-way 전체 필요.
- 32 기기 인증·RFID(ㄱㄴㄷㄹ, 정답 ① ㄱ·ㄴ·ㄹ): PUF 재생성, MAC·IMEI는 식별, 중계 공격은 암호 강화로 못 막음(거리 한정), 해시 체인의 과거 연결 차단.
- 36 블루투스 페어링(옳지 않은 것, 정답 ② Just Works가 중간자를 막는다).

### 번호·정답 분포
- 필기 33 → 36문항, 실기 34~41 → 37~44(내용 변경 없음, 그림 21-P2 문구만). 리드 문장·h2 범위·빠른 정답표 재생성. 정답표 위치는 그대로.
- 정답 분포: 8·8·9·8 → **9·9·9·9**.
- 정답 번호를 옮긴 문항(보기 순서를 섞고 해설 ①~④·ans-key·정답표를 함께 바꿈): 17 ③→①, 22 ③→④, 27 ①→③. 정답 내용은 그대로.
- 주기 반복: 전 12~18번(2341234), 20~28번(143214321)의 4주기 반복 → 제거. 현재 순서 `314234124312341214214423143323121342`, a[j]=a[j+4] 최대 연속 2, 같은 4블록 반복 0.
- 정답 최장 비율: 15/33(45%) → 5/36(14%).
- 모든 필기 문항을 다시 풀어 ans-key와 해설의 옳다/틀리다 판정이 질문 방향과 일치함을 스크립트로 대조(36문항 불일치 0).

### 요약본
- TLS_FALLBACK_SCSV(SCSV, Signaling Cipher Suite Value), RADIUS 1812/1813 뜻, ESN 원어, PMKID 공격 한 줄, PUF "키를 저장하지 않고 재생성", RFID 중계 공격 → 거리 한정, Just Works를 막는 방식(수치 비교·패스키·대역 외). 추가 사실은 문제 답의 예시값이 아니라 개념 사실이다. 크기 29,952바이트.

### 유지한 "좋았던 것"
- 그림 21-26, 네 조합 표와 그림 21-11·21-12, 그림 21-37 계산 예, 그림 21-17(색 한 칸만 수정), 그림 21-43과 SAE 심화 상자 모두 유지.

## 검사
- html.parser 태그 짝: 세 파일 오류 0. SVG XML 파싱: 개념편 57·문제편 2·요약본 6 통과. id 중복 0. 문제 44개(필기 36, 실기 8).
- 렌더(rsvg-convert, scratchpad `s21-student-fix/`): 그림 21-17, 21-39, 21-P2 — 겹침 없음.
- `tools/check_terms.py`: 누락 0 / 옛 표기 0 / 보류 0 / 비괄호 0(세 파일). 작업 전부터 있던 SCSV 누락 2건과 "보안 연관" 비괄호 1건도 고침.
- `--parens`: 잇댐 0 / 겹침 0. `--splits`: 0.

## 확인 필요
- 없음. (KRACK 대응은 krackattacks.com FAQ로 확인. ESN 상위 32비트 미전송·ICV 포함, TTAK 재계산 주기, PMK = MSK 앞부분, WPS PIN 반쪽 확인, hostapd acct_server_port는 기존 지식으로 썼고 원고에 수치를 새로 넣지 않음. 192비트 모드의 구성 알고리즘은 "384비트 타원곡선처럼 강한 키" 수준으로만 적음.)

## GLOSSARY 추가 후보
- 상대 인가 데이터베이스	Peer Authorization Database	PAD			s21
- 확장 순서번호	Extended Sequence Number	ESN			s21
- GCMP	Galois/Counter Mode Protocol	GCMP			s21
- MSK	Master Session Key	MSK		EAP 인증 결과로 단말과 인증 서버가 얻는 키 재료. PMK는 그 앞부분	s21
- RSN IE	Robust Security Network Information Element	RSN IE		비콘·연결 요청에 실리는 지원 암호·인증 방식 목록	s21
- TTAK	TKIP-mixed Transmit Address and Key	TTAK		TKIP 1단계 키 혼합 출력	s21
- MSDU	MAC Service Data Unit	MSDU			s21
- TSC	TKIP Sequence Counter	TSC			s21
- RTS / CTS	Request To Send / Clear To Send	RTS / CTS			s21
- 거리 한정 프로토콜	Distance Bounding Protocol				s21
- Oakley / SKEME (고유명, 원어 그대로)	s21
- Dragonfly (고유명, SAE의 바탕)	s21

상태: 완료
담당 파일: 개념편·문제편·요약본 s21
한 일: 지적 24건 전부 반영(의심 1건 1차 자료로 확인), 필기 3문항 추가(33→36, 분포 9·9·9·9), 정답 최장 15/33 → 5/36, 4주기 반복 제거(정답 위치 이동 3문항), 혼동 짝 오답 교체 7문항, 그림 수정 3개(21-17, 21-39, 21-P2), 캡션 약어 범례 8곳, 개념편 문단 3개·함정 4줄·표 행 1개 추가
검사 결과: 태그·SVG·id 통과, 렌더 겹침 없음, check_terms 0/0/0/0, parens·splits 0
확인 필요: 없음
다음 사람에게: 실기 문항(37~44)의 채점 기준은 여전히 분수(1/3, 1/4) 표기다. 필기편 문제편이라 이번 지시 범위 밖이지만 실기 배점 규칙(점수 표기)을 필기편에도 적용할지 전권 결정이 필요하다.
