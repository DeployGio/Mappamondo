"""Globo più bello (Gio 15/12 "le mappe sembrano fatte male"): texture vera NASA Blue Marble (pubblico dominio,
NASA Visible Earth, "Blue Marble: Next Generation" con batimetria) al posto del rilievo Natural Earth in Mercatore
(che era sfocato da vicino e aveva aloni ai poli). Gira su Actions (workflow "Texture globo"): scarica, ridimensiona
a 8192x4096, ritocca colori e salva video/public/globe.jpg."""
import io, sys
from pathlib import Path
import requests
from PIL import Image, ImageEnhance

Image.MAX_IMAGE_PIXELS = None
OUT = Path(__file__).resolve().parent.parent / "video" / "public" / "globe.jpg"
URLS = [
    "https://eoimages.gsfc.nasa.gov/images/imagerecords/73000/73909/world.topo.bathy.200412.3x21600x10800.jpg",
    "https://eoimages.gsfc.nasa.gov/images/imagerecords/73000/73909/world.topo.bathy.200412.3x5400x2700.jpg",
    "https://eoimages.gsfc.nasa.gov/images/imagerecords/74000/74218/world.200412.3x5400x2700.jpg",
]
W = int(sys.argv[1]) if len(sys.argv) > 1 else 8192
for u in URLS:
    try:
        r = requests.get(u, timeout=300, headers={"User-Agent": "mappamondo-shorts-bot/1.0"})
        print(u, r.status_code, len(r.content))
        if r.status_code != 200 or len(r.content) < 1_000_000:
            continue
        im = Image.open(io.BytesIO(r.content)).convert("RGB")
        break
    except Exception as e:
        print("errore", u, e)
else:
    sys.exit("nessuna texture NASA scaricata")
print("originale", im.size)
im = im.resize((W, W // 2), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(1.18)      # colori un po' più vivi (sui telefoni la NASA è spenta)
im = ImageEnhance.Contrast(im).enhance(1.08)
im = ImageEnhance.Brightness(im).enhance(1.06)
im.save(OUT, quality=90, optimize=True)
print("salvata", OUT, im.size, OUT.stat().st_size // 1024, "KB")
