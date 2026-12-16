"""blog/ocak-2027-kira-artis-orani (16 Ara 2026). 4 Ocak 2027'de TÜİK Aralık verisi açıklanınca KESIN doldurulup yeniden çalıştırılır."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from newpost import make, tl, table, hero
from blog_kira2027 import ORAN26
B = 'https://hesaplarsin.com'
KESIN = None   # 4 Ocak 2027'de: (oran, aylık TÜFE, yıllık TÜFE)
assert ORAN26[-1] == ('Aralık', 31.13)
p = lambda x: '%' + tl(x, 2)
t = lambda x: tl(x, 0) + ' TL'
# Bilinenler (TÜİK): Kasım 2026 yıllık %30,08; Aralık 2025 aylık %0,89, yıllık %30,89; Aralık 2026 kira oranı %31,13.
# Ocak 2027 oranı ≈ 31,13 + (Aralık 2026 yıllık TÜFE − Aralık 2025 yıllık TÜFE) / 12
def yillik_ara(a):
    return (1.3008 * (1 + a / 100) / 1.0089 - 1) * 100
def ocak(a):
    return 31.13 + (yillik_ara(a) - 30.89) / 12
SEN = [(a, yillik_ara(a), ocak(a)) for a in (0.5, 0.79, 1.2)]   # 0,79 = TCMB Piyasa Katılımcıları Anketi (Aralık 2026)
assert abs(yillik_ara(0.79) - 29.95) < 0.02
o_lo, o_mid, o_hi = SEN[0][2], SEN[1][2], SEN[2][2]
O = KESIN[0] if KESIN else o_mid
KIRALAR = [10000, 15000, 20000, 25000, 30000, 40000, 50000]
if KESIN:
    ust = f'<p>• Ocak 2027 kira artış oranı: <strong>{p(KESIN[0])}</strong> (TÜİK, 4 Ocak 2027)</p>'
    giris = f'TÜİK’in 4 Ocak 2027’de açıkladığı Aralık enflasyonuyla oran <strong>{p(KESIN[0])}</strong> olarak kesinleşti.'
    bolum = f'''  <h2>Ocak 2027 Kira Artış Oranı Ne Kadar Oldu?</h2>
  <p>TÜİK verisine göre Aralık 2026’da aylık enflasyon <strong>{p(KESIN[1])}</strong>, yıllık enflasyon <strong>{p(KESIN[2])}</strong> oldu. 12 aylık ortalamalara göre değişim ise <strong>{p(KESIN[0])}</strong>.</p>
'''
else:
    ust = (f'<p>• Ocak 2027 kira artış oranı tahmini: <strong>yaklaşık {p(o_mid)}</strong> (Aralık enflasyonuna göre {p(o_hi)} – {p(o_lo)})</p>'
           '<p>• Kesin oran <strong>4 Ocak 2027 Pazartesi saat 10:00</strong>’da TÜİK’in Aralık enflasyonuyla açıklanacak</p>')
    giris = 'Bu oran 4 Ocak 2027’de açıklanacak Aralık enflasyonuyla kesinleşir. Aralık dışındaki bütün aylar belli olduğu için tahmin aralığı çok dar.'
    bolum = f'''  <h2>Ocak 2027 Kira Artış Oranı Ne Kadar Olacak?</h2>
  <p>Ocak 2027 oranı, Ocak–Aralık 2026 aylarının yıllık TÜFE ortalamasıdır. Aralık 2026 oranında (%31,13) Aralık 2025’in yıllık enflasyonu (%30,89) hesaptaydı; Ocak’ta onun yerine Aralık 2026’nın yıllık enflasyonu girecek. Kasım 2026’da yıllık enflasyon %30,08’di; Aralık 2025’in aylık enflasyonu %0,89 olduğu için Aralık 2026 aylık enflasyonu bunun altında kalırsa yıllık enflasyon biraz daha düşer.</p>
''' + table(['Aralık 2026 aylık TÜFE', 'Aralık 2026 yıllık TÜFE', 'Ocak 2027 kira artış oranı'],
            [[p(a) + (' (TCMB anketi)' if a == 0.79 else ''), '≈ ' + p(y), '<strong>≈ ' + p(o) + '</strong>'] for a, y, o in SEN], 'Ocak 2027 kira artış oranı senaryoları') + f'''
  <p>TCMB’nin Aralık 2026 Piyasa Katılımcıları Anketi’nde Aralık ayı enflasyon beklentisi %0,79. Bu gerçekleşirse Ocak 2027 kira artış oranı yaklaşık <strong>{p(o_mid)}</strong> olur, yani Aralık’taki %31,13’ün biraz altında. Tahmin, yıllık oranların ortalamasıyla yapılan bir yaklaşımdır; TÜİK’in endeks üzerinden hesapladığı kesin oran bu tahminden 0,1 puan kadar sapabilir.</p>
'''
body = f'''
  <p class="lead">Ocak 2027’de kira sözleşmesi yenilenecek kiracılar ve ev sahipleri için yasal azami artış, TÜFE’nin <strong>12 aylık ortalamasına</strong> göre belirlenir. {giris}</p>

  <div class="highlight-box">
    <p><strong>Kısaca:</strong></p>
    {ust}
    <p>• Aralık 2026 oranı: <strong>%31,13</strong> · Kasım 2026: <strong>%31,23</strong></p>
    <p>• Sınır hem konut hem çatılı işyeri kiralarında geçerlidir (TBK m.344).</p>
  </div>

{bolum}
  <h2>Ocak 2027 Kira Zammı Tablosu</h2>
  <p>Mevcut kiranıza göre Ocak’ta istenebilecek en yüksek yeni kira ({"kesin oran" if KESIN else "≈ " + p(O) + " tahminiyle"}):</p>
''' + table(['Mevcut kira', 'Azami artış', 'Yeni kira (en fazla)'], [[t(k), t(k * O / 100), t(k * (1 + O / 100))] for k in KIRALAR], 'Ocak 2027 kira zammı tablosu') + f'''
  <p>Kendi kiranızı hesaplamak için <a href="{B}/kira-artis-hesaplama.html">kira artış hesaplama</a> aracını kullanabilirsiniz.</p>

  <h2>2026 Kira Artış Oranları (Ay Ay)</h2>
''' + table(['Sözleşme yenileme ayı', 'Yasal azami artış'], [[f'{a} 2026', p(o)] for a, o in ORAN26] + [['Ocak 2027', (p(KESIN[0]) if KESIN else '≈ ' + p(o_mid) + ' (4 Ocak’ta)')]], '2026 kira artış oranları') + f'''
  <p>2027’nin geri kalanında oranların nasıl seyredeceği için <a href="{B}/blog/kira-artisi-2027.html">2027 TÜFE ve kira artışı tahmini</a> yazımıza bakabilirsiniz.</p>

  <h2>Kiracı ve Ev Sahibi Nelere Dikkat Etmeli?</h2>
  <ul>
    <li><strong>Hangi ayın oranı?</strong> Sözleşmenin yenilendiği ayda açıklanan son oran uygulanır. Ocak 2027’de yenilenen sözleşmeler için 4 Ocak 2027’de açıklanacak oran geçerlidir.</li>
    <li><strong>Üst sınırdır:</strong> Taraflar daha düşük bir artışta anlaşabilir.</li>
    <li><strong>5 yıl kuralı:</strong> 5 yılı dolduran kira ilişkilerinde kira, mahkemece emsal kiralara göre yeniden belirlenebilir (TBK m.344/3).</li>
    <li><strong>İşyeri kiraları:</strong> Aynı sınır çatılı işyerleri için de geçerlidir; bkz. <a href="{B}/kira-stopaji-hesaplama.html">kira stopajı hesaplama</a>.</li>
  </ul>

  <h2>Kaynaklar</h2>
  <ul>
    <li>TÜİK Tüketici Fiyat Endeksi bültenleri (Aralık 2025: aylık %0,89, yıllık %30,89; Kasım 2026: aylık %1,11, yıllık %30,08, 12 aylık ortalama %31,13)</li>
    <li>TCMB Piyasa Katılımcıları Anketi (Aralık 2026)</li>
    <li>6098 sayılı Türk Borçlar Kanunu m.344</li>
  </ul>
'''
faq = [
    ('Ocak 2027 kira artış oranı ne zaman açıklanacak?', 'TÜİK Aralık 2026 enflasyonunu 4 Ocak 2027 Pazartesi saat 10:00’da açıklayacak. Ocak 2027 kira artış oranı o gün belli olur.'),
    ('Ocak 2027 kira artış oranı ne kadar olacak?', (f'Ocak 2027 kira artış oranı {p(KESIN[0])} oldu (TÜİK, 4 Ocak 2027).' if KESIN else f'Aralık 2026 aylık enflasyonu TCMB anketindeki %0,79 beklenti kadar gelirse oran yaklaşık {p(o_mid)} olur. Aralık enflasyonu %0,5–1,2 aralığında gelirse oran {p(o_hi)} ile {p(o_lo)} arasında kalır.')),
    ('2027 TEFE TÜFE oranı ne kadar?', f'TEFE 2005’ten beri yayımlanmıyor; kira artışında TÜFE’nin 12 aylık ortalaması kullanılır. Ocak 2027 için bu oran {"" if KESIN else "yaklaşık "}{p(O)}. 2027 yıl sonu enflasyon beklentisi TCMB anketinde %24,11, OVP hedefi %21.'),
    ('20.000 TL kira Ocak 2027’de ne kadar olur?', f'{"Kesin oranla" if KESIN else "Yaklaşık " + p(O) + " tahminiyle"} 20.000 TL kira en fazla {t(20000 * (1 + O / 100))} olur.'),
    ('Ev sahibi yasal sınırdan fazla zam isteyebilir mi?', 'Hayır. Konut ve çatılı işyeri kiralarında yenilenen dönemde artış, 12 aylık TÜFE ortalamasını geçemez.'),
]
rel = [('🏠', 'Kira Artış Hesaplama', 'Yeni kiranızı hesaplayın', f'{B}/kira-artis-hesaplama.html'),
       ('📅', 'Aralık 2026 Kira Artış Oranı', '%31,13', f'{B}/blog/aralik-2026-kira-artis-orani.html'),
       ('📈', '2027 TÜFE ve Kira Artışı Tahmini', 'Temmuz 2027 ve sonrası', f'{B}/blog/kira-artisi-2027.html'),
       ('🏢', 'Kira Stopajı Hesaplama', 'İşyeri kirasında %20', f'{B}/kira-stopaji-hesaplama.html')]
if __name__ == '__main__':
    title = (f'Ocak 2027 Kira Artış Oranı Belli Oldu: {p(KESIN[0])} – Kira Zammı Tablosu | Hesaplarsın' if KESIN else
             f'Ocak 2027 Kira Artış Oranı Tahmini: ≈ {p(o_mid)} – TÜFE ve Kira Zammı Tablosu | Hesaplarsın')
    desc = (f'Ocak 2027 kira artış oranı {p(KESIN[0])} (TÜİK). Kiranıza göre yeni kira tablosu.' if KESIN else
            f'Ocak 2027 kira artış oranı (TÜFE 12 aylık ortalama) tahmini ≈ {p(o_mid)}; kesin oran 4 Ocak’ta. 10.000–50.000 TL kiralar için yeni kira tablosu ve senaryolar.')
    make('ocak-2027-kira-artis-orani', title, desc,
         'ocak 2027 kira artış oranı, ocak ayı kira artış oranı 2027, 2027 ocak tefe tüfe oranı, ocak 2027 kira zammı',
         'Ocak 2027 Kira Artış Oranı', 'Ocak 2027 Kira Artış Oranı' + (' Belli Oldu' if KESIN else ': Ne Kadar Olacak?'),
         hero('🏠', 'Ocak 2027', 'ARALIK 2026 ORANI', '%31,13', 'OCAK 2027' + ('' if KESIN else ' TAHMİNİ'), (p(KESIN[0]) if KESIN else '≈ ' + p(o_mid)), '#1e3a8a', '#3b82f6'),
         ['Kira', 'Gündem'], body, faq, rel, date='2026-12-16', date_tr='16 Aralık 2026')
    print('ok', [(a, round(y, 2), round(o, 2)) for a, y, o in SEN])
