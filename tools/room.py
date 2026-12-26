# How far an answer may run past its dotted line: the empty paper left and right of every blank, measured on the page image.
# usage: room.py        run after parts.py, before build.py. Writes "room": [x0, x1] (in % of the page) next to "line".
import json, glob, os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAXR, MAXL = 30, 14
CAP = {'dbt18-10': (1.6, 1.6), 'dbt66-4': (.4, 1.5), 'dbt125-4': (.4, .4), 'dbt98-5b': (1, 1.5)}   # (left, right): boxes that a long answer must not leave
def rooms(img, B, areas):
    im = np.asarray(Image.open(f'{ROOT}/{img}').convert('RGB')).astype(np.int16); H, Wd, _ = im.shape
    for it, act in B:
        x0, x1, y = it['line']; it.pop('room', None)
        a, b = int((y - 1.45) / 100 * H), int((y - .32) / 100 * H)
        if a < 0 or b <= a: continue
        band = im[a:b]; px = lambda x: min(Wd - 1, max(0, int(x / 100 * Wd)))
        ref = np.median(band[:, px(x0 + .3):px(x1 - .3) + 1], axis=1)      # row by row: a border above the dots is not an obstacle
        near = areas(act, x0, y)
        ml, mr = CAP.get(act[0]['id'], (MAXL, MAXR))
        lo, hi = max(near[0] + .3, x0 - ml), min(near[0] + near[2] - .3, x1 + mr)
        for o, _ in B:                                   # another answer on the same line: the space between them is shared
            if o is it or abs(o['line'][2] - y) > 1.7: continue
            if o['line'][0] >= x1 - .3: hi = min(hi, max(x1, (x1 + o['line'][0]) / 2 - .25))
            elif o['line'][1] <= x0 + .3: lo = max(lo, min(x0, (x0 + o['line'][1]) / 2 + .25))
        def walk(x, end, step):
            i, e = px(x), px(end)
            while (i - e) * step < 0:
                if (np.abs(band[:, i] - ref).max(axis=1) > 48).any(): return i / Wd * 100 - step * .55
                i += step
            return end
        r, l = max(x1, walk(x1 + .1, hi, 1)), min(x0, walk(x0 - .1, lo, -1))
        if r > x1 + .3 or l < x0 - .3: it['room'] = [round(l, 2), round(r, 2)]
if __name__ == '__main__':
    n = 0
    for f in sorted(glob.glob(f'{ROOT}/data/*.json')):
        raw = open(f, encoding='utf-8').read(); d = json.loads(raw); by = {}
        for k, p in d['pages'].items():
            for a in p['activities']:
                for it in a['items']:
                    if it['type'] == 'blank': by.setdefault(str(it.get('page', k)), []).append((it, (a, int(k))))
        for k, B in by.items():
            def areas(act, x, y, k=int(k)):
                a, home = act
                R = [t if isinstance(t, list) else t['r'] for t in a.get('tiles', []) if (home if isinstance(t, list) else t['page']) == k] or ([a['rect']] if home == k else [])
                R = [r for r in R if r[0] <= x <= r[0] + r[2] and r[1] <= y <= r[1] + r[3] + 1]
                return R[0] if R else [x, y, 0, 0]
            rooms(d['pages'][k]['img'], B, areas); n += sum('room' in it for it, _ in B)
        new = json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else '')
        if new != raw: open(f, 'w', encoding='utf-8').write(new)
    print('room', n)
