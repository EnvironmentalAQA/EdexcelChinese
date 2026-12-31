"""Static HTML site generator.  All interactivity (progress, quick checks, filters, exam timer, quick-fire, search,
paper builder) is in site/app.js; state lives in localStorage, so the site works from plain files with no server.
Maths is typeset in the browser by KaTeX (auto-render on \\( \\) and \\[ \\])."""
import html as H, json, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS, PAPERS, OPTION_NAME, OPTION_GROUP
from . import markup, figures
from .model import T, C, P, Q, M, Note
from .pdf import split_ms, mark_label, graded

DL = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
DG = {1: "grade E–D", 2: "grade C", 3: "grade B", 4: "grade A", 5: "grade A*"}
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%23b22234%22/%3E%3Cg transform=%22translate(4 4)%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222.1%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M5 3.5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-8l-4.5 3.5v-3.5H5a2 2 0 0 1-2-2v-10a2 2 0 0 1 2-2z%22/%3E%3Crect x=%227.8%22 y=%228%22 width=%228.4%22 height=%224.8%22 rx=%22.6%22/%3E%3Cpath d=%22M12 5.6v9.6%22/%3E%3C/g%3E%3C/svg%3E">'
LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3.5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-8l-4.5 3.5v-3.5H5a2 2 0 0 1-2-2v-10a2 2 0 0 1 2-2z"/><rect x="7.8" y="8" width="8.4" height="4.8" rx=".6"/><path d="M12 5.6v9.6"/></svg>'  # subject icon, shared with the Stanley Studying Section hub
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "NOV21", "OCT20", "JUN19", "JUN18"]
PAPER_NAME = {"01": "9CN0/01 Listening, reading and translation", "02": "9CN0/02 Written response to works and translation", "03": "9CN0/03 Speaking"}
KATEX = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>')


def esc(s):
    return H.escape(s or "", quote=True)


def fmt(s):
    return markup.html(s)


def series_name(s):
    if s.startswith("OCT"):
        return "October 20" + s[3:]
    return {"JUN": "June ", "NOV": "November "}[s[:3]] + "20" + s[3:]


def diff(d, label=True):
    dots = "".join(f'<i class="{"on" if i <= d else ""}"></i>' for i in range(1, 6))
    return f'<span class="diff d{d}" title="Difficulty {d}/5 – {DL[d]} ({DG[d]})">{dots}' + (f" {DL[d]}" if label else "") + "</span>"


def ppills(papers):
    return "".join(f'<span class="ppill p{p}">P{p}</span>' for p in papers)


def page(title, body, depth=0, active="", hero="", extra_head=""):
    r = "../" * depth
    nav = [("index.html", "Topics", "topics"), ("notes.html", "Notes", "notes"), ("past.html", "Past papers", "past"), ("mocks.html", "Mock papers", "mocks"),
           ("builder.html", "Build a paper", "builder"), ("technique.html", "Exam technique", "technique"),
           ("practice.html", "Quick-fire", "practice"), ("search.html", "Search", "search"), ("spec.html", "Specification", "spec")]
    links = "".join(f'<a href="{r}{u}" class="{"on" if k == active else ""}">{t}</a>' for u, t, k in nav)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{FAVICON}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Edexcel A level Chinese</title><link rel="stylesheet" href="{r}style.css">{KATEX}{extra_head}<script src="{r}app.js"></script><script src="{r}automark.js" data-subject="Edexcel A level Chinese" defer></script><script src="/StanleyStudyingSection/account.js" defer></script></head>
<body><header class="top"><div class="wrap"><a class="brand" href="{r}index.html">{LOGO}<span>Edexcel Chinese · 9CN0</span></a>
<nav class="main">{links}<button class="tbtn" id="themebtn" title="Light / dark">◐</button></nav></div></header>
{hero}<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">Revision site for Pearson Edexcel A level Chinese (9CN0). Practice questions, notes, mock papers and mark schemes on this site are original,
written to the Edexcel specification; they are not Pearson material. Real past papers, mark schemes and examiners' reports are © Pearson Education Ltd and are linked for
private revision; the originals are free at <a href="https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/chinese-2017.coursematerials.html">qualifications.pearson.com</a>.
Difficulty ratings are estimates.</div></footer></body></html>"""


def hero(title, sub, crumbs=None, pills=""):
    cr = ('<div class="crumbs">' + " / ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in crumbs) + "</div>") if crumbs else ""
    return f'<section class="hero small"><div class="wrap">{cr}<h1>{title}</h1><p>{sub}</p>{pills}</div></section>'


# ----------------------------------------------------------------------------- figures
def fig_html(f, r):
    if isinstance(f, T):
        head = "".join(f"<th>{fmt(h)}</th>" for h in f.header)
        rows = "".join("<tr>" + "".join(f'<td class="{"blank" if f.blank and not c else ""}">{fmt(c)}</td>' for c in row) + "</tr>" for row in f.rows)
        cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
        return f'<figure>{cap}<table class="dt"><tr>{head}</tr>{rows}</table></figure>'
    rr = figures.render(f)
    cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
    return f'<figure>{cap}<span class="paperbg"><img src="{r}fig/{rr["svg"]}" width="{min(rr["w"], 620)}" alt="graph" loading="lazy"></span></figure>'


def figs_html(figs, r):
    return "".join(fig_html(f, r) for f in figs)


# ----------------------------------------------------------------------------- bank questions
def part_html(p: P, r):
    ext = '<span class="ext" title="Extended response">extended response</span>' if p.ext else ""
    mk = f'<span class="mk">[{p.marks} mark{"s" if p.marks != 1 else ""}]</span>'
    out = f'<div>{mk}{fmt(p.text)}{ext}<span class="pd">{diff(p.d, False)}</span></div>' + figs_html(p.figs, r)
    if p.after:
        out += f"<div>{fmt(p.after)}</div>"
    if p.unit is not None:
        out += f'<div class="ansline calc"><span></span><span>{fmt(p.unit)}</span></div>'
    return out


def lab(n, j=None):
    return f"{n}" + (f" ({chr(96 + j)})" if j is not None else "")


def parts_html(q: Q, r, n=1):
    one = len(q.parts) == 1
    return "".join(f'<div class="part"><div class="lab">{lab(n, None if one else j)}</div><div>{part_html(p, r)}</div></div>' for j, p in enumerate(q.parts, 1))


def ms_part(label, p: P):
    from .model import split_levels
    levels, content, other = split_levels(p.ms)
    if levels:
        lv_rows = "".join(f'<div class="lvl"><b>Level {n} ({lo}–{hi})</b> {fmt(t)}</div>' for n, lo, hi, t in levels)
        cont = "".join(f'<div class="pt"><span class="tk">AO{ao}</span><span>{fmt(t)}</span></div>' for ao, t in content)
        cells = f'<div class="anyn">Marked by levels: choose the level that best fits the whole answer, then the mark within it.</div>{lv_rows}'
        if cont:
            cells += f'<div class="anyn" style="margin-top:6px">Possible content:</div>{cont}'
        g = "".join(f"<div>{fmt(x)}</div>" for x in other)
        return f'<tr><td class="ql">{label}</td><td>{cells}</td><td class="mk">{p.marks}</td><td class="guide">{g}</td></tr>'
    pts, guide = split_ms(p.ms)
    cells = []
    if p.answer:
        cells.append(f'<div class="anyn">Correct answer: {fmt(p.answer)} → {p.marks} mark{"s" if p.marks > 1 else ""}</div>')
        pts = pts[1:] if p.marks > 1 else []
        if pts:
            cells.append('<div class="anyn">Otherwise, credit working:</div>')
    elif len(pts) > p.marks and not graded(p):
        cells.append(f'<div class="anyn">Any {p.marks} from:</div>')
    cells += [f'<div class="pt"><span class="tk">✓</span><span>{fmt(s)}</span></div>' for s in pts]
    g = "".join(f"<div>{fmt(x)}</div>" for x in guide)
    return f'<tr><td class="ql">{label}</td><td>{"".join(cells)}</td><td class="mk">{mark_label(p)}</td><td class="guide">{g}</td></tr>'


def ms_html(q: Q, n=1):
    rows = "".join(ms_part(lab(n, None if len(q.parts) == 1 else j), p) for j, p in enumerate(q.parts, 1))
    return (f'<details class="ms"><summary>Mark scheme</summary><table class="mst"><tr><th>Question</th><th>Answers (click a point to tick it)</th>'
            f'<th>Mark</th><th>Comments</th></tr>{rows}<tr><td></td><td><b>Total</b></td><td class="mk">{q.marks}</td><td></td></tr></table></details>')


def qtypes(q: Q):
    ty = {"structured"}
    if any(p.unit is not None or p.answer for p in q.parts):
        ty.add("calc")
    if q.ext_marks:
        ty.add("ext")
    if q.kind:
        ty.add(q.kind)
    return " ".join(sorted(ty))


def question_html(q: Q, label, r, n=None, exam=False, link=True):
    topics = [q.topic] + q.also
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in topics) if link else ""
    st = ('<span class="stbtns"><button data-v="1" title="Needs more work">Needs work</button><button data-v="2" title="I can do this">Secure</button></span>'
          if not exam else "")
    title = f" – {esc(q.title)}" if q.title else ""
    kind = ' <span class="ext">Practical / data analysis</span>' if q.kind == "prac" else ""
    intro = f"<div>{fmt(q.intro)}</div>" if q.intro else ""
    if q.audio:
        intro = (f'<div class="listen"><button class="btn sm say" data-say="{esc(q.audio)}">▶ 听 Listen</button> '
                 '<button class="btn ghost sm stop">■ Stop</button> <label class="small">Speed <select class="rate"><option value="0.8">slow</option>'
                 '<option value="0.95" selected>normal</option><option value="1.1">fast</option></select></label>'
                 f'<details class="tr"><summary>Transcript (after answering)</summary><p>{fmt(q.audio)}</p></details></div>') + intro
    num = n or 1
    markin = f'<div class="markin">Marks awarded <input type="number" min="0" max="{q.marks}" data-q="{esc(q.id)}"> / {q.marks}</div>' if exam else ""
    return (f'<article class="q" id="{esc(q.id)}" data-id="{esc(q.id)}" data-d="{q.d}" data-ty="{qtypes(q)}">'
            f'<div class="qh"><div><span class="num">{label}{title}</span>{kind} <span class="meta">{q.marks} marks · {esc(q.id)}</span></div>'
            f'<div class="right">{diff(q.d)}{st}</div></div>{tags and f"<div>{tags}</div>"}{intro}{figs_html(q.figs, r)}'
            f'{parts_html(q, r, num)}{ms_html(q, num)}{markin}</article>')


def mcq_html(m: M, label, r, exam=False):
    opts = "".join(f'<button class="opt" data-l="{L}"><b>{L}</b><span>{fmt(o)}</span></button>' for L, o in zip("ABCD", m.options))
    st = "" if exam else '<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span>'
    return (f'<article class="q mcq" id="{esc(m.id)}" data-id="{esc(m.id)}" data-d="{m.d}" data-ans="{m.answer}" data-ty="mcq">'
            f'<div class="qh"><div><span class="num">{label}</span> <span class="meta">1 mark · {esc(m.id)}</span></div>'
            f'<div class="right">{diff(m.d)}{st}</div></div>'
            f'<div>{fmt(m.stem)}</div>{figs_html(m.figs, r)}<div class="opts">{opts}</div><div class="fb"><b>Answer: {m.answer}.</b> {fmt(m.why)}</div></article>')


# ----------------------------------------------------------------------------- real Pearson questions
def _doc(r, n):
    """Link to an official PDF: copied ones live in official/, old-specification ones link to their source."""
    return n if str(n).startswith("http") else f"{r}official/{n}"


def past_label(it):
    if it.get("legacy"):
        return it["legacy"]
    opt = f" · Topic: {it['option']}" if it.get("option") else ""
    return f"{series_name(it['series'])} · {PAPER_NAME[it['paper']]}{opt} · Question {it['q']}"


def past_html(it, r, show_topics=True):
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in it["topics"]) if show_topics else ""
    parts = ""
    pt = [(s["part"], s.get("topic")) for s in it["subs"] if s.get("part") is not None]
    if pt and show_topics:
        parts = '<div class="partlist">' + " · ".join(f"{it['q']:02d}.{p} {BY_SLUG[t]['code'] if t else '–'}" for p, t in pt) + "</div>"
    ms_link = f'<a class="btn ghost sm" href="{_doc(r, it["ms"])}#page={it.get("ms_page") or 1}" target="_blank">MS PDF p.{it.get("ms_page") or 1}</a>' if it.get("ms") else ""
    er_link = f'<a class="btn ghost sm" href="{r}official/{it["er"]}" target="_blank">Examiners\' report</a>' if it.get("er") else ""
    if it.get("key"):
        msb = '<button class="btn sm showms-btn">Show answer</button>'
        msimg = f'<div class="msimg keyans">Answer: <b>{it["key"]}</b> (1 mark)</div>'
    else:
        msb = '<button class="btn sm showms-btn">Mark scheme</button>' if it.get("ms_img") else ""
        msimg = f'<div class="msimg crop"><img data-src="{r}past/{it["ms_img"]}" alt="mark scheme"></div>' if it.get("ms_img") else ""
    img = f'<div class="crop"><img src="{r}past/{it["img"]}" alt="{esc(past_label(it))}" loading="lazy"></div>' if it.get("img") else ""
    kind = ' <span class="ext">multiple choice</span>' if it.get("key") else ""
    if it["id"].startswith("01-") and it["q"] <= 3:      # a listening question makes no sense without its recording
        rec = f'<a href="{AUDIO[it["series"]]}" target="_blank">Play the recording (MP3, Pearson)</a>' if it["series"] in AUDIO else "No recording could be found for this paper"
        tr = ("" if it["series"] in NO_TRANSCRIPT else " · the transcript is under the mark scheme") if it.get("ms_img") else ""
        img = f'<p class="small"><b>Listening question.</b> {rec}{tr}.</p>' + img
    return (f'<article class="q past" id="{esc(it["id"])}" data-id="{esc(it["id"])}" data-d="{it["diff"]}" data-ty="past{" mcq" if it.get("key") else ""}">'
            f'<div class="qh"><div><span class="num">{esc(past_label(it))}</span>{kind} <span class="meta">{it["marks"]} mark{"s" if it["marks"] != 1 else ""}</span></div>'
            f'<div class="right">{diff(it["diff"])}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'{tags and f"<div>{tags}</div>"}{parts}{img}<div class="acts">{msb}'
            f'<a class="btn ghost sm" href="{_doc(r, it["qp"])}#page={it["page"]}" target="_blank">Question paper p.{it["page"]}</a>{ms_link}{er_link}</div>{msimg}</article>')


# ----------------------------------------------------------------------------- shared bits
def filters(scope, types=True):
    ds = "".join(f'<label><input type="checkbox" name="d" value="{d}" checked>{diff(d, False)} {DL[d]}</label>' for d in range(1, 6))
    ty = ('<select name="ty"><option value="">All types</option><option value="calc">Calculations</option><option value="ext">Extended response</option>'
          '<option value="prac">Practical / data analysis</option><option value="mcq">Multiple choice</option></select>') if types else ""
    return (f'<div class="filters" data-scope="{scope}"><div class="grp"><b>Difficulty</b>{ds}</div><div class="grp">{ty}'
            '<select name="st"><option value="">Any status</option><option value="0">Not tried</option><option value="1">Needs work</option><option value="2">Secure</option></select>'
            '<input type="search" placeholder="Filter by keyword"> <span class="count muted small"></span></div></div>')


def notes_html(n: Note):
    if not n:
        return '<p class="muted">Notes for this topic are being written.</p>'
    out = '<div class="notes">'
    for head, bullets in n.sections:
        out += f"<h3>{fmt(head)}</h3><ul>" + "".join(f"<li>{fmt(b)}</li>" for b in bullets) + "</ul>"
    if n.keys:
        out += '<h3>Key equations and terms</h3><div class="keys">' + "".join(f"<div><b>{fmt(k)}</b>{fmt(v)}</div>" for k, v in n.keys) + "</div>"
    for qtext, steps in n.examples:
        out += (f'<div class="worked"><div class="wq"><b>Worked example.</b> {fmt(qtext)}</div><details><summary>Solution</summary><ol>'
                + "".join(f"<li>{fmt(s)}</li>" for s in steps) + "</ol></details></div>")
    if n.mistakes:
        out += '<div class="mist"><b>Where marks are lost</b><ul>' + "".join(f"<li>{fmt(x)}</li>" for x in n.mistakes) + "</ul></div>"
    return out + "</div>"


# ----------------------------------------------------------------------------- pages
def topic_page(t, qs, ms, past, note, pdfs):
    r = "../"
    pills = "".join(f'<span class="pill">Paper {p}</span>' for p in t["papers"])
    hero_ = hero(f'{t["code"]} {esc(t["name"])}', esc(t["section"]), [(r + "index.html", "Topics")], pills)
    ids = [q.id for q in qs] + [m.id for m in ms] + [it["id"] for it in past]
    spec = f'<div class="card mod mod-{t["module"]}"><b>What the specification requires</b><p style="margin:6px 0 0">{fmt(t["summary"])}</p></div>'
    dl = ('<p class="small" style="margin-top:12px">Printable: ' + " · ".join(f'<a href="{r}{u}">{esc(nm)}</a>' for nm, u in pdfs) + " · " if pdfs else '<p class="small" style="margin-top:12px">')
    dl += f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>'
    prog = f'<div data-ids="{" ".join(ids)}" style="margin-top:8px"><span class="prog small muted"></span><div class="bar"><i></i></div></div>'
    tabs = (f'<div class="tabs"><button data-p="tn" class="on">Notes</button><button data-p="tq">Practice questions<span class="n">{len(qs)}</span></button>'
            f'<button data-p="tm">Quick checks<span class="n">{len(ms)}</span></button>'
            f'<button data-p="tp">Real Pearson questions<span class="n">{len(past)}</span></button></div>')
    p1 = filters("tq") + "".join(question_html(q, f"Question {i}", r) for i, q in enumerate(qs, 1)) if qs else '<p class="muted">No practice questions yet.</p>'
    p2 = filters("tm", types=False) + "".join(mcq_html(m, f"Check {i}", r) for i, m in enumerate(ms, 1)) if ms else '<p class="muted">No multiple-choice questions yet.</p>'
    p3 = (filters("tp", types=True) + '<p class="small muted">Every Pearson 9CN0 question on this topic (June 2019 to June 2025), newest first. '
          'Listening questions need the recording: each paper\'s audio is linked on the Past papers page. '
          'Difficulty comes from the examiners\' reports and the demand of the question.</p>' + "".join(past_html(it, r) for it in past)) \
        if past else '<p class="muted">No Pearson question in the papers indexed has its main focus here.</p>'
    body = (spec + dl + prog + tabs + f'<div class="panel on" id="tn">{notes_html(note)}</div><div class="panel" id="tq">{p1}</div>'
            f'<div class="panel" id="tm">{p2}</div><div class="panel" id="tp">{p3}</div>')
    return page(f'{t["code"]} {t["name"]}', body, 1, "topics", hero_)


def index_page(counts, per_topic):
    hero_ = ('<section class="hero"><div class="wrap"><h1>Edexcel A level Chinese</h1>'
             '<p>Everything the 9CN0 specification asks for – the four themes and their eight sub-themes, translation both ways, all eight set works '
             '(four literary texts and four films) and the speaking test – with revision notes and vocabulary, listening practice read aloud in a Mandarin voice, '
             'reading passages, translations with section-by-section mark schemes, essay titles with Pearson-style grids, speaking stimulus cards, '
             'every real Pearson question sorted by topic, and mock papers built to the structure of each paper. Every question carries a 1–5 difficulty rating.</p>'
             f'<span class="pill">{counts["q"]} practice questions</span><span class="pill">{counts["m"]} quick checks</span>'
             f'<span class="pill">{counts["past"]} real Pearson questions</span>' + (f'<span class="pill">{counts["old"]} old-spec questions</span>' if counts.get("old") else '') + f'<span class="pill">{counts["mocks"]} mock papers</span></div></section>')
    cards = []
    for p, info in PAPERS.items():
        cards.append(f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]} · {esc(info["long"])}</h3>'
                     f'<p>{info["marks"]} marks · {info["time"]}<br><span class="small">{esc(info["layout"])}</span></p><a class="btn sm" href="mocks.html#p{p}">Mock papers</a> '
                     f'<a class="btn ghost sm" href="past.html#p{p}">Past papers</a></div>')
    body = f'<div class="grid g3">{"".join(cards)}</div>'
    body += ('<p class="note" style="margin-top:10px">All three papers are compulsory: Paper 1 is 40% of the A level, Papers 2 and 3 30% each. '
             'On Paper 2 you write about two works you have studied – two literary texts, or one literary text and one film. No dictionaries in any paper.</p>')
    body += ('<div class="note" style="margin-top:16px"><b>Difficulty ratings</b>: ' + " · ".join(f"{diff(d)} ≈ {DG[d]}" for d in range(1, 6)) +
             '. Practice questions are rated part by part when written; real Pearson questions are rated from the examiners\' reports.</div>')
    group = None
    for sec in SECTIONS:
        if sec["group"] != group:
            group = sec["group"]
            sub_ = {"Themes": "Papers 1 and 3 – the four themes", "Skills": "translation, grammar and speaking",
                    "Set works": "Paper 2 – study two works (two texts, or a text and a film)"}[group]
            body += f'<h2 class="sec">{esc(group)} – {esc(sub_)}</h2>'
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = []
        for t in ts:
            c = per_topic[t["slug"]]
            rows.append(f'<a class="trow mod-{sec["n"]}" href="topic/{t["slug"]}.html" data-ids="{" ".join(c["ids"])}"><span class="code">{t["code"]}</span>'
                        f'<div style="flex:1"><div class="nm">{esc(t["name"])}</div><div class="meta">{c["q"]} questions · {c["m"]} checks · {c["past"]} Pearson'
                        f'{" · notes" if c["notes"] else ""} <span class="prog"></span></div><div class="bar"><i></i></div></div></a>')
        tag = sec["letter"]
        body += (f'<div class="modhead mod-{sec["n"]}"><span class="tag">{esc(tag)}</span><h2>{esc(sec["name"])}</h2>'
                 f'<span class="pp">{ppills(sec["papers"])}</span></div><div class="tlist">{"".join(rows)}</div>')
    return page("Topics", body, 0, "topics", hero_)


PAST_ROWS = {1: [("01", "")], 2: [("02", "")], 3: [("03", "")]}
NO_TRANSCRIPT = ("NOV21",)      # series whose mark scheme has no listening transcript
AUDIO = {}       # series -> Pearson MP3 URL (build.py fills it from official-papers/manifest.json)


def past_page(counts_series, files):
    hero_ = hero("Real Pearson past papers", "Every public 9CN0 paper from June 2019 to June 2025 (Paper 1 and 2 in simplified characters) with mark schemes, examiners' reports and the Paper 1 recordings. "
                 "Open a paper question by question to see each question's topics, difficulty and mark scheme.")
    body = ""
    for p in (1, 2, 3):
        body += f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} · {esc(PAPERS[p]["long"])}</h2>'
        for code, label in PAST_ROWS[p]:
            rows = []
            for s in SERIES_ORDER:
                fs = files.get((code, s), {})
                if not fs:
                    continue
                links = " · ".join(f'<a href="official/{fs[k]}" target="_blank">{n}</a>' for k, n in (
                    ("QP", "Question paper"), ("CB", "Candidate stimulus booklet"), ("TB", "Teacher-examiner booklet"), ("TR", "Listening transcript"),
                    ("MS", "Mark scheme" if code != "03" else "Indicative content"), ("ER", "Examiners' report")) if k in fs)
                if code == "01" and s in AUDIO:
                    links += f' · <a href="{AUDIO[s]}" target="_blank">Recording (MP3, Pearson)</a>'
                n = counts_series.get((code, s), 0)
                br = f'<a href="paper/{code}-{s}.html">By question ({n} questions)</a>' if n else '<span class="muted small">speaking – no question paper</span>'
                rows.append(f'<tr><td><b>{series_name(s)}</b></td><td>{links}</td><td>{br}</td></tr>')
            if label:
                body += f'<h3 style="margin:14px 0 6px">{esc(label)}</h3>'
            body += f'<table class="list"><tr><th>Series</th><th>Documents</th><th>Browse</th></tr>{"".join(rows)}</table>'
    body += ('<p class="note" style="margin-top:18px">The 2020 and 2021 papers were sat in October/November. Speaking stimulus cards are confidential: '
             'Pearson has released the June 2018, 2019 and 2022 booklets, and the indicative content for every year. The recordings are linked from Pearson\'s site '
             '(they are large MP3 files). June 2026 papers are still behind Pearson\'s secure login.</p>')
    return page("Past papers", body, 0, "past", hero_)


def paper_page(items, code, s):
    r = "../"
    title = f"{series_name(s)} · {PAPER_NAME[code]}"
    hero_ = hero(title, "Question by question, with topics, difficulty and mark schemes.", [(r + "past.html", "Past papers")])
    tot = sum(it["marks"] for it in items)
    body = f'<p class="muted">{len(items)} questions · {tot} marks</p>' + filters("pp", True) + '<div id="pp">' + "".join(past_html(it, r) for it in items) + "</div>"
    return page(title, body, 1, "past", hero_)


def mocks_page(mocks):
    hero_ = hero("Mock papers", "Practice papers built to the 9CN0 structure. Paper 1 (80 marks, 2 hours): listening read aloud by your browser's Mandarin voice, "
                 "reading and a translation into English. Paper 2 (120 marks, 2 h 40): a translation into Chinese and one essay title for every set "
                 "work – write two essays. Paper 3 (72 marks): a stimulus card for Task 1 and research prompts for Task 2.")
    body = ""
    for p in (1, 2, 3):
        rows = []
        for mk in [m for m in mocks if m["paper"] == p]:
            rows.append(f'<tr><td><b>Set {mk["n"]:02d}</b></td><td><a href="mock/{mk["id"]}.html">Sit online</a></td>'
                        f'<td><a href="pdf/mock/{mk["id"]}-QP.pdf">Question paper</a> · <a href="pdf/mock/{mk["id"]}-MS.pdf">Mark scheme</a></td>'
                        f'<td>{diff(mk["d"])}</td><td class="small muted">{len(mk["questions"])} questions · {mk["marks"]} marks</td>'
                        f'<td class="small" data-score="{mk["id"]}"></td></tr>')
        if not rows:
            rows = ['<tr><td colspan="6" class="muted">The question bank cannot fill this paper yet.</td></tr>']
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} · {esc(PAPERS[p]["long"])}</h2>'
                 f'<table class="list"><tr><th>Set</th><th>Online</th><th>PDF</th><th>Difficulty</th><th>Contents</th><th>Your score</th></tr>{"".join(rows)}</table>')
    body += """<script>document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('[data-score]').forEach(td=>{const s=LS.get('score:'+td.dataset.score,null);if(s!==null)td.textContent=s+' marks'}))</script>"""
    return page("Mock papers", body, 0, "mocks", hero_)


def mock_page(mk):
    r = "../"
    p = mk["paper"]
    info = PAPERS[p]
    opt = ""
    hero_ = hero(f'Paper {p} · Set {mk["n"]:02d}', f'{info["code"]} · {esc(info["long"])}{esc(opt)} · {info["marks"]} marks · {info["time"]}', [(r + "mocks.html", "Mock papers")])
    bar = (f'<div class="timer"><span class="clock" id="clock"></span><span><button class="btn sm" id="go">Start</button> '
           f'<button class="btn ghost sm" id="reset">Reset</button></span><span class="score" id="score"></span>'
           f'<span><a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-QP.pdf">PDF</a> <a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-MS.pdf">MS PDF</a></span></div>')
    how = {1: "Answer every question. Press ▶ 听 Listen to hear each listening passage as often as you like (the voice comes from your browser; "
              "Chrome, Edge and Firefox all have Mandarin voices). Answer in Chinese in Sections A and B (simplified or traditional characters), in English in Section C.",
           2: "Answer Question 1, then TWO essays: two works from Section B, or one from Section B and one from Section C (never two films)."
              " Write 250–350 Chinese characters per essay.",
           3: "Task 1: 5 minutes to prepare the card (notes on one side of A4), then 6–7 minutes' discussion. Task 2: a 2-minute presentation of your "
              "research and 9–10 minutes' discussion. Record yourself or practise with a partner."}[p]
    body = bar + (f'<p class="muted" style="text-align:center;margin-top:14px">{how} No dictionary. '
                  'Open each mark scheme when you finish and enter your marks.</p>')
    heads = dict((i, h) for h, i in mk.get("sections", []))
    n = 1
    for i, q in enumerate(mk["questions"]):
        if i in heads:
            body += f'<p class="sechead">{esc(heads[i])}</p>'
        body += question_html(q, f"Question {n:02d}", r, n=n, exam=True)
        n += 1
    if mk["mcqs"]:
        body += '<p class="sechead">Section B</p><p class="muted" style="text-align:center">Choose one answer for each question, then mark the section.</p>'
        for m in mk["mcqs"]:
            body += mcq_html(m, f"Question {n:02d}", r, exam=True)
            n += 1
        body += '<p style="text-align:center"><button class="btn" id="revealmcq">Mark Section B</button></p>'
    else:
        body += '<p style="display:none"><button id="revealmcq"></button></p>'
    body += '<p class="sechead">END OF QUESTIONS</p>'
    return page(f'Paper {p} Set {mk["n"]:02d}', f'<div class="exam" data-id="{mk["id"]}" data-secs="{info["minutes"] * 60}" data-total="{info["marks"]}">{body}</div>',
                1, "mocks", hero_)


def technique_page():
    hero_ = hero("Exam technique", "How the 9CN0 papers are marked and how to reach the top band.")
    cw = [("Listening (Paper 1A, 30 marks)", "Short answers in Chinese; you control the recording (Mandarin or Cantonese). Answer only what is asked – extra wrong "
           "detail can cancel a right one. '写出两点' means two separate points. Multiple choice: tick only the number of boxes asked for."),
          ("Reading (Paper 1B, 30 marks)", "Locate, then answer in your own Chinese: short phrases are fine and you may use words from the text, but must not copy "
           "whole sections. Answers in simplified or traditional characters both score."),
          ("Translation into English (Paper 1C, 20 marks)", "One mark per section of language: every word must be rendered, tenses implied by 了/过/已经/将 kept, "
           "natural English. Leave no gaps – a sensible guess can still score."),
          ("Translation into Chinese (Paper 2A, 20 marks)", "Points-based: characters, measure words and word order must be correct. A wrong character that "
           "changes the meaning loses the mark; a missing stroke that leaves the character recognisable is tolerated."),
          ("Essays (Paper 2B/C, 2 × 50 marks)", "Critical and analytical response 20 (AO4) + range of language 20 + accuracy 10 (AO3). Answer the question set, "
           "argue and evaluate with precise evidence from the work, use literary/cinematic terms (象征, 对比, 细节描写, 镜头, 场景), write 250–350 characters."),
          ("Speaking Task 1 (30 marks)", "Read the statement on the card, give and justify your opinion, answer the printed questions, then discuss the wider "
           "sub-theme. Give facts, figures and examples about China or the Chinese-speaking world, and ask the examiner for their view."),
          ("Speaking Task 2 – IRP (42 marks)", "A 2-minute presentation on your research, summarising at least two written sources, then follow-up questions and a "
           "wider discussion. Marked for the presentation (AO2), knowledge (AO4), language (AO3) and interaction.")]
    body = '<div class="card"><h3>Assessment objectives</h3><ul><li><b>AO1</b> – understand and respond in speech to spoken language, including face-to-face interaction.</li>' \
           '<li><b>AO2</b> – understand and respond in speech and writing to written language from authentic sources.</li>' \
           '<li><b>AO3</b> – manipulate the language accurately, in spoken and written forms, using a range of lexis and structure.</li>' \
           '<li><b>AO4</b> – show knowledge and understanding of, and respond critically and analytically to, different aspects of the culture and society of the Chinese-speaking world.</li></ul></div>'
    body += '<h2 class="sec">Question types</h2><table class="list">' + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in cw) + "</table>"
    body += ('<h2 class="sec">Complex language that the grids reward</h2><div class="card"><ul>'
             '<li>Complements: result (<i>听懂、找到</i>), direction (<i>走进来、拿出去</i>), degree (<i>好得很、累死了</i>) and potential (<i>看得懂、买不到</i>).</li>'
             '<li><i>把</i> and <i>被</i> sentences; <i>是…的</i> for emphasis; comparisons (<i>比、没有…那么、越来越、越…越…</i>).</li>'
             '<li>Conjunction pairs for argument: <i>虽然…但是、不但…而且、即使…也、只要…就、只有…才、既…又、与其…不如</i>.</li>'
             '<li>Linking and evaluating: <i>首先、其次、此外、总而言之、由此可见、换句话说、一方面…另一方面</i>; four-character expressions (<i>成语</i>) used accurately.</li></ul>'
             '<p>Common errors examiners list every year: <i>的/得/地</i> confused; wrong or missing measure words; <i>了</i> overused; homophone characters '
             '(<i>在/再、做/作、以/已、象/像</i>); English word order for time and place phrases (time and place go before the verb).</p></div>')
    return page("Exam technique", body, 0, "technique", hero_)


def spec_page(per_topic):
    hero_ = hero("Specification", 'Pearson Edexcel A level Chinese (9CN0). The full specification is on <a style="color:#fff" href="https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/chinese-2017.html" target="_blank">Pearson\'s site</a>.')
    wt = {1: "40%", 2: "30%", 3: "30%"}
    body = ('<div class="grid g3">' + "".join(
        f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]}</h3><p>{esc(info["long"])}<br>{info["marks"]} marks · '
        f'{info["time"]} · {wt[p]} of A level<br><span class="small">{esc(info["layout"])}</span></p></div>' for p, info in PAPERS.items()) + "</div>")
    body += ('<p class="note" style="margin-top:14px">All four themes are set in China and the wider Chinese-speaking world; Theme 4 looks at China since the 1978 reforms. Every paper prints each text in traditional and in simplified characters, and you may answer in either. '
             'See <a href="technique.html">Exam technique</a>.</p>')
    for sec in SECTIONS:
        rows = "".join(f'<tr><td><a href="topic/{t["slug"]}.html">{t["code"]}</a></td><td><b>{esc(t["name"])}</b><div class="small muted">{fmt(t["summary"])}</div></td>'
                       f'<td class="small">{per_topic[t["slug"]]["q"]} Q · {per_topic[t["slug"]]["m"]} checks · {per_topic[t["slug"]]["past"]} Pearson</td></tr>'
                       for t in TOPICS if t["module"] == sec["n"])
        body += (f'<div class="modhead mod-{sec["n"]}"><span class="tag">{esc(sec["short"])}</span><h2>{esc(sec["name"])}</h2><span class="pp">{ppills(sec["papers"])}</span></div>'
                 f'<table class="list">{rows}</table>')
    return page("Specification", body, 0, "spec", hero_)


def practice_page():
    hero_ = hero("Quick-fire practice", "One random question at a time from the whole bank – practice questions, quick checks and real Pearson questions. "
                 "Questions you mark <i>Needs work</i> come up three times as often; secure ones rarely. Keys: N or space for the next question.")
    topts = "".join(f'<option value="{t["slug"]}">{t["code"]} {esc(t["name"])}</option>' for t in TOPICS)
    body = (f'<div class="filters"><select id="fpaper"><option value="">All papers</option><option value="1">Paper 1</option><option value="2">Paper 2</option><option value="3">Paper 3</option></select>'
            f'<select id="ftopic"><option value="">All topics</option>{topts}</select><select id="fsrc"><option value="">All sources</option><option value="q">Practice questions</option>'
            f'<option value="m">Quick checks</option><option value="past">Real Pearson questions</option></select><select id="fdiff"><option value="">Any difficulty</option>'
            + "".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6)) +
            '</select><button class="btn sm" id="qfnext">Next question</button><span class="muted small" id="qfn"></span></div><div id="qf"></div>')
    return page("Quick-fire", body, 0, "practice", hero_, '<script src="data.js"></script>')


def search_page():
    hero_ = hero("Search", "Search every practice question, quick check and real Pearson question by words in the question.")
    body = '<input type="search" id="srch" placeholder="e.g. first past the post, Burke, Supreme Court, filibuster, realism" style="width:100%;font-size:1.1rem"><div id="res" style="display:grid;gap:8px;margin-top:12px"></div>'
    return page("Search", body, 0, "search", hero_, '<script src="data.js"></script>')


def builder_page(per_topic):
    hero_ = hero("Build your own paper", "Pick any topics – a whole section such as 3.7 Fields, or single topics from anywhere – choose how many marks, "
                 "and get a paper that adds up exactly. Section A uses real Pearson questions; Section B uses questions written for this site. "
                 "Every paper has a link, so you can come back to the same one or share it.")
    secs = ""
    for sec in SECTIONS:
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = "".join(f'<label class="bt"><input type="checkbox" name="t" value="{t["slug"]}"><span class="code">{t["code"]}</span> {esc(t["name"])}'
                       f'<span class="muted small"> · {per_topic[t["slug"]]["past"]} Pearson · {per_topic[t["slug"]]["q"]} ours</span></label>' for t in ts)
        secs += (f'<details class="bsec mod-{sec["n"]}"><summary><label onclick="event.stopPropagation()"><input type="checkbox" class="secall" data-sec="{sec["n"]}">'
                 f' <b>{esc(sec["name"])}</b></label> <span class="muted small">({len(ts)} topics · {ppills(sec["papers"])})</span></summary>'
                 f'<div class="btopics" data-sec="{sec["n"]}">{rows}</div></details>')
    form = f"""<div class="card builder" id="bform">
<h3>1. Topics</h3><p class="small muted">Tick a section to take all of it, or open it to choose single topics. You can mix topics from different sections and papers.</p>
<div class="bsecs">{secs}</div>
<div class="small" id="bsel" style="margin-top:6px"></div>
<h3 style="margin-top:16px">2. Size and mix</h3>
<div class="brow"><label>Total marks <input type="number" id="btotal" min="5" max="250" value="60"></label>
<label>Split <select id="bsplit"><option value="0.5">Half real Pearson, half generated</option><option value="0.67">Two thirds real Pearson</option>
<option value="0.33">One third real Pearson</option><option value="1">Real Pearson questions only</option><option value="0">Generated questions only</option></select></label>
<span class="small muted" id="bsplitout"></span></div>
<div class="brow"><label>Difficulty from <select id="bdmin">{"".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label>
<label>to <select id="bdmax">{"".join(f'<option value="{d}"{" selected" if d == 5 else ""}>{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label></div>
<div class="brow"><label><input type="checkbox" id="bstrict" checked> Real questions must be mostly on my topics (at least half their marks)</label></div>
<div class="brow"><label>Old-specification questions <select id="bold"><option value="1">Current papers first, old ones fill the gaps</option><option value="2">Mix old and current papers freely</option><option value="0">Leave old-specification questions out</option><option value="3">Old-specification questions only</option></select></label></div>
<div class="brow"><label><input type="checkbox" id="bsecure"> Leave out questions I have marked <i>Secure</i></label>
<label><input type="checkbox" id="bfresh"> Prefer questions I have not tried yet</label></div>
<div class="brow"><button class="btn" id="bgo">Build my paper</button><span class="small muted" id="bpool"></span></div>
</div>
<div id="bpaper"></div>"""
    return page("Build a paper", form, 0, "builder", hero_, '<script src="data.js"></script>')


def data_js(items):
    return "window.QDATA=" + json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":")) + ";"


# ----------------------------------------------------------------------------- notes section
def notes_index_page(notes):
    """Top-level Notes section: every topic that has notes, grouped under the specification's own headings."""
    hero_ = hero("Revision notes", "Exam-focused notes for every topic in the specification: the content you need, how to word it for the marks, "
                 "key terms, worked examples and where marks are lost.", None, f'<span class="pill">{len(notes)} topics</span>')
    body, cur = "", None
    for t in TOPICS:
        n = notes.get(t["slug"])
        if not n:
            continue
        if t["section"] != cur:
            if cur is not None:
                body += "</div>"
            cur = t["section"]
            body += f'<h2 class="nsec">{esc(cur)}</h2><div class="notes-grid">'
        extra = len(getattr(n, "examples", []) or [])
        meta = f'{len(n.sections)} sections' + (f' · {extra} worked example{"s" if extra != 1 else ""}' if extra else "") + (f' · {len(n.keys)} key terms' if n.keys else "")
        body += f'<a class="ncard" href="notes/{t["slug"]}.html"><b>{esc(t["code"])} {esc(t["name"])}</b><span>{meta}</span></a>'
    if cur is not None:
        body += "</div>"
    return page("Revision notes", body, 0, "notes", hero_)


def notes_topic_page(t, note):
    r = "../"
    hero_ = hero(f'{esc(t["code"])} {esc(t["name"])}', "Revision notes · " + esc(t["section"]), [(r + "index.html", "Topics"), (r + "notes.html", "Notes")])
    toc = '<div class="ntoc"><b>Contents:</b> ' + " ".join(f'<a href="#n{i}">{fmt(h)}</a>' for i, (h, _) in enumerate(note.sections, 1)) + "</div>"
    html_ = notes_html(note)
    i = [0]
    def anchor(m):
        i[0] += 1
        return f'<h3 id="n{i[0]}">' if i[0] <= len(note.sections) else m.group(0)
    html_ = re.sub(r"<h3>", anchor, html_)
    links = (f'<p class="small nlinks"><a href="{r}topic/{t["slug"]}.html">Practice questions on this topic</a> · '
             f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>')
    return page(f'Notes: {t["name"]}', links + toc + html_, 1, "notes", hero_)
