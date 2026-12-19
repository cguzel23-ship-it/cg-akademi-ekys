"""Ağ gerektirmeyen CG Akademi yayın öncesi temel tutarlılık kontrolü."""
from pathlib import Path
import json, re, xml.etree.ElementTree as ET
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
def read(p): return (ROOT / p).read_text(encoding="utf-8")
def expect(ok, message):
    if not ok: raise SystemExit(message)

ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = [x.text for x in ET.fromstring(read("sitemap.xml")).findall("s:url/s:loc", ns)]
expect(len(urls) == len(set(urls)), "Sitemap: yinelenen URL")
for url in urls:
    path = urlsplit(url).path.lstrip("/")
    p = path + "index.html" if not path or path.endswith("/") else path
    expect((ROOT / p).exists(), f"Sitemap dosyası eksik: {p}")
    html = read(p)
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    expect(m and m.group(1) == url, f"Canonical uyuşmazlığı: {p}")
    og = re.search(r'<meta property="og:url" content="([^"]+)"', html)
    expect(not og or og.group(1) == url, f"OG URL uyuşmazlığı: {p}")
questions = json.loads(read("data/cikmis.json"))
expect(len(questions) == 245, "Geçmiş sınav soru derlemesi sayısı değişti")
denemeler = json.loads(read("data/denemeler.json"))["denemeler"]
expect(len(denemeler) == 3 and all(len(q) == 80 for q in denemeler.values()), "Ücretsiz deneme envanteri değişti")
home = read("index.html")
for key in ("ekys","dgs","ags","yks"):
    expect(f'data-sinav="{key}"' in home, f"Eksik sınav seçimi: {key}")
for page in ("magaza/index.html", "konu-anlatimi/index.html"):
    s = read(page)
    expect("61 konu testi (1.220 soru)" not in s and "95 konu testi (1900 soru)" not in s, f"Doğrulanmamış test sayısı: {page}")
videos = json.loads(read("data/videolar.json"))["videolar"]
year_ids = {v["t"][:4]: v["id"] for v in videos if v.get("c") == "cikmis"}
expected_years = {str(y) for y in range(2021, 2027)}
expect(set(year_ids) == expected_years, "Geçmiş sınav video envanteri değişti")
question_html = read("cikmis-sorular/index.html")
expect(all(video_id in question_html for video_id in year_ids.values()), "Video bağlantısı eksik")
print(f"OK: {len(urls)} sitemap URL, 245 derleme sorusu, 3 x 80 deneme, 4 sınav seçimi, 6 yıl video çözümü.")
