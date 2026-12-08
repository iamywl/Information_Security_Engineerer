# k13 이메일 보안: 실기편 신규 집필(write)

상태: 진행 중
담당 파일: silgi/concepts/k13-email-sec.html, silgi/problems/k13-email-sec-problems.html

## 근거 자료
- RFC 9989(DMARC, 2026-05, Standards Track) 원문: 태그 v·p·sp·np·adkim·aspf·fo·rua·ruf·t·psd, 삭제 태그 pct·rf·ri(부록 C.5.2) 확인. DMARC는 SPF의 MAIL FROM 신원만 쓴다(3.2.4). p 없는 레코드는 rua가 유효하면 p=none 취급(4.10.1). DNS 트리 탐색 최대 8회 질의(4.10).
- RFC 7208(SPF) 4.6.4 조회 제한 10회, void lookup 2회 권장 확인. RFC 6376 c= 기본값 simple/simple, "c=relaxed"=relaxed/simple, 빈 본문 simple 해시 확인. RFC 8301 RSA 최소 1024·권장 2048, rsa-sha1 서명 금지 확인.
- KISA 2026 상세가이드 Unix U-45~U-48(메일 서비스 버전 점검, 일반 사용자의 메일 서비스 실행 방지, 스팸 메일 릴레이 제한, expn·vrfy 명령어 제한), U-62(로그온 경고 메시지에 SMTP 포함): k04 작가가 scratchpad에 내려받은 원문 텍스트를 읽기만 했다.

## 완료 지점
- 자료 확인 끝. 개념편 집필 시작.

## 남은 일
- 개념(실습)편 → 문제편 → 검사
