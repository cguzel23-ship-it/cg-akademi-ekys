# CG Akademi web sitesi

Statik HTML/CSS/JS sitesi; `main` dalı üretim adayıdır. CNAME cgakademi.com olarak tanımlıdır. Proje devir kaydına göre main dalına push canlı siteyi yayımlar. Canlıya birleştirme yalnızca kullanıcı onayından sonra yapılmalıdır. GitHub ayarları ayrıca doğrulanmalıdır.

## Bakım
- Genel stil ve etkileşimler: assets/site.css, assets/site.js.
- Konu ve erişim: konu-anlatimi/, assets/konu.js. Mevcut erişim kodlarını, şifreli içerikleri veya Firebase yapılandırmasını onaylı bir geçiş olmadan değiştirmeyin.
- Mağaza: magaza/index.html; Shopier fiyatları ve ürün kapsamıyla karşılaştırın. Tam Paket 599 TL (devir kaydında liste 1.146 TL); ücretsiz derleme ayrı gösterilir, doğrulanmamış indirim hesabı kullanılmaz. Tam Set 999 TL, 1.120 sayfa; 874 sayfalık kitap 15 denemeyi zaten içerir. Ücretsiz derleme ücretli ürünün tasarruf hesabına katılmaz.
- Çıkmış soru derlemesi: data/cikmis.json; kaynak türü her kayıt için doğrulanmamışsa resmî tam kitapçık olarak sunmayın.
- Ücretsiz denemeler: data/denemeler.json.
- Site haritası: sitemap.xml. İçeriği değişen sayfaların lastmod değerini güncelleyin; giriş/kişisel sayfalar indekslenmemeli.

## Yayın öncesi
Geliştirme dalında `python3 scripts/check_site.py` çalıştırın. Ardından mobil/masaüstü, sınav seçimi, ücretsiz test, 3 deneme, Shopier ürün açıklamaları ve geçerli bir mevcut müşteri kodu ile erişimi test edin. Hesap eşitlemesi ile çevrimdışı kullanımın gerçek cihazlarda sınanması gerekir.

## Açık işler
1. Ücretli konu testlerinin tamamı yetkili editör envanterinden doğrulanmalı; toplam sayı doğrulanana kadar genel ifade kullanılır.
2. Ücretli içeriğe sunucu taraflı yetkilendirme: mevcut kodları geçiş döneminde koru, ödeme doğrulamasını backend'de yap, iptal ve cihaz değişiklikleri için müşteri desteği tasarla; Firestore kurallarını ve erişim kontrolünü ayrı test ortamında doğrula. Anahtar veya ödeme sırrı statik GitHub dosyasında yer almamalı. Bu değişiklikte mevcut şifreli içerik ve Firebase kodu korunmuştur.
3. Doğrulanmış soru kaynağı/provenans alanları eklenmeli; şu anda kayıtlar resmî/aday bildirimi ayrımı taşımıyor.
4. Lighthouse, mobil gerçek cihaz testi, görsel/font ölçümü, ödeme sonrası dönüşüm doğrulaması ve gizlilik politikasının hesap verileri bakımından kontrolü. Web sitesi ve mobil uygulama kaynakları ayrı değerlendirilmelidir.
