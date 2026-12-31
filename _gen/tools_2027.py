"""2027 sezon araçları.
Asgari ücret 2027 açıklandı (ÇSGB, Bakan Işıkhan, 22.12.2026): brüt 42.966,00 TL, net 36.521,10 TL (%30,08 artış). 1 Ocak–31 Aralık 2027.
İşveren payları 2026 ile aynı varsayıldı (SGK %21,75; 2 puan teşvikle %19,75; işsizlik %2).
"""
TOOLS = []

BRUT26 = 33030.00
NET26 = 28075.50
BRUT27 = 42966.00
NET27 = round(BRUT27 * 0.85, 2)
assert NET27 == 36521.10 and round((NET27 / NET26 - 1) * 100, 2) == 30.08


def tr(x, d=2):
    s = f"{x:,.{d}f}"
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


def _k(b):
    sgk = round(b * 0.14, 2); iss = round(b * 0.01, 2)
    return sgk, iss, round(b - sgk - iss, 2)


_s27, _i27, _n27 = _k(BRUT27)
_s26, _i26, _n26 = _k(BRUT26)
assert _n27 == NET27 and _n26 == NET26
KARS = ('<div class="table-wrap"><table><thead><tr><th>Kalem</th><th>2026</th><th>2027</th><th>Artış</th></tr></thead><tbody>'
        + ''.join(f'<tr><td>{a}</td><td>{tr(x)} ₺</td><td><b>{tr(y)} ₺</b></td><td>+{tr(y - x)} ₺</td></tr>' for a, x, y in [
            ('Brüt asgari ücret', BRUT26, BRUT27), ('SGK işçi payı (%14)', _s26, _s27), ('İşsizlik sigortası işçi payı (%1)', _i26, _i27),
            ('Net asgari ücret', NET26, NET27), ('İşverene maliyet (2 puan teşvikli)', BRUT26 * 1.2175, BRUT27 * 1.2175),
            ('İşverene maliyet (teşviksiz)', BRUT26 * 1.2375, BRUT27 * 1.2375), ('Günlük brüt ücret', BRUT26 / 30, BRUT27 / 30),
            ('Saatlik brüt ücret (225 saat)', BRUT26 / 225, BRUT27 / 225), ('İşsizlik ödeneği üst sınırı (brütün %80’i)', BRUT26 * 0.8, BRUT27 * 0.8)])
        + '</tbody></table></div>'
        '<p style="font-size:.82rem;color:var(--muted)">İşveren maliyeti: brüt + SGK işveren payı (%21,75; 2 puanlık teşvikle %19,75) + %2 işsizlik sigortası işveren payı. Oranların 2027’de değişmediği varsayılmıştır.</p>')
EKSIK = ('<div class="table-wrap"><table><thead><tr><th>Çalışılan gün</th><th>Brüt</th><th>Net</th></tr></thead><tbody>'
         + ''.join(f'<tr><td>{g} gün</td><td>{tr(BRUT27 / 30 * g)} ₺</td><td>{tr(_k(BRUT27 / 30 * g)[2])} ₺</td></tr>' for g in (30, 25, 20, 15, 10))
         + '</tbody></table></div>')

FORM = ('<div class="form-grid">'
        '<div class="field"><label for="gun">Ay içinde çalışılan gün <small>tam ay = 30</small></label><input type="number" id="gun" value="30" inputmode="numeric"></div>'
        '<div class="field"><label for="tesvik">İşveren SGK payı</label><select id="tesvik"><option value="19.75" selected>%19,75 (2 puan prim teşvikiyle)</option><option value="21.75">%21,75 (teşviksiz)</option></select></div>'
        '</div>')

JS = r"""
var B27=42966, N26=28075.50;
function hesapla(){
  var g=v('gun'); if(isNaN(g)||g<1||g>30) return 'Çalışılan gün sayısını 1 ile 30 arasında girin.';
  var r2=function(x){return Math.round(x*100)/100;}, b=r2(B27/30*g), sgk=r2(b*0.14), iss=r2(b*0.01), n=r2(b-sgk-iss), isv=+el('tesvik').value/100, mal=b*(1+isv+0.02);
  return {main:['2027 net asgari ücret', tl(n)], sub:(g<30?g+' günlük ücret · ':'')+'brüt '+tl(b)+(g===30?' · 2026’ya göre +'+tl(n-N26):''),
    rows:[['2027 brüt asgari ücret',tl(b),'hl'],['SGK işçi payı (%14)','−'+tl(sgk),'neg'],['İşsizlik sigortası işçi payı (%1)','−'+tl(iss),'neg'],
          ['Gelir ve damga vergisi','0 ₺ (asgari ücret istisnası)'],['2027 net asgari ücret',tl(n),'hl'],
          ['İşverene toplam maliyet',tl(mal)],['Saatlik brüt ücret (225 saat)',tl(B27/225)],['Saatlik net ücret',tl(B27*0.85/225)],
          ['Fazla mesai saat ücreti (brüt, %50 zamlı)',tl(B27/225*1.5)],['Günlük brüt ücret',tl(B27/30)],
          ['İşsizlik ödeneği üst sınırı (brütün %80’i)',tl(B27*0.8)]],
    note:'Resmî tutar: 2027 asgari ücreti brüt 42.966 ₺, net 36.521,10 ₺ (Çalışma ve Sosyal Güvenlik Bakanlığı, 22 Aralık 2026). 1 Ocak–31 Aralık 2027 döneminde geçerlidir.'};
}
function onReady(){ run(false); }
"""

ART = (f'''<h2 id="belli-oldu">2027 asgari ücret ne kadar oldu?</h2>
<p>Çalışma ve Sosyal Güvenlik Bakanı Vedat Işıkhan, 22 Aralık 2026’da 2027 asgari ücretini açıkladı: aylık brüt <strong>42.966 ₺</strong>, net <strong>36.521,10 ₺</strong>. Net asgari ücret 28.075,50 ₺’den 36.521,10 ₺’ye çıktı; artış aylık <strong>8.445,60 ₺</strong>, oran olarak <strong>%30,08</strong>. Yeni tutarlar 1 Ocak–31 Aralık 2027 döneminde geçerli.</p>
<h2 id="kesintiler">2026 ve 2027 asgari ücret karşılaştırması</h2>
{KARS}
<h2 id="nasil">Net asgari ücret nasıl hesaplanır?</h2>
<p>Brüt asgari ücretten %14 SGK işçi payı ve %1 işsizlik sigortası primi kesilir. Asgari ücrete isabet eden gelir vergisi ve damga vergisi istisna olduğundan başka kesinti yapılmaz. Bu yüzden net asgari ücret brütün tam %85’idir: 42.966 ₺ × 0,85 = <strong>36.521,10 ₺</strong>.</p>
<h2 id="eksik-gun">Eksik günlü asgari ücret 2027</h2>
<p>Ay içinde rapor, ücretsiz izin veya işe giriş-çıkış nedeniyle eksik gün varsa ücret gün sayısıyla orantılanır (günlük brüt {tr(BRUT27 / 30)} ₺):</p>
{EKSIK}
<h2 id="etki">Asgari ücretteki artış başka neleri değiştirir?</h2>
<ul><li><strong>İşsizlik maaşı tavanı:</strong> Brüt asgari ücretin %80’i olduğu için 2027’de {tr(BRUT27 * 0.8)} ₺’ye çıkar.</li>
<li><strong>Fazla mesai ve saatlik ücret:</strong> Brüt ücretin 225’e bölünmesiyle bulunur; saatlik brüt ücret {tr(BRUT27 / 225)} ₺, fazla mesai saat ücreti {tr(BRUT27 / 225 * 1.5)} ₺ olur.</li>
<li><strong>Gelir vergisi istisnası:</strong> Asgari ücretin üzerindeki maaşlarda da asgari ücrete isabet eden vergi kadar indirim uygulandığından tüm çalışanların net maaşı etkilenir.</li>
<li><strong>SGK prim tabanı ve tavanı:</strong> Prim tabanı brüt asgari ücrete eşittir, tavan da ona bağlıdır; Bağ-Kur ve isteğe bağlı sigorta primleri de buna göre artar.</li></ul>
<p>Ayrıntılar için <a href="https://hesaplarsin.com/blog/asgari-ucret-2027.html">2027 asgari ücret yazımıza</a>, kendi maaşınızın net karşılığı için <a href="https://hesaplarsin.com/net-maas-hesaplama.html">net maaş hesaplama</a> aracına bakabilirsiniz.</p>''')

TOOLS.append(dict(
slug='asgari-ucret-2027-hesaplama', name='Asgari Ücret 2027 Hesaplama', cat='maas', ico='📈',
title='Asgari Ücret 2027 Belli Oldu: Net 36.521,10 TL – Brüt, Kesinti, Maliyet | Hesaplarsın',
desc='2027 asgari ücreti brüt 42.966 TL, net 36.521,10 TL oldu (%30,08 zam). Kesintiler, işverene maliyet, saatlik ve günlük ücret; eksik gün hesaplayıcı.',
h1='📈 Asgari Ücret 2027 Hesaplama (Net 36.521,10 ₺)',
lead='2027 asgari ücreti açıklandı: brüt 42.966 ₺, net 36.521,10 ₺. Net ücret 2026’ya göre aylık 8.445,60 ₺ (%30,08) arttı. Çalışılan gün sayısını girerek eksik günlü ücreti, işverene maliyeti, saatlik ve fazla mesai ücretini hemen görün.',
card_title='2027 Asgari Ücret Hesaplayıcı', button='Hesapla',
form=FORM, js=JS, article=ART,
faq=[('2027 asgari ücret ne kadar oldu?', '2027 asgari ücreti brüt 42.966 TL, net 36.521,10 TL oldu (Çalışma ve Sosyal Güvenlik Bakanlığı, 22 Aralık 2026).'),
     ('Asgari ücrete yüzde kaç zam yapıldı?', 'Net asgari ücret 28.075,50 TL’den 36.521,10 TL’ye çıktı; artış 8.445,60 TL, yani %30,08.'),
     ('2027 brüt asgari ücret ne kadar?', '42.966 TL. Bundan %14 SGK ve %1 işsizlik sigortası primi kesilir (toplam 6.444,90 TL); gelir ve damga vergisi kesilmez.'),
     ('Zamlı asgari ücret ne zaman yatacak?', 'Yeni tutar 1 Ocak 2027’den itibaren geçerlidir. Ocak ayında çalışılan sürenin ücreti, işyerinin maaş ödeme gününde zamlı olarak ödenir.'),
     ('2027’de asgari ücrete ara zam yapılacak mı?', 'Açıklanan tutar 1 Ocak–31 Aralık 2027 için belirlendi. 2024, 2025 ve 2026’da ara zam yapılmadı.'),
     ('Asgari ücretin işverene maliyeti ne kadar?', f'İşveren brüt ücretin üzerine SGK işveren payı ve %2 işsizlik sigortası payı öder. 2027’de 2 puanlık teşvikle maliyet yaklaşık {tr(BRUT27 * 1.2175)} TL, teşviksiz yaklaşık {tr(BRUT27 * 1.2375)} TL’dir.')],
related=['asgari-ucret-hesaplama', 'net-maas-hesaplama', 'issizlik-maasi-hesaplama', 'fazla-mesai-hesaplama', 'maas-siralamasi'],
sources=[('Çalışma ve Sosyal Güvenlik Bakanlığı – Asgari Ücret', 'https://www.csgb.gov.tr/'), ('TÜİK – Tüketici Fiyat Endeksi', 'https://data.tuik.gov.tr/')],
badges=['✓ Ücretsiz', 'Resmî 2027 Tutarı', 'Anında Sonuç'],
))


# ───────────────────────── KÂR PAYI (katılım hesabı + temettü) ─────────────────────────
def _kp(tutar, oran, gun):
    brut = tutar * oran / 100 * gun / 365
    st = 0.175 if gun <= 182 else 0.15 if gun <= 365 else 0.10
    return brut, st, brut * (1 - st)

_KP_ROWS = ''.join(f'<tr><td>{g} gün</td><td>{tr(_kp(100000, 40, g)[0])} ₺</td><td>%{tr(_kp(100000, 40, g)[1]*100,1)}</td><td>{tr(_kp(100000, 40, g)[2])} ₺</td></tr>' for g in (32, 92, 181, 365))
KP_TABLO = ('<div class="table-wrap"><table><thead><tr><th>Vade</th><th>Brüt kâr payı</th><th>Stopaj</th><th>Net kâr payı</th></tr></thead><tbody>'
            + _KP_ROWS + '</tbody></table></div><p style="font-size:.82rem;color:var(--muted)">100.000 ₺, yıllık %40 tahmini kâr payı oranıyla. Oran örnek amaçlıdır; bankanızın güncel oranını hesaplayıcıya girin.</p>')

KP_FORM = '''<div class="field full" style="margin-bottom:14px"><label>Hesaplama türü</label><div class="seg"><label><input type="radio" name="tur" value="katilim" checked onchange="kpMod()">Katılım hesabı kâr payı</label><label><input type="radio" name="tur" value="temettu" onchange="kpMod()">Hisse temettüsü (kâr payı)</label></div></div>
<div class="form-grid" id="f-katilim">
<div class="field"><label for="tutar">Yatırılan tutar (₺)</label><input type="number" id="tutar" placeholder="örn: 100.000" inputmode="decimal"></div>
<div class="field"><label for="oran">Yıllık kâr payı oranı (%) <small>bankanın ilan ettiği tahmini oran</small></label><input type="number" id="oran" placeholder="örn: 40" inputmode="decimal"></div>
<div class="field"><label for="gun">Vade (gün)</label><input type="number" id="gun" value="32" inputmode="numeric"></div>
</div>
<div class="form-grid" id="f-temettu" style="display:none">
<div class="field"><label for="adet">Hisse adedi</label><input type="number" id="adet" placeholder="örn: 1.000" inputmode="numeric"></div>
<div class="field"><label for="hbt">Hisse başı brüt temettü (₺)</label><input type="number" id="hbt" placeholder="örn: 2,50" inputmode="decimal"></div>
</div>'''

KP_JS = r'''
function kpMod(){var t=radio('tur');el('f-katilim').style.display=t==='katilim'?'':'none';el('f-temettu').style.display=t==='temettu'?'':'none';}
function hesapla(){
  if(radio('tur')==='temettu'){
    var a=v('adet'),h=v('hbt'); if(!(a>0)||!(h>0)) return 'Hisse adedini ve hisse başı brüt temettüyü girin.';
    var br=a*h, st=br*0.15;
    return {main:['Net temettü',tl(br-st)],sub:num(a,0)+' hisse × '+tl(h)+' brüt',rows:[['Brüt temettü',tl(br)],['Stopaj (%15)','−'+tl(st),'neg'],['Net temettü (hesaba geçen)',tl(br-st),'hl'],['Hisse başı net',tl(h*0.85)]],
      note:'Gerçek kişilere dağıtılan kâr payından şirket %15 stopaj keser (22 Aralık 2024’ten itibaren). Brüt temettünün yarısı gelir vergisinden istisnadır; kalan yarısı yıllık beyan sınırını aşarsa Mart ayında beyan edilir ve kesilen stopaj hesaplanan vergiden düşülür.'};
  }
  var T=v('tutar'),o=v('oran'),g=v('gun'); if(!(T>0)) return 'Yatırılan tutarı girin.'; if(!(o>0)||o>200) return 'Yıllık kâr payı oranını girin.'; if(!(g>0)) return 'Vadeyi gün olarak girin.';
  var br=T*o/100*g/365, s=g<=182?0.175:(g<=365?0.15:0.10), st=br*s, net=br-st, ef=net/T*365/g*100;
  return {main:['Net kâr payı (tahmini)',tl(net)],sub:num(g,0)+' gün · %'+num(o,2)+' yıllık oran · vade sonu '+tl(T+net),
    rows:[['Brüt kâr payı',tl(br)],['Stopaj (%'+num(s*100,1)+')','−'+tl(st),'neg'],['Net kâr payı',tl(net),'hl'],['Vade sonu toplam',tl(T+net)],['Günlük net getiri',tl(net/g)],['Yıllık net getiri oranı',('%'+num(ef,2))]],
    note:'Katılım hesabında kâr payı vade başında kesin değildir: banka tahmini bir oran ilan eder, gerçek tutar havuzun vade sonundaki kârına göre belirlenir. Stopaj, 9 Temmuz 2025’ten itibaren açılan/yenilenen TL hesaplar için 6 aya kadar %17,5, 1 yıla kadar %15, 1 yıldan uzun vadede %10’dur.'};
}
'''

TOOLS.append(dict(
slug='kar-payi-hesaplama', name='Kâr Payı Hesaplama', cat='finans', ico='🌙',
title='Kâr Payı Hesaplama 2026 – Katılım Hesabı ve Temettü | Hesaplarsın',
desc='Katılım bankası kâr payını vade ve stopajla, hisse temettüsünü %15 stopajla hesaplayın. 100.000 ₺ 32 günde ne kadar kâr payı getirir? Net tutarı görün.',
h1='🌙 Kâr Payı Hesaplama',
lead='Katılım (faizsiz) hesabınızın vade sonunda getireceği kâr payını ya da hisse senetlerinizden alacağınız temettüyü hesaplayın. Stopaj kesintisi vadeye göre otomatik uygulanır, net tutarı ve vade sonu bakiyenizi görürsünüz.',
card_title='Kâr Payı Hesaplayıcı', button='Hesapla',
form=KP_FORM, js=KP_JS,
article=f'''<h2 id="nasil">Kâr payı nasıl hesaplanır?</h2>
<div class="kisa-cevap" style="border:2px solid #bfdbfe;background:#eff6ff;border-radius:14px;padding:16px 18px;margin:14px 0 22px;line-height:1.65;font-size:.95rem"><p style="margin:0 0 10px"><strong>Kısa cevap:</strong> Brüt kâr payı, yatırılan tutarın yıllık kâr payı oranıyla ve <strong>vade gününün 365’e oranıyla</strong> çarpılmasıyla bulunur. Net kâr payı için brüt tutardan vadeye göre %17,5, %15 veya %10 stopaj düşülür.</p>
<p style="margin:0 0 8px;font-family:ui-monospace,Menlo,Consolas,monospace;background:#fff;border:1px solid #dbeafe;border-radius:8px;padding:8px 10px;font-size:.88rem">Brüt kâr payı = Tutar × Oran ÷ 100 × Gün ÷ 365 · Net = Brüt × (1 − Stopaj)</p>
<p style="margin:0"><strong>Örnek:</strong> 100.000 ₺, %40, 32 gün: 100.000 × 0,40 × 32 ÷ 365 = <strong>{tr(_kp(100000,40,32)[0])} ₺</strong> brüt; %17,5 stopaj sonrası <strong>{tr(_kp(100000,40,32)[2])} ₺</strong> net</p></div>
<h2 id="tablo">100.000 ₺ ne kadar kâr payı getirir?</h2>
{KP_TABLO}
<h2 id="katilim">Katılım hesabı nasıl çalışır?</h2>
<p>Katılım bankaları faiz yerine <strong>kâr ve zarar ortaklığı</strong> esasıyla çalışır. Yatırdığınız para, bankanın ticari faaliyetlerde kullandığı bir havuza girer; vade sonunda havuzun kârı, hesap açılırken belirlenen <strong>kâr paylaşım oranına</strong> göre (örneğin %80 müşteri, %20 banka) dağıtılır. Banka hesap açılırken tahmini bir kâr payı oranı ilan eder, ancak kesin tutar vade sonunda belli olur. Bu yüzden hesaplayıcıdaki sonuç tahmindir.</p>
<p>Katılım hesapları da mevduat gibi Tasarruf Mevduatı Sigorta Fonu (TMSF) güvencesindedir ve aynı stopaj oranlarına tabidir.</p>
<h2 id="stopaj">Kâr payında stopaj oranları (2026)</h2>
<div class="table-wrap"><table><thead><tr><th>Vade</th><th>Stopaj</th></tr></thead><tbody><tr><td>6 aya kadar</td><td>%17,5</td></tr><tr><td>6 ay – 1 yıl</td><td>%15</td></tr><tr><td>1 yıldan uzun</td><td>%10</td></tr></tbody></table></div>
<p>Oranlar 9 Temmuz 2025’ten itibaren açılan veya yenilenen TL hesaplar için geçerlidir; hesabınıza açılış ya da yenileme tarihindeki oran uygulanır.</p>
<h2 id="temettu">Hisse senedi kâr payı (temettü) nasıl hesaplanır?</h2>
<p>Şirketlerin ortaklarına dağıttığı kâr payına <strong>temettü</strong> denir. Brüt temettü, hisse başı brüt tutarın hisse adedinizle çarpılmasıyla bulunur. 22 Aralık 2024’ten itibaren gerçek kişilere ödenen temettüden şirket <strong>%15 stopaj</strong> keser; örneğin 1.000 hisse × 2,50 ₺ = 2.500 ₺ brüt, 375 ₺ stopaj, <strong>2.125 ₺ net</strong>. Brüt temettünün yarısı gelir vergisinden istisnadır; kalan kısım yıllık beyan sınırını aşarsa beyan edilir.</p>
<p>Klasik vadeli mevduatla karşılaştırmak için <a href="https://hesaplarsin.com/mevduat-faizi-hesaplama.html">mevduat faizi hesaplama</a>, birikiminizin enflasyon karşısındaki durumu için <a href="https://hesaplarsin.com/enflasyon-hesaplama.html">enflasyon hesaplama</a> aracını kullanabilirsiniz.</p>''',
faq=[('100.000 TL 32 günde ne kadar kâr payı getirir?', f'Yıllık %40 kâr payı oranıyla brüt {tr(_kp(100000,40,32)[0])} ₺, %17,5 stopaj sonrası yaklaşık {tr(_kp(100000,40,32)[2])} ₺ net getirir. Kendi bankanızın ilan ettiği oranı hesaplayıcıya girerek güncel tutarı görebilirsiniz.'),
     ('Kâr payı ile faiz arasındaki fark nedir?', 'Faiz, hesap açılırken kesinleşen sabit bir getiridir. Kâr payında ise banka tahmini bir oran ilan eder; gerçek getiri, paranın kullanıldığı havuzun vade sonundaki kârına göre belirlenir ve tahminden biraz farklı olabilir.'),
     ('Kâr payından vergi kesilir mi?', 'Evet. Katılım hesabı kâr payından vadeye göre %17,5 (6 aya kadar), %15 (1 yıla kadar) veya %10 (1 yıldan uzun) stopaj kesilir. Hisse temettüsünden ise %15 stopaj kesilir.'),
     ('Katılım hesabı devlet güvencesinde mi?', 'Evet. Katılım bankalarındaki hesaplar, mevduat gibi TMSF sigortası kapsamındadır.')],
related=['mevduat-faizi-hesaplama', 'bilesik-faiz', 'enflasyon-hesaplama', 'para-deger-kaybi-hesaplama', 'kripto-kar-zarar-hesaplama'],
sources=[('Gelir İdaresi Başkanlığı – Stopaj oranları', 'https://www.gib.gov.tr/'), ('Türkiye Katılım Bankaları Birliği', 'https://www.tkbb.org.tr/'), ('TMSF – Sigortalı mevduat ve katılım fonu', 'https://www.tmsf.org.tr/')],
badges=['✓ Ücretsiz', '2026 Stopaj Oranları', 'Temettü Dahil'],
))


# ───────────────────────── EMEKLİ MAAŞI 2026 / OCAK 2027 ─────────────────────────
# Kaynaklar (24 Ekim 2026 kontrol): Ocak 2026 SSK/Bağ-Kur zammı %12,19; Temmuz 2026 SSK/Bağ-Kur zammı %17,76 (Ocak–Haziran 6 aylık TÜFE);
# memur emeklisi Temmuz 2026 %13,52; en düşük emekli aylığı 20.000 → 23.552 ₺ (7590 sayılı Kanun, Temmuz 2026);
# 65 yaş aylığı 7.257 ₺, engelli aylığı 5.793 / 8.690 ₺ (Temmuz 2026); bayram ikramiyesi 4.000 ₺.
# Temmuz–Kasım 2026 TÜFE: %9,49 (Temmuz–Ekim %8,29 × Kasım %1,11; TÜİK 3 Aralık 2026). Aralık beklentisi %0,79 (TCMB PKA, Aralık 2026).
# GÜNCELLEME 4 Ocak 2027: Aralık TÜFE açıklanınca kesin 6 aylık oran.
H5_26 = 9.49
assert abs(1.0829 * 1.0111 - 1 - 0.0949) < 0.00005
ARA = (0.5, 0.79, 1.2)
EN_DUSUK = 23552


def _alti(a):
    return ((1 + H5_26 / 100) * (1 + a / 100) - 1) * 100


def _memur(h):
    fark = max(0.0, (1 + h / 100) / 1.07 - 1)
    return (1.05 * (1 + fark) - 1) * 100


EM_TABLO = ('<div class="table-wrap"><table><thead><tr><th>Şu anki aylık</th>'
            + ''.join(f'<th>Aralık %{tr(a, 2 if a == 0.79 else 1)}{" (TCMB anketi)" if a == 0.79 else ""} → zam %{tr(_alti(a))}</th>' for a in ARA)
            + '</tr></thead><tbody>'
            + ''.join('<tr><td>' + tr(m, 0) + ' ₺</td>' + ''.join(f'<td>{tr(max(m * (1 + _alti(a) / 100), 0), 0)} ₺</td>' for a in ARA) + '</tr>'
                      for m in (23552, 25000, 30000, 35000, 40000, 50000))
            + '</tbody></table></div>')

EM_FORM = '''<div class="form-grid">
<div class="field"><label for="tur">Emeklilik türü</label><select id="tur"><option value="ssk">SSK emeklisi (4A)</option><option value="bagkur">Bağ-Kur emeklisi (4B)</option><option value="memur">Memur emeklisi (4C, Emekli Sandığı)</option></select></div>
<div class="field"><label for="maas">Şu an aldığınız aylık (₺)</label><input type="number" id="maas" placeholder="örn: 30.000" inputmode="decimal"></div>
<div class="field"><label for="aylik">Aralık 2026 aylık enflasyon tahmini (%) <small>TCMB anketi: %0,79</small></label><input type="number" id="aylik" value="0.79" inputmode="decimal"></div>
<div class="field full"><label class="chk"><input type="checkbox" id="taban"> En düşük emekli aylığını (23.552 ₺) alıyorum</label></div>
</div>'''

EM_JS = r'''
var H5=1.0949, EN_DUSUK=23552;
function hesapla(){
  var tur=el('tur').value, taban=checked('taban'), m=taban?EN_DUSUK:v('maas');
  if(!(m>0)) return 'Şu an aldığınız aylığı girin.';
  var a=v('aylik'); if(isNaN(a)) a=1; if(a<-2||a>10) return 'Aylık enflasyon tahmini −2 ile 10 arasında olmalı.';
  var h=H5*(1+a/100)-1, z;
  if(tur==='memur'){ var fark=Math.max(0,(1+h)/1.07-1); z=1.05*(1+fark)-1; } else { z=h; }
  var y=m*(1+z), rows=[['Temmuz–Aralık 2026 enflasyonu (tahmini)',pct(h*100)],['Ocak 2027 zam oranı (tahmini)',pct(z*100),'hl'],
    ['Zam yöntemi',tur==='memur'?'%5 toplu sözleşme + enflasyon farkı':'6 aylık TÜFE artışı kadar'],['Aylık artış',tl(y-m)],['Ocak–Haziran 2027 toplam ek gelir',tl((y-m)*6)],
    ['Bayram ikramiyesi (2026)','4.000 ₺ (her bayram)']];
  var note='Temmuz–Kasım 2026 enflasyonu %9,49 olarak gerçekleşti; Aralık sizin tahmininizle hesaplandı. Kesin oran Aralık enflasyonunun açıklanacağı 4 Ocak 2027’de belli olur.';
  if(tur!=='memur' && (taban || m<=EN_DUSUK)){
    note='En düşük aylık alanlarda zam, kanunla belirlenen tabana değil kök aylığa uygulanır. Ocak 2027’de taban için yeni bir yasal düzenleme yapılmazsa aylığınız 23.552 ₺ kalabilir; taban zam oranında artırılırsa '+tl(EN_DUSUK*(1+z))+' olur. '+note;
    rows=[rows[0],rows[1],['Taban sabit kalırsa',tl(EN_DUSUK)],['Taban zam oranında artırılırsa',tl(EN_DUSUK*(1+z))],rows[5]];
    return {main:['Ocak 2027 tahmini aylık', tl(EN_DUSUK)+' – '+tl(EN_DUSUK*(1+z))], sub:'Yasal düzenlemeye bağlı', rows:rows, note:note};
  }
  return {main:['Ocak 2027 tahmini aylık', tl(y)], sub:'%'+num(z*100,2)+' zam ile', rows:rows, note:note};
}
function onReady(){ el('taban').addEventListener('change',function(){ el('maas').disabled=this.checked; if(this.checked) el('maas').value=''; }); }
'''

TOOLS.append(dict(
slug='emekli-maasi-hesaplama', name='Emekli Maaşı Hesaplama 2026', cat='maas', ico='👴',
title='Emekli Maaşı Hesaplama 2026 – Ocak 2027 Zammı, En Düşük Aylık | Hesaplarsın',
desc='En düşük emekli maaşı 23.552 ₺. SSK, Bağ-Kur ve memur emeklisi için Ocak 2027 zamlı maaşınızı hesaplayın; 65 yaş aylığı ve bayram ikramiyesi tutarları.',
h1='👴 Emekli Maaşı Hesaplama 2026',
lead='Şu an aldığınız emekli aylığını ve emeklilik türünüzü girin; Ocak 2027 zammıyla yeni aylığınızı tahmin edin. 2026’da kesinleşen zam oranları, en düşük emekli maaşı, 65 yaş aylığı ve bayram ikramiyesi tutarları aşağıda.',
card_title='Emekli Maaşı ve Ocak 2027 Zam Hesaplayıcı', button='Hesapla',
form=EM_FORM, js=EM_JS,
article=f'''<h2 id="2026-rakamlar">2026’da emekli maaşları: kesinleşen rakamlar</h2>
<div class="table-wrap"><table><thead><tr><th>Kalem</th><th>Tutar / oran</th></tr></thead><tbody>
<tr><td>Ocak 2026 SSK ve Bağ-Kur emekli zammı</td><td>%12,19</td></tr>
<tr><td>Temmuz 2026 SSK ve Bağ-Kur emekli zammı</td><td>%17,76</td></tr>
<tr><td>Temmuz 2026 memur emeklisi zammı</td><td>%13,52</td></tr>
<tr><td>En düşük emekli aylığı (Ocak–Haziran 2026)</td><td>20.000 ₺</td></tr>
<tr><td><b>En düşük emekli aylığı (Temmuz 2026’dan itibaren)</b></td><td><b>23.552 ₺</b></td></tr>
<tr><td>Emekli bayram ikramiyesi (2026, her bayram)</td><td>4.000 ₺</td></tr>
<tr><td>65 yaş (yaşlılık) aylığı – Temmuz 2026</td><td>7.257 ₺</td></tr>
<tr><td>Engelli aylığı – %40–69 / %70 ve üzeri (Temmuz 2026)</td><td>5.793 ₺ / 8.690 ₺</td></tr>
</tbody></table></div>
<p>En düşük emekli aylığı Temmuz 2026’da 7590 sayılı Kanun’la 20.000 ₺’den 23.552 ₺’ye yükseltildi. Kanun Temmuz ödemelerinden sonra yürürlüğe girdiği için aradaki <b>3.552 ₺ fark</b> en düşük aylık alan emeklilere sonradan, ayrı bir ödemeyle verildi. 65 yaş ve engelli aylıkları memur maaş katsayısına bağlı olduğundan memur zammıyla aynı dönemlerde artar.</p>

<h2 id="ocak-2027">Ocak 2027 emekli zammı ne kadar olacak?</h2>
<p>SSK (4A) ve Bağ-Kur (4B) emeklileri Ocak’ta, Temmuz–Aralık dönemindeki <b>altı aylık TÜFE artışı</b> kadar zam alır. Temmuz–Kasım 2026 enflasyonu <b>%9,49</b> olarak gerçekleşti; geriye yalnızca 4 Ocak 2027’de açıklanacak Aralık enflasyonu kaldı. Memur emeklileri (4C) ise 2027’nin ilk yarısı için toplu sözleşmedeki %5 zamla birlikte, altı aylık enflasyonun %7’yi aşan kısmı kadar enflasyon farkı alır.</p>
<div class="formula">SSK / Bağ-Kur zammı = 1,0949 × (1 + Aralık enflasyonu) − 1</div>
<p>Merkez Bankası Aralık 2026 Piyasa Katılımcıları Anketi’nde Aralık ayı enflasyon beklentisi %0,79; bu beklenti gerçekleşirse zam %{tr(_alti(0.79))} olur. Farklı Aralık enflasyonu varsayımlarıyla SSK ve Bağ-Kur emeklilerinin Ocak 2027 tahmini aylıkları:</p>
{EM_TABLO}
<p style="font-size:.85rem;color:var(--muted)">23.552 ₺ satırı, kök aylığı tabana eşit olan emekliler içindir. Kök aylığı daha düşük olup taban tamamlamasıyla 23.552 ₺ alanlarda Ocak 2027 tutarı yasal düzenlemeye bağlıdır.</p>
<p>Aynı senaryolarda memur emeklisi zammı sırasıyla yaklaşık %{tr(_memur(_alti(0.5)))}, %{tr(_memur(_alti(0.79)))} ve %{tr(_memur(_alti(1.2)))} olur. Memur ve memur emeklisi için ayrıntılı hesap: <a href="https://hesaplarsin.com/memur-emekli-zammi-hesaplama.html">memur ve emekli zammı hesaplama</a>.</p>

<h2 id="en-dusuk">En düşük emekli maaşı nasıl belirlenir?</h2>
<p>En düşük emekli aylığı bir zam oranı değil, <b>kanunla belirlenen bir tabandır</b>. Kök aylığı bu tutarın altında kalan emeklilere aradaki fark Hazine tarafından tamamlanır. Bu nedenle Ocak zammı kök aylığa uygulanır; zamlı kök aylık hâlâ tabanın altında kalıyorsa emekli, yeni bir yasal düzenleme yapılana kadar taban tutarı almaya devam eder. Son yıllarda taban her zam döneminde ayrı bir kanunla yükseltildi.</p>

<h2 id="ogrenme">Emekli maaşımı nereden öğrenirim?</h2>
<ul>
<li><b>e-Devlet:</b> “SGK Emekli Aylık Bilgisi” hizmetinde aylık tutarınızı ve kesintileri görebilirsiniz.</li>
<li><b>Banka:</b> Aylığın yattığı hesabın dökümünde net ödeme görünür; ancak promosyon ve diğer yatırımlar karışabilir.</li>
<li><b>Kök aylık:</b> En düşük aylık alıyorsanız e-Devlet’teki ayrıntılarda “aylık tutarı” ile ödenen tutar arasındaki fark, Hazine’nin tamamladığı kısımdır.</li>
</ul>
<p>Henüz emekli olmadıysanız ne zaman emekli olacağınızı <a href="https://hesaplarsin.com/emeklilik-yasi-hesaplama.html">emeklilik yaşı hesaplama</a> aracıyla bulabilirsiniz.</p>''',
faq=[('En düşük emekli maaşı 2026’da ne kadar?', 'Temmuz 2026’dan itibaren en düşük emekli aylığı 23.552 ₺’dir. Ocak–Haziran 2026 döneminde 20.000 ₺ idi.'),
     ('2026 Temmuz emekli zammı yüzde kaç oldu?', 'SSK ve Bağ-Kur emeklileri Ocak–Haziran 2026 enflasyonu kadar %17,76, memur emeklileri %13,52 zam aldı. Ocak 2026’da SSK ve Bağ-Kur zammı %12,19 idi.'),
     ('Ocak 2027 emekli zammı ne kadar olacak?', 'Temmuz–Kasım enflasyonu %9,49 gerçekleşti. Aralık’ta TCMB anketindeki %0,79 beklenti gerçekleşirse SSK ve Bağ-Kur emeklilerinin zammı %' + tr(_alti(0.79)) + ', memur emeklilerinin zammı %' + tr(_memur(_alti(0.79))) + ' olur. Kesin oran 4 Ocak 2027’de belli olacak.'),
     ('65 yaş aylığı ne kadar?', 'Temmuz 2026’dan itibaren 65 yaş (yaşlılık) aylığı 7.257 ₺’dir. Bu aylık memur maaş katsayısına bağlı olduğundan Ocak 2027’de memur zammı oranında artar.'),
     ('Emekli bayram ikramiyesi ne kadar?', '2026’da emeklilere Ramazan ve Kurban bayramlarında ayrı ayrı 4.000 ₺ bayram ikramiyesi ödendi.')],
related=['memur-emekli-zammi-hesaplama', 'emeklilik-yasi-hesaplama', 'enflasyon-hesaplama', 'asgari-ucret-2027-hesaplama', 'maas-zam-hesaplama'],
sources=[('SGK – Emekli aylıkları', 'https://www.sgk.gov.tr/'), ('TÜİK – Tüketici Fiyat Endeksi', 'https://data.tuik.gov.tr/'),
         ('Resmî Gazete – 7590 sayılı Kanun (en düşük aylık)', 'https://www.resmigazete.gov.tr/'), ('Aile ve Sosyal Hizmetler Bakanlığı – 2022 sayılı Kanun aylıkları', 'https://www.aile.gov.tr/')],
badges=['✓ Ücretsiz', 'Ocak 2027 Tahmini', 'SSK · Bağ-Kur · Memur'],
))
