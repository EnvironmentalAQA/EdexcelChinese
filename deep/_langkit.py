"""Shared diagram builders for the modern-language sites: translation walkthroughs, timelines, si-clause grids."""
from _svg import *


def _w(s, size):
    n = sum(1.05 if ord(ch) > 0x2E80 else 0.56 for ch in s)
    return max(60, n * size + 24)


def translation(src, tgt, links, title=""):
    """src/tgt: lists of (chunk, colour); links: list of (src_index, tgt_index, step).
    Draws the source sentence on top and the target below, revealing one link per step."""
    size = 14
    def row(chunks, y):
        widths = [_w(c, size) for c, _ in chunks]
        total = sum(widths) + 10 * (len(chunks) - 1)
        x = 420 - total / 2
        pos = []
        for (c, col), w in zip(chunks, widths):
            pos.append((x + w / 2, w))
            x += w + 10
        return pos
    ps, pt = row(src, 90), row(tgt, 230)
    parts = [text(420, 30, title, 13, cls="mu")] if title else []
    parts += [box(x, 90, w, 40, c, col, size) for (x, w), (c, col) in zip(ps, src)]
    for i, j, st in links:
        parts.append(g(line(ps[i][0], 112, pt[j][0], 206, "grey", 2, dash="4 4"),
                       box(pt[j][0], 230, pt[j][1], 40, tgt[j][0], tgt[j][1], size), s=st))
    return svg(840, 270, *parts)


def timeline(events, phases, y0=1930, y1=1985, title="", tick=10):
    """events: (year, label, colour, step, row); phases: (start, end, name, colour)."""
    def X(y):
        return 60 + (y - y0) / (y1 - y0) * 720
    parts = [text(420, 24, title, 14, weight="700")] if title else []
    for a, b, n, col in phases:
        parts.append(f'<rect x="{X(a)}" y="160" width="{X(b) - X(a)}" height="26" fill="{C[col]}" fill-opacity=".25" stroke="{C[col]}"/>')
        parts.append(text((X(a) + X(b)) / 2, 173, n, 12, weight="700", fill=C[col]))
    parts.append(line(50, 186, 790, 186, "ink", 1.5, arrow=False))
    for y in range(y0, y1 + 1, tick):
        parts.append(text(X(y), 202, str(y), 11, cls="mu"))
    for yr, lab, col, st, rowi in events:
        ty = [130, 90, 50, 232, 268, 304][rowi]
        ly = 160 if rowi < 3 else 186
        parts.append(g(line(X(yr), ly, X(yr), ty + (10 if rowi < 3 else -10), col, 1.5, arrow=False),
                       circle(X(yr), ly, 5, col, fo=1), text(X(yr), ty, lab, 11, weight="700", fill=C[col]), s=st))
    return svg(840, 330, *parts)
