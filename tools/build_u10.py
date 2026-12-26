# Builds data/dk2-u10.json (Ders Kitabı 2, 10. Ünite s.125–153) and data/dbt-u10.json (telaffuz s.145–157).
# usage: build_u10.py WORK   (WORK holds auto-dk2.json / auto-dbt.json from prep_unit.py)
# Answers: from the book texts, the pictures and the listening scripts in the teacher's guide.
import sys, re
from kit import *
from roles import ROLES
from shapes import *
from words import words, clean
W = sys.argv[1]
load(f'{W}/auto-dk2.json', f'{W}/auto-dbt.json')
D, T = {}, {}
B2 = lambda n, y, text, **k: BL(f'dk2{n}', y, text, **k)
BT = lambda n, y, text, **k: BL(f'dbt{n}', y, text, **k)
U = lambda a, b: [{'no': 10, 'title': 'Tatil Planım', 'from': a, 'to': b}]
DBL = lambda p: f'Dil Bilgisi ve Telaffuz Kitabı s.{p}'
BI = lambda y, p, last: link([27.6, y, 32.0, 2.6], 'dbt', p, DBL(p), {'act': last}, f'dbt{p}-1')
MEK = re.compile(r"^(bursa['’]|şehir$|merkez|metro$|durağı|ulu$|cami|koza$|han['’]|kapalı$|çarşı|karagöz$|müzesi|otele$|uludağ|seyir$|tepesi)", re.I)
def places(n, g, x, y0, y1):
    out, ww = [], words('dk2', n)
    for (t, x0, a, x1, e), nx in zip(ww, ww[1:] + [('',)]):
        c = clean(t.replace('İ', 'i'))
        if not (x[0] <= x0 <= x[1] and y0 <= a <= y1 and MEK.match(c)): continue
        if c == 'metro' and not clean(nx[0]).startswith('durağ'): continue
        if t[-1] in '.,!?': x1 -= (x1 - x0) / len(t)
        out.append(UL([round(x0, 2), round(e - .05, 2)], [round(x1, 2), round(e - .05, 2)], g=g))
    return out
page(D, 'dk2', 125, [act('dk2-125-h', 'Üniteye Hazırlık', [7, 86.0, 87, 10.6])])

# ---- A. Yolculuk Başlasın
page(D, 'dk2', 126, [
    act('dk2-126-1', '1. etkinlik', [5, 19.0, 91, 33.4], [CK(9.9, 33.3), CK(76.8, 33.3), CK(21.4, 46.1), CK(41.6, 46.1), CK(63.2, 46.1)]),
    act('dk2-126-2', '2. etkinlik', [5, 52.2, 91, 15.8], [CK(52.7, 56.6)]),
    act('dk2-126-3', '3. etkinlik', [5, 67.6, 91, 27.6], places(126, '1', (51, 94), 77, 95) + ON(127, *places(127, '2', (51, 94), 6, 25), *places(127, '4', (51, 94), 57, 94)), audio=AUD('dk2', 126, 'S.151'),
        tiles=[[5, 67.6, 91, 27.6], {'r': [5, 4.0, 90, 90.4], 'page': 127}])
        | {'role': ROLES(('dk2', 126, [51.6, 77.6, 42.4, 17.2]), ('dk2', 127, [51.4, 7.4, 42.4, 16.0]), ('dk2', 127, [7.0, 27.8, 41.0, 29.6]), ('dk2', 127, [51.4, 59.0, 42.4, 35.0]))},
])
page(D, 'dk2', 127, [dict(act('dk2-127-3', '3. etkinlik', [5, 4.0, 90, 90.4], skip=True), alias={'page': 126, 'act': 'dk2-126-3'})])
page(D, 'dk2', 128, [
    # e: all four printed options are the same ("saat yediden ona kadar"); the şifre needs S, İ
    act('dk2-128-4', '4. etkinlik', [5, 3.2, 90, 91.4], [ELC(x, y, 11.0, 3.5) for x, y in ((82.2, 22.8), (39.1, 41.7), (82.2, 61.0), (39.0, 72.5), (18.0, 86.2))] + [NUM(54.2, 92.2, 'BURSA GEZİSİ', 33, 2.4)]),
])
KULE = ('Şehir merkezine gidecekler.', "Ulu Cami'ye gidecekler.", "Koza Han'a gidecekler.", "Kapalı Çarşı'ya gidecekler.", 'İskender kebap yiyecekler.', "Karagöz Müzesi'ni gezecekler.", 'Otelde dinlenecekler.', "Uludağ'a gidecekler.", 'Piknik yapacaklar.', "Bursa'yı seyredecekler.")
page(D, 'dk2', 129, [
    act('dk2-129-5', '5. etkinlik', [5, 2.2, 90, 52.0], [LB(45.4 if k % 2 == 0 else 43.2, 78.6 if k % 2 == 0 else 76.4, y, f'{k + 1}. {t}') for k, (y, t) in enumerate(zip((25.5, 28.6, 31.6, 34.7, 37.7, 40.6, 43.6, 46.7, 49.7, 52.6), KULE))]),
    act('dk2-129-6a', '6. etkinlik (a)', [5, 58.6, 91, 9.8]),
    act('dk2-129-6b', '6. etkinlik (b)', [5, 68.2, 91, 30.4]),
])
def POLY(pts, g='robot'): return [dict(u, color='#444', blue=True) for u in PATH(pts + pts[:1], g)]
RECT = lambda x, y, w, h: POLY([[x, y], [x + w, y], [x + w, y + h], [x, y + h]])
page(D, 'dk2', 130, [
    act('dk2-130-1', 'Söz Varlığı 1', [5, 9.4, 90, 32.0], audio=AUD('dk2', 130, 'S.152')),
    act('dk2-130-2', 'Söz Varlığı 2', [5, 41.6, 91, 47.6], [LB(8.9, 19.6, 85.2, 'tren'), B2(130, 71.5, 'otobüs'), B2(130, 85.8, 'helikopter'), B2(130, 71.4, 'gemi', x=42), B2(130, 85.4, 'tramvay', x=30), B2(130, 69.6, 'sandal')]
        + POLY([[83.5, 71.2], [86.3, 73.1], [85.3, 76.0], [81.7, 76.0], [80.7, 73.1]]) + RECT(80.6, 76.2, 5.8, 4.6) + RECT(75.4, 74.6, 4.6, 1.7) + RECT(87.0, 74.6, 4.6, 1.7) + RECT(80.9, 81.0, 1.7, 4.4) + RECT(84.4, 81.0, 1.7, 4.4)),
])
page(D, 'dk2', 131, [
    act('dk2-131-3', 'Söz Varlığı 3', [5, 3.6, 91, 9.0], [B2(131, 8.8, 'Rayların üstünde gider, içinde çok insan var.', g='a'), B2(131, 10.9, 'Bil bakalım, bu ne? (Tren)', g='a')]),
    act('dk2-131-1', 'Dinleme 1', [5, 26.8, 90, 38.0], audio=AUD('dk2', 131, 'S.153')),
    act('dk2-131-2', 'Dinleme 2', [5, 64.8, 90, 29.0], [B2(131, y, t, x=x) for y, row in ((79.2, ('otogar', 'cami', 'park')), (91.4, ('lokanta', 'otel', 'müze'))) for t, x in zip(row, (17, 40, 62))]),
], [BI(17.0, 146, 'dbt147-5')])
page(D, 'dk2', 132, [
    act('dk2-132-3', 'Dinleme 3', [5, 6.2, 91, 17.0], [B2(132, 14.2, 'alışveriş merkezi, park, cami, hastane,', g='a'), B2(132, 16.7, 'sinema, lokanta, müze, otogar, banka,', g='a'), B2(132, 19.2, 'hayvanat bahçesi, otel ve market var.', g='a'), B2(132, 21.7, 'Ben en çok parkı ve sinemayı seviyorum', g='a')]),
    # gez- / git-: they walk round Koza Han, the centre, the museum and Ulu Cami; to the restaurant and the hotel they only go
    act('dk2-132-4', 'Dinleme 4', [5, 24.8, 91, 62.2], [CK(36.0, 52.7), CK(39.8, 56.2), CK(43.2, 58.9), CK(45.3, 60.4)], audio=AUD('dk2', 132, 'S.154')),
])
def BOX(cx, cy, g, *t, w=14.6, dy=2.3): return [NUM(cx, round(cy + (i - (len(t) - 1) / 2) * dy, 2), s, w, 2.0, g=g) for i, s in enumerate(t)]
page(D, 'dk2', 133, [
    act('dk2-133-5', 'Dinleme 5', [5, 4.2, 90, 84.8], BOX(39.0, 15.8, '1', 'Onlar şehir', 'merkezine', 'gittiler.') + BOX(79.5, 15.8, '2', 'İpek bir', 'şal aldı.') + BOX(39.0, 30.6, '3', 'Çünkü', "Bursa'ya", 'geldiler.') + BOX(79.5, 30.6, '4', 'Pazar günü', 'gidecekler.')
        + BOX(39.0, 44.8, '5', 'Çok büyük', 've güzeldi.') + BOX(79.5, 44.8, '6', 'Hacivat ve', 'Karagöz', 'kuklalarını', 'gördü.', dy=2.1) + [NUM(39.1, 57.6, '9', 8, 2.8, g='t'), NUM(84.1, 57.6, '9', 8, 2.8, g='p')]),
])
page(D, 'dk2', 134, [
    act('dk2-134-6', 'Dinleme 6', [5, 2.6, 91, 73.8], [*[dict(NUM(x, y, t, 13.4, 2.1, g=g), color='#123a7a') for g, x, y, t in (('c', 33.0, 71.6, '1, 2, 6, 8'), ('c', 33.0, 73.6, '10, 11, 12'), ('p', 65.4, 71.6, '3, 4, 5'), ('p', 65.4, 73.6, '7, 9'))]]),
    act('dk2-134-7', 'Dinleme 7', [5, 80.0, 91, 13.2], LINES(B2, 134, (85.8, 88.3, 90.8), ('Cumartesi günü ailemle parka gideceğim ve bisiklet süreceğim.', "Pazar günü Ala-Arça'ya gideceğiz. Orada piknik yapacağız.", 'Akşam kitap okuyacağım ve dinleneceğim.'), g='a')),
])
page(D, 'dk2', 135, [
    act('dk2-135-1', 'Söz Varlığı 1', [5, 9.6, 90, 26.8], audio=AUD('dk2', 135, 'S.155')),
    act('dk2-135-2', 'Söz Varlığı 2', [5, 36.4, 90, 58.4], [it for g, x, ys, L in (('a', 20, (83.4, 85.9, 88.4, 90.9), ('Ayşe bisiklet sürmeyi', 've kayak yapmayı sever', 'ama futbol oynamayı', 'sevmez.')),
        ('m', 50, (79.2, 81.5, 84.0, 86.3, 88.8, 91.1), ('Mesut basketbol', 'oynamayı sever ama', 'yemek yapmayı sevmez.', 'Mesut yüzmeyi ve futbol', 'oynamayı sever ama', 'resim yapmayı sevmez.')),
        ('g', 80, (79.2, 81.5, 84.0, 86.3, 88.8, 91.1), ('Güler şarkı söylemeyi', 'sever ama bisiklet', 'sürmeyi sevmez.', 'Güler kayak ve yemek', 'yapmayı sever ama', 'yüzmeyi sevmez.'))) for it in LINES(B2, 135, ys, L, x=x, g=g)]),
])
page(D, 'dk2', 136, [act('dk2-136-s', 'Şarkı Zamanı', [5, 19.0, 90, 60.0], audio=AUD('dk2', 136, 'M.029'))], [BI(7.4, 148, 'dbt149-5'), BI(84.2, 150, 'dbt151-4b')])
SC = {5: 34.8, 4: 48.0, 3: 60.9, 2: 73.9, 1: 86.8}
page(D, 'dk2', 137, [
    act('dk2-137-1a', 'Konuşma 1', [5, 8.2, 90, 64.0], [B2(137, y, t, x=x) for y, x, t in ((15.6, 20, "Issık Göl'e gittim."), (15.6, 50, 'Geçen yaz gittim.'), (15.6, 80, 'Otobüsle gittim.'), (21.3, 35, 'Ailemle gittim.'), (21.3, 65, 'Beş gün kaldım.'))]
        + [CK(SC[p], y, g=str(y)) for p, y in ((4, 29.1), (5, 35.0), (5, 40.9), (4, 46.8), (4, 52.7))] + [B2(137, 56.5, '4 + 5 + 5 + 4 + 4 = 22 puan verdim.'), B2(137, 62.2, 'Evet, tavsiye ederim. Çünkü otel göle çok yakın.', g='t'), B2(137, 64.7, 'Yemekler çok güzel, odalar temizdi.', g='t')]),
    act('dk2-137-2', 'Konuşma 2', [5, 71.6, 90, 21.0]),
])
page(D, 'dk2', 138, [
    act('dk2-138-1', 'Yazma 1', [5, 8.6, 90, 26.8], [B2(138, 16.9, 'Azamat Asanov', x=40), B2(138, 19.6, 'azamat', x=30, g='e'), B2(138, 19.6, 'eposta.kg', x=60, g='e'), B2(138, 22.4, '0000 00 00 00'), *[B2(138, y, t, x=x, g=str(y)) for y, d in ((25.2, '05'), (27.9, '10')) for x, t in ((28, d), (36, '07'), (46, '2027'))],
        CK(63.1, 30.2), CK(63.1, 33.0), NUM(81.8, 23.0, 'Issık Göl', 17, 2.6)]),
    act('dk2-138-2', 'Yazma 2', [5, 35.4, 90, 51.6], [B2(138, 57.5, "Ala-Arça'ya", x=16), B2(138, 54.5, 'Minibüsle'), B2(138, 57.9, 'Ailemle', x=80), B2(138, 85.6, 'Çadırda'), *LINES(B2, 138, (77.1, 79.6, 82.1), ('Hırka ve şapka', 'Fener ve su', 'Fotoğraf makinesi'), x=16, g='ç'), *LINES(B2, 138, (77.1, 79.6, 82.1), ('Doğa yürüyüşü', 'Piknik', 'Fotoğraf çekmek'), x=80, g='y')]),
    act('dk2-138-3', 'Yazma 3', [5, 88.6, 90, 5.0]),
])

# ---- B. Tatil Heyecanı
page(D, 'dk2', 139, [
    act('dk2-139-1', '1. etkinlik', [5, 18.6, 90, 56.4], [B2(139, 29.8, '23 Mayıs 2021.')] + LINES(B2, 139, (44.3, 46.8, 49.4), ('Çadır, bisiklet,', 'fotoğraf makinesi', 've kitap olabilir.'), g='h') + LINES(B2, 139, (56.4, 58.9, 61.4), ('Kamp alanı, çiftlik,', 'orman, deniz, müze ve', 'tatil etkinlikleri var.'), g='v') + LINES(B2, 139, (68.2, 70.8), ('Afiş, bir tatil', 'yarışması hakkında.'), g='n')),
    act('dk2-139-2', '2. etkinlik', [5, 76.0, 90, 19.0], audio=AUD('dk2', 139, 'S.156')),
])
page(D, 'dk2', 140, [
    act('dk2-140-3', '3. etkinlik', [5, 2.6, 90, 90.0], [CK(33.5, 51.8), CK(77.3, 51.8), CK(43.4, 88.0), CK(67.2, 88.0)], audio=AUD('dk2', 140, 'S.157')),
])
R4 = {'Emre': (27.0, 29.5, 32.1), 'Esma': (34.65, 37.2, 39.7), 'Zeynep': (42.3, 44.9, 47.4), 'Ali': (50.0, 52.5, 55.0)}
C4 = ((20.2, 35.8), (37.6, 53.2), (57.1, 72.6), (74.4, 90.0))
P4 = {'Emre': ('Uluslararası|Yaz Kampı\'na', 'Kamp yapmaktan|hoşlanıyor.', 'Bir hafta', 'Çadır kuracak,|oyun oynayacak.'), 'Esma': ("Halep'e", "Halep'i çok|özledi.", 'İki hafta', 'Akrabalarını|ziyaret edecek.'),
      'Zeynep': ('TEKNOFEST|Bilim Fuarı\'na', 'Araştırma yapmayı|seviyor.', 'Üç gün', 'Yarışmalara|katılacak.'), 'Ali': ('Köye', 'Her yaz köye|gidiyor.', 'Bir ay', 'Hayvanları|besleyecek.')}
page(D, 'dk2', 141, [
    act('dk2-141-4', '4. etkinlik', [5, 2.0, 90, 17.0], [B2(141, 6.8, 'eğlenceli'), B2(141, 10.5, 'heyecanlı'), B2(141, 14.1, 'ilginç', x=25, g='3'), B2(141, 14.1, "Zeynep'in tatil planı", x=70, g='3'), B2(141, 17.7, 'heyecanlı', x=25, g='4'), B2(141, 17.7, "Emre'nin tatil planı", x=70, g='4')]),
    act('dk2-141-5', '5. etkinlik', [5, 19.4, 90, 36.6], [LB(a, b, y, s, g=k + str(c), h=1.6) for k, ts in P4.items() for c, ((a, b), t) in enumerate(zip(C4, ts)) for y, s in zip(R4[k][1:], t.split('|'))]),
    act('dk2-141-6', '6. etkinlik', [5, 56.2, 90, 31.0], [ELC(x, y, 3.6, 2.9, g=g) for g, x, y in (('2', 49.0, 61.1), ('3', 81.9, 67.7), ('4', 81.9, 73.6), ('5', 49.0, 80.3), ('6', 16.1, 73.6))] + [NUM(x, 85.2, c, 3.6, 2.6, g='ş') for x, c in ((21.5, 'T'), (26.8, 'A'), (32.1, 'T'), (37.5, 'İ'), (42.8, 'L'), (51.7, 'B'))]),
    act('dk2-141-7', '7. etkinlik', [5, 91.8, 58, 4.0]),
])
page(D, 'dk2', 142, [
    act('dk2-142-1', 'Söz Varlığı 1', [5, 8.4, 91, 35.2], [LN(a, b, g=str(k)) for k, (a, b) in enumerate((([15.1, 20.9], [71, 22.9]), ([50, 20.9], [86.9, 22.9]), ([67.4, 20.9], [15.5, 22.9]), ([84.9, 20.9], [52.3, 22.9]),
        ([23.7, 33.7], [81.3, 31.4]), ([58.6, 33.7], [60, 31.4]), ([76, 33.7], [20.4, 31.4])))]
        # these two go round the words in between
        + [dict(u, color=c) for g, c, pts in (('tenis', '#d0202a', [[32.5, 20.9], [44.6, 22.0], [44.6, 28.0], [42.5, 28.6]]), ('bis', '#e65100', [[41.1, 33.7], [31.1, 32.6], [31.1, 26.8], [33.5, 25.7]])) for u in PATH(pts, g)]),
    act('dk2-142-2', 'Söz Varlığı 2', [5, 44.2, 91, 44.0], LINES(B2, 142, (79.1, 81.6, 84.1, 86.6), ('Ben kamp yapmayı çok seviyorum. Çünkü doğayı seviyorum.', 'Basketbol oynamayı ve bisiklet sürmeyi de seviyorum.', 'Hafta sonları arkadaşlarımla fotoğraf çekiyorum.', 'Ben flüt çalmayı sevmiyorum.'), g='a')),
], [BI(91.0, 152, 'dbt153-5')])
page(D, 'dk2', 143, [
    act('dk2-143-1', 'Dinleme 1', [5, 8.6, 90, 15.4], audio=AUD('dk2', 143, 'S.158')),
    act('dk2-143-2', 'Dinleme 2 (a ve b)', [5, 24.0, 90, 40.6], [CK(53.3, 37.1), CK(53.3, 48.1), CK(91.3, 31.7), CK(91.3, 34.5), CK(91.3, 42.8), CK(91.3, 53.8)] + [B2(143, 63.5, t, x=x) for x, t in ((20, '1 tane'), (50, '4 tane'), (80, '1 tane'))]),
    act('dk2-143-2c', 'Dinleme 2 (c ve d)', [5, 65.0, 90, 28.0], [CK(37.2, 79.6)], audio=AUD('dk2', 143, 'S.159')),
])
page(D, 'dk2', 144, [
    act('dk2-144-3', 'Dinleme 3', [5, 3.2, 86, 55.8], [CK(x, y) for x, y in ((13.5, 11.0), (66.0, 11.0), (13.5, 28.9), (39.7, 28.9), (13.5, 46.8), (39.7, 46.8))]),
    act('dk2-144-4', 'Dinleme 4', [5, 59.4, 91, 14.8], [it for g, x, L in (('d', 20, ('terlik, şapka, şort,', 'güneş gözlüğü,', 'güneş kremi')), ('g', 50, ('hırka, fener,', 'bisiklet, çadır')), ('k', 80, ('fotoğraf makinesi,', 'kamera, kroki,', 'not defteri, kalem'))) for it in LINES(B2, 144, (67.5, 70.0, 72.5), L, x=x, g=g)]),
    act('dk2-144-5', 'Dinleme 5', [5, 79.8, 94, 13.4], LINES(B2, 144, (86.2, 88.8, 91.3), ('Benim sonucum doğa tatili. Ben bu tatilde doğa yürüyüşü yapacağım.', 'Bisiklet süreceğim, çadırda kalacağım ve fotoğraf çekeceğim.', 'Yanıma hırka, fener, bisiklet ve çadır alacağım.'), g='a')),
])
FX = {'takmak': 28.4, 'giymek': 40.0, 'çekmek': 63.2, 'sıkmak': 74.9, 'sürmek': 86.5}
page(D, 'dk2', 145, [
    act('dk2-145-1a', 'Söz Varlığı 1 (a)', [5, 10.8, 90, 31.6], audio=AUD('dk2', 145, 'S.160')),
    act('dk2-145-1b', 'Söz Varlığı 1 (b)', [5, 42.8, 90, 33.8], [CK(FX[f], y) for y, f in ((55.8, 'giymek'), (58.9, 'sıkmak'), (62.0, 'giymek'), (65.1, 'sürmek'), (68.2, 'çekmek'), (71.4, 'takmak'), (74.5, 'takmak'))]),
    act('dk2-145-1c', 'Söz Varlığı 1 (c)', [5, 78.0, 90, 15.6], [B2(145, y, t, x=x) for y, x, t in ((84.3, 70, 'şort ve terlik giymek'), (88.0, 25, 'parfüm sıkmak'), (88.0, 70, 'krem sürmek'), (91.8, 25, 'fotoğraf çekmek'), (91.8, 70, 'şapka ve gözlük takmak'))]),
])
page(D, 'dk2', 146, [
    act('dk2-146-2', 'Söz Varlığı 2', [5, 3.4, 91, 57.4], [B2(146, 56.2, 'Şapka ve güneş gözlüğü'), B2(146, 41.0, 'fotoğraf'), B2(146, 45.4, 'krem'), B2(146, 52.2, 'çadır')]) | {'role': ROLES(('dk2', 146, [9.4, 41.4, 39, 18.0]), ('dk2', 146, [51.4, 35.0, 39.4, 25.0]))},
    act('dk2-146-3', 'Söz Varlığı 3', [5, 62.6, 91, 29.2], LINES(B2, 146, (69.6, 72.1, 74.6, 77.2, 79.7, 82.2, 84.7), ('İzo yanına mont, atkı, eldiven ve bere alsın.', 'Kazak ve bot giysin.', 'Kayak takımını da unutmasın.', 'Fotoğraf makinesini çantasına koysun.', 'Orada kayak yapsın ve kar topu oynasın.', 'Kardan adam yapsın ve fotoğraf çeksin.', 'Akşam otelde sıcak çay içsin ve dinlensin.'), g='a')),
])
page(D, 'dk2', 147, [act('dk2-147-s', 'Şarkı Zamanı', [5, 23.0, 90, 61.0], audio=AUD('dk2', 147, 'M.030'))], [BI(8.2, 154, 'dbt155-4'), BI(86.4, 156, 'dbt157-4b')])
page(D, 'dk2', 148, [
    act('dk2-148-1', 'Konuşma 1', [5, 8.6, 91, 25.2]),
    act('dk2-148-2', 'Konuşma 2', [5, 33.6, 91, 33.0]),
    act('dk2-148-3', 'Konuşma 3', [5, 66.8, 91, 28.0]),
])
PRG = ((('07:00', 'Uyanmak'), ('09:00', 'Kahvaltı'), ('10:00', 'Çadır kurmak'), ('11:00', 'Doğa yürüyüşü'), ('12:00', 'Fotoğraf çekmek'), ('13:00', 'Öğle yemeği')), (('15:00', 'Bisiklet sürmek'), ('17:00', 'Balık tutmak'), ('18:00', 'Oyun oynamak'), ('20:00', 'Akşam yemeği'), ('22:00', 'Yıldızları izlemek'), ('23:00', 'Uyumak')))
page(D, 'dk2', 149, [
    act('dk2-149-1a', 'Yazma 1 (a)', [5, 8.0, 91, 15.8], [CK(62.2, 15.3, g='a'), B2(149, 20.3, 'doğa', x=20, g='a'), B2(149, 20.3, 'doğada yürümeyi,', x=70, g='a'), B2(149, 22.8, 'çadırda kalmayı ve fotoğraf çekmeyi çok severim', g='a')]),
    act('dk2-149-1b', 'Yazma 1 (b)', [5, 26.4, 91, 36.4], [TX([x, round(y - 1.25, 2), 22.4, 2.5], t, g=h) for x, col in zip((12.4, 41.0), PRG) for y, (h, t) in zip((37.4, 41.9, 46.4, 50.8, 55.3, 59.7), col)]
        + [NUM(78.6, y, t, 25, 2.0, g=g) for g, r in (('ö', ((39.0, 'Çadır kurmak'), (41.6, 'Yemek hazırlamak'))), ('l', ((47.9, 'Yürüyüş, bisiklet,'), (50.4, 'balık tutmak'))), ('k', ((56.9, 'Köyü gezmek'), (59.4, 'Ata binmek')))) for y, t in r]),
    act('dk2-149-1c', 'Yazma 1 (c)', [5, 63.0, 91, 32.4], [it for k, (y, t, x, cy) in enumerate(((73.0, 'spor ayakkabı', 13.8, 70.5), (75.5, 'şapka', 55.8, 69.6), (78.1, 'güneş kremi', 22.1, 74.3), (80.6, 'çadır', 45.0, 75.2), (83.1, 'fotoğraf makinesi', 59.0, 76.2), (85.6, 'hırka', 14.3, 79.8), (88.1, 'olta', 23.4, 80.6), (90.7, 'sırt çantası', 26.8, 89.0), (93.2, 'gözlük', 53.0, 92.4)))
        for it in (CK(x, cy, 3.2, g=str(k)), B2(149, y, t, x=80, g=str(k)))]),
])
page(D, 'dk2', 150, [
    act('dk2-150-2', 'Yazma 2', [4, 3.0, 93, 91.0], [LB(48.8, 60.2, 12.1, 'Emre', g='g'), LB(75.6, 90.0, 12.1, 'Azamat', g='g'), LB(48.8, 60.2, 48.8, 'Azamat', g='a'), LB(75.6, 89.8, 48.7, 'Emre', g='a'), B2(150, 53.2, "BİŞKEK'E HOŞ GELDİN!", x=50, g='a'), B2(150, 52.5, '12:30', x=80, g='a', h=1.5)]
        + LINES(B2, 150, (56.5, 59.8, 62.1, 64.4, 66.6, 68.9, 71.2, 73.4, 75.7, 78.0, 80.2, 82.5, 90.4), ('Sevgili Arkadaşım Emre,', "Mektubun için teşekkür ederim. Ben Bişkek'te yaşıyorum.", 'Şehrime mutlaka gel. Çünkü Bişkek yeşil ve çok güzel bir şehir.', "Bişkek'te müzeler, parklar ve oyun alanları var.",
            "Önce Ala-Too Meydanı'na gideceğiz ve Tarih Müzesi'ni gezeceğiz.", "Sonra Oş Pazarı'na gideceğiz. Orada alışveriş yapacağız.", "Hafta sonu Ala-Arça'da yürüyüş yapacağız.", 'Bizim yemeklerimiz de çok meşhur.', 'Beşbarmak, mantı ve samsa yiyeceğiz. Kımız içeceğiz.', 'Bence sen bu yemekleri çok seveceksin.',
            'Sana şehrimin resimlerini de gönderiyorum.', 'Seni bekliyorum. Görüşmek üzere!', 'Arkadaşın Azamat.'), g='a')),
])
# ---- C. Biz İkimiz (TRT Çocuk). The cartoon is not on the site; only what the pictures tell is answered.
page(D, 'dk2', 151, [
    act('dk2-151-1', '1. etkinlik', [5, 9.6, 90, 16.4]),
    act('dk2-151-2', '2. etkinlik', [5, 26.2, 90, 7.2], [CK(64.4, 31.5)]),
    act('dk2-151-3', '3. etkinlik', [5, 33.8, 90, 33.4], [B2(151, 43.1, 'Deniz kenarına gidiyorlar.', x=20), B2(151, 63.3, 'Denizde yüzülür. Kumda oyun oynanır. Dondurma yenir.', g='y'), B2(151, 65.6, 'Piknik yapılır. Bisiklet sürülür.', g='y')]),
    act('dk2-151-4', '4. etkinlik', [5, 67.4, 90, 15.0]),
    act('dk2-151-5', '5. etkinlik', [5, 85.0, 65, 8.8]),
])
page(D, 'dk2', 152, [act('dk2-152-g', 'Maarif Türkçe Grubu', [6, 2.2, 88, 92.4])])
page(D, 'dk2', 153, [act('dk2-153-p', 'Proje Zamanı', [3, 2.0, 94, 94.0])])

# =================================================================== DİL BİLGİSİ VE TELAFFUZ — 10. ÜNİTE
RB = lambda i, l, r, code, *boxes, **k: act(i, l, r, audio=AUD('dbt', int(i[3:6]), code), **k) | {'role': ROLES(*[(b if b[0] == 'dbt' else ('dbt', int(i[3:6]), b)) for b in (boxes or [r])])}
RID = lambda x0, x1, ys, t: [LB(x0, x1, y, s, g='b') for y, s in zip(ys, t.split('|'))]
page(T, 'dbt', 145)
page(T, 'dbt', 146, [
    RB('dbt146-1', '1. etkinlik', [11, 19.4, 81, 44.0], 'S.135', [12.8, 28.0, 43.6, 13.4], [46.6, 46.0, 43.4, 17.0]),
    act('dbt146-2', '2. etkinlik', [11, 63.4, 81, 25.4]),
])
page(T, 'dbt', 147, [
    act('dbt147-3', '3. etkinlik', [9, 11.6, 80, 12.4]),
    act('dbt147-4', '4. etkinlik', [9, 25.2, 81, 35.4], [BT(147, 37.8, 'yaptın'), BT(147, 39.6, 'oynadım'), BT(147, 45.9, 'izliyorum', x=40, g='s'), BT(147, 45.9, 'yapıyorsun', x=78, g='s'), BT(147, 49.4, 'okuyorum'), BT(147, 53.7, 'yarın', x=30, g='y'), BT(147, 53.7, 'gideceğim.', x=60, g='y'), BT(147, 55.5, 'gideceksin'), LB(31.8, 39.0, 57.3, 'gideceğim')])
        | {'role': ROLES(*[('dbt', 147, [11.6, y, 77, h]) for y, h in ((33.0, 7.6), (43.0, 7.0), (52.4, 7.2))])},
    act('dbt147-5', '5. etkinlik', [9, 63.0, 81, 28.0], [BT(147, y, t) for y, t in ((69.7, 'Ben dün futbol oynadım.'), (73.6, 'Arkadaşım dün kitap okudu.'), (77.5, 'Ben şimdi soruları cevaplıyorum.'), (81.4, 'Arkadaşım şimdi beni dinliyor.'), (85.3, 'Ben yarın sinemaya gideceğim.'), (89.2, 'Arkadaşım yarın ders çalışacak.'))]),
])
page(T, 'dbt', 148, [
    RB('dbt148-1', '1. etkinlik', [11, 14.8, 81, 42.4], 'S.136', [13.6, 22.4, 43.4, 17.0], [46.4, 41.0, 42.4, 12.0]),
    act('dbt148-2', '2. etkinlik', [11, 57.8, 81, 12.0]),
    act('dbt148-3', '3. etkinlik', [11, 74.4, 81, 17.4]),
])
page(T, 'dbt', 149, [
    act('dbt149-4', '4. etkinlik', [7, 7.0, 82, 49.0], [it for k, (a, b, y, t) in enumerate(((17.8, 27.5, 42.4, 'Kitap okumak istiyorum ama çok gürültü var.'), (22.7, 17.8, 46.3, 'Piknik yapmak istiyorum ama yağmur yağıyor.'), (27.5, 13.0, 50.2, 'Alışverişe gitmek istiyorum ama param yok.'), (32.4, 22.7, 54.1, 'Müzeye gitmek istiyorum ama biletim yok.')))
        for it in (LN([36.2, a], [61.2, b], g=str(k)), BT(149, y, t, g=str(k)))]),
    act('dbt149-5', '5. etkinlik', [9, 57.6, 80, 34.4], [BT(149, 66.0, 'Top oynamak istiyorum'), BT(149, 73.6, 'çok ödevim var.'), BT(149, 81.2, 'Uçurtma uçurmak istiyorum'), BT(149, 88.8, 'kulaklığım yok.')]),
])
page(T, 'dbt', 150, [
    act('dbt150-1', '1. etkinlik', [11, 13.0, 81, 8.6], audio=AUD('dbt', 150, 'S.137')),
    act('dbt150-2', '2. etkinlik', [11, 23.8, 81, 22.8], audio=AUD('dbt', 150, 'S.138')),
    RB('dbt150-3', '3. etkinlik', [11, 47.0, 81, 46.4], 'S.139', [13.8, 72.4, 76, 20.0], ('dbt', 151, [21.4, 39.2, 55.4, 14.0]), tiles=[[11, 47.0, 81, 46.4], {'r': [9, 6.8, 80, 48.4], 'page': 151}]),
])
page(T, 'dbt', 151, [
    dict(act('dbt151-3', '3. etkinlik', [9, 6.8, 80, 48.4], skip=True), alias={'page': 150, 'act': 'dbt150-3'}),
    act('dbt151-4a', '4. etkinlik (a)', [7, 57.8, 41, 17.6], audio=AUD('dbt', 151, 'S.140')),
    act('dbt151-4b', '4. etkinlik (b)', [49, 57.8, 43, 17.6], RID(52.2, 85.8, (65.5, 67.35, 69.2, 71.05, 72.9), 'Bavulumu hazırladım,|Şapkamı da koydum.|Trene bindim, çuf çuf çuf,|Tatile gidiyorum.')),
])
page(T, 'dbt', 152, [
    RB('dbt152-1', '1. etkinlik', [11, 20.6, 81, 47.8], 'S.141', [13.0, 43.6, 36.6, 22.0], [54.0, 48.0, 36.0, 19.0]),
    act('dbt152-2', '2. etkinlik', [11, 69.0, 81, 19.0]),
])
page(T, 'dbt', 153, [
    act('dbt153-3', '3. etkinlik', [9, 11.6, 80, 31.8]),
    act('dbt153-4', '4. etkinlik', [7, 44.0, 83, 35.2], [it for g, y, x, a, b in (('f', 58.8, 45, 'futbol', 'sevmez'), ('b', 58.8, 72, 'balık', 'sevmez'), ('u', 75.3, 32, 'uçurtma', 'sever'), ('k', 75.3, 59, 'kitap', 'sever')) for it in (BT(153, y, a, x=x, g=g), BT(153, 60.8 if y < 60 else 76.9, b, x=x + 6, g=g))]),
    act('dbt153-5', '5. etkinlik', [9, 79.4, 81, 14.4], [LB(12.8, 84.8, y, t, g='a') for y, t in ((83.9, 'Ben futbol oynamayı severim. Çünkü çok eğlenceli.'), (86.4, 'Yüzmeyi de severim. Çünkü sağlıklı bir spor.'), (89.0, 'Ben erken kalkmayı sevmem.'), (91.5, 'Çünkü sabahları uyumak güzel.'))]),
])
page(T, 'dbt', 154, [
    RB('dbt154-1', '1. etkinlik', [11, 16.8, 81, 52.8], 'S.142', [13.0, 40.6, 36.6, 25.0], [53.8, 45.0, 36.4, 22.0]),
    act('dbt154-2', '2. etkinlik', [11, 70.0, 81, 22.6]),
])
page(T, 'dbt', 155, [
    act('dbt155-3', '3. etkinlik', [9, 11.0, 80, 33.8]),
    act('dbt155-4', '4. etkinlik', [9, 45.2, 81, 48.0], [BT(155, y, t) for y, t in ((80.3, 'Aslı, müzik dinlemekten hoşlanır ama yüzmekten hoşlanmaz.'), (84.0, 'Fatih, spor yapmaktan hoşlanır ama televizyon izlemekten hoşlanmaz.'), (87.6, 'Nur, resim yapmaktan hoşlanır ama alışveriş yapmaktan hoşlanmaz.'), (91.2, 'Ben kitap okumaktan hoşlanırım ama geç yatmaktan hoşlanmam.'))]),
])
page(T, 'dbt', 156, [
    act('dbt156-1', '1. etkinlik', [11, 13.0, 81, 8.6], audio=AUD('dbt', 156, 'S.143')),
    act('dbt156-2', '2. etkinlik', [11, 23.8, 81, 13.6], audio=AUD('dbt', 156, 'S.144')),
    RB('dbt156-3', '3. etkinlik', [11, 37.6, 81, 51.4], 'S.145', [13.8, 72.6, 76, 15.4], ('dbt', 157, [11.6, 39.0, 76, 27.0]), tiles=[[11, 37.6, 81, 51.4], {'r': [9, 6.8, 80, 60.2], 'page': 157}]),
])
page(T, 'dbt', 157, [
    dict(act('dbt157-3', '3. etkinlik', [9, 6.8, 80, 60.2], skip=True), alias={'page': 156, 'act': 'dbt156-3'}),
    act('dbt157-4a', '4. etkinlik (a)', [7, 67.4, 41, 17.8], audio=AUD('dbt', 157, 'S.146')),
    act('dbt157-4b', '4. etkinlik (b)', [49, 67.4, 43, 17.8], RID(52.4, 86.0, (75.3, 77.1, 79.0, 80.8, 82.6), 'Deniz, kum, güneş,|Haydi gel bize eş.|Bir, iki, üç, dört, beş,|Tatil çok güzel kardeş!')),
])
dump('dk2-u10', D, 0.7826, 'Ders Kitabı 2', U(125, 153))
dump('dbt-u10', T, 0.6669, 'Dil Bilgisi ve Telaffuz Kitabı', U(145, 157))
print('ok', len(D), len(T))
