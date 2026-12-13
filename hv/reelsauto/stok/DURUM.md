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
