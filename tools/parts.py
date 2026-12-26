"""Run after the build_*.py scripts: writes into data/*.json
   PARTS  – pieces of a long activity that can be enlarged one at a time (tap a piece, or the 1 2 3 chips);
            each piece is (page, [x, y, w, h]) in % of the page, cut only where the book itself has a gap or a frame line
   WIDER  – dotted blanks too narrow for their answer: the writing may run a little past the dots"""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = {
 'dk16-3':   [(17, [3.5, 3.0, 93.5, 55.7]), (16, [5, 74.8, 92, 19.6])],
 'dk21-5':   [(21, [4.5, 46.4, 44.7, 19.4]), (21, [46.8, 48.8, 50.2, 17.6])],
 'dk38-1':   [(38, [3, 2.0, 94, 38.2]), (38, [3, 40.2, 94, 54.3])],
 'dk40-4':   [(40, [4, 50.5, 93, 45.0]), (41, [6, 2.5, 88, 31.2]), (41, [6, 33.4, 88, 27.1])],
 'dk49-1a':  [(49, [5, 9.0, 90, 43.8]), (49, [5, 53.0, 90, 27.0])],
 'dk50-4':   [(50, [4, 60.5, 92, 35.0]), (51, [6, 2.0, 88, 23.8]), (51, [6, 25.2, 88, 23.8])],
 'dk51-5':   [(51, [5, 52.2, 45.3, 12.8]), (51, [50.3, 52.2, 45.3, 12.8])],
 'dk55-4':   [(55, [5, 2.0, 90, 47.2]), (55, [5, 48.8, 90, 41.7])],
 'dk63-g':   [(63, [19, 4.0, 63, 49.3]), (63, [19, 53.0, 63, 41.0])],
 'dk64-p':   [(64, [3, 4.0, 94, 36.0]), (64, [3, 42.0, 94, 54.0])],
 'dk2-9-4':  [(9, [5, 7.8, 90, 46.6]), (9, [5, 54.2, 90, 41.0]), (10, [5, 1.5, 90, 37.0])],
 'dk2-14-3': [(14, [5, 64.0, 90, 28.5]), (15, [5, 1.5, 46, 28.5]), (15, [50, 1.5, 50, 28.5])],
 'dk2-17-3': [(17, [5, 1.5, 90, 26.0]), (17, [5, 27.5, 90, 23.2]), (17, [5, 50.4, 90, 20.0]), (17, [5, 70.1, 90, 21.9])],
 'dk2-24-3': [(24, [5, 2.0, 90, 39.6]), (24, [5, 41.8, 90, 50.7])],
 'dk2-33-4': [(33, [5, 2.0, 90, 53.2]), (33, [5, 55.0, 90, 41.0])],
 'dk2-40-g': [(40, [5, 2.0, 90, 42.1]), (40, [5, 44.3, 90, 51.7]), (41, [5, 2.0, 90, 28.8]), (41, [5, 31.0, 90, 44.6])],
 'dk2-42-p': [(42, [3, 2.0, 94, 46.8]), (42, [3, 49.0, 94, 47.0])],
 'dk2-44-4': [(44, [5, 61.0, 92, 35.5]), (45, [5, 3.0, 92, 32.4]), (45, [5, 35.1, 92, 28.8]), (45, [5, 63.6, 92, 31.4])],
 'dk2-59-2': [(59, [5, 2.0, 91, 52.8]), (59, [5, 54.5, 91, 41.1])],
 'dk2-72-p': [(72, [3, 2.0, 94, 34.0]), (72, [3, 36.5, 94, 59.5])],
 'dbt97-5a': [(97, [8, 52.5, 84, 23.6]), (97, [8, 76.6, 84, 17.4]), (98, [10, 6.0, 82, 16.8]), (98, [10, 24.0, 82, 16.8]), (98, [10, 42.0, 82, 15.5])],
}
WIDER = {'dk49-1a': {'defter': (29.8, 34.5), 'Evet': (67.4, 71.7)},
         'dk51-5': {'Öğretmenler odası': (11.3, 21.8), 'Sınıf': (33.6, 44.1), 'Laboratuvar': (55.9, 66.4), 'Kantin': (78.2, 88.7)}}
TALL = {'dk51-5': 1.3}   # answer height where the box around the dots is low
if __name__ == '__main__':
    seen = set()
    for f in sorted(glob.glob(f'{ROOT}/data/*.json')):
        raw = open(f, encoding='utf-8').read(); d = json.loads(raw)
        for n, p in d['pages'].items():
            for a in p['activities']:
                if a['id'] in PARTS: a['parts'] = [{'page': q, 'r': r} for q, r in PARTS[a['id']]]; seen.add(a['id'])
                for it in a['items']:
                    if a['id'] in TALL: it['h'] = TALL[a['id']]
                    w = WIDER.get(a['id'], {}).get(it.get('text'))
                    if w: it['line'][0], it['line'][1] = w; seen.add((a['id'], it['text']))
        new = json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else '')
        if new != raw: open(f, 'w', encoding='utf-8').write(new)
    miss = set(PARTS) - seen | {(k, t) for k, v in WIDER.items() for t in v} - seen
    assert not miss, miss
    print('parts', len(PARTS))
