// Google Ads etiketi ve dönüşüm etiketleri (telefona / WhatsApp'a dokunma)
const GTAG_ID = 'AW-18476036541';
const DONUSUM = { tel: 'MLg6CN-Tz80dEL3jh-pE', whatsapp: 'CjrfCJWK1s0dEL3jh-pE' };
window.dataLayer = window.dataLayer || [];
function gtag(){ dataLayer.push(arguments); }
if (GTAG_ID) {
  const s = document.createElement('script');
  s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GTAG_ID;
  document.head.appendChild(s);
  gtag('js', new Date()); gtag('config', GTAG_ID);
}
const donusum = tur => gtag('event', 'conversion', { send_to: GTAG_ID + '/' + DONUSUM[tur] });
document.addEventListener('click', e => {
  const a = e.target.closest('[data-ev]');
  if (a) donusum(a.dataset.ev);
});

const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)];
const sakin = matchMedia('(prefers-reduced-motion: reduce)').matches;

// kantar fişi
const fis = $('#fis'), yer = $('#yer');
const secim = () => ({ mal: $$('[type=checkbox]:checked', fis).map(i => i.value), mik: $('[name=miktar]:checked', fis)?.value, yer: yer.value });
const ozetle = () => {
  const { mal, mik, yer: y } = secim();
  $('#ozet').textContent = [mal.join(' + '), mik, y].filter(Boolean).join(', ') || 'Seçin, fiş dolsun';
  fis.classList.toggle('dolu', !!(mal.length || mik || y));
  $$('[data-add]').forEach(b => { const v = mal.includes(b.dataset.add); b.setAttribute('aria-pressed', v); b.textContent = v ? 'Fişte' : 'Fişe ekle'; });
  $$('[data-yer]').forEach(b => b.setAttribute('aria-pressed', b.dataset.yer === y));
};
$('#tarih').textContent = new Date().toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' });
// bölge sayfası ya da ?yer=Torba bölgeyi seçili açar
const bolge = document.body.dataset.bolge || new URLSearchParams(location.search).get('yer');
if ([...yer.options].some(o => o.value === bolge)) yer.value = bolge;
// reklam grubu bağlantısı: ?m=bakir, ?m=kablo,motor ilgili malzemeyi seçili açar
(new URLSearchParams(location.search).get('m') || '').split(',').forEach(k => { const i = $$('[data-key]', fis).find(x => x.dataset.key === k); if (i) i.checked = true; });
fis.addEventListener('change', ozetle);
fis.addEventListener('submit', e => {
  e.preventDefault();
  const { mal, mik, yer: y } = secim();
  const t = ['Merhaba, hurda için fiyat almak istiyorum.', mal.length && 'Malzeme: ' + mal.join(', '), mik && 'Miktar: ' + mik, y && 'Yer: ' + y].filter(Boolean).join('\n');
  donusum('whatsapp');
  window.open('https://wa.me/905305630651?text=' + encodeURIComponent(t), '_blank', 'noopener');
});
document.addEventListener('click', e => {
  const a = e.target.closest('[data-add]'), b = e.target.closest('[data-yer]');
  if (a) { const i = $$('[type=checkbox]', fis).find(x => x.value === a.dataset.add); i.checked = !i.checked; ozetle(); }
  if (b) { yer.value = b.dataset.yer; ozetle(); fis.scrollIntoView({ behavior: sakin ? 'auto' : 'smooth', block: 'center' }); }
});
ozetle();

// malzeme fotoğrafı doğrudan kaydırma konumuna bağlı: satır ortaya geldikçe yeni fotoğraf aynı oranda açılır
if ($('.stage')) {
const satir = $$('.mat'), kare = $$('.stage img');
let bekliyor = false;
const esle = () => {
  bekliyor = false;
  const h = innerHeight, orta = h * 0.5, bant = h * 0.13;
  const ust = satir.map(m => m.getBoundingClientRect().top);
  let aktif = 0;
  ust.forEach((y, i) => {
    let p = i ? Math.min(1, Math.max(0, (orta + bant - y) / (2 * bant))) : 1;
    if (sakin) p = Math.round(p);
    if (p >= 0.5) aktif = i;
    kare[i].style.clipPath = `inset(${((1 - p) * 100).toFixed(2)}% 0 0 0)`;
  });
  satir.forEach((m, i) => m.classList.toggle('on', i === aktif));
};
const iste = () => { if (!bekliyor) { bekliyor = true; requestAnimationFrame(esle); } };
addEventListener('scroll', iste, { passive: true });
addEventListener('resize', iste);
esle();
// fotoğraflar bölüme gelmeden iner, geçişte boş kare görünmez
new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); kare.forEach(i => { i.loading = 'eager'; i.decode?.().catch(() => {}); }); } }, { rootMargin: '100% 0px' }).observe($('#alinanlar'));
}
const gir = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); gir.unobserve(e.target); } }), { rootMargin: '0px 0px -20% 0px' });
$$('.harita, .case').forEach(n => gir.observe(n));
