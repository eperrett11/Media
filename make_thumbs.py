"""Make small WebP thumbnails for the portfolio grid.
Run from the Media repo after adding images: py make_thumbs.py
Writes thumbs/media/<name>.webp and thumbs/videos/<name>.webp (posters), 900px long edge.
"""
import os
from PIL import Image
EXT = ('.jpg', '.jpeg', '.png', '.webp', '.gif')
made = 0
for d in ('media', 'videos'):
    out = os.path.join('thumbs', d)
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(d):
        if not f.lower().endswith(EXT):
            continue
        src = os.path.join(d, f)
        dst = os.path.join(out, os.path.splitext(f)[0] + '.webp')
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
            continue
        im = Image.open(src)
        im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
        im.thumbnail((900, 900), Image.LANCZOS)
        im.save(dst, 'WEBP', quality=78, method=6)
        made += 1
print('thumbnails made:', made)
