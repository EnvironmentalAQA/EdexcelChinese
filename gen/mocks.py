"""Assemble mock papers to the 9CN0 structure:
  Paper 1 (80 marks, 2 h): Section A listening questions totalling exactly 30 · Section B reading totalling 30 · Section C one translation
          into English (20).
  Paper 2 (120 marks, 2 h 40): Section A one translation into Chinese (20) · Section B one question per literary text and Section C one per
          film, one title each at 50 marks - candidates write two essays.
  Paper 3 (72 marks): Task 1 one stimulus card (30) · Task 2 research-project prompts (42).
Bank questions carry their kind: "listen", "read", "trans_en", "trans_cn", "essay" (topic = the work), "card", "irp".  Least-used first; reproducible."""
import random
from collections import Counter
from dataclasses import replace
from bank.topics import BY_SLUG, PAPERS, LIT, FILMS, WORK_TITLE
from gen.model import Q

CODES = []


def sec(q):
    return BY_SLUG[q.topic]["module"]


PAPER_OF_KIND = {"listen": 1, "read": 1, "trans_en": 1, "trans_cn": 2, "essay": 2, "card": 3, "irp": 3}


def eligible(q, paper):
    return PAPER_OF_KIND.get(q.kind) == paper


def ranked(pool, rng, used):
    c = pool[:]
    rng.shuffle(c)
    c.sort(key=lambda q: used[q.id] + rng.random() * 0.6)
    return c


def exact(pool, target, rng, used, max_n=6):
    """Least-used questions whose marks add up to exactly `target`, preferring different topics."""
    c = ranked(pool, rng, used)
    best = None

    def dfs(i, chosen, tot):
        nonlocal best
        if best:
            return
        if tot == target:
            if len({q.topic for q in chosen}) == len(chosen) or len({q.topic for q in pool}) < len(chosen):
                best = chosen[:]
            return
        if tot > target or i >= len(c) or len(chosen) >= max_n:
            return
        for j in range(i, len(c)):
            q = c[j]
            if tot + q.marks <= target:
                chosen.append(q)
                dfs(j + 1, chosen, tot + q.marks)
                chosen.pop()
                if best:
                    return

    dfs(0, [], 0)
    if not best:            # allow repeated topics
        pool2 = c

        def dfs2(i, chosen, tot):
            nonlocal best
            if best or tot > target or len(chosen) > max_n:
                return
            if tot == target:
                best = chosen[:]
                return
            for j in range(i, len(pool2)):
                chosen.append(pool2[j])
                dfs2(j + 1, chosen, tot + pool2[j].marks)
                chosen.pop()
                if best:
                    return
        dfs2(0, [], 0)
    return best


def renumber(q, qid):
    return replace(q, id=qid, parts=[replace(p) for p in q.parts])


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    pool = [q for q in questions if sec(q) in PAPERS[paper]["sections"]]
    qs, sections, ok = [], [], True

    def add(q, k):
        used[q.id] += 1
        qs.append(renumber(q, f"P{paper}-{n:02d}-Q{k}"))

    if paper == 1:
        for head, kind in (("SECTION A · Listening – answer ALL questions", "listen"), ("SECTION B · Reading – answer ALL questions", "read")):
            pick = exact([q for q in pool if q.kind == kind], 30, rng, used)
            if not pick:
                ok = False
                continue
            sections.append((head, len(qs)))
            for q in pick:
                add(q, len(qs) + 1)
        tr = ranked([q for q in pool if q.kind == "trans_en"], rng, used)
        if tr:
            sections.append(("SECTION C · Translation into English", len(qs)))
            add(tr[0], len(qs) + 1)
        else:
            ok = False
        marks = sum(q.marks for q in qs) if ok else 0
    elif paper == 2:
        tr = ranked([q for q in pool if q.kind == "trans_cn"], rng, used)
        if tr:
            sections.append(("SECTION A · Translation – answer Question 1", 0))
            add(tr[0], 1)
        else:
            ok = False
        for head, works in (("SECTION B · Written response to works (literary texts) – answer TWO questions from Sections B and C: two from Section B, "
                             "or one from Section B and one from Section C (not two films). Write 250–350 Chinese characters for each.", LIT),
                            ("SECTION C · Written response to works (films)", FILMS)):
            sections.append((head, len(qs)))
            for slug, title, author in works:
                cands = ranked([q for q in pool if q.kind == "essay" and q.topic == slug], rng, used)
                if not cands:            # 9CN0 sets one title per work
                    ok = False
                    continue
                q = cands[0]
                used[q.id] += 1
                qs.append(Q(f"P2-{n:02d}-Q{len(qs) + 1}", slug, [replace(q.parts[0])], intro=f"<b>{WORK_TITLE[slug]}</b>",
                            title=title, kind="essay"))
        marks = 120 if ok else 0
    else:
        for head, kind in (("TASK 1 · Discussion on a theme (stimulus card)", "card"), ("TASK 2 · Independent research project", "irp")):
            c = ranked([q for q in pool if q.kind == kind], rng, used)
            if not c:
                ok = False
                continue
            sections.append((head, len(qs)))
            add(c[0], len(qs) + 1)
        marks = sum(q.marks for q in qs) if ok else 0
    printed = sum(q.marks for q in qs)
    d = round(sum(q.d * q.marks for q in qs) / (printed or 1))
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "marks": marks, "printed": printed,
            "sections": sections, "option": None, "d": max(1, min(5, d)), "topics": topics, "ok": ok}
