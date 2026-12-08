#!/usr/bin/env python3
"""표지(index.html)를 장 파일 목록에서 다시 만든다: python3 build_index.py"""
import glob, os, re
here = os.path.dirname(os.path.abspath(__file__))
def title(p):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', open(p, encoding='utf8').read(), re.S)
    return re.sub(r'<[^>]+>', '', m.group(1)).replace(' — 문제편', '').strip() if m else os.path.basename(p)
secs = {}
for p in sorted(glob.glob(os.path.join(here, 'vol*', 's[0-9][0-9]-*.html'))):
    rel = os.path.relpath(p, here); n = os.path.basename(p)[1:3]
    kind = 'summary' if rel.startswith('vol1') else ('problems' if n and rel.endswith('-problems.html') else 'concept')
    secs.setdefault(n, {})[kind] = rel
    if kind != 'problems': secs[n].setdefault('title', title(p))
rows = []
for n in sorted(secs):
    s = secs[n]
    cell = lambda k, t: f'<a href="{s[k]}">{t}</a>' if k in s else '—'
    rows.append(f'<tr><td class="c">{n}</td><td>{s.get("title","")}</td><td class="c">{cell("summary","요약")}</td><td class="c">{cell("concept","개념")}</td><td class="c">{cell("problems","문제")}</td></tr>')
extra = ''.join(f'<li><a href="{os.path.relpath(p, here)}">{title(p)}</a></li>' for p in sorted(glob.glob(os.path.join(here, 'vol3-past', '*.html'))))
html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>도해로 이해하는 정보보안기사</title>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<p class="book-head">정보보안기사 필기편 · 3권 세트 (<a href="../index.html">책 첫 페이지로</a>)</p>
<h1>도해로 이해하는 정보보안기사</h1>
<p class="lead">모든 개념을 그림으로 먼저 설명하고, 그 기술이 왜 나타났는지부터 짚은 뒤, 기출 유형 문제로 확인합니다.</p>
<h2>섹션별 바로가기</h2>
<table>
<tr><th class="c">섹션</th><th>제목</th><th class="c">1권 요약본</th><th class="c">2권 개념편</th><th class="c">2권 문제편</th></tr>
{chr(10).join(rows)}
</table>
<h2>3권 기출문제집</h2>
<ul>{extra}</ul>
</body>
</html>
'''
open(os.path.join(here, 'index.html'), 'w', encoding='utf8').write(html)
print(len(rows), 'sections')
