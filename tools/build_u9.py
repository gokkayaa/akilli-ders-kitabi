# Builds data/dk2-u9.json (Ders Kitabı 2, 9. Ünite s.99–124) and data/dbt-u9.json (telaffuz s.133–144).
# usage: build_u9.py WORK   (WORK holds auto-dk2.json / auto-dbt.json from prep_unit.py)
# Answers: from the book texts, the pictures and the listening scripts in the teacher's guide.
import sys
from kit import *
from roles import ROLES
from shapes import *
W = sys.argv[1]
load(f'{W}/auto-dk2.json', f'{W}/auto-dbt.json')
D, T = {}, {}
B2 = lambda n, y, text, **k: BL(f'dk2{n}', y, text, **k)
BT = lambda n, y, text, **k: BL(f'dbt{n}', y, text, **k)
U = lambda a, b: [{'no': 9, 'title': 'Mutlu Günüm', 'from': a, 'to': b}]
DBL = lambda p: f'Dil Bilgisi ve Telaffuz Kitabı s.{p}'
BI = lambda y, p, last: link([28.4, y, 38.0, 2.6], 'dbt', p, DBL(p), {'act': last}, f'dbt{p}-1')
page(D, 'dk2', 99, [act('dk2-99-h', 'Üniteye Hazırlık', [7, 86.0, 87, 10.6])])

# ---- A. Doğum Günü
def ACR(x, y, t, g, dx=3.05, dy=0, known=()):
    """crossword letters, one per cell"""
    return [NUM(round(x + i * dx, 2), round(y + i * dy, 2), c, 3.0, 2.3, g=g) for i, c in enumerate(t) if i not in known]
page(D, 'dk2', 100, [
    act('dk2-100-1', '1. ve 2. etkinlik', [5, 17.4, 90, 17.8], audio=AUD('dk2', 100, 'S.141') + AUD('dk2', 100, 'S.142')),
    act('dk2-100-3', '3. etkinlik', [5, 35.4, 91, 60.6], ACR(20.3, 46.7, 'HATIRADEFTERİ', 'h', 0, 2.38) + ACR(20.3, 61.0, 'DOĞUMGÜNÜPASTASI', 'd', known=(0,)) + ACR(60.1, 58.6, 'KABLOSUZKULAKLIK', 'k', 0, 2.38, (1, 11))
        + ACR(44.9, 70.5, 'OTOBÜSBİLETİ', 'o', known=(5,)) + ACR(72.4, 68.1, 'HEDİYEPAKETİ', 'p', 0, 2.38, (1,)) + [NUM(x, 41.7, c, 3.4, 2.7, g='ş') for x, c in ((69.1, 'H'), (73.4, 'E'), (77.8, 'D'), (86.5, 'Y'), (90.9, 'E'))]),
])
page(D, 'dk2', 101, [
    act('dk2-101-4', '4. etkinlik', [5, 2.2, 90, 92.8], [B2(101, 21.1, t, x=x) for x, t in ((18, 'Emre'), (39, 'Osman Dede'), (60, 'Esma'), (81, 'Zeynep'))], audio=AUD('dk2', 101, 'S.143'),
        tiles=[[5, 2.2, 90, 92.8], {'r': [5, 3.0, 90, 27.6], 'page': 102}], cols=1, nums=False)
        | {'role': ROLES(('dk2', 101, [7.4, 49.8, 42.4, 8.2]), ('dk2', 101, [50.8, 45.2, 42.6, 13.0]), ('dk2', 101, [7.4, 86.4, 42.4, 8.2]), ('dk2', 101, [50.8, 79.2, 42.6, 15.4]), ('dk2', 102, [51.0, 3.4, 43.0, 26.6]))},
])
R1 = D['101']['activities'][0]['role']; k = next(i for i, l in enumerate(R1['lines']) if l['t'].startswith('Şşşt'))
R1['lines'][k:k + 3] = [{'sp': 'Osman Dede', 't': 'Şşşt, sessiz olun çocuklar! Ali geliyor.', 'page': 101, 'r': [7.77, 86.54, 41.6, 1.5]}, {'sp': 'Hepsi', 't': 'İyi ki doğdun Ali! İyi ki doğdun Ali!', 'page': 101, 'r': [7.77, 88.05, 42.4, 2.95]},
    {'sp': 'Ali', 't': 'Aa, herkes burada! Çok teşekkür ederim, çok mutlu oldum.', 'page': 101, 'r': [7.77, 91.08, 41.6, 3.2]}]
R1['chars'] = list(dict.fromkeys(l['sp'] for l in R1['lines']))
page(D, 'dk2', 102, [
    dict(act('dk2-102-4', '4. etkinlik', [5, 3.0, 90, 27.6], skip=True), alias={'page': 101, 'act': 'dk2-101-4'}),
    act('dk2-102-5', '5. etkinlik', [5, 30.6, 90, 19.4], [B2(102, 39.6, 'Zeynep, Emre, Esma ve Osman Dede var.'), B2(102, 42.5, 'Çocukları Bursa\'ya götürecek.'), B2(102, 45.4, 'Onlar Bursa\'ya gidecekler.'), B2(102, 48.3, 'İki hafta sonra gidecekler.')]),
    act('dk2-102-6', '6. etkinlik', [5, 50.2, 90, 44.8], [it for g, a, b, y, p, q in (('o', 59.4, 69.4, 67.5, 'Doğum günün kutlu olsun.', 'Sağlıklı bir ömrün olsun.'), ('m', 90.0, 79.8, 77.8, 'Mutlu yıllar Ali.', 'Nice senelere.'), ('e', 79.6, 90.2, 88.0, 'İyi ki doğdun Ali.', 'Mutlu yıllar.'))
        for it in (LN([20.4, a], [41.4, b], g=g), B2(102, y, p, g=g), B2(102, y + 2.15, q, g=g))]),
])
page(D, 'dk2', 103, [
    act('dk2-103-7', '7. etkinlik', [5, 2.2, 90, 13.0], [CK(37.3, 13.6)]),
    act('dk2-103-8a', '8. etkinlik (a)', [5, 19.0, 37, 14.0], [B2(103, 26.3, "Arkadaşım Nurlan'ın", g='a'), B2(103, 28.9, 'doğum günü', g='a'), B2(103, 31.4, "12 Mayıs'ta.", g='a')]),
    act('dk2-103-8b', '8. etkinlik (b)', [48, 19.0, 46, 13.4]),
    act('dk2-103-gy', 'Gizemli Yolculuk', [1, 34.6, 98, 47.8], [NUM(64.3, 64.2, 'Bursa', 12, 2.4, g='g'), NUM(64.3, 66.6, 'gezisi', 12, 2.4, g='g')]),
])
page(D, 'dk2', 104, [
    act('dk2-104-1', 'Söz Varlığı 1 ve 2', [5, 9.6, 90, 17.0], audio=AUD('dk2', 104, 'S.144') + AUD('dk2', 104, 'S.145')),
    act('dk2-104-3', 'Söz Varlığı 3', [5, 27.0, 90, 36.6]),
    act('dk2-104-4a', 'Söz Varlığı 4 (a)', [5, 64.2, 90, 10.8], LINES(B2, 104, (69.0, 71.5, 74.0), ('Sen kendini nasıl hissediyorsun?', 'Arkadaşım kendini çok mutlu hissediyor.', 'Çünkü bugün onun doğum günü.'), g='a')),
    act('dk2-104-4b', 'Söz Varlığı 4 (b)', [5, 75.4, 90, 11.4], LINES(B2, 104, (80.7, 83.2, 85.7), ('Ben kendimi heyecanlı hissediyorum.', 'Çünkü yarın okulda futbol maçı var.', 'Ben de arkadaşlarımla oynayacağım.'), g='b')),
], [BI(91.0, 134, 'dbt136-4b')])
page(D, 'dk2', 105, [
    act('dk2-105-1', 'Dinleme 1', [5, 8.6, 90, 34.4]),
    act('dk2-105-2', 'Dinleme 2', [5, 42.8, 90, 52.2], [B2(105, 75.7, 'Yarın akşam'), B2(105, 89.3, "orman meydanında ve saat 19.00'da"), B2(105, 92.4, 'yarın akşam'), B2(105, 80.3, 'Yarın'), B2(105, 83.3, "19.00'da orman spor salonunda")], audio=AUD('dk2', 105, 'S.146'))
        | {'role': ROLES(('dk2', 105, [7.6, 71.2, 42, 23.0]), ('dk2', 105, [51.2, 74.4, 41.6, 19.8]))},
])
C3 = {'t': 43.6, 'b': 59.6, 'h': 75.6}
page(D, 'dk2', 106, [
    act('dk2-106-3', 'Dinleme 3', [5, 2.6, 90, 27.0], [CK(C3[c], y) for y, c in ((15.7, 'h'), (18.6, 't'), (21.6, 'h'), (24.5, 'b'), (27.5, 't'))]),
    act('dk2-106-4', 'Dinleme 4', [5, 31.2, 90, 16.0], [B2(106, y, t, x=x, g=str(y)) for y, row in ((40.0, ('yemek', 'Orman Meydanı', '23.10.2021', '19.00')), (44.5, ('yarış', 'Spor Salonu', '23.10.2021', '19.00'))) for t, x in zip(row, (44, 58, 72, 85))]),
    act('dk2-106-5', 'Dinleme 5', [5, 47.8, 90, 19.2], [B2(106, 54.1, 'yeniden ormanlar kralı oldu'), B2(106, 58.0, 'aslanın davetine gidecek'), B2(106, 61.8, 'o, yemek yemeyi çok sever'), B2(106, 65.6, 'onun yarışı var')]),
    act('dk2-106-6', 'Dinleme 6', [5, 68.4, 90, 24.2], LINES(B2, 106, (82.2, 84.4, 86.5, 88.6, 90.7), ('Ben tavşan ile kaplumbağanın yarışına gitmek isterim.', 'Çünkü ben sporu ve yarışmaları çok severim.', 'Yarışı arkadaşlarımla birlikte izleyeceğim.', 'Kaplumbağaya "Başarılar dilerim." diyeceğim.', 'Bence bu yarış çok eğlenceli olacak.'), g='a')),
])
page(D, 'dk2', 107, [
    act('dk2-107-1', 'Söz Varlığı 1', [5, 9.6, 90, 43.0], audio=AUD('dk2', 107, 'S.147')),
    act('dk2-107-2', 'Söz Varlığı 2', [5, 52.8, 90, 19.4], [B2(107, y, t, x=x, g=str(y)) for y, row in ((64.7, ('İyi ki doğdun.', 'Nice yaşlara.', 'Mutlu yıllar.')), (67.5, ('Bayramın kutlu olsun.', 'İyi bayramlar.', 'Nice bayramlara.')), (70.5, ('Başarılar dilerim.', 'İnşallah kazanırsın.', 'Tebrikler.'))) for t, x in zip(row, (52, 68, 85))]),
    act('dk2-107-3a', 'Söz Varlığı 3 (a)', [5, 72.4, 44, 22.0], LINES(B2, 107, (82.0, 84.1, 86.2, 88.3, 90.5), ('Nevruz Bayramı', 'Ramazan Bayramı', 'Kurban Bayramı', 'Bağımsızlık Günü', 'Zafer Günü'), x=20, g='a')),
    act('dk2-107-3b', 'Söz Varlığı 3 (b)', [50, 72.4, 45, 22.0], LINES(B2, 107, (82.0, 84.1, 86.2, 88.3, 90.5), ('Nevruzun kutlu olsun.', 'Bayramın mübarek olsun.', 'Hayırlı bayramlar.', 'Bağımsızlık günümüz kutlu olsun.', 'Zafer günümüz kutlu olsun.'), x=65, g='b')),
])
page(D, 'dk2', 108, [
    act('dk2-108-s', 'Şarkı Zamanı', [4, 17.0, 92, 35.4], audio=AUD('dk2', 108, 'M.027')),
    act('dk2-108-1', 'Konuşma 1', [5, 68.0, 92, 25.0], [B2(108, 75.7, 'Nurlan Asanov.', g='a'), *[B2(108, y, t, g='a') for y, t in ((77.8, "12 yaşındayım. Oş'ta doğdum."), (79.9, "Bişkek'te yaşıyorum."), (82.0, "Doğum günüm 12 Mayıs'ta."), (84.1, 'Futbol oynamayı çok severim.'))]]),
], [BI(8.2, 137, 'dbt138-4'), BI(56.0, 139, 'dbt139-4b')])
page(D, 'dk2', 109, [act('dk2-109-2', 'Konuşma 2', [5, 2.6, 90, 90.2], [B2(109, 43.2, 'bugün bayram.'), B2(109, 50.4, 'yarın yarışma var.')])])
page(D, 'dk2', 110, [
    act('dk2-110-1', 'Yazma 1', [5, 8.6, 91, 67.4], [B2(110, 54.6, '03.02.2022', g='a')] + LINES(B2, 110, (57.9, 60.0, 62.1, 64.3, 66.4, 68.5, 70.7), ('Merhaba Sevgili Arkadaşım Mizo,', 'Doğum günün kutlu olsun! Nice mutlu yıllara!', 'Çok özür dilerim. Doğum gününe gelemedim.', 'Çünkü ben çok hastaydım. Bütün gün yattım.', 'Şimdi iyiyim. Sana güzel bir hediye aldım.', 'Hafta sonu yanına geleceğim.', 'Arkadaşın İzo.'), g='a')),
    act('dk2-110-2', 'Yazma 2', [5, 76.0, 90, 17.4]),
])

# ---- B. Bayramınız Kutlu Olsun!
page(D, 'dk2', 111, [
    act('dk2-111-1', '1. etkinlik', [5, 19.6, 90, 59.8]),
    act('dk2-111-2', '2. etkinlik', [5, 80.0, 90, 15.2], [B2(111, 88.2, 'Nurettin Topçu Konferans Salonu'), B2(111, 91.1, "23 Nisan 2022, saat 10.00'da"), B2(111, 93.9, 'Şiir okuma, çocuk şarkıları, halk oyunları ve yarışmalar')]),
])
page(D, 'dk2', 112, [
    act('dk2-112-3', '3. etkinlik', [3, 3.0, 93, 65.0], [B2(112, 48.7, t, x=x) for x, t in ((17, '3. Vahap'), (39, '2. Emre'), (60, '4. Vilora'), (82, '1. İssa'))], audio=AUD('dk2', 112, 'S.148')),
    act('dk2-112-4', '4. etkinlik', [5, 68.2, 91, 21.2], [B2(112, 79.3, "25 Nisan 2022'de yazdı."), B2(112, 82.2, "23 Nisan Çocuk Bayramı'nı kutladılar."), B2(112, 85.1, 'Emre, Vahap, Vilora ve İssa yarıştı.'), B2(112, 87.9, 'Bence İssa kazandı.')]),
])
page(D, 'dk2', 113, [
    act('dk2-113-5', '5. etkinlik', [5, 3.4, 90, 18.6], [it for y, a, b in ((14.6, 'Iraklı', 'Düz ve uzun saçlı.'), (17.5, 'Kosovalı', 'Sarı saçlı.'), (20.4, 'Malili', 'Kıvırcık saçlı ve uzun boylu.')) for it in (B2(113, y, a, x=28, g=str(y)), B2(113, y, b, x=60, g=str(y)))]),
    act('dk2-113-6a', '6. etkinlik (a)', [5, 28.4, 90, 19.0], [B2(113, y, t, x=x, g=str(y)) for y, row in ((39.8, ('Nevruz Bayramı', "21 Mart'ta kutlarız.", 'Sümölök yaparız.')), (42.4, ('Ramazan Bayramı', 'Ramazandan sonra.', 'Büyükleri ziyaret ederiz.')), (45.1, ('Bağımsızlık Günü', "31 Ağustos'ta.", 'Konserlere gideriz.'))) for t, x in zip(row, (20, 50, 78))]),
    act('dk2-113-6b', '6. etkinlik (b)', [4, 49.6, 92, 44.2], [B2(113, 57.2, 'Azamat', x=50, g='a', h=1.2), B2(113, 57.2, 'Emre', x=80, g='a', h=1.2), B2(113, 61.7, 'NEVRUZ BAYRAMINA DAVET', g='a'), B2(113, 61.0, '15.03.2027', x=80, g='a', h=1.5)]
        + LINES(B2, 113, (65.0, 68.3, 70.6, 72.8, 75.1, 77.4, 79.6, 81.9, 84.2, 86.4, 89.8), ('Sevgili Arkadaşım Emre,', "Nasılsın? Ben çok iyiyim. 21 Mart'ta Nevruz Bayramı var.", "Biz Nevruz'u Bişkek'te, Ala-Too Meydanı'nda kutlayacağız.", 'Orada konser, oyunlar ve yarışmalar olacak.', 'Annem evde sümölök yapacak.', 'Biz de ona yardım edeceğiz.', 'Akşam hep birlikte yemek yiyeceğiz.',
            'Seni de bu bayrama davet ediyorum. Gelir misin?', 'Birlikte çok eğleneceğiz.', 'Cevabını bekliyorum.', 'Arkadaşın Azamat.'), g='a')),
])
SX = {'düz': 22.8, 'kıv': 31.4, 'kısa': 39.9, 'uzun': 48.3, 'göz': 57.5, 'yok': 67.9}
page(D, 'dk2', 114, [
    act('dk2-114-1', 'Söz Varlığı 1', [5, 8.6, 90, 24.4], audio=AUD('dk2', 114, 'S.149')),
    act('dk2-114-2', 'Söz Varlığı 2', [5, 32.6, 91, 47.8], [B2(114, 42.1, 'Kerem düz saçlı', g='k'), B2(114, 44.4, 've gözlüklü.', g='k')] + [it for g, cy, y, cs, t in (
        ('m', 52.6, (50.4, 52.6, 54.9), ('kıv', 'kısa', 'yok'), ('Mustafa kıvırcık,', 'kısa saçlı ve', 'gözlüksüz.')), ('a', 60.6, (58.8, 61.1, 63.4), ('kıv', 'göz'), ('Ayşe kıvırcık', 'saçlı ve gözlüklü.')),
        ('e', 68.6, (67.0, 69.3, 71.6), ('düz', 'uzun', 'yok'), ('Ebru düz,', 'uzun saçlı ve', 'gözlüksüz.')), ('n', 76.4, (74.4, 76.7, 79.0), ('kıv', 'yok'), ('Kaan kıvırcık,', 'sarı saçlı ve', 'gözlüksüz.')))
        for it in [CK(SX[c], cy, 3.0, g=g) for c in cs] + LINES(B2, 114, y, t, x=82, g=g)]),
    act('dk2-114-3', 'Söz Varlığı 3', [5, 80.4, 90, 15.2], LINES(B2, 114, (87.0, 89.3, 91.6, 93.8), ('Ben uzun boyluyum.', 'Siyah ve düz saçlıyım.', 'Kahverengi gözlüyüm.', 'Gözlüksüzüm.'), x=35, g='a') + LINES(B2, 114, (86.9, 89.2, 91.4, 93.7), ('Arkadaşım kısa boylu.', 'Sarı ve kıvırcık saçlı.', 'Yeşil gözlü.', 'Gözlüklü.'), x=80, g='b')),
])
page(D, 'dk2', 115, [
    act('dk2-115-1', 'Dinleme 1', [5, 13.8, 90, 22.0]),
    act('dk2-115-2', 'Dinleme 2', [5, 36.0, 91, 13.4], [CK(8.0, 40.8), CK(37.3, 40.8), CK(37.3, 44.1), CK(66.6, 44.1)]),
    act('dk2-115-3', 'Dinleme 3', [5, 50.2, 90, 47.2], [B2(115, 85.9, 'kız'), B2(115, 87.8, 'Yarın'), B2(115, 89.7, 'hediye'), B2(115, 93.5, 'Yarın akşam')]
        + ON(116, B2(116, 34.8, 'Pembe', x=38), B2(116, 34.8, 'çiçekli', x=49), B2(116, 37.0, 'annesine', x=56), B2(116, 37.0, 'kahverengi', x=85), B2(116, 39.1, 'siyah', x=20), B2(116, 39.1, 'küçük', x=57), B2(116, 41.2, 'Kırk gün', g='k'), B2(116, 43.3, 'sonra', g='k')),
        audio=AUD('dk2', 115, 'S.150'), tiles=[[5, 50.2, 90, 47.2], {'r': [6, 5.4, 88, 44.2], 'page': 116}]),
], [BI(4.4, 140, 'dbt141-4')])
WG = lambda g, x, *t: [NUM(x, round(21.0 + (i - (len(t) - 1) / 2) * 2.05, 2), s, 10.6, 2.0, g=g) for i, s in enumerate(t)]
page(D, 'dk2', 116, [
    dict(act('dk2-116-3', 'Dinleme 3', [6, 5.4, 88, 44.2], skip=True), alias={'page': 115, 'act': 'dk2-115-3'}),
    act('dk2-116-4', 'Dinleme 4', [5, 51.6, 90, 43.0], ON(117, *WG('1', 13.1, 'Sümeyye.'), *WG('2', 25.1, "Ali'nin", 'kardeşi.'), *WG('3', 37.2, 'Çünkü', 'bebek', 'yeni doğdu.'), *WG('4', 49.1, 'Annesine', 'benziyor.'), *WG('5', 61.1, 'Annesiyle', 'gidecek.'), *WG('6', 73.1, 'Mevlid', 'töreni', 'olacak.')),
        tiles=[[5, 51.6, 90, 43.0], {'r': [5, 4.4, 90, 28.6], 'page': 117}]),
])
page(D, 'dk2', 117, [
    dict(act('dk2-117-4', 'Dinleme 4', [5, 4.4, 90, 28.6], skip=True), alias={'page': 116, 'act': 'dk2-116-4'}),
    act('dk2-117-5', 'Dinleme 5', [5, 33.8, 90, 32.6], [B2(117, 45.1, "21.08.2021 tarihinde gitti."), B2(117, 50.0, 'Bebeğin küçük bir beşiği var.'), B2(117, 54.9, 'Gözleri kahverengi, saçları siyah.'), B2(117, 59.8, 'Pembe ve çiçekli bir elbise aldı.'), B2(117, 64.4, 'Ben oyuncak ayı almak isterim.')]),
    act('dk2-117-6', 'Dinleme 6', [5, 73.0, 90, 21.4], [it for k, (x, t) in enumerate(((20, ('Bebeği ziyaret ederiz.', 'Hediyeler götürürüz.', 'Bebek için dua ederiz.', 'Beşik toyu yaparız.')), (50, ('Evet, alırız.', 'Elbise, oyuncak ve', 'battaniye alırız.', 'Bazen beşik alırız.')), (80, ('Bizde ismi dedesi ya da', 'ninesi koyar. Çünkü', 'onlar ailenin', 'büyükleri.'))))
        for it in LINES(B2, 117, (83.8, 85.9, 88.0, 90.1), t, x=x, g=str(k))]),
])
page(D, 'dk2', 118, [
    act('dk2-118-1', 'Söz Varlığı 1', [5, 10.4, 91, 36.6]),
    act('dk2-118-2', 'Söz Varlığı 2', [5, 47.2, 90, 46.0], LINES(B2, 118, (79.7, 81.8, 84.0, 86.1, 88.2), ('Evet, harika bir fikir!', 'Tabii ki izleyelim.', 'Ben çizgi filmleri', 'çok severim.', 'Haydi, hemen gidelim!'), x=20, g='1')
        + LINES(B2, 118, (79.7, 81.8, 84.0, 86.1, 88.2), ('Teklifin için', 'teşekkür ederim.', 'Parkı çok seviyorum', 'ama maalesef bugün', 'gelemem'), x=40, g='2') + LINES(B2, 118, (77.6, 79.7, 81.8, 83.9, 86.0, 88.1), ('Olur, katılalım.', 'Harika bir fikir!', 'Kampta oyunlar', 'oynayacağız.', 'Yıldızları izleyeceğiz.', 'Çok eğleneceğiz.'), x=80, g='3')),
])
page(D, 'dk2', 119, [
    act('dk2-119-s', 'Şarkı Zamanı', [4, 13.4, 92, 43.6], audio=AUD('dk2', 119, 'M.028')),
    act('dk2-119-1', 'Konuşma 1 (a ve b)', [5, 69.4, 90, 22.4]),
], [BI(8.0, 142, 'dbt143-4'), BI(59.2, 144, 'dbt144-4b')])
page(D, 'dk2', 120, [
    act('dk2-120-1c', 'Konuşma 1 (c)', [5, 3.4, 90, 23.0], [B2(120, 18.7, 'kulaklık alalım'), LB(24.8, 44.6, 25.2, 'çanta'), B2(120, 22.7, 'çok güzel')]) | {'role': ROLES(('dk2', 120, [8.4, 8.0, 44.0, 18.0]))},
    act('dk2-120-2', 'Konuşma 2', [5, 29.4, 92, 66.0]),
])
page(D, 'dk2', 121, [
    act('dk2-121-1a', 'Yazma 1 (a)', [3, 9.6, 92, 27.4]),
    act('dk2-121-1b', 'Yazma 1 (b)', [4, 38.4, 92, 25.4], [B2(121, 45.9, 'Azamat', x=50, g='a', h=1.2), B2(121, 45.9, 'İzo', x=80, g='a', h=1.2), B2(121, 50.1, 'Sevgili Arkadaşım İzo,', g='a'), B2(121, 49.6, '26.04.2022', x=80, g='a', h=1.5)]
        + LINES(B2, 121, (53.4, 55.7, 58.0, 61.3), ('Davetin için çok teşekkür ederim. Doğum gününe mutlaka geleceğim.', 'Çünkü sen benim en iyi arkadaşımsın. Uzay gemini de çok merak ediyorum.', 'Sana güzel bir hediye getireceğim. İyi ki doğdun!', 'Görüşmek üzere. Arkadaşın Azamat.'), g='a')),
    act('dk2-121-2', 'Yazma 2', [5, 64.6, 90, 28.8], LINES(B2, 121, (85.3, 87.6, 89.8, 92.1), ('Ben doğum gününe gitmeyi tercih ederim.', 'Çünkü doğum günleri çok eğlenceli.', 'Orada arkadaşlarımla oyun oynayacağım ve pasta yiyeceğim.', 'Arkadaşıma güzel bir hediye vereceğim.'), g='a')),
])
# ---- C. Pırıl'ın Doğum Günü Pastası (TRT Çocuk). The cartoon is not on the site; only what the page itself tells is answered.
page(D, 'dk2', 122, [
    act('dk2-122-1', '1. etkinlik', [5, 9.8, 91, 24.4], [CK(28.7, 32.4)]),
    act('dk2-122-2', '2. etkinlik', [5, 34.6, 90, 26.8], [B2(122, 41.0, "Pırıl'ın.")]),
    act('dk2-122-3', '3. etkinlik', [5, 61.4, 90, 4.0]),
    act('dk2-122-4', '4. etkinlik', [5, 65.4, 90, 21.8]),
    act('dk2-122-5', '5. etkinlik', [28.5, 88.2, 65, 8.6]),
])
page(D, 'dk2', 123, [act('dk2-123-g', 'Maarif Türkçe Grubu', [6, 2.2, 88, 92.4])])
page(D, 'dk2', 124, [act('dk2-124-p', 'Proje Zamanı', [3, 2.0, 94, 92.6])])

# =================================================================== DİL BİLGİSİ VE TELAFFUZ — 9. ÜNİTE
RB = lambda i, l, r, code, *boxes, **k: act(i, l, r, audio=AUD('dbt', int(i[3:6]), code)) | {'role': ROLES(*[('dbt', int(i[3:6]), b) for b in (boxes or [r])], **k)}
RID = lambda x0, x1, ys, t: [LB(x0, x1, y, s, g='b') for y, s in zip(ys, t.split('|'))]
page(T, 'dbt', 133)
page(T, 'dbt', 134, [RB('dbt134-1', '1. etkinlik', [11, 21.4, 81, 69.0], 'S.123', [12.8, 30.0, 43.4, 14.0], [46.6, 48.0, 43.4, 17.4], [12.8, 69.0, 35.6, 20.2])])
page(T, 'dbt', 135, [
    act('dbt135-2a', '2. etkinlik (a)', [9, 11.6, 82, 43.0]),
    act('dbt135-2b', '2. etkinlik (b)', [9, 55.0, 80, 34.0], [BT(135, 67.6, 'Doğum günü kutlayacak.'), BT(135, 73.7, 'Pikniğe gidecek.'), BT(135, 79.7, 'Doğum günü kutladı.'), BT(135, 85.7, 'Yarın bisiklet sürecek.')]),
])
UP, DN = (34.85, 36.85, 38.8, 40.8, 42.75), (55.2, 57.2, 59.2, 61.2, 63.15)
def BOXT(x0, x1, ys, t, g): return [LB(x0, x1, y, s, g=g) for y, s in zip(ys, t.split('|'))]
page(T, 'dbt', 136, [
    act('dbt136-3', '3. etkinlik', [11, 6.8, 81, 19.0]),
    act('dbt136-4a', '4. etkinlik (a)', [11, 27.8, 81, 38.0], BOXT(14.2, 28.0, UP, "İki hafta önce|Isık Göl'e|gittim.", '1') + BOXT(24.4, 38.0, DN, 'İki gün önce|futbol|oynadım.', '2') + BOXT(34.4, 48.0, UP, 'Dün|kitap|okudum.', '3') + BOXT(44.3, 57.9, DN, 'Şimdi|ders|çalışıyorum.', '4')
        + BOXT(54.5, 68.1, UP, 'Yarın|sinemaya|gideceğim.', '5') + BOXT(64.2, 78.3, DN, 'İki gün sonra|pikniğe|gideceğim.', '6') + BOXT(74.9, 88.5, UP, "İki hafta sonra|Oş'a|gideceğim.", '7')),
    act('dbt136-4b', '4. etkinlik (b)', [11, 67.4, 81, 23.0], [BT(136, 76.5, 'Ben iki gün önce arkadaşlarımla futbol oynadım.'), BT(136, 82.6, 'Ben şimdi ders çalışıyorum.'), BT(136, 88.6, 'Ben yarın sinemaya gideceğim.')]),
])
page(T, 'dbt', 137, [
    RB('dbt137-1', '1. etkinlik', [9, 14.8, 80, 52.4], 'S.124', [11.2, 23.6, 43.2, 15.4], [43.8, 44.8, 43.4, 19.0]),
    act('dbt137-2', '2. etkinlik', [9, 68.2, 80, 21.6], [BT(137, 86.9, "Ben Temel'e saat alırım.")]),
])
PR = (('1', 65.0, 61.6, 62.0, 'spor çantası', 'Spor çantası çok büyük.'), ('2', 72.2, 65.0, 65.4, 'fotoğraf makinesi', 'Fotoğraf makinesi aldım.'), ('3', 68.6, 72.2, 72.5, 'mezuniyet töreni', 'Mezuniyet töreni yarın olacak.'),
      ('4', 80.3, 76.9, 77.2, "Ali'nin çantası", "Ali'nin çantası kırmızı."), ('5', 83.8, 80.3, 80.6, 'kapının kolu', 'Kapının kolu bozuldu.'))
page(T, 'dbt', 138, [
    act('dbt138-3', '3. etkinlik', [11, 11.6, 81, 43.6]),
    act('dbt138-4', '4. etkinlik', [11, 55.8, 81, 29.8], [it for g, a, b, y, p, q in PR for it in (LN([25.2, a], [31.2, b], g=g), BT(138, y, p, x=48, g=g), BT(138, y, q, x=75, g=g))]),
])
R5 = (83.9, 85.7, 87.55, 89.4, 91.25)
page(T, 'dbt', 139, [
    act('dbt139-1', '1. etkinlik', [9, 13.0, 80, 10.6], audio=AUD('dbt', 139, 'S.125')),
    act('dbt139-2', '2. etkinlik', [9, 23.8, 80, 14.4], audio=AUD('dbt', 139, 'S.126')),
    RB('dbt139-3', '3. etkinlik', [9, 38.8, 80, 36.6], 'S.127', [10.8, 45.4, 40, 12.2], [10.8, 58.8, 54, 15.6]),
    act('dbt139-4a', '4. etkinlik (a)', [7, 75.6, 40.8, 18.0], [BT(139, 91.8, 'Doğum günü.')], audio=AUD('dbt', 139, 'S.128')),
    act('dbt139-4b', '4. etkinlik (b)', [49, 75.6, 40, 18.0], RID(52.2, 85.8, R5, 'Üstünde mumlar yanar,|Çocuklar onu üfler.|Çok tatlıdır, herkes yer.|Bil bakalım arkadaşım!|Pasta.')),
])
page(T, 'dbt', 140, [
    RB('dbt140-1', '1. etkinlik', [11, 20.6, 81, 47.8], 'S.129', [13.6, 54.4, 36, 12.8], [54.0, 54.4, 35, 9.6]),
    act('dbt140-2', '2. etkinlik', [11, 70.0, 81, 22.4]),
])
page(T, 'dbt', 141, [
    act('dbt141-3', '3. etkinlik', [9, 11.0, 80, 51.0]),
    act('dbt141-4', '4. etkinlik', [9, 62.4, 81, 27.0], [it for y, cy, t, x in ((71.8, 71.4, 'Hiç kimse', 82.5), (75.8, 75.4, 'birkaçı', 82.5), (79.7, 79.3, 'hepsini', 68.7), (83.6, 83.2, 'hepiniz', 54.9), (87.6, 87.2, 'hepimiz', 68.7)) for it in (BT(141, y, t, g=t), ELC(x, cy, 13.2, 3.3, g=t))]),
])
page(T, 'dbt', 142, [
    RB('dbt142-1', '1. etkinlik', [11, 14.8, 81, 46.0], 'S.130', [14, 23.8, 41.6, 15.4], [46.6, 42.0, 43, 14.0]),
    act('dbt142-2', '2. etkinlik', [11, 61.8, 81, 29.0], ON(143, BT(143, 12.5, 'çok eğlenceli')), tiles=[[11, 61.8, 81, 29.0], {'r': [9, 5.6, 80, 8.4], 'page': 143}]),
])
page(T, 'dbt', 143, [
    dict(act('dbt143-2', '2. etkinlik', [9, 5.6, 80, 8.4], skip=True), alias={'page': 142, 'act': 'dbt142-2'}),
    act('dbt143-3', '3. etkinlik', [9, 14.0, 80, 39.4], [BT(143, 27.8, "İstanbul Akvaryum'da olacak."), BT(143, 33.9, "20 Ekim 2022'de olacak."), BT(143, 39.8, '5. sınıf öğrencileri katılacak.'), BT(143, 46.0, 'Gezi bir gün sürecek.'), BT(143, 51.9, 'Bence çok güzel olacak.', x=25), BT(143, 51.9, 'Otobüsle gidilecek.', x=65)]),
    act('dbt143-4', '4. etkinlik', [9, 53.2, 80, 40.6], [BT(143, y, t) for y, t in ((62.4, 'Etkinlik, satranç turnuvası hakkında.'), (68.2, 'Turnuva bir hafta sonra olacak.'), (74.3, 'Okulun spor salonunda olacak.'), (80.1, 'Okula otobüsle gideceğiz.'), (86.4, 'Turnuva üç saat sürecek.'), (92.3, '7. ve 8. sınıflar katılacak.'))]),
])
page(T, 'dbt', 144, [
    act('dbt144-1', '1. etkinlik', [11, 13.0, 81, 10.6], audio=AUD('dbt', 144, 'S.131')),
    act('dbt144-2', '2. etkinlik', [11, 23.6, 81, 13.2], audio=AUD('dbt', 144, 'S.132')),
    RB('dbt144-3', '3. etkinlik', [11, 36.8, 81, 39.2], 'S.133', [12.8, 52.0, 23.6, 23.2], [39.6, 59.6, 23.4, 13.8], [65.8, 54.6, 23.8, 20.6]),
    act('dbt144-4a', '4. etkinlik (a)', [7, 76.4, 43, 17.2], [BT(144, 91.8, 'İyi bayramlar!')], audio=AUD('dbt', 144, 'S.134')),
    act('dbt144-4b', '4. etkinlik (b)', [52, 76.4, 40, 17.2], RID(54.8, 88.4, R5, 'Annem kurabiye yapar,|Çocuklar şeker toplar.|Herkes mutlu olur.|Bil bakalım, bugün ne?|Bayram.')),
])
dump('dk2-u9', D, 0.7826, 'Ders Kitabı 2', U(99, 124))
dump('dbt-u9', T, 0.6669, 'Dil Bilgisi ve Telaffuz Kitabı', U(133, 144))
print('ok', len(D), len(T))
