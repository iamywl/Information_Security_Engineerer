#!/usr/bin/env python3
"""실기편 색인(index.html)을 장 파일 목록에서 다시 만든다: python3 build_index.py"""
import glob, os, re
here = os.path.dirname(os.path.abspath(__file__))

def read(p):
    return open(p, encoding='utf8').read()

def strip(s):
    return re.sub(r'<[^>]+>', '', s).strip()

def title(t, p):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    return strip(m.group(1)).replace(' — 문제편', '') if m else os.path.basename(p)

def part(t):
    # 페이지 머리 "실기편 · PART n 파트명 · Knn" 또는 "실기편 · 부록 … · K99"
    m = re.search(r'<p class="book-head">(.*?)</p>', t, re.S)
    bits = [b.strip() for b in strip(m.group(1)).split(' · ')] if m else []
    return bits[1] if len(bits) >= 3 else '기타'

chs = {}
for p in sorted(glob.glob(os.path.join(here, 'concepts', 'k[0-9][0-9]-*.html'))):
    n = os.path.basename(p)[1:3]; t = read(p)
    chs.setdefault(n, {}).update(concept=os.path.relpath(p, here), title=title(t, p), part=part(t))
for p in sorted(glob.glob(os.path.join(here, 'problems', 'k[0-9][0-9]-*-problems.html'))):
    n = os.path.basename(p)[1:3]
    chs.setdefault(n, {})['problems'] = os.path.relpath(p, here)
    chs[n].setdefault('title', title(read(p), p)); chs[n].setdefault('part', part(read(p)))

def cell(c, k, label):
    return f'<a href="{c[k]}">{label}</a>' if k in c else '—'

order, groups = [], {}
for n in sorted(chs):
    g = chs[n]['part']
    if g not in groups:
        order.append(g); groups[g] = []
    groups[g].append(n)
# 부록은 맨 뒤로
order = sorted(order, key=lambda g: g.startswith('부록'))  # 안정 정렬이라 나머지 순서는 유지

blocks = []
for g in order:
    rows = []
    for n in groups[g]:
        c = chs[n]
        rows.append(f'<tr><td class="c">K{n}</td><td>{c["title"]}</td>'
                    f'<td class="c">{cell(c, "concept", "개념(실습)")}</td>'
                    f'<td class="c">{cell(c, "problems", "문제")}</td></tr>')
    blocks.append(f'<h2>{g}</h2>\n<div class="tbl-wrap">\n<table>\n'
                  '<tr><th class="c">장</th><th>제목</th><th class="c">개념(실습)편</th><th class="c">문제편</th></tr>\n'
                  + '\n'.join(rows) + '\n</table>\n</div>')

html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>실기편 — 도해로 이해하는 정보보안기사</title>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<p class="book-head">실기편 · 색인</p>
<h1>도해로 이해하는 정보보안기사 — 실기편</h1>
<p class="lead">명령 출력·설정 파일·로그·패킷을 읽고 단답·서술·실무형 답안으로 옮기는 연습을 장마다 개념(실습)편과 문제편으로 나눠 담았습니다. PART 1~3은 시스템·네트워크·애플리케이션의 명령과 설정, 취약점(Vulnerability) 점검, 라우터(Router)와 웹 서버 보안을, PART 4는 침해사고(Security Incident) 분석과 대응을, PART 5·6은 관리와 법규 서술형을 다룹니다. 원리는 필기편의 해당 장으로 링크해 두었습니다.</p>
<p><a href="../index.html">책 첫 페이지</a> · <a href="../pilgi/index.html">필기편 색인</a></p>
{chr(10).join(blocks)}
</body>
</html>
'''
open(os.path.join(here, 'index.html'), 'w', encoding='utf8').write(html)
print(len(chs), 'chapters,', len(order), 'groups')
