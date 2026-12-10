# P6 사실 확인 반영 — silgi-a (k01~k07)

상태: 완료
담당 파일: silgi/concepts/k01-windows-ops.html, k02-unix-ops.html, k04-unix-vuln-check.html, k05-windows-vuln-check.html, k06-protocol-analysis.html, k07-network-attack-analysis.html, silgi/problems/k04-unix-vuln-check-problems.html
입력: reports/p6-fact-silgi-a.md "수정 지시 목록" F-1~F-7(선택 항목 포함) + F-6 보완(k01 C:1327·k05 C:902의 `Account Lockout  Success`)
한 일: 수정 지시 9건(F-1, F-2, F-2b, F-3, F-4, F-5, F-6 k01, F-6 k05, F-7) 모두 반영, 보류 0. 정답·배점 변경 없음(채점 문구 손대지 않음).
검사 결과: 변경 7개 파일 모두 태그 짝 오류 0, 열린 태그 0, id 중복 0, SVG 파싱 실패 0(그림은 고치지 않아 렌더 생략). check_terms.py 기본·--parens·--splits 결과가 HEAD 대비 동일(새 누락·겹침 0; 기존 지적은 그대로 — k05 "디지털 서명" 옛 표기는 줄 번호만 1 밀림).
확인 필요: 없음(새로 단정한 사실은 모두 p6-fact-silgi-a.md의 1차 출처 판정 "맞음/정확한 값" 범위).
다음 사람에게: PROGRESS의 해당 "[P5 확인 필요]" 줄은 p6-fact-silgi-a.md 판정대로 [해결] 처리 가능(메인 세션 몫). GLOSSARY 추가 후보 없음.

## 지적별 반영 결과

| 지시 | 파일·위치 | 결과 | 내용·사유 |
|---|---|---|---|
| F-1 | problems/k04-unix-vuln-check-problems.html:496 | 반영 | "예전 이름인 without-password로 표시하는 판도 있으므로" → "OpenSSH 판에 따라 이 값을 예전 이름 without-password로 표시하므로(예: 9.6)" |
| F-2 | concepts/k02-unix-ops.html:455 (secure 로그 1행 해설) | 반영(문구 조정) | 원고 현재 문구는 보고서 인용과 달리 "배포판에 따라 2행의 PAM 서비스 이름이 달라질 수 있지만"이었음. 이를 "다만 RHEL 계열은 `sudo -i`에 별도 PAM 서비스 sudo-i(설정 파일 /etc/pam.d/sudo-i)를 쓰므로 2행이 `pam_unix(sudo-i:session)`으로 찍히는데, 판단에는 영향이 없다."로 바꾸고 괄호 밖 독립 문장으로 뺐다(지시 문구 그대로 괄호 안에 넣으면 --parens "겹침" 발생). |
| F-2b | concepts/k04-unix-vuln-check.html:459 (U-05) | 반영 | "리눅스의 기본 C 라이브러리는 그 줄을 건너뛸 수 있지만" → "glibc(리눅스의 기본 C 라이브러리)는 #으로 시작하는 줄을 주석으로 보고 건너뛰지만". glibc 처음 등장이라 풀이를 괄호로 남김. |
| F-3 | concepts/k05-windows-vuln-check.html:749 | 반영 | "최신 IIS에서" → "IIS 10.0(윈도우 서버 2019 이상, 서버 2016의 IIS 10.0에서는 동작하지 않음)에서" |
| F-4 | concepts/k06-protocol-analysis.html:914 | 반영 | "흔히 윈도우가 1024처럼 작은 고정 값이고" → "윈도우가 1024로 고정이고". 문제편 Q28(P:375) 모범답안·채점 그대로이며 본문과 일치 확인. |
| F-5 | concepts/k07-network-attack-analysis.html:609 | 반영 | "출발지 포트나 seq가 다를 수 있다" 뒤에 "(기본은 출발지 포트가 시도 번호만큼 늘고 seq도 바뀐다. 출발지 포트를 고정한 스캔은 seq만 바뀐다)" 추가. |
| F-6 (k01) | concepts/k01-windows-ops.html 10절 auditpol 해설 steps | 반영 | `Logon Success` 다음에 항목 추가: "`Account Lockout Success`: 이 하위 범주가 남기는 것은 잠긴 계정으로 로그온을 시도했을 때의 4625(실패)뿐이라 Success만으로는 남는 기록이 없다. Failure를 켠다." |
| F-6 (k05 보완) | concepts/k05-windows-vuln-check.html C:902 출력 아래 판정 목록 | 반영 | `Logon  Success` 다음에 항목 추가: "같은 로그온 이벤트 범주다. 이 하위 범주가 남기는 것은 잠긴 계정으로 로그온을 시도했을 때의 4625(실패)뿐이라 성공만 켜서는 남는 기록이 없다. 실패를 켠다." (k05 판정 목록의 표기 관례인 한글 "성공·실패"를 따름) |
| F-7 | concepts/k01-windows-ops.html:1267 | 반영 | "최근 버전은 정책으로 포함할 수 있게 바뀌는 등 버전·업데이트마다 다르므로" → "2022년 10월 누적 업데이트부터 「관리자 계정 잠금 허용」(Allow Administrator account lockout) 정책으로 포함할 수 있고(새로 설치한 장비만 기본 사용, 네트워크 로그온에만 적용되고 콘솔 로그온은 잠기지 않는다) 장비마다 상태가 다르므로" |

## 반영하지 않은 것

- 없음. 아래 조치 명령 블록(k01·k05의 `auditpol /set`)에 Account Lockout 줄을 추가하는 것은 지시 범위 밖이라 넣지 않았다(본문 해설에 "실패를 켠다"로 충분).
