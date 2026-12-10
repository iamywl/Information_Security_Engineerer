#!/usr/bin/env python3
"""원고 HTML을 인쇄용 PDF 권으로 묶는다.

사용:  python3 tools/build_pdf.py [권 이름 ...]   (book/ 폴더에서 실행)
필요:  pip install pypdf, Chrome/Chromium (환경변수 CHROME로 경로 지정 가능,
       없으면 PATH와 ~/.cache/ms-playwright에서 찾는다)
결과:  book/pdf/<권>-<YYYYMMDD-HHMM>.pdf  (git에 넣지 않는다. 기존 PDF는 지우거나 덮어쓰지 않는다)

권:
  pilgi   필기 — 요약본 · 개념편 · 문제편(정답 뺌) · 답지
  silgi   실기 — 실습편(부록 포함) · 문제편(정답 뺌) · 답지

장마다 따로 렌더해(병렬) 이어 붙이고, 표지·목차 쪽과 PDF 책갈피를 단다.
쪽 번호는 권 전체 기준으로 매긴다(장 렌더 때 시작 쪽을 넘긴다).
"""
import glob, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # book/
OUT = os.path.join(HERE, 'pdf')
CSS = os.path.join(HERE, 'assets', 'style.css')

BOOKS = {
    'pilgi-concept': ('정보보안기사 필기 개념서', [
        ('요약본', 'pilgi/vol1-summary/s*.html', 'plain'),
        ('개념편', 'pilgi/vol2-concepts/s*-concept.html', 'plain'),
    ]),
    'pilgi-problems': ('정보보안기사 필기 문제집', [
        ('문제편', 'pilgi/vol2-concepts/s*-problems.html', 'problems'),
        ('답지',   'pilgi/vol2-concepts/s*-problems.html', 'answers'),
    ]),
    'silgi-concept': ('정보보안기사 실기 개념서', [
        ('실습편', 'silgi/concepts/k*.html', 'plain'),
    ]),
    'silgi-problems': ('정보보안기사 실기 문제집', [
        ('문제편', 'silgi/problems/k*-problems.html', 'problems'),
        ('답지',   'silgi/problems/k*-problems.html', 'answers'),
    ]),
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

# 문제편·답지 인쇄 조판(문제집 모양). 원고 CSS를 덮어쓴다. .wb 안에서만 적용.
WB_CSS = """
@counter-style circ { system: fixed; symbols: "①" "②" "③" "④" "⑤"; suffix: " "; }
.wb .tag, .wb .tip, .wb .book-head, .wb .jump { display: none; }
.wb { font-size: 9.5pt; line-height: 1.55; }
.wb h1 { font-size: 16pt; margin: 0 0 3mm; padding-bottom: 2mm; border-bottom: 2px solid #1c2430; column-span: all; }
.wb .lead { font-size: 8.5pt; color: #5a6675; margin: 0 0 4mm; column-span: all; }
.wb h2 { font-size: 10.5pt; background: #1c2430; color: #fff; padding: 1mm 3mm; margin: 4mm 0 3mm; border: none; column-span: all; }
.wb .q { border: none; border-radius: 0; padding: 0; margin: 0 0 5mm; background: none; }
.wb .q-head { display: block; float: left; margin: 0 .35em 0 0; }
.wb .q-no { font-size: 10pt; font-weight: 800; margin: 0; }
.wb .q-no::after { content: "."; }
.wb .q-body { font-weight: 500; margin: 0 0 1.5mm; }
.wb ol.choices { margin: 1mm 0 0; }
.wb ol.choices li { padding: .3mm 0 .3mm 1.5em; }
.wb ol.choices li::before { content: counter(ch, circ); border: none; width: auto; height: auto; top: .3mm; font-size: inherit; line-height: inherit; color: inherit; }
.wb .q-box { border-radius: 0; background: none; border: 1px solid #9aa5b1; padding: 1.5mm 2.5mm; font-size: 9pt; }
.wb pre { background: #f5f7fa; color: #1c2430; border: 1px solid #d5dbe3; border-radius: 0; padding: 2mm 3mm; font-size: 8pt; }
.wb figure.fig { border: none; padding: 0; margin: 2mm 0; }
.wb figure.fig figcaption { font-size: 8pt; }
.wb .write-lines { height: 7mm; border-bottom: 1px solid #b8c0ca; }
.wb table { font-size: 8.5pt; }
.wb-pilgi-problems, .wb-pilgi-answers { column-count: 2; column-gap: 7mm; column-rule: .5pt solid #d5dbe3; }
.wb-answers .q { margin-bottom: 3mm; padding-bottom: 2mm; border-bottom: .5pt dotted #b8c0ca; }
.wb-answers .q-head { float: none; display: inline; }
.wb-answers .q > p:first-of-type, .wb-answers .q-head + p { display: inline; }
.wb-answers ul { margin: 1mm 0; padding-left: 4mm; }
.wb-answers .ans-key { font-weight: 800; }
"""

def workbook(body, mode, path):
    kind = 'pilgi' if '/pilgi/' in path else 'silgi'
    body = re.sub(r'(<span class="q-no">)0*(\d+)', r'\1\2', body)       # 01 → 1
    body = re.sub(r'\s*문제를 먼저 풀고 나서[^<]*', '', body)             # 화면용 안내 문장
    return f'<div class="wb wb-{mode} wb-{kind}-{mode}">{body}</div>'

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

def find_chrome():
    c = os.environ.get('CHROME')
    if c:
        return c
    for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
        p = shutil.which(n)
        if p:
            return p
    for pat in ('~/.cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell',
                '~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome'):
        hits = sorted(glob.glob(os.path.expanduser(pat)))
        if hits:
            return hits[-1]
    sys.exit('Chrome/Chromium을 찾지 못했다. CHROME 환경변수로 경로를 지정하라.')

CHROME = find_chrome()

def print_pdf(doc, html_path, pdf_path):
    from pypdf import PdfReader
    with open(html_path, 'w', encoding='utf8') as fh:
        fh.write(doc)
    subprocess.run([CHROME, '--headless', '--no-sandbox', '--disable-gpu',
                    '--no-pdf-header-footer', '--allow-file-access-from-files',
                    f'--print-to-pdf={pdf_path}', 'file://' + html_path],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    return len(PdfReader(pdf_path).pages)

def open_details(body):
    # 인쇄 때 접힌 <details>는 내용이 찍히지 않으므로 모두 펼친다
    return re.sub(r'<details(?![^>]*\bopen\b)', '<details open', body)

def render(args):
    path, mode, foot, start_page, tmpdir, idx = args
    title, bcls, body = chapter_html(path, mode)
    body = open_details(body)
    css = PRINT_CSS % {'foot': foot.replace('"', "'")}
    if mode in ('problems', 'answers'):
        body = workbook(body, mode, path)
        css += WB_CSS
    css += "html { counter-reset: page %d; }\n" % (start_page - 1)
    base = 'file://' + os.path.dirname(path) + '/'
    doc = f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><base href="{base}"><link rel="stylesheet" href="file://{CSS}"><style>{css}</style></head><body{bcls}>{body}</body></html>'
    out = os.path.join(tmpdir, f'{idx:03d}.pdf')
    n = print_pdf(doc, os.path.join(tmpdir, f'{idx:03d}.html'), out)
    return idx, title, out, n

def front_matter(book_title, parts, tmpdir):
    # parts: [(편 이름, [(장 제목, 시작 쪽), ...]), ...]
    rows = ''
    for pname, chs in parts:
        first = chs[0][1] if chs else ''
        rows += f'<tr class="part"><td>{pname}</td><td class="c">{first}</td></tr>'
        rows += ''.join(f'<tr><td class="ch">{t}</td><td class="c">{p}</td></tr>' for t, p in chs)
    doc = f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><link rel="stylesheet" href="file://{CSS}">
<style>@page {{ size: A4; margin: 20mm; }} body {{ max-width:none; }}
.cover {{ height: 240mm; display:flex; flex-direction:column; justify-content:center; text-align:center; }}
.cover h1 {{ font-size: 26pt; border:none; }} .cover p {{ color:#5a6675; }}
h2 {{ break-before: page; }} td.c {{ text-align:right; width: 20mm; }}
tr.part td {{ font-weight:700; padding-top: 3mm; border-bottom: 1px solid #1c2430; }} td.ch {{ padding-left: 6mm; }}
table {{ width:100%; font-size: 9.5pt; }} td {{ padding: 1px 4px; }}</style></head><body>
<div class="cover"><p>도해로 이해하는 정보보안기사</p><h1>{book_title}</h1><p>{' · '.join(p for p, _ in parts)}</p><p>2026</p></div>
<h2>차례</h2><table>{rows}</table></body></html>'''
    out = os.path.join(tmpdir, 'front.pdf')
    return out, print_pdf(doc, os.path.join(tmpdir, 'front.html'), out)

def build(name, jobs=6):
    from pypdf import PdfWriter, PdfReader
    book_title, parts = BOOKS[name]
    jobs_list = []   # (편 번호, 파일, 모드, 꼬리말)
    for pi, (pname, pattern, mode) in enumerate(parts):
        for f in sorted(glob.glob(os.path.join(HERE, pattern))):
            jobs_list.append((pi, f, mode, f'{book_title} {pname}'))
    os.makedirs(OUT, exist_ok=True)
    def group(rows):
        g = [(pname, []) for pname, _, _ in parts]
        for (pi, *_), r in zip(jobs_list, rows):
            g[pi][1].append(r)
        return g
    with tempfile.TemporaryDirectory() as tmp:
        args = lambda starts: [(f, mode, foot, s, tmp, i)
                               for i, ((pi, f, mode, foot), s) in enumerate(zip(jobs_list, starts))]
        with ProcessPoolExecutor(jobs) as ex:          # 1차: 쪽 수만 알아낸다
            first = sorted(ex.map(render, args([1] * len(jobs_list))))
        _, front_pages = front_matter(book_title, group([(t, 0) for _, t, _, _ in first]), tmp)
        starts, p = [], front_pages + 1
        for _, _, _, n in first:
            starts.append(p); p += n
        with ProcessPoolExecutor(jobs) as ex:          # 2차: 실제 쪽 번호로
            second = sorted(ex.map(render, args(starts)))
        front, _ = front_matter(book_title, group([(t, s) for (_, t, _, _), s in zip(second, starts)]), tmp)
        w = PdfWriter()
        w.append(PdfReader(front))
        part_items = {}
        for (pi, *_), (_, title, path, n) in zip(jobs_list, second):
            page_index = len(w.pages)
            w.append(PdfReader(path))
            if pi not in part_items:
                part_items[pi] = w.add_outline_item(title=parts[pi][0], page_number=page_index)
            w.add_outline_item(title=title, page_number=page_index, parent=part_items[pi])
        w.add_metadata({'/Title': book_title})
        # PDF는 지우거나 덮어쓰지 않는다: 빌드마다 시각을 붙인 새 파일로 남긴다
        stamp = time.strftime('%Y%m%d-%H%M')
        out = os.path.join(OUT, f'{name}-{stamp}.pdf')
        k = 2
        while os.path.exists(out):
            out = os.path.join(OUT, f'{name}-{stamp}-{k}.pdf'); k += 1
        with open(out, 'wb') as fh:
            w.write(fh)
        print(f'{out}: {len(w.pages)}쪽, {len(jobs_list)}개 장')

if __name__ == '__main__':
    names = sys.argv[1:] or list(BOOKS)
    for n in names:
        build(n)
