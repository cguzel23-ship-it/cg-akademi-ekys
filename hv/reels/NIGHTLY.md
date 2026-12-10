# Gece üretim planı (her gece 23:00 TR)

Hedef: her gece 4 reels üret. Yayın: günde 2 (09:00 + 17:00). Stok her gün +2 büyür; takvim (100 reels) yaklaşık 25 gecede biter.

## Sıra
Claude Sheet "Takvim (100 Reels)" (slug 8ef8a5da-cee1-4063-9a19-c41246013b7b): Durum=Bekliyor olan ilk 4 slot.
- 1. gece (10 Ara): slot 3–6 → konu 9 (Âşık Veysel, 11 Ara 17:00), 4 (Deli Dumrul, 12 Ara 09:00), 22 (12 Ara 17:00), 47 (13 Ara 09:00)

## Her reels için adımlar
1. Konular sayfasından kanca/hikâye/kavram/özet/yorum sorusu oku. ~110–130 kelimelik senaryo yaz: kanca → hikâye → kavram → ders → yorum sorusu → "Çünkü her şeyin bir hikâyesi var." Tarihî/bilimsel iddiaları WebSearch ile doğrula.
2. Ses: AI Studio TTS (Chrome sekmesi generate-speech), Neno sesi, stil öneki ile → indir → stage.
3. Görsel: AI Studio Nano Banana (gemini-2.5-flash-image), 9:16, 8–9 prompt; her 4 görselde yeni sohbet (yavaşlamasın). IDB 'gg' → TAR → JS click → stage. Kontak sheet ile kontrol (fes/kırmızı bayrak/kan yok, prompt'a uygun).
4. Müzik: konuya uygun /home/claude/hv/muzik/ (gemini_tema, pix2, pix3, pixabay_emotional_arabian).
5. Kurgu: tools/build_reel.py cfg.json (son kısım ses yükseltme ayarı standart — kullanıcı onayladı).
6. GitHub zdg hv/reels/ push → vidiq_video_upload (commit hash'li raw URL) → caption.txt yaz.
7. Yayın saati için send_later hatırlatma kur (uploadId + caption yolu ile). Sheet Durum=Hazır.

## Bitirince
- Sheet'i güncelle, kullanıcıya kısa özet (SendUserMessage).
- Ertesi gece 23:00 için yeni send_later kur (bu planı tekrar çalıştır).
- Chrome/PC kapalıysa: kullanıcıya haber ver, ertesi gece tekrar dene; stok yetiyorsa yayınlar aksamaz.
- Disk: geçici dosyaları sil (img/, _q*.mp4, staged tar'lar).
