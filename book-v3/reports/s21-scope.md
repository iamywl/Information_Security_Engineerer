# s21 출제 범위 보강(P2): WAP·기기 인증·RFID·모바일 보안

상태: 완료

## 완료 지점
- 개념편: 12절 "WAP과 기기 인증", 13절 "RFID와 모바일 보안"을 새로 넣고, "한눈에 정리"를 14절로 옮겨 key 상자 1개("WAP·기기 인증·RFID·모바일")를 더했다. 그림 21-49~21-56(8개), `.deep` 2개(합계 8), `.trap` 3개, `.motive` 4개를 추가하고 lead·toc를 고쳤다.
- 문제편: 필기 29~32를 새로 냈다(정답 ①②③④). 실기 29~36은 33~40으로 번호를 옮겼다(id·q-no·실기 정답표). 필기 정답표는 8행×4열로 다시 짰고 lead(40문제, 번호 범위, 배열 순서)도 고쳤다.
- 요약본: 5절 cards에 "WAP·RFID·모바일" 카드 1장을 넣었다(28.8KB).

## 개념편에 추가한 내용
| 절 | 소주제 | 그림 |
|---|---|---|
| 12 | WAP: 왜 등장했나(WML·WTLS·게이트웨이), WAP 1.x 계층 표(WAE·WSP·WTP·WTLS·WDP와 인터넷 쪽 대응), WTLS 등급 Class 1·2·3(WIM), WAP 갭과 대응 세 가지(게이트웨이 직접 운영, 응용 계층 E2EE, WAP 2.0 종단 간 TLS), 함정(WAP을 Wireless Access Point로 쓰는 경우 포함) | 21-49 스택과 WAP 갭 |
| 12 | 기기 인증: 정의(사용자 인증과의 차이, IoT), 근거 4단계(식별자 → 공유 비밀 → 기기 인증서 → 하드웨어 TPM·SE·TEE·PUF), USIM AKA, PUF 원리, `.deep` 인증과 원격 증명 | 21-50 강도 사다리와 인증서 기반 시도-응답 |
| 13 | RFID 구성(수동형·능동형, 전방·후방 채널, 대역별 쓰임, NFC·EPC), 위협 표 7종(도청·스키밍·추적·복제·중계·재전송·DoS), 보호 기법 표 8종(물리적/암호 기반), 블로커 태그 원리, 경량 암호(PRESENT·HIGHT·LEA), `.deep` 랜덤 해시 락의 확장성·해시 체인 전방향 안전성·HB/LPN | 21-51 구성과 위협 지점, 21-52 해시 락과 랜덤 해시 락, 21-53 블로커 태그 트리 |
| 13 | 모바일 플랫폼 보안 모델: 정의(샌드박스·권한·코드 서명), 안드로이드와 iOS 비교 표, 샌드박스의 한계(허락된 권한, 노출 구성 요소를 통한 권한 빌려 쓰기, 커널 취약점) | 21-54 플랫폼 층 구조 |
| 13 | 앱 서명과 리패키징, 난독화·안티 디버깅·서버 측 증명 | 21-55 정상 배포와 리패키징 |
| 13 | 탈옥·루팅(정의, 무너지는 것 표, 탐지와 그 한계) | — |
| 13 | MDM·MAM(정의, BYOD, EMM·UEM, 비교 표), 모바일 위협·대응 표 | 21-56 MDM과 MAM 관리 범위 |

## 새 문제
| 번호 | 주제 | 유형 | 난이도 | 정답 |
|---|---|---|---|---|
| 29 | WAP 갭 | 옳은 것 | 중 | ① |
| 30 | RFID 보호 기법 | ㄱㄴㄷ 조합 | 상 | ② |
| 31 | MDM·MAM(BYOD 사례) | 사례 지문 | 하 | ③ |
| 32 | 모바일 플랫폼 보안 | 옳지 않은 것 | 중 | ④ |

네 문제를 모두 다시 풀어 정답이 하나뿐인지 확인했다. 32번 ②는 키 교체(rotation) 예외 때문에 시비가 붙지 않도록 "원칙적으로"를 넣고, 해설에 교체 이력도 옛 키의 승인이 있어야 한다는 점을 적었다. 필기 정답 분포는 ①~④ 각 8이다.

## 검사 결과
- 태그 짝 오류 0(3파일). SVG 56/2/6개 XML 파싱 오류 0. id 중복 0. `.deep` 8개(개념편).
- `check_terms.py --parens`: 잇댐 0, 겹침 0, 수식 0. 처음 생긴 수식 겹침 "(r, H(ID‖r))" 2건은 문장을 풀어 없앴다.
- `--splits`: 0.
- `check_terms.py`: 누락 0, 옛 표기 0, 보류 0. 비괄호 1건(개념편 줄 495 "SA … 보안 연관")은 원래 있던 오탐이다(s21-fix에서 확인).
- 렌더: 새 그림 8개를 rsvg-convert로 그려 넘침·겹침이 없는지 눈으로 확인했다.
- 요약본 28.8KB로 기준(20~30KB) 안이다.

## 쓰지 않은 것(확신 부족)
- WTLS 레코드의 세부 필드(명시적 순서번호 등)와 알려진 WTLS 취약점의 구체 내용. "데이터그램 위에서도 동작하도록 고쳤다"는 수준으로만 썼다.
- 안드로이드 런타임 권한이 도입된 버전과 iOS 대체 앱 마켓이 허용된 버전·지역. "지역 규제에 따라 다른 배포 경로가 열리는 경우가 생기고 있다"로만 썼다.
- RFID 대역별 판독 거리 수치, 태그 게이트 수, PRESENT의 키 길이와 라운드 수.

## 확인 필요
- EPC Gen2의 킬 비밀번호 32비트: 개념편 13절 "RFID 프라이버시 보호 기법" 표의 킬 명령 행. 기억에 근거했고 원문은 열람하지 않았다.
- UHF RFID 대역 "860~960MHz 범위"와 LF "125kHz대", HF 13.56MHz: 개념편 13절 "RFID의 구성" 본문. 기억 근거.
- 안드로이드 APK 서명의 키 교체 이력(v3 서명 방식) 예외: 개념편 13절 비교 표의 "코드 서명" 행, 문제편 32번 ② 해설. 기억 근거.

## GLOSSARY 추가 후보
| 한글 | 원어 | 약어 | 이칭 | 원어풀이 | 첫등장장 |
|---|---|---|---|---|---|
| WAP | Wireless Application Protocol | WAP | | 무선 AP(Wireless Access Point) 약어와 혼동 주의 | s21 |
| WTLS | Wireless Transport Layer Security | WTLS | | | s21 |
| WAP 갭 | WAP Gap | | | | s21 |
| WML | Wireless Markup Language | WML | | | s21 |
| WAE | Wireless Application Environment | WAE | | | s21 |
| WSP | Wireless Session Protocol | WSP | | | s21 |
| WTP | Wireless Transaction Protocol | WTP | | | s21 |
| WDP | Wireless Datagram Protocol | WDP | | | s21 |
| WIM | Wireless Identity Module | WIM | | | s21 |
| 기기 인증 | Device Authentication | | 디바이스 인증 | | s21 |
| IMEI | International Mobile Equipment Identity | IMEI | | 단말 고유 식별 번호 | s21 |
| PUF | Physically Unclonable Function | PUF | 물리적 복제 방지 기능 | | s21 |
| USIM | Universal Subscriber Identity Module | USIM | | | s21 |
| AKA | Authentication and Key Agreement | AKA | | | s21 |
| 상호 TLS | Mutual TLS | mTLS | | | s21 |
| 사물인터넷 | Internet of Things | IoT | | | s21(앞 장에 있으면 그 장) |
| RFID | Radio Frequency Identification | RFID | | | s21 |
| NFC | Near Field Communication | NFC | | | s21(s25와 확인) |
| EPC | Electronic Product Code | EPC | | | s21 |
| 킬 명령 | Kill Command | | | | s21 |
| 블로커 태그 | Blocker Tag | | | | s21 |
| 해시 락 | Hash Lock | | | | s21 |
| 랜덤 해시 락 | Randomized Hash Lock | | | | s21 |
| 패러데이 케이지 | Faraday Cage | | 패러데이 새장 | | s21 |
| 스키밍 | Skimming | | 무단 판독 | | s21 |
| 중계 공격 | Relay Attack | | 릴레이 공격 | | s21 |
| 거리 한정 프로토콜 | Distance Bounding Protocol | | | | s21 |
| 충돌 방지 | Anti-collision | | | | s21 |
| 재암호화 | Re-encryption | | | | s21 |
| LPN | Learning Parity with Noise | LPN | | | s21 |
| 사이드로딩 | Sideloading | | | | s21 |
| 리패키징 | Repackaging | | | | s21 |
| 탈옥 | Jailbreak | | | | s21 |
| 루팅 | Rooting | | | | s21 |
| MDM | Mobile Device Management | MDM | | | s21 |
| MAM | Mobile Application Management | MAM | | | s21 |
| BYOD | Bring Your Own Device | BYOD | | | s21 |
| EMM | Enterprise Mobility Management | EMM | | | s21 |
| UEM | Unified Endpoint Management | UEM | | | s21 |
| 원격 초기화 | Remote Wipe | | 원격 삭제 | | s21 |
| 선택적 초기화 | Selective Wipe | | 선택적 삭제 | | s21 |
| 권한(모바일) | Permission | | | | s21 |

## 마무리
상태: 완료
담당 파일: book/pilgi/vol2-concepts/s21-vpn-wireless-concept.html, book/pilgi/vol2-concepts/s21-vpn-wireless-problems.html, book/pilgi/vol1-summary/s21-vpn-wireless.html
한 일: 개념편에 2절(12·13절)과 그림 8개(21-49~56), `.deep` 2개, `.trap` 3개, 정리 key 1개를 더했다. 문제편에 필기 4문제(29~32, 정답 ①②③④)를 넣고 실기 번호를 33~40으로 옮겼다. 요약본에 카드 1장을 넣었다. 새 내용에는 원어 병기를 약 60건 달았다.
검사 결과: 태그·SVG·id 통과. 정답 분포 8/8/8/8. 괄호·분할 0. check_terms 누락 0(비괄호 1건은 원래 있던 오탐). 새 그림 8개 렌더 확인.
확인 필요: EPC Gen2 킬 비밀번호 32비트, RFID 대역 수치, 안드로이드 서명 키 교체 예외. 모두 기억 근거이고 원고 위치는 위에 적었다.
다음 사람에게: GLOSSARY 후보 42개를 검토해 달라. 이번 장의 문제는 40개이고 실기 번호가 바뀌었으므로, 실기 번호(29~36)를 가리키는 외부 문서가 있으면 33~40으로 고쳐야 한다(이번 작업 범위의 3파일 안에는 없음).
