#!/usr/bin/env python3
"""Generate responsive WebP / AVIF assets without altering originals."""
import argparse
from shutil import copy2
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
IMAGE_DIR = ROOT / 'img'
OPT = IMAGE_DIR / 'optimized'
OPT.mkdir(exist_ok=True)
SOURCES = {
    'bonsolio-reformas-en-valencia.png': (480, 768, 1254),
    'galeria-sala.jpg': (480, 960, 1800),
    'galeria-bano.jpg': (480, 960, 1800),
    'galeria-cocina.jpg': (480, 960, 1800),
    'galeria-piso.jpg': (480, 960, 1800),
    'hero-obra.jpg': (480, 960, 1800),
    'servico-pintura.jpg': (480, 960, 1800),
    'sobre-bonsolio.webp': (560, 1122),
    'mapa-valencia.webp': (480, 840, 1448),
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--only', nargs='+', choices=SOURCES, help='Generate only the listed originals; leave the social image unchanged.')
args = parser.parse_args()

for filename, widths in SOURCES.items():
    if args.only and filename not in args.only:
        continue
    source = IMAGE_DIR / filename
    with Image.open(source) as raw:
        image = ImageOps.exif_transpose(raw)
        for width in widths:
            if width > image.width:
                raise ValueError(f'{filename}: refusing to upscale')
            height = round(image.height * width / image.width)
            resized = image.resize((width, height), Image.Resampling.LANCZOS)
            for fmt, quality in [('webp', 84), ('avif', 75)]:
                out = OPT / f'{source.stem}-{width}.{fmt}'
                if filename == 'sobre-bonsolio.webp' and fmt == 'avif':
                    quality = 67  # Smaller than the existing WebP derivative at comparable display sizes.
                if fmt == 'webp' and source.suffix == '.webp' and width == image.width:
                    copy2(source, out)  # No second lossy encode at original resolution.
                else:
                    resized.save(out, quality=quality, **({'method': 6} if fmt == 'webp' else {'speed': 6}))

if args.only:
    print('Generated selected image variants: ' + ', '.join(args.only))
    raise SystemExit(0)

# Social share image is derivative of the existing Hero artwork, not a project claim.
# Retain the existing brand colors and original photography.
canvas = Image.new('RGB', (1200, 630), '#000000')
hero = Image.open(IMAGE_DIR / 'bonsolio-reformas-en-valencia.png').convert('RGBA')
hero.thumbnail((630, 630), Image.Resampling.LANCZOS)
canvas.paste(hero, (570, 0), hero)
draw = ImageDraw.Draw(canvas)
# Use a reproducible system fallback for the separate social image; site fonts stay unchanged.
try:
    bold = ImageFont.truetype('DejaVuSans-Bold.ttf', 57)
    small = ImageFont.truetype('DejaVuSans.ttf', 29)
except OSError:
    raise SystemExit('Install DejaVu Sans fonts to generate the social image.')
draw.rectangle((54, 118, 100, 124), fill='#FFC400')
draw.text((54, 148), 'BONSOLIO REFORMAS', font=small, fill='#FFC400')
draw.text((54, 216), 'Reformas', font=bold, fill='#f2ede4')
draw.text((54, 286), 'en Valencia', font=bold, fill='#f2ede4')
draw.text((54, 385), 'Transformamos tus espacios.', font=small, fill='#f2ede4')
canvas.save(IMAGE_DIR / 'og-home.jpg', quality=89, optimize=True)
print(f'Generated {sum(1 for _ in OPT.glob("*"))} image variants and img/og-home.jpg')
