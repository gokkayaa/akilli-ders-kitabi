# Builds data/dk-u4.json (Ders Kitabı 1, 4. Ünite s.95–124) and data/dbt-u4.json (telaffuz s.55–73).
# usage: build_u4.py WORK   (WORK holds auto-dk.json / auto-dbt.json from prep_unit.py)
# Answers: from the book texts, the pictures and the listening scripts in the teacher's guide, checked against the slides
# (made for an older print; their mistakes are not taken over).
import sys, math
from kit import *
from roles import ROLES
from shapes import *
from words import words, clean
W = sys.argv[1]
load(f'{W}/auto-dk.json', f'{W}/auto-dbt.json')
D, T = {}, {}
A = 0.7855
B1 = lambda n, y, text, **k: BL(f'dk{n}', y, text, **k)
BT = lambda n, y, text, **k: BL(f'dbt{n}', y, text, **k)
U4 = lambda a, b: [{'no': 4, 'title': 'Bir Günüm', 'from': a, 'to': b}]
DBL = lambda p: f'Dil Bilgisi ve Telaffuz Kitabı s.{p}'
LET = lambda x, y, g=None: EL([round(x - 1.95, 2), round(y - 1.3, 2), 3.0, 2.6], g=g)
def CLOCK(cx, cy, h, m, g):
    """the two hands of a printed clock face"""
    def hand(deg, r): t = math.radians(deg); return UL([cx, cy], [round(cx + r * math.sin(t), 2), round(cy - r * A * math.cos(t), 2)], g=g)
    return [hand(30 * (h % 12) + m / 2, 2.2), hand(6 * m, 3.5)]
def COL(n, x, ys, text, g, B=B1): return LINES(B, n, ys, text.split('|'), x=x, g=g)
def under(b, n, y0, y1, stems, g):
    out = []
    for t, x0, a, x1, e in words(b, n):
        if y0 <= a <= y1 and 16 < x0 < 82 and clean(t).startswith(stems):
            if t[-1] in '.,!?': x1 -= (x1 - x0) / len(t)
            out.append(UL([round(x0, 2), round(e - .05, 2)], [round(x1, 2), round(e - .05, 2)], g=g))
    return out

page(D, 'dk', 95, [act('dk95-h', 'Üniteye Hazırlık', [7, 86.0, 87, 11.0])])

# ---- A. Saat Kaç?
page(D, 'dk', 96, [
    act('dk96-1', '1. ve 2. etkinlik', [5, 16.4, 90, 49.6], audio=AUD('dk', 96, 'S.060') + AUD('dk', 96, 'S.061')),
    act('dk96-3', '3. etkinlik', [5, 67.0, 90, 26.4], LINES(B1, 96, (74.55, 76.67, 78.78, 80.9, 83.01, 85.12, 87.24, 89.36), (
        'Ben her sabah saat 07.00\'de kalkarım.', 'Elimi ve yüzümü yıkarım.', 'Kahvaltı ederim ve dişlerimi fırçalarım.', 'Saat 07.30\'da okula giderim.',
        'Öğleden sonra okuldan çıkarım ve eve gelirim.', 'Biraz dinlenirim. Sonra ders çalışırım.', 'Akşam kitap okurum.', 'Saat 22.00\'de yatarım.'), g='a')),
])
page(D, 'dk', 97, [
    act('dk97-4', '4. etkinlik', [5, 2.0, 91, 93.4], [NUM(x, y, c, 3, 2.6) for x, y, c in (
        (9.95, 15.25, '1'), (9.95, 26.1, '2'), (81.4, 26.1, '3'), (66.4, 30.75, '4'), (24.6, 30.75, '5'), (81.4, 15.25, '6'), (45.5, 30.75, '7'))],
        audio=AUD('dk', 97, 'S.062'))
        | {'role': ROLES(('dk', 97, [8, 41.0, 25, 10.4]), ('dk', 97, [50.5, 57.5, 43, 10.2]), ('dk', 97, [9, 85.7, 32, 8.7]), ('dk', 97, [55.5, 68.0, 29, 16.0]))},
])
page(D, 'dk', 98, [
    act('dk98-5', '5. etkinlik', [5, 3.6, 90, 25.6], [CIRC('dk', 98, w, p) for w, p in (('okula', (40, 13.3)), ('servisle', (57.5, 20.2)), ('zarf', (32.5, 23.6)))]
        + [ELC(31.6, 16.95, 13.2, 2.7), ELC(26.4, 27.1, 7.0, 2.7)]),
    act('dk98-6', '6. etkinlik', [5, 31.4, 90, 23.2], [B1(98, 44.66, 'yatmak', x=14), B1(98, 44.67, 'servise binmek', x=50), B1(98, 52.97, 'eve gelmek', x=20), B1(98, 52.97, 'okuldan çıkmak', x=45)]),
    act('dk98-7a', '7. etkinlik (a)', [5, 55.4, 91, 17.8], [it for x, a, b in ((28, 'yemek', 'yemek'), (42, 'servise', 'binmek'), (57, 'dinlenmek', ''), (71, 'el, yüz', 'yıkamak'), (86, 'ders', 'çalışmak'))
        for it in [B1(98, 69.7, a, x=x, g=str(x))] + ([B1(98, 71.85, b, x=x, g=str(x))] if b else [])]),
    act('dk98-7b', '7. etkinlik (b)', [5, 73.4, 91, 19.8], [
        B1(98, 87.64, 'Esma elini ve yüzünü yıkar', x=28), B1(98, 91.37, 'Esma 08.30\'da servise biner', x=28), B1(98, 83.91, 'Esma 15.00\'te okuldan çıkar'),
        B1(98, 87.64, 'Esma akşam ders çalışır', x=70), B1(98, 91.37, 'Esma 22.00\'de yatar', x=70)]),
])
page(D, 'dk', 99, [
    act('dk99-8', '8. etkinlik', [5, 8.2, 91, 16.4], [
        LB(35.0, 77.7, 17.3, 'her sabah kahvaltı ederim'), B1(99, 19.82, 'Öğleden sonra arkadaşlarımla futbol oynarım'), B1(99, 22.34, 'Akşam ders çalışırım')]),
    # the first letters of the şifre give MÜZE
    act('dk99-gy', 'Gizemli Yolculuk', [3, 25.0, 95, 41.4], LINES(B1, 99, (37.99, 40.11, 42.22, 44.34), (
        'Mutfakta kahvaltı ederim.', 'Ütülü kıyafetlerimi giyerim.', 'Zamanında okula giderim.', 'Evimi ve ailemi çok severim.'), g='ş') + [B1(99, 44.09, 'müzeye')]),
    act('dk99-1', 'Söz Varlığı 1', [4, 71.5, 95, 25.2], audio=AUD('dk', 99, 'S.063')),
])
S100 = {'2': (38.4, 'onu çeyrek geçiyor'), '3': (59.6, 'on buçuk'), '4': (80.9, 'on bire çeyrek var')}
page(D, 'dk', 100, [
    act('dk100-2', 'Söz Varlığı 2', [5, 5.6, 90, 42.4],
        [it for (g, (cx, t)), d in zip(S100.items(), ('10.15', '10.30', '10.45')) for it in (B1(100, 23.4, d, x=cx, g=g), TX([cx - 9.6, 27.0, 19.6, 2.3], t, g=g))]
        + [it for g, cx, h, m, t in (('5', 17.35, 7, 0, 'yedi'), ('6', 38.8, 9, 15, 'dokuzu çeyrek geçiyor'), ('7', 60.0, 11, 30, 'on bir buçuk'), ('8', 81.2, 15, 30, 'üç buçuk'))
           for it in CLOCK(cx, 34.1, h, m, g) + [TX([cx - 10.2, 45.3, 20.4, 2.3], t, g=g)]]),
    act('dk100-3', 'Söz Varlığı 3', [5, 48.2, 90, 42.8]),
])
Q, R_ = (43.34, 45.45), (48.07, 50.18, 52.3)
def QA(x, q, a, g): return COL(101, x, Q, q, g + 'a') + COL(101, x, R_, a, g + 'b')
page(D, 'dk', 101, [
    act('dk101-4', 'Söz Varlığı 4', [5, 2.8, 91, 61.0], [B1(101, 26.87, 'çeyrek'),
        B1(101, 24.76, 'Emre saat sekiz', x=60, g='sb'), B1(101, 26.86, 'buçukta servise', x=60, g='sb'),
        LB(75.5, 90.2, 20.02, 'Emre saat kaçta', g='da'), LB(75.5, 90.2, 22.13, 'derse başlar?', g='da'),
        B1(101, 24.75, 'Emre saat', x=82, g='db'), B1(101, 26.86, 'dokuzda', x=82, g='db'), B1(101, 28.98, 'derse başlar.', x=82, g='db')]
        + QA(16, 'Emre saat kaçta|öğle yemeği yer?', 'Emre saat on iki|buçukta öğle|yemeği yer.', '1') + QA(38, 'Emre saat kaçta|servise biner?', 'Emre saat|üçte servise|biner.', '2')
        + QA(60, 'Emre saat kaçta|eve gelir?', 'Emre saat üç|buçukta eve|gelir.', '3') + QA(82, 'Emre saat kaçta|akşam yemeği yer?', 'Emre saat|altıda akşam|yemeği yer.', '4')
        + [B1(101, 58.94, 'Emre saat kaçta', g='5a'), B1(101, 61.05, 'yatar?', g='5a'), B1(101, 57.13, 'Emre saat on', g='5b'), B1(101, 59.24, 'buçukta', g='5b'), B1(101, 61.35, 'yatar.', x=66, g='5b')]),
    act('dk101-5', 'Söz Varlığı 5', [5, 63.6, 91, 31.4],
        CLOCK(13.6, 74.1, 7, 0, '1') + [B1(101, 76.41, 'yedide', x=35, g='1')] + CLOCK(57.45, 74.1, 7, 30, '2') + [B1(101, 76.42, 'yedi buçukta', x=80, g='2'), B1(101, 78.53, 'okula giderim', g='2')]
        + CLOCK(13.6, 88.05, 22, 0, '3') + [B1(101, 90.36, 'onda', x=35, g='3'), B1(101, 92.48, 'yatarım', x=30, g='3')] + CLOCK(57.45, 88.05, 15, 0, '4') + [B1(101, 90.36, 'üçte', x=80, g='4'), B1(101, 92.48, 'okuldan gelirim', x=80, g='4')]),
])
PILL = lambda x, y: ELC(x, y, 15.2, 3.0)
page(D, 'dk', 102, [
    act('dk102-1', 'Dinleme 1 ve 2', [5, 21.8, 90, 30.0], audio=AUD('dk', 102, 'S.064') + AUD('dk', 102, 'S.065')),
    act('dk102-3', 'Dinleme 3', [5, 55.2, 90, 35.6], [PILL(26.4, 73.1), PILL(50.5, 70.3), PILL(74.75, 73.1), PILL(26.4, 88.7), PILL(50.5, 88.7), PILL(74.75, 86.0)]),
], [link([28.0, 6.8, 38.0, 3.0], 'dbt', 56, DBL(56), {'act': 'dbt59-5'}, 'dbt56-1')])
page(D, 'dk', 103, [
    act('dk103-4', 'Dinleme 4', [5, 2.6, 92, 49.4], [B1(103, y, t, x=x, g=str(k)) for k, (ys, row) in enumerate((
        ((28.69, 28.68, 28.78), ('okuldan gelirim', 'dinlenirim', 'ders çalışırım')), ((30.8, 30.79, 30.9), ('akşam yemeği yerim', 'televizyon izlerim', 'kitap okurum')),
        ((32.92, 32.91, 33.01), ('duş alırım', 'dişlerimi fırçalarım', 'yatarım')))) for x, y, t in zip((16, 41, 66), ys, row)]
        + [B1(103, y, t, x=x, g=str(y)) for y, row in ((46.35, ('Önce okuldan gelirim.', 'Sonra dinlenirim.', 'Daha sonra ders çalışırım.')), (50.18, ('Önce akşam yemeği yerim.', 'Sonra kitap okurum.', 'Daha sonra uyurum.')))
           for x, t in zip((20, 50, 80), row)]),
    act('dk103-5', 'Dinleme 5 (a)', [5, 52.0, 92, 42.4], [B1(103, y, t, x=x) for x, y, t in (
        (42, 62.82, "07.00'de"), (60, 62.83, 'Önce'), (89, 62.83, 'Sonra'), (88, 64.69, "08.00'de"), (53, 68.45, 'Öğleden sonra'), (45, 72.23, 'Akşam'), (62, 72.23, "19.30'da"), (62, 74.14, 'Her gece'),
        (85, 77.73, 'sabah'), (47, 79.59, 'Önce'), (38, 81.51, 'Daha sonra'), (65, 83.37, 'Öğleden önce'), (75, 85.28, 'öğle'), (65, 87.14, 'Öğleden sonra'), (45, 90.92, 'Sonra'), (68, 90.92, 'Daha sonra'), (88, 90.92, 'akşam'), (72, 92.83, "22.30'da"))],
        audio=AUD('dk', 103, 'S.066')),
])
CX = (36.0, 48.4, 60.75, 73.0, 85.25)
def XX(x, y, g): return [UL([x - 1.1, y - 1.0], [x + 1.1, y + 1.0], g=g), UL([x + 1.1, y - 1.0], [x - 1.1, y + 1.0], g=g)]
page(D, 'dk', 104, [
    act('dk104-5b', 'Dinleme 5 (b)', [5, 2.4, 90, 29.4], [it for x, d, n in zip(CX, '01110', '11101') for y, v in ((20.1, d), (26.3, n)) for it in ([CK(x, y, g=str(x))] if v == '1' else XX(x, y, str(x)))]),
    act('dk104-6', 'Dinleme 6', [5, 32.0, 90, 35.4], [CK(89.0, 40.4),
        CK(89.0, 46.0, g='2'), B1(104, 49.48, 'Negina sabah önce abdest alır. Sonra namaz kılar.', g='2'), CK(80.25, 51.6),
        CK(89.0, 57.2, g='4'), B1(104, 60.65, 'Daniel önce okuldan çıkar. Sonra eve gelir. Daha sonra yüzmeye gider.', g='4'),
        CK(89.0, 62.7, g='5'), B1(104, 66.29, 'Negina önce dersten çıkar. Sonra ders çalışır. Daha sonra eve gider.', g='5')]),
    act('dk104-7a', 'Dinleme 7 (a)', [5, 69.4, 91, 25.4], COL(104, 13, (82.41, 84.52, 86.64, 88.75, 90.87), 'el, yüz yıkamak|abdest almak|kahvaltı etmek|diş fırçalamak|okula gitmek', '1')
        + COL(104, 28, (80.29,), 'derse girmek', '2') + COL(104, 43, (80.5, 82.61), 'yemek yemek|oyun oynamak', '3')
        + COL(104, 57, (80.29, 82.4, 84.52, 86.63, 88.75), 'derse girmek|okuldan çıkmak|ders çalışmak|eve gelmek|yüzmek', '4') + COL(104, 72, (80.29,), 'yemek yemek', '5') + COL(104, 87, (80.49,), 'uyumak', '6')),
])
HD = lambda x, y, t, g: NUM(x, y, t, 9.5, 2.5, g=g)
C5 = {2: 42.4, 3: 57.1, 4: 71.75, 5: 86.4}
Y1, Y2, Y3 = (10.21, 12.32, 14.44, 16.55), (23.45, 25.57, 27.68, 29.8), (45.12, 47.25, 49.37, 51.5)
def B105(x, ys, t, g): return [LB(x - 5.1, x + 5.3, y, s, g=g) for y, s in zip(ys, t.split('|'))]
page(D, 'dk', 105, [
    act('dk105-7b', 'Dinleme 7 (b)', [5, 2.4, 91, 29.4],
        [HD(42.4, 6.7, '08.00', '2')] + B105(42.4, Y1, "Daniel saat|08.00'de|okula gider.", '2') + B105(57.1, Y1, "Daniel saat|15.00'te|okuldan|çıkar.", '3')
        + [HD(71.75, 6.7, '19.30', '4')] + B105(71.75, Y1, "Daniel saat|19.30'da|akşam yemeği|yer.", '4') + B105(86.4, Y1, "Daniel her|gece 22.00'de|uyur.", '5')
        + B105(27.75, Y2, "Negina saat|08.00'de|okula gider.", '6') + B105(42.4, Y2, "Negina saat|13.00'te|derse girer.", '7')
        + [HD(57.1, 20.0, '15.30', '8')] + B105(57.1, Y2, "Negina saat|15.30'da|dersten çıkar.", '8') + B105(71.75, Y2, "Negina saat|19.00'da|akşam yemeği|yer.", '9')
        + [HD(86.4, 20.0, '22.30', '10')] + B105(86.4, Y2, "Negina her|gece 22.30'da|uyur.", '10')),
    act('dk105-8', 'Dinleme 8', [5, 36.8, 91, 16.6], [it for k, (x, h, t) in enumerate(((27.75, '07.00', "Saat 07.00'de|kalkarım."), (42.4, '07.30', "Saat 07.30'da|okula|giderim."),
        (57.1, '15.00', "Saat 15.00'te|okuldan|çıkarım."), (71.75, '18.00', "Saat 18.00'de|ders|çalışırım."), (86.4, '22.00', "Saat 22.00'de|yatarım."))) for it in [HD(x, 41.7, h, str(k))] + B105(x, Y3, t, str(k))]),
    act('dk105-1', 'Söz Varlığı 1', [2, 59.6, 96, 36.0]),
])
LES = ('Matematik Türkçe Kırgızca İngilizce Tarih', 'Türkçe Matematik Rusça Kırgızca İngilizce', 'İngilizce Kırgızca Matematik Türkçe Biyoloji', 'Tarih Beden_Eğitimi Türkçe Matematik Rusça', 'Müzik Resim Tarih Bilişim Türkçe')
page(D, 'dk', 106, [
    act('dk106-2', 'Söz Varlığı 2', [5, 3.0, 90, 41.6], [LB(57.9, 83.7, 17.9, 'Bir hafta yedi gündür'), B1(106, 28.13, 'Pazartesi, salı, çarşamba,', g='2'), B1(106, 30.24, 'perşembe ve cuma', g='2'), B1(106, 41.12, 'Cumartesi ve pazar')]),
    act('dk106-3', 'Söz Varlığı 3', [5, 45.6, 90, 48.6], ON(107, B1(107, 5.12, 'Müzik', x=46, g='1'), B1(107, 5.11, 'Türkçe', x=55, g='1'), B1(107, 5.11, 'Matematik', x=66, g='1'),
        B1(107, 7.63, 'Sosyal', x=56, g='2'), B1(107, 7.63, 'Bilgiler', x=68, g='2'), B1(107, 10.15, 'öğleden'), B1(107, 12.67, 'önce', x=39, g='4'), B1(107, 12.67, 'Türkçe ve Matematik', x=65, g='4'),
        B1(107, 15.18, 'hafta', x=33, g='5'), B1(107, 15.19, 'yirmi beş', x=56, g='5')), tiles=[[5, 45.6, 90, 48.6], {'r': [5, 2.4, 92, 14.8], 'page': 107}], cols=1, nums=False),
])
page(D, 'dk', 107, [
    dict(act('dk107-3', 'Söz Varlığı 3', [5, 2.4, 92, 14.8], skip=True), alias={'page': 106, 'act': 'dk106-3'}),
    act('dk107-4', 'Söz Varlığı 4', [5, 17.8, 92, 22.4], [NUM(x, y, t.replace('_', ' '), 13.2, 2.5, g=str(x)) for y, row in zip((26.6, 29.35, 32.1, 34.75, 37.45), zip(*[r.split() for r in LES]))
        for x, t in zip((25.9, 40.25, 54.6, 69.0, 83.5), row)]),
    act('dk107-s', 'Şarkı Zamanı', [4, 52.4, 94, 43.8], audio=AUD('dk', 107, 'M.012') + AUD('dk', 107, 'M.013')),
], [link([29.0, 42.6, 38.0, 3.0], 'dbt', 59, DBL(59), {'act': 'dbt61-5'}, 'dbt59-1')])
page(D, 'dk', 108, [
    act('dk108-1', 'Konuşma 1', [5, 16.8, 90, 27.0]),
    act('dk108-2', 'Konuşma 2', [4, 43.8, 92, 50.4]),
], [link([29.0, 6.2, 38.0, 3.0], 'dbt', 62, DBL(62), {'act': 'dbt63-5b'}, 'dbt62-1')])
page(D, 'dk', 109, [
    act('dk109-1', 'Yazma 1', [5, 8.4, 92, 60.0], [LB(57.7, 88.4, 61.96, "Saat 11.45'te derse girer.", g='a'), B1(109, 64.08, "Öğle saat 13.00'te öğle yemeği yer. Öğleden sonra saat 14.15'te", g='a'), B1(109, 66.2, "kütüphanede ders çalışır. Kütüphaneden sonra saat 17.00'de eve gider.", g='a')]),
    act('dk109-2', 'Yazma 2', [5, 69.0, 92, 25.0], LINES(B1, 109, (73.49, 75.6, 77.72, 79.83, 81.95, 84.06, 86.18, 88.29), (
        'Ben uzayda saat 08.00\'de kalkarım.', 'Önce pencereden Dünya\'ya bakarım.', 'Sonra İzo ile kahvaltı ederim.', 'Kahvaltıdan sonra uzay aracını temizleriz.',
        'Öğleden sonra İzo ile spor yaparız.', 'Daha sonra birlikte oyun oynarız.', 'Akşam yıldızların fotoğrafını çekerim.', 'Gece saat 22.00\'de uyurum.'), g='a')),
])

# ---- B. Hobilerin Neler?
page(D, 'dk', 110, [
    act('dk110-1', '1. etkinlik', [4, 16.6, 92, 30.8], audio=AUD('dk', 110, 'S.067') + AUD('dk', 110, 'S.068')),
    act('dk110-2', '2. etkinlik', [4, 47.4, 92, 48.0], under('dk', 110, 55.5, 64.5, ('oyun', 'oyna', 'futbol', 'basketbol', 'bisiklet', 'sürerim'), 'Hasan')
        + under('dk', 110, 65.8, 74.8, ('yüz', 'balık', 'tutmayı', 'satranç', 'oyna'), 'Beşir') + under('dk', 110, 75.5, 77.4, ('müzik',), 'Gonca') + under('dk', 110, 75.5, 84.6, ('dinlemeyi', 'söyle', 'dans', 'etmeyi', 'ederiz', 'şarkı'), 'Gonca')
        + under('dk', 110, 85.6, 94.5, ('gezmeyi', 'görmeyi', 'fotoğraflarını', 'çekerim', 'oynamayı'), 'Ali'), audio=AUD('dk', 110, 'S.069')),
])
page(D, 'dk', 111, [
    act('dk111-3', '3. etkinlik', [5, 2.6, 92, 27.4], [CK(90.25, 11.9), CK(69.75, 15.8), CK(69.75, 19.7), CK(90.25, 23.6), CK(90.25, 27.5)]),
    act('dk111-4', '4. etkinlik', [5, 30.0, 92, 20.0], [LN([23.4, a], [34.8, b], g=g) if k == 0 else LN([56.4, b], [65.7, c], g=g) for g, a, b, c in (
        ('2', 39.4, 39.4, 43.4), ('3', 43.4, 35.4, 47.4), ('4', 47.4, 47.4, 39.4)) for k in (0, 1)]),
    act('dk111-5a', '5. etkinlik (a)', [5, 50.2, 92, 44.6], COL(111, 16, (76.12, 78.23), 'Futbol oynar.|Basketbol oynar.', '1') + COL(111, 38, (74.0, 76.12, 78.23), 'Yüzer.|Balık tutar.|Satranç oynar.', '2')
        + COL(111, 61, (74.05, 76.17, 78.28), 'Müzik dinler.|Şarkı söyler.|Dans eder.', '3') + COL(111, 82, (74.05, 76.16, 78.28), 'Gezer.|Fotoğraf çeker.|Köpeğiyle oynar.', '4')),
])
page(D, 'dk', 112, [
    act('dk112-5b', '5. etkinlik (b)', [5, 5.4, 90, 27.2], COL(112, 30, (11.66, 13.78, 15.89, 18.01), 'Hasan hafta içi parkta oyun oynar|Hafta sonu futbol oynar|Hafta sonu basketbol oynar|Hafta sonu bisiklet sürer', '1')
        + COL(112, 75, (11.76, 13.88, 15.99, 18.11), 'Gonca okuldan sonra müzik dinler|Her salı müzik kulübüne gider|Arkadaşlarıyla şarkı söyler|Arkadaşlarıyla dans eder', '2')
        + COL(112, 30, (28.48, 30.6), 'Her pazar havuzda yüzer|Evde satranç oynar', '3') + COL(112, 75, (24.3, 26.42, 28.53, 30.64), 'Ali hafta sonu yeni yerler gezer|Fotoğraf çeker|Fotoğraflardan albüm yapar|Köpeğiyle oynar', '4')),
    act('dk112-6', '6. etkinlik', [5, 42.6, 90, 18.4], LINES(B1, 112, (51.74, 54.26, 56.78), ('Hafta içi okuldan sonra ders çalışırım ve kitap okurum.', 'Akşam ailemle yemek yerim. Sonra televizyon izlerim.', 'Hafta sonu arkadaşlarımla futbol oynarım.'), g='a')),
    act('dk112-1', 'Söz Varlığı 1 ve 2', [5, 73.0, 90, 19.0], audio=AUD('dk', 112, 'S.070') + AUD('dk', 112, 'S.071')),
])
# the crossword: one square is 4.47 x 3.49; the red square, shared by TUTMAK and ÇEKMEK, holds the common letter M
def ROWW(x, y, w, g, dx=4.47, dy=0): return [NUM(round(x + i * dx, 2), round(y + i * dy, 2), c, 4, 3.2, g=g) for i, c in enumerate(w) if c != '.']
page(D, 'dk', 113, [
    act('dk113-4', 'Söz Varlığı 4', [5, 5.0, 92, 31.4], ROWW(45.25, 19.8, 'EKMEK', 'çek', 0, 3.48) + ROWW(63.1, 19.8, 'TMEK', 'et', 0, 3.48) + ROWW(22.9, 23.3, 'KOŞMA', 'koş') + ROWW(31.85, 26.75, 'TUT.AK', 'tut') + ROWW(22.9, 33.7, 'BİNME', 'bin')
        + [NUM(80.25, 28.6, 'M', 4, 2.6, g='h'), LB(74.2, 91.6, 31.75, 'Müzik dinlemek', g='h')]),
    act('dk113-5', 'Söz Varlığı 5', [5, 38.8, 92, 26.6], [B1(113, 54.61, 'oyun oynamak', x=66, g='1'), B1(113, 54.62, 'resim çizmek', x=78, g='1'), B1(113, 56.72, 'yüzmek', g='1'), B1(113, 58.84, 'resim'), B1(113, 60.95, "16.00'da"), B1(113, 63.07, 'kitap okurum', x=21), B1(113, 63.07, 'yüzme', x=50)]),
    act('dk113-6', 'Söz Varlığı 6', [5, 67.4, 92, 17.0], [B1(113, 73.39, "Timur'un hobileri futbol oynamak ve kitap okumak.", g='1'), B1(113, 75.51, 'O, her cumartesi futbol oynar', g='1'),
        B1(113, 79.89, "Nurlan'ın hobileri yüzmek ve satranç oynamak.", g='2'), B1(113, 82.0, 'O, her pazar havuza gider', g='2')]),
], [link([28.6, 90.0, 38.0, 3.0], 'dbt', 64, DBL(64), {'act': 'dbt68-9'}, 'dbt64-1')])
page(D, 'dk', 114, [
    act('dk114-1', 'Dinleme 1 ve 2', [5, 8.6, 90, 33.2], audio=AUD('dk', 114, 'S.072') + AUD('dk', 114, 'S.073')),
    act('dk114-3', 'Dinleme 3', [5, 42.2, 90, 49.8], [B1(114, 82.66, 'beslerim', x=36), B1(114, 86.39, 'okurum', x=35), B1(114, 90.11, 'piknik yaparım', x=37),
        B1(114, 78.88, 'Her sabah kahvaltı ederim'), B1(114, 82.66, 'Tenis raketiyle tenis oynarım', x=70), B1(114, 86.39, 'Akşam televizyon izlerim', x=70), B1(114, 90.11, 'Boya kalemleriyle resim çizerim', x=70)]),
])
page(D, 'dk', 115, [
    act('dk115-4', 'Dinleme 4', [5, 2.6, 92, 64.6], [B1(115, 28.78, 'beslerim'), B1(115, 30.9, 'balık'), B1(115, 35.12, 'meyve'), B1(115, 40.06, 'tenis oynamayı'), B1(115, 45.0, 'pikniğe giderim'), LET(14.2, 61.1)], audio=AUD('dk', 115, 'S.074')),
    act('dk115-5', 'Dinleme 5', [4, 67.2, 94, 27.4], [B1(115, y, t) for y, t in ((76.92, "Nedim her sabah işe başlar."), (80.9, 'Nedim penguenleri ve gorilleri besler.'), (84.92, "Nedim işten çıkar."),
        (88.95, 'Nedim genellikle evde dinlenir.'), (92.98, 'Nedim arkadaşlarıyla pikniğe gider.'))]),
])
page(D, 'dk', 116, [
    act('dk116-6', 'Dinleme 6', [5, 2.6, 91, 64.4], [B1(116, 21.08, '1, 5, 6, 7'), B1(116, 20.82, '2'), B1(116, 61.11, 'piknik yapmayı sever', x=30), B1(116, 65.29, 'meyve yemeyi sever', x=30),
        B1(116, 52.7, 'Nedim tenis oynamayı sever'), B1(116, 56.93, 'Nedim resim yapmayı sever'), B1(116, 61.11, 'Nedim televizyon izlemeyi sever', x=70), B1(116, 65.29, 'Goriller balık yemeyi sevmez', x=70)]),
    act('dk116-7', 'Dinleme 7', [5, 74.2, 90, 20.8], [B1(116, 84.77, 'Pamuk'), B1(116, 89.05, 'havuç yemeyi sever'), B1(116, 93.38, 'et yemeyi sevmez')]),
])
page(D, 'dk', 117, [
    act('dk117-1', 'Söz Varlığı 1', [5, 8.6, 92, 61.4], [B1(117, 55.46, "07.00'de kalkar", g='1'), B1(117, 57.58, 'Selen hafta içi her gün kitap okur.', x=20, g='1'),
        B1(117, 53.35, 'pikniğe gider', g='2'), B1(117, 55.47, 'Selen her cumartesi balık tutar.', x=70, g='2'), B1(117, 57.58, 'Selen hafta sonu bisiklet sürer.', x=70, g='2'),
        B1(117, 66.8, 'Selen hafta içi balık tutmaz.', x=20, g='3'), B1(117, 68.91, 'Selen hafta içi pikniğe gitmez.', x=20, g='3'), B1(117, 66.8, 'Selen hafta sonu tenis oynamaz.', x=70, g='4'), B1(117, 68.91, 'Selen hafta sonu yüzmez.', x=70, g='4')]),
    act('dk117-2', 'Söz Varlığı 2', [5, 70.2, 92, 24.6], [B1(117, 86.44, 'Öğleden sonra ablamla okuldan eve dönerim'), B1(117, 93.59, 'Asya her hafta sonu ailesiyle televizyon izler')] + ON(118,
        B1(118, 9.15, 'Okuldan sonra arkadaşlarımla basketbol oynarım'), B1(118, 16.6, 'Pınar kahvaltıdan sonra önce dişlerini fırçalar, sonra okula gider'), B1(118, 24.1, 'Amir arkadaşlarıyla satranç oynamayı sevmez'),
        B1(118, 31.65, 'Amir okulda spor yapmayı sever'), B1(118, 39.1, 'Nedim işten sonra önce eve gider, sonra evde dinlenir')), tiles=[[5, 70.2, 92, 24.6], {'r': [5, 3.2, 90, 37.4], 'page': 118}]),
])
C7 = {'2': (30.6, 46.7), '3': (53.0, 69.1), '4': (75.4, 91.5), '5': (21.1, 37.2), '6': (43.5, 59.6), '7': (65.9, 82.0)}
G7 = {'2': 'ders çalışmak,|müzik dinlemek', '3': 'futbol oynamak,|kitap okumak', '4': 'yüzmek,|resim yapmak', '5': 'satranç oynamak,|televizyon izlemek', '6': 'geç kalkmak,|gezmek', '7': 'dinlenmek,|pikniğe gitmek'}
page(D, 'dk', 118, [
    dict(act('dk118-2', 'Söz Varlığı 2', [5, 3.2, 90, 37.4], skip=True), alias={'page': 117, 'act': 'dk117-2'}),
    act('dk118-3', 'Söz Varlığı 3', [5, 41.4, 91, 53.6], [LB(*C7[k], y, t, g=k) for k, v in G7.items() for y, t in zip((52.8, 54.92) if k in '234' else (64.79, 66.9), v.split('|'))]
        + LINES(B1, 118, (80.14, 82.26), ('Ben hafta içi her gün okula giderim.', 'Ben her çarşamba futbol oynarım.'), x=20, g='a') + [LB(65.2, 87.2, 78.02, 'pikniğe giderim', g='b'), LB(52.4, 90.9, 80.14, 'Ben hafta sonu geç kalkarım.', g='b'), LB(52.4, 90.9, 82.26, 'Ben hafta sonu ailemle gezerim.', g='b')]
        + LINES(B1, 118, (89.36, 91.47, 93.59), ('Ben hafta içi geç kalkmam.', 'Ben hafta içi pikniğe gitmem.', 'Ben hafta içi balık tutmam.'), x=20, g='c') + LINES(B1, 118, (89.35, 91.47, 93.58), ('Ben hafta sonu okula gitmem.', 'Ben hafta sonu servise binmem.', 'Ben hafta sonu erken kalkmam.'), x=70, g='d')),
])
page(D, 'dk', 119, [
    act('dk119-s', 'Şarkı Zamanı', [5, 14.0, 74, 32.0], audio=AUD('dk', 119, 'M.014')),
    act('dk119-1a', 'Konuşma 1 (a)', [5, 60.0, 94, 38.0]),
], [link([29.0, 4.6, 38.0, 3.0], 'dbt', 69, DBL(69), {'act': 'dbt71-6'}, 'dbt69-1'), link([29.4, 49.8, 38.0, 3.0], 'dbt', 72, DBL(72), {'act': 'dbt73-5b'}, 'dbt72-1')])
def CELL(x0, x1, y, a, b, g): return [LB(x0, x1, y - 2.3, a, g=g), LB(x0, x1, y, b, g=g)] if b else [LB(x0, x1, y, a, g=g)]
page(D, 'dk', 120, [
    act('dk120-1b', 'Konuşma 1 (b)', [5, 2.6, 90, 33.4], [LB(44.4, 56.0, 22.55, 'Timur')] + CELL(31.0, 42.5, 12.36, 'kitap', 'okurum', '1') + CELL(60.5, 72.1, 12.36, 'futbol', 'oynarım', '2') + CELL(77.2, 88.7, 22.53, 'resim', 'yaparım', '3')
        + CELL(61.0, 72.5, 31.65, 'yüzerim', '', '4') + CELL(31.4, 43.0, 31.65, 'satranç', 'oynarım', '5') + CELL(12.2, 23.7, 22.53, 'bisiklet', 'sürerim', '6')),
    act('dk120-2', 'Konuşma 2', [5, 36.0, 90, 55.0]),
])
page(D, 'dk', 121, [
    act('dk121-1a', 'Yazma 1 (a)', [5, 8.8, 92, 67.4], LINES(B1, 121, (52.44, 54.56, 56.67, 58.79, 60.9, 63.02, 65.13, 67.25, 69.36), ('Resimden sonra', 'oyun oynar. Salı ve perşembe günleri', 'spor yapar. O, yüzmeyi çok sever.', 'Çarşamba günü bisiklet sürer.',
        'Perşembe günü babasıyla balık tutar.', 'Cumartesi genellikle televizyon izler.', 'Pazar günü gezer ve fotoğraf çeker.', 'Uykudan önce her zaman kitap okur.', 'Hiçbir zaman dans etmez.'), g='a')),
    act('dk121-1b', 'Yazma 1 (b)', [5, 76.2, 92, 19.0], [B1(121, 83.41, 'babamı', x=38, g='1'), B1(121, 83.41, 'Azamat', x=67, g='1'), B1(121, 83.42, '45', x=76, g='1'), B1(121, 85.53, 'takside', x=12, g='2'), B1(121, 85.52, "06.00'da", x=45, g='2'),
        B1(121, 85.53, 'Önce kahvaltı eder. Sonra işe gider.', x=70, g='3'), B1(121, 87.64, "Saat 18.00'de eve gelir. Akşam televizyon izlemeyi ve çay içmeyi sever.", g='3'),
        B1(121, 89.76, 'Hafta sonu genellikle benimle futbol oynar. Bazen birlikte balık tutarız.', g='3'), B1(121, 91.87, 'Babam geç kalkmayı sevmez. Ben babamı çok seviyorum.', g='3')]),
])
# ---- C. Akıllı Tavşan (TRT Çocuk; the cartoon is not on the site): answers from the slides
page(D, 'dk', 122, [
    act('dk122-1', '1. ve 2. etkinlik', [6, 9.6, 89, 16.6], [CK(39.0, 24.6)]),
    act('dk122-3', '3. etkinlik', [6, 25.8, 89, 15.0], [CK(31.0, 31.2), CK(75.3, 34.8)]),
    act('dk122-4', '4. etkinlik', [5.5, 40.8, 89.5, 7.6], [LET(38.75, 46.0)]),
    act('dk122-5', '5. etkinlik', [6, 48.8, 89, 16.6], [B1(122, 63.97, 'koleksiyon yapıyor', x=20), B1(122, 63.97, 'resim yapıyor', x=42), B1(122, 63.97, 'ip atlıyor', x=65)]),
    act('dk122-6', '6. etkinlik', [6, 65.4, 89, 7.0], [EL([28.0, 68.8, 3.8, 3.2])]),
    act('dk122-7', '7. etkinlik', [6, 73.0, 72, 14.0], [LB(50.1, 66.9, 81.95, 'basketbol oynamayı')]),
    act('dk122-8', '8. etkinlik', [32, 87.2, 63, 8.4]),
])
page(D, 'dk', 123, [act('dk123-g', 'Maarif Türkçe Grubu', [6, 7.6, 88, 77.0])])
page(D, 'dk', 124, [act('dk124-p', 'Proje Zamanı', [3, 2.0, 94, 94.0])])

# =================================================================== DİL BİLGİSİ VE TELAFFUZ — 4. ÜNİTE
RB = lambda i, l, r, code, *boxes, **k: act(i, l, r, audio=AUD('dbt', int(i[3:5]), code)) | {'role': ROLES(*[('dbt', int(i[3:5]), b) for b in (boxes or [r])], **k)}
page(T, 'dbt', 55)
page(T, 'dbt', 56, [
    RB('dbt56-1', '1. etkinlik', [11, 23.6, 81, 54.0], 'S.054', [13.8, 45.6, 35, 18.0], [54, 45.6, 35, 18.0], [13.8, 64.4, 51, 12.0]),
    act('dbt56-2', '2. etkinlik', [11, 78.0, 81, 15.0], ON(57, LB(50.7, 85.6, 45.92, 'Evet, ben her gün spor yaparım'), BT(57, 56.9, 'kahvaltı ederim')), tiles=[[11, 78.0, 81, 15.0], {'r': [9, 6.8, 80, 51.4], 'page': 57}]),
])
page(T, 'dbt', 57, [
    dict(act('dbt57-2', '2. etkinlik', [9, 6.8, 80, 51.4], skip=True), alias={'page': 56, 'act': 'dbt56-2'}),
    act('dbt57-3', '3. etkinlik', [9, 63.0, 80, 30.0]),
])
page(T, 'dbt', 58, [
    act('dbt58-4a', '4. etkinlik (a)', [11, 7.0, 81, 36.0]),
    act('dbt58-4b', '4. etkinlik (b)', [11, 44.4, 81, 48.0], COL(58, 40, (61.08, 62.84, 64.6), 'kahvaltı ederim,|servise binerim,|okula giderim.', '1', BT) + COL(58, 80, (59.31,), 'Öğle yemeği yerim.', '2', BT)
        + COL(58, 40, (71.59, 73.35), 'Okuldan çıkarım,|eve gelirim.', '3', BT) + COL(58, 80, (71.59, 73.35), 'Akşam yemeği yerim,|kitap okurum.', '4', BT) + COL(58, 40, (83.46,), 'Yatarım.', '5', BT)),
])
page(T, 'dbt', 59, [
    act('dbt59-4c', '4. etkinlik (c)', [9, 7.0, 80, 16.6], [BT(59, 16.19, 'her sabah'), BT(59, 18.13, 'her gün'), BT(59, 20.01, 'her gece'), BT(59, 21.94, 'her akşam')]),
    act('dbt59-5', '5. etkinlik', [9, 24.0, 80, 16.6], [BT(59, 29.64, "her sabah 08.00'de başlar"), BT(59, 32.76, 'Evet, ben her gün spor yaparım'), BT(59, 35.87, 'Ben her akşam kitap okurum.'), BT(59, 38.92, "Ben her gece 22.00'de yatarım.")]),
    RB('dbt59-1', '1. etkinlik', [9, 48.6, 80, 45.6], 'S.055', [11.5, 56.6, 48.5, 9.8], [11.5, 69.6, 48.5, 11.0], [11.5, 82.8, 48.5, 9.6]),
])
page(T, 'dbt', 60, [
    act('dbt60-2', '2. etkinlik', [11, 7.0, 81, 21.4]),
    act('dbt60-3', '3. etkinlik', [11, 33.0, 81, 35.6], [BT(60, 45.04, 'kahvaltıdan önce yüzümü yıkarım'), BT(60, 61.9, 'kahvaltıdan sonra dişlerimi fırçalarım')]),
    act('dbt60-4', '4. etkinlik', [11, 69.0, 81, 24.0], [BT(60, 88.98, 'kahvaltı ederim', x=30, g='1'), BT(60, 88.98, 'okula giderim', x=70, g='1'), BT(60, 91.57, 'Okuldan', x=30, g='1'), BT(60, 91.57, 'kahvaltı ederim.', x=70, g='1')]
        + ON(61, *[BT(61, y, t, x=x, g=str(k)) for k, (y1, y2, a, b, c, d) in enumerate(((9.2, 11.72, 'yemek yerim', 'ders çalışırım', 'Yemekten', 'ders çalışırım.'), (14.42, 16.95, 'ders çalışırım', 'oyun oynarım', 'Oyundan', 'ders çalışırım.'),
            (19.48, 22.0, 'okula giderim', 'spor yaparım', 'Okuldan', 'spor yaparım.')), 2) for y, x, t in ((y1, 30, a), (y1, 70, b), (y2, 30, c), (y2, 70, d))]),
        tiles=[[11, 69.0, 81, 24.0], {'r': [9, 7.0, 80, 16.4], 'page': 61}]),
])
page(T, 'dbt', 61, [
    dict(act('dbt61-4', '4. etkinlik', [9, 7.0, 80, 16.4], skip=True), alias={'page': 60, 'act': 'dbt60-4'}),
    act('dbt61-5', '5. etkinlik', [9, 24.0, 80, 66.0], [BT(61, 46.56, 'pazar'), BT(61, 52.2, 'Rusça ve Tarih'), BT(61, 57.14, 'Müzik'), BT(61, 75.65, 'Tarih'), BT(61, 81.99, 'Türkçe ve Müzik'), BT(61, 87.63, 'salı')]),
])
page(T, 'dbt', 62, [
    act('dbt62-1', '1. etkinlik', [11, 13.0, 81, 21.0], audio=AUD('dbt', 62, 'S.056')),
    act('dbt62-2', '2. etkinlik', [11, 35.4, 81, 28.8], audio=AUD('dbt', 62, 'S.057')),
    act('dbt62-3', '3. etkinlik', [11, 64.8, 81, 23.0], audio=AUD('dbt', 62, 'S.058')),
])
RID = lambda x0, x1, ys, t: [LB(x0, x1, y, s, g='b') for y, s in zip(ys, t.split('|'))]
page(T, 'dbt', 63, [
    RB('dbt63-4', '4. etkinlik', [9, 7.0, 80, 57.0], 'S.059', [11.5, 14.6, 62, 24.2], [11.5, 42.2, 45, 20.4]),
    act('dbt63-5a', '5. etkinlik (a)', [9, 66.8, 39.6, 23.0], [BT(63, 85.34, 'Pazartesi.', h=1.6)], audio=AUD('dbt', 63, 'S.060')),
    act('dbt63-5b', '5. etkinlik (b)', [49, 66.8, 40, 23.0], RID(52.2, 86.0, (79.1, 80.95, 82.75, 84.6, 86.45), 'Hafta içi beş gündür,|Beş gün okula giderim.|Son gün hangi gündür?|Bil bakalım arkadaşım!|Cuma.')),
])
page(T, 'dbt', 64, [RB('dbt64-1', '1. etkinlik', [11, 24.6, 81, 65.0], 'S.061', [14, 33.2, 41, 16.6], [14, 55.6, 40, 7.6], [14, 73.4, 40, 10.6])])
KIM = lambda x, xb, y1, y2, y3, a, b, s, g: [BT(KP, y1, a, x=x, g=g)] + ([BT(KP, y2, b, x=x, g=g)] if b else []) + [BT(KP, y3, s, x=xb, g=g)]
KP = 65
k65 = KIM(77, 68, 68.36, 0, 75.76, 'yüzmek', '', 'Beşir yüzmeyi sever.', 'b1') + KIM(38, 28, 83.17, 84.93, 90.57, 'müzik', 'dinlemek', 'Gonca müzik dinlemeyi sever.', 'g1') + KIM(77, 68, 83.17, 0, 90.57, 'gezmek', '', 'Ali gezmeyi sever.', 'a1')
KP = 66
k66 = [it for ys, l, r in (((11.96, 13.72, 18.71), ('futbol', 'oynamak', 'Hasan futbol oynamayı sever.'), ('balık', 'tutmak', 'Beşir balık tutmayı sever.')), ((25.82, 27.59, 32.58), ('şarkı', 'söylemek', 'Gonca şarkı söylemeyi sever.'), ('fotoğraf', 'çekmek', 'Ali fotoğraf çekmeyi sever.')),
    ((39.69, 41.45, 46.39), ('basketbol', 'oynamak', 'Hasan basketbol oynamayı sever.'), ('satranç', 'oynamak', 'Beşir satranç oynamayı sever.')), ((53.38, 55.14, 60.25), ('dans', 'etmek', 'Gonca dans etmeyi sever.'), ('köpeğiyle', 'oynamak', 'Ali köpeğiyle oynamayı sever.')))
    for it in KIM(40, 30, *ys, *l, l[2]) + KIM(80, 70, *ys, *r, r[2])]
page(T, 'dbt', 65, [
    act('dbt65-2', '2. etkinlik', [9, 17.4, 80, 43.0], [BT(65, 52.32, 'kitap okumayı', x=26), BT(65, 52.32, 'balık tutmayı', x=66), BT(65, 58.84, 'şarkı söylemeyi severim', x=35), BT(65, 58.84, 'şarkı söylemeyi sevmem', x=70)]),
    act('dbt65-3', '3. etkinlik', [9, 60.6, 80, 32.6], k65 + ON(66, *k66), tiles=[[9, 60.6, 80, 32.6], {'r': [11, 6.6, 81, 55.6], 'page': 66}]),
])
page(T, 'dbt', 66, [
    dict(act('dbt66-3', '3. etkinlik', [11, 6.6, 81, 55.6], skip=True), alias={'page': 65, 'act': 'dbt65-3'}),
    act('dbt66-4', '4. etkinlik', [11, 62.4, 81, 31.0], [BT(66, 78.41, 'Evet, Onur bisiklet sürmeyi sever.'), BT(66, 84.64, 'Onur spor yapmayı ve resim çizmeyi sever.'), BT(66, 90.86, 'Onur balık tutmayı ve yüzmeyi sevmez.')]),
])
page(T, 'dbt', 67, [
    act('dbt67-5', '5. etkinlik', [9, 7.0, 80, 24.6], [it for y, cy, t, s in ((17.24, 16.9, 'yüzmek', 1), (20.48, 20.1, 'kitap okumak', 1), (23.65, 23.3, 'futbol oynamak', 1), (26.88, 26.5, 'balık tutmak', 0), (30.05, 29.7, 'dans etmek', 0)) for it in (BT(67, y, t, x=20, g=t), CK(34.1 if s else 41.3, cy, 2.0, g=t))]
        + [BT(67, 20.71, 'Yüzmeyi ve futbol oynamayı severim.', x=70), BT(67, 26.94, 'Balık tutmayı ve dans etmeyi sevmem.', x=70)]),
    act('dbt67-6', '6. etkinlik', [9, 39.6, 81, 31.0], [BT(67, 68.83, 'kardeşimle oynarım')]),
    act('dbt67-7', '7. etkinlik', [9, 70.8, 81, 22.4]),
])
page(T, 'dbt', 68, [
    act('dbt68-8a', '8. etkinlik (a)', [11, 12.0, 81, 41.4], [BT(68, 47.74, 'arkadaşlarıyla'), BT(68, 49.5, 'bizimle'), BT(68, 51.26, 'benimle')]),
    act('dbt68-8b', '8. etkinlik (b)', [11, 53.4, 81, 19.8], [BT(68, 59.25, 'Babamla.'), BT(68, 63.48, 'Arkadaşlarıyla.'), BT(68, 67.66, 'Bizimle.'), BT(68, 71.83, 'Benimle.')]),
    act('dbt68-9', '9. etkinlik', [11, 74.4, 81, 17.0], [BT(68, 83.99, 'öğle yemeğini arkadaşlarımla yerim.'), BT(68, 90.22, 'okula kardeşimle giderim.')]),
])
page(T, 'dbt', 69, [
    RB('dbt69-1', '1. etkinlik', [9, 15.8, 80, 42.6], 'S.062', [11.8, 23.2, 40, 13.6], [11.8, 42.6, 40, 9.0]),
    act('dbt69-2', '2. etkinlik', [9, 58.6, 81, 28.4], [BT(69, 85.58, 'Ben sık sık spor yaparım.', x=25), BT(69, 85.58, 'Hayır, bazen bisiklet sürerim.', x=65)]),
])
page(T, 'dbt', 70, [
    act('dbt70-3', '3. etkinlik', [11, 12.6, 81, 43.0]),
    act('dbt70-4', '4. etkinlik', [11, 56.8, 81, 30.0], [BT(70, 75.94, 'Her zaman'), BT(70, 77.82, 'bazen', x=37), BT(70, 77.82, "15.00'te", x=78), BT(70, 79.76, 'Sık sık'), BT(70, 81.64, 'Hiçbir zaman', x=20), BT(70, 81.64, "21.30'da", x=60)], audio=AUD('dbt', 70, 'S.063')),
])
MZ = {"Esma": [[39.12, 21.15], [39.12, 22.03], [29.96, 22.03], [29.96, 28.67], [39.91, 28.67], [39.91, 33.37], [41.59, 33.37], [41.59, 34.84]], "Zeynep": [[59.56, 21.15], [59.56, 21.86], [65.29, 21.86], [65.29, 26.44], [60.26, 26.44], [60.26, 25.03], [55.77, 25.03], [55.77, 26.44], [49.16, 26.44], [49.16, 30.08], [54.63, 30.08], [54.63, 32.08], [58.5, 32.08], [58.5, 28.79], [61.76, 28.79], [61.76, 33.43], [59.12, 33.43], [59.12, 34.84]], "Ali": [[78.94, 21.15], [78.94, 21.92], [72.16, 21.92], [72.16, 24.5], [73.74, 24.5], [73.74, 26.73], [81.15, 26.73], [81.15, 28.44], [82.03, 28.44], [82.03, 29.67], [78.33, 29.67], [78.33, 34.84], [77.97, 34.84]]}
page(T, 'dbt', 71, [
    act('dbt71-5', '5. etkinlik', [9, 7.0, 80, 41.0], [it for n, y, x, t in (('Esma', 46.5, 38, 'yere çöp atmaz.'), ('Zeynep', 42.1, 75, 'resim çizer.'), ('Ali', 46.33, 75, 'müzik dinler.')) for it in [dict(u, blue=True) for u in PATH(MZ[n], n)] + [BT(71, y, t, x=x, g=n)]]),
    act('dbt71-6', '6. etkinlik', [9, 49.4, 80, 28.0], [BT(71, 55.79, 'Genellikle futbol oynarım.'), BT(71, 60.72, 'Evet, her zaman erken kalkarım.'), BT(71, 65.66, 'Evet, bazen geç yatarım.'), BT(71, 70.53, 'Evet, sık sık spor yaparım.'), BT(71, 75.47, 'Hiçbir zaman yere çöp atmam.')]),
])
page(T, 'dbt', 72, [
    act('dbt72-1', '1. etkinlik', [11, 13.0, 81, 21.0], audio=AUD('dbt', 72, 'S.064')),
    act('dbt72-2', '2. etkinlik', [11, 35.4, 81, 31.4], audio=AUD('dbt', 72, 'S.065')),
    act('dbt72-3', '3. etkinlik', [11, 66.8, 81, 22.4], audio=AUD('dbt', 72, 'S.066')),
])
page(T, 'dbt', 73, [
    RB('dbt73-4', '4. etkinlik', [9, 7.0, 80, 64.0], 'S.067', [12, 16.0, 75, 26.8], [12, 47.8, 75, 21.8]),
    act('dbt73-5a', '5. etkinlik (a)', [9, 70.8, 40, 21.6], audio=AUD('dbt', 73, 'S.068')),
    act('dbt73-5b', '5. etkinlik (b)', [50, 70.8, 42, 21.6], RID(52.0, 85.6, (80.75, 82.6, 84.4, 86.25, 88.05), 'Pazartesi yüzerim,|Salı günü gezerim,|Çarşamba top oynarım,|Perşembe resim yaparım,|Cuma şarkı söylerim.')),
])
dump('dk-u4', D, 0.7855, 'Ders Kitabı 1', U4(95, 124))
dump('dbt-u4', T, 0.6669, 'Dil Bilgisi ve Telaffuz Kitabı', U4(55, 73))
print('ok', len(D), len(T), sum(len(p['activities']) for p in D.values()), sum(len(p['activities']) for p in T.values()))
