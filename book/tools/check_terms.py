#!/usr/bin/env python3
"""GLOSSARY.tsv 용어의 첫 등장 원어 병기와 옛 표기를 검사한다. 원고는 고치지 않는다.

사용: python3 -I book/tools/check_terms.py [--summary] [--all] [파일...]
  인자가 없으면 book/pilgi/vol1-summary/*.html, book/pilgi/vol2-concepts/*.html, book/silgi/**/*.html 전부.
  --summary  파일별 표만 출력.
  --all      한 글자·두 글자 표제어/이칭도 검사(일반어 오탐이 늘어난다).
  --max N    상세 줄 번호를 용어마다 N개까지(기본 6). --parens에서는 파일마다 N건(기본 6, 0이면 전부).
  --parens   괄호 잇댐 )( ]( )[ 와 소괄호 겹침을 파일별로 센다(수식은 별도 열). 원어 병기 검사는 하지 않는다.
  --splits   병기 괄호 바로 뒤에 한글이 붙어 낱말이 이어지는 곳(`공유 비밀(Shared Secret)키`)을 파일별로 센다. 조사로 시작하는 경우 제외.
판정 규칙은 book/reports/tool-check-terms.md 참조.
"""
import bisect
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "GLOSSARY.tsv"

SKIP_TAGS = {"svg", "title", "pre", "code", "h1", "h2", "h3", "h4", "h5", "h6",
             "nav", "script", "style", "head"}
SKIP_CLASSES = {"q-body", "choices", "q-box", "write-lines", "q-head", "book-head"}
VOID = {"br", "hr", "img", "meta", "link", "input", "col", "wbr", "source", "area", "base"}
BLOCK = {"p", "li", "div", "td", "tr", "ul", "ol", "section", "h1", "h2", "h3", "h4",
         "h5", "h6", "details", "summary", "figure", "figcaption", "table", "dd", "dt",
         "dl", "article", "aside", "header", "footer", "main", "body", "blockquote", "br"}
OPEN, CLOSE = "([（［", ")]）］"
WINDOW = 80


PAREN_SKIP_TAGS = {"svg", "title", "pre", "code", "script", "style", "head"}


class Extract(HTMLParser):
    """본문 텍스트(제외 영역 뺀 것)와 줄 번호 대응을 만든다."""
    skip_tags = SKIP_TAGS
    skip_classes = SKIP_CLASSES

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []          # 스트림 조각
        self.length = 0
        self.starts = []         # 데이터 조각의 시작 오프셋
        self.lines = []          # 그 조각의 시작 줄
        self.texts = []
        self.stack = []          # (tag, skip)
        self.skip = 0
        self.th_open = []
        self.th_ranges = []

    def _sep(self):
        if self.parts and self.parts[-1] != " ":
            self.parts.append(" ")
            self.length += 1

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag in BLOCK:
                self._sep()
            return
        cls = ""
        for k, v in attrs:
            if k == "class" and v:
                cls = v
        toks = cls.split()
        skip = (tag in self.skip_tags or any("toc" in t for t in toks)
                or any(t in self.skip_classes for t in toks)) \
            if self.skip_classes else (tag in self.skip_tags)
        self.stack.append((tag, skip))
        if tag == "th":
            self.th_open.append(self.length)
        if skip:
            self.skip += 1
        if tag in BLOCK or skip:
            self._sep()

    def handle_startendtag(self, tag, attrs):
        if tag in BLOCK:
            self._sep()

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                while len(self.stack) > i:
                    t, s = self.stack.pop()
                    if t == "th" and self.th_open:
                        self.th_ranges.append((self.th_open.pop(), self.length))
                    if s:
                        self.skip -= 1
                        self._sep()
                break
        if tag in BLOCK:
            self._sep()

    def handle_data(self, data):
        if self.skip or not data:
            return
        line = self.getpos()[0]
        self.starts.append(self.length)
        self.lines.append(line)
        self.texts.append(data)
        self.parts.append(data)
        self.length += len(data)

    def result(self):
        return "".join(self.parts)

    def line_of(self, pos):
        i = bisect.bisect_right(self.starts, pos) - 1
        if i < 0:
            return 0
        off = pos - self.starts[i]
        return self.lines[i] + self.texts[i][:off].count("\n")


def norm(s):
    return re.sub(r"[^0-9a-z가-힣]", "", s.lower())


def has_hangul(s):
    return re.search(r"[가-힣]", s) is not None


def is_latin_surface(s):
    return re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._+/#&\-]*", s) is not None


def strip_qual(s):
    m = re.match(r"^(.+?)\s*\([^()]*\)$", s)
    return m.group(1).strip() if m else s


def load_glossary():
    rows = []
    with open(GLOSSARY, encoding="utf-8") as f:
        next(f)
        for n, line in enumerate(f, 2):
            c = line.rstrip("\n").split("\t")
            c += [""] * (6 - len(c))
            rows.append({"n": n, "term": c[0].strip(), "orig": c[1].strip(),
                         "abbr": c[2].strip(), "alias": c[3].strip(), "ch": c[5].strip()})
    abbr_count = defaultdict(int)
    for r in rows:
        if r["abbr"]:
            abbr_count[r["abbr"].lower()] += 1
    surf_rows = defaultdict(list)
    for r in rows:
        r["surf"] = strip_qual(r["term"])
        r["qual"] = r["surf"] != r["term"]
        surf_rows[r["surf"].lower()].append(r)
    for r in rows:
        dup_abbr = r["abbr"] and abbr_count[r["abbr"].lower()] > 1
        same_surf = len(surf_rows[r["surf"].lower()]) > 1
        r["hold"] = bool(r["qual"] or dup_abbr or same_surf)
    return rows, surf_rows


def alias_list(r):
    out = []
    # 약어 표제어(영문 표면형)의 한글 칸 이칭은 약어의 풀이름이라 옛 표기가 아니다.
    full_name_ok = is_latin_surface(r["surf"]) and len(r["surf"]) <= 8
    for a in re.split(r"\s*[,;]\s*", r["alias"]):
        a = a.strip()
        if not a:
            continue
        a = strip_qual(a)
        if a and a != r["surf"]:
            if full_name_ok and has_hangul(a) and not has_hangul(r["surf"]):
                continue
            out.append(a)
    return out


def find_all(text, low, surf):
    """표면형 surf의 모든 위치(start,end)."""
    res = []
    latin = is_latin_surface(surf)
    cs = latin and surf.upper() == surf and len(surf) <= 6
    hay, needle = (text, surf) if cs else (low, surf.lower())
    i = hay.find(needle)
    L = len(needle)
    while i >= 0:
        j = i + L
        ok = True
        if i > 0:
            p = text[i - 1]
            if re.match(r"[0-9A-Za-z가-힣]", p) and (latin or has_hangul(needle[0])):
                ok = False
        if ok and latin and j < len(text) and re.match(r"[0-9A-Za-z]", text[j]):
            ok = False
        if ok and latin and j < len(text) and text[j] == "-" and j + 1 < len(text) \
                and re.match(r"[0-9A-Za-z]", text[j + 1]) and not re.search(r"[-]", surf):
            ok = True
        if ok:
            res.append((i, j))
        i = hay.find(needle, i + 1)
    return res


def depth_at(text, pos):
    d = 0
    for ch in text[:pos]:
        if ch in OPEN:
            d += 1
        elif ch in CLOSE and d > 0:
            d -= 1
    return d


def annotated(text, start, end, row, surf):
    win = text[end:end + WINDOW]
    pre = text[max(0, start - WINDOW):start]
    orig = row["orig"]
    cands = []
    if orig and orig != "?" and not has_hangul(orig):
        cands.append(norm(orig))
    abbr = row["abbr"]
    for a in re.split(r"\s*[,/]\s*", abbr) if abbr else []:
        if a and a.lower() != surf.lower():
            cands.append(norm(a))
    cands = [c for c in cands if c and c != norm(surf)]
    if not cands:
        return None   # 검사할 원어 없음
    nw, npre = norm(win), norm(pre)
    if any(c in nw for c in cands):
        return True if any(o in win for o in OPEN) else "eq"
    if any(o in pre for o in OPEN + CLOSE) and any(c in npre for c in cands):
        return True
    return False


def check_file(path, rows, show_all):
    p = Extract()
    html = Path(path).read_text(encoding="utf-8")
    p.feed(html)
    p.close()
    text = p.result()
    low = text.lower()

    # 표면형 -> 역할 목록
    surfaces = defaultdict(list)   # surf -> [(kind,row)]
    for r in rows:
        if not r["term"]:
            continue
        surfaces[r["surf"]].append(("term", r))
    term_surfs = {s.lower() for s in surfaces}
    for r in rows:
        for a in alias_list(r):
            if a.lower() in term_surfs:
                continue
            surfaces[a].append(("alias", r))

    occ = []   # (start,end,surf)
    for s in surfaces:
        if len(s) <= 2 and not show_all:
            continue
        if len(s) < 1:
            continue
        for a, b in find_all(text, low, s):
            occ.append((a, b, s))
    # 더 긴 표면형 안에 완전히 들어가는 발생은 버린다
    occ.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    keep = []
    maxend = -1
    best = None
    for a, b, s in occ:
        if best and a >= best[0] and b <= best[1] and (b - a) < (best[1] - best[0]):
            continue
        if best is None or b > best[1]:
            best = (a, b)
        keep.append((a, b, s))
    # 위 선형 필터가 놓치는 경우(앞선 더 긴 구간) 보완: 길이 큰 순으로 재검사
    spans = sorted(keep, key=lambda x: -(x[1] - x[0]))
    final = []
    taken = []
    covered = set()
    for a, b, s in spans:
        if any(x <= a and b <= y and (y - x) > (b - a) for x, y in taken):
            covered.add((a, b, s))
            continue
        taken.append((a, b))
        final.append((a, b, s))
    final.sort()
    first_any = {}   # 표면형 -> 전체 첫 발생(덮인 것 포함)
    for a, b, s in sorted(keep):
        first_any.setdefault(s, (a, b, s))
    covered_first = {s for s, v in first_any.items() if v in covered}

    missing, hold, old, eq = [], [], [], []
    first = {}
    olds = defaultdict(list)
    def in_th(a):
        return any(x <= a < y for x, y in p.th_ranges)

    decided = set()
    for a, b, s in final:
        th = in_th(a)
        for kind, r in surfaces[s]:
            if kind == "term":
                key = ("t", r["n"])
                if key in first or key in decided:
                    continue
                if th:
                    if annotated(text, a, b, r, s):
                        decided.add(key)   # 표 머리글에서 이미 병기됨
                    continue
                first[key] = (a, b, s, r)
            else:
                if not th and depth_at(text, a) == 0:
                    olds[(s, r["n"])].append(a)

    group_seen = defaultdict(list)
    for (k, n), (a, b, s, r) in first.items():
        if s in covered_first:
            continue
        res = annotated(text, a, b, r, s)
        if res is None:
            continue
        group_seen[s.lower()].append((a, b, s, r, res))
    for sl, items in group_seen.items():
        for a, b, s, r, res in items:
            if r["hold"]:
                ok_any = any(x[4] for x in items)
                if not (res or ok_any):
                    hold.append((s, r, p.line_of(a)))
            elif res == "eq":
                eq.append((s, r, p.line_of(a)))
            elif not res:
                missing.append((s, r, p.line_of(a)))

    # 옛 표기: 이칭 -> 표제어별로 묶는다
    for (s, n), poss in olds.items():
        r = next(x for x in rows if x["n"] == n)
        old.append((s, r, [p.line_of(x) for x in poss]))
    missing.sort(key=lambda x: x[2])
    hold.sort(key=lambda x: x[2])
    old.sort(key=lambda x: -len(x[2]))
    eq.sort(key=lambda x: x[2])
    return missing, old, hold, eq


class ParenExtract(Extract):
    """괄호 검사용: svg·pre·code·script·style·title·head만 뺀 본문(제목·문제 본문 포함)."""
    skip_tags = PAREN_SKIP_TAGS
    skip_classes = set()


FORMULA = re.compile(r"^[0-9A-Za-z_+\-−×÷*/^=<>≤≥≠≈.,:;|&%·\s\u2080-\u209f\u00b2\u00b3\u2070-\u2079"
                     r"\u03b1-\u03c9\u0391-\u03a9∈∉∑∏⊕⊗∧∨¬∘′'‖∥\[\]{}()]*$")


def paren_check(path):
    """(잇댐 목록, 겹침 목록). 각 항목 (줄, 문맥, 수식 여부)."""
    p = ParenExtract()
    p.feed(Path(path).read_text(encoding="utf-8"))
    p.close()
    text = p.result()
    joins, nests = [], []

    def ctx(a, b):
        return re.sub(r"\s+", " ", text[max(0, a - 25):b + 25]).strip()

    def is_formula(seg):
        # 괄호 안이 영숫자·기호뿐이고 한글이 없으면 수식으로 본다
        if re.fullmatch(r"\s*[가-하]\s*", seg):   # ( 가 )(으)로 같은 빈칸 표시
            return True
        return not has_hangul(seg) and FORMULA.match(seg) is not None

    for m in re.finditer(r"[)\]）］][(\[（［]", text):
        a, b = m.start(), m.end()
        # 앞 괄호 묶음과 뒤 괄호 묶음의 내용을 구해 둘 다 수식이면 수식 열
        i = a
        d = 0
        while i >= 0:
            if text[i] in CLOSE:
                d += 1
            elif text[i] in OPEN:
                d -= 1
                if d == 0:
                    break
            i -= 1
        left = text[i + 1:a] if i >= 0 else ""
        j, d = b - 1, 0
        while j < len(text):
            if text[j] in OPEN:
                d += 1
            elif text[j] in CLOSE:
                d -= 1
                if d == 0:
                    break
            j += 1
        right = text[b:j]
        joins.append((p.line_of(a), ctx(a, b), is_formula(left) and is_formula(right)))
    # 겹침: 소괄호 안의 소괄호
    stack = []
    for k, ch in enumerate(text):
        if ch in "(（":
            stack.append(k)
        elif ch in ")）" and stack:
            st = stack.pop()
            if stack:   # 이 괄호는 다른 소괄호 안에 있었다
                outer = stack[-1]
                # 바깥 괄호의 끝을 찾아 내용 판정
                dd, e = 0, outer
                while e < len(text):
                    if text[e] in "(（":
                        dd += 1
                    elif text[e] in ")）":
                        dd -= 1
                        if dd == 0:
                            break
                    e += 1
                inner_outer = text[outer + 1:e]
                nests.append((p.line_of(st), ctx(outer, min(e + 1, len(text))), is_formula(inner_outer)))
    seen = set()
    uniq = []
    for ln, c, f in nests:
        if (ln, c) in seen:
            continue
        seen.add((ln, c))
        uniq.append((ln, c, f))
    return joins, uniq


def parens_main(files, maxn):
    print(f"{'파일':<52}{'잇댐':>5}{'겹침':>5}{'수식·빈칸(잇댐)':>10}{'수식(겹침)':>10}")
    tj = tn = tfj = tfn = 0
    detail = []
    for f in files:
        j, n = paren_check(f)
        rj = [x for x in j if not x[2]]
        fj = [x for x in j if x[2]]
        rn = [x for x in n if not x[2]]
        fn = [x for x in n if x[2]]
        print(f"{f.name:<52}{len(rj):>5}{len(rn):>5}{len(fj):>10}{len(fn):>10}")
        tj += len(rj); tn += len(rn); tfj += len(fj); tfn += len(fn)
        for ln, c, _ in rj[:maxn if maxn else None]:
            detail.append(f"  [잇댐] {f.name}:{ln}  {c}")
        for ln, c, _ in rn[:maxn if maxn else None]:
            detail.append(f"  [겹침] {f.name}:{ln}  {c}")
    print(f"{'합계':<52}{tj:>5}{tn:>5}{tfj:>10}{tfn:>10}")
    if detail:
        print()
        print("\n".join(detail))
    return 0


SPLIT_RE = re.compile(r"([가-힣][가-힣 ]{0,20}?)\s?([(\[])([^()\[\]\n]{0,80}?[A-Za-z][^()\[\]\n]{0,80}?)([)\]])([가-힣]+)")
JOSA = re.compile(r"^(?:다|된|되|받|한|해|했|할|여|든|면|마다|씩|대로|으로|에서|에게|부터|까지|처럼|보다|이다|이며|이고|이라|라고|라는|로서|로써|이란|란|은|는|이|가|을|를|의|와|과|에|로|도|만|인|일|임|라|며|고|나|께|랑|조차|마저|뿐|별|당|및|등|중|시|간|형|식|용|측|상|내|외|화|적|하)")


class SplitExtract(ParenExtract):
    """--splits용: th·caption도 칸 경계로 본다(표 머리글 칸 사이 오탐 방지)."""

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        if tag in ("th", "caption", "strong", "span"):
            self._sep()

    def handle_endtag(self, tag):
        super().handle_endtag(tag)
        if tag in ("th", "caption", "strong", "span"):
            self._sep()


def splits_check(path):
    p = SplitExtract()
    p.feed(Path(path).read_text(encoding="utf-8"))
    p.close()
    text = p.result()
    out = []
    for m in SPLIT_RE.finditer(text):
        tail = m.group(5)
        if JOSA.match(tail) or not re.search(r"[A-Za-z]{2}", m.group(3)):
            continue
        a = m.start(2)
        out.append((p.line_of(a), re.sub(r"\s+", " ", text[max(0, a - 20):m.end() + 12]).strip()))
    return out


def splits_main(files, maxn):
    tot = 0
    detail = []
    print(f"{'파일':<52}{'분할':>5}")
    for f in files:
        r = splits_check(f)
        print(f"{f.name:<52}{len(r):>5}")
        tot += len(r)
        for ln, c in r[:maxn if maxn else None]:
            detail.append(f"  [분할] {f.name}:{ln}  {c}")
    print(f"{'합계':<52}{tot:>5}")
    if detail:
        print()
        print("\n".join(detail))
    return 0


def main(argv):
    summary = "--summary" in argv
    parens = "--parens" in argv
    show_all = "--all" in argv
    maxn = 6
    args = []
    it = iter(argv)
    for a in it:
        if a == "--max":
            maxn = int(next(it))
        elif a.startswith("--"):
            continue
        else:
            args.append(a)
    if args:
        files = [Path(a) for a in args]
    else:
        files = [f for d in ("pilgi/vol1-summary", "pilgi/vol2-concepts", "silgi")
                 for f in sorted((ROOT / d).rglob("*.html"))
                 if not f.name.startswith(".")      # ._ 파일(AppleDouble) 제외
                 and not f.name.startswith("k99-")]  # 부록은 병기 제외(명시 인자로는 검사 가능)
    if "--splits" in argv:
        return splits_main(files, maxn)
    if parens:
        return parens_main(files, maxn)
    rows, _ = load_glossary()
    tot = [0, 0, 0, 0]
    table = []
    for f in files:
        missing, old, hold, eq = check_file(f, rows, show_all)
        n_old = sum(len(x[2]) for x in old)
        table.append((f, len(missing), n_old, len(hold), len(eq)))
        tot[0] += len(missing); tot[1] += n_old; tot[2] += len(hold); tot[3] += len(eq)
        if summary:
            continue
        print(f"== {f}  누락 {len(missing)} / 옛 표기 {n_old} / 보류 {len(hold)} / 비괄호 {len(eq)}")
        for s, r, ln in missing:
            o = r["orig"] + (f", {r['abbr']}" if r["abbr"] and r["abbr"] != r["orig"] else "")
            print(f"  [누락] {s}  → {o}  (줄 {ln}, {r['ch']})")
        for s, r, ln in eq:
            print(f"  [비괄호] {s}  → {r['orig']}  (줄 {ln})  괄호 없이 '='·';' 등으로 병기")
        for s, r, lns in old:
            print(f"  [옛 표기] {s} → {r['surf']}  {len(lns)}회, 줄 "
                  + ",".join(map(str, lns[:maxn])) + (" …" if len(lns) > maxn else ""))
        for s, r, ln in hold:
            print(f"  [보류] {r['term']}  → {r['orig']}  (줄 {ln}, 행 {r['n']})")
    print(f"{'파일':<58}{'누락':>6}{'옛표기':>7}{'보류':>6}{'비괄호':>7}")
    for f, a, b, c, d in table:
        print(f"{str(f.name):<58}{a:>6}{b:>7}{c:>6}{d:>7}")
    print(f"{'합계':<58}{tot[0]:>6}{tot[1]:>7}{tot[2]:>6}{tot[3]:>7}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
