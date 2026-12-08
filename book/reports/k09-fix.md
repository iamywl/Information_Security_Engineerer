상태: 완료
담당 파일: book/silgi/concepts/k09-router-security.html, book/silgi/problems/k09-router-security-problems.html
입력: reports/k09-review.md(오류 1·부정확 5·보완 8·의견 4), reports/k09-qa.md(K9-20·22 경미 겹침)
완료 지점: 전부 반영, 검사 통과(2026-12-08)

## 지적별 반영 결과

| 지적 | 위치 | 반영 |
|---|---|---|
| 오류 5.1 uRPF allow-default | 개념 11절 설정·해설, 그림 K09-21, 심화 상자, 15절 표, 요약 목록 | 외부 G0/0을 `rx allow-default`로 바꾸고 해설(allow-default 없으면 인터넷 출발지 전부 폐기, 붙여도 10.10.5.5는 구체 경로 때문에 폐기). 수정안 ④대로 내부 G0/2 strict(allow-default 불필요) 예 추가, 해설 행 번호 3·6·9로 갱신. 옛 명령 `reverse-path`는 "strict 모드이나 기본 경로 처리는 IOS 판에 따라 다를 수 있으므로 allow-default를 명시"로 서술(검수자 기억 근거인 "rx allow-default로 변환"은 단정하지 않음). loose+allow-default가 무의미하다는 한 문장 추가. 그림 주석을 "기본 경로로만 닿는 출발지는 allow-default를 붙여야 통과(10.10.5.5는 해당 없음)"로 교체. 15절 표·요약에 "(기본 경로만 있는 외부 인터페이스는 allow-default 추가)" |
| 부정확: 권한 수준 0 | 개념 2절 trap | 0(disable·enable·exit·help·logout), 1, 15 기본, 2~14 관리자 정의, KISA는 1·15만 든다고 수정 |
| 부정확: show 명령 권한 | 개념 2절 trap | "EXEC 모드(사용자·특권)의 명령, 일부는 사용자 EXEC에서도, show running-config 등은 특권 EXEC만"으로 수정 |
| 부정확: RIP passive-interface | 개념 13절 7행 해설, 문제 25 모범답안·해설 | OSPF는 이웃 미형성으로 주입 차단, RIP는 수신 계속 → 인증·distribute-list in. 문제 25 모범답안에 "OSPF에서는" 한정. 정답·채점 기준 불변 |
| 부정확: 문제 28 (나) | 문제 28 모범답안, 빠른 정답표 | "기관 대역으로 가는 TCP는 모두 10번에서 먼저 일치 → 텔넷(20)·웹(30) 미도달"로 수정 |
| 부정확: 필기 s19 절 번호 | 개념 도입부 | Ingress는 s19#s4, Smurf는 #s6으로 링크 분리 |
| B-1 N-21 `no service tftp` | 개념 5절 표, 14절 대응표 | KISA 조치 예시 표기를 병기. "IOS 명령 참조에서는 찾기 어려운 표기"로만 적고 실제 IOS 동작은 단정하지 않음 |
| B-2 명령어별 권한 | 개념 3절 | `privilege exec level 15 show logging`/`telnet` 2줄 예와 해설, KISA 예시 명령 목록 |
| B-3 KISA 예시 명령 | 개념 5절 표(N-27·N-29), 4절 20~23행 해설(N-09) | `ip http active-session-modules exclude_webexec`, `ip dhcp bootp ignore`, `no password` 각 한 줄 |
| B-4 문제 13 인정 답안 | 문제 13, 빠른 정답표 | `rx allow-default` 인정, 해설에 기본 경로 경계 조건. 문제 22 해설에도 같은 조건(가산 요소) |
| B-5 문제 30 행 번호 | 문제 30 해설 | "첫 번째 deny 줄(2행)"로 통일 |
| B-6 OSPF 출력 | 개념 13절 | "Cryptographic authentication enabled"로도 나온다는 한 줄 |
| B-7 문제 20 인터페이스 번호 | 문제 20 해설 | 개념편 그림 K09-15와 번호가 다르니 그림을 보고 고르라는 문장 |
| B-8 무차별 대입 공격 표기 | 개념 1절 표(첫 등장), 3절 로그 해설 | 첫 등장(1절 표)에 "무차별 대입 공격(Brute-force Attack)" 병기, 3절은 "무차별 대입 공격"으로 |
| 의견 1 소형 서비스 11.3 | 개념 5절 표 | 반영: "(시스코 하드닝 가이드는 12.0으로 적는다)" |
| 의견 2 exec-timeout 기본값 | 개념 4절 2행 해설 | 반영: 점검 답안은 기본값에 기대지 말고 명시 |
| 의견 3 UDP 무상태 한계 | 개념 9절 7행 해설 | 반영 |
| 의견 4 Land 순서 | 개념 9절 show 해설 | 반영: "내부 호스트 위장 시도(출발지=목적지면 Land 공격[Land Attack])" |
| QA K09-20 | 그림 | "10.10.x.x → 통과" 라벨을 내부망 상자 아래(640,230)로 옮겨 위조 화살표와 분리. 렌더 확인 |
| QA K09-22 | 그림 | "echo 요청 / → 10.20.0.255"를 화살표 위 두 줄로 묶음, 피해자로 가는 화살촉 3개를 622·655·688로 벌려(교차 없음) 뭉침 해소. 렌더 확인 |
| 지시: 그림 번호·머리 | 두 파일 | K9-n → K09-n(개념 27, 문제 P1·P2 및 본문 참조 전부), 개념편 머리 "· CHAPTER 09" → "· K09"(문제편은 이미 K09) |

정답이 바뀐 문제 없음(실기 서술·단답형이라 번호 분포 해당 없음). 빠른 정답표 13·28을 해설과 맞춤.

## 검사 결과
- 태그 짝 오류 0, SVG 파싱 오류 0, id 중복 0(두 파일).
- check_terms: 개념편 누락 0·옛 표기 0·비괄호 0·보류 4(기존과 같은 동음 행), 문제편 누락 0·보류 2. --parens 잇댐·겹침 0, --splits 0(두 파일). "기본 경로(Default Route)" 병기는 새 첫 등장 위치(11절 3행 해설, 문제 13 해설)로 옮김.
- 그림 K09-20·21·22 rsvg 렌더 육안 확인: 겹침 없음.

## 확인 필요
- 권한 수준 0의 다섯 명령, RIP passive-interface의 수신 지속, OSPF 출력의 "Cryptographic authentication" 표기: 검수 보고서 기준 기억 근거(원문 미확인). 원고는 검수 수정안 문구대로 썼다.
- `no service tftp`가 IOS 명령 참조에 없다는 점: 부재 미증명. 원고는 "찾기 어려운 표기"로만 서술.

## GLOSSARY 추가 후보
- 없음

```
상태: 완료
담당 파일: book/silgi/concepts/k09-router-security.html, book/silgi/problems/k09-router-security-problems.html
한 일: 검수 지적 18건(오류 1·부정확 5·보완 8·의견 4) 전부 반영, QA 그림 2건 수정, 그림 번호 K9→K09 29개·머리 형식 통일. 문제 7개(13·20·22·25·28·30, 정답표 13·28) 해설 보정, 정답 변경 0.
검사 결과: 태그·SVG·id 오류 0, check_terms 누락 0, parens·splits 0, 그림 K09-20·21·22 렌더 확인.
확인 필요: 권한 수준 0·RIP passive 수신·OSPF 출력 표기(기억 근거), no service tftp 부재(미증명).
다음 사람에게: 커밋 가능. 11절 uRPF는 외부 rx allow-default / 내부 rx / G0/3 any 세 예로 바뀌었다.
```
