상태: 완료
담당 파일: book/silgi/concepts/k99-command-ref.html (문제편 없음)
한 일: 실기 K01~K20 개념편의 <pre>·표에서 명령·옵션·설정 파일·지시자를 뽑아 14절 52표(549행)로 정리. 행마다 근거 장·절 앵커 링크(링크 전부 유효 확인). 그림 3개(K99-1 영역 지도, K99-2 리눅스 설정 파일 지도, K99-3 리눅스↔윈도우 초동 점검 명령 짝), .deep 3개, 원어 병기 약 170건(장 단위 첫 등장). 206KB.
검사 결과: 태그 짝 0 오류, id 중복 0, SVG 3개 XML 파싱 통과·rsvg 렌더 확인(겹침 없음), 내부 링크·앵커 깨짐 0, style 속성·script·fill/stroke 0, check_terms 누락 0/옛 표기 0/보류 0/비괄호 0, --parens 잇댐 0·겹침 0, --splits 0.
확인 필요: 새 사실 없음(모든 행은 장 본문에서 가져오고 grep으로 대조함). 단, 아래 "반영 후 재확인 필요" 장은 원고가 바뀌면 해당 행을 다시 대조해야 한다.
다음 사람에게: 각 장의 검수 반영이 끝나면 아래 목록의 장만 다시 대조한다(절 번호 앵커가 바뀌면 링크도 다시 검사: /tmp 스크립트 대신 태그·href·id 대조로 충분).

## 구성
1 부록 지도와 읽는 법(프롬프트 표, "검사 명령 ↔ 반영 명령" 짝 표, 그림 K99-1) · 2 윈도우(K01·K05) · 3 유닉스·리눅스(K02·K03·K04, 그림 K99-2) · 4 네트워크 분석(K06·K07·K08) · 5 라우터·스위치(K09·K07·K10) · 6 응용 서비스 DNS·SNMP·FTP·DHCP(K10·K04) · 7 웹 서버·웹 앱(K12·K11·K08·K19) · 8 메일(K13·K04) · 9 DB(K14·K05) · 10 Snort·iptables(K16·K07·K18·K19) · 11 점검 도구(K17·K03·K19) · 12 클라우드 CLI(K15) · 13 침해 대응·포렌식 공통(K18·K20·K19, 그림 K99-3) · 14 한눈에 정리(.key 3, .trap 함정 모음, .tip).
- 지시받은 10개 영역에 "응용 서비스(DNS·SNMP·FTP·DHCP)"와 "침해 대응·포렌식 공통"을 더했다(K10·K18·K20의 명령을 둘 곳이 필요).
- K21(법규)에는 명령·설정이 없어 절을 두지 않았다(그림 K99-1 캡션에 명시).
- 페이지 머리: `실기편 · 부록 명령어·설정 요약 · K99`(PART 대신 "부록"). 그림 번호 K99-1~3.

## 반영 후 재확인 필요(작성 시점의 현재 파일 기준으로 씀)
- K16: k16-fix 완료됐으나 미커밋 상태의 파일 기준. 10절 전체.
- K17: 검수(k17-review) 진행 중. 작성 도중 파일이 바뀐 흔적이 있음(twprint 예에 `-t 4`가 추가됨 → 현재 파일대로 반영). 11절 전체.
- K19: 검수 진행 중. 4.5·7.4·10.2·11.1·13절의 K19 행.
- K20: 검수 진행 중. 13절의 라이브 수집·dd·lastlog·ls -lZ 행.
- K18: 검수 전(QA만 통과). 3.3·10.3·13절의 K18 행.
- K21: 검수 전이나 이 부록에 행 없음.

## 작성 중 고친 것(장 본문과 대조해 표현을 장에 맞춤)
- sc sdshow 해석, BitLocker Protection Off, TcpipNetbiosOptions 값, ps 위장 판정, recent hitcount("4번째부터 차단"), connlimit("3개까지 허용"), MySQL 오류 코드 뜻, postconf -n 뜻, 465 포트 설명, IAM 키 비활성 이유, rsyslog `-`의 뜻, goaway 범위 등을 장의 문장대로 맞췄다. 장에 없는 단정(예: Snort 룰 평가 순서, GTSM 명칭, PASSWORD_LOCK_TIME 단위 일반화)은 지웠다.

## 필기 정정 후보
없음.

## GLOSSARY 추가 후보
- 표시 필터	Display Filter	(Wireshark)
- BPF	Berkeley Packet Filter	BPF	캡처 필터
- SNI	Server Name Indication	SNI
- ACE	Access Control Entry	ACE	접근통제 항목
- NLA	Network Level Authentication	NLA	네트워크 수준 인증
- CAR	Committed Access Rate	CAR	(K09 그림 캡션에 있음)
- MQC	Modular QoS CLI	MQC	(K09 심화에 있음)
- MTA-STS, TLSRPT(K13) — 이 부록에서는 code로 표기해 병기 검사에서 뺐다.

## style.css
부족한 점 없음(기존 클래스만 사용).
