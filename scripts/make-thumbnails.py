#!/usr/bin/env python3
"""Regenerate the downscaled product images (needs Pillow). Run after adding a photo to assets/img/.

  t/  short side 144px            table, list and cart slots (34-44 CSS px, up to DPR 3)
  m/  covers a 4:3 box 360px wide POS cards
  l/  covers a 4:3 box 540px wide POS cards on dense screens, product drawer

The app falls back to the original when a variant is missing.
"""
from math import ceil
from pathlib import Path

from PIL import Image

SRC = Path(__file__).resolve().parent.parent / 'assets' / 'img'


def save(im, width, path, icc):
    width = min(width, im.width)
    out = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    out.save(path, 'JPEG', quality=82, optimize=True, icc_profile=icc)


for d in 'tml':
    (SRC / d).mkdir(exist_ok=True)

for f in sorted(SRC.glob('*.jpg')):
    if f.name.startswith(('c-', 'u-')):  # avatars are already 128px
        continue
    original = Image.open(f)
    icc = original.info.get('icc_profile')
    im = original.convert('RGB')
    ratio = im.width / im.height
    save(im, ceil(144 * max(1, ratio)), SRC / 't' / f.name, icc)
    for d, w in (('m', 360), ('l', 540)):
        save(im, max(w, ceil(w * 0.75 * ratio)), SRC / d / f.name, icc)
