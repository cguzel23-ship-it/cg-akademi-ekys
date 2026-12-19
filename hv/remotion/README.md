# Remotion şablonu (Hikâyesi Var)
Kurulum (sandbox): `npm i remotion @remotion/cli @remotion/renderer react react-dom`
Render (remotion.media erişilemez; yerel headless Chrome kullan):
`npx remotion render src/index.ts Timeline out/timeline.mp4 --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`
- Timeline.tsx: 1920x1080, 6 sn, olay zaman çizelgesi (yıl + başlık + alt satır), koyu kahve/altın tema.
- Kullanım: uzun isyan videolarına ara sahne (harita/zaman çizelgesi) olarak ffmpeg ile eklenir.
- auto-editor 31.x pip ile kurulu olabilir (sessiz kısım kesme).
