# Hikâyesi Var – Sabit Üretim Kimliği (29 Kas 2026)

Her bölümde, Shorts'ta ve Reels'te bu değerler değişmez. Değişiklik ancak Cebrail onaylarsa yapılır.

## SES
- Yer: Google AI Studio → aistudio.google.com/generate-speech
- Model: gemini-3.8-flash-tts
- Format: **kadın-erkek karşılıklı diyalog** (29 Kas 2026 seçimi)
- Speaker 1 = **Zali** (kadın; Cleo yerine seçildi) – hikâyeyi anlatır, duyguyu taşır
  Stil (birebir): "Warm, intimate storyteller. Soft, emotional, like telling a secret to a close friend. Natural Turkish pacing with gentle pauses."
- Speaker 2 = **Neno** (erkek) – izleyicinin sorusunu sorar, itiraz eder, yorumlar
  Stil (birebir): "Calm, thoughtful male voice. Curious and reflective, sincere, warm. Natural Turkish pacing."
- Riko bu kanalda kullanılmaz.
- Ses seçerken: Speaker settings → arama kutusuna adı yaz (Zali / Neno). Blok sağındaki X bloğu siler, dikkat.
- Parça uzunluğu: en fazla 250 kelime; parçalar arası 1 sn sessizlik
- Hız: uzun video (4–5 dk) atempo 1.00, doğal hız · Shorts/Reels atempo 1.20 + boşluk kısaltma (ffmpeg: silenceremove=stop_periods=-1:stop_duration=0.35:stop_silence=0.25:stop_threshold=-40dB,atempo=1.20)
- Çıkış: 24 kHz mono wav → kurguda -14 LUFS (loudnorm)
- Müzik: telifsiz enstrümantal (ney / piyano / ud), konuşmanın altında, uzun video 0.14 · Shorts 0.28

## GÖRSEL
- Üretici: ChatGPT (yedek: Gemini) · her bölümde aynı
- Stil eki (her promptun sonuna birebir):
  "photorealistic cinematic film still, warm amber, burgundy, navy and old gold palette, soft film grain, natural expressions, single full-frame image (never a collage), no text, no watermark, no logo"
- Oran: uzun video 16:9 · Shorts/Reels 9:16
- Karakterler: her bölümde karakter kartı yazılır, o bölümün tüm promptlarında birebir tekrarlanır
- Hareket: Ken Burns (yavaş yaklaşma/pan), 0,4 sn yumuşak geçiş

## YAZI VE MARKA
- Font: Lora (başlık krem #F3E9D7, vurgu altın #C9A45C, italik)
- Altyazı: ortada, 2–4 kelimelik bloklar, krem; vurgu kelimesi altın
- Kapak: tek yüz/figür + 3–4 kelime Lora, koyu zemin
- Logo/profil: HV_profil_final.jpg · banner: HV_banner_final.jpg

## KALIP
- Açılış: izleyicinin kendi hayatından bir soru (ilk 5 sn)
- Kapanış (her video, uzun + Shorts/Reels, 29 Kas 2026 kuralı):
  1) ÖĞÜT: hikâyeden çıkan 1–2 cümlelik net ders (öğüt ver, sadece soru bırakma)
  2) SORU: izleyiciyi yoruma çağıran soru
  3) İMZA: "Çünkü her şeyin bir hikâyesi var."
- Instagram/YouTube açıklamasında da öğüt satırı yer alır.

## YAYIN
- YouTube: Studio'dan yükle; "değiştirilmiş/sentetik içerik" = Evet; çocuklara özel değil.
- Instagram Reels: Composio (hesap instagram_rectum-dosa, ig_user_id 29524420767245903). Video URL: GitHub raw (zd-gorseller/hv/). Hashtag'ler düz "#" ile (asla %23 değil).
- Reels yayınlanınca instagram.com'da ⋯ > Düzenle > "AI etiketi ekle" açık (gerçekçi YZ görüntü kuralı).

## YAYIN PLANI (29 Kas 2026'dan itibaren)
- Her bölüm = 1 uzun video + ondan türeyen Shorts/Reels. Önce uzun video yayınlanır (veya aynı gün), Shorts ona bağlanır.
- Shorts/Reels: 25–30 sn (ort. izlenme ~11 sn çıktı), ilk 3 sn soru, sonda "Tamamı kanalda" çağrısı.
- Shorts açıklamasının 3. paragrafı: "▶ Hikâyenin tamamı (süre): <uzun video linki>". Uzun videoya bağlı video (related video) Studio'da seçilir.
- Instagram Reel açıklaması: "Tamamı YouTube'da: @herseyinhikayesivar".
- Yükleme sonrası ZORUNLU kontrol: YouTube API ile privacyStatus=public mi, Instagram'da permalink açılıyor mu. Kontrol etmeden "yayında" deme.
- Günlük: sabah Short/Reel (Gemini canlı video), akşam Short/Reel (foto animasyon); haftada 1 uzun bölüm.
- Instagram ad/kullanıcı adı değişikliği: Meta Verified 11 Ara'da bitince.
