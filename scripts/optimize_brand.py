#!/usr/bin/env python3
"""Generate lightweight derivatives of the committed transparent brand originals."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / 'img'
OUT = IMG / 'optimized'
OUT.mkdir(exist_ok=True)
with Image.open(IMG / 'logo-bonsolio-reformas.png') as logo:
    logo = logo.convert('RGBA')
    for width in (384, 768):
        size = (width, round(logo.height * width / logo.width))
        logo.resize(size, Image.Resampling.LANCZOS).save(
            OUT / f'logo-bonsolio-reformas-{width}.webp', quality=92, method=6)
with Image.open(IMG / 'icon-bonsolio-reformas.png') as icon:
    icon = icon.convert('RGBA')
    assert icon.width == icon.height, 'The favicon original must be square'
    for name, size in (('favicon-48.png', 48), ('favicon-192.png', 192), ('apple-touch-icon.png', 180)):
        icon.resize((size, size), Image.Resampling.LANCZOS).save(OUT / name, optimize=True)
    icon.resize((48, 48), Image.Resampling.LANCZOS).save(
        ROOT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
