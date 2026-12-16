"""Bölge sayfalarını ve sitemap.xml'i üretir: python3 araclar/bolge.py
Fiş, harita, alt bilgi index.html'den okunur; index değişince yeniden çalıştır."""
import json, pathlib, re

KOK = pathlib.Path(__file__).resolve().parent.parent
ADRES = 'https://dagdelenbatu14-pixel.github.io/seyit-hurdacilik/'  # alan adı alınınca değiştir
X = (KOK / 'index.html').read_text()

# km ve dakika: OpenStreetMap yol verisi, işletmenin haritadaki konumundan, trafiksiz
B = [
 dict(ad='Turgutreis', e='Turgutreis’e', den='Turgutreis’ten', km=14, dk=12, yol='48-55 ve D330', i=6, xy=(128, 602),
  cevre='Akçaalan, Karabağ, Bahçelievler, İslamhaneleri, Akyarlar', foto='aluminyum', alt='Konteynerde alüminyum hurda',
  giris='Marinadan siteye, Turgutreis’teki hurdanızı adresinizden alıyoruz.',
  baslik='Marina, site, dükkân',
  isler=[('Tekne ve marina', 'Çıkma tekne motoru, krom korkuluk ve direk, alüminyum parça, zincir. Marinaya girişte izin gerekiyorsa randevuyu ona göre verin.'),
         ('Yazlık site yenilemesi', 'Sökülen alüminyum doğrama, eski kombi ve klima, demir korkuluk. Ortak alan hurdasını yönetim tek seferde toplatabilir.'),
         ('Dükkân ve lokanta', 'Krom tezgah, davlumbaz, dolap, raf. Kapanış ya da tadilatta hepsine birlikte bakarız.')],
  sss=[('Akyarlar ve Karabağ’a da geliyor musunuz?', 'Evet. İkisi de Turgutreis tarafında; ararken hangi mahallede olduğunuzu söylemeniz yeter.'),
       ('Tekne motorunu sökmem gerekir mi?', 'Arayın, motorun yerini ve boyutunu konuşalım. Fotoğraf gönderirseniz söküm gerekip gerekmediğini baştan söyleriz.')]),
 dict(ad='Yalıkavak', e='Yalıkavak’a', den='Yalıkavak’tan', km=9, dk=10, yol='48-55', i=0, xy=(207, 324),
  cevre='Geriş, Dirmil, Koyunbaba, Dağbelen', foto='krom', alt='Preslenmiş paslanmaz hurda',
  giris='Villa, şantiye ya da marina; Yalıkavak’taki hurdanızı adresinizden alıyoruz.',
  baslik='Villa, şantiye, marina',
  isler=[('Villa tadilatı', 'Bakır su ve klima borusu, pirinç armatür, alüminyum doğrama. Bakırı diğerlerinden ayırırsanız ayrı tartılır.'),
         ('Şantiye', 'Artan inşaat demiri, kalıp sacı, iskele, kablo ucu. Kamyon yanaşacak yeri ararken söyleyin.'),
         ('Havuz ve makine dairesi', 'Havuz pompası, paslanmaz merdiven, hidrofor, eski jeneratör.')],
  sss=[('Geriş ve Dirmil yolunuzun üstünde mi?', 'İkisi de Yalıkavak çevresinde, aynı seferde uğrayabiliriz.'),
       ('Şantiyeden düzenli alım yapar mısınız?', 'Arayın, iş süresince ne sıklıkta hurda çıkacağını konuşalım.')]),
 dict(ad='Torba', e='Torba’ya', den='Torba’dan', km=17, dk=15, yol='48-55 ve D330', i=4, xy=(576, 411),
  cevre='Kızılağaç, Bodrum merkez', foto='motor', alt='Hurda motor ve makine parçaları',
  giris='Otelden, siteden, evden; Torba’daki hurdanızı adresinizden alıyoruz.',
  baslik='Otel, site, ev',
  isler=[('Otel ve tatil köyü', 'Çamaşırhane ve mutfak ekipmanı, klima santrali, kazan. Sezon kapanınca çıkan hurdayı bir arada toplatmak en kolayı.'),
         ('Büyük parça', 'Yakıt ya da su tankı, çelik merdiven, sundurma. Kapıdan çıkmayanı yerinde oksijenle keseriz.'),
         ('Ev ve bahçe', 'Demir kapı, çit, su borusu, şofben, bozuk çim makinesi.')],
  sss=[('Torba’ya az hurda için gelir misiniz?', 'Torba bize en uzak bölgelerden. Arayın; aynı gün merkez tarafında işimiz varsa birleştirebiliriz.'),
       ('Otelde sezon içinde alım olur mu?', 'Telefonumuz gece gündüz açık. Misafiri rahatsız etmeyecek saati birlikte belirleriz.')]),
 dict(ad='Gümüşlük', e='Gümüşlük’e', den='Gümüşlük’ten', km=17.5, dk=19, yol='48-55, D330 ve Gümüşlük Caddesi', i=5, xy=(81, 469),
  cevre='Koyunbaba, Peksimet, Dereköy', foto='bakir', alt='Hurda bakır tel',
  giris='Köy içi, sahil ya da site; Gümüşlük’teki hurdanızı adresinizden alıyoruz.',
  baslik='Köy evi, sahil, site',
  isler=[('Eski ev ve bahçe', 'Bakır kazan, demir pencere, kuyu pompası, sulama borusu.'),
         ('Sahildeki işletme', 'Tuzdan paslanan demir masa, sandalye, krom tezgah, buzdolabı gövdesi.'),
         ('Dar sokak', 'Araç yanaşmıyorsa parçayı yerinde küçültür, taşırız. Sokağın bir fotoğrafını gönderin, ona göre gelelim.')],
  sss=[('Peksimet ve Dereköy’e de geliyor musunuz?', 'Evet, ikisi de Gümüşlük yönünde.'),
       ('Paslı demir değerini kaybeder mi?', 'Paslı demir de hurdadır, alırız. Fiyatı türüne ve tartıya göre söyleriz.')]),
 dict(ad='Ortakent', e='Ortakent’e', den='Ortakent’ten', km=3.5, dk=5, yol='48-55', i=7, xy=(331, 478),
  cevre='Yahşi, Müskebi, Gürece, Yakaköy', foto='hurda', alt='Karışık metal hurda yığını',
  giris='Yerimiz hemen yanda, Yakaköy’de. İster biz gelelim, ister siz getirin.',
  baslik='Biz gelelim ya da siz getirin',
  isler=[('Kendiniz getirin', 'Bagaja sığan hurda için en hızlısı bu. Gelmeden arayın, yerde olduğumuzdan emin olun.'),
         ('Atölye ve dükkân', 'Talaş, sac parçası, profil ucu, kablo, bozuk makine. Biriktikçe haber verin.'),
         ('Ev', 'Çamaşır makinesi, kombi, petek, musluk. Az olsa da sorun, yakınız.')],
  sss=[('Hurdamı size nasıl getiririm?', 'Yol tarifini ana sayfadaki “Haritada açın” bağlantısından alabilirsiniz. Gelmeden önce arayın.'),
       ('Yahşi sahiline de geliyor musunuz?', 'Evet. Yahşi, Müskebi ve Gürece bize en yakın mahalleler arasında.')]),
 dict(ad='Bitez', e='Bitez’e', den='Bitez’den', km=7, dk=6, yol='48-55, D330 ve Atatürk Bulvarı', i=9, xy=(397, 501),
  cevre='Gümbet, Konacık, Eskiçeşme', foto='kablo', alt='Hurda kablo yığını',
  giris='Otel, apart ya da ev; Bitez’deki hurdanızı adresinizden alıyoruz.',
  baslik='Apart, otel, sahil',
  isler=[('Apart ve otel yenilemesi', 'Klima, petek, karyola demiri, duşakabin profili. Oda oda çıkıyorsa biriktirip tek seferde verin.'),
         ('Elektrik tesisatı', 'Sökülen kablo, pano, motor. Kabloyu soymanız gerekmez, kılıflısını da alırız.'),
         ('Sahil işletmesi', 'Şezlong iskeleti, şemsiye direği, gölgelik profili, krom mutfak.')],
  sss=[('Gümbet ve Konacık’a da uğruyor musunuz?', 'Evet, üçü de aynı güzergâhta. Birkaç adresi aynı seferde toplayabiliriz.'),
       ('Kabloyu yakıp getirsem olur mu?', 'Yakmayın; hem sağlığa zararlı hem bakırın değerini düşürür. Kılıflı haliyle alırız.')]),
]

def al(p):
    m = re.search(p, X, re.S)
    assert m, p
    return m.group(0)

land, form = al(r'<path class="land" d="[^"]+"/>'), al(r'<form class="fis".*?</form>')
alt, mbar = al(r'<footer class="foot">.*?</footer>'), al(r'<div class="mbar">.*?</div>')
surum = al(r'style\.css\?v=\d+')
dosya = lambda b: b['ad'].lower().translate(str.maketrans('ıüöşçğ', 'iuoscg')) + '-hurdaci.html'
SY = (286, 419)

def harita(b):
    x, y = b['xy']
    w, h = 640, 400
    vx = max(0, min(1130 - w, (x + SY[0]) / 2 - w / 2)); vy = max(100, min(760 - h, (y + SY[1]) / 2 - h / 2))
    yuz = lambda px, py: f'left:{(px - vx) / w * 100:.2f}%;top:{(py - vy) / h * 100:.2f}%'
    cizgi = re.search(rf'--i:{b["i"]}" d="([^"]+)"', X).group(1)
    yon = 'l' if x > SY[0] else 'r'
    return (f'<div class="harita harita--bolge"><div class="harita-ic"><svg viewBox="{vx:.0f} {vy:.0f} {w} {h}" role="img" aria-label="Yakaköy ile {b["ad"]} arası harita">{land}'
            f'<g class="yol"><path pathLength="1" style="--i:0" d="{cizgi}"/></g></svg>'
            f'<div class="saha saha--{yon}" style="{yuz(*SY)}"><span>Seyit Hurdacılık</span></div>'
            f'<div class="pin pin--b" style="{yuz(x, y)}"><span>{b["ad"]}</span></div></div></div>')

def sayfa(b):
    ad, url, km = b['ad'], ADRES + dosya(b), str(b['km']).replace('.', ',')
    tanim = f'{ad} hurdacı: {b["giris"]} Bakır, kablo, alüminyum, krom, demir. 7/24 arayın: 0530 563 06 51.'
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Service', 'name': f'{ad} hurda alımı', 'serviceType': 'Hurda alımı', 'url': url,
        'areaServed': {'@type': 'Place', 'name': f'{ad}, Bodrum, Muğla'},
        'provider': {'@type': 'RecyclingCenter', 'name': 'Bodrum Seyit Hurdacılık', 'telephone': '+905305630651', 'url': ADRES}}, ensure_ascii=False)
    isler = ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in b['isler'])
    sss = ''.join(f'<details><summary>{s}</summary><p>{c}</p></details>' for s, c in b['sss'])
    diger = ''.join(f'<li><a href="{dosya(d)}">{d["ad"]} hurdacı</a></li>' for d in B if d is not b)
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ad} Hurdacı | Bodrum Seyit Hurdacılık | 0530 563 06 51</title>
<meta name="description" content="{tanim}">
<meta name="theme-color" content="#1a1714">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{ad} hurdacı: Bodrum Seyit Hurdacılık">
<meta property="og:description" content="{b['giris']}">
<meta property="og:image" content="{ADRES}img/og.jpg">
<meta property="og:url" content="{url}">
<link rel="icon" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="fonts/Anton-400-latin.woff2" crossorigin>
<link rel="stylesheet" href="fonts/fonts.css">
<link rel="stylesheet" href="{surum}">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
</head>
<body data-bolge="{ad}">
<a class="skip" href="#yol">İçeriğe geç</a>
<header class="nav">
  <div class="container nav-in">
    <a href="index.html" class="mark" aria-label="Bodrum Seyit Hurdacılık, ana sayfa"><img src="img/logo-badge.webp" alt="" width="56" height="56"><span>Seyit Hurdacılık</span></a>
    <nav aria-label="Ana menü"><a href="index.html#alinanlar">Ne alıyoruz</a><a href="index.html#kesim">Kesim ve söküm</a><a href="index.html#nerede">Nerede</a></nav>
    <a class="btn btn--primary" href="tel:+905305630651" data-ev="tel">Ara</a>
  </div>
</header>
<main>
<section class="hero">
  <div class="hero-photo"><picture><source media="(max-width: 40rem)" srcset="img/foto/saha-m.webp"><img src="img/foto/saha.webp" alt="" width="1800" height="1350" fetchpriority="high"></picture></div>
  <div class="container hero-in">
    <div class="hero-text">
      <h1 class="display display--bolge reveal"><span class="hot">{ad}</span> <span>hurdacı</span></h1>
      <p class="lead">{b['giris']}</p>
      <div class="actions">
        <a class="btn btn--primary btn--lg" href="tel:+905305630651" data-ev="tel">0530 563 06 51</a>
        <a class="btn btn--secondary btn--lg" href="https://wa.me/905305630651" data-ev="whatsapp" rel="noopener">WhatsApp</a>
      </div>
      <p class="proof"><a href="https://www.google.com/maps/search/?api=1&query=BODRUM+SEY%C4%B0T+HURDACILIK" rel="noopener">Google’da 5,0 puan, 30 yorum</a></p>
    </div>
    {form}
  </div>
</section>
<section id="yol" class="sec">
  <div class="container bolge-yol">
    <div>
      <h2>Yakaköy’den {b['e']} {km} km</h2>
      <dl class="bolge-bilgi">
        <div><dt>Süre</dt><dd>Trafiksiz yaklaşık {b['dk']} dakika</dd></div>
        <div><dt>Yol</dt><dd>{b['yol']}</dd></div>
        <div><dt>Çevrede</dt><dd>{b['cevre']}</dd></div>
      </dl>
    </div>
    {harita(b)}
  </div>
</section>
<section class="sec sec--is">
  <div class="container bolge-is">
    <img src="img/foto/{b['foto']}.webp" alt="{b['alt']}" width="900" height="675" loading="lazy">
    <div><h2>{b['baslik']}</h2>{isler}</div>
  </div>
</section>
<section class="sec">
  <div class="container faq"><h2>Sorular</h2><div>{sss}</div></div>
</section>
<section class="close">
  <div class="container close-in">
    <h2>{b['den']} arayın, konuşalım.</h2>
    <a class="phone" href="tel:+905305630651" data-ev="tel">0530 563 06 51</a>
  </div>
</section>
<nav class="container bolge-nav" aria-label="Diğer bölgeler"><h2>Diğer bölgeler</h2><ul>{diger}<li><a href="index.html">Bodrum geneli</a></li></ul></nav>
</main>
{alt}
{mbar}
<script src="site.js?v=1"></script>
</body>
</html>
'''

for b in B:
    (KOK / dosya(b)).write_text(sayfa(b))
liste = ''.join(f'<li><a href="{dosya(b)}">{b["ad"]} hurdacı</a></li>' for b in B)
yeni = re.sub(r'(<nav class="bolge-nav"[^>]*>.*?<ul>).*?(</ul></nav>)', lambda m: m.group(1) + liste + m.group(2), X, flags=re.S)
assert 'class="bolge-nav"' in X
(KOK / 'index.html').write_text(yeni)
(KOK / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{ADRES}{d}</loc></url>\n' for d in ['', *map(dosya, B)]) + '</urlset>\n')
print([dosya(b) for b in B])
