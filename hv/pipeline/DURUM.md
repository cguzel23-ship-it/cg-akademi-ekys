# Durum
- Bölüm: 8 Namık Kemal – Hırrenâme (14 Ara 11:00)
- Adım: senaryo hazır (hv/b35/Hiciv8_NamikKemal_senaryo.md); chunks.json hazır (17 parça); görsel listesi hazır (hv/b35/shots.py + prompts.json, 139 sahne, anchor'lar senaryoda sırayla doğrulandı) → sıradaki: ses (AI Studio TTS), sonra hizalama, görseller.
- Tarayıcı: select_browser deviceId 5645c9f8-380f-4e3b-b6ae-8f33cd8ead42 çalıştı (listede adı artık "Browser 1"). AI Studio oturumu açık; TTS ilk parça başarıyla üretildi (1:19).
- AI Studio ses ayarı: Speaker1=Zali, Speaker2=Neno (tts_defs.js'teki 'Storyteller 1/Istanbul' sesi ücretsiz listede yok → Neno kullanıldı). tts_defs.js javascript_tool ile doğrudan yapıştırılarak yüklenir (sayfada eval Trusted Types engelli; CHS raw.githubusercontent'tan fetch edilebiliyor).
- bekliyor: dosya aktarımı — bilgisayarda bağlı klasör yok (get_device_info connectedFolders boş), indirilen wav/görseller buluta alınamıyor. GitHub web'de oturum kapalı (upload yok). javascript_tool izole dünyada çalıştığı için sayfanın ses verisi yakalanamadı. Çözüm: kullanıcının İndirilenler klasörünü bu göreve bağlaması gerekiyor. En erken: sonraki çalışma.
- Sorun sayacı (indirme klasörü bağlı değil): 1 — 2026-12-11 10:15 UTC
