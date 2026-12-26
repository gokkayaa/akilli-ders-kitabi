# Builds data/dk-u0.json (Ders Kitabı 1, Başlangıç Ünitesi s.7–14): only pictures, words and audio, nothing to fill in.
# usage: build_u0.py WORK   (WORK holds auto-dk.json from prep_unit.py)
import sys
from kit import *
W = sys.argv[1]
load(f'{W}/auto-dk.json')
D = {}
A1 = lambda n, i, label, rect, code: act(f'dk{n}-{i}', label, rect, audio=AUD('dk', n, code))
page(D, 'dk', 7, [act('dk7-t', 'Kahramanlarımız', [4, 23.4, 92, 73.4])])
page(D, 'dk', 8)
page(D, 'dk', 9, [A1(9, 1, 'Alfabe', [5, 3.2, 90, 24.2], 'S.001'), A1(9, 2, 'Sayılar', [5, 20.8, 90, 74.0], 'S.002')])
page(D, 'dk', 10, [A1(10, 3, 'Renkler', [5, 2.6, 90, 40.6], 'S.003'), A1(10, 4, 'Günler', [2, 43.4, 97, 51.0], 'S.004')])
page(D, 'dk', 11, [A1(11, 5, 'Mevsimler', [5, 2.4, 90, 88.4], 'S.005')])
page(D, 'dk', 12, [A1(12, 6, 'Aylar', [4, 3.0, 92, 91.4], 'S.006')])
page(D, 'dk', 13, [A1(13, 7, 'Günün Bölümleri', [5, 3.0, 90, 43.4], 'S.007'), A1(13, 8, 'Hava Durumu', [5, 46.6, 90, 47.4], 'S.008')])
page(D, 'dk', 14, [A1(14, 9, 'Sınıf Dili', [5, 3.0, 90, 85.6], 'S.009')])
dump('dk-u0', D, 0.7855, 'Ders Kitabı 1', [{'no': 0, 'title': 'Hoş Geldiniz', 'from': 7, 'to': 14}])
print('ok', len(D))
