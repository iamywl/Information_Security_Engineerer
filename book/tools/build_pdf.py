#!/usr/bin/env python3
"""원고 HTML을 인쇄용 PDF 권으로 묶는다.

사용:  python3 tools/build_pdf.py [권 이름 ...]   (book/ 폴더에서 실행)
필요:  pip install weasyprint pypdf
결과:  book/pdf/*.pdf  (git에 넣지 않는다)

권:
  pilgi-summary   필기 1권 요약본
  pilgi-concept   필기 2권 개념편
  pilgi-problems  필기 문제집 (정답·해설 뺌)
  pilgi-answers   필기 답지 (정답·해설·빠른 정답표)
  silgi-concept   실기 실습편 (부록 포함)
  silgi-problems  실기 문제집
  silgi-answers   실기 답지

장마다 따로 렌더해(병렬) 이어 붙이고, 표지·목차 쪽과 PDF 책갈피를 단다.
쪽 번호는 권 전체 기준으로 매긴다(장 렌더 때 시작 쪽을 넘긴다).
"""
import glob, os, re, sys, tempfile
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # book/
OUT = os.path.join(HERE, 'pdf')
CSS = os.path.join(HERE, 'assets', 'style.css')

def resolved_css():
    # WeasyPrint는 SVG 안에서 var(--x)를 풀지 못해 도형이 검게 칠해진다.
    # :root 변수값을 직접 넣은 사본을 쓴다.
    src = open(CSS, encoding='utf8').read()
    vals = {}
    for m in re.finditer(r':root\s*\{(.*?)\}', src, re.S):
        for k, v in re.findall(r'(--[\w-]+)\s*:\s*([^;]+);', m.group(1)):
            vals[k] = v.strip()
    for _ in range(3):
        src = re.sub(r'var\((--[\w-]+)\s*(?:,\s*([^)]+))?\)',
                     lambda m: vals.get(m.group(1), (m.group(2) or '').strip()), src)
    return src

VOLUMES = {
    'pilgi-summary':  ('정보보안기사 필기 1권 — 요약본', 'pilgi/vol1-summary/s*.html', 'plain'),
    'pilgi-concept':  ('정보보안기사 필기 2권 — 개념편', 'pilgi/vol2-concepts/s*-concept.html', 'plain'),
    'pilgi-problems': ('정보보안기사 필기 — 문제집', 'pilgi/vol2-concepts/s*-problems.html', 'problems'),
    'pilgi-answers':  ('정보보안기사 필기 — 답지', 'pilgi/vol2-concepts/s*-problems.html', 'answers'),
    'silgi-concept':  ('정보보안기사 실기 — 실습편', 'silgi/concepts/k*.html', 'plain'),
    'silgi-problems': ('정보보안기사 실기 — 문제집', 'silgi/problems/k*-problems.html', 'problems'),
    'silgi-answers':  ('정보보안기사 실기 — 답지', 'silgi/problems/k*-problems.html', 'answers'),
}

PRINT_CSS = """
@page { size: A4; margin: 16mm 14mm 18mm 14mm;
  @bottom-center { content: "%(foot)s · " counter(page); font-size: 8.5pt; color: #5a6675; } }
html { font-size: 10pt; }
body { max-width: none; margin: 0; padding: 0; }
h1 { break-before: avoid; }
h2 { break-after: avoid; }
.q { break-inside: auto; }
.q-head, .q-body { break-after: avoid; }
figure.fig, table, pre { break-inside: avoid; }
details > summary { display: none; }
a { color: inherit; text-decoration: none; }
.toc { display: none; }
"""

def read(p):
    return open(p, encoding='utf8').read()

def body_of(html):
    m = re.search(r'<body[^>]*>(.*)</body>', html, re.S)
    return m.group(1) if m else html

def body_class(html):
    m = re.search(r'<body([^>]*)>', html)
    return m.group(1) if m else ''

def title_of(html):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)
    t = re.sub(r'<[^>]+>', '', m.group(1)) if m else ''
    return re.sub(r'\s*—\s*문제편\s*$', '', t).strip()

def drop_quick_table(body):
    # "정답표" 제목이 붙은 h2부터 다음 h2(또는 끝)까지 뺀다
    return re.sub(r'<h2[^>]*>[^<]*정답표.*?(?=<h2|$)', '', body, flags=re.S)

def quick_table(body):
    m = re.search(r'(<h2[^>]*>[^<]*정답표.*?)(?=<h2|$)', body, flags=re.S)
    return m.group(1) if m else ''

def make_problems(body):
    body = re.sub(r'<details class="ans".*?</details>', '', body, flags=re.S)
    return drop_quick_table(body)

def make_answers(body, title):
    head = re.search(r'<p class="book-head">.*?</p>', body, re.S)
    out = [head.group(0) if head else '', f'<h1>{title} — 답지</h1>']
    for sec in re.findall(r'<section class="q[^"]*" id="q\d+">.*?</section>', body, flags=re.S):
        no = re.search(r'<span class="q-no">(.*?)</span>', sec)
        det = re.search(r'<details class="ans"[^>]*>(.*?)</details>', sec, re.S)
        if not det:
            continue
        inner = re.sub(r'<summary>.*?</summary>', '', det.group(1), flags=re.S)
        out.append(f'<section class="q"><div class="q-head"><span class="q-no">{no.group(1) if no else ""}</span></div>{inner}</section>')
    qt = quick_table(body)
    if qt:
        out.append(qt)
    return '\n'.join(out)

def chapter_html(path, mode):
    html = read(path)
    body = body_of(html)
    title = title_of(html)
    if mode == 'problems':
        body = make_problems(body)
        body = re.sub(r'(<h1[^>]*>.*?)\s*—\s*문제편', r'\1 — 문제', body, count=1, flags=re.S)
    elif mode == 'answers':
        body = make_answers(body, title)
    return title, body_class(html), body

RCSS = resolved_css()

def svg_rules(css):
    # 'svg text {..}', 'svg .cls {..}' 규칙만 뽑는다(원본 순서 유지).
    tag, cls = {}, []
    for sel, decl in re.findall(r'(?m)^\s*svg\s+([.\w-]+)\s*\{([^}]*)\}', css):
        decl = decl.strip().rstrip(';')
        if sel.startswith('.'):
            cls.append((sel[1:], decl))
        else:
            tag[sel] = tag.get(sel, '') + ';' + decl if sel in tag else decl
    return tag, cls

SVG_TAG, SVG_CLS = svg_rules(RCSS)

def inline_svg_styles(body):
    # WeasyPrint 70은 페이지 CSS의 클래스 규칙을 인라인 SVG에 적용하지 않는다.
    # 각 요소의 style 속성에 직접 넣는다(요소 규칙 → 클래스 규칙(CSS 순서) → 기존 style).
    def fix_tag(m):
        t = m.group(0)
        name = m.group(1)
        cm = re.search(r'\sclass="([^"]*)"', t)
        classes = cm.group(1).split() if cm else []
        parts = []
        if name in SVG_TAG:
            parts.append(SVG_TAG[name])
        parts += [d for c, d in SVG_CLS if c in classes]
        if not parts:
            return t
        sm = re.search(r'\sstyle="([^"]*)"', t)
        if sm:
            parts.append(sm.group(1))
            t = t[:sm.start()] + t[sm.end():]
        style = ';'.join(parts).replace('"', "'")
        end = '/>' if t.endswith('/>') else '>'
        return t[:-len(end)].rstrip() + f' style="{style}"' + end
    def fix_svg(m):
        return re.sub(r'<(?!/)([a-zA-Z]+)\b[^>]*>', fix_tag, m.group(0))
    return re.sub(r'<svg\b.*?</svg>', fix_svg, body, flags=re.S)

def render(args):
    path, mode, foot, start_page, tmpdir, idx = args
    import weasyprint
    title, bcls, body = chapter_html(path, mode)
    body = inline_svg_styles(body)
    css = PRINT_CSS % {'foot': foot.replace('"', "'")}
    css += "@page :first { counter-reset: page %d; }\n" % start_page
    doc = f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{RCSS}</style><style>{css}</style></head><body{bcls}>{body}</body></html>'
    out = os.path.join(tmpdir, f'{idx:03d}.pdf')
    d = weasyprint.HTML(string=doc, base_url=os.path.dirname(path)).render()
    d.write_pdf(out)
    return idx, title, out, len(d.pages)

def front_matter(vol_title, chapters, tmpdir):
    import weasyprint
    rows = ''.join(f'<tr><td>{t}</td><td class="c">{p}</td></tr>' for t, p in chapters)
    doc = f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{RCSS}</style>
<style>@page {{ size: A4; margin: 20mm; }} body {{ max-width:none; }}
.cover {{ height: 240mm; display:flex; flex-direction:column; justify-content:center; text-align:center; }}
.cover h1 {{ font-size: 26pt; border:none; }} .cover p {{ color:#5a6675; }}
h2 {{ break-before: page; }} td.c {{ text-align:right; width: 20mm; }}</style></head><body>
<div class="cover"><p>도해로 이해하는 정보보안기사</p><h1>{vol_title}</h1><p>2026</p></div>
<h2>차례</h2><table>{rows}</table></body></html>'''
    out = os.path.join(tmpdir, 'front.pdf')
    d = weasyprint.HTML(string=doc).render()
    d.write_pdf(out)
    return out, len(d.pages)

def build(name, jobs=4):
    from pypdf import PdfWriter, PdfReader
    vol_title, pattern, mode = VOLUMES[name]
    files = sorted(glob.glob(os.path.join(HERE, pattern)))
    foot = vol_title.split(' — ')[-1]
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        # 1차: 쪽 수만 알아내려고 렌더(시작 쪽 1)
        with ProcessPoolExecutor(jobs) as ex:
            first = list(ex.map(render, [(f, mode, foot, 1, tmp, i) for i, f in enumerate(files)]))
        first.sort()
        # 표지·차례 쪽 수를 알아낸 뒤 각 장의 시작 쪽을 정한다(표지·차례도 쪽 수에 넣는다)
        guess = [(t, 0) for _, t, _, _ in first]
        _, front_pages = front_matter(vol_title, guess, tmp)
        starts, p = [], front_pages + 1
        for _, _, _, n in first:
            starts.append(p); p += n
        # 2차: 실제 쪽 번호로 다시 렌더
        with ProcessPoolExecutor(jobs) as ex:
            second = list(ex.map(render, [(f, mode, foot, s, tmp, i) for (i, f), s in zip(enumerate(files), starts)]))
        second.sort()
        front, _ = front_matter(vol_title, [(t, s) for (_, t, _, _), s in zip(second, starts)], tmp)
        w = PdfWriter()
        w.append(PdfReader(front))
        for (_, title, path, n), s in zip(second, starts):
            page_index = len(w.pages)
            w.append(PdfReader(path))
            w.add_outline_item(title, page_index)
        w.add_metadata({'/Title': vol_title})
        out = os.path.join(OUT, f'{name}.pdf')
        with open(out, 'wb') as fh:
            w.write(fh)
        print(f'{out}: {len(w.pages)}쪽, {len(files)}장')

if __name__ == '__main__':
    names = sys.argv[1:] or list(VOLUMES)
    for n in names:
        build(n)
