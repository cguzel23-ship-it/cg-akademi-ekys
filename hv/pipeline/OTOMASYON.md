# Hiciv Hikâyeleri – Otomatik bölüm üretimi (runbook)

Kullanıcı: Cebrail. Türkçe, kısa yaz. "Dur"/"Bekle" = dur.
Kanal: Hikâyesi Var (UCCW6NPhhUUN45NIDNdMY1sA). Bu dosya ve scriptler: repo cguzel23-ship-it/cg-akademi-ekys, branch zd-gorseller, klasör hv/pipeline (örnek tamamlanmış bölüm: bolum34 = Tevfik Fikret Hân-ı Yağma).

## Kesin kurallar
- INSTAGRAM (17 Ara, kullanıcı): YouTube Short'ları Instagram'a PAYLAŞILMAZ (izlenmiyor). 17:00 IG Short görevi kapatıldı. Instagram'da yalnız kendi reels serimiz (09:00, hv/reelsauto) sürer. SHORTS.json yalnız YouTube kaydı içindir.
- GÖRSEL KAYNAĞI (16 Ara, kullanıcı: "Gemini"): gemini.google.com (Pro hesap) görsel için kullanılabilir; hv/pipeline/gemini_img.js. Kalite iyi, görünür filigran yok. Sıra: AI Studio kotası → Gemini → ChatGPT. Gemini ses üretmez; ses yine AI Studio (Zali).
- SHORT KURALI (15 Ara, kullanıcı onayı): Short en fazla ~50 sn, TAM DİKEY (9:16 kırpma), sonda jenerik YOK. make_short.py bu kurala göre güncellendi (jenerik argümanı yok sayılır). Eski uzun/yatay-bantlı Short'lar 16–24 Ara için yenileriyle değiştirildi, eskiler Gizli.
- vidIQ KREDİSİ BİTTİ (14 Ara): vidiq_update_video / update_video_thumbnail / user_videos KULLANMA (5 kredi). Zamanlama ve kapağı YouTube Studio'da tarayıcıdan yap: video düzenleme sayfası → Görünürlük → Planla (tarih + saat 11:00 / Short 17:00) → Kaydet; kapak: 'Küçük resim' → dosya yükle (file_upload). Instagram için vidiq_video_upload ve vidiq_instagram_publish_reel ücretsiz, kullanılabilir.
- SENARYO SINIRI: Yazılmış ama yüklenmemiş senaryo en fazla 5 bölüm olabilir. Sınır doluysa yeni senaryo YAZMA; bekleyen bölümlerin ses/görsel/kurgu/yükleme işine dön, yapılacak iş yoksa çık.
- KLASÖR: Görev oturumuna C:\Users\cguze\Downloads bağlı gelir (get_device_info connectedFolders). Ses/görselleri oradan device_stage_files ile al.
- GÖRSEL YEDEĞİ: AI Studio'da tüm modellerin kotası dolarsa ChatGPT'de (chatgpt.com, YENİ sohbet; Konsept sohbetini kullanma) görsel üret: prompt başına 1 görsel, oran belirt (Hiciv 16:9 / Reels 9:16), 5 görselde bir yeni sohbet. İndir: görselin src'sini fetch(credentials:'include') + <a download> ile Downloads'a. ChatGPT de limit verirse bekle/çık.
- ÖNCELİK: Yayın tarihi en yakın bölümü BİTİR (yükle+zamanla), sonra diğerine geç. Başka bölümün ses/senaryosuna ancak en yakın bölüm kotaya takılıp beklerken geç. Şu an: önce B8 Namık Kemal (14 Ara) → görseller, kurgu, yükleme.
- SESSİZ ÇALIŞ: Kullanıcı bilgisayarı aynı anda kullanıyor. AI Studio / YouTube / ChatGPT sekmesini açar açmaz (ve her sayfa yenilemesinden sonra) JS ile sesi kapat: `const m=e=>{e.muted=true;e.volume=0};document.querySelectorAll('audio,video').forEach(m);new MutationObserver(()=>document.querySelectorAll('audio,video').forEach(m)).observe(document,{subtree:true,childList:true});HTMLMediaElement.prototype.play=function(){this.muted=true;this.volume=0;return Promise.resolve()};` Ses dosyasını oynatarak dinleme; kontrolü indirilen dosyada ASR ile yap. Fare/klavyeyi ele geçiren bilgisayar kontrolü (computer use) KULLANMA; yalnız Claude in Chrome sekmeleri.
- TARAYICI: Kullanıcı seçti → Claude in Chrome "Browser 2" (deviceId 5645c9f8-380f-4e3b-b6ae-8f33cd8ead42). Tarayıcı aracı 'birden fazla tarayıcı bağlı' derse ilk iş select_browser ile bu deviceId'yi seç; kullanıcıya sorma.
- KULLANICIYA HİÇBİR ŞEY SORMA. Her kararı kendin ver (ChatGPT'ye danışabilirsin). Bilgisayar açıksa üret; ulaşılamıyorsa sessizce çık, sonraki çalışma dener.
- Oturum kapalı/şifre isteniyorsa: giriş yapma, o adımı atla, yapılabilen başka işi yap, DURUM.md'ye yaz, çık. Aynı sorun 6 çalışma üst üste sürerse kullanıcıya yalnız bir kez bir satır bilgi ver (soru değil).
- Şifre, ödeme, SMS kodu girme. Yayındaki videoları silme. CG Akademi/EKYS/cgokulu'na dokunma.
- Ücretli kredi harcama yok (AI Studio ücretsiz kotası kullanılır). Kota biterse dur, kullanıcıya yaz.
- Görsel: fes yok, kırmızı bayrak yok, kan/şiddet yok, gerçek tanınır kişi yok; dönemine uygun (anakronizm olursa sil).
- Yayın: her gün 11:00 TR (publishAt T08:00:00Z), playlist "Hiciv Hikâyeleri", değiştirilmiş/AI içerik = EVET, çocuklara özel = HAYIR.
- Telifli eserler çıkarıldı. Takvim aşağıda.

## Takvim (yayın günü → eser)
14 Ara Namık Kemal – Hırrenâme (senaryo hazır: hv/b35/Hiciv8_NamikKemal_senaryo.md)
15 Ara Şair Eşref – Şah ve Padişah
16 Ara Mehmet Âkif – İstibdat
17 Ara Direktör Âli Bey – Lehçetü'l-Hakâyık
18 Ara Gogol – Müfettiş
19 Ara Orwell – Hayvan Çiftliği
20 Ara Swift – Mütevazı Bir Öneri
21 Ara Hüseyin Rahmi – Kuyruklu Yıldız Altında Bir İzdivaç
22 Ara Ziya Paşa – Rüya
23 Ara Tevfik Fikret – Doksan Beşe Doğru
24 Ara Molière – Cimri (L'Avare, 1668)
25 Ara Voltaire – Candide (1759) (senaryo hazır: hv/b46)
26 Ara Erasmus – Deliliğe Övgü (Moriae Encomium, 1511) (senaryo hazır: hv/b47)
27 Ara Cervantes – Don Kişot (1605) (senaryo: hv/b48)
28 Ara Aristofanes – Bulutlar (MÖ 423) (senaryo hazır: hv/b49)
29 Ara Lukianos – Gerçek Bir Hikâye (2. yy) (senaryo hazır: hv/b50)
30 Ara Mark Twain – Hadleyburg'u Yozlaştıran Adam (1899) (senaryo hazır: hv/b51)
31 Ara Ambrose Bierce – Şeytanın Sözlüğü (1906/1911) (senaryo: hv/b52)
1 Oca Montesquieu – İran Mektupları (Lettres persanes, 1721) (senaryo: hv/b53)
2 Oca Samuel Butler – Erewhon (1872) (senaryo: hv/b54)
3 Oca Saltıkov-Şçedrin – Bir Kentin Tarihi (1870) (senaryo: hv/b55)
4 Oca Anatole France – Penguenler Adası (L'Île des Pingouins, 1908) (senaryo: hv/b56)
5 Oca Jaroslav Hašek – Aslan Asker Şvayk (1921–1923) (senaryo: hv/b57)
6 Oca Mihail Bulgakov – Köpek Kalbi (Sobaçye serdtse, 1925; yazar ö. 1940) (senaryo: hv/b58)
7 Oca İlf ve Petrov – On İki Sandalye (1928; Ilf ö. 1937, Petrov ö. 1942) (senaryo: hv/b59)
8 Oca François Rabelais – Gargantua ve Pantagruel (1532–1564) (senaryo: hv/b60)
9 Oca Juvenalis – Hicivler (Saturae, 2. yy başı) (senaryo: hv/b61)
10 Oca Ömer Seyfettin – Efruz Bey (1919; yazar ö. 1920) (senaryo: hv/b62)
11 Oca Anton Çehov – Bukalemun (Хамелеон, 1884; yazar ö. 1904)
12+ Oca: boş → ChatGPT'den telifsiz hiciv eseri seç, takvime ekle, devam et.

## Sürekli üretim modu (kullanıcı isteği: 7/24)
Görev her saat çalışır. Amaç: durmadan bölüm üretmek, YouTube'a yükleyip sıradaki boş güne 11:00'e zamanlamak.
1. **Kilit:** hv/pipeline/LOCK dosyasını oku (git pull). İçindeki zaman 75 dakikadan yeniyse başka bir çalışma sürüyor → hiçbir şey yapmadan çık. Değilse LOCK'a şimdiki UTC zamanı yazıp push et; çalışırken en geç 30 dakikada bir yenile. Bitince/çıkarken sil.
2. **Hangi bölüm:** hv/pipeline/DURUM.md'yi oku. Yarım kalan bölüm varsa kaldığı adımdan devam et. Yoksa takvimde YouTube'a henüz yüklenmemiş ilk eseri al (vidiq_user_videos ile kontrol et). Takvim bittiyse ChatGPT'den (Konsept sohbeti) telifsiz (yazarı 70+ yıl önce ölmüş) yeni bir hiciv eseri iste, takvime ekle ve devam et; kendin karar ver.
3. **Yayın tarihi:** YouTube'da Hiciv Hikâyeleri için zamanlanmış/yayınlanmış en son günün ertesi, 11:00 TR.
4. **İlerlemeyi kaydet:** Her adımdan sonra (senaryo, ses, hizalama, her 10 görsel, render, yükleme) çıktıları hv/bN/ altına (ses flac, görseller jpg) push et ve DURUM.md'ye "bölüm, adım, son görsel no" yaz. Yeni oturum buradan devam eder.
5. **Kota dolunca:** Görsel/TTS kotası tüm modellerde biterse veya YouTube yükleme kotası (429) dolarsa: ilerlemeyi kaydet, DURUM.md'ye "bekliyor: <neden>, en erken: <saat>" yaz, LOCK'u sil, çık. Sonraki saatlik çalışma tekrar dener. Ücretli krediye ASLA geçme.
6. **Gece reels:** 22:45–01:00 TR arası tarayıcıyı kullanma (reels üretimi); o saatte yalnız tarayıcısız işleri (render, hizalama) yap.
7. Bölüm biter bitmez sıradakine geç (aynı çalışmada zaman varsa).

## Adımlar
1. **Senaryo (ChatGPT):** Chrome'da chatgpt.com sabitlenmiş sohbet "Konsept önerileri ve tasarım" (https://chatgpt.com/c/6b0bdb58-11f0-83eb-a933-1e827adb9eeb). Composer `.ProseMirror` (execCommand insertText) → "Gönder". İste: Z (Zali) / N (Neno) diyaloğu, 3.000–3.300 kelime; eserden orijinal alıntılar + kaynak; 1–2 psikoloji bağlantısı (yıl, araştırmacı); kapanış: öğüt → izleyiciye soru → "Gelecek bölümde …" (takvimdeki sonraki eser) → "Çünkü her şeyin bir hikâyesi var."; başlık + kapak metni + kaynaklar. Yanıt "Yazma" kanvasında: main.innerText'i promptun son satırından sonra kes, txt indir, stage et.
2. **Düzenleme (Claude):** Her alıntıyı, tarihi, rakamı WebSearch ile doğrula. Doğrulanamayan şiir/alıntıyı çıkar ya da kaynakta geçen gerçek metinle değiştir; uydurma olay özetini sil. "Geçen bölüm" ifadelerini takvime göre düzelt. Soruların varsa yalnız aynı ChatGPT sohbetinde sor. Kaydet: `HicivN_<Şair>_senaryo.md`.
3. **Ses:** mkchunks.py → chunks.json (Z ile başla, konuşmacı sırası). AI Studio generate-speech, çok konuşmacılı: Speaker1=Zali, Speaker2=Neno; tts_defs.js (fillTTS/startChunk/waitNew/dlAud). aud_0..N.wav.
4. **Hizalama:** asr3.py (sherpa-onnx whisper base, modeli /tmp/sherpa-onnx-whisper-base'e indir) → ed/align.py → ed/words.json.
5. **Görseller:** shots.py kalıbıyla ~90 (anchor, prompt) + ST stil eki → prompts.json → GitHub'a push → AI Studio'da inj.js (her görsel yeni sohbet, 16:9, model sırası Nano Banana 2 → 2.1 → 3; kota dolunca sonrakine geç; 43 sn JS çağrılarıyla sekmeyi aktif tut). İndir, stage et, img_000.. adlandır, gözle kontrol et.
6. **Kurgu:** ed/plan.py (kartlar, şiir blokları, müzik), subs.py, audio.py, render_all.sh, final.sh (setsar=1, crf 23). Kontrol: ffmpeg decode hatasız, ilk/son kelime doğru, 12 karelik grid.
7. **Kapak:** thumb.py (3 satır büyük metin + bir görsel).
8. **Yükleme:** Önce Composio YOUTUBE_MULTIPART_UPLOAD_VIDEO; 429 kota → Studio yükleme sayfasında sayfa JS'i GitHub raw parçalarından File oluşturur, DataTransfer ile input[type=file]'a verir. Sonra vidiq_update_video (başlık "… | Hiciv Hikâyeleri", açıklama+bölümler+etiketler, publishAt) + vidiq_update_video_thumbnail. Studio düzenleme: #toggle-button → [name=VIDEO_HAS_ALTERED_CONTENT_YES]; playlist "Hiciv Hikâyeleri" → Bitti → #save.
8b. **Shorts (her bölüm, ZORUNLU):** Uzun video yüklendikten hemen sonra: `python3 hv/pipeline/make_short.py final.mp4 ed/words.json short.mp4 "<Şair> · <Eser>" jen_dikey.mp4` (jen_dikey = GitHub zd-gorseller hv/brand/HV_jenerik_dikey.mp4). Açılış kancasından 38–58 sn'lik dikey kesit + büyük altyazı + dikey jenerik üretir. Kareleri kontrol et. Composio YOUTUBE_MULTIPART_UPLOAD_VIDEO (youtube_rewish-viner), başlık "<kanca> : <Şair> #shorts", açıklamada uzun videonun linki + soru + "Çünkü her şeyin bir hikâyesi var." + #shorts; privacy private → vidiq_update_video publishAt = uzun videonun yayın günü 17:00 TR (14:00Z). Short mp4'ünü GitHub'a push et (commit hash'li raw URL) ve hv/pipeline/SHORTS.json'a ekle: {tarih (uzun videonun yayın günü), bolum, ytShort, uzun, mp4, caption (kanca + soru + "Tam bölüm YouTube'da: Hikâyesi Var (profildeki bağlantı)" + kapanış + 5 hashtag), ig:""}. Instagram paylaşımını 17:00 görevi yapar (kullanıcı: IG'de günde 2 → 09:00 takvim reeli + 17:00 Hiciv Short'u).
9. **Podcast:** mp3 (ses) + kapak hazırla; Spotify'a kullanıcı giriş yapınca yüklenir.
10. **Bitiş:** SendUserMessage ile 2–3 satır: bölüm, video linki, yayın saati, varsa sorun. Dosya gönderme.

## Notlar
- Akşam 23:00'te reels üretimi aynı tarayıcıyı kullanır; ondan önce bitir ya da çakışırsa reels'e öncelik ver.
- Disk küçükse aud wav'larını flac'a çevir, render segmentlerini işin bitince sil.
