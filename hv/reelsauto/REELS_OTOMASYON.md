## >>> İPTAL (17 Ara 23:58, kullanıcı: "eskisi gibi yapalım" → EN ESKİ HAL): Aşağıdaki kitUP stili, Flow animasyonu ve stopmotion KULLANILMAYACAK. Eski sinematik görsel eki ve eski altyazı (cfg'de style/stopmotion/clips YOK). Flow kredisi HARCAMA. Bu bölüm yalnız arşiv. <<<
## (ARŞİV) kitUP stili
- Görsel istemlerinin SONUNA şu stil ekini koy (eski 'cinematic painterly' ekini KULLANMA):
  "Style: flat handmade paper cut-out collage illustration with visible felt and paper textures, soft grain, simple rounded shapes, limited muted palette of teal, warm orange, cream and dusty brown, gentle storybook look, characters with simple faces, <dönem/mekân>, plenty of empty space in the lower third, single full-frame image, no text, no letters, no flags, no blood, no violence."
- Görsel kaynağı: gemini.google.com (Pro), her görsel yeni sohbet, 9:16, 1080x1920 jpg (örnek döngü: bu sohbetteki r017k).
- Kurgu: cfg'ye "style":"kart" ekle → koyu kutulu beyaz altyazı (Poppins 64), sarı vurgu kelimeleri, sarı başlık bandı.
  - "banner": ilk 3 sn sarı bantta görünen 2–4 kelimelik kanca (ör. "Tatlı dilli düşman").
  - "kavram_banner": ["senaryodaki kavram ifadesi", "Bantta yazacak kavram"] → kavram söylendiği an sarı bant.
  - "vurgu": sarıya boyanacak 4–6 anahtar kelime kökü.
- Örnek: stok/017.json (Ferhat–Şirin), stok/018.json (Kelile ve Dimne, stopmotion).
- cfg'ye "stopmotion": true ekle (animasyonsuz sahneler 12 fps adımlı + hafif sallanma, kesme kâğıt hissi).
- ANİMASYON (17 Ara, kullanıcı onayı "bundan sonra böyle"): Her reel'de 3 kilit sahne (açılış, dönüm noktası, bir aksiyon sahnesi) Google Flow ile hareketlendirilir. Bu Google AI Pro aboneliğinin aylık Flow kredisidir; kullanıcı reel başına ≤30 krediyi ONAYLADI (ücretli satın alma DEĞİL; 'Daha fazla al'/kredi satın al düğmelerine ASLA basma, kredi biterse animasyonsuz devam et).
  1. Seçilen 3 görseli GitHub'a push et (hv/reelsauto/stok/gorsel/NNN/i.jpg), commit hash'i al.
  2. flow.google.com/project/0e98f417-8d77-47c1-bbce-bad4015e590a → istem kutusundaki '+' → HTMLInputElement.prototype.click'i yakala → 'Medya yükle'ye JS click → yakalanan input'a GitHub raw'dan File'ları DataTransfer ile ver (change olayı).
  3. Ayar çipi: Video → 'Kareler' → 9:16 → Omni 1.2 Flash 720p → x1 → süre 3 sn (= 9 kredi/klip). 'Başlat' karesine görseli seç → İsteme ekle → istem: "Gentle stop-motion paper cut-out animation: <sahnedeki tek hareket>. Keep the exact paper collage style, colors and composition. No text." → gönder.
  4. İndirme: kitaplıkta klibe tıkla → video.currentSrc'ye location.href ile git (flow-content.google) → aynı origin'de fetch → blob → <a download="rNNN_anim_i.mp4"> → stage.
  0. KREDİ: Flow hesabında 17 Ara 22:30 itibarıyla yalnız ~68 kredi kaldı (aylık yenilenme 24 Ara 15:07; 'Yükselt'/'kredi ekle'ye BASMA). Profil menüsünde 'NN Google Flow kredisi' yazar; 30'un altındaysa o reel'de animasyon YAPMA, sadece 'stopmotion' ile devam et.
  5. cfg: "clips": {"<görsel sırası>": "<mp4 yolu>"} (build_reel.py klibi 0.75 hızla oynatır, kalan süreyi görselle doldurur). Örnek: stok/017.json.

# Instagram Reels – otomasyon (Hikâyesi Var / @zihindedektiffi)

KULLANICIYA HİÇBİR ŞEY SORMA. Şifre/kod/ödeme girme. Ücretli kredi harcama (vidIQ yükleme/yayın serbest). cgokulu hesabına ASLA paylaşma.
- TARAYICI: Kullanıcı seçti → Claude in Chrome "Browser 2" (deviceId 5645c9f8-380f-4e3b-b6ae-8f33cd8ead42). Tarayıcı aracı 'birden fazla tarayıcı bağlı' derse ilk iş select_browser ile bu deviceId'yi seç; kullanıcıya sorma.
Instagram platformAccountId: 29345676311789586.
Takvim: Claude Sheet "Takvim (100 Reels)" (Claude_Docs, proje 8ef8a5da-cee1-4063-9a19-c41246013b7b; Konular sayfası + Takvim sayfası; Durum: Bekliyor / Hazır / Yayınlandı).
Stok: hv/reelsauto/stok/<slot>.json = {slot, konu, videoUrl (commit hash'li GitHub raw), caption, durum}.

- SESSİZ ÇALIŞ: Kullanıcı bilgisayarı aynı anda kullanıyor. AI Studio / YouTube / ChatGPT sekmesini açar açmaz (ve her sayfa yenilemesinden sonra) JS ile sesi kapat: `const m=e=>{e.muted=true;e.volume=0};document.querySelectorAll('audio,video').forEach(m);new MutationObserver(()=>document.querySelectorAll('audio,video').forEach(m)).observe(document,{subtree:true,childList:true});HTMLMediaElement.prototype.play=function(){this.muted=true;this.volume=0;return Promise.resolve()};` Ses dosyasını oynatarak dinleme; kontrolü indirilen dosyada ASR ile yap. Fare/klavyeyi ele geçiren bilgisayar kontrolü (computer use) KULLANMA; yalnız Claude in Chrome sekmeleri.

- GÖRSEL YEDEĞİ: AI Studio'da tüm modellerin kotası dolarsa ChatGPT'de (chatgpt.com, YENİ sohbet; Konsept sohbetini kullanma) görsel üret: prompt başına 1 görsel, oran belirt (Hiciv 16:9 / Reels 9:16), 5 görselde bir yeni sohbet. İndir: görselin src'sini fetch(credentials:'include') + <a download> ile Downloads'a. ChatGPT de limit verirse bekle/çık.

## GECE ÜRETİM (23:00, günde 2 reel)
Sheet'teki sıraya göre (slot numarası küçükten büyüğe) Durum=Bekliyor olan ilk 2 slot için NIGHTLY.md'deki "Her reels için adımlar" 1–5'i uygula:
- Senaryo 110–130 kelime: kanca → hikâye → kavram → ders → yorum sorusu → "Çünkü her şeyin bir hikâyesi var." İddiaları WebSearch ile doğrula.
- Ses: AI Studio generate-speech (Neno), tts_defs.js. Görsel: AI Studio, 9:16, 8–9 görsel; fes/kırmızı bayrak/kan/gerçek kişi yok. Model kotası dolarsa sıradaki modele geç (Nano Banana 2 → 2.1 → 3 → 2 Lite).
- Müzik: muzik/. Kurgu: build_reel.py cfg.json (örnek: ornek/cfg.json). SON CÜMLE ("Çünkü her şeyin bir hikâyesi var") müzikten belirgin yüksek olmalı.
- Kontrol: ilk/son kelime, 6 karelik grid, ses seviyesi.
- mp4 + caption'ı hv/reelsauto/stok/'a push et; stok json yaz; Sheet Durum=Hazır.
- Caption: kanca sorusu + emoji, 1–2 cümle, "Yorumlara yaz 👇", "Tam hikâye YouTube'da: Hikâyesi Var", 5–6 hashtag.
Kota tamamen biterse elde olanı kaydet, çık; sabah yayını stoktan devam eder.

## SABAH YAYIN (09:00, günde 1)
1. SIRA = Sheet "Takvim (100 Reels)"daki slot sırası (kullanıcının sırası). Yayınlanmamış en küçük slot numarasını al; stok/'ta Hazır ise onu paylaş. O slot hazır değilse sıradaki hazır slotu paylaş (sıra atlanırsa atlanan slot hazır olunca önce o paylaşılır).
2. vidiq_instagram_publish_reel (platformAccountId yukarıda, videoUrl, caption) → vidiq_job_poll ile PUBLISHED olana kadar bekle.
3. Stok json durum=Yayınlandı + reel linki; Sheet'te o slotun Durum=Yayınlandı ve tarih/saat sütunlarını gerçek paylaşım zamanıyla güncelle (eski planın saatleri geçersiz); push.
4. Stok boşsa hiçbir şey yapma.
5. Kullanıcıya 1 satır: yayınlanan reel linki. Kod 190 / bağlantı hatası olursa 1 satır bilgi ver (soru değil).
