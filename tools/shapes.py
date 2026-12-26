# Small helpers shared by the unit builders: several-line answers and circles around printed words.
import math
from kit import BL, LB, EL, UL
from words import WB
def split(t, k):
    """split a sentence into k lines of similar length (at word breaks)"""
    w = t.split()
    if k <= 1 or len(w) < 2: return [t]
    out, rest = [], w
    for i in range(k, 1, -1):
        tot = len(' '.join(rest)); goal = tot / i
        best = min(range(1, len(rest) - i + 2), key=lambda j: abs(len(' '.join(rest[:j])) - goal))
        out.append(' '.join(rest[:best])); rest = rest[best:]
    return out + [' '.join(rest)]
def MULTI(B, n, ys, text, x=None, g=None, per=20):
    """write text over several dotted lines (ys), using as few lines as fit ~per characters each"""
    k = min(len(ys), max(1, math.ceil(len(text) / per)))
    return [B(n, y, part, x=x, g=g) for y, part in zip(ys, split(text, k))]
def CIRC(b, n, w, near, g=None, px=0.8, py=0.6):
    x0, y0, x1, y1 = WB(b, n, w, near)
    return EL([round(x0 - px, 2), round(y0 - py, 2), round(x1 - x0 + 2 * px, 2), round(y1 - y0 + 2 * py, 2)], g=g)
def ELC(cx, cy, w, h, g=None): return EL([round(cx - w / 2, 2), round(cy - h / 2, 2), w, h], g=g)
def LINES(B, n, ys, texts, x=None, g=None):
    """one ready-made text per dotted line"""
    return [B(n, y, t, x=x, g=g) for y, t in zip(ys, texts)]
def PATH(pts, g):
    """a route (maze): straight pieces that open together"""
    return [UL(a, b, g=g) for a, b in zip(pts, pts[1:])]
_F = None
def GAPS(b, n, token, near, letters, g=None):
    """the missing letters of a printed "g...r...on" word: one letter over each group of dots"""
    import re
    from PIL import ImageFont
    from words import words
    from kit import NUM
    global _F
    if _F is None:
        import glob
        _F = ImageFont.truetype(next(iter(glob.glob('/tmp/fnt/*aloo*.ttf') + ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'])), 100)
    c = [q for q in words(b, n) if q[0] == token]
    if not c: raise SystemExit(f'{token!r} not on {b}{n}: ' + ' '.join(q[0] for q in words(b, n) if '..' in q[0]))
    q = min(c, key=lambda q: abs(q[1] - near[0]) + abs(q[2] - near[1]))
    W, out, k = _F.getlength(token), [], 0
    for m in re.finditer(r'\.{3}|…', token):
        a, z = _F.getlength(token[:m.start()]) / W, _F.getlength(token[:m.end()]) / W
        out.append(NUM(round(q[1] + (a + z) / 2 * (q[3] - q[1]), 2), round((q[2] + q[4]) / 2 - .1, 2), letters[k], 2.2, 2.3, g=g)); k += 1
    assert k == len(letters), (token, letters)
    return out
