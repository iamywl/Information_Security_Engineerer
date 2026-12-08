상태: 진행 중

# k06 protocol-analysis 신규 집필 보고서

담당 파일: book/silgi/concepts/k06-protocol-analysis.html, book/silgi/problems/k06-protocol-analysis-problems.html

## 작업 방식
- HTML은 scratchpad `k06-write/`의 생성 스크립트(build.py + lib.py + p1~p5.py, q1~q3.py)로 만든다. 덤프·체크섬은 build.py가 바이트를 조립해 계산·assert한다. 스크립트가 사라져도 HTML 파일 자체가 원본이므로 이어서 직접 고치면 된다.

## 완료 지점
- 개념편 1~4절(계층·오프셋, 이더넷·ARP, IPv4, ICMP) 작성, 그림 11개 렌더 확인.

## 남은 일
- 개념편 5~12절(TCP, UDP·DNS, tcpdump, Wireshark, ping·traceroute, netstat·ss, nslookup·dig, 정리)
- 문제편 전체, 검사
