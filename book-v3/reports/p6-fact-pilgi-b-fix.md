# P6 사실 확인 반영 — pilgi-b (s09~s16)

상태: 완료
입력: reports/p6-fact-pilgi-b.md (수정 지시 필수 2건, 선택 7건)
기준일: 2026-12-09

## 지시별 반영 결과

| # | 구분 | 위치 | 결과 | 비고 |
|---|---|---|---|---|
| 1 | 필수 | s15 개념편 C 437 (pam_securetty) | 반영 | 지시 문구 그대로: "현행 Linux-PAM의 pam_securetty는 /etc/securetty가 없으면 검사를 통과시킨다(root 로그인을 막지 않는다). 그래서 점검할 때는 …" |
| 2 | 필수 | s14 개념편 C 2058 (SMBv1 기본 미설치) | 반영 | "SMBv1 서버가" + 괄호(Home·Pro 클라이언트 1709 잔존 후 미사용 시 자동 제거) 모두 넣음 |
| 3 | 선택 | s16 저작권법 호 번호 3곳 | 반영 | 개념편 C 1809 표 머리 "제101조의3 제1항 제6호", 문제편 P 442 "제101조의3 제1항 제6호가", 요약본 S 241 "제101조의3 ① 6호:". `grep -rn "101조의" pilgi silgi` 결과 s16 외 사용처 없음 |
| 4 | 선택 | s14 개념편 C 1563 (PAC 추가 서명 시기) | 반영 | 지시 문구 그대로. 단 이 문단이 s14 안에서 CVE 첫 등장이 되어 check_terms가 누락 1건을 잡았으므로 첫 CVE에 "취약점 식별 번호 CVE[Common Vulnerabilities and Exposures]-2020-17049"로 병기(괄호 안이라 대괄호 사용) |
| 5 | 선택 | s13 개념편 C 1841 (SameSite Lax 2분 예외) | 반영(문장 결합 조정) | 지시 문구 뒤에 기존 괄호 "(세부 동작은 브라우저와 버전에 따라 다르고 변경될 수 있다)"가 바로 붙어 괄호가 둘 연달아 생기므로 하나로 합침: "임시 예외를 두었다(크롬 기준. 없앨 예정이라고 밝힌 임시 조치이며, 세부 동작은 브라우저와 버전에 따라 다르고 변경될 수 있다)." 사실 내용은 지시와 같음 |
| 6 | 선택 | s16 개념편 C 1199 (mmap 무작위 폭) | 반영 | 지시 문구 그대로, 지수는 기존 표기에 맞춰 `2<sup>8</sup>`. 다음 문장 "정확한 비트 수는 커널 빌드 설정과 sysctl(vm.mmap_rnd_bits)에 따라 다르다"는 그대로 둠(모순 없음) |
| 7 | 선택 | s16 개념편 C 1321 (strlcpy) | 반영 | "(BSD에서 시작했고 glibc에는 2.38부터 들어왔다)" |
| 8 | 선택 | s09 개념편 C 2684 (서명 카운터 0) | 반영 | 지시 문구 그대로 |
| 9 | 선택 | s11 개념편 C 1195 문단 (은닉 채널 대역폭) | 반영 | 문단 끝에 한 문장 추가: "TCSEC 지침은 초당 100비트를 넘는 채널을 높은 대역폭으로, 초당 1비트 미만인 채널을 대개 수용할 수 있는 수준으로 본다." 표준 번호는 넣지 않음 |

보류 0건. 문제 정답·정답 분포 변화 없음(문제편 수정은 해설 ④ 한 줄의 조항 표기뿐).

## 수정 파일

- pilgi/vol2-concepts/s09-authentication-concept.html
- pilgi/vol2-concepts/s11-access-threats-concept.html
- pilgi/vol2-concepts/s13-client-security-concept.html
- pilgi/vol2-concepts/s14-windows-security-concept.html
- pilgi/vol2-concepts/s15-unix-linux-security-concept.html
- pilgi/vol2-concepts/s16-system-attacks-concept.html
- pilgi/vol2-concepts/s16-system-attacks-problems.html
- pilgi/vol1-summary/s16-system-attacks.html

## 검사 결과

- 태그 짝(html.parser): 8개 파일 모두 오류 0, 미닫힘 0.
- SVG XML 파싱: 8개 파일 모두 실패 0. 그림은 고치지 않아 렌더 생략.
- check_terms.py 기본·--parens·--splits: 8개 파일 모두 HEAD 판과 같은 수치(새 누락·괄호·분할 0). s14의 CVE 누락은 위 4번에서 병기해 해소.

## 확인 필요

없음(이번 반영 범위). 사실 확인 보고서의 확인 불가 14건은 원고 문구를 바꾸지 않았다.

## GLOSSARY 추가 후보

없음.

---

상태: 완료
담당 파일: 위 8개 원고 파일, reports/p6-fact-pilgi-b-fix.md
한 일: 필수 2건·선택 7건 모두 반영(저작권법 호 번호 3곳 포함 수정 위치 11곳), s14 CVE 첫 등장 병기 1건 추가, s13 괄호 결합 1건 조정
검사 결과: 태그 짝·SVG 파싱·check_terms(기본/--parens/--splits) 모두 기존 대비 증가 없음
확인 필요: 없음
다음 사람에게: PROGRESS.md 반영은 메인 세션 몫. 커밋하지 않음.
