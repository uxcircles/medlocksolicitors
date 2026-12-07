#!/usr/bin/env python3
"""Subset Noto Sans TC / SC to the characters used on /zh/ and /sc/ (Google Fonts text= API)."""
import re, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
for lang, fam, name in [("zh", "Noto Sans TC", "Noto Sans TC CJK"), ("sc", "Noto Sans SC", "Noto Sans SC CJK")]:
    text = "".join((ROOT / lang / f).read_text() for f in ["index.html", "fees.html", "privacy.html"])
    text += (ROOT / "404.html").read_text()
    chars = "".join(sorted({c for c in text if ord(c) > 0x2e80}))
    faces = []
    for w in (400, 700):
        url = "https://fonts.googleapis.com/css2?family=" + urllib.parse.quote(fam) + f":wght@{w}&text=" + urllib.parse.quote(chars)
        css = urllib.request.urlopen(urllib.request.Request(url, headers=UA)).read().decode()
        src = re.search(r"url\((https://[^)]+)\)", css).group(1)
        out = ROOT / f"assets/fonts/noto-{lang}-{w}.woff2"
        out.write_bytes(urllib.request.urlopen(urllib.request.Request(src, headers=UA)).read())
        faces.append(f'@font-face{{font-family:"{name}";src:url(noto-{lang}-{w}.woff2) format("woff2");font-weight:{w};font-display:swap}}')
        print(lang, w, len(chars), "chars", out.stat().st_size, "bytes")
    (ROOT / f"assets/fonts/cjk-{lang}.css").write_text("\n".join(faces) + "\n")
