"""Parse every Pearson Edexcel 9CN0 (A level Chinese) question paper and mark scheme in official-papers/.

Edexcel prints the question number in bold at the left margin ("2"), parts as "(a)" and sub-parts as "(i)" in plain
text, and the marks as a bold "(6)" at the right.  Sections are headed "SECTION B" and their title; option sections
(Paper 1 Section B, Paper 2 Sections B and D) print each option's title before its question ("Glaciated Landscapes and
Change"), and both options' questions are printed - so the printed total is more than the 105 a candidate answers.
A whole question is one item (QP crop + MS crop + text of every part).

    python tools/past.py --crops --pdfdata   -> data/past.json, past/img, past/pdfdata (always pass both flags)
"""
import unicodedata
import io, json, os, re, sys
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen import printimg
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "official-papers")
OUT_JSON = os.path.join(ROOT, "data", "past.json")
IMG = os.path.join(ROOT, "past", "img")
PDFDATA = os.path.join(ROOT, "past", "pdfdata")
TOTALS = {"01": 80, "02": None}     # Paper 2 prints every work's EITHER/OR alternatives; Paper 3 (speaking) has no question paper
SERIES_ORDER = ["JUN18", "JUN19", "OCT20", "NOV21", "JUN22", "JUN23", "JUN24", "JUN25"]
X0, X1 = 40, 556          # content column


def series_label(s):
    if s.startswith("OCT"):
        return "October 20" + s[3:]
    return {"JUN": "June", "NOV": "November"}[s[:3]] + " 20" + s[3:]


def lines_of(page):
    """Text lines (spans merged by baseline) as dicts sorted top to bottom."""
    rows = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                t = s["text"]
                if not t.strip() or "DO NOT WRITE IN THIS AREA" in t:
                    continue
                x0, y0, x1, y1 = s["bbox"]
                rows.append({"t": t, "x": x0, "y": y0, "x1": x1, "y1": y1, "bold": bool(s["flags"] & 16) or "Bold" in s["font"]})
    rows.sort(key=lambda r: (r["y"], r["x"]))
    groups = []
    for r in rows:     # cluster spans into baselines, then order each line left to right
        if groups and abs(groups[-1][0]["y"] - r["y"]) < 3.5:
            groups[-1].append(r)
        else:
            groups.append([r])
    out = []
    for g in groups:
        g.sort(key=lambda r: r["x"])
        for r in g:
            if out and out[-1]["gid"] == id(g) and r["x"] >= out[-1]["x1"] - 2 and r["x"] - out[-1]["x1"] < 60:
                o = out[-1]
                o["t"] += ("" if o["t"].endswith(" ") else " ") + r["t"]
                o["x1"] = max(o["x1"], r["x1"])
                o["spans"].append(r)
            else:
                out.append({**r, "spans": [r], "gid": id(g)})
    for o in out:     # 9CN0 mark schemes print labels in full-width forms ("３ａ（ｉ）"): NFKC makes them ASCII
        o["t"] = re.sub(r"\s+", " ", unicodedata.normalize("NFKC", o["t"])).strip()
    return out


LAB = re.compile(r"^(\d)\s*(\d)(?:\s*\.\s*(\d{1,2}))?(?=\s|$)")
LAB_SPEC = re.compile(r"^(\d{1,2})$")
MARKS = re.compile(r"\[\s*(\d{1,2})\s+marks?\s*\]")


def content_bottom(page, ls):
    H = page.rect.height
    ys = [l["y"] for l in ls if l["y"] > H - 110 and re.search(r"Turn over|^\*P\d+|^\d{1,2}$|TOTAL FOR (SECTION|PAPER)", l["t"])]
    return min(ys) - 4 if ys else H - 60


QLAB = re.compile(r"^(\d{1,2})\*?(?:\s*\(([a-z])\))?(?:\s*\(([ivx]+)\))?(?=\s|$)")
PLAB = re.compile(r"^\(([a-z])\)(?:\s*\(([ivx]+)\))?(?=\s|$)")
SLAB = re.compile(r"^\(([ivx]+)\)(?=\s|$)")
MARKS = re.compile(r"\[\s*(\d{1,2})\s*\]")


def parse_qp(path, paper):
    doc = pymupdf.open(path)
    labels, marks, texts, heads = [], [], [], []
    qtotals = {}
    end = None
    q, letter = 0, None
    dx = 0                  # some series (June 2019) print without the "DO NOT WRITE" margin: the whole page sits ~28 pt further right
    for page in list(doc)[1:4]:
        firsts = [l["x"] for l in lines_of(page) if l["spans"][0]["bold"] and re.match(r"^1\s", l["t"])]
        if firsts:
            dx = firsts[0] - 43 if firsts[0] - 43 > 12 else 0
            break
    # 9CN0 prints every question twice (traditional, then simplified characters) and binds the answer booklet in:
    # only the simplified-character pages are read.
    simp = {i for i, p in enumerate(doc) if "SIMPLIFIED CHARACTERS" in p.get_text() and "CHARACTER VERSION" not in p.get_text()}
    for pn, page in enumerate(doc):
        if pn == 0 or (simp and pn not in simp):
            continue
        ls = [l for l in lines_of(page) if 30 < l["x"] < 560 and not re.search(r"DO NOT WRITE IN THIS AREA", l["t"])]
        for l in ls:
            l["x"] -= dx
            l["x1"] -= dx
        bottom = content_bottom(page, ls)
        for k, l in enumerate(ls):
            if re.search(r"TOTAL FOR PAPER", l["t"]) and l["y"] > 50:   # may sit below the content bottom
                end = (pn, l["y"])
                break
            if l["y"] < 50 or l["y"] > bottom + 2:
                continue
            t = l["t"]
            mt = re.search(r"Total for Question (\d{1,2}) = (\d{1,3}) marks", t, re.I)
            if mt:
                qtotals[int(mt.group(1))] = int(mt.group(2))
                continue
            if re.search(r"TOTAL FOR SECTION", t, re.I):
                continue
            bold = l["spans"][0]["bold"]
            ms_ = re.match(r"^SECTION\s+([A-D])\b", t)
            if ms_ and bold:
                nxt = [o for o in ls if 0 < o["y"] - l["y"] < 40 and o["spans"][0]["bold"] and o["x"] > 100]
                heads.append((pn, l["y"], "section", ms_.group(1) + (" " + nxt[0]["t"] if nxt else "")))
                continue
            if bold and l["x"] > 120 and l["x1"] < 480 and not re.search(r"Answer|question|Question|box|Resource Booklet|Indicate|Figure|Use|You must", t) \
                    and re.match(r"^[A-Z][A-Za-z ,'’-]+$", t) and len(t) > 12:
                heads.append((pn, l["y"], "option", t.strip()))
                continue
            m = re.match(r"^(\d{1,2})(?:\s*\(([a-z])\))?(?:\s*\(([ivx]+)\))?(?=\s|$)", t)
            if m and bold and l["x"] < 52 and int(m.group(1)) in (q + 1, q + 2):
                q, letter = int(m.group(1)), m.group(2)
                key = (letter + (f"({m.group(3)})" if m.group(3) else "")) if letter else None
                labels.append((pn, l["y"], q, key))
                rest = t[m.end():].strip()
                if rest:
                    texts.append((pn, l["y"], l["x"], rest))
                continue
            m = re.match(r"^\(([a-z])\)(?:\s*\(([ivx]+)\))?(?=\s|$)", t)
            if m and q and 52 <= l["x"] < 72:
                letter = m.group(1)
                labels.append((pn, l["y"], q, letter + (f"({m.group(2)})" if m.group(2) else "")))
                rest = t[m.end():].strip()
                if rest:
                    texts.append((pn, l["y"], l["x"], rest))
                continue
            m = re.match(r"^\(([ivx]+)\)(?=\s|$)", t)
            if m and q and letter and 72 <= l["x"] < 92:
                labels.append((pn, l["y"], q, f"{letter}({m.group(1)})"))
                rest = t[m.end():].strip()
                if rest:
                    texts.append((pn, l["y"], l["x"], rest))
                continue
            mm = re.search(r"\((\d{1,2})\)\s*$", t)
            if mm and l["x1"] > 470 and (bold or l["spans"][-1]["bold"] or len(t.strip()) <= 4):
                marks.append((pn, l["y"], int(mm.group(1))))
                pre = t[:mm.start()].strip()
                if pre and q:
                    texts.append((pn, l["y"], l["x"], pre))
                continue
            if q and not re.search(r"\.{8,}", t):
                texts.append((pn, l["y"], l["x"], t))
        if end:
            break
    pos = lambda pn, y: pn * 10000 + y
    clean = []
    for k, lab in enumerate(labels):
        nxt = labels[k + 1] if k + 1 < len(labels) else None
        if lab[3] is None and nxt and nxt[2] == lab[2] and nxt[3]:
            clean.append((lab[0], lab[1], lab[2], "_stem"))
            continue
        clean.append(lab)
    labels = clean
    lpos = [pos(l[0], l[1]) for l in labels]

    def owner(pn, y):
        p_ = pos(pn, y)
        k = None
        for i, lp in enumerate(lpos):
            if lp <= p_ + 1:
                k = i
        return k

    parts = {}
    for i, (pn, y, qq, pp) in enumerate(labels):
        sec = [h for h in heads if h[2] == "section" and pos(h[0], h[1]) < pos(pn, y)]
        opt = [h for h in heads if h[2] == "option" and pos(h[0], h[1]) < pos(pn, y)]
        sec_pos = pos(sec[-1][0], sec[-1][1]) if sec else 0
        o = opt[-1][3] if opt and pos(opt[-1][0], opt[-1][1]) > sec_pos else None
        parts[i] = {"q": qq, "part": None if pp in (None, "_stem") else pp, "page": pn, "y": y, "marks": 0, "text": "",
                    "section": sec[-1][3] if sec else None, "option": o}
    for pn, y, n in marks:
        k = owner(pn, y)
        if k is not None:
            parts[k]["marks"] += n
    for pn, y, x, t in texts:
        k = owner(pn, y)
        if k is not None:
            parts[k]["text"] += " " + t
    for qn, tot in qtotals.items():            # a mark printed only in "(Total for Question 1 = 4 marks)"
        mine = [i for i in parts if parts[i]["q"] == qn]
        got = sum(parts[i]["marks"] for i in mine)
        if mine and got < tot:
            parts[mine[-1]]["marks"] += tot - got
    if paper == "02":       # EITHER/OR titles printed without their own "(50)": each alternative is worth the question total
        for qn, tot in qtotals.items():
            alts = [i for i in parts if parts[i]["q"] == qn and parts[i]["part"]]
            if len(alts) > 1 and any(parts[i]["marks"] == 0 for i in alts):
                for i in alts:
                    parts[i]["marks"] = tot
    n_pages = len(doc)
    doc.close()
    return [parts[i] for i in range(len(labels))], end, n_pages


# ----------------------------------------------------------------------------- mark schemes
MSLAB = re.compile(r"^(\d{1,2})\*?(?:\s*\(([a-z])\))?(?:\s*\(([ivx]+)\))?(?=\s|$)")


def hlines(page):
    ys = []
    for d in page.get_drawings():
        for it in d["items"]:
            if it[0] == "l":
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1.5 and abs(a.x - b.x) > 150:
                    ys.append(a.y)
            elif it[0] == "re":
                r = it[1]
                if r.height < 2.5 and r.width > 150:
                    ys.append(r.y0)
    return sorted(set(round(y, 1) for y in ys))


def parse_ms(path):
    """Mark-scheme rows: (page, row_top, q, 0) for the first row of each question (bold "4 (a)" in the Question column)."""
    doc = pymupdf.open(path)
    labels, started, last, grid = [], False, 0, False
    # 9CN0/01: Sections A and B are marked twice (traditional, then simplified characters); read the simplified set
    simp = [i for i, p in enumerate(doc) if re.search(r"(Sections A and B|mark scheme)[^\n]{0,40}\(Simplified characters", p.get_text(), re.I) or re.search(r"^\s*SIMPLIFIED CHARACTERS\s*$", p.get_text(), re.M)]
    for pn, page in enumerate(doc):
        if simp and pn < simp[0]:
            continue
        if simp and not started:
            started = True
        ls = lines_of(page)
        if not started:
            if any((l["t"].startswith("Question") and l["bold"]) or re.match(r"^Section A\s*\S\s*Question 1", l["t"]) for l in ls if l["x"] < 120):
                started = True
            else:
                continue
        hl = hlines(page)
        for l in ls:
            # 9CN0: the translation mark schemes are "Text / Correct answer" grids under a heading, not a numbered Question row
            if re.match(r"^Section A\s*\S\s*Question 1", l["t"]) and last == 0:
                labels.append((pn, l["y"] - 6, 1, 0))
                last = 1
                grid = True
                continue
            if re.match(r"^Sections B and C", l["t"]):
                grid = False
                continue
            if grid:
                continue
            if (l["bold"] and l["t"].strip() == "SECTION C" or simp and l["t"].startswith("SECTION C")) and last >= 7:
                labels.append((pn, l["y"] - 6, last + 1, 0))
                last += 1
                continue
            if l["x"] > 120 or l["y"] > page.rect.height - 50:
                continue
            ess = re.match(r"^(\d{1,2})\s*\(?a\)?\.?(?=\s|$)", l["t"])     # 9CN0/02: "2(a) Title", "4a ..." (bold or not)
            if ess and last >= 1:
                q = int(ess.group(1))
                if last < q <= last + 3:
                    last = q
                    above = [y for y in hl if y < l["y"] - 1]
                    labels.append((pn, above[-1] if above else l["y"] - 8, q, 0))
                continue
            m = MSLAB.match(l["t"]) or re.match(r"^(\d)\s*[a-z]?\s*\(\s*[a-z]+\s*\)", l["t"])
            if not l["bold"] and not (simp and m):
                continue
            if not m:
                continue
            q = int(m.group(1))
            if not (last < q <= last + 3) or q > 40:
                continue
            last = q
            above = [y for y in hl if y < l["y"] - 1]
            top = above[-1] if above else l["y"] - 8
            labels.append((pn, top, q, 0))
    if simp and labels and not any(q == 8 for _, _, q, _ in labels):
        # the shared Section C (translation) scheme can come before the simplified set
        for pn, page in enumerate(doc):
            hit = [l for l in lines_of(page) if l["t"].startswith("SECTION C")]
            if hit:
                labels.append((pn, hit[0]["y"] - 6, 8, 0))
                break
        labels.sort(key=lambda r: (r[0], r[1]))
    n = len(doc)
    doc.close()
    return labels, n


def _keys_text(doc, first):
    """Column layout read as text: a run of consecutive question numbers followed by a run of the same number of
    letters (page headers removed, so a run may continue onto the next page)."""
    lines = []
    for page in doc:
        ls = [l.strip() for l in page.get_text().split("\n")]
        if ls and ls[0].startswith("MARK SCHEME"):
            ls = ls[1:]
            while ls and not ls[0]:
                ls = ls[1:]
            if ls and re.fullmatch(r"\d{1,3}", ls[0]):      # page number
                ls = ls[1:]
        lines += [l for l in ls if l]
    keys, k = {}, 0
    while k < len(lines):
        run = []
        while k < len(lines) and re.fullmatch(r"\d{1,2}", lines[k]) and (not run or int(lines[k]) == run[-1] + 1):
            run.append(int(lines[k]))
            k += 1
        if len(run) >= 3 and run[0] >= first:
            c = 0
            while k + c < len(lines) and re.fullmatch(r"[A-D]", lines[k + c]):
                c += 1
            if c == len(run) + 1 and lines[k] == "A":
                k += 1                                           # an 'A' (answer) column header before the letters
            elif 3 <= c < len(run):
                run = run[len(run) - c:]                         # a stray number (a mark total) ran into the list
            lets = lines[k:k + len(run)]
            if len(lets) == len(run) and all(re.fullmatch(r"[A-D]", x) for x in lets):
                for q, l in zip(run, lets):
                    keys.setdefault(q, l)
                k += len(run)
            continue
        if not run:
            k += 1
    return keys


def parse_keys(path, first_mcq=None):
    """Section B multiple-choice answer key -> {q: 'A'..'D'}.  Older schemes print a row of question numbers above a
    row of letters ('Keys to Objective Test Questions'), sometimes split across a page break; newer ones a table with
    the number in the Question column and the letter beside it in the Key column.  Text runs are read first, then
    word positions fill any gaps on the key pages (and the pages after the first one)."""
    first = first_mcq or 6
    doc = pymupdf.open(path)
    keys = _keys_text(doc, first)
    started = False
    for page in doc:
        t = page.get_text()
        if re.search(r"\bKeys?\b", t):
            started = True
        if not started:
            continue
        words = page.get_text("words")
        nums = [w for w in words if re.fullmatch(r"\d{1,2}", w[4]) and w[1] > 60]
        lets = [w for w in words if re.fullmatch(r"[A-D]", w[4])]
        for n in nums:
            q = int(n[4])
            if q < first or q in keys:
                continue
            cx, cy = (n[0] + n[2]) / 2, (n[1] + n[3]) / 2
            beside = [w for w in lets if abs((w[1] + w[3]) / 2 - cy) < 3.5 and 0 < w[0] - n[2] < 160]
            below = [w for w in lets if abs((w[0] + w[2]) / 2 - cx) < 7 and 4 < w[1] - n[3] < 60]
            cand = sorted(beside, key=lambda w: w[0]) or sorted(below, key=lambda w: w[1])
            if cand:
                keys[q] = cand[0][4]
    doc.close()
    return keys


# ----------------------------------------------------------------------------- crops
def trim_bottom(img, pad=10):
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    last = h - 1
    while last > 0 and not any(px[x, last] < 200 for x in range(0, w, 3)):
        last -= 1
    return img.crop((0, 0, w, min(h, last + pad)))


def squeeze(img, keep=36):
    """Collapse runs of blank rows longer than `keep` px (blank answer/working space)."""
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    blank = [not any(px[x, y] < 215 for x in range(0, w, 2)) for y in range(h)]
    rows, run = [], 0
    for y in range(h):
        run = run + 1 if blank[y] else 0
        if run <= keep:
            rows.append(y)
    if len(rows) == h:
        return img
    out = Image.new(img.mode, (w, len(rows)), 255)
    for i, y in enumerate(rows):
        out.paste(img.crop((0, y, w, y + 1)), (0, i))
    return out


def regions(doc, start, stop, top_default=45, skip_blank=True):
    """start/stop = (page, y); stop None = to the end marker / document end."""
    out = []
    pn0, y0 = start
    pn1, y1 = stop if stop else (min(pn0 + 15, len(doc) - 1), None)
    for pn in range(pn0, pn1 + 1):
        page = doc[pn]
        ls = lines_of(page)
        bottom = content_bottom(page, ls)
        ys = y0 - 6 if pn == pn0 else top_default
        ye = (y1 - 6) if (stop and pn == pn1) else bottom
        for l in ls:   # stop before "Turn over for the next question"
            if ys < l["y"] < ye and re.search(r"Turn over for the next question|There are no questions printed on this page|DO NOT WRITE ON THIS PAGE|ANSWER IN THE SPACES PROVIDED", l["t"], re.I):
                ye = l["y"] - 6 if re.search(r"Turn over for the next", l["t"], re.I) else ye
        txt = page.get_text("text", clip=pymupdf.Rect(X0, ys, X1, ye))
        if skip_blank and (not txt.strip() or re.search(r"There are no questions printed on this page|BLANK PAGE|DO NOT WRITE ON THIS PAGE", txt)):
            continue
        if ye - ys > 12:
            out.append((pn, ys, ye))
    return out


def ms_tail(doc, regs):
    """The last question has no next question to stop it: end at the transcript, grid or back page that follows the mark scheme."""
    for i, (pn, _, _) in enumerate(regs):
        t = re.sub(r"\s+", " ", doc[pn].get_text()).strip()
        if i and (len(t) < 40 or re.search(r"Assessment objectives? (?:grid|mapping|coverage)|Copyright information", t, re.I)
                  or re.search(r"Trans?cri?pt|^Pearson Education Limited|^Edexcel and BTEC|^Oxford Cambridge and RSA|^OCR \(|contact us|^(?:Passage|Texto) 1\b", t[:400], re.I)):
            return regs[:i]
    return regs


HEARD = re.compile(r"^(?:Passage|Texto|Texte)\s*(\d)")


def transcript(doc, after, q, second=False):
    """Regions of listening passage q in the transcript printed after page `after` (second: the simplified-character set)."""
    heads = [(pn, l["y"], int(m.group(1))) for pn in range(after, len(doc)) for l in lines_of(doc[pn]) for m in [HEARD.match(l["t"])] if m]
    firsts = [i for i, h in enumerate(heads) if h[2] == 1 and (i == 0 or heads[i - 1][2] != 1)]
    if not firsts:
        return []
    k = firsts[-1 if second else 0]
    nxt = next((heads[i] for i in firsts if i > k), None)
    heads = [h for h in heads[k:] if nxt is None or h < nxt]
    n = max([h[2] for h in heads if h[2] <= q])                      # a passage without its own heading sits under the one before
    start = next(h for h in heads if h[2] == n)
    stop = next((h for h in heads if h[2] > q), nxt)
    regs = regions(doc, start[:2], (stop[0], stop[1]) if stop else None, top_default=40, skip_blank=False)
    return [g for g in regs if g[2] - g[1] > 30 and (g[0] == start[0] or
            not re.search(r"Transcript|Pearson Education Limited|Edexcel and BTEC", doc[g[0]].get_text().strip()[:400]))]


def render(doc, regs, path, x0=X0, x1=X1, zoom=1.5):
    ims = []
    for pn, ys, ye in regs:
        page = doc[pn]
        pix = page.get_pixmap(clip=pymupdf.Rect(x0, ys, x1, min(ye, page.rect.height)), matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY)
        ims.append(squeeze(trim_bottom(Image.open(io.BytesIO(pix.tobytes("png"))))))
    if not ims:
        return None
    W = max(i.width for i in ims)
    gap = 12
    Ht = sum(i.height for i in ims) + gap * (len(ims) - 1)
    canvas = Image.new("L", (W, Ht), 255)
    y = 0
    for i, im in enumerate(ims):
        canvas.paste(im, (0, y))
        y += im.height
        if i < len(ims) - 1:
            for x in range(0, W, 8):
                for dx in range(4):
                    if x + dx < W:
                        canvas.putpixel((x + dx, y + gap // 2), 185)
            y += gap
    canvas.quantize(colors=16).save(path, optimize=True)
    return list(canvas.size)


# ----------------------------------------------------------------------------- print images (PDF export)
PX0, PX1 = 40, 556


def print_regions_qp(doc, regs, ps):
    """OCR prints the question number as bold text at the left margin: it is blanked and its position recorded
    ("ocr" label) so the paper builder can write its own number there.  Part letters are kept."""
    out = []
    first = ps[0]
    for pn, ys, ye in regs:
        page = doc[pn]
        labels = []
        for l in lines_of(page):
            sp = l["spans"][0]
            if pn == first["page"] and abs(l["y"] - first["y"]) < 2 and l["x"] < 62:
                m = re.match(r"^\d{1,2}", sp["t"].strip())
                if m:
                    w = pymupdf.get_text_length(m.group(0), fontsize=sp["y1"] - sp["y"]) if hasattr(pymupdf, "get_text_length") else 10
                    labels.append((sp["x"], sp["y"], max(8, min(w * 0.9, 16)), sp["y1"] - sp["y"], "ocr", None))
        out.append(printimg.region(page, PX0, PX1, ys, ye, labels, []))
    return out


def print_regions_ms(doc, regs, qn):
    out = []
    for pn, ys, ye in regs:
        page = doc[pn]
        lines = lines_of(page)
        head = [l["y1"] for l in lines if re.match(r"^Question\b", l["t"]) and l["y"] < 110]
        if head and ys < head[0] + 10:
            ys = head[0] + 10
        if ye - ys < 8:
            continue
        out.append(printimg.region(page, 30, page.rect.width - 25, ys, ye, []))
    return out


# ----------------------------------------------------------------------------- main
def files():
    out = {}
    for n in os.listdir(SRC):
        m = re.match(r"EDX-9CN0-(01|02)-(QP|MS|ER)-([A-Z0-9]+)\.pdf$", n)
        if not m:
            continue
        if m:
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
    return out


def main():
    crops = "--crops" in sys.argv
    pdfdata = "--pdfdata" in sys.argv
    os.makedirs(PDFDATA, exist_ok=True)
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    os.makedirs(IMG, exist_ok=True)
    allp, ok = [], True
    for (paper, series), fs in sorted(files().items(), key=lambda kv: (kv[0][0], SERIES_ORDER.index(kv[0][1]))):
        if "QP" not in fs or (only and f"{paper}-{series}" not in only):
            continue
        qp_path = os.path.join(SRC, fs["QP"])
        parts, end, npg = parse_qp(qp_path, paper)
        if not parts:
            print(f"-- 9CN0/{paper} {series}: no questions found (layout not supported) - skipped")
            continue
        if False:
            per_q = {}
            for p in parts:
                per_q.setdefault(p["q"], []).append(p)
            for qn, ps in per_q.items():
                if len(ps) == 1 and ps[0]["part"] is None and ps[0]["marks"] == 0 and \
                        sum(x["marks"] for x in per_q.get(qn - 1, [])) == 1:
                    ps[0]["marks"] = 1
        qnums = sorted({p["q"] for p in parts})
        essay_q = None
        total = 0
        for qn in qnums:
            ps = [p for p in parts if p["q"] == qn]
            ess = [p for p in ps if p["marks"] == 25]
            if False:
                essay_q = qn
                total += 25 + sum(p["marks"] for p in ps if p["marks"] != 25)
            else:
                total += sum(p["marks"] for p in ps)
        flag = "OK" if TOTALS[paper] is None or total == TOTALS[paper] else "!!"
        ok &= flag == "OK"
        msl, msn = ([], 0)
        keys = {}
        if "MS" in fs:
            msl, msn = parse_ms(os.path.join(SRC, fs["MS"]))
            keys = {}
            msl = [m for m in msl if m[2] not in keys and m[2] in qnums]     # translation grids number their rows 1-20
        ms_q = sorted({m[2] for m in msl} | set(keys))
        print(f"{flag} 9CN0/{paper} {series:5s} questions={len(qnums):2d} parts={len(parts):3d} marks={total:3d}/{TOTALS[paper]}  "
              f"ms_parts={len(msl)} ms_questions={len(ms_q)}{'' if ms_q == qnums else '  MS MISMATCH ' + str(ms_q)}")
        rec = {"paper": paper, "series": series, "label": series_label(series), "qp": fs["QP"], "ms": fs.get("MS"), "er": fs.get("ER"),
               "total": total, "items": []}
        doc = pymupdf.open(qp_path)
        msdoc = pymupdf.open(os.path.join(SRC, fs["MS"])) if fs.get("MS") else None
        n_ms = len(msdoc) if msdoc else 0
        tr = os.path.join(SRC, fs["QP"].replace("-QP-", "-TR-"))
        if msdoc and os.path.exists(tr):                 # some series print the listening transcript as its own file
            msdoc.insert_pdf(pymupdf.open(tr))
        after = max([m[0] for m in msl if m[2] <= 4], default=0) + 1 if msdoc else 0
        for i, qn in enumerate(qnums):
            ps = [p for p in parts if p["q"] == qn]
            first = ps[0]
            nxt = next((p for p in parts if p["q"] == qnums[i + 1]), None) if i + 1 < len(qnums) else None
            stop = (nxt["page"], nxt["y"]) if nxt else (end if end else None)
            regs = regions(doc, (first["page"], first["y"]), stop)
            stem = " ".join(p["text"] for p in ps if p["part"] is None).strip()
            subs = [{"part": p["part"], "marks": p["marks"], "text": re.sub(r"\s+", " ", p["text"]).strip()} for p in ps if p["part"] is not None]
            if not subs:    # single-part question
                subs = [{"part": None, "marks": sum(p["marks"] for p in ps), "text": re.sub(r"\s+", " ", stem)}]
                stem = ""
            if paper == "02" and qn > 1:          # EITHER (a) OR (b): repair a missed (a)/(b) label
                if len(subs) == 1 and subs[0]["part"] == "a":
                    bits = re.split(r"OR\s*\(?\s*b\s*\)?|\(\s*b\s*\)", subs[0]["text"], maxsplit=1)
                    if len(bits) == 2:
                        subs = [{"part": "a", "marks": 50, "text": bits[0].strip()}, {"part": "b", "marks": 50, "text": bits[1].strip()}]
                    else:
                        subs[0]["marks"] = 50
                elif len(subs) == 1 and subs[0]["part"] == "b":
                    m_ = re.search(r"\(\s*a\s*\)\s*(.*)$", stem)
                    if m_:
                        stem = stem[:m_.start()].strip()
                        subs = [{"part": "a", "marks": 50, "text": m_.group(1).strip()}] + subs
            mk = sum(s["marks"] for s in subs if not (qn == essay_q and s["marks"] == 25)) + (25 if qn == essay_q else 0)
            item = {"id": f"{paper}-{series}-{qn:02d}", "q": qn, "marks": mk, "essay": qn == essay_q, "stem": re.sub(r"\s+", " ", stem),
                    "section": first["section"], "option": first["option"],
                    "subs": subs, "page": regs[0][0] + 1 if regs else first["page"] + 1, "pages": sorted({r[0] + 1 for r in regs})}
            if crops and regs:
                item["img"] = f"{item['id']}.png"
                item["size"] = render(doc, regs, os.path.join(IMG, item["img"]))
            if qn in keys:
                item["key"] = keys[qn]
            pq, pms = [], []
            if pdfdata and regs and qn != essay_q:
                pq = print_regions_qp(doc, regs, ps)
            if msdoc is not None:
                mine = [m for m in msl if m[2] == qn]
                later = [m for m in msl if m[2] > qn]
                if mine:
                    item["ms_page"] = mine[0][0] + 1
                    if crops or pdfdata:
                        st = (mine[0][0], mine[0][1] + 6)
                        sp = (later[0][0], later[0][1] + 6) if later else None
                        mregs = regions(msdoc, st, sp, top_default=40, skip_blank=False)
                        if not later:   # last question: stop at the end of the table on its last page
                            mregs = ms_tail(msdoc, [g for g in mregs if g[0] < n_ms])
                        if item["id"].startswith("01-") and qn <= 3:       # a listening question: its passage follows the answers
                            mregs = mregs + transcript(msdoc, n_ms if len(msdoc) > n_ms else after, qn, second=True)
                        if crops:
                            item["ms_img"] = f"{item['id']}-ms.png"
                            item["ms_size"] = render(msdoc, mregs, os.path.join(IMG, item["ms_img"]), x0=30, x1=msdoc[0].rect.width - 25, zoom=1.3)
                        if pdfdata and qn != essay_q:
                            pms = print_regions_ms(msdoc, mregs, qn)
            if pq:
                with open(os.path.join(PDFDATA, item["id"] + ".json"), "w") as f:
                    json.dump({"q": pq, "ms": pms}, f, separators=(",", ":"))
            rec["items"].append(item)
        for it in rec["items"]:           # tick-box glyphs come through as control characters
            it["stem"] = re.sub(r"[\x00-\x08\x0b-\x1f]", "", it["stem"]).strip()
            for sb in it["subs"]:
                sb["text"] = re.sub(r"[\x00-\x08\x0b-\x1f]", "", sb["text"]).strip()
        if paper == "02":
            # 9CN0 prints each work's title ("《故乡》(作者 鲁迅)") above its question, so the splitter leaves it at the end of the
            # previous question: move it back to the question it heads
            carry = ""
            for it in rec["items"]:
                if not it["subs"]:
                    continue
                t = re.sub(r"\s*(Respond to TWO questions\.|Written Response to Works \((Films|Literary Texts)\))\s*", " ", it["subs"][0]["text"])
                m = re.search(r"\s*(《[^》]+》\s*\((作者|导演)[^)]*\))\s*$", t)
                nxt = m.group(1) if m else ""
                if m:
                    t = t[:m.start()]
                it["subs"][0]["text"] = (carry + " " + t).strip()
                carry = nxt
        if paper == "02":                     # check the printed alternatives once the EITHER/OR repairs are done: 20 + 25 works x 2 x 50
            rec["total"] = sum(it["marks"] for it in rec["items"])
            okp = rec["total"] == 20 + 50 * (len(rec["items"]) - 1)       # 9CN0: one 50-mark title per work, no EITHER/OR
            ok &= okp
            print(f"   {'OK' if okp else '!!'} 9CN0/02 {series}: {rec['total']} marks = 20 + 50 x {len(rec['items']) - 1} works")
        doc.close()
        if msdoc:
            msdoc.close()
        allp.append(rec)
    if only and os.path.exists(OUT_JSON):
        old = [r for r in json.load(open(OUT_JSON, encoding="utf-8")) if f"{r['paper']}-{r['series']}" not in only]
        allp = sorted(old + allp, key=lambda r: (r["paper"], SERIES_ORDER.index(r["series"])))
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(allp, f, indent=1, ensure_ascii=False)
    print("all totals OK" if ok else "SOME TOTALS WRONG")


if __name__ == "__main__":
    main()
