# HİKÂYESİ VAR – DEVİR PAKETİ (15 Aralık 2026, 14:45 TR)

Bu dosyayı yeni Projenin bilgi alanına ekle. Yeni sohbet ilk iş bunu okusun, sonra GitHub'daki `hv/pipeline/DURUM.md`'ye baksın (güncel durum orada, en üstteki `>>> <<<` notu önceliklidir).

---

## 0. ACİL – ÖNCE BUNU OKU
**AI Studio'ya ücretli bir API anahtarı bağlanmış.** Otomasyon 15 Ara 03:25 UTC'de fark etti:
- Anahtar: `…FlZg` (Default Gemini Project, Tier 1). Aralık harcaması **₺721,67**, ön ödemeli bakiye bitti.
- Otomasyon bu anahtar bağlıyken AI Studio'da Run'a basmıyor. Bu yüzden ses ve görsel üretimi **durdu**.
- **Senin yapman gereken:** AI Studio → Run düğmesinin solundaki anahtar simgesi → "API key selected" yerine ücretsiz kullanıma dön (ya da anahtarı kaldır). İstersen Google Cloud Billing'de harcamayı kontrol et.
- Anahtar kalkınca otomasyon kendiliğinden devam eder.

---

## 1. Kim, ne, kurallar
- **Kullanıcı:** Cebrail. Türkçe, kısa yazar (yazım hataları olur), kısa ve net Türkçe cevap ister.
- **YouTube:** "Hikâyesi Var", kanal ID `UCCW6NPhhUUN45NIDNdMY1sA`, @herseyinhikayesivar.
  - Composio hesapları `youtube_rewish-viner` ve `youtube_jem-alea` → ikisi de bu kanal.
- **Instagram:** Hikâyesi Var, @herseyinhikayesivar (eski adı @zihindedektiffi).
  - vidIQ: platformAccountId `29345676311789586`.
  - Composio: `instagram_rectum-dosa`, ig_user_id `29524420767245903`.

**Kesin kurallar**
- Şifre, ödeme bilgisi, SMS kodu ASLA girilmez. Claude izin pencerelerini kullanıcı adına onaylamaz.
- Yayındaki videolar silinmez.
- Ücretli kredi harcanmaz (onay yoksa).
- CG Akademi / EKYS / CG Okulu / cgokulu'na dokunulmaz. cgokulu IG hesabına ASLA paylaşılmaz.
- Benim (Claude'un) geçici dosyaları dışında bir şey silmeden önce sorulur.
- "Dur" / "Bekle" = dur.
- Dosya yalnız istenince gönderilir.
- Görseller: fes yok, kırmızı bayrak yok, kan/şiddet yok, gerçek tanınır kişi yok, anakronizm yok (dönemine uygun).
- Reels'te kapanış cümlesi "Çünkü her şeyin bir hikâyesi var" müzikten yüksek olmalı.
- Kullanıcı bilgisayarı aynı anda kullanıyor → sessiz çalış (sekmelerde JS ile ses kapatılır, computer use yok).

---

## 2. Yayın düzeni
| Ne | Ne zaman | Nasıl |
|---|---|---|
| Hiciv Hikâyeleri uzun bölüm | Her gün **11:00 TR** | YouTube, playlist "Hiciv Hikâyeleri", AI/değiştirilmiş içerik = EVET, çocuklara özel = HAYIR |
| Aynı bölümün Short'u | Aynı gün **17:00 TR** | YouTube Short (make_short.py) |
| Instagram Reels (stok) | Her gün **09:00 TR** | Sheet sırasına göre 1 reel |
| Instagram Hiciv Short | Her gün **17:00 TR** | SHORTS.json'daki günün kaydı |

---

## 3. YouTube – zamanlanmış bölümler (hepsi yüklendi)
| Tarih | Bölüm | Uzun | Short |
|---|---|---|---|
| 14 Ara | B8 Namık Kemal – Hırrenâme | https://youtu.be/O7PDy6d6gxM | https://youtu.be/Un0hWWDJ6XQ |
| 15 Ara | B9 Şair Eşref | https://youtu.be/Dz-4Q6dJUYI | https://youtu.be/PbzcArhkF98 |
| 16 Ara | B10 Mehmet Âkif – İstibdat | https://youtu.be/PlByB5HHW24 | https://youtu.be/GrTZ7eLMtBE |
| 17 Ara | B11 Direktör Âli Bey | https://youtu.be/hlv63Z73gYk | https://youtu.be/Z_U4aFW7LAA |
| 18 Ara | B12 Gogol – Müfettiş | https://youtu.be/7RSaN0P3Zjo | https://youtu.be/dCc5uwen73o |
| 19 Ara | B13 Orwell – Hayvan Çiftliği | https://youtu.be/Ls9dqZ8zSCc | https://youtu.be/Xqc2Qwv7uyU |
| 20 Ara | B14 Swift – Mütevazı Bir Öneri | https://youtu.be/eTF3CSh9Qes | https://youtu.be/wZElWQfMkTQ |
| 21 Ara | B15 Hüseyin Rahmi – Kuyruklu Yıldız | https://youtu.be/SAoprNbkkNY | https://youtu.be/eXAF-p8d0ds |
| 22 Ara | B16 Ziya Paşa – Rüya | https://youtu.be/lLVjX3f6bBg | https://youtu.be/teBihzqY-ws |
| 23 Ara | B17 Tevfik Fikret – Doksan Beşe Doğru | https://youtu.be/M2Xq8XZ3f3U | https://youtu.be/iW0QfmyFffA |
| 24 Ara | B18 Molière – Cimri | https://youtu.be/pQ2nLGbviBQ | https://youtu.be/ADlIJtfsLeM |

**Yapımdaki bölümler**
- **B19 Voltaire – Candide (25 Ara), klasör `hv/b46`:**
  - Hazır: görseller 107/107, kapak, açıklama taslağı, kurgu scriptleri.
  - **Eksik: SES** (15 parça). Ücretli anahtar yüzünden bekliyor.
- **B20 Erasmus – Deliliğe Övgü (26 Ara), klasör `hv/b47`:**
  - Görseller: 000–075 hazır.
  - Eksik: 076–118 ve 036 (anakronizm, yeniden üretilecek). Ses de eksik.
  - ChatGPT görsel limiti 16 Ara 02:59 TR'de yenilenir.

**Takvimin devamı** (senaryoların çoğu hazır, ayrıntı OTOMASYON.md'de):
| Tarih | Eser | Klasör |
|---|---|---|
| 27 Ara | Cervantes – Don Kişot | b48 |
| 28 Ara | Aristofanes – Bulutlar | b49 |
| 29 Ara | Lukianos – Gerçek Bir Hikâye | b50 |
| 30 Ara | Mark Twain – Hadleyburg | b51 |
| 31 Ara | Bierce – Şeytanın Sözlüğü | b52 |
| 1 Oca | Montesquieu – İran Mektupları | – |
| 2 Oca | Butler – Erewhon | – |
| 3 Oca | Saltıkov-Şçedrin – Bir Kentin Tarihi | – |
| 4 Oca | Anatole France – Penguenler Adası | – |
| 5 Oca | Hašek – Şvayk | – |
| 6 Oca | Bulgakov – Köpek Kalbi | – |
| 7 Oca | İlf-Petrov – On İki Sandalye | – |
| 8 Oca | Rabelais | – |
| 9 Oca | Juvenalis | – |
| 10 Oca | Ömer Seyfettin – Efruz Bey | – |
| 11 Oca | Çehov – Bukalemun | – |

12 Ocak'tan sonra telifsiz yeni eser seçilecek (yazarı 70+ yıl önce ölmüş).

---

## 4. Instagram
- **Paylaşılan reels:**
  - 004 Deli Dumrul: https://www.instagram.com/reel/Dg14qGfS3-U/
  - 003 Âşık Veysel: https://www.instagram.com/reel/Dg4M7gIOr_U/
  - 005 İbn Sînâ: https://www.instagram.com/reel/Dg60PnYBRKE/
  - 006 Kız Kulesi: https://www.instagram.com/reel/Dg9WSqFq1ja/
- **Stokta hazır:** 007 Mimar Sinan, 008 Emir Sultan, 009 Beethoven – Ölümsüz Sevgili, 010 Cibran – May Ziyade.
- Sıradaki gece slotları Sheet "Takvim (100 Reels)" (Claude Sheet) sırasına göre.
- **Hiciv Short IG:**
  - B8 paylaşıldı: https://www.instagram.com/reel/Dg7on0WwIv_/
  - Sonrakiler her gün 17:00'de SHORTS.json'dan.
- **Kullanıcının yapacağı:** Instagram biyografi bağlantısını https://www.youtube.com/@herseyinhikayesivar yap (uygulamadan).

---

## 5. Otomasyon (zamanlanmış görevler)
| Görev | ID | Saat (TR) | Nerede |
|---|---|---|---|
| Hiciv üretim (:10) – Downloads | trig_01X1Bub8DsetcUSk9To9cnfc | her saat :10 | Bilgisayar (Downloads bağlı) |
| Hiciv üretim (:40) – Downloads | trig_01F8KXbkJu6ZmTCfh2Tem3RF | her saat :40 | Bilgisayar |
| Reels gece üretimi (2 adet) – Downloads | trig_01Ejosg1jq7FzundmEVgtHDf | 22:50 | Bilgisayar |
| Reels sabah paylaşımı | trig_018rsHzsiw3VrSr5JfKK5AN6 | 09:00 | Bulut |
| Instagram Hiciv Short | trig_01DWZTQrmUj6dRtDANCiUdEt | 17:00 | Bulut |

Kapalı (eski) görevler: trig_01BEpxgZE7tKn4JmkgvYNPKt, trig_01U29P7uwgGzzvDm9Cwm8dgH, trig_01KDjD63EXEiYs8PVzpoxE17, trig_01F9hzDqcwptuxWVLdm2kDLm.

**Çalışma koşulları:**
- Bilgisayar açık olmalı. Uyku: Ayarlar → Sistem → Güç → Uyku: **Hiçbir zaman**.
- Chrome açık olmalı ("Browser 2" / deviceId `5645c9f8-380f-4e3b-b6ae-8f33cd8ead42`; listede bazen "Browser 1" adıyla görünüyor).
- C:\Users\cguze\Downloads görevlere bağlı.

**Görevlerin uyduğu kurallar:**
- Kullanıcıya hiçbir şey sormaz.
- 22:45–01:00 TR arası Hiciv görevleri tarayıcıya dokunmaz (reels saati).
- En yakın tarihli bölümü önce bitirir.
- Yüklenmemiş senaryo sınırı 5'tir.
- Kota dolunca ilerlemeyi kaydedip çıkar.

---

## 6. Teknik altyapı
**Merkez:** GitHub `cguzel23-ship-it/cg-akademi-ekys`, branch **`zd-gorseller`**.
- `hv/pipeline/OTOMASYON.md`: Hiciv runbook'u (kurallar + takvim + adımlar)
- `hv/pipeline/DURUM.md`: canlı durum (en üst `>>> <<<` notu)
- `hv/pipeline/LOCK`: 75 dakikalık kilit
- `hv/pipeline/SHORTS.json`: Short kayıtları (tarih, bölüm, ytShort, uzun, mp4, caption, ig)
- `hv/pipeline/make_short.py`, `asr3.py`, `cgpt_img.js` (ChatGPT görsel döngüsü), `tts_cap.js`, `tts_defs.js`, `thumb.py`, `shots.py`, `mkchunks.py`
- `hv/bNN/`: her bölümün senaryosu, chunks.json, prompts.json, aud/, img/, ed/ (kurgu scriptleri), thumb.jpg, desc
- `hv/reelsauto/`: REELS_OTOMASYON.md (GECE ÜRETİM / SABAH YAYIN), NIGHTLY.md, build_reel.py, muzik/, stok/ (NNN.json/.mp4/_caption.txt, DURUM.md)
- `hv/brand/HV_jenerik_dikey.mp4`: dikey jenerik

**Üretim zinciri (Hiciv):**
1. **Senaryo:** ChatGPT, sabit sohbet "Konsept önerileri ve tasarım" (https://chatgpt.com/c/6b0bdb58-11f0-83eb-a933-1e827adb9eeb). Claude dizeleri ve olguları doğrular, düzeltir.
2. **Ses:** AI Studio generate-speech, ses "Zali" (varsayılan "Fola" gelebilir, değiştir), model gemini-3.8-flash-tts.
3. **Görseller:** AI Studio Nano Banana modelleri, 16:9. Kota dolunca ChatGPT'de yeni sohbet: "Create exactly one image, landscape 16:9…, no fez, no turban" + dönem eki.
4. **Hizalama:** asr3.py + ed/align.py → words.json.
5. **Kurgu:** plan → audio → subs → shots_sub → render_all.sh (crf 23) → final.sh.
6. **Kapak:** thumb.jpg.
7. **Yükleme:** dosya ~95 MB parçalar halinde ayrı bir branch'e push edilir → Composio workbench'te birleştirilir → `YOUTUBE_MULTIPART_UPLOAD_VIDEO` (youtube_rewish-viner, private).
8. **Studio ayarları:** zamanlama 11:00 (saat açılır listeden seçilir), kapak, playlist, AI = evet, çocuklara özel = hayır.
9. **Short:** make_short.py (38–58 sn, 1080x1920, kendi altyazısı, dikey jenerik) → Studio'da 17:00 → SHORTS.json'a kayıt.

**Reels zinciri:** senaryo (doğrulanmış) → AI Studio ses "Neno" → 9:16 görseller → `build_reel.py cfg.json` (speed 1.08, tag "BU DUYGUNUN BİR ADI VAR", hookn 2, mvol 0.3) → stok'a push → Sheet Durum = Hazır.

**Bilinen sorunlar / çözümler:**
- **vidIQ kredisi BİTTİ (1 kaldı):** update_video ve thumbnail (5 kredi) kullanılmaz.
  - Zamanlama ve kapak Studio'dan (tarayıcı) ya da Composio YOUTUBE_UPDATE_THUMBNAIL ile yapılır.
  - vidiq_video_upload ve instagram_publish_reel ücretsiz, çalışıyor.
  - IG yedeği: Composio INSTAGRAM_POST_IG_USER_MEDIA → _PUBLISH (GitHub raw URL kabul ediyor).
  - Kredi yükleme: https://app.vidiq.com/upgrade/mcp/claude
- **YouTube Data API kotası** sık doluyor (08:00 UTC sıfırlanır). Yorum okuma API'si 403 veriyor → yorumlar Studio'dan okunup yanıtlanıyor.
- **ChatGPT:** günlük görsel limiti var (~02:59 TR yenilenir). "Plus plan yenilenemedi" uyarısı görüldü; ödeme girilmedi.
- **Bilgisayar uykuya geçince** her şey durur. 12–13 Ara ve 14 Ara sabahı yaşandı.

---

## 7. Kullanıcıyı bekleyen işler
1. **AI Studio ücretli anahtarını kaldır** (Bölüm 0). En acil iş, üretim bunu bekliyor.
2. Bilgisayarın uyku ayarını "Hiçbir zaman" yap; Chrome açık kalsın.
3. Instagram biyografi bağlantısını güncelle.
4. İstersen vidIQ kredisi yükle (şart değil, yedek yollar çalışıyor).
5. Daha önce cevaplanmayan seçenekler: teaser, end screen, sabit yorum. Podcast için Spotify for Creators girişi.

---

## 8. Yeni projede ilk mesaj için öneri
> "DEVIR_PAKETI.md'yi oku. Sonra GitHub cguzel23-ship-it/cg-akademi-ekys, branch zd-gorseller, hv/pipeline/DURUM.md'deki en üst notu oku ve bana 3 satır durum ver."
