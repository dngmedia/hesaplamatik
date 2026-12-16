"""blog/kira-artisi-2027 yeniden yazımı (24 Ekim 2026). 3 Kasım ve sonrası verilerle AY26 sözlüğü güncellenip yeniden çalıştırılır."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from newpost import make, tl, table, hero
B = 'https://hesaplarsin.com'
ORAN26 = [('Ocak', 34.88), ('Şubat', 33.98), ('Mart', 33.39), ('Nisan', 32.82), ('Mayıs', 32.43), ('Haziran', 32.24),
          ('Temmuz', 32.03), ('Ağustos', 31.90), ('Eylül', 31.79), ('Ekim', 31.49), ('Kasım', 31.23), ('Aralık', 31.13)]
# Yıllık TÜFE (%) — 2025 gerçekleşen; 2026 Tem–Ağu, kira oranlarındaki aylık farktan türetilmiş; Eyl 2026 TÜİK
Y = {'2025-10': 32.87, '2025-11': 31.07, '2025-12': 30.89, '2026-07': 31.96, '2026-08': 31.63, '2026-09': 29.73, '2026-10': 29.77, '2026-11': 30.08}
# Kasım 2026 TÜİK (3.12.2026): yıllık %30,08, aylık %1,11, 12 aylık ort. %31,13.
# Aralık 2026: TCMB Piyasa Katılımcıları Anketi (Aralık 2026) yıl sonu beklentisi %29,93.
# 2027: iki senaryo — OVP hedefi (2027 sonu %21) ve PKA beklentisi (2027 sonu %24,11); yıllık TÜFE doğrusal iner.
PKA26, OVP27, PKA27 = 29.93, 21.0, 24.11
Y['2026-12'] = PKA26
Y2 = dict(Y)
for k in range(1, 13):
    Y[f'2027-{k:02d}'] = PKA26 + (OVP27 - PKA26) * k / 12
    Y2[f'2027-{k:02d}'] = PKA26 + (PKA27 - PKA26) * k / 12
def ort(son_ay, YY=None):  # son_ay = (yıl, ay): kira oranı = önceki 12 ayın yıllık TÜFE ortalaması
    YY = YY or Y
    y, m = son_ay; keys = []
    for _ in range(12):
        keys.append(f'{y}-{m:02d}'); m -= 1
        if m == 0: y, m = y - 1, 12
    return sum(YY[k] for k in keys) / 12, keys
O_OCAK27 = 31.13 + (Y['2026-12'] - Y['2025-12']) / 12   # Aralık 2026 kesin oranı %31,13 üzerinden
# Aralık 2026 oranı (Kasım TÜFE ile 3 Aralık'ta açıklanır): Kasım 2025 aylık %0,87, yıllık %31,07 (TÜİK 3.12.2025)
ARA_SEN = []
for _m in (0.3, 0.6, 1.0):   # 20 Kasım tahmini (arşiv); gerçekleşen: aylık %1,11 → yıllık %30,08 → %31,13
    _ynov = (1.2977 * (1 + _m / 100) / 1.0087 - 1) * 100
    ARA_SEN.append((_m, _ynov, 31.23 + (_ynov - 31.07) / 12))
O_ARA26 = 31.13
assert abs((1.2977 * 1.0111 / 1.0087 - 1) * 100 - 30.08) < 0.02   # Kasım yıllık TÜFE tutarlılık kontrolü
O_TEM27, _ = ort((2027, 6))
O_OCAK28, _ = ort((2027, 12))
O_TEM27b, _ = ort((2027, 6), Y2)
O_OCAK28b, _ = ort((2027, 12), Y2)
t = lambda x: tl(x, 0) + ' TL'
p = lambda x: '%' + tl(x, 2)
K = 20000
body = f'''
  <p class="lead">Konut ve işyeri kiralarında yıllık artış, Türk Borçlar Kanunu gereği <strong>TÜFE’nin 12 aylık ortalamasıyla</strong> sınırlıdır. Bu nedenle 2027’de kiraların ne kadar artacağı, 2026 ve 2027’de enflasyonun nasıl seyredeceğine bağlı. Bu yazıda 2026’da ay ay uygulanan oranları, 2027 TÜFE beklentisini ve 2027’de kira zammı için tahminlerimizi bulacaksınız.</p>

  <div class="highlight-box">
    <p><strong>Kısaca:</strong></p>
    <p>• Aralık 2026 yasal kira artış oranı: <strong>%31,13</strong> (TÜİK, 3 Aralık 2026) · Kasım: %31,23</p>
    <p>• Kasım 2026 yıllık TÜFE: <strong>%30,08</strong> · TCMB anketi 2026 sonu beklentisi <strong>%29,93</strong>, 2027 sonu <strong>%24,11</strong> · OVP 2027 hedefi <strong>%21</strong></p>
    <p>• Ocak 2027 kira artış oranı tahmini: yaklaşık <strong>{p(O_OCAK27)}</strong> · Temmuz 2027: yaklaşık <strong>{p(O_TEM27)}</strong></p>
    <p>• Sınır hem konut hem çatılı işyeri kiralarında geçerlidir.</p>
  </div>

  <h2>Kira Artış Oranı Nasıl Belirlenir?</h2>
  <p>Türk Borçlar Kanunu’nun 344. maddesine göre konut ve çatılı işyeri kiralarında yenileme dönemindeki artış, bir önceki kira yılındaki <strong>TÜFE’nin 12 aylık ortalamalara göre değişim oranını</strong> geçemez. Oran her ayın 3’ünde TÜİK enflasyon bülteninde yayımlanır ve o ay yenilenen sözleşmelere uygulanır. Sözleşmede daha düşük bir oran yazıyorsa o oran geçerlidir.</p>
  <p>11 Haziran 2022 ile 1 Temmuz 2024 arasında konut kiralarında geçici olarak <strong>%25 sınırı</strong> uygulanmıştı. Bu dönem sona erdiğinden bugün tüm konut ve işyeri kiralarında 12 aylık TÜFE ortalaması esas alınıyor. Beş yılını dolduran kira sözleşmelerinde ise kira bedeli emsallere göre yeniden belirlenebilir (TBK m.344/3).</p>

  <h2>2026’da Ay Ay Kira Artış Oranları</h2>
''' + table(['Sözleşme yenileme ayı', 'Yasal azami artış', f'{t(K)} kira → yeni kira'], [[f'{a} 2026', p(o), t(K * (1 + o / 100))] for a, o in ORAN26], '2026 kira artış oranları') + f'''
  <p>Oranlar yıl boyunca yavaş yavaş düştü; çünkü 12 aylık ortalamaya giren yeni aylardaki yıllık enflasyon, çıkan aylardakinden düşük. Kendi kiranızı hesaplamak için <a href="{B}/kira-artis-hesaplama.html">kira artış hesaplama</a> aracını kullanabilirsiniz.</p>

  <h2>2027 TÜFE (TEFE-TÜFE) Tahmini</h2>
  <p><strong>Kısa cevap:</strong> 2027 yıl sonu TÜFE oranı tahmini TCMB Piyasa Katılımcıları Anketi’nde (Aralık 2026) <strong>%24,11</strong>, Orta Vadeli Program’da <strong>%21</strong>. 2027’de kira artışında kullanılacak 12 aylık TÜFE ortalaması ise Ocak 2027’de yaklaşık <strong>{p(O_OCAK27)}</strong> (<a href="{B}/blog/ocak-2027-kira-artis-orani.html">Ocak 2027 kira artış oranı</a>) olacak ve yıl boyunca düşecek.</p>
''' + table(['Yıl', 'Yıl sonu TÜFE (OVP, Eylül 2026)', 'Yıl sonu TÜFE (TCMB anketi, Aralık 2026)'], [['2026', '%28,4 (beklenti)', '%29,93'], ['2027', '%21 (hedef)', '%24,11'], ['2028', '%13,5 (hedef)', '–'], ['2029', '%9 (hedef)', '–']], '2027 TÜFE tahminleri') + f'''
  <p>Kira artışında “TEFE” artık kullanılmıyor; yalnızca TÜFE’nin 12 aylık ortalaması esas alınıyor. Kasım 2026’da yıllık TÜFE %30,08 oldu (aylık %1,11). TCMB’nin Aralık 2026 Piyasa Katılımcıları Anketi’nde 2027 sonu beklentisi %24,11; yani piyasa, enflasyonun OVP hedefinin üzerinde kalmasını bekliyor.</p>

  <h2>Aralık 2026 Kira Artış Oranı Belli Oldu: %31,13</h2>
  <p>TÜİK’in 3 Aralık 2026’da açıkladığı Kasım verisine göre aylık enflasyon <strong>%1,11</strong>, yıllık enflasyon <strong>%30,08</strong>, 12 aylık ortalama değişim ise <strong>%31,13</strong> oldu. Aralık’ta yenilenen sözleşmelerde uygulanabilecek en yüksek artış budur: {t(K)} kira en fazla <strong>{t(K * 1.3113)}</strong> olur. Ayrıntılı tablo için <a href="{B}/blog/aralik-2026-kira-artis-orani.html">Aralık 2026 kira artış oranı</a> yazımıza bakın.</p>

  <h2>2027 Kira Zam Oranı Tahmini</h2>
  <p>Kira oranı geçmiş 12 ayın ortalaması olduğu için enflasyondaki düşüşü gecikmeli yansıtır. Yıllık enflasyonun 2026 sonunda TCMB anketindeki %29,93’e, 2027 sonunda ise OVP hedefi %21’e veya anket beklentisi %24,11’e doğrusal olarak indiğini varsayarak hesapladığımız tahminler:</p>
''' + table(['Sözleşme yenileme ayı', 'OVP senaryosu (2027 sonu %21)', 'Piyasa beklentisi (2027 sonu %24,11)'], [
    ['Ocak 2027', '≈ ' + p(O_OCAK27), '≈ ' + p(O_OCAK27)],
    ['Temmuz 2027', '≈ ' + p(O_TEM27), '≈ ' + p(O_TEM27b)],
    ['Ocak 2028', '≈ ' + p(O_OCAK28), '≈ ' + p(O_OCAK28b)]], '2027 kira artışı tahmini') + f'''
  <p>Ocak 2027 oranı iki senaryoda da aynıdır; çünkü yalnızca Aralık 2026 verisine bağlıdır. {t(K)} kira Ocak 2027’de yaklaşık {t(K * (1 + O_OCAK27 / 100))}, Temmuz 2027’de piyasa beklentisiyle yaklaşık {t(K * (1 + O_TEM27b / 100))} olur. Ocak 2027 oranı, TÜİK’in 4 Ocak 2027’de açıklayacağı Aralık verisiyle kesinleşecek; bu sayfa her ay güncellenir.</p>

  <h2>Kiracı ve Ev Sahibi İçin Bilmeniz Gerekenler</h2>
  <ul>
    <li><strong>Sınırın üzerinde zam:</strong> Yasal oranın üzerindeki artış talebi kiracıyı bağlamaz; kiracı yasal orandaki artışla ödemeye devam edebilir.</li>
    <li><strong>Sözleşme ayı önemli:</strong> Uygulanacak oran, sözleşmenin yenilendiği aya göre belirlenir; kira başlangıç tarihinizi kontrol edin.</li>
    <li><strong>Beş yıl kuralı:</strong> Beş yılı dolduran sözleşmelerde ev sahibi, kira tespit davasıyla bedelin emsallere göre belirlenmesini isteyebilir.</li>
    <li><strong>Kira geliri vergisi:</strong> Ev sahipleri için 2026 konut kira istisnası 58.000 TL’dir; ayrıntılar <a href="{B}/blog/kira-geliri-vergisi-hesaplama.html">kira geliri vergisi rehberinde</a>.</li>
  </ul>

  <h2>Kaynaklar</h2>
  <p style="font-size:.88rem">6098 sayılı Türk Borçlar Kanunu m.344 · TÜİK Tüketici Fiyat Endeksi bültenleri (2025 – Kasım 2026) · TCMB Piyasa Katılımcıları Anketi (Aralık 2026) · Orta Vadeli Program 2027–2029 (7 Eylül 2026).</p>
'''
faq = [
    ('Aralık 2026 kira artış oranı ne kadar?', 'TÜİK’in 3 Aralık 2026’da açıkladığı Kasım verisine göre Aralık 2026 kira artış oranı %31,13’tür. 20.000 TL kira en fazla 26.226 TL olur.'),
    ('2027 TÜFE oranı tahmini ne kadar?', 'Orta Vadeli Program’a göre 2027 yıl sonu enflasyon hedefi %21’dir. TCMB’nin Aralık 2026 Piyasa Katılımcıları Anketi’nde ise 2026 sonu beklentisi %29,93, 2027 sonu beklentisi %24,11’dir. Kasım 2026’da yıllık TÜFE %30,08 oldu.'),
    ('Ocak 2027 kira artış oranı ne kadar olacak?', f'Aralık 2026 verisiyle 4 Ocak 2027’de belli olacak. Aralık’ta TCMB anketindeki %0,79 aylık enflasyon gerçekleşirse oran yaklaşık {p(O_OCAK27)} olur.'),
    ('2027 kira zam oranı tahmini nedir?', f'Tahminimize göre yasal azami artış Ocak 2027’de yaklaşık {p(O_OCAK27)}, Temmuz 2027’de OVP senaryosunda yaklaşık {p(O_TEM27)}, piyasa beklentisiyle yaklaşık {p(O_TEM27b)} olur. Oranlar enflasyon düştükçe yıl içinde azalır.'),
    ('İşyeri kiralarında artış sınırı var mı?', 'Evet. TBK 344. maddedeki 12 aylık TÜFE ortalaması sınırı hem konut hem çatılı işyeri kiraları için geçerlidir.'),
    ('Kira artışında TEFE kullanılıyor mu?', 'Hayır. TEFE yerine Yİ-ÜFE kullanılmaya başlandı ve kira artışında yalnızca TÜFE’nin 12 aylık ortalaması esas alınır.'),
]
rel = [('🏠', 'Kira Artış Hesaplama', 'Aralık 2026: %31,13', f'{B}/kira-artis-hesaplama.html'),
       ('📅', 'Aralık 2026 Kira Artış Oranı', '%31,13 · tablo', f'{B}/blog/aralik-2026-kira-artis-orani.html'),
       ('📈', 'Enflasyon Hesaplama', 'Paranın alım gücü', f'{B}/enflasyon-hesaplama.html'),
       ('🧾', 'Kira Geliri Vergisi', '58.000 TL istisna', f'{B}/blog/kira-geliri-vergisi-hesaplama.html')]
if __name__ == '__main__':
    print(O_OCAK27, O_TEM27, O_OCAK28)
    print(make('kira-artisi-2027',
         '2027 TÜFE Oranı ve Kira Artışı Tahmini: Ocak 2027 Kira Zammı | Hesaplarsın',
         f'2027 TÜFE oranı tahmini: TCMB anketi %24,11, OVP hedefi %21. Ocak 2027 kira artışı ≈ {p(O_OCAK27)}, Temmuz 2027 ≈ {p(O_TEM27b)}. Ay ay TEFE-TÜFE oranları (Aralık 2026 güncel).',
         'kira artış oranı 2027, 2027 kira zam oranı tahmini, 2027 tüfe tahmini, 2027 tefe tüfe oranı, ocak 2027 kira artışı',
         'Kira Artış Oranı 2027', 'Kira Artış Oranı 2027: TÜFE Beklentisi ve Kira Zammı Tahmini',
         hero('🏠', 'Ocak 2027 tahmini', 'ARALIK 2026 KİRA ORANI', '%31,13', 'OCAK 2027 TAHMİNİ', '≈ ' + p(O_OCAK27), '#065f46', '#10b981'),
         ['Kira', 'Gündem'], body, faq, rel, date='2026-10-24', date_tr='16 Aralık 2026', modified='2026-12-16'))
