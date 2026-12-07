#!/usr/bin/env python3
"""Subset the non-Latin fonts to the characters each language version uses (Google Fonts text= API).
Writes assets/fonts/script-<lang>.css. Re-run after changing any Chinese, Urdu or Punjabi text."""
import re, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
# lang -> [(Google family, local family name, weights)]
SETS = {
    "zh": [("Noto Sans TC", "Noto Sans TC CJK", (400, 700))],
    "sc": [("Noto Sans SC", "Noto Sans SC CJK", (400, 700))],
    "ur": [("Noto Naskh Arabic", "Noto Naskh Urdu", (400, 700)), ("Noto Nastaliq Urdu", "Noto Nastaliq Display", (700,))],
    "pa": [("Noto Sans Gurmukhi", "Noto Sans Gurmukhi Sub", (400, 700))],
}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA)).read()
for lang, fams in SETS.items():
    text = "".join((ROOT / lang / f).read_text() for f in ["index.html", "fees.html", "privacy.html"])
    text += (ROOT / "404.html").read_text() + "اردو ਪੰਜਾਬੀ"
    chars = "".join(sorted({c for c in text if ord(c) > 0x24f})) + "0123456789£%.,:;()-+ "
    faces = []
    for fam, local, weights in fams:
        for w in weights:
            css = get("https://fonts.googleapis.com/css2?family=" + urllib.parse.quote(fam) + f":wght@{w}&text=" + urllib.parse.quote(chars)).decode()
            src = re.search(r"url\((https://[^)]+)\)", css).group(1)
            name = f"{lang}-{fam.split()[-2].lower() if lang=='ur' else 'noto'}-{w}.woff2"
            (ROOT / "assets/fonts" / name).write_bytes(get(src))
            faces.append(f'@font-face{{font-family:"{local}";src:url({name}) format("woff2");font-weight:{w};font-display:swap}}')
            print(lang, fam, w, (ROOT / "assets/fonts" / name).stat().st_size)
    (ROOT / f"assets/fonts/script-{lang}.css").write_text("\n".join(faces) + "\n")
