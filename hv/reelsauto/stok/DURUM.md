>>> 18 Ara 08:10 (KULLANICI): Stok 017–021 (kitUP tarzı) YAYINLANMAYACAK → durum 'Arşiv (Drive)'; kopyaları Drive'da. Sabah paylaşımı bunları atlar. <<<

>>> 17 Ara 23:58 (KULLANICI): Reels'te EN ESKİ HALE DÖNÜLDÜ: sinematik görseller (eski stil eki), eski altyazı, animasyon/Flow/stopmotion YOK. REELS_OTOMASYON.md'deki kitUP bölümü iptal. Stoktaki yeni stilli reels'ler (017–021) kullanıcı aksini söylemedikçe stokta kalır. <<<

>>> 17 Ara 23:30 (gece görevi): Slot 20 Pargalı ve 21 Goethe TAMAM (Hazır). Sıradaki gece slot 22'den (konu 152, Çehov) devam. Flow kredisi ~32 kaldı (86'dan 6 klip = 54 harcandı). <<<

>>> 17 Ara 22:40 (sohbet): Slot 19 Fuzûlî de TAMAM (stok/019, sadece kod animasyonu). Bu gece slot 20'den devam. <<<

>>> 17 Ara 22:40 (sohbet): Slot 18 Dimne TAMAM (stok/018, Hazır; ilk 'animasyon + stopmotion' reel). Bu gece slot 19'dan (Fuzûlî Şikâyetnâme) devam. Flow kredisi ~68: REELS_OTOMASYON.md kredi kuralına uy. <<<

>>> 17 Ara 21:58 (sohbet): Slot 17 Ferhat TAMAM (yeni kitUP stili, stok/017). BU GECEDEN İTİBAREN TÜM REELS YENİ STİLLE (REELS_OTOMASYON.md en üst). Sıradaki slot 18. <<<

>>> 17 Ara 21:05 (sohbet): Slot 14 Winton TAMAM → stok/014.mp4 + 014.json (Hazır). Sheet'te slot 14 Durum=Hazır, slot 13 Durum=İptal yap (sohbetten yapılamadı). AI Studio artık Google AI Pro aboneliğine bağlı (kullanıcı onayı 17 Ara 20:50) → TTS kotası açıldı; 'Change linked key' / API key'e geri dönme. Slot 15 Takotsubo da TAMAM (stok/015, Hazır). Sheet güncellendi (13=İptal, 14=Hazır). Slot 16 Kösem de TAMAM (stok/016, Hazır). Bu gece slot 17'den devam. <<<

>>> 17 Ara 14:37 (KULLANICI): SLOT 13 (İyi Samiriyeli, konu 16) İPTAL – ÜRETME. Sheet'te 'Bekliyor' görünse de atla (Durum'u 'İptal' yap). Bu gece sıradaki slotlardan devam et (slot 14 Nicholas Winton ve sonrası). Flow açılış klibi (stok/flow/013_intro.mp4) kullanılmayacak. <<<

# Reels stok durumu
- 2026-12-11 23:00 TR gece üretimi: reel ÜRETİLEMEDİ. Sebep: Downloads klasörü oturuma bağlı değil (get_device_info connectedFolders boş) ve Chrome'da GitHub oturumu kapalı → AI Studio ses/görselleri buluta aktarmanın yolu yok. Önceki gece (10 Ara) de slot 3–8 üretilmemişti.
- Yapılan: slot 3 (konu 9, Âşık Veysel) ve slot 4 (konu 4, Deli Dumrul) senaryoları doğrulandı, caption + görsel promptları yazıldı → stok/003.json, stok/004.json (durum=Senaryo). Sheet Durum=Hazırlanıyor.
- DİKKAT slot 3: "ayakkabıya para" hikâyesi aile/araştırmacılara göre 1952 Karanlık Dünya filminden doğan efsane; senaryo bunu efsane olarak anlatıyor (affetme iddiası doğrulanmadı).
- Sıradaki gece: Downloads bağlıysa bu iki senaryonun ses+görselini üret, kurgu, push, Durum=Hazır.

- 2026-12-12 12:00 TR (ana sohbet): 004 Deli Dumrul üretildi ve ELLE YAYINLANDI (11:35, https://www.instagram.com/reel/Dg14qGfS3-U/). 003 Âşık Veysel üretildi → Hazır (stok/003.mp4) — 13 Ara 09:00'da paylaşılacak. Gece görevi: Sheet'te sıradaki Bekliyor slotlardan 2 reel üret (003/004 tamam).

- 2026-12-12 23:13 TR gece üretimi: reel ÜRETİLEMEDİ. Sebep: Claude in Chrome bağlı değil (list_connected_browsers boş, "extension not connected") ve Downloads oturuma bağlı görünmüyor (connectedFolders boş) → AI Studio ses/görsel üretilemedi.
- Yapılan: slot 5 (konu 22, İbn Sînâ) ve slot 6 (konu 47, Kız Kulesi) senaryoları yazıldı/doğrulandı, caption + görsel promptları → stok/005.json, stok/006.json (durum=Senaryo). Sheet: slot 3=Hazır, 4=Yayınlandı (12 Ara 11:35), 5–6=Hazırlanıyor.
- DİKKAT slot 5: İbn Sînâ nabız hikâyesi "rivayet" olarak anlatılıyor (Çehâr Makâle kaynağı doğrulanamadı); Kanun'da aşkın hastalık olarak geçtiği PMC6077049 ile doğrulandı.
- Sıradaki gece: Chrome bağlıysa önce 005/006 ses+görsel+kurgu, push, Durum=Hazır.

- 2026-12-13 09:10 TR sabah yayını: 003 Âşık Veysel yayınlandı (vidIQ) → https://www.instagram.com/reel/Dg4M7gIOr_U/ . Not: vidIQ GitHub raw URL kabul etmiyor; önce vidiq_video_upload(url) ile içe aktar, sonra yayınla.

- 2026-12-13 11:05–11:35 TR gece görevi (geç tetiklendi): Downloads erişimi alındı, Chrome Browser 2 bağlı. 005 İbn Sînâ ve 006 Kız Kulesi üretildi → Hazır (stok/005.mp4, 006.mp4; json'larda commit hash'li videoUrl). Ses: AI Studio TTS Neno (XHR yakalama, pipeline/tts_cap.js yöntemi). Görsel: Nano Banana 2 günlük limiti 7. görselde doldu → Nano Banana 2.1 ile devam. ASR: sherpa-onnx whisper base (HF engelli). Sıradaki gece: Sheet slot 7 (konu 50 Mimar Sinan) ve slot 8 (konu 49 Emir Sultan) — senaryo yok, baştan yazılacak.

- 2026-12-13 22:50–23:50 TR gece üretimi: 007 Mimar Sinan (konu 50) ve 008 Emir Sultan (konu 49) üretildi → Hazır (stok/007.mp4, 008.mp4; json'larda commit hash'li videoUrl). Ses: AI Studio Neno; gemini-3.8-flash-tts kotası 007'den sonra doldu → 008 gemini-3.8-flash-lite-tts ile. Görsel: ChatGPT (günlük görsel limiti 12. görselde doldu, ~14 Ara 02:59 TR yenilenir) → AI Studio Nano Banana / 2.1 / 3 / 3.1-flash-image (hepsi birer ikişer görselde günlük limite takıldı; 3.1-flash-lite-image kaldı). Not: ChatGPT GEN döngüsü blob görseli yanlış alabiliyor (008 img_1 eski görsel çıktı, değiştirildi) → indirmeden sonra kontak sheet ile kontrol şart. Downloads erişimi device_request_folder_access ile alındı. Sıradaki gece: Sheet slot 9 (konu 63 Beethoven) ve slot 10 (konu 30 Gibran–May Ziadeh).

- 2026-12-14 09:32 TR sabah yayını: 005 İbn Sînâ yayınlandı → https://www.instagram.com/reel/Dg60PnYBRKE/ . vidIQ publish_reel iki kez "Something went wrong" verdi (vidIQ kredisi 1). Yedek yol: Composio Instagram, hesap instagram_rectum-dosa (alias zihindedektiffi, ig_user_id 29524420767245903 = @herseyinhikayesivar), GitHub raw URL doğrudan kabul edildi (INSTAGRAM_POST_IG_USER_MEDIA → _PUBLISH).

- 2026-12-14 22:50–23:50 TR gece üretimi: 009 Beethoven Ölümsüz Sevgili (konu 63) ve 010 Cibran–May Ziyade (konu 30) üretildi → Hazır (stok/009.mp4, 010.mp4; json'larda commit hash'li videoUrl). Ses: AI Studio Neno gemini-3.8-flash-tts. Görsel: AI Studio Nano Banana 2 (16 görsel) → 17.'de "user has exceeded quota" ve Nano Banana'da "Your prepay credits are depleted" uyarısı (kredi ALINMADI) → kalan 2 görsel ChatGPT (her biri yeni sohbet). DİKKAT: AI Studio görsel üretimi prepay krediden düşüyor olabilir; sonraki gece önce ChatGPT'yi dene. Tarayıcı notu: "Browser 2" adı artık 03978d05'te; 5645c9f8 = "Browser 1" (sabit deviceId bu, bu gece onunla çalışıldı). RUNB() düzeltmesi: AI Studio Stop butonu metni "progress_activity\nStop". Sıradaki gece: Sheet slot 11 (konu 69 Capilano köprüsü) ve slot 12 (konu 15 Donuk Yüz).

- 2026-12-15 09:08 TR sabah yayını: 006 Kız Kulesi yayınlandı (vidIQ: video_upload → publish_reel) → https://www.instagram.com/reel/Dg9WSqFq1ja/ . Sıradaki: 007 Mimar Sinan.

- 2026-12-15 22:50–23:15 TR gece üretimi: reel TAMAMLANAMADI (0 mp4). Sebep: AI Studio'ya ücretli API anahtarı (…FLZG) bağlı ('API key selected', 22:55 ve 23:10'da iki kez kontrol edildi) → ücretli kredi harcamamak için Run'a BASILMADI, Neno sesi üretilemedi. Anahtarı kaldırmak kullanıcıya ait.
- Yapılan: slot 11 (konu 69 Capilano köprüsü) ve slot 12 (konu 15 Donuk Yüz) senaryo + caption + 9'ar görsel TAMAM (ChatGPT, 18/18, kontak sheet ile kontrol edildi) → stok/011.json, 012.json (durum=Ses bekliyor), görseller + hazır cfg.json: stok/gorsel/011, stok/gorsel/012. Sheet slot 11–12=Hazırlanıyor.
- Sıradaki gece: önce anahtar durumunu kontrol et; anahtar yoksa 011 ve 012 için yalnız Neno sesi üret → voice.wav → build_reel.py gorsel/0XX/cfg.json → push → Hazır. Anahtar hâlâ bağlıysa slot 13 (konu 16) ve 14 (konu 82) için senaryo + görsel hazırla.
- ChatGPT notu: görsel limiti bu gece çalışıyordu (pipeline notundaki 23:59 UTC'den önce). ChatGPT Plus yenilemesi reddedilmiş (yetersiz bakiye uyarısı; 'Tekrar dene'ye BASILMADI) → Plus düşerse görsel kotası azalabilir. Uyarı penceresi açıkken composer'a yazılamaz ('textmismatch'); X ile kapat.
- Hazır stok: 007, 008, 009, 010 → 16–19 Ara sabah yayınlarına yeter. Üst üste reel üretilemeyen gece sayısı: 1.

- 2026-12-16 09:10 TR sabah yayını: 007 Mimar Sinan yayınlandı (vidIQ) → https://www.instagram.com/reel/Dg_7MbMRxOn/ . Not: vidiq_instagram_publish_reel aracı artık yok; yol: vidiq_video_upload(url) → vidiq_social_post_draft_create → vidiq_social_post_publish → vidiq_social_post_status. Sıradaki: 008 Emir Sultan.

- 2026-12-16 22:50–23:05 TR gece üretimi: 011 Capilano köprüsü (konu 69) ve 012 Donuk Yüz (konu 15) tamamlandı → Hazır (stok/011.mp4, 012.mp4; json'larda commit hash'li videoUrl). AI Studio'da 'No API key selected' doğrulandı (ücretli anahtar yok), ses ücretsiz: Neno, gemini-3.8-flash-lite-tts (3.8-flash-tts kotası nota göre dolu olduğu için denenmedi). Görseller 15 Ara'dan. Kontrol: ASR (ses + final başı/sonu), kare ızgarası, ses seviyesi (son cümle gövdeden ~2 dB yüksek).
- Yöntem notu: tek konuşmacıda Speaker 1 kartına tıkla → 'Neno' ara; model panelinden lite-tts seç. Sayfa sesi WebAudio'dan da çalıyor: AudioNode.prototype.connect'i destination yerine gain=0'a bağlayınca susuyor.
- Hazır stok: 008, 009, 010, 011, 012 → 17–21 Ara sabah yayınlarına yeter. Üst üste reel üretilemeyen gece sayısı: 0. Sıradaki gece: slot 13 (konu 16, İyi Samiriyeli) ve slot 14 (konu 82, Nicholas Winton), baştan (senaryo + ses + görsel).

- 2026-12-17 09:10 TR sabah yayını: 008 Emir Sultan yayınlandı (vidIQ) → https://www.instagram.com/reel/DhCf9Y3hCIs/ . Sıradaki: 009 Beethoven.

- 2026-12-17 22:50–23:30 TR gece üretimi: 020 Pargalı İbrahim (konu 145) ve 021 Goethe–Ulrike (konu 151) üretildi → Hazır (stok/020.mp4, 021.mp4). 003/004 zaten yayınlanmıştı. Ses: AI Studio Neno, gemini-3.8-flash-tts ('No API key selected' doğrulandı). Görsel: Gemini, 18/18 (kâğıt kolaj stili). Animasyon: Flow 3+3 klip, 54 abonelik kredisi (satın alma yok).
- Yöntem notu: (1) gemini_img.js LIMIT denetimi istemdeki 'limited muted palette' ifadesine takılıyor; 'limited' çıkarılmalı. (2) Flow: proje kare seçicisinde dosya adını ara, listeye tıklayınca doğrudan eklenir; klip sayfasında video.currentSrc fetch edilip indirilebiliyor. (3) loudnorm endboost'u törpülüyor; son cümle için kurgudan sonra son 5 sn'de volume 1.4 + alimiter uygulandı. (4) Açılış görselinde yüz üst %20'deyse sarı bant kapatıyor; yüzü aşağıda tut.
- Hazır stok: 009–012, 014–021. Üst üste reel üretilemeyen gece sayısı: 0. Sıradaki gece: slot 22 (konu 152) ve slot 23 (konu 153).

- 2026-12-19 13:45–14:20 TR gece görevi (18 Ara gecesinin görevi geç tetiklendi): 022 Çehov – Bir Memurun Ölümü (konu 152) ve 023 Vâmık ile Azrâ (konu 153) üretildi → Hazır (stok/022.mp4, 023.mp4; json'larda commit hash'li videoUrl). EN ESKİ HAL stili: sinematik görsel eki, eski altyazı, animasyon/Flow yok. Ses: AI Studio Neno, gemini-3.8-flash-tts ('No API key selected'). Görsel: gemini.google.com 18/18 (756x1344 → 1080x1920), her görsel yeni sohbet. Kontrol: ASR, kare ızgarası, son cümle +1.5x (gövdeden ~2–3.5 dB yüksek). Görsel sırası anlatıma otursun diye son görsel iki kez kullanıldı (10 slot).
- Not: 003/004 görev isteminde 'Senaryo' görünüyor ama ikisi de 12–13 Ara'da yayınlandı; istem eskimiş.
- Hazır stok: 011, 012, 014, 015, 016, 022, 023 (017–021 Arşiv; 009–010 yayınlandı). Üst üste reel üretilemeyen gece sayısı: 0. Sıradaki gece: slot 24 (konu 154, Tolstoy – İnsan Ne ile Yaşar?) ve slot 25 (konu 155, İvan İlyiç).

- 2026-12-19 22:50–23:50 TR gece üretimi: 024 Tolstoy – İnsan Ne ile Yaşar? (konu 154) ve 025 İvan İlyiç'in Ölümü – Gerasim (konu 155) üretildi → Hazır (stok/024.mp4, 025.mp4; json'larda commit hash'li videoUrl). EN ESKİ HAL stili (sinematik görsel, eski altyazı, animasyon yok). Ses: AI Studio Neno, gemini-3.8-flash-tts ('No API key selected'). Görsel: gemini.google.com 18/18 (756x1344 → 1080x1920 jpg), her görsel yeni sohbet. Kontrol: ASR (ilk/son cümle), kare ızgarası, son cümle +1.5x (gövdeden ~2–3 dB yüksek).
- Not: 003/004 görev isteminde hâlâ 'Senaryo' geçiyor; ikisi de yayınlandı, istem eskimiş. Tarayıcı: 'Browser 2' = 5645c9f8 (select_browser ile seçildi). Downloads erişimi device_request_folder_access ile alındı.
- Hazır stok: 011, 012, 014, 015, 016, 022, 023, 024, 025. Üst üste reel üretilemeyen gece sayısı: 0. Sıradaki gece: slot 26 (konu 156, Victor Hugo ve Léopoldine) ve slot 27 (konu 157, III. Selim).

- 2026-12-21 09:10 TR sabah yayını: 012 Donuk Yüz yayınlandı (vidIQ: video_upload → draft_create → post_publish) → https://www.instagram.com/reel/DhMzWGGg9W8/ . Sıradaki: 014 Winton.

- 2026-12-21 11:05–11:35 TR gece görevi (20 Ara gecesinin görevi geç tetiklendi): 026 Victor Hugo ve Léopoldine (konu 156) ve 027 III. Selim'in tahttan indirilmesi (konu 157) üretildi → Hazır (stok/026.mp4, 027.mp4; json'larda commit hash'li videoUrl). EN ESKİ HAL stili (sinematik görsel, eski altyazı, animasyon yok). Ses: AI Studio Neno, gemini-3.8-flash-tts ('No API key' / key_off doğrulandı; XHR yakalama). Görsel: gemini.google.com 20 görsel (18 + 027'de fes/kırmızı bayrak yüzünden 2 yeniden), 756x1344 → 1080x1920 jpg, her görsel yeni sohbet. Kontrol: ASR (ilk/son cümle), kare ızgarası, son cümle gövdeden ~2.3–2.4 dB yüksek.
- Not: Downloads erişimi device_request_folder_access ile alındı (connectedFolders boştu). Tarayıcı: 'Browser 1' = 5645c9f8 (tek bağlı tarayıcı, select_browser ile seçildi). Aynı adlı dosya varsa Chrome 'ad (1).jpg' olarak kaydediyor.
- Hazır stok: 014, 015, 016, 022, 023, 024, 025, 026, 027. Üst üste reel üretilemeyen gece sayısı: 0. Sıradaki gece: slot 28 (konu 6, Mevlânâ–Şems) ve slot 29 (konu 13, Narkissos ve Ekho).

- 2026-12-21 22:50–23:20 TR gece üretimi: reel ÜRETİLEMEDİ (0 mp4). Sebep: Claude in Chrome uzantısı bağlı değil (list_connected_browsers boş, 3 kez denendi). Yerleşik tarayıcıda AI Studio açık (PRO, key_off) ve 028 sesi üretildi (Neno, 63 sn) ama yerleşik tarayıcı indirmeleri kayıt penceresi açtığı için dosya Downloads'a düşmedi → aktarılamadı. Başka sunucu üzerinden aktarma denenmedi/engellendi.
- Yapılan: slot 28 (konu 6, Mevlânâ'nın Şems'i kaybedişi) ve slot 29 (konu 13, Narkissos ve Ekho) senaryo + caption + 9'ar görsel promptu → stok/028.json, 029.json (durum=Senaryo), 028_caption.txt, 029_caption.txt. Şems tarihleri TDV İA ile, uzamış yas APA ile doğrulandı. Sheet slot 28–29=Hazırlanıyor. Downloads erişimi device_request_folder_access ile alındı.
- Hazır stok: 014, 015, 016, 022, 023, 024, 025, 026, 027 (9 reel). Üst üste reel üretilemeyen gece sayısı: 1. Sıradaki gece: Chrome bağlıysa önce 028/029 ses+görsel+kurgu (json'daki script/prompt hazır), push, Hazır.

- 2026-12-22 22:50–00:05 TR gece üretimi: reel ÜRETİLEMEDİ (0 mp4). Sebep: Claude in Chrome bağlantısı ilk gezinmede koptu ve ~60 dk boyunca geri gelmedi (list_connected_browsers boş). Yerleşik tarayıcıda AI Studio 'Kimliğinizi doğrulayın' (yeniden giriş) istiyor → şifre girilmedi, Neno sesi üretilemedi. Gemini yerleşik tarayıcıda oturum kapalı.
- Yapılan: 028 ve 029 için 9'ar görsel ChatGPT'de (yerleşik tarayıcı, oturum açık) üretildi, kontak sheet ile kontrol edildi (fes/bayrak/kan yok) → stok/gorsel/028, stok/gorsel/029 + hazır cfg.json; json durum=Ses bekliyor. Sheet slot 28–29=Hazırlanıyor (değişmedi).
- YÖNTEM NOTU (Downloads'sız aktarım): yerleşik tarayıcıda javascript_tool büyük dönüş değerini (≥400 KB) tool-results dosyasına yazıyor → görseli sayfada canvas ile 1080x1920 jpg dataURL'ye çevirip `IMGS[i]` döndür, dosyadan base64 çöz (dec.py). Aynı yol ses için de çalışır (XHR yakalama → wav/base64). Yani Chrome olmasa da AI Studio'da oturum açıksa üretim yapılabilir.
- Hazır stok: 014, 015, 016, 022, 023, 024, 025, 026, 027. Üst üste reel üretilemeyen gece sayısı: 2. Sıradaki gece: yalnız 028/029 Neno sesi (script json'da) → voice.wav → build_reel.py stok/gorsel/0XX/cfg.json → push → Hazır.
