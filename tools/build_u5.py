# Builds data/dk-u5.json (Ders Kitabı 1, 5. Ünite s.125–156) and data/dbt-u5.json (telaffuz s.74–91).
# usage: build_u5.py WORK   (WORK holds auto-dk.json / auto-dbt.json from prep_unit.py)
# Answers: from the book texts, the pictures and the listening scripts in the teacher's guide.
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
U = lambda a, b: [{'no': 5, 'title': 'Benim Şehrim', 'from': a, 'to': b}]
DBL = lambda p: f'Dil Bilgisi ve Telaffuz Kitabı s.{p}'
def under(b, n, y0, y1, ok, g):
    out, ww = [], words(b, n)
    for (t, x0, a, x1, e), nx in zip(ww, ww[1:] + [('',)]):
        if y0 <= a <= y1 and (ok(t) or clean(t) in ('otobüs', 'yaya') and clean(nx[0]).startswith(('durağı', 'geçid'))):
            if t[-1] in '.,!?': x1 -= (x1 - x0) / len(t)
            out.append(UL([round(x0, 2), round(e - .05, 2)], [round(x1, 2), round(e - .05, 2)], g=g))
    return out
page(D, 'dk', 125, [act('dk125-h', 'Üniteye Hazırlık', [7, 86.0, 87, 11.0])])

# ---- A. Nasıl Giderim?
page(D, 'dk', 126, [
    act('dk126-1', '1. ve 2. etkinlik', [5, 20.8, 90, 32.8], audio=AUD('dk', 126, 'S.075') + AUD('dk', 126, 'S.076')),
    act('dk126-3', '3. etkinlik', [5, 54.0, 90, 39.0], [B1(126, y, t) for y, t in ((65.9, 'üst geçit'), (70.5, 'trafik ışıkları'), (75.5, 'otobüs durağı'), (80.4, 'okul geçidi'), (85.4, 'cadde'), (90.4, 'yaya geçidi'))]),
])
STEM = ('müze', 'postane', 'banka', 'üst', 'geçit', 'geçid', 'durağı', 'durak', 'cadde', 'fatih')
MEK = lambda t: clean(t).lower().replace('i̇', 'i').startswith(STEM) or t in ('Oyuncak',)
U127 = [u for g, a, b in (('1', 41.5, 53.6), ('2', 75.2, 94.0)) for u in under('dk', 127, a, b, MEK, g)]
page(D, 'dk', 127, [
    act('dk127-4', '4. etkinlik', [5, 2.0, 91, 93.0], U127 + ON(128, *under('dk', 128, 26.0, 45.0, MEK, '3')), audio=AUD('dk', 127, 'S.077'),
        tiles=[[5, 2.0, 91, 93.0], {'r': [5, 3.0, 90, 42.6], 'page': 128}])
        | {'role': ROLES(('dk', 127, [7, 41.4, 85.6, 12.4]), ('dk', 127, [7, 75.6, 42.4, 18.8]), ('dk', 127, [50, 80.2, 43, 14.2]), ('dk', 128, [6.8, 26.4, 42.6, 18.6]), ('dk', 128, [50, 29.2, 43, 14.6]))},
])
page(D, 'dk', 128, [
    dict(act('dk128-4', '4. etkinlik', [5, 3.0, 90, 42.6], skip=True), alias={'page': 127, 'act': 'dk127-4'}),
    act('dk128-5', '5. etkinlik', [5, 46.0, 90, 48.8],
        [B1(128, y, t, x=x) for y, row in ((66.8, (('alt geçit', 40), ('okul geçidi', 60), ('üst geçit', 84))), (85.7, (('yaya geçidi', 17), ('trafik ışıkları', 40), ('otobüs durağı', 60), ('cadde', 84)))) for t, x in row]
        + [CK(88.2, 69.6), CK(23.0, 88.5), CK(44.8, 88.5), CK(66.4, 88.5), CK(88.2, 88.5)] + [NUM(53.6, 92.1, '42', 6, 2.6)]),
])
DD, YY = 53.7, 57.3
TF = [(13.3, 'Çocuklar ve Osman Dede müzeye gidiyorlar.'), (16.1, ''), (18.8, 'Duraktan müzeye kadar dört durak var.'), (21.6, ''), (24.3, ''), (27.1, ''), (29.8, ''),
      (32.5, 'Çocuklar notu Karagöz\'ün elinde buluyorlar.'), (35.3, 'Tabelada "Lütfen sessiz olunuz!" yazıyor.')]
page(D, 'dk', 129, [
    act('dk129-6', '6. etkinlik', [5, 2.0, 91, 34.6], [it for k, (y, t) in enumerate(TF) for it in [CK(YY if t else DD, y - .5, 2.2, g=str(k))] + ([B1(129, y, t, g=str(k))] if t else [])]),
    act('dk129-7', '7. etkinlik', [5, 37.6, 92, 57.4], [NUM(x, y, c, 3, 2.6) for x, y, c in ((9.4, 46.8, '2'), (39.0, 46.8, '4'), (69.1, 46.8, '5'), (39.0, 59.8, '6'), (69.1, 59.8, '3'))]
        + [B1(129, 75.7, 'Müzeye gidiyorlar.')] + LINES(B1, 129, (77.8, 79.9, 82.0, 84.1, 86.2, 88.3, 90.5, 92.6), (
            'Oyuncak Müzesi Durağı\'nda otobüsten iniyorlar.', 'Yaya geçidinden karşıya geçiyorlar.', 'Sonra sağa dönüyorlar ve postaneye kadar yürüyorlar.', 'Daha sonra müzeye giriyorlar.',
            'Çocuklar ve Osman Dede müzeyi geziyorlar.', 'Çocuklar eski ve yeni oyuncaklara bakıyorlar.', 'En son Karagöz\'ün elinde bir not buluyorlar.', 'Notta "Ali ve arkadaşlarını bekliyoruz." yazıyor.'))),
])
page(D, 'dk', 130, [
    act('dk130-8', '8. etkinlik', [5, 3.0, 90, 37.4], [B1(130, 20.5, 'müzeden çık ve sağa dön.', g='a')] + [B1(130, y, t, g='a') for y, t in zip((22.6, 24.8, 26.9, 29.0, 31.1, 33.2, 35.3, 37.5),
        ('Okulun önünden bankaya kadar', 'düz yürü. Sonra yaya geçidinden', 'yolun karşısına geç.', 'Daha sonra biraz düz git.', 'İşte orada!', 'Park, lokanta ile postanenin', 'arasında.'))]),
    act('dk130-gy', 'Gizemli Yolculuk', [3, 42.0, 96, 47.4], [B1(130, 58.5, 'Ali ve arkadaşlarını', x=52, g='ş'), B1(130, 60.6, 'bekliyoruz.', x=52, g='ş'), B1(130, 58.5, 'Karagöz ve Hacivat', x=75)]),
])
page(D, 'dk', 131, [
    act('dk131-1', 'Söz Varlığı 1 ve 2', [5, 9.0, 91, 26.4], audio=AUD('dk', 131, 'S.078') + AUD('dk', 131, 'S.079')),
    act('dk131-3a', 'Söz Varlığı 3 (a)', [5, 35.4, 91, 51.8], [LB(45, 87, y, t) for y, t in ((70.7, 'Sinema marketin önünde.'), (74.5, 'Market sinema ile eczanenin arasında.'), (78.3, 'Eczane marketin yanında.'),
        (82.1, 'Lokantanın arkasında kırtasiye var.'), (85.9, 'Müzenin sağında park var.'))]),
    act('dk131-3b', 'Söz Varlığı 3 (b)', [5, 87.2, 91, 7.6], [B1(131, 93.7, 'Kütüphane')]),
])
def AR(a, b, g):
    """the arrow of a road sign"""
    dx, dy = (b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1])
    ends = [[b[0] - 1.7 * dx + 1.7 * k * abs(dy), b[1] - 1.35 * dy + 1.35 * k * abs(dx)] for k in (-1, 1)]
    return [dict(UL(p, b, g=g), blue=True) for p in [a] + ends]
page(D, 'dk', 132, [
    act('dk132-1', 'Dinleme 1 ve 2', [5, 13.0, 90, 13.0], audio=AUD('dk', 132, 'S.080') + AUD('dk', 132, 'S.081')),
    act('dk132-3', 'Dinleme 3', [5, 26.0, 90, 32.8], [*AR([71.6, 43.7], [65.6, 43.7], '2'), B1(132, 44.2, 'Sola dön.', g='2'), *AR([68.6, 56.2], [68.6, 51.4], '3'), B1(132, 54.2, 'Düz git.', g='3')]),
    act('dk132-4', 'Dinleme 4', [5, 58.4, 90, 20.0], [NUM(x, 76.8, c, 3, 2.6) for x, c in ((15.35, '2'), (49.9, '4'), (67.4, '3'), (84.7, '5'))], audio=AUD('dk', 132, 'S.082')),
    act('dk132-5', 'Dinleme 5', [5, 78.4, 90, 16.8], [CIRC('dk', 132, 'c', (69.8, 91.7))] + ON(133, CIRC('dk', 133, 'a', (9.5, 7.1)), CIRC('dk', 133, 'b', (39.5, 13.5)), CIRC('dk', 133, 'c', (66.3, 20.4)), CIRC('dk', 133, 'c', (66.3, 27.4)), CIRC('dk', 133, 'b', (39.5, 33.8))),
        tiles=[[5, 78.4, 90, 16.8], {'r': [5, 2.4, 91, 34.8], 'page': 133}]),
], [link([26.8, 4.0, 32.0, 2.8], 'dbt', 75, DBL(75), {'act': 'dbt77-5'}, 'dbt75-1')])
page(D, 'dk', 133, [
    dict(act('dk133-5', 'Dinleme 5', [5, 2.4, 91, 34.8], skip=True), alias={'page': 132, 'act': 'dk132-5'}),
    act('dk133-6a', 'Dinleme 6 (a)', [5, 37.4, 91, 27.6], [CK(50.0, 63.5)], audio=AUD('dk', 133, 'S.083')),
    act('dk133-6b', 'Dinleme 6 (b)', [5, 65.0, 91, 31.4], [B1(133, 76.3, 'sola dön', g='2'), LN([53.6, 76.0], [58.6, 83.2], g='2'), B1(133, 82.0, 'aşağı in', g='3'), LN([53.6, 81.4], [62.6, 78.4], g='3'),
        LB(23.4, 49.4, 87.7, 'sağa dön', g='4'), LN([53.6, 87.0], [78.6, 77.4], g='4'), B1(133, 93.4, 'düz git', g='5'), LN([53.6, 92.9], [67.4, 92.6], g='5')]),
])
page(D, 'dk', 134, [
    act('dk134-7', 'Dinleme 7', [5, 3.4, 90, 26.4], [B1(134, 17.4, 'sınıftan çık ve', g='a'), B1(134, 19.6, 'koridorda düz git.', g='a'), B1(134, 21.7, 'sağa dön ve', g='b'), B1(134, 23.8, 'merdivenden aşağı in.', g='b'), B1(134, 25.9, 'büyük', g='c'), B1(134, 28.0, 'kapıdan bahçeye çık.', g='c')]),
    act('dk134-1', 'Söz Varlığı 1 ve 2', [5, 36.0, 90, 22.8], audio=AUD('dk', 134, 'S.084') + AUD('dk', 134, 'S.085')),
    act('dk134-3a', 'Söz Varlığı 3 (a)', [5, 58.4, 90, 37.2], [it for g, a, q, b, t in (('2', 72.7, 'Postane', 76.0, 'Postane bankanın güneyinde.'), ('3', 80.5, 'Hastane', 83.8, 'Hastane okulun kuzeyinde.'), ('4', 88.3, 'Sinema nerede?', 91.6, 'Sinema belediyenin doğusunda.')) for it in (B1(134, a, q, g=g + 'a'), B1(134, b, t, g=g + 'b'))]),
])
page(D, 'dk', 135, [
    act('dk135-3b', 'Söz Varlığı 3 (b)', [5, 3.4, 91, 26.4]),
    act('dk135-4', 'Söz Varlığı 4', [4, 30.4, 92, 65.0]),
])
page(D, 'dk', 136, [
    act('dk136-s', 'Şarkı Zamanı', [4, 14.0, 94, 71.0], audio=AUD('dk', 136, 'M.015')),
], [link([26.8, 9.2, 32.0, 2.8], 'dbt', 78, DBL(78), {'act': 'dbt80-5'}, 'dbt78-1'), link([28.4, 85.9, 32.0, 2.8], 'dbt', 81, DBL(81), {'act': 'dbt82-5b'}, 'dbt81-1')])
page(D, 'dk', 137, [
    act('dk137-1', 'Konuşma 1', [5, 9.0, 91, 48.6]) | {'role': ROLES(('dk', 137, [8.5, 40.8, 84, 13.4]))},
    act('dk137-2', 'Konuşma 2 (a)', [5, 58.0, 91, 37.4]),
])
page(D, 'dk', 138, [
    act('dk138-2b', 'Konuşma 2 (b)', [5, 3.0, 90, 36.6]),
    # the printed example does not fit its own pictures (market + hastane); the fitting sentence is shown below it
    act('dk138-1', 'Yazma 1', [5, 44.0, 90, 50.6], [TX([52.0, 56.6, 41.0, 2.4], 'Market hastanenin karşısında.'), B1(138, 67.7, 'Kütüphane parkın yanında'), LB(53.4, 88.2, 79.2, 'Müze eczanenin arkasında'), B1(138, 91.1, 'Postane okulun yanında')]),
])
page(D, 'dk', 139, [
    act('dk139-2a', 'Yazma 2 (a)', [5, 3.0, 91, 45.8], [B1(139, 26.8, 'nerede'), B1(139, 33.3, 'düz'), B1(139, 35.4, 'ileride'), B1(139, 37.5, 'yanında')]) | {'role': ROLES(('dk', 139, [7.4, 16.2, 37, 31.0]))},
    act('dk139-2b', 'Yazma 2 (b)', [5, 49.0, 91, 45.6], [B1(139, 72.7, 'biliyorum. Çok yakın.', g='a'), *[B1(139, y, t, g='a') for y, t in zip((74.8, 76.9, 79.0, 81.1), ('Buradan okula kadar düz git.', 'Sonra sağa dön.', 'Peynir okulun karşısında.', 'Büyük bir tabakta.'))],
        *[B1(139, y, t, g='b') for y, t in zip((83.3, 85.4, 87.5, 89.6, 91.7), ('Fare: Teşekkür ederim.', 'Kedi: Rica ederim.', 'Afiyet olsun!', 'Fare: Hoşça kal!', 'Kedi: Güle güle'))]]),
])

# ---- B. Ne ile Giderim?
page(D, 'dk', 140, [
    act('dk140-1', '1. etkinlik', [5, 16.4, 90, 16.4], audio=AUD('dk', 140, 'S.086') + AUD('dk', 140, 'S.087')),
    act('dk140-2', '2. etkinlik', [5, 33.4, 90, 28.4], [B1(140, 53.2, 'uçak'), B1(140, 55.8, 'metro', x=20), B1(140, 55.8, 'vapur', x=65), B1(140, 58.3, 'otobüs', x=54), B1(140, 58.3, 'tramvay', x=74)]),
    act('dk140-3', '3. etkinlik', [5, 65.4, 90, 29.0], [it for x, k, a, b in ((32, '2.', 'Eminönü', ''), (49, '5.', 'İstanbul', 'Havalimanı'), (67, '4.', 'Kız Kulesi', ''), (84, '3.', 'Sirkeci', 'Tren Garı'))
        for it in [NUM({32: 29.7, 49: 47.2, 67: 64.7, 84: 82.2}[x], 86.4, k, 4, 2.2, g=k), B1(140, 90.0, a, x=x, g=k)] + ([B1(140, 92.1, b, x=x, g=k)] if b else [])],
        audio=AUD('dk', 140, 'S.088'), tiles=[[5, 65.4, 90, 29.0], {'r': [5, 2.6, 91, 92.6], 'page': 141}, {'r': [8, 3.6, 87, 25.4], 'page': 142}], cols=1, nums=False)
        | {'role': ROLES(('dk', 141, [7, 32.4, 42.6, 17.2]), ('dk', 141, [50, 31.8, 43, 18.8]), ('dk', 141, [7, 79.8, 42.4, 14.6]), ('dk', 141, [50, 74.2, 43, 20.4]), ('dk', 142, [46, 6.2, 46, 20.2]))},
])
page(D, 'dk', 141, [dict(act('dk141-3', '3. etkinlik', [5, 2.6, 91, 92.6], skip=True), alias={'page': 140, 'act': 'dk140-3'})])
page(D, 'dk', 142, [
    dict(act('dk142-3', '3. etkinlik', [8, 3.6, 87, 25.4], skip=True), alias={'page': 140, 'act': 'dk140-3'}),
    act('dk142-4a', '4. etkinlik (a)', [5, 29.4, 91, 65.2], [NUM(x, y, c, 3, 2.6) for x, y, c in ((17.1, 54.2, '1'), (56.4, 73.2, '2'), (40.9, 73.4, '3'), (82.2, 55.4, '4'), (80.6, 44.6, '5'))]
        + [B1(142, 78.8, 'İstanbul', x=37, g='1'), B1(142, 78.8, "Eminönü'ne", x=70, g='1'), B1(142, 83.2, "Sirkeci Tren Garı'nı"), B1(142, 87.8, "İstanbul Boğazı'nı ve Kız Kulesi'ni"), B1(142, 92.3, "İstanbul Havalimanı'na")]),
])
page(D, 'dk', 143, [
    act('dk143-4b', '4. etkinlik (b)', [5, 2.8, 91, 22.6], [CK(x, 15.4) for x in (13.75, 42.75, 57.2, 86.2)] + [B1(143, 19.3, 'balıkçı teknesi, gemi, vapur,', g='a'), B1(143, 21.4, 'tren, metro', g='a'), B1(143, 23.5, 've uçak', g='a')]),
    act('dk143-5', '5. etkinlik', [5, 25.6, 91, 69.6], [B1(143, y, t) for y, t in ((47.7, "Onlar İstanbul'u Hürkuş'la geziyorlar"), (56.6, "Eminönü'nde balık-ekmek yenir"), (65.5, 'Metro trenden daha hızlı'), (74.5, "Kız Kulesi'ne vapurla gidilir"),
        (83.4, 'Karagöz yemek yemek istiyor'), (92.3, "Onlar uçakları İstanbul Havalimanı'nda görüyorlar"))]),
])
page(D, 'dk', 144, [
    act('dk144-6', '6. etkinlik', [5, 3.4, 90, 23.6]),
    act('dk144-1', 'Söz Varlığı 1', [5, 32.4, 90, 62.0], [B1(144, y, t, x=x) for y, row in ((78.3, ('otobüs', 'metro', 'uçak', 'vapur')), (91.4, ('araba', 'tramvay', 'balon', 'gemi'))) for t, x in zip(row, (17, 38.9, 60.9, 82.9))]
        + ON(145, *[B1(145, y, t, x=x) for y, x, t in ((13.9, 25, 'Otobüs kara yolunda gider'), (18.5, 25, 'Metro demir yolunda gider'), (5.0, 65, 'Uçak'), (9.3, 65, 'Helikopter havada uçar'), (13.9, 65, 'Vapur'), (18.5, 65, 'Sandal denizde yüzer'))]),
        audio=AUD('dk', 144, 'S.089') + AUD('dk', 144, 'S.090'), tiles=[[5, 32.4, 90, 62.0], {'r': [5, 2.0, 91, 18.6], 'page': 145}]),
])
def SM(pts, k=8):
    """a smooth curve through the points (Catmull-Rom)"""
    P_ = [pts[0]] + pts + [pts[-1]]; out = []
    for a, b, c, d in zip(P_, P_[1:], P_[2:], P_[3:]):
        for i in range(k):
            t = i / k; out.append([round(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3), 2) for j in (0, 1)])
    return out + [pts[-1]]
Z = lambda s: [[round(5 + x * 41 / 1100, 2), round(23.5 + (y - 873) * 34 / 1162, 2)] for x, y in (map(float, q.split(',')) for q in s.split())]
WAY = {
 '2': '285,1213 370,1205 440,1172 530,1150 620,1150 700,1172 742,1215 740,1280 700,1345 640,1385 550,1415 470,1450 420,1500 380,1560 362,1630 385,1690 440,1718 520,1728 600,1728 660,1715 710,1680 760,1645 818,1640',
 '3': '285,1417 370,1398 440,1380 500,1380 530,1405 525,1445 480,1510 420,1580 370,1650 338,1720 345,1765 400,1782 480,1772 560,1745 600,1710 605,1660 592,1610 590,1570 620,1530 670,1490 692,1450 680,1400 640,1355 580,1325 525,1300 508,1272 525,1248 580,1232 660,1225 740,1222 818,1217',
 '4': '285,1630 350,1618 420,1615 500,1630 590,1642 660,1640 715,1615 750,1560 760,1490 760,1420 740,1360 700,1322 640,1318 580,1328 500,1342 420,1350 350,1342 315,1300 305,1230 318,1160 360,1105 430,1060 520,1030 620,1010 720,1002 818,1000',
 '5': '285,1912 380,1910 470,1903 560,1888 650,1870 710,1848 745,1815 735,1785 690,1760 640,1742 590,1715 540,1670 490,1615 440,1560 400,1490 370,1410 362,1330 372,1250 392,1170 430,1105 480,1072 530,1072 575,1105 605,1160 612,1220 608,1290 595,1360 592,1430 610,1475 650,1500 700,1500 730,1475 770,1445 818,1437'}
page(D, 'dk', 145, [
    dict(act('dk145-1', 'Söz Varlığı 1', [5, 2.0, 91, 18.6], skip=True), alias={'page': 144, 'act': 'dk144-1'}),
    act('dk145-2', 'Söz Varlığı 2', [4, 20.4, 92, 37.0], [it for g, y, c, a, a2, b in (('2', 33.6, '#1d5fc0', 'Önce gemiye binerim.', "Kız Kulesi'ne giderim.", 'Sonra gemiden inerim. Daha sonra kuleyi gezerim.'), ('3', 40.3, '#1f8a3b', 'Önce trene binerim.', "Anıtkabir'e giderim.", "Sonra trenden inerim. Daha sonra Anıtkabir'i gezerim."),
        ('4', 47.0, '#8e3fb8', 'Önce uçağa binerim.', "İstanbul Boğazı'na giderim.", "Sonra uçaktan inerim. Daha sonra Boğaz'ı gezerim."), ('5', 53.7, '#c2185b', 'Önce minibüse binerim.', 'Havalimanına giderim.', 'Sonra minibüsten inerim. Daha sonra uçakları izlerim.'))
        for it in [dict(u, blue=True, color=c) for u in PATH(SM(Z(WAY[g]), 3), g)] + [LB(45.8, 66.0, y, a, g=g), LB(70.0, 92.6, y, a2, g=g), LB(45.8, 92.6, y + 2.13, b, g=g)]]),
    act('dk145-3a', 'Söz Varlığı 3 (a)', [5, 57.6, 91, 37.6]) | {'role': ROLES(('dk', 145, [16.5, 80.0, 70, 14.0]))},
])
page(D, 'dk', 146, [
    act('dk146-3b', 'Söz Varlığı 3 (b)', [5, 2.4, 90, 40.2], [B1(146, 26.5, 'Affedersiniz'), B1(146, 28.8, 'çekerim'), B1(146, 33.2, 'alır'), LB(23.0, 34.6, 37.7, 'Teşekkür', g='t'), LB(35.4, 47.4, 37.7, 'ederim', g='t'), B1(146, 40.0, 'Rica')])
        | {'role': ROLES(('dk', 146, [15.5, 24.6, 72, 16.4]))},
    act('dk146-4', 'Söz Varlığı 4', [5, 44.0, 91, 44.0], LINES(B1, 146, (71.2, 73.3, 75.4, 77.5, 79.6, 81.8, 83.9, 86.0), ('Ben önce otobüse binerim.', 'Ala-Too Meydanı\'na giderim.', 'Orada arkadaşlarımla buluşurum.', 'Meydanda fotoğraf çekerim.', 'Sonra minibüse binerim ve Oş Pazarı\'na giderim.',
        'Pazarda meyve ve ekmek alırım.', 'Daha sonra taksiye binerim.', 'Taksiyle eve gelirim.'), g='a')),
], [link([26.8, 90.3, 32.0, 2.8], 'dbt', 83, DBL(83), {'act': 'dbt86-9'}, 'dbt83-1')])
page(D, 'dk', 147, [
    act('dk147-1', 'Dinleme 1', [5, 8.6, 92, 29.0], [LB(a, b, y, t, g=g) for g, y, x, p, q in (('2', 31.4, 51.9, 'Bisiklet yavaştır.', 'Uçak hızlıdır.'), ('3', 36.4, 7.6, 'Otobüs karada gider.', 'Uçak havada gider.'), ('4', 36.4, 51.9, 'Otobüs büyüktür.', 'Bisiklet küçüktür.')) for a, b, t in ((x, x + 18.2, p), (x + 22.6, x + 40.4, q))]),
    act('dk147-2', 'Dinleme 2', [5, 38.2, 92, 23.8], [B1(147, 58.3, 'ilginç ulaşım araçları hakkında.', g='a'), B1(147, 60.9, 'Metinde amfibüs ve rikşa var', g='a')]),
    act('dk147-3', 'Dinleme 3', [5, 62.4, 92, 32.6], [B1(147, 73.8, 'Merhaba', x=20), B1(147, 73.8, 'hoş geldiniz', x=70), B1(147, 76.9, 'Alo', x=18), B1(147, 76.9, 'yayınlar', x=45), B1(147, 79.9, 'Teşekkür ederim'), B1(147, 82.9, 'Benim adım'), B1(147, 85.9, 'hoş geldin'),
        B1(147, 89.0, 'İyi günler', x=40), B1(147, 89.0, 'selamlar', x=66), B1(147, 92.0, 'Hoşça kalın')], audio=AUD('dk', 147, 'S.091')),
])
WT = lambda x, y, t, w=9.6, g=None, c='#fff': dict(NUM(x, y, t, w, 1.75, g=g), color=c)
page(D, 'dk', 148, [
    act('dk148-4', 'Dinleme 4', [5, 2.6, 91, 33.2], [WT(20.9, 11.7, "Budapeşte'de", 8.6, None, '#123a7a'), WT(31.8, 11.9, 'on bir', 7, c='#123a7a'), WT(39.9, 18.2, 'on iki', 6), WT(35.4, 27.2, 'ilginç ulaşım', 9, 'k', '#123a7a'), WT(35.6, 28.5, 'araçları', 7, 'k', '#123a7a'),
        WT(25.9, 32.6, 'Maarif Yollarda', 10.4, 'r', '#123a7a'), WT(16.6, 25.7, 'Budapeşte', 8.6), WT(13.9, 18.9, "Dakka'da", 7.4)]),
    act('dk148-5a', 'Dinleme 5 (a)', [5, 36.0, 91, 24.2], [it for g, y, n, a in (('1', 46.6, 'Apama', 'rikşayı'), ('2', 56.0, 'Zoltan', 'amfibüsü')) for it in (B1(148, y, n, x=30, g=g), LB(43.8, 59.0, y, n, g=g), LB(60.2, 80.6, y, a, g=g))]),
    act('dk148-5b', 'Dinleme 5 (b)', [5, 60.2, 91, 35.0], [B1(148, 77.0, '2, 4, 7, 8, 10, 12'), B1(148, 93.8, '1, 3, 5, 6, 9, 11')]),
])
page(D, 'dk', 149, [
    act('dk149-6', 'Dinleme 6', [5, 3.4, 91, 43.4], [B1(149, 21.1, 'yayınlar', x=35), B1(149, 21.1, 'bulduk', x=65), B1(149, 23.4, 'görüşüyorum'), B1(149, 25.7, 'Azamat'), B1(149, 27.9, 'Azamat'), B1(149, 30.2, "on iki yaşındayım. Bişkek'te yaşıyorum.", g='b'), B1(149, 32.3, 'Maarif okuluna gidiyorum. 7. sınıf öğrencisiyim', g='b'),
        B1(149, 34.6, 'ederim'), B1(149, 36.8, 'marşrutkayı', x=25), B1(149, 36.8, 'Marşrutka küçük bir minibüstür.', x=60, g='m'), B1(149, 39.0, 'Bişkek\'te insanlar işe ve okula marşrutkayla gider', g='m'), B1(149, 41.2, "Bişkek'e"), B1(149, 43.5, 'İyi yayınlar')])
        | {'role': ROLES(('dk', 149, [11, 17.0, 78, 27.4]))},
    act('dk149-1a', 'Söz Varlığı 1', [5, 55.6, 91, 37.4], [B1(149, 91.0, "Japonya'daki rikşa", x=25), B1(149, 91.0, "Meksika'daki rikşa", x=75)], tiles=[[5, 55.6, 91, 37.4], {'r': [5, 5.6, 90, 25.0], 'page': 150}]),
])
VEH = ((12.7, 'araba'), (37.6, 'amfibüs'), (50.0, 'tramvay'), (62.4, 'vapur'), (74.7, 'minibüs'), (87.1, 'helikopter'))
KIM = {'araba': 82.0, 'amfibüs': 82.0, 'tramvay': 38.8, 'vapur': 60.4, 'minibüs': 82.0, 'helikopter': 17.0}
page(D, 'dk', 150, [
    dict(act('dk150-1b', 'Söz Varlığı 1', [5, 5.6, 90, 25.0], skip=True), alias={'page': 149, 'act': 'dk149-1a'}),
    act('dk150-2', 'Söz Varlığı 2', [5, 31.4, 91, 62.6], [it for x, t in VEH for it in (B1(150, 46.4, t, x=x, g=t), LN([x, 47.6], [KIM[t] + {'araba': -2.4, 'minibüs': 1.2, 'amfibüs': -4.6}.get(t, 0), 54.2], g=t))]
        + [B1(150, y, t, x=x) for y, x, t in ((78.0, 65, 'Arabayı şoför sürer/ kullanır'), (82.7, 25, 'Amfibüsü şoför sürer/ kullanır'), (82.9, 65, 'Tramvayı makinist sürer/ kullanır'), (87.3, 25, 'Vapuru kaptan kullanır'), (87.6, 65, 'Minibüsü şoför sürer/ kullanır'), (92.0, 45, 'Helikopteri pilot kullanır'))]),
])
page(D, 'dk', 151, [
    act('dk151-s', 'Şarkı Zamanı', [4, 15.6, 92, 39.0], audio=AUD('dk', 151, 'M.016')),
    act('dk151-1', 'Konuşma 1', [5, 70.4, 91, 24.6], [LB(29.6, 35.4, 85.5, 'Bişkek', h=1.45)] + ON(152, B1(152, 6.0, "Emre, nasılsın? Ben Bişkek'te yaşıyorum. Sen nerede yaşıyorsun?", g='a'), B1(152, 8.3, "Merhaba! İyiyim, teşekkür ederim. Ben Ankara'da yaşıyorum.", g='b'),
        B1(152, 10.4, 'Ankara çok büyük bir şehir. Senin şehrinde hangi ulaşım araçları var?', g='b'), B1(152, 12.7, 'Otobüs, minibüs ve taksi var. Ben okula otobüsle gidiyorum. Peki, sen?', g='c'), B1(152, 14.9, 'Ben okula metroyla gidiyorum. Metro çok hızlı.', g='d'), B1(152, 17.1, 'Görüşmek üzere. Hoşça kal!', g='d')),
        tiles=[[5, 70.4, 91, 24.6], {'r': [5, 4.0, 90, 14.6], 'page': 152}]),
], [link([26.8, 5.2, 32.0, 2.8], 'dbt', 87, DBL(87), {'act': 'dbt89-5'}, 'dbt87-1'), link([27.2, 58.2, 32.0, 2.8], 'dbt', 90, DBL(90), {'act': 'dbt91-5b'}, 'dbt90-1')])
page(D, 'dk', 152, [
    dict(act('dk152-1', 'Konuşma 1', [5, 4.0, 90, 14.6], skip=True), alias={'page': 151, 'act': 'dk151-1'}),
    act('dk152-2a', 'Konuşma 2 (a ve b)', [5, 20.8, 90, 49.4]),
    act('dk152-2c', 'Konuşma 2 (c)', [5, 70.2, 90, 25.0], LINES(B1, 152, (76.3, 78.4, 80.5, 82.6, 84.7, 86.8, 89.0, 91.1, 93.2), ("Merhaba arkadaşlar, ben Bişkek'te yaşıyorum.", 'Şehrimde hava, kara ve demir yolu', 'taşıtları var. Bu araçlar: uçak, tren,', 'otobüs, minibüs, araba ve taksi.',
        'Bişkek\'te deniz yok. Gemi ve vapur da yok.', 'Manas Havalimanı şehre yakın.', 'Ben okula otobüsle giderim.', 'Bazen bisiklete binerim.', 'En çok otobüse ve minibüse binerim.'), g='a')),
])
page(D, 'dk', 153, [
    act('dk153-1a', 'Yazma 1 (a)', [5, 8.6, 91, 51.4], [B1(153, 42.6, "13.30'da"), B1(153, 44.9, "13.30'da"), B1(153, 49.4, 'alabilirsiniz'), B1(153, 51.7, 'Tavşan Tavşi.'), B1(153, 56.2, 'teşekkür ederim')]) | {'role': ROLES(('dk', 153, [7.6, 36.6, 84, 22.2]))},
    act('dk153-1b', 'Yazma 1 (b)', [5, 60.2, 91, 34.0], [B1(153, 69.5, 'Bişkek', x=30, g='b'), B1(153, 69.5, 'Oş', x=55, g='b'), B1(153, 72.8, '15.01.2027', x=35, g='b'), B1(153, 72.8, '08.30', x=55, g='b'), B1(153, 77.8, 'Azamat Asanov', g='b'),
        B1(153, 84.0, 'Merhaba. Oş otobüsü saat kaçta kalkar?', g='1'), B1(153, 86.1, 'Bir bilet alabilir miyim?', g='1'), B1(153, 88.4, "Otobüs saat 08.30'da kalkar. Adınızı söyler misiniz?", g='2'), B1(153, 90.7, 'Teşekkür ederim. Buyurun biletiniz. İyi yolculuklar!', g='2')]),
])
# ---- C. Trafik Haftası (TRT Çocuk). The cartoon is not on the site; only what the pictures and the traffic rules tell is answered.
page(D, 'dk', 154, [
    act('dk154-1', '1. etkinlik', [6, 8.8, 89, 22.4], [CK(42.0, 29.7)]),
    act('dk154-2', '2. etkinlik', [6, 30.8, 89, 22.0], [CIRC('dk', 154, 'c', (68, 44.2)), CIRC('dk', 154, 'a', (9.8, 50.6)), B1(154, 48.9, 'sağından')]),
    act('dk154-3', '3. etkinlik', [6, 53.2, 89, 35.8], [it for g, y, x, bx, cx, cy, t in (('1', 58.6, 25, None, 24.8, 62.3, 'dur'), ('2', 58.6, 70, None, 69.4, 69.2, 'hazırlan'), ('3', 75.1, 50, None, 47.1, 85.6, 'geç')) for it in (B1(154, y, t, x=x, g=g), EL([cx - 1.9, cy - 1.45, 3.8, 2.9], g=g))]),
    act('dk154-4', '4. etkinlik', [32, 89.2, 63, 8.4]),
])
page(D, 'dk', 155, [act('dk155-g', 'Yarışma Zamanı', [6, 2.2, 88, 92.4])])
page(D, 'dk', 156, [act('dk156-p', 'Proje Zamanı', [3, 2.0, 94, 94.0])])

# =================================================================== DİL BİLGİSİ VE TELAFFUZ — 5. ÜNİTE
RB = lambda i, l, r, code, *boxes, **k: act(i, l, r, audio=AUD('dbt', int(i[3:5]), code)) | {'role': ROLES(*[('dbt', int(i[3:5]), b) for b in (boxes or [r])], **k)}
page(T, 'dbt', 74)
page(T, 'dbt', 75, [
    RB('dbt75-1', '1. etkinlik', [9, 19.4, 80, 47.0], 'S.069', [11.4, 42.4, 35.2, 23.0], [51.6, 45.4, 35.4, 20.0]),
    act('dbt75-2', '2. etkinlik', [9, 66.6, 80, 23.2], [BT(75, 85.7, 'Evden parka kadar', g='a'), BT(75, 88.1, 'bisikletle gidiyorum.', g='a')]),
])
YOL = {'1': ('Önce markete kadar düz yürü. Sonra sola dön ve kütüphaneye git.', 'Daha sonra yaya geçidinden karşıya geç. Okul, müzenin yanında.')}
page(T, 'dbt', 76, [
    act('dbt76-3', '3. etkinlik', [11, 11.6, 81, 41.4]),
    act('dbt76-4', '4. etkinlik', [11, 53.0, 81, 39.0], [BT(76, 88.5, 'Önce düz yürü ve sola dön. Kütüphaneye kadar git. Yaya geçidinden', g='1'), BT(76, 90.1, 'karşıya geç. Sonra sola dön. Okul, müzenin yanında.', g='1')]
        + ON(77, BT(77, 11.7, 'Önce düz yürü ve sola dön. Kütüphaneye kadar git. Sonra tekrar sola dön.', g='2'), BT(77, 13.3, 'Postaneye kadar yürü. Banka, postanenin yanında.', g='2'),
            BT(77, 19.4, 'Önce düz yürü ve sola dön. Müzeye kadar git. Sonra yaya geçidinden', g='3'), BT(77, 20.9, 'sağ tarafa geç. Eczane, parkın yanında.', g='3'),
            BT(77, 27.1, 'Önce düz yürü ve sola dön. Müzeye kadar git. Sonra tekrar sola dön.', g='4'), BT(77, 28.6, 'Okula kadar yürü. Hastane, okulun yanında.', g='4')),
        tiles=[[11, 53.0, 81, 39.0], {'r': [9, 6.8, 80, 23.4], 'page': 77}]),
])
page(T, 'dbt', 77, [
    dict(act('dbt77-4', '4. etkinlik', [9, 6.8, 80, 23.4], skip=True), alias={'page': 76, 'act': 'dbt76-4'}),
    act('dbt77-5', '5. etkinlik', [9, 31.6, 80, 54.0], LINES(BT, 77, (71.7, 73.8, 76.1, 78.2, 80.5, 82.6), ('Ben evden çıkarım ve sağa dönerim.', 'Evden parka kadar düz yürürüm.', 'Sonra yaya geçidinden karşıya geçerim.', 'Daha sonra sola dönerim.', 'Marketten okula kadar 100 metre yürürüm.', 'Okulum, kütüphanenin yanında.'), g='a')),
])
page(T, 'dbt', 78, [
    RB('dbt78-1', '1. etkinlik', [11, 20.8, 81, 47.8], 'S.070', [13.8, 47.0, 35.6, 19.6], [54.2, 43.6, 35.6, 24.4]),
    act('dbt78-2', '2. etkinlik', [11, 72.6, 81, 16.4]),
])
page(T, 'dbt', 79, [
    act('dbt79-3', '3. etkinlik', [9, 11.6, 80, 47.4]),
    act('dbt79-4a', '4. etkinlik (a)', [9, 60.6, 80, 32.6], [BT(79, 81.1, 'Ayşe çantadaki kitabı veriyor.'), BT(79, 91.4, 'Okuldaki öğrenciler öğle yemeği yiyorlar.')]),
])
page(T, 'dbt', 80, [
    act('dbt80-4b', '4. etkinlik (b)', [11, 6.8, 81, 17.8], [BT(80, 18.5, 'Okuldaki kütüphanede ders çalışıyorum.'), BT(80, 22.6, 'Dedem bahçedeki yaprakları süpürüyor.')]),
    act('dbt80-5', '5. etkinlik', [11, 26.4, 81, 61.0], [BT(80, y, t) for y, t in ((68.8, 'Soldaki kapı kapalı.'), (72.9, 'Vazodaki çiçekler çok güzel.'), (77.0, 'Sınıftaki öğrenciler ders dinliyorlar.'), (81.1, 'Yataktaki çocuk uyuyor.'), (85.2, 'Kütüphanedeki çocuk ders çalışıyor.'))]),
])
page(T, 'dbt', 81, [
    act('dbt81-1', '1. etkinlik', [9, 12.6, 80, 20.8], audio=AUD('dbt', 81, 'S.071')),
    act('dbt81-2', '2. etkinlik', [9, 33.6, 80, 37.0], audio=AUD('dbt', 81, 'S.072')),
    act('dbt81-3', '3. etkinlik', [9, 72.6, 80, 16.4], audio=AUD('dbt', 81, 'S.073')),
])
RID = lambda x0, x1, ys, t: [LB(x0, x1, y, s, g='b') for y, s in zip(ys, t.split('|'))]
page(T, 'dbt', 82, [
    RB('dbt82-4', '4. etkinlik', [11, 6.8, 81, 52.0], 'S.074', [13.8, 15.2, 48, 21.6], [13.8, 42.2, 44, 15.4]),
    act('dbt82-5a', '5. etkinlik (a)', [11, 61.4, 39.6, 22.4], [BT(82, 79.5, 'Resim sınıfı.')], audio=AUD('dbt', 82, 'S.075')),
    act('dbt82-5b', '5. etkinlik (b)', [51, 61.4, 41, 22.4], RID(54.8, 88.4, (73.2, 75.1, 76.9, 78.75, 80.6), 'Evimin yanında,|Okulumun arkasında.|Orada top oynarız.|Bil bakalım arkadaşım!|Park.')),
])

# ---- B. Ne ile Giderim?
page(T, 'dbt', 83, [
    RB('dbt83-1', '1. etkinlik', [9, 21.8, 80, 51.2], 'S.076', [11.8, 31.0, 40, 18.4], [11.8, 54.0, 40, 18.0]),
    act('dbt83-2', '2. etkinlik', [9, 73.4, 80, 21.0]),
])
C6 = {'otobüs': 40, 'metro': 51, 'araba': 62, 'vapur': 73, 'bisiklet': 84}
ROWY = {'hızlı': 46.4, 'yavaş': 53.6, 'küçük': 60.8, 'büyük': 68.2}
page(T, 'dbt', 84, [
    act('dbt84-3', '3. etkinlik', [11, 14.8, 81, 15.0], [BT(84, 26.4, 'Otobüs, vapurdan', g='a'), BT(84, 28.0, 'daha hızlı.', g='a')]),
    act('dbt84-4a', '4. etkinlik (a)', [11, 30.4, 81, 41.6], [it for (t, x), r in zip(C6.items(), (('hızlı', 'büyük'), ('hızlı', 'büyük'), ('hızlı', 'küçük'), ('yavaş', 'büyük'), ('yavaş', 'küçük'))) for it in [BT(84, 42.6, t, x=x, g=t)] + [CK(x, ROWY[q], 3.4, g=t) for q in r]]),
    act('dbt84-4b', '4. etkinlik (b)', [11, 72.2, 81, 21.6], [BT(84, y, t, x=x) for y, x, t in ((84.7, 28, 'hızlı'), (88.6, 30, 'Metro, vapurdan daha hızlıdır.'), (92.5, 30, 'Araba hızlı ve küçüktür.'), (76.8, 70, 'Araba, otobüsten daha küçüktür.'), (80.8, 70, 'Vapur yavaş ve büyüktür.'),
        (84.7, 70, 'Vapur, arabadan daha büyüktür.'), (88.6, 70, 'Bisiklet yavaş ve küçüktür.'), (92.5, 70, 'Bisiklet en yavaş ulaşım aracıdır.'))]),
])
page(T, 'dbt', 85, [
    act('dbt85-5', '5. etkinlik', [9, 11.6, 80, 23.0], [BT(85, 33.1, 'minibüsle')]),
    act('dbt85-6', '6. etkinlik', [9, 35.6, 81, 29.0]),
    act('dbt85-7', '7. etkinlik', [9, 65.2, 81, 28.4], [BT(85, 91.6, "Somali'den Türkiye'ye uçakla giderim.")] + ON(86, BT(86, 27.9, 'Parka bisikletle giderim.', x=30), BT(86, 27.9, 'Evden müzeye tramvayla giderim.', x=70), BT(86, 50.9, "Eminönü'ne vapurla giderim.", x=30), BT(86, 50.9, 'Okuldan tiyatroya arabayla giderim.', x=70)),
        tiles=[[9, 65.2, 81, 28.4], {'r': [11, 6.6, 81, 46.0], 'page': 86}]),
])
page(T, 'dbt', 86, [
    dict(act('dbt86-7', '7. etkinlik', [11, 6.6, 81, 46.0], skip=True), alias={'page': 85, 'act': 'dbt85-7'}),
    act('dbt86-8', '8. etkinlik', [11, 52.6, 81, 22.6], [BT(86, 62.4, 'la'), BT(86, 65.9, 'dan', x=36), BT(86, 65.9, 'la', x=69), BT(86, 67.7, 'le'), LB(29.2, 33.4, 69.4, 'den', g='u'), LB(34.2, 38.8, 69.4, 'daha', g='u'), BT(86, 69.4, 'ye', x=63), BT(86, 69.4, 'yle', x=84), BT(86, 72.9, 'ile')]),
    act('dbt86-9', '9. etkinlik', [11, 75.2, 81, 17.0], [BT(86, 81.8, 'Okula otobüsle geliyor.'), BT(86, 85.9, 'En yavaş araç bisiklettir.'), BT(86, 89.9, 'En büyük araç gemidir.')]),
])
page(T, 'dbt', 87, [
    RB('dbt87-1', '1. etkinlik', [9, 16.0, 80, 47.6], 'S.077', [11.4, 39.8, 35.4, 22.2], [51.6, 42.2, 35.4, 17.4]),
    act('dbt87-2', '2. etkinlik', [9, 64.2, 80, 21.0]),
])
page(T, 'dbt', 88, [act('dbt88-3', '3. etkinlik', [11, 11.6, 81, 76.0])])
page(T, 'dbt', 89, [
    act('dbt89-4', '4. etkinlik', [9, 7.0, 80, 39.4], [BT(89, 20.5, 'yukarı', x=42), BT(89, 20.5, 'aşağı', x=69), BT(89, 29.9, 'ileri'), BT(89, 31.5, 'geri'), BT(89, 42.5, 'içeri', x=35), BT(89, 42.5, 'dışarı', x=72)]),
    act('dbt89-5', '5. etkinlik', [9, 46.4, 82, 40.0], [BT(89, 68.1, 'dışarı'), BT(89, 70.1, 'aşağı'), BT(89, 72.2, 'yukarı'), BT(89, 74.2, 'ileri'), BT(89, 76.3, 'geri')]),
])
page(T, 'dbt', 90, [
    act('dbt90-1', '1. etkinlik', [11, 12.6, 81, 20.8], audio=AUD('dbt', 90, 'S.078')),
    act('dbt90-2', '2. etkinlik', [11, 34.0, 81, 31.0], audio=AUD('dbt', 90, 'S.079')),
    act('dbt90-3', '3. etkinlik', [11, 66.6, 81, 23.0], audio=AUD('dbt', 90, 'S.080')),
])
page(T, 'dbt', 91, [
    RB('dbt91-4', '4. etkinlik', [9, 6.8, 80, 63.4], 'S.081', [11.8, 15.8, 43.4, 15.4], [11.8, 33.6, 43, 12.0], [11.8, 51.2, 53, 17.6]),
    act('dbt91-5a', '5. etkinlik (a)', [9, 70.6, 39.6, 23.0], [LB(11.8, 45.6, 89.15, 'Tren.')], audio=AUD('dbt', 91, 'S.082')),
    act('dbt91-5b', '5. etkinlik (b)', [49, 70.6, 40, 23.0], RID(52.2, 85.8, (81.8, 83.65, 85.5, 87.35, 89.2), 'Kanatları var, kuş değil.|Havada uçar, çok hızlı gider.|Onu pilot kullanır.|Bil bakalım arkadaşım!|Uçak.')),
])
dump('dk-u5', D, 0.7855, 'Ders Kitabı 1', U(125, 156))
dump('dbt-u5', T, 0.6669, 'Dil Bilgisi ve Telaffuz Kitabı', U(74, 91))
print("ok", len(D), len(T))
