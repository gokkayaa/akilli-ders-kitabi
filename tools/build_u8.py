# Builds data/dk2-u8.json (Ders Kitabı 2, 8. Ünite s.73–98) and data/dbt-u8.json (telaffuz s.121–132).
# usage: build_u8.py WORK   (WORK holds auto-dk2.json / auto-dbt.json from prep_unit.py)
# Answers: from the book texts, the pictures and the listening scripts in the teacher's guide checked against the slides (their mistakes are not taken over).
import sys
from kit import *
from roles import ROLES
from shapes import *
W = sys.argv[1]
load(f'{W}/auto-dk2.json', f'{W}/auto-dbt.json')
D, T = {}, {}
B2 = lambda n, y, text, **k: BL(f'dk2{n}', y, text, **k)
BT = lambda n, y, text, **k: BL(f'dbt{n}', y, text, **k)
U8 = lambda a, b: [{'no': 8, 'title': 'Geçmiş Olsun', 'from': a, 'to': b}]
DBL = lambda p: f'Dil Bilgisi ve Telaffuz Kitabı s.{p}'

page(D, 'dk2', 73, [act('dk2-73-h', 'Üniteye Hazırlık', [7, 86.5, 87, 10.5])])

# ---- A. Geçmiş Olsun — Okuma. Text (3. etkinlik): s.75 + the top of s.76
page(D, 'dk2', 74, [
    act('dk2-74-1', '1. etkinlik', [5, 16.5, 90, 31.3], audio=AUD('dk2', 74, 'S.122') + AUD('dk2', 74, 'S.123')),
    act('dk2-74-2', '2. etkinlik', [5, 48.0, 90, 48.0], [
        CIRC('dk2', 74, w, p) for w, p in (('ambulans', (11.5, 65)), ('hemşire', (33.7, 65)), ('hastane', (67, 65)), ('sedye', (77.6, 65)),
                                            ('reçete', (24.2, 83)), ('eczane', (33.7, 83)), ('doktor', (66.6, 83)), ('ilaç', (88.6, 83)))]
        + [NUM(x, y, c, 3.2, 2.6, g='şifre') for x, y, c in ((43.1, 89.9, 'G'), (51.5, 89.9, 'Ç'), (55.6, 89.9, 'M'), (64, 89.9, 'Ş'),
                                                             (47.3, 93.2, 'O'), (51.5, 93.2, 'L'), (55.6, 93.2, 'S'), (64, 93.2, 'N'))]),
])
X75 = dict(d=36.8, z=60.9, e=72.6, a=84.8)
page(D, 'dk2', 75, [
    act('dk2-75-3', '3. etkinlik', [5, 2.0, 92, 93.5],
        [CK(36.8, 12.9), CK(X75['d'], 15.9, g='go'), CK(X75['z'], 15.9, g='go'), CK(X75['e'], 15.9, g='go'), CK(X75['a'], 15.9, g='go'), CK(36.8, 19.1), CK(36.8, 22.1)],
        audio=AUD('dk2', 75, 'S.124'), tiles=[[5, 2.0, 92, 93.5], {'r': [5, 2.8, 90, 36.8], 'page': 76}], cols=2, nums=False)
        | {'role': ROLES(('dk2', 75, [5, 47.0, 92, 48.5]), ('dk2', 76, [6, 22.8, 43, 16.4]), ('dk2', 76, [49, 21.3, 45, 18.0]), sp={'Zeynep–Esma-Ali': 'Zeynep-Esma-Ali', 'Zeynep–Esma–Ali': 'Zeynep-Esma-Ali'})},
])
page(D, 'dk2', 76, [
    dict(act('dk2-76-3', '3. etkinlik', [5, 2.8, 90, 36.8], skip=True), alias={'page': 75, 'act': 'dk2-75-3'}),
    act('dk2-76-4', '4. etkinlik', [5, 39.6, 90, 55.8], [
        B2(76, 54.14, 'ambulans', g='yol'), B2(76, 93.58, 'hastane', g='yol'),
        CK(59.1, 46.7), CK(91.0, 49.2),
        B2(76, 62.65, 'Zeynep, Esma ve', x=80, g='kim'), B2(76, 64.77, 'Ali geldi.', x=80, g='kim'),
        B2(76, 62.65, 'Bol bol meyve ye', x=50, g='dok'), B2(76, 64.77, 've su iç.', x=50, g='dok'),
        B2(76, 62.65, 'İki gün önce', x=20, g='zam'), B2(76, 64.77, 'hasta oldu.', x=20, g='zam'),
        CK(27.4, 72.7),
        B2(76, 76.5, 'Evet, arkadaşımı', x=50, g='ziy'), B2(76, 78.62, 'ziyaret ettim.', x=50, g='ziy'),
        B2(76, 76.61, 'Geçen hafta', x=80, g='son'), B2(76, 78.72, 'hasta oldum.', x=80, g='son')]),
])
# Gizemli Yolculuk: the last şifre is the note in the fruit basket (s.76). The surprise itself comes in Unit 10 (a trip to Bursa).
page(D, 'dk2', 77, [
    act('dk2-77-5', '5. etkinlik', [5, 1.8, 91, 4.2]),
    act('dk2-77-6', '6. etkinlik', [5, 6.0, 91, 21.0], LINES(B2, 77, (17.3, 19.8, 22.3, 24.8), (
        'Emre, geçmiş olsun! Evde dinlen.', 'Bol bol meyve ye ve su iç.', 'İlaçlarını düzenli kullan. Terli terli su içme.', 'Çünkü hastasın. Böyle çabuk iyileşirsin.'), g='a')),
    act('dk2-77-gy', 'Gizemli Yolculuk', [3, 28.5, 95, 64.5],
        LINES(B2, 77, (77.8, 79.9, 82.0, 84.1), ('Sağlıklı olmak için bol bol meyve ye.', 'Okulda çok koşma, terleme.', 'Bu size son şifrem.', 'Doğum gününde sürprizi bekle.'), g='ş')
        + [B2(77, 91.0, 'Bursa gezisi')]),
])
page(D, 'dk2', 78, [
    act('dk2-78-1', 'Söz Varlığı 1', [5, 9.0, 91, 29.3], audio=AUD('dk2', 78, 'S.125') + AUD('dk2', 78, 'S.126')),
    act('dk2-78-2', 'Söz Varlığı 2', [5, 38.8, 91, 38.0], [
        NUM(73.6, 46.6, '2'), NUM(57.0, 49.8, 'çok', 4), NUM(81.8, 49.8, '1'), NUM(52.2, 55.4, '1'), NUM(86.4, 55.5, '2'), NUM(52.0, 62.2, '1'),
        NUM(86.3, 63.8, '2'), NUM(53.8, 67.6, '1'), NUM(85.4, 70.8, 'çok', 4), NUM(58.0, 72.2, '1')], audio=AUD('dk2', 78, 'M.023')),
    act('dk2-78-2c', 'Söz Varlığı 2 (c)', [5, 76.6, 91, 12.4], [
        B2(78, 87.29, 'Kaç tane gözün var?', x=20), B2(78, 87.29, 'İki tane gözüm var.', x=70)]),
], [link([28.3, 92.0, 31.1, 2.4], 'dbt', 122, DBL(122), {'act': 'dbt124-5'}, 'dbt122-1')])

ST = lambda X, Y: [round(5 + X * .09, 2), round(30 + Y * .07045, 2)]
page(D, 'dk2', 79, [
    act('dk2-79-1', 'Dinleme 1', [5, 8.2, 91, 17.8], audio=AUD('dk2', 79, 'S.127') + AUD('dk2', 79, 'S.128')),
    act('dk2-79-2', 'Dinleme 2', [5, 26.0, 91, 27.0],
        [UL(ST(*a), ST(*b), g=g) for g, a, b in (('1', (234, 152), (320, 130)), ('2', (352, 122), (404, 109)), ('2', (404, 109), (460, 109)),
            ('3', (486, 118), (552, 141)), ('3', (552, 141), (622, 141)), ('4', (634, 136), (722, 101)), ('5', (770, 109), (843, 148)))]
        + [NUM(x, 49.3, c, 3.4, 3, g='şifre') for x, c in zip((16.1, 21.5, 27, 32.4, 37.75, 43.1, 48.5, 56.75, 62.1, 67.5, 72.9, 78.25, 83.6), 'SEVGİLİGÜNLÜK')]),
    act('dk2-79-3', 'Dinleme 3', [5, 53.3, 91, 41.0], [NUM(x, y, c) for x, y, c in (
        (69.25, 78.6, '2'), (48.0, 92.0, '3'), (48.0, 78.6, '4'), (90.4, 92.0, '5'), (90.4, 78.6, '6'), (26.75, 92.0, '7'), (69.25, 92.0, '8'))],
        audio=AUD('dk2', 79, 'S.129')),
])
page(D, 'dk2', 80, [
    act('dk2-80-4', '4. etkinlik', [5, 3.0, 91, 64.0], [
        B2(80, 35.7, 'öksürmeye', x=43, h=1.35, g='12'), B2(80, 37.8, 'başlamak', x=43, h=1.7, g='12'), B2(80, 35.7, 'ateşi', x=55, h=1.7, g='13'), B2(80, 37.8, 'çıkmak', x=55, h=1.7, g='13'),
        B2(80, 35.6, 'doktora', x=67, h=1.35, g='14'), B2(80, 37.8, 'gitmek', x=67, h=1.7, g='14'),
        B2(80, 46.8, 'Emre, cumartesi günü öksürmeye başladı'), B2(80, 50.4, "Pazar günü Emre'nin ateşi çıktı"), B2(80, 53.9, 'Emre, pazartesi günü doktora gitti'),
        B2(80, 57.6, 'Çünkü terli terli soğuk su içti'), B2(80, 61.1, 'Emre, cumartesi günü hasta oldu'), B2(80, 64.7, 'Çünkü arkadaşları onu ziyaret etti')]),
    act('dk2-80-5', '5. etkinlik', [5, 67.5, 91, 27.5], LINES(B2, 80, (78.8, 81.3, 83.8, 86.3, 88.8, 91.4), (
        'Geçmiş olsun arkadaşım!', 'Doktora git. İlaçlarını düzenli iç.', 'Bol bol su iç ve meyve ye.', 'Evde dinlen. Dışarıda oynama.', 'Terli terli soğuk su içme!', 'Çabuk iyileş!'), g='a')),
])
C81 = dict(ağrımak=25.4, kırılmak=37.6, kanamak=50.0, acımak=62.25, bulanmak=74.5, akmak=86.9)
R81 = {'burun': (33.1, 'kırılmak kanamak akmak'), 'göz': (36.1, 'ağrımak acımak'), 'baş': (39.2, 'ağrımak acımak'), 'diş': (42.2, 'ağrımak kırılmak kanamak acımak'),
       'kulak': (45.2, 'ağrımak acımak'), 'kol': (48.2, 'ağrımak kırılmak kanamak acımak'), 'mide': (51.4, 'ağrımak bulanmak'), 'göğüs': (54.3, 'ağrımak acımak')}
page(D, 'dk2', 81, [
    act('dk2-81-1', 'Söz Varlığı 1', [5, 9.5, 91, 14.7], audio=AUD('dk2', 81, 'S.130') + AUD('dk2', 81, 'S.131')),
    act('dk2-81-2', 'Söz Varlığı 2', [5, 24.2, 91, 32.3], [CK(C81[f], y, 2.2, g=o) for o, (y, fs) in R81.items() for f in fs.split()]),
    act('dk2-81-3', 'Söz Varlığı 3', [5, 59.8, 91, 30.0], [
        B2(81, 79.87, 'Boğazım', x=18, g='1'), B2(81, 84.41, 'boğazınız', x=13, g='1'), B2(81, 79.87, 'Karnım', x=38, g='2'), B2(81, 82.89, 'karnınız', x=39, g='2'),
        B2(81, 79.87, 'Burnum', x=62, g='3'), B2(81, 84.41, 'burnunuz', x=57, g='3'), B2(81, 79.87, 'Midem', x=84, g='4'), B2(81, 84.41, 'mideniz', x=80, g='4')]),
])
page(D, 'dk2', 82, [act('dk2-82-s', 'Şarkı Zamanı', [5, 18.2, 74, 61.5], audio=AUD('dk2', 82, 'M.024'))],
     [link([28.6, 7.4, 31.1, 2.4], 'dbt', 124, DBL(124), {'act': 'dbt125-5b'}, 'dbt124-b1'),
      link([28.6, 84.0, 31.1, 2.4], 'dbt', 126, DBL(126), {'act': 'dbt126-4b'}, 'dbt126-1')])
page(D, 'dk2', 83, [
    act('dk2-83-1', 'Konuşma 1 (a, b)', [5, 8.2, 91, 32.0], [NUM(x, y, c) for x, y, c in (
        (20.6, 23.0, '1'), (49.1, 23.0, '2'), (77.6, 23.0, '3'), (20.6, 35.9, '4'), (49.1, 35.9, '5'), (77.6, 35.9, '6'))]),
    act('dk2-83-1c', 'Konuşma 1 (c)', [5, 40.0, 91, 26.7], [B2(83, 57.91, 'hastasın')]),
    act('dk2-83-y1', 'Yazma 1 (a)', [5, 73.0, 91, 22.8], [
        B2(83, 94.34, 'Çocuk, arabada camı açtı.', x=20), B2(83, 94.34, 'Arkadaşlarıyla basketbol oynadı.', x=70)] + ON(84,
        B2(84, 19.9, 'Terli terli soğuk su içti.', x=20), B2(84, 19.9, 'Hasta oldu. Annesi ona baktı.', x=70),
        B2(84, 39.3, 'Babasıyla doktora gitti.', x=20), B2(84, 39.3, 'Eczaneden ilaç aldılar.', x=70)),
        tiles=[[5, 73.0, 91, 22.8], {'r': [5, 2.4, 90, 38.0], 'page': 84}]),
])
page(D, 'dk2', 84, [
    dict(act('dk2-84-y1', 'Yazma 1 (a)', [5, 2.4, 90, 38.0], skip=True), alias={'page': 83, 'act': 'dk2-83-y1'}),
    act('dk2-84-1b', 'Yazma 1 (b)', [5, 40.4, 90, 12.2], LINES(B2, 84, (46.5, 48.8, 51.1), (
        'Çocuk, arkadaşlarıyla basketbol oynadı ve çok terledi. Sonra soğuk su içti.', 'Çocuk hasta oldu. Annesi ona baktı. Babası onu doktora götürdü.',
        'Doktor, çocuğu muayene etti ve reçete yazdı. Eczaneden ilaç aldılar.'), g='a')),
    act('dk2-84-2', 'Yazma 2', [5, 55.0, 91, 40.0]),
])

# ---- B. Kişisel Temizlik — Okuma. Text (3. etkinlik) on s.86
def WORD(x, y, w, dx=0, dy=0, g=None, skip=''): return [NUM(round(x + i * dx, 2), round(y + i * dy, 2), c, 3.2, 2.6, g=g) for i, c in enumerate(w)]
page(D, 'dk2', 85, [
    act('dk2-85-1', '1. etkinlik', [5, 16.2, 91, 15.2], audio=AUD('dk2', 85, 'S.132') + AUD('dk2', 85, 'S.133')),
    act('dk2-85-2', '2. etkinlik', [5, 31.2, 91, 46.4],
        WORD(53.5, 49.9, 'ELYIKAMAK', dy=2.875, g='2') + WORD(17.0, 49.9, 'TIRNAKKESMEK', dx=3.65, g='3') + WORD(9.75, 64.35, 'SAÇTARAMAK', dx=3.65, g='4')
        + WORD(31.6, 47.0, 'BANYOYAPMAK', dy=2.88, g='5') + WORD(42.6, 55.7, 'YÜZYIKAMAK', dx=3.65, g='6')
        + [NUM(x, 71.5, c, 3.2, 2.6, g='şifre') for x, c in ((66.6, 'K'), (77.5, 'İ'), (81.1, 'S'), (84.75, 'E'), (88.5, 'L'))]
        + [NUM(x, 74.5, c, 3.2, 2.6, g='şifre') for x, c in zip((66.6, 70.25, 73.9, 77.5, 81.1, 84.75, 88.5, 92.1), 'TEMİZLİK')]),
    act('dk2-85-3', '3. etkinlik', [5, 79.0, 91, 16.2], [
        CK(22.9, 90.0, g='g'), CK(67.25, 90.0, g='g'), CK(81.5, 90.0, g='g'), CK(37.6, 92.7, g='h'), CK(52.9, 92.7, g='h')],
        audio=AUD('dk2', 85, 'S.134'), tiles=[[5, 79.0, 91, 16.2], {'r': [5, 2.8, 90, 92.5], 'page': 86}], cols=2, nums=False),
])
page(D, 'dk2', 86, [dict(act('dk2-86-3', '3. etkinlik', [5, 2.8, 90, 92.5], skip=True), alias={'page': 85, 'act': 'dk2-85-3'})])
page(D, 'dk2', 87, [
    act('dk2-87-4', '4. etkinlik', [5, 2.2, 91, 7.2], [B2(87, 7.9, 'sabun, şampuan, havlu, diş fırçası, diş macunu, tarak')]),
    act('dk2-87-5', '5. etkinlik', [5, 9.3, 91, 29.5], [
        B2(87, 17.1, 'Ellerimizi sık sık yıkarız.', x=20, g='a'), B2(87, 17.1, 'Haftada en az iki defa banyo yaparız.', x=70, g='a'),
        B2(87, 19.5, 'Günde en az iki defa dişlerimizi fırçalarız.', x=20, g='a'), B2(87, 19.5, 'Düzenli ve sağlıklı besleniriz.', x=70, g='a'),
        B2(87, 25.5, 'Yemekten önce ve yemekten sonra yıkarız.', x=20), B2(87, 25.5, 'Haftada en az iki defa banyo yaparız.', x=70),
        B2(87, 31.5, 'Ellerimizi sabunla yıkarız.', x=20), B2(87, 31.5, 'Dişlerimizi fırçalarız.', x=70),
        B2(87, 37.6, 'Dişlerimizi fırçalarız.', x=20), B2(87, 37.6, 'Ellerimizi yıkarız.', x=70)]),
    act('dk2-87-6', '6. etkinlik', [5, 39.0, 91, 20.5], [CK(60.4, 45.2), CK(86.8, 45.2), CK(60.4, 50.9)]),
    act('dk2-87-7', '7. etkinlik', [5, 63.5, 92, 31.5], LINES(B2, 87, (88.8, 91.3, 93.8), (
        'Sabah kalkınca ellerimi ve yüzümü yıkarım. Kahvaltıdan sonra dişlerimi fırçalarım.', 'Eve geldikten sonra ve yemekten önce ellerimi yıkarım.',
        'Haftada en az iki defa banyo yaparım. Haftada bir kez tırnaklarımı keserim.'), g='a')),
])
# 2a: the pairs in the order of the left column; the pictures on s.89 (b) carry the same numbers
N88 = dict(el=61.1, yüz=65.0, tırnak=69.0, kulak=72.9, saç=76.8, diş=80.8, banyo=84.8, ayak=88.7)
V88 = dict(taramak=67.4, yapmak=72.1, kesmek=76.9, yıkamak=81.7, temizlemek=86.4)
P88 = [('el', 'yıkamak'), ('yüz', 'yıkamak'), ('tırnak', 'kesmek'), ('kulak', 'temizlemek'), ('saç', 'taramak'), ('saç', 'yıkamak'), ('saç', 'kesmek'), ('banyo', 'yapmak'), ('ayak', 'yıkamak')]
page(D, 'dk2', 88, [
    act('dk2-88-1', 'Söz Varlığı 1', [5, 9.0, 91, 39.0], audio=AUD('dk2', 88, 'M.025')),
    act('dk2-88-2a', 'Söz Varlığı 2 (a)', [5, 50.5, 91, 43.5], [it for k, (n, v) in enumerate(P88) for it in (
        LN([20.8, N88[n]], [31.6, V88[v]], g=str(k)), B2(88, 61.39 + 3.84 * k, f'{n} {v}', g=str(k)))]),
])
page(D, 'dk2', 89, [
    act('dk2-89-2b', 'Söz Varlığı 2 (b)', [5, 4.2, 91, 29.0], [NUM(x, y, c) for x, y, c in (
        (25.6, 11.4, '2'), (43.0, 11.4, '9'), (60.4, 11.4, '4'), (77.6, 11.4, '8'), (8.25, 24.75, '3'), (25.6, 24.75, '5'), (43.0, 24.75, '7'), (60.4, 24.75, '10'), (77.6, 24.75, '6'))]),
    act('dk2-89-2c', 'Söz Varlığı 2 (c)', [5, 35.0, 91, 37.5], [
        B2(89, y1, a, x=x, g=a) if k == 0 else B2(89, y2, b, x=x, g=a) for y1, y2, x, a, b in (
            (42.7, 45.32, 70, 'el yıkamak', 'İzo ellerini sabun ile yıkar.'), (51.01, 53.58, 30, 'banyo yapmak', 'Dursun şampuan ile banyo yapar.'),
            (51.01, 53.58, 70, 'tırnak kesmek', 'Temel tırnaklarını tırnak makası ile keser.'), (59.28, 61.89, 30, 'yüz yıkamak', 'İzo yüzünü su ile yıkar.'),
            (59.28, 61.89, 70, 'kulak temizlemek', 'Temel kulaklarını temizler.'), (67.59, 70.21, 30, 'saç yıkamak', 'Dursun saçını şampuan ile yıkar.'),
            (67.59, 70.21, 70, 'saç taramak', 'Temel saçını tarak ile tarar.')) for k in (0, 1)]),
    act('dk2-89-3', 'Söz Varlığı 3', [5, 73.5, 91, 8.0], [B2(89, 79.83, 'Çünkü kişisel temizlik bizi hastalıklardan korur. Temiz insanlar sağlıklı olur.')]),
], [link([29.7, 85.3, 31.1, 2.4], 'dbt', 127, DBL(127), {'act': 'dbt128-5'}, 'dbt127-1')])

page(D, 'dk2', 90, [
    act('dk2-90-1', 'Dinleme 1', [5, 3.0, 91, 65.0]),
    act('dk2-90-2', 'Dinleme 2', [5, 68.0, 91, 26.0], LINES(B2, 90, (72.9, 75.4, 77.9, 80.4, 83.0, 85.5), (
        'Ben tavuk ve salata', 'yemek isterim.', 'Çünkü bu yemek', 'çok sağlıklı.', 'Sebzelerde çok', 'vitamin var.'), g='a')
        + [B2(90, 92.4, 'Tavuk ve salata sağlıklı, hamburger sağlıksız', x=20, g='b'), B2(90, 92.4, 'hamburger çok yağlı', x=70, g='b')]),
])
SH = lambda x, y: ELC(x, y, 3.0, 2.4)
page(D, 'dk2', 91, [
    act('dk2-91-3', 'Dinleme 3', [5, 2.2, 91, 27.0], [NUM(51.75, 12.1, '2'), NUM(8.6, 12.1, '3'), NUM(30.1, 12.1, '4')], audio=AUD('dk2', 91, 'S.135')),
    act('dk2-91-4', 'Dinleme 4', [5, 29.3, 91, 48.2],
        [CK(x, 44.2, 2.0, g='2') for x in (8.75, 26.1, 43.5, 78.4)]
        + [EL(r, g=g) for g, rs in (('3', ([8.0, 60.7, 2.8, 2.6], [36.8, 60.7, 2.8, 2.6])), ('4', ([36.8, 67.4, 2.8, 2.6], [65.6, 67.4, 2.8, 2.6])), ('5', ([8.0, 74.1, 2.8, 2.6], [36.8, 74.1, 2.8, 2.6]))) for r in rs]),
    act('dk2-91-5', 'Dinleme 5', [5, 78.0, 91, 10.2], [CK(8.6, 83.3), CK(49.25, 86.7)]),
    act('dk2-91-6', 'Dinleme 6', [5, 88.4, 91, 6.4], [CK(60.8, 92.9)]),
])
MZ = [(round(5 + (X / 2 + 160) * .09, 2), round(29 + (Y / 2 + 140) * .07045, 2)) for X, Y in (
    (60, 25), (60, 144), (1160, 144), (1160, 390), (167, 390), (167, 602), (785, 602), (785, 452), (1160, 452), (1160, 756), (214, 756), (214, 852), (1275, 852))]
page(D, 'dk2', 92, [
    act('dk2-92-7', '7. etkinlik', [5, 7.0, 91, 12.5], LINES(B2, 92, (12.5, 15.3, 18.2), (
        'Sağlıklı beslenmek önemli. Çünkü sebze ve meyvelerde çok vitamin var.', 'Kişisel temizlik önemli. Çünkü mikroplar bizi hasta eder.',
        'Spor yapmak önemli. Çünkü spor vücudumuzu güçlendirir.'), g='a')),
    act('dk2-92-1a', 'Söz Varlığı 1 (a)', [5, 26.5, 90, 47.5], PATH([list(p) for p in MZ], 'yol')),
    act('dk2-92-1b', 'Söz Varlığı 1 (b)', [5, 73.8, 90, 11.4], [
        TX([13.0, 78.7, 35.5, 2.7], 'elma, portakal, havuç, brokoli,', align='l', g='a'), TX([8.0, 81.3, 40.5, 2.7], 'yoğurt, et, yumurta, ceviz, su', align='l', g='a'),
        TX([57.0, 78.7, 35.0, 2.7], 'kola, patates kızartması,', align='l', g='b'), TX([52.0, 81.3, 40.0, 2.7], 'dondurma, patlamış mısır', align='l', g='b')]),
    act('dk2-92-2', 'Söz Varlığı 2', [5, 85.0, 91, 11.0], [B2(92, 90.9, 'bol bol sebze ve meyve', x=40, g='a'), B2(92, 90.9, 'onlar çok faydalı', x=80, g='a')]),
])
page(D, 'dk2', 93, [
    act('dk2-93-s', 'Şarkı Zamanı', [5, 14.7, 91, 28.0], audio=AUD('dk2', 93, 'M.026')),
    act('dk2-93-1', 'Konuşma 1', [5, 49.0, 93, 48.5]),
], [link([28.5, 4.8, 31.1, 2.4], 'dbt', 129, DBL(129), {'act': 'dbt131-5'}, 'dbt129-1'),
    link([28.5, 44.8, 31.1, 2.4], 'dbt', 131, DBL(131), {'act': 'dbt132-4b'}, 'dbt131-1')])
page(D, 'dk2', 94, [
    act('dk2-94-2a', 'Konuşma 2 (a)', [4, 3.0, 92, 81.0], [
        B2(94, 15.95, 'Geçmiş olsun!', x=20, g='1'), B2(94, 18.07, 'Çabuk iyileş!', x=20, g='1'), B2(94, 20.43, 'Bu hemşire.', x=42), B2(94, 20.23, 'Bu burun.', x=84),
        B2(94, 31.52, 'Dünden beri', g='5'), B2(94, 33.63, 'İki günden beri', g='5'), B2(94, 35.75, 'Salı gününden beri', g='5'),
        B2(94, 45.67, 'Spor yaparım.', x=84, g='6'), B2(94, 47.79, 'Sebze ve meyve yerim.', x=84, g='6'), B2(94, 49.91, 'Ellerimi yıkarım.', x=84, g='6'), B2(94, 52.02, 'Erken uyurum.', x=84, g='6'),
        B2(94, 51.77, 'Dişi ağrıyor.', x=60),
        LB(5.9, 25.2, 51.87, 'Kahvaltıdan sonra dişlerimi fırçalarım.'),
        B2(94, 65.42, 'Ellerimi sabunla', g='9'), B2(94, 67.54, 'yıkarım.', g='9'),
        B2(94, 80.4, 'burnun', x=36, g='11'), B2(94, 82.37, 'hastayım', x=40, g='11'),
        B2(94, 76.3, 'Pijamalarımı giyerim.', g='12'), B2(94, 78.42, 'Dişlerimi fırçalarım.', g='12'), B2(94, 80.53, 'Işığı kapatırım.', x=58, g='12'), B2(94, 82.65, 'Yemek yemem.', x=58, g='12')]),
    act('dk2-94-2b', 'Konuşma 2 (b)', [5, 84.0, 91, 11.0]),
])
page(D, 'dk2', 95, [
    act('dk2-95-1a', 'Yazma 1 (a)', [5, 8.2, 91, 16.2], [NUM(x, 15.4, c, 3, 2.5) for x, c in ((19.5, 'a'), (39.75, 'b'), (60.0, 'c'), (80.4, 'ç'))]),
    act('dk2-95-1b', 'Yazma 1 (b)', [5, 24.3, 91, 54.3], [it for k, (x0, x1, y, a, b) in enumerate((
        (23.3, 35.1, 51.28, 'Önce ellerini', 'su ile ıslat.'), (44.8, 56.6, 49.72, 'Avuç içine yeterli', 'kadar sabun al.'), (64.7, 76.6, 50.02, 'Sabunu avuç', 'içinde köpürt.'),
        (76.2, 88.0, 59.7, 'Parmaklarının', 'arasını temizle.'), (76.9, 88.7, 71.33, 'Baş parmağını', 'temizle.'), (60.5, 72.3, 75.16, 'Ellerinin', 'arkasını yıka.'),
        (37.3, 49.1, 76.77, 'Bileklerini yıka.', ''), (17.8, 29.7, 75.16, 'Ellerini suyla', 'temizle.'), (11.9, 23.7, 62.62, 'Ellerini kâğıt', 'havlu ile kurula.')))
        for it in ([LB(x0 - 1.5, x1 + 1.5, y, a, g=str(k), h=2.0)] + ([LB(x0 - 1.5, x1 + 1.5, y + 2.7, b, g=str(k), h=2.0)] if b else []))]),
    act('dk2-95-1c', 'Yazma 1 (c, d)', [5, 37.0, 91, 45.9]),
    act('dk2-95-2', 'Yazma 2', [5, 83.0, 91, 12.0]),
])
# ---- C. Elif ve Arkadaşları (TRT Çocuk). The cartoon is not on the site; answers from the slides.
page(D, 'dk2', 96, [
    act('dk2-96-1', '1. etkinlik', [6, 12.3, 88, 17.0], [NUM(39.1, 27.8, '1'), NUM(82.3, 27.8, '2'), NUM(60.8, 27.8, '3'), NUM(17.6, 27.8, '4')]),
    act('dk2-96-2', '2. etkinlik', [6, 29.0, 88, 51.0], [
        B2(96, 35.8, 'Çünkü Kerem hasta oldu.'), B2(96, 41.65, 'Çünkü terli terli su içti.'), EL([38.3, 45.9, 2.8, 2.6]), EL([68.1, 53.5, 2.8, 2.6]),
        B2(96, 60.9, 'Kerem en çok mavi rengi seviyor.'), B2(96, 66.8, 'Balon mavi renkti.'), B2(96, 72.7, "Kerem'e merhaba demek için bıraktılar."), EL([7.8, 77.0, 2.8, 2.6])]),
    act('dk2-96-3', '3. etkinlik', [6, 80.0, 88, 7.3], [CK(8.6, 85.5)]),
    act('dk2-96-4', '4. etkinlik', [28, 87.6, 66, 8.4]),
])
page(D, 'dk2', 97, [act('dk2-97-g', 'Maarif Türkçe Grubu', [5, 2.0, 90, 92.0])])
page(D, 'dk2', 98, [act('dk2-98-p', 'Proje Zamanı', [3, 2.0, 94, 94.0])])

# =================================================================== DİL BİLGİSİ VE TELAFFUZ — 8. ÜNİTE
RB = lambda i, l, r, code, *boxes, **k: act(i, l, r, audio=AUD('dbt', int(i[3:6]), code)) | {'role': ROLES(*[('dbt', int(i[3:6]), b) for b in (boxes or [r])], **k)}
page(T, 'dbt', 121)
page(T, 'dbt', 122, [
    RB('dbt122-1', '1. etkinlik', [10, 21.0, 82, 49.0], 'S.111'),
    act('dbt122-2', '2. etkinlik', [10, 70.5, 82, 21.0]),
])
page(T, 'dbt', 123, [
    act('dbt123-3', '3. etkinlik', [9, 11.5, 83, 43.5], [BT(123, y, 'hastayım', x=x, g=str(y)) for y, xs in (
        (15.13, (60, 80)), (17.54, (60, 82)), (20.01, (58,)), (22.47, (60, 82)), (24.94, (62, 82)), (27.41, (60, 77)), (29.88, (60, 77))) for x in xs]
        + [dict(TX(r, 'hastasın', g='s'), color='#fff') for r in ([27.9, 20.35, 6.9, 1.6], [25.4, 22.4, 7.0, 1.6])]),
    act('dbt123-4', '4. etkinlik', [9, 55.8, 83, 37.0], [
        BT(123, 70.3, 'Ne zamandır kulağın ağrıyor'), BT(123, 76.88, 'Bir aydan beri ağrıyor.'),
        BT(123, 83.81, 'Ne zamandan beri göğsün ağrıyor'), BT(123, 90.39, 'Üç gündür burnum akıyor.')]),
])
page(T, 'dbt', 124, [
    act('dbt124-5', '5. etkinlik', [10, 7.0, 82, 23.0]),
    RB('dbt124-b1', '1. etkinlik', [10, 39.8, 82, 42.0], 'S.112'),
    act('dbt124-b2', '2. etkinlik', [10, 82.0, 82, 10.8]),
])
page(T, 'dbt', 125, [
    act('dbt125-3', '3. etkinlik', [9, 7.0, 81, 20.0]),
    act('dbt125-4', '4. etkinlik', [9, 27.8, 81, 20.2], [
        BT(125, 38.04, 'öksürüyorsun'), BT(125, 42.74, 'hasta oldun', x=30, g='a'), BT(125, 45.09, 'soğuk su içtim', x=35, g='a'),
        BT(125, 42.74, 'soğuk su içiyorsun', x=70, g='b'), BT(125, 45.09, 'sıcak', x=75, g='b')]),
    act('dbt125-5a', '5. etkinlik (a)', [9, 48.6, 81, 21.0], [
        BT(125, 55.49, 'geç kalktım.'), BT(125, 59.49, 'annem hasta.'), BT(125, 63.48, 'çok ödevim var.'), BT(125, 67.48, 'spor sağlığım için çok faydalı.')]),
    act('dbt125-5b', '5. etkinlik (b)', [9, 70.6, 81, 20.6], [
        BT(125, 76.94, 'Niçin eve geç geldin'), BT(125, 80.93, 'Niçin Türkçe öğreniyorsun'),
        BT(125, 84.93, 'Niçin hayvanat bahçesine gidiyorsun'), BT(125, 88.92, 'Niçin okula otobüsle geldin')]),
])
page(T, 'dbt', 126, [
    act('dbt126-1', '1. etkinlik', [10, 12.8, 82, 9.2], audio=AUD('dbt', 126, 'S.113')),
    act('dbt126-2', '2. etkinlik', [10, 22.0, 83, 14.8], audio=AUD('dbt', 126, 'S.114')),
    RB('dbt126-3', '3. etkinlik', [10, 37.0, 82, 30.6], 'S.115'),
    act('dbt126-4a', '4. etkinlik (a)', [10, 71.5, 40.5, 20.8], [BT(126, 90.33, 'İlaç.')], audio=AUD('dbt', 126, 'S.116')),
    act('dbt126-4b', '4. etkinlik (b)', [51, 71.5, 41, 20.8], [LB(54.6, 88.1, y, t, g='b') for y, t in (
        (82.5, 'Beyaz önlük giyerim,'), (84.4, 'Seni muayene ederim,'), (86.2, 'Sana ilaç yazarım,'), (88.1, 'Bil bakalım, ben kimim?'))] + [LB(54.6, 88.1, 89.9, 'Doktor.')]),
])
page(T, 'dbt', 127, [
    RB('dbt127-1', '1. etkinlik', [9, 19.8, 82, 54.6], 'S.117'),
    act('dbt127-2', '2. etkinlik', [9, 74.0, 82, 18.8], [BT(127, 91.27, 'Sabah erken kalkar. Yatmadan önce dişlerini fırçalar.')]),
])
page(T, 'dbt', 128, [
    act('dbt128-3', '3. etkinlik', [10, 5.0, 82, 52.5], [
        BT(128, 48.21, 'ellerimi yıkarım.', x=30), BT(128, 48.21, 'dişlerimi fırçalarım.', x=70),
        BT(128, 55.73, 'kahvaltı ederim.', x=30), BT(128, 55.73, 'ödevimi yaparım.', x=70)]),
    act('dbt128-4', '4. etkinlik', [10, 57.8, 82, 24.8], [
        BT(128, 67.95, 'Eşofmanlarını giydikten sonra spor yaptı.'), BT(128, 72.12, 'Dişlerini fırçaladıktan sonra yattı.'),
        BT(128, 76.29, 'Kahvaltı ettikten sonra ilaçlarını içti.'), BT(128, 80.41, 'Resim çizdikten sonra resmi boyadı.')]),
    act('dbt128-5', '5. etkinlik', [10, 82.5, 82, 11.4], [BT(128, 92.04, 'Uyumadan önce ne yaparsın?')]),
])
page(T, 'dbt', 129, [
    RB('dbt129-1', '1. etkinlik', [9, 15.0, 83, 45.3], 'S.118', [10, 22.5, 47.8, 17.8], [42.8, 41.8, 45, 18.0]),
    act('dbt129-2', '2. etkinlik', [9, 61.0, 83, 12.2]),
    act('dbt129-3', '3. etkinlik', [9, 73.8, 83, 20.0], ON(130,
        BT(130, 25.53, 'sağlıklı olmak için', x=30, g='a'), BT(130, 27.59, 'her gün spor yaparım.', x=30, g='a'),
        BT(130, 25.53, 'sağlıklı beslenmek için', x=70, g='b'), BT(130, 27.59, 'sebze ve meyve yerim.', x=70, g='b')),
        tiles=[[9, 73.8, 83, 20.0], {'r': [10, 6.8, 83, 23.2], 'page': 130}]),
])
page(T, 'dbt', 130, [
    dict(act('dbt130-3', '3. etkinlik', [10, 6.8, 83, 23.2], skip=True), alias={'page': 129, 'act': 'dbt129-3'}),
    act('dbt130-4', '4. etkinlik', [10, 32.0, 82, 54.4], [
        BT(130, 59.43, "İstanbul'a gitmek için", g='b'), BT(130, 61.19, 'uçak bileti alıyor.', g='b'),
        BT(130, 70.95, 'Sağlıklı olmak için', x=30, g='c'), BT(130, 72.71, 'spor yapıyor.', x=30, g='c'),
        BT(130, 70.95, 'İyileşmek için ilaçlarını', x=70, g='d'), BT(130, 72.71, 'düzenli kullanıyor.', x=70, g='d'),
        BT(130, 82.34, 'Her gün spor yapmak için', g='e'), BT(130, 84.11, 'parka gidiyor.', g='e')]),
])
page(T, 'dbt', 131, [
    act('dbt131-5', '5. etkinlik', [4, 7.0, 86, 71.0], [CK(12.6, 34.5), CK(39.7, 43.7), CK(66.8, 34.5), CK(54.7, 61.5), CK(27.4, 61.5, g='y'), CK(27.4, 70.6, g='y'), LB(13.6, 19.6, 55.4, '75')]),
    act('dbt131-1', '1. etkinlik', [9, 82.5, 81, 8.2], audio=AUD('dbt', 131, 'S.119')),
])
page(T, 'dbt', 132, [
    act('dbt132-2', '2. etkinlik', [10, 7.0, 83, 14.3], audio=AUD('dbt', 132, 'S.120')),
    RB('dbt132-3', '3. etkinlik', [10, 22.0, 82, 49.4], 'S.121'),
    act('dbt132-4a', '4. etkinlik (a)', [10, 72.6, 40.5, 21.0], [BT(132, 91.33, 'Dişler.')], audio=AUD('dbt', 132, 'S.122')),
    act('dbt132-4b', '4. etkinlik (b)', [51, 72.6, 41, 21.0], [LB(54.5, 87.6, y, t, g='b') for y, t in (
        (84.2, 'Küçücük bir fırçayım,'), (86.1, 'Banyoda dururum,'), (87.9, 'Sabah akşam gelirim,'), (89.8, 'Dişini temizlerim.'))] + [LB(54.5, 87.6, 91.6, 'Diş fırçası.')]),
])
dump('dk2-u8', D, 0.7826, 'Ders Kitabı 2', U8(73, 98))
dump('dbt-u8', T, 0.6669, 'Dil Bilgisi ve Telaffuz Kitabı', U8(121, 132))
print('ok', len(D), len(T), sum(len(p['activities']) for p in D.values()), sum(len(p['activities']) for p in T.values()))
