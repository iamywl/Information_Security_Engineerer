상태: 완료
담당 파일: book/silgi/concepts/k15-cloud-sec.html, book/silgi/problems/k15-cloud-sec-problems.html
완료 지점: 개념(실습)편·문제편 모두 작성·검사 완료
남은 일: 없음(아래 확인 필요·GLOSSARY 후보는 메인/검수자 판단)

## 한 일
- 개념(실습)편 13절, 그림 25개(K15-1~25), `.deep` 5개, 163KB(SVG 비중이 커서 60~120KB 기준을 넘음, 다른 실기 장 140~154KB와 같은 수준).
  1 정의·5특징(탄력성 비용 계산 예, EDoS, 멀티테넌시) / 2 서비스 모델(책임 층 그림, XaaS) / 3 배치 모델(하이브리드 대 멀티 클라우드) /
  4 공동 책임 모델(공개 버킷 정책 JSON·명령·공개 차단 4설정·서명 URL) / 5 위협(위협 지도, 접근 키 유출 타임라인, SSRF→IMDS 순서도와 IMDSv1/v2 명령) /
  6 IAM(정책 줄 해석, 평가 순서 그림, 위험 정책 모양, 자격 증명 보고서 판정) / 7 네트워크(VPC 그림, 보안 그룹 대 네트워크 ACL, 상태 저장·비저장 그림, describe-security-groups 판정, ACL 규칙 순서 함정, 흐름 로그 해석) /
  8 데이터(봉투 암호화 그림, 키 관리 4방식, TLS 강제 정책, 암호 소거) / 9 감사 로그·사고 대응(CloudTrail 레코드 줄 해석, jq 타임라인, 대응 순서 그림·명령) /
  10 컨테이너·서버리스(탈출 경로 그림, docker inspect·history, 파드 securityContext) / 11 CASB·CSPM·CWPP·CIEM·CNAPP·제로 트러스트·ZTNA·SASE / 12 SecaaS(구축형 대비 그림, CSA 10범주와 연결 방식, DNS·MX 우회 예와 dig 출력, 장단점, 도입 체크, TLS 검사 심화) / 13 국내 제도(CSAP·클라우드컴퓨팅법, 법령 기준일 2026-12-08)·답안 골격·한눈에 정리.
- 문제편 30문제: 단답형 18, 서술형 7, 실무형 5(공개 버킷, 보안 그룹+흐름 로그, 감사 로그 타임라인, SSRF+감사 로그, 자격 증명 보고서+정책). 난이도 하 5·중 16·상 9, 빈출 태그 10. 모든 문제 모범답안·인정 답안·채점 기준·해설(관련 개념). 단답형 빠른 정답표 포함. 문제 문장에는 원어 병기 없음.
- 검산: 정책 평가(10), 네트워크 ACL 첫 일치(13), 유닉스 시간 1796691600 = 2026-12-08 01:00 UTC = 10:00 KST(27), UTC→KST 변환(28·29), 응답 크기 8바이트 = "web-role"(29), 키 경과 기간(30) 모두 다시 계산해 확인.

## 검사 결과
- 태그 짝·id 중복·SVG XML 파싱: 두 파일 모두 오류 0. style 속성·fill/stroke 직접 지정 0.
- 그림 25개 전부 rsvg-convert로 렌더해 확인. 겹침 2건(그림 K15-15 서브넷 제목과 화살표, K15-19 흐름 화살표가 ⑥ 상자 관통) 수정 후 재확인.
- check_terms --parens: 잇댐·겹침 0. --splits: 0.
- check_terms 누락: 개념편 2, 문제편 1. 모두 의도된 것:
  - STS: GLOSSARY의 STS는 Station-to-Station Protocol(s02)뿐이라 Security Token Service를 오탐. → GLOSSARY 추가 후보.
  - 공유 책임 모델/책임 공유 모델: `.trap`에서 이칭을 안내하는 문장. GLOSSARY에 같은 원어(Shared Responsibility Model)로 "공동 책임 모델(k15)"과 "공유 책임 모델(s26)" 두 행이 있다 → 정리 필요(아래).

## 확인 필요
- CSA SecaaS 작업반의 10범주 목록(IAM, DLP, Web Security, Email Security, Security Assessments, Intrusion Management, SIEM, Encryption, BC/DR, Network Security) — 개념편 12절 표, 문제편 21 해설. 원문 대조 권장.
- 클라우드컴퓨팅법의 이용자 보호 조항 요지("이용자 정보를 동의 없이 제3자 제공·목적 외 이용 금지", 침해사고·유출·서비스 중단 시 이용자 통지) — 개념편 13절 표. 조문 번호는 쓰지 않았다. 법규 검수자 확인 권장.
- AWS 세부 사실(사업자 고유, 시험 정답은 아님): `get-public-access-block` 미설정 시 오류 문구(4절), 자격 증명 보고서에서 루트의 password_enabled = not_supported(6절), CloudTrail 이벤트 기록 기본 90일(9절 심화), KMS 키 삭제 대기 7~30일(8절, 문제 25), 새 버킷 공개 차단 기본값 전환(4절, "추세"로만 서술).
- 보안 그룹 교체 시 기존 추적 연결이 바로 끊기지 않을 수 있다는 서술(9절 trap, 문제 23·27) — "~수 있다"로 완화해 둠.
- KISA 사이버 대피소 — "운영해 왔다"로만 서술, 현재 명칭·방식 확인 권장.

## GLOSSARY 추가 후보
(한글 / 원어 / 약어 / 이칭 / 원어풀이)
- 클라우드 컴퓨팅 / Cloud Computing
- 주문형 셀프서비스 / On-demand Self-service
- 광대역 네트워크 접근 / Broad Network Access
- 자원 풀링 / Resource Pooling / / 자원 공유
- 신속한 탄력성 / Rapid Elasticity / / 빠른 탄력성
- 측정 서비스 / Measured Service / / 측정 가능한 서비스
- 멀티테넌시 / Multi-tenancy / / 다중 임차 / tenant = 세입자
- 온프레미스 / On-premises
- 퍼블릭 클라우드 / Public Cloud; 프라이빗 클라우드 / Private Cloud; 커뮤니티 클라우드 / Community Cloud; 하이브리드 클라우드 / Hybrid Cloud; 멀티 클라우드 / Multi-cloud
- 클라우드 버스팅 / Cloud Bursting
- 공급자 종속 / Vendor Lock-in / / 벤더 종속
- EDoS / Economic Denial of Sustainability / EDoS / 경제적 지속 불능 공격
- 섀도 IT / Shadow IT
- 객체 스토리지 / Object Storage
- 서명 URL / Presigned URL / / 사전 서명 URL
- STS(클라우드) / Security Token Service / STS (기존 STS 행과 구분 필요)
- IAM / Identity and Access Management / IAM / 신원·접근 관리
- VPC / Virtual Private Cloud / VPC / 가상 사설 클라우드
- 보안 그룹 / Security Group
- 네트워크 ACL / Network ACL / NACL
- 상태 저장 / Stateful; 상태 비저장 / Stateless (주의: GLOSSARY에서 "상태 추적"이 상태 검사의 이칭으로 등록되어 있어 이 장은 "상태 저장/비저장"을 씀)
- 흐름 로그 / Flow Log
- 봉투 암호화 / Envelope Encryption
- 데이터 암호화 키 / Data Encryption Key / DEK; 키 암호화 키 / Key Encryption Key / KEK
- BYOK / Bring Your Own Key / BYOK; HYOK / Hold Your Own Key / HYOK
- 암호 소거 / Cryptographic Erase / / 암호학적 삭제, Crypto-shredding
- 기밀 컴퓨팅 / Confidential Computing
- 원격 증명 / Remote Attestation
- 컨테이너 / Container; 컨테이너 탈출 / Container Escape; 네임스페이스 / Namespace; cgroups / Control Groups / cgroups; 쿠버네티스 / Kubernetes
- 서버리스 / Serverless; DaaS / Desktop as a Service; FaaS / Function as a Service; CaaS / Container as a Service
- CASB / Cloud Access Security Broker / CASB / 클라우드 접근 보안 중개
- CSPM / Cloud Security Posture Management / CSPM
- CWPP / Cloud Workload Protection Platform / CWPP
- CIEM / Cloud Infrastructure Entitlement Management / CIEM
- CNAPP / Cloud-Native Application Protection Platform / CNAPP
- 제로 트러스트 / Zero Trust
- ZTNA / Zero Trust Network Access / ZTNA
- SASE / Secure Access Service Edge / SASE
- SSE / Security Service Edge / SSE
- SD-WAN / Software-Defined WAN / SD-WAN
- SWG / Secure Web Gateway / SWG / 보안 웹 게이트웨이
- FWaaS / Firewall as a Service / FWaaS
- IDaaS / Identity as a Service / IDaaS
- DRaaS / Disaster Recovery as a Service / DRaaS
- 오리진 서버 / Origin Server / / 원 서버
- 스크러빙 / Scrubbing / / 클린 존
- 연결 추적 — 이미 GLOSSARY에 있음(Connection Tracking). 사용함.
- 정리 필요: "공동 책임 모델"(k15)과 "공유 책임 모델"(s26)이 같은 원어로 두 행. 필기 s26·s29는 "공유 책임 모델"을 쓴다. 주표기 하나로 합치고 나머지를 이칭으로 옮기는 결정이 필요하다(이 장은 k15 행을 따라 "공동 책임 모델"로 썼고, `.trap`에 세 이름을 모두 적었다).

## 필기 정정 후보
- 출제 범위 기준표는 "최신 보안 주제 — 클라우드"를 s25로 매핑하지만 s25 개념편에는 클라우드 절이 없다(클라우드는 s12 가상화, s26 위탁, s29 CSAP, s31 법에 흩어져 있음). 서비스·배치 모델, 5특징, 공동 책임 모델을 필기에서 한곳에 정리할 필요가 있다. 이 장은 그 내용을 자체로 갖추고 s12·s26·s29·s31에 링크했다.
- 제로 트러스트·ZTNA·SASE가 필기편(s20·s21, 기준표 SECTION 30 "최신 네트워크 보안기술")에 없다. 이 장 11절에 실기 수준으로 넣었다.

## style.css에 부족했던 점
- 없음.

## 다음 사람에게
- 검수 시 우선 볼 곳: 12절 SecaaS 범주 표(CSA 10범주), 13절 클라우드컴퓨팅법 요지, 문제 10·13·27~29의 계산·변환.
- 다른 실기 장 링크: k04, k09, k11, k13, k14로 링크함(파일 존재 확인).
