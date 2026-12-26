# Builds data/dk-u3.json (Ders Kitabı 1, 3. Ünite s.65–94) and data/dbt-u3.json (telaffuz s.39–54).
# usage: build_u3.py WORK   (WORK holds auto-dk.json / auto-dbt.json from prep_unit.py)
# Answers: from the book texts, the pictures and the listening scripts in the teacher's guide checked against the slides (which skip s.70–72 Dinleme and s.84–85).
import sys
from kit import *
from roles import ROLES
from shapes import *
from words import words, clean
W = sys.argv[1]
load(f'{W}/auto-dk.json', f'{W}/auto-dbt.json')
D, T = {}, {}
B1 = lambda n, y, text, **k: BL(f'dk{n}', y, text, **k)
BT = lambda n, y, text, **k: BL(f'dbt{n}', y, text, **k)
U3 = lambda a, b: [{'no': 3, 'title': 'Canım Ailem Güzel Evim', 'from': a, 'to': b}]
DBL = lambda p: f'Dil Bilgisi ve Telaffuz Kitabı s.{p}'
def under(b, n, y0, y1, test):
    """underline printed words; test(word, previous word) decides"""
    out, prev = [], ''
    for t, x0, a, x1, e in words(b, n):
        c = clean(t)
        if y0 <= a <= y1 and test(c, prev):
            if t[-1] in '.,!?': x1 -= (x1 - x0) / len(t)
            out.append(UL([round(x0, 2), round(e - .05, 2)], [round(x1, 2), round(e - .05, 2)]))
        prev = c
    return out
FAM = ('anne', 'baba', 'dede', 'nine', 'kardeş')
fam = lambda c, p: c.startswith(FAM)
ROOMS = {'mutfak', 'mutfakta', 'banyo', 'tuvalet', 'balkon', 'salonda', 'bahçede', 'bahçeyi', 'oturma', 'yatak'}
rooms = lambda c, p: c in ROOMS or (c.startswith('oda') and p in ('oturma', 'yatak'))
LET = lambda x, y, g=None: EL([round(x - 1.95, 2), round(y - 1.3, 2), 3.0, 2.6], g=g)

page(D, 'dk', 65, [act('dk65-h', 'Üniteye Hazırlık', [7, 86.0, 87, 11.0])])

# ---- A. Canım Ailem — Okuma. The story (4. etkinlik) runs over s.66 (1–2) and s.67 (3–5).
page(D, 'dk', 66, [
    act('dk66-1', '1. ve 2. etkinlik', [5, 16.6, 90, 15.4], audio=AUD('dk', 66, 'S.041') + AUD('dk', 66, 'S.042')),
    act('dk66-3', '3. etkinlik', [5, 32.0, 90, 30.0],
        [ELC(28.1, 55.0, 8, 2.4, g='1'), ELC(28.1, 57.4, 12.6, 2.4, g='1')]
        + [ELC(x, y, w, 2.4, g='2') for x, y, w in ((43.4, 55.0, 8), (57.25, 55.0, 8), (57.25, 57.4, 12.6), (43.4, 59.75, 10.4))]
        + [ELC(x, y, w, 2.4, g='3') for x, y, w in ((72.25, 55.0, 8), (86.25, 55.0, 8), (72.25, 57.4, 8), (86.25, 57.4, 12.6), (72.25, 59.75, 10.4), (86.25, 59.75, 8))]),
    act('dk66-4', '4. etkinlik', [5, 63.0, 90, 33.0], under('dk', 66, 71, 96, fam) + ON(67, *under('dk', 67, 3, 57, fam)),
        audio=AUD('dk', 66, 'S.043'), tiles=[[5, 63.0, 90, 33.0], {'r': [6, 2.8, 89, 55.0], 'page': 67}], cols=2, nums=False)
        | {'role': ROLES(('dk', 66, [6.5, 71, 43, 8.7]), ('dk', 66, [53, 86, 39, 9.5]), ('dk', 67, [11, 3.5, 32, 8.7]), ('dk', 67, [55.5, 3.5, 35, 12.8]), ('dk', 67, [8.5, 39.5, 40, 16.6]))},
])
page(D, 'dk', 67, [
    dict(act('dk67-4', '4. etkinlik', [6, 2.8, 89, 55.0], skip=True), alias={'page': 66, 'act': 'dk66-4'}),
    act('dk67-5', '5. etkinlik', [5, 58.0, 91, 18.0], audio=AUD('dk', 67, 'S.044')),
    act('dk67-6', '6. etkinlik', [5, 76.0, 91, 19.0], [B1(67, 93.59, 'oyuncakçı', x=18), B1(67, 93.58, 'manav', x=50), B1(67, 93.59, 'doktor', x=80)]),
])
K68 = dict(es=61.0, al=70.1, em=79.25, ze=88.4)
page(D, 'dk', 68, [
    act('dk68-7', '7. etkinlik', [5, 3.0, 90, 27.2], [CK(K68[k], y) for k, y in (('es', 14.35), ('ze', 17.1), ('em', 19.8), ('es', 22.5), ('ze', 25.25), ('al', 28.0))]),
    act('dk68-8', '8. etkinlik', [5, 34.8, 91, 42.6], [
        B1(68, 46.56, 'babasına'), B1(68, 61.21, 'dedesine', x=28, g='z'), B1(68, 61.21, 'ediyor', x=41, g='z'),
        B1(68, 58.59, 'müzik dinliyor ve', g='a'), B1(68, 60.7, 'not defterine bakıyor', g='a'), B1(68, 71.43, 'bir', g='n'), B1(68, 73.54, 'bilmece var', g='n')]),
    act('dk68-9', '9. etkinlik', [5, 84.0, 90, 8.0]),
])
# Gizemli Yolculuk: the riddle in the notebook (s.67). İki hece, eski başkent, yeşil → Bursa
page(D, 'dk', 69, [
    act('dk69-gy', 'Gizemli Yolculuk', [3, 4.0, 95, 35.5],
        LINES(B1, 69, (23.85, 25.96, 28.07, 30.19), ('Ufacık bir bilmece.', 'Cevabı iki hece.', 'Eskiden bir başkentti.', 'Yeşil renk gündüz gece.'), g='ş') + [B1(69, 36.08, "Bursa'ya")]),
    act('dk69-1a', 'Söz Varlığı 1 (a)', [5, 43.0, 91, 38.4], audio=AUD('dk', 69, 'S.045')),
    act('dk69-1b', 'Söz Varlığı 1 (b)', [5, 82.0, 91, 13.0], [
        B1(69, 92.73, "Ela, Zeynep'in ablasıdır.", x=30), B1(69, 88.95, "Büşra, Mehmet'in kız kardeşidir."), B1(69, 92.73, "Hatice, Zeynep'in annesidir.", x=70)]),
])
page(D, 'dk', 70, [
    act('dk70-2', 'Söz Varlığı 2', [5, 4.0, 91, 53.0], [TX([x, y, w, 3.0], t) for x, y, w, t in (
        (9.2, 19.0, 15.8, 'anneannem'), (31.6, 16.4, 15.8, 'dedem'), (55.0, 16.9, 15.8, 'babaannem'), (76.1, 17.5, 15.8, 'dedem'),
        (15.1, 32.3, 14.6, 'annem'), (70.0, 32.0, 14.6, 'babam'),
        (13.4, 44.6, 13.5, 'ağabeyim'), (28.5, 44.7, 13.5, 'ablam'), (44.0, 44.8, 13.5, 'ben'), (59.4, 44.8, 13.5, 'kardeşim'), (74.6, 44.7, 13.5, 'kardeşim'))]),
    act('dk70-d1', 'Dinleme 1 ve 2', [5, 72.0, 90, 20.6], audio=AUD('dk', 70, 'S.046') + AUD('dk', 70, 'S.047')),
], [link([28.6, 61.6, 30.9, 2.3], 'dbt', 40, DBL(40), {'act': 'dbt42-7'}, 'dbt40-1')])
page(D, 'dk', 71, [
    act('dk71-3a', 'Dinleme 3 (a)', [5, 4.0, 91, 65.0]),
    act('dk71-3b', 'Dinleme 3 (b)', [5, 70.5, 92, 18.2], [
        LB(80.2, 91.0, 79.24, 'aile ve meslekler'), B1(71, 83.01, '25 Ekim 2022'), ELC(87.9, 86.3, 8.6, 2.8)]),
])
page(D, 'dk', 72, [act('dk72-4', 'Dinleme 4', [5, 6.5, 90, 87.0], [
    NUM(84.75, 30.0, '1'), NUM(32.4, 30.0, '2'), NUM(15.0, 30.0, '3'), NUM(67.4, 30.0, '4'), NUM(50.0, 30.0, '5')], audio=AUD('dk', 72, 'S.048'))])
Y73 = {1: 11.2, 2: 18.4, 3: 25.5, 4: 32.7}
def CHAIN(pic, kim, is_, yer, g):
    return [LN([24.4, Y73[pic]], [31.5, Y73[kim]], g=g), LN([40.9, Y73[kim]], [46.0, Y73[is_]], g=g), LN([58.9, Y73[is_]], [64.4, Y73[yer]], g=g)]
X73 = {'top': (17.25, 41.25, 65.25, 89.25)}
page(D, 'dk', 73, [
    act('dk73-5a', 'Dinleme 5 (a)', [5, 2.6, 91, 34.0],
        GAPS('dk', 73, 'b...b...', (33, 32), 'aa', g='2') + GAPS('dk', 73, 'ö...r...t...e...', (47, 11), 'ğemn', g='2') + CHAIN(2, 4, 1, 2, '2')
        + GAPS('dk', 73, 'd...d...', (33, 11), 'ee', g='3') + GAPS('dk', 73, 'a......ı', (50, 17), 'şç', g='3') + CHAIN(3, 1, 2, 4, '3')
        + GAPS('dk', 73, 'n...n...', (33, 25), 'ie', g='4') + GAPS('dk', 73, 'e...', (48, 25), 'v', g='4') + GAPS('dk', 73, 'h...nı...ı', (51, 25), 'am', g='4') + CHAIN(4, 3, 3, 1, '4')),
    act('dk73-5b', 'Dinleme 5 (b)', [5, 37.2, 91, 12.6], [
        B1(73, 47.71, 'okulda', x=30), B1(73, 43.99, 'Aşçı lokantada çalışıyor.'), B1(73, 47.71, 'Ev hanımı evde çalışıyor.', x=70)]),
    act('dk73-6', 'Dinleme 6', [3, 50.5, 95, 41.8],
        [ELC(x, y, 4.4, 3.4) for x, y in ((17.25, 56.6), (41.25, 56.6), (65.25, 67.0), (89.25, 67.0), (89.25, 84.7), (65.25, 74.3), (41.25, 74.3), (17.25, 74.3))]
        + [NUM(x, 89.8, c, 3.6, 3, g='şifre') for x, c in zip((40.1, 45.9, 51.5, 57.1, 62.75, 68.4, 74.0, 79.6), 'öğretmen')]),
])
page(D, 'dk', 74, [
    act('dk74-7', 'Dinleme 7', [5, 2.8, 90, 27.7], [LET(56.8, 10.55), LET(33.9, 16.5), LET(56.8, 22.5), B1(74, 28.83, "Esma'nın annesi, babası, dedesi ve ninesi")]),
    act('dk74-8', 'Dinleme 8', [5, 36.0, 90, 10.0], [B1(74, 41.67, 'annem öğretmen. O, okulda çalışıyor. Ders anlatıyor'), B1(74, 44.39, 'amcam aşçı. O, lokantada çalışıyor. Yemek pişiriyor')]),
    act('dk74-1', 'Söz Varlığı 1', [5, 52.5, 90, 41.8], audio=AUD('dk', 74, 'S.049')),
])
Y75 = {1: 14.2, 2: 20.9, 3: 27.6, 4: 34.3, 5: 41.0}
WAY = lambda p, q, r, g: [LN([36.4, Y75[p]], [46.1, Y75[q]], g=g), LN([58.1, Y75[q]], [67.3, Y75[r]], g=g)]
page(D, 'dk', 75, [
    act('dk75-2a', 'Söz Varlığı 2 (a)', [5, 2.6, 92, 42.2],
        GAPS('dk', 75, 'g...r...on', (12, 13), 'as', g='1')
        + GAPS('dk', 75, 'ö...re...m...n', (12, 20), 'ğte', g='2') + WAY(2, 1, 2, '2')
        + GAPS('dk', 75, '...şç...', (12, 27), 'aı', g='3') + WAY(3, 5, 4, '3')
        + GAPS('dk', 75, 'ku...f...r', (12, 34), 'aö', g='4') + WAY(4, 3, 5, '4')
        + GAPS('dk', 75, 'd...k...o...', (12, 40), 'otr', g='5') + WAY(5, 4, 3, '5')),
    act('dk75-2b', 'Söz Varlığı 2 (b)', [5, 46.0, 91, 14.0], [
        B1(75, 58.13, 'okulda', x=30), B1(75, 54.37, 'Aşçı lokantada çalışıyor.'), B1(75, 58.14, 'Garson lokantada çalışıyor.', x=70)]),
    act('dk75-3', 'Söz Varlığı 3', [5, 63.0, 91, 29.8], [
        B1(75, 74.55, 'öğrencilere ders anlatıyor.'), B1(75, 79.59, 'okulda'), B1(75, 84.62, 'hastaları muayene ediyor.'), B1(75, 89.65, 'hastanede')]),
])
page(D, 'dk', 76, [act('dk76-s', 'Şarkı Zamanı', [5, 18.0, 86, 65.0], audio=AUD('dk', 76, 'M.009'))],
     [link([27.8, 7.2, 30.9, 2.3], 'dbt', 43, DBL(43), {'act': 'dbt45-5'}, 'dbt43-1'),
      link([28.6, 87.4, 30.9, 2.3], 'dbt', 46, DBL(46), {'act': 'dbt47-5b'}, 'dbt46-1')])
page(D, 'dk', 77, [
    act('dk77-1', 'Konuşma 1', [5, 11.2, 92, 31.0]),
    act('dk77-2', 'Konuşma 2', [5, 44.0, 90, 20.6]),
    act('dk77-3', 'Konuşma 3', [5, 65.0, 91, 28.8]),
])
C78 = (17, 33, 50, 66, 82)
ROW = lambda y, *v, g: [B1(78, y, t, x=x, g=g) for x, t in zip(C78, v)]
page(D, 'dk', 78, [
    act('dk78-1a', 'Yazma 1 (a)', [5, 8.8, 90, 40.6],
        ROW(37.85, 'Nalan', 'Yılmaz', '50', 'hemşire', 'anne', g='1') + ROW(40.91, 'Ela', 'Yılmaz', '23', 'kuaför', 'abla', g='2')
        + ROW(43.85, 'Ayşe', 'Yılmaz', '20', 'öğrenci', 'abla', g='3') + ROW(46.9, 'Elif', 'Yılmaz', '11', 'öğrenci', 'ben', g='4')),
    act('dk78-1b', 'Yazma 1 (b)', [5, 49.8, 90, 24.2],
        ROW(59.45, 'Azamat', 'Asanov', '45', 'şoför', 'baba', g='1') + ROW(62.4, 'Aygül', 'Asanova', '42', 'öğretmen', 'anne', g='2')
        + ROW(65.4, 'Aydana', 'Asanova', '17', 'öğrenci', 'abla', g='3') + ROW(68.35, 'Timur', 'Asanov', '12', 'öğrenci', 'ben', g='4')
        + ROW(71.4, 'Nurlan', 'Asanov', '7', 'öğrenci', 'kardeş', g='5')),
    act('dk78-1c', 'Yazma 1 (c)', [5, 74.4, 90, 19.2], [
        B1(78, 81.85, 'Timur. On iki yaşındayım. Öğrenciyim.', g='a'), LB(11.6, 87.1, 84.38, "Bişkek'te yaşıyorum. Babamın adı Azamat. O, şoför.", g='a'),
        B1(78, 86.89, 'Annemin adı Aygül. O, öğretmen. Bir ablam, bir erkek kardeşim var.', g='a'), B1(78, 89.4, 'Onların adı Aydana ve Nurlan. Ben ailemi çok seviyorum.', g='a')]),
])
def BOX79(x, y, lines, g):
    xs = [(15.9, 43.6), (11.5, 43.6), (11.5, 43.6), (11.5, 43.6)] if x == 0 else [(60.7, 88.5), (56.1, 88.5), (56.1, 88.5), (56.1, 88.5)]
    ys = (58.84, 60.95, 63.07, 65.18) if y == 0 else (75.91, 78.03, 80.14, 82.26)
    return [LB(a, b, yy, t, g=g) for (a, b), yy, t in zip(xs, ys, lines) if t]
page(D, 'dk', 79, [
    act('dk79-2', 'Yazma 2', [5, 2.6, 91, 47.0], [
        B1(79, 30.74, 'O, aşçı.', x=30), B1(79, 30.74, 'O, berber.', x=70), LB(11.6, 43.5, 46.0, 'O, hemşire.'), LB(56.4, 88.2, 43.9, 'O, öğretmen.')]),
    act('dk79-3', 'Yazma 3', [5, 50.6, 91, 37.0],
        BOX79(0, 0, ('lokantada çalışıyor.', 'Müşterilere yemek ve', 'içecek getiriyor.', 'Servis yapıyor.'), '1')
        + BOX79(1, 0, ('takside çalışıyor.', 'Araba sürüyor.', 'Yolcular onun', 'arabasına biniyor.'), '2')
        + BOX79(0, 1, ('hastanede çalışıyor.', 'Hastaları muayene', 'ediyor. Onlara reçete', 'yazıyor.'), '3')
        + BOX79(1, 1, ('denizde çalışıyor.', 'Onun bir teknesi var.', 'Balık tutuyor ve', 'balık satıyor.'), '4')),
])

# ---- B. Güzel Evim — Okuma
page(D, 'dk', 80, [
    act('dk80-1', '1. ve 2. etkinlik', [5, 16.4, 90, 16.6], audio=AUD('dk', 80, 'S.050') + AUD('dk', 80, 'S.051')),
    act('dk80-3', '3. etkinlik', [5, 33.0, 90, 18.0], [ELC(17.0, 49.5, 15.0, 3.0), ELC(39.0, 46.7, 15.0, 3.0), ELC(61.5, 49.5, 15.0, 3.0), ELC(83.0, 49.5, 15.0, 3.0)]),
    act('dk80-4', '4. etkinlik', [4, 51.6, 92, 44.0], under('dk', 80, 64, 94, rooms), audio=AUD('dk', 80, 'S.052')),
])
R81 = lambda x, y, w, t, g: TX([x, y, w, 2.0], t, g=g)
page(D, 'dk', 81, [
    act('dk81-5', '5. etkinlik', [5, 2.4, 91, 22.4], [
        B1(81, 21.18, 'Ablasının odası', x=38, g='2'), B1(81, 23.3, 'pembe.', x=38, g='2'), B1(81, 21.17, 'Annesiyle babasının', x=60, g='3'), B1(81, 23.29, 'odası yeşil.', x=60, g='3'),
        B1(81, 21.18, 'Oturma odası', x=82, g='4'), B1(81, 23.29, 'gri.', x=82, g='4')]),
    act('dk81-6a', '6. etkinlik (a)', [5, 25.5, 91, 24.2], [
        R81(25.4, 40.4, 7.0, 'anne', 'an'),
        B1(81, 37.15, 'babaanne', x=66, g='bb'), R81(14.6, 41.5, 11.0, 'babaanne', 'bb'), B1(81, 37.14, 'Mustafa', x=80, g='mu'), R81(20.4, 33.7, 8.0, 'Mustafa', 'mu'),
        B1(81, 47.82, 'baba', x=55, g='ba'), R81(8.4, 42.4, 7.0, 'baba', 'ba'), B1(81, 47.82, 'dede', x=68, g='de'), R81(34.0, 46.8, 7.0, 'dede', 'de'),
        B1(81, 47.82, 'abla', x=80, g='ab'), R81(26.2, 36.2, 7.4, 'abla', 'ab')]),
    act('dk81-6b', '6. etkinlik (b)', [5, 50.0, 91, 19.0], [
        B1(81, 63.28, 'Babaanne salonda örgü örüyor.', x=30), B1(81, 67.0, 'Mustafa odasında mektup yazıyor.', x=30), B1(81, 59.5, 'Baba garajda arabayı yıkıyor.'),
        B1(81, 63.28, 'Dede bahçeyi süpürüyor.', x=70), B1(81, 67.0, 'Abla odasında ders çalışıyor.', x=70)]),
    act('dk81-7', '7. etkinlik', [5, 71.0, 91, 24.0], [LET(9.5, 92.25), LET(75.1, 92.25)] + ON(82, LET(30.6, 19.35), LET(52.2, 19.35)),
        tiles=[[5, 71.0, 91, 24.0], {'r': [5, 2.0, 90, 19.4], 'page': 82}]),
])
page(D, 'dk', 82, [
    dict(act('dk82-7', '7. etkinlik', [5, 2.0, 90, 19.4], skip=True), alias={'page': 81, 'act': 'dk81-7'}),
    act('dk82-8', '8. etkinlik', [5, 27.0, 90, 9.4], [B1(82, 34.32, 'Benim evim iki katlı', x=30), B1(82, 34.32, 'Evimde salon, mutfak, banyo ve üç oda var', x=70)]),
    act('dk82-1', 'Söz Varlığı 1', [5, 43.8, 90, 27.2], audio=AUD('dk', 82, 'S.053')),
    act('dk82-2a', 'Söz Varlığı 2 (a)', [5, 71.0, 90, 24.4], audio=AUD('dk', 82, 'S.054')),
])
page(D, 'dk', 83, [
    act('dk83-2b', 'Söz Varlığı 2 (b)', [5, 3.0, 91, 18.0], [B1(83, 11.66, 'Benim odam küçük'), B1(83, 15.29, 'Benim odam çocuk odası'), B1(83, 18.96, 'Benim odam geniş')]),
    act('dk83-3', 'Söz Varlığı 3', [5, 23.0, 91, 51.0], [B1(83, 47.91, 'oturma odası.'), B1(83, 72.13, 'mutfak.'), B1(83, 72.14, 'Burası banyo.', x=60)], audio=AUD('dk', 83, 'S.055')),
    act('dk83-4', 'Söz Varlığı 4', [5, 74.5, 91, 20.0], [
        B1(83, 85.03, 'Oturma odasında', x=20, g='2'), B1(83, 85.03, 'Oturma odasında kanepe, televizyon, sehpa ve koltuk var.', x=70, g='2'),
        B1(83, 88.75, 'Mutfakta', x=20, g='3'), B1(83, 88.75, 'Mutfakta buzdolabı, fırın, mutfak dolabı ve yemek masası var.', x=70, g='3'),
        B1(83, 92.53, 'Banyoda', x=20, g='4'), B1(83, 92.53, 'Banyoda havlu, lavabo, duşakabin, ayna ve kirli sepeti var.', x=70, g='4')] + ON(84,
        B1(84, 10.51, 'Buzdolabı', x=20, g='6'), B1(84, 10.51, 'Buzdolabı mutfakta.', x=70, g='6'), B1(84, 14.24, 'Komodin nerede?', x=20, g='7'), B1(84, 14.24, 'Komodin yatak odasında.', x=70, g='7')),
        tiles=[[5, 74.5, 91, 20.0], {'r': [5, 3.8, 90, 12.4], 'page': 84}]),
])
page(D, 'dk', 84, [
    dict(act('dk84-4', 'Söz Varlığı 4', [5, 3.8, 90, 12.4], skip=True), alias={'page': 83, 'act': 'dk83-4'}),
    act('dk84-1', 'Dinleme 1 ve 2', [2, 23.0, 95, 41.4], audio=AUD('dk', 84, 'S.056')),
    act('dk84-3', 'Dinleme 3', [4, 64.6, 92, 30.6], [
        B1(84, 81.85, 'arkasında'), B1(84, 87.44, 'önünde'), B1(84, 92.98, 'karşısında'), B1(84, 78.53, 'arasında'), B1(84, 85.07, 'üstünde'), B1(84, 92.28, 'içinde')]),
])
page(D, 'dk', 85, [
    act('dk85-4', 'Dinleme 4', [5, 2.4, 91, 49.6], [CK(28.0, 31.2), B1(85, 50.48, 'kanepenin karşısında'), B1(85, 50.49, 'koltuğun yanında')], audio=AUD('dk', 85, 'S.057')),
    act('dk85-5', 'Dinleme 5', [5, 52.4, 91, 20.0], [
        B1(85, 59.44, 'Keloğlan evini tanıtıyor.'), B1(85, 63.17, 'Ev tek katlı.'), B1(85, 66.89, 'Hayır, ev küçük.'), B1(85, 70.67, 'Yatak odası, salon, mutfak, tuvalet ve banyo.')]),
    act('dk85-6', 'Dinleme 6', [5, 73.6, 91, 16.0], ON(86,
        B1(86, 11.76, 'Salon ve tuvalet solda', x=30), LB(12.6, 44.3, 15.49, 'Mutfak karşıda'), B1(86, 19.21, 'Pencere karşıda', x=30),
        B1(86, 11.76, 'Koltuk, pencerenin önünde', x=70), LB(56.4, 88.1, 15.49, 'Sehpa, koltuk ve kanepenin arasında'), B1(86, 19.22, 'Vazo, sehpanın üstünde', x=70)),
        tiles=[[5, 73.6, 91, 16.0], {'r': [5, 5.0, 90, 16.4], 'page': 86}]),
])
page(D, 'dk', 86, [
    dict(act('dk86-6', 'Dinleme 6', [5, 5.0, 90, 16.4], skip=True), alias={'page': 85, 'act': 'dk85-6'}),
    act('dk86-7', 'Dinleme 7', [5, 26.6, 92, 22.8]),
    act('dk86-1', 'Söz Varlığı 1', [5, 54.0, 90, 16.0], audio=AUD('dk', 86, 'S.058')),
    act('dk86-2', 'Söz Varlığı 2', [5, 70.4, 90, 24.2], [B1(86, 92.42, 'Kedi kanepenin arkasında.'), B1(86, 92.43, 'Kedi kanepenin önünde.', x=80)] + ON(87,
        B1(87, 15.99, 'Kedi dolabın içinde.', x=20), B1(87, 15.99, 'Kedi sandalyelerin arasında.', x=50), B1(87, 15.99, 'Kedi masanın altında.', x=80)),
        tiles=[[5, 70.4, 90, 24.2], {'r': [5, 2.0, 91, 16.0], 'page': 87}]),
])
page(D, 'dk', 87, [
    dict(act('dk87-2', 'Söz Varlığı 2', [5, 2.0, 91, 16.0], skip=True), alias={'page': 86, 'act': 'dk86-2'}),
    act('dk87-3', 'Söz Varlığı 3', [5, 18.4, 92, 20.6], audio=AUD('dk', 87, 'S.059')),
    act('dk87-4', 'Söz Varlığı 4', [5, 40.4, 91, 45.6], [
        LN([34.5, 52.0], [75.5, 56.8], g='2'), B1(87, 80.19, 'Lamba yatağın yanında', x=30, g='2'), LN([50.0, 52.0], [58.4, 56.8], g='3'), B1(87, 83.92, 'Kitaplar rafın içinde', x=30, g='3'),
        LN([65.6, 52.0], [41.1, 56.8], g='4'), B1(87, 76.42, 'Halı kanepenin önünde', g='4'), LN([81.1, 52.0], [41.1, 56.8], g='5'), B1(87, 80.19, 'Perde kanepenin arkasında', x=70, g='5'),
        B1(87, 83.92, 'Masa kanepenin karşısında', x=70)]),
], [link([30.8, 90.3, 30.9, 2.3], 'dbt', 48, DBL(48), {'act': 'dbt52-g'}, 'dbt48-1')])
page(D, 'dk', 88, [
    act('dk88-s', 'Şarkı Zamanı', [5, 8.2, 92, 40.0], audio=AUD('dk', 88, 'M.010') + AUD('dk', 88, 'M.011')),
    act('dk88-1', 'Konuşma 1', [5, 61.0, 90, 34.0]),
], [link([28.6, 51.3, 30.9, 2.3], 'dbt', 53, DBL(53), {'act': 'dbt54-5'}, 'dbt53-1')])
page(D, 'dk', 89, [
    act('dk89-2', 'Konuşma 2', [5, 2.6, 91, 45.2], [B1(89, y, t, x=x, g=str(y)) for y, a, b in (
        (34.17, 'Bu evde garaj var', 'Bu evde garaj yok'), (38.2, 'Araba kırmızı', 'Araba mavi'), (42.23, 'Bu ev iki katlı', 'Bu ev de iki katlı'),
        (46.25, 'Bahçede çiçekler var', 'Bahçede masa ve sandalyeler var')) for x, t in ((30, a), (70, b))]),
    act('dk89-3', 'Konuşma 3', [5, 49.4, 91, 43.8], LINES(B1, 89, (75.56, 78.08, 80.59, 83.11, 85.63, 88.15, 90.66), (
        'Benim odam ikinci katta. Odam geniş.', 'Odamda yatak, dolap, masa, sandalye, lamba ve halı var.', 'Yatak, pencerenin karşısında.', 'Dolap, yatağın yanında.',
        'Masa, pencerenin önünde.', 'Lamba, masanın üstünde.', 'Halı, yatağın önünde. Ben odamı çok seviyorum.'), g='a')),
])
page(D, 'dk', 90, [
    act('dk90-1', 'Yazma 1', [5, 8.6, 90, 45.4], [it for y, y2, x, a, b in (
        (35.79, 37.9, 80, 'Kitaplar, kitaplığın', 'içinde.'), (49.63, 51.75, 20, 'Top, koltuğun', 'altında.'), (50.78, 52.9, 50, 'Bardak, masanın', 'üstünde.'), (49.63, 51.75, 80, 'Masa, pencerenin', 'önünde.'))
        for it in (B1(90, y, a, x=x, g=a), B1(90, y2, b, x=x, g=a))]),
    act('dk90-2', 'Yazma 2', [5, 54.0, 90, 41.0], [
        LB(27.1, 90.8, 84.72, 'Timur. Burası bizim evimiz. Evimiz iki katlı ve bahçeli.', g='a')] + LINES(B1, 90, (86.84, 88.95, 91.07, 93.18), (
        'Üst katta üç oda ve bir banyo var. Benim odam banyonun karşısında.', 'Odamda yatak, dolap ve masa var. Alt katta mutfak, banyo ve salon var.',
        'Mutfak, salonun yanında. Mutfakta buzdolabı, fırın ve masa var.', 'Salonda kanepe, televizyon ve halı var. Evimi çok seviyorum.'), g='a')),
])
# ---- C. Pırıl'ın Evi (TRT Çocuk; the cartoon is not on the site). 2. etkinlik from the slides, the rest from the pictures.
page(D, 'dk', 91, [
    act('dk91-1', '1. etkinlik', [5, 10.0, 91, 17.6], [
        B1(91, 16.34, 'yatak, dolap, masa,', g='a'), B1(91, 18.46, 'sandalye, raf, pano, kitaplar,', g='a'), B1(91, 20.58, 'oyuncak ayı ve', g='a'), B1(91, 22.69, 'oyuncak ev var', g='a')]),
    act('dk91-2', '2. etkinlik', [5, 27.8, 91, 16.2], [CK(17.5, 42.6), CK(60.9, 42.6)]),
    act('dk91-3', '3. etkinlik', [5, 44.0, 91, 30.4], [LET(8.8, 62.2), LET(37.9, 66.45), LET(67.0, 70.7)]),
    act('dk91-4', '4. etkinlik', [5, 75.4, 91, 12.4], [
        B1(91, 80.04, 'kanepe, koltuk, sehpa, yastık, vazo,', g='a'), B1(91, 82.16, 'yatak, dolap, masa, sandalye, raf,', g='a'), B1(91, 84.27, 'buzdolabı, fırın, mutfak dolabı, perde', g='a')]),
    act('dk91-5', '5. etkinlik', [5, 87.8, 62, 8.0]),
])
page(D, 'dk', 92, [act('dk92-g', 'Maarif Türkçe Grubu', [6, 4.0, 88, 87.4], tiles=[[6, 4.0, 88, 87.4], {'r': [6, 4.0, 88, 88.4], 'page': 93}], cols=2, nums=False)])
page(D, 'dk', 93, [dict(act('dk93-g', 'Maarif Türkçe Grubu', [6, 4.0, 88, 88.4], skip=True), alias={'page': 92, 'act': 'dk92-g'})])
page(D, 'dk', 94, [act('dk94-p', 'Proje Zamanı', [3, 2.0, 94, 94.0])])

# =================================================================== DİL BİLGİSİ VE TELAFFUZ — 3. ÜNİTE
RB = lambda i, l, r, code, *boxes, **k: act(i, l, r, audio=AUD('dbt', int(i[3:5]), code)) | {'role': ROLES(*[('dbt', int(i[3:5]), b) for b in (boxes or [r])], **k)}
page(T, 'dbt', 39)
page(T, 'dbt', 40, [
    RB('dbt40-1', '1. etkinlik', [10, 23.6, 82, 48.4], 'S.039', [13, 45.0, 36, 7.0], [53, 45.0, 36, 7.0], [13, 55.3, 30.5, 14.5]),
    act('dbt40-2', '2. etkinlik', [10, 72.6, 82, 19.4]),
])
page(T, 'dbt', 41, [
    act('dbt41-3', '3. etkinlik', [9, 15.4, 83, 22.0]),
    act('dbt41-4', '4. etkinlik', [9, 39.2, 84, 51.6], [LB(55.7, 86.6, y, t) for y, t in zip((72.65, 76.05, 79.4, 82.75, 86.1, 89.45), (
        'Canan oyun oynuyor.', 'Hayır, Tekir uyuyor.', 'Dede televizyon izliyor.', 'Evet, onlar ders çalışıyorlar.', 'Baba gazete okuyor.', 'Nine kazak örüyor.'))]),
])
page(T, 'dbt', 42, [
    act('dbt42-5', '5. etkinlik', [10, 16.8, 82, 33.0]),
    act('dbt42-6', '6. etkinlik', [10, 50.0, 82, 30.4], [
        BT(42, 61.43, 'nereden', g='1'), BT(42, 64.6, 'kütüphaneden çıkıyor.', g='1'), BT(42, 69.71, 'nereye', g='2'), LB(42.6, 59.1, 72.88, 'a gidiyor.', g='2'),
        BT(42, 76.06, 'nereden', g='3'), BT(42, 79.29, 'parktan', g='3')]),
    act('dbt42-7', '7. etkinlik', [10, 80.4, 82, 13.4], [BT(42, 88.28, 'Gölde yüzüyorum.', x=30), BT(42, 88.28, "Issık Göl'e gidiyorum.", x=70), BT(42, 92.33, "Bişkek'ten geliyorum.")]),
])
page(T, 'dbt', 43, [
    RB('dbt43-1', '1. etkinlik', [9, 17.0, 81, 50.0], 'S.040', [11.5, 40.3, 35, 10.0], [51, 37.8, 36.5, 13.0], [11.5, 51.7, 41, 14.8]),
    act('dbt43-2', '2. etkinlik', [9, 67.2, 81, 26.4]),
])
page(T, 'dbt', 44, [act('dbt44-3', '3. etkinlik', [10, 15.4, 83, 25.0]), act('dbt44-4', '4. etkinlik', [10, 47.8, 83, 44.4])])
Q45 = lambda ys, rows, g: [BT(45, y, t, x=x, g=g) for y, (a, b) in zip(ys, rows) for x, t in ((30, a), (70, b))]
page(T, 'dbt', 45, [act('dbt45-5', '5. etkinlik', [9, 7.4, 81, 86.0],
    [BT(45, 62.43, 'hemşire. / O, hemşiredir'), BT(45, 65.36, 'hastanede'), LB(78.5, 86.4, 68.24, 'ilaç veriyor'), BT(45, 72.18, 'C2', g='3')]
    + Q45((74.24, 77.12, 79.99), (('O, kim?', 'O, aşçı. / O, aşçıdır.'), ('Aşçı nerede çalışıyor?', 'Aşçı lokantada çalışıyor.'), ('Aşçı ne iş yapıyor?', 'Aşçı yemek pişiriyor.')), '3')
    + [BT(45, 83.75, 'F1', g='4')]
    + Q45((86.05, 88.92, 91.8), (('O, kim?', 'O, kuaför. / O, kuafördür.'), ('Kuaför nerede çalışıyor?', 'Kuaför salonunda çalışıyor.'), ('Kuaför ne iş yapıyor?', 'Kuaför saç kesiyor.')), '4'))])
page(T, 'dbt', 46, [
    act('dbt46-1', '1. etkinlik', [10, 12.8, 82, 20.6], audio=AUD('dbt', 46, 'S.041')),
    act('dbt46-2', '2. etkinlik', [10, 35.0, 82, 30.4], audio=AUD('dbt', 46, 'S.042')),
    act('dbt46-3', '3. etkinlik', [10, 66.4, 83, 25.8], audio=AUD('dbt', 46, 'S.043')),
])
page(T, 'dbt', 47, [
    RB('dbt47-4', '4. etkinlik', [9, 7.0, 82, 59.2], 'S.044', [14, 37.4, 73, 27.4]),
    act('dbt47-5a', '5. etkinlik (a)', [9, 67.2, 41, 22.6], [BT(47, 86.93, 'Öğretmen.', h=1.7)], audio=AUD('dbt', 47, 'S.045')),
    act('dbt47-5b', '5. etkinlik (b)', [50, 67.2, 41, 22.6], [LB(52.2, 85.8, y, t, g='b') for y, t in (
        (79.0, 'Yemek yapar, çay yapar,'), (80.9, 'Beni her gün çok sever,'), (82.7, 'O, evimizin güneşi,'), (84.5, 'Bil bakalım, o kim?'))] + [LB(52.2, 85.8, 86.4, 'Annem.')]),
])
page(T, 'dbt', 48, [
    RB('dbt48-1', '1. etkinlik', [10, 19.4, 82, 56.4], 'S.046', [13, 39.6, 37, 10.2], [53.5, 39.6, 36, 9.0], [13.5, 63.2, 36, 10.4], [53.5, 63.2, 36, 12.4]),
    act('dbt48-2', '2. etkinlik', [10, 76.0, 82, 17.6]),
])
page(T, 'dbt', 49, [act('dbt49-3', '3. etkinlik', [9, 11.8, 81, 77.6])])
page(T, 'dbt', 50, [
    act('dbt50-4', '4. etkinlik', [10, 7.0, 82, 21.4], [CK(x, y, 2.0) for x, y in ((61.6, 16.6), (41.0, 19.05), (51.3, 21.5), (51.3, 24.0), (82.4, 26.5))]),
    act('dbt50-5', '5. etkinlik', [10, 30.8, 82, 57.4], [
        BT(50, 53.08, 'odam', x=50), BT(50, 53.08, 'burası benim odam', x=75), BT(50, 63.72, 'benim', x=40), BT(50, 63.72, 'bu onun çantası', x=75),
        BT(50, 74.36, 'bizim'), BT(50, 71.89, 'sizin kediniz'), BT(50, 84.99, 'kitabı'), BT(50, 82.52, 'onun kitabı')]),
])
page(T, 'dbt', 51, [
    RB('dbt51-1', '1. etkinlik', [9, 16.0, 81, 43.2], 'S.047', [12.2, 24.0, 45, 15.6], [36.5, 42.0, 51, 17.0]),
    act('dbt51-2', '2. etkinlik', [9, 60.2, 81, 31.0]),
])
page(T, 'dbt', 52, [
    act('dbt52-3', '3. etkinlik', [10, 5.8, 82, 30.4]),
    act('dbt52-4', '4. etkinlik', [10, 36.0, 82, 35.0], [
        BT(52, 61.25, 'Benimki', x=22, g='1'), BT(52, 61.25, 'Seninki', x=40, g='1'), BT(52, 68.54, "Ali'ninki", g='2'), BT(52, 59.2, 'Benim kitabım'), BT(52, 61.25, 'Senin kitabın', x=70)], audio=AUD('dbt', 52, 'S.048')),
    act('dbt52-g', 'Grup oyunu', [10, 71.0, 82, 23.0], [
        BT(52, 76.88, 'topum', g='1'), BT(52, 82.81, 'topu', g='2'), BT(52, 84.4, 'topun', g='2'), BT(52, 90.8, 'topu', x=22, g='3'), BT(52, 90.8, 'topun', x=43, g='4')] + ON(53,
        BT(53, 20.18, "Emre'ninki sırada. Benimki nerede?", x=30), BT(53, 20.18, "Bu, Emre'ninki. O kiminki?", x=70),
        BT(53, 28.0, 'Benim topum çantada. Seninki nerede?', x=30, g='o'), BT(53, 30.05, "Benimki masada. Timur'unki nerede?", x=30, g='o'),
        BT(53, 32.11, "Timur'unki sırada. Aydana'nınki nerede?", x=30, g='o'), BT(53, 34.17, "Aydana'nınki masanın altında.", x=30, g='o'),
        BT(53, 28.0, 'Bu benim topum. Şu kiminki?', x=70, g='p'), BT(53, 30.05, "Şu Timur'unki. O kiminki?", x=70, g='p'),
        BT(53, 32.11, 'O top benim. Bu kiminki?', x=70, g='p'), BT(53, 34.17, "Bu, öğretmenimizinki.", x=70, g='p')),
        tiles=[[10, 71.0, 82, 23.0], {'r': [9, 6.8, 82, 31.0], 'page': 53}]),
])
page(T, 'dbt', 53, [
    dict(act('dbt53-g', 'Grup oyunu', [9, 6.8, 82, 31.0], skip=True), alias={'page': 52, 'act': 'dbt52-g'}),
    act('dbt53-1', '1. etkinlik', [9, 44.6, 82, 20.4], audio=AUD('dbt', 53, 'S.049')),
    act('dbt53-2', '2. etkinlik', [9, 64.4, 82, 29.4], audio=AUD('dbt', 53, 'S.050')),
])
page(T, 'dbt', 54, [
    act('dbt54-3', '3. etkinlik', [10, 7.0, 83, 17.6], audio=AUD('dbt', 54, 'S.051')),
    RB('dbt54-4', '4. etkinlik', [10, 26.0, 82, 53.0], 'S.052', [13, 32.8, 45, 21.4], [13, 56.4, 62, 21.6]),
    act('dbt54-5', '5. etkinlik', [10, 78.8, 82, 12.6], audio=AUD('dbt', 54, 'S.053')),
])
dump('dk-u3', D, 0.7855, 'Ders Kitabı 1', U3(65, 94))
dump('dbt-u3', T, 0.6669, 'Dil Bilgisi ve Telaffuz Kitabı', U3(39, 54))
print('ok', len(D), len(T), sum(len(p['activities']) for p in D.values()), sum(len(p['activities']) for p in T.values()))
