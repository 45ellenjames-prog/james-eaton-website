"""Make a blog cover in the Eaton on Marketing style.

Usage: python3 scripts/make_cover.py "SHORT TITLE" public/images/2026-12-22-cover.webp

Black background with a faint diagonal line pattern, the orange/white EM mark,
"EATON ON MARKETING" wordmark and the title in orange condensed capitals.
Keep the title short (2-5 words), like the existing covers.
Needs Pillow; the fonts are in scripts/fonts/.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT_DIR = os.path.join(HERE, 'fonts')
ORANGE = (255, 97, 35)
W, H = 1600, 512


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def make(title, out):
    img = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    # faint angular line pattern
    line = (52, 52, 52)
    for x in range(-H, W + H, 210):
        d.line([(x, 0), (x + H, H)], fill=line, width=2)
        d.line([(x + 120, H), (x + 120 + H * 0.6, H * 0.4)], fill=line, width=2)
    for x in range(-200, W, 420):
        y = 60 + (x % 5) * 50
        d.polygon([(x, y + 120), (x + 120, y), (x + 260, y + 140), (x + 140, y + 260)], outline=line, width=2)

    # EM mark
    mark = Image.open(os.path.join(ROOT, 'public', 'mark.png')).convert('RGBA')
    mh = 165
    mark = mark.resize((round(mark.width * mh / mark.height), mh), Image.LANCZOS)
    img.paste(mark, ((W - mark.width) // 2, 40), mark)

    # wordmark
    serif = font('CormorantGaramond-Regular.ttf', 40)
    serif_small = font('CormorantGaramond-Regular.ttf', 26)
    for text, f, y, fill, spacing in [('EATON ON', serif, 220, (240, 240, 240), 4), ('MARKETING', serif_small, 266, ORANGE, 9)]:
        widths = [d.textlength(c, font=f) for c in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = (W - total) / 2
        for c, w in zip(text, widths):
            d.text((x, y), c, font=f, fill=fill)
            x += w + spacing

    # title
    size = 54
    t = title.upper()
    while size > 34:
        f = font('Anton-Regular.ttf', size)
        if d.textlength(t, font=f) < W * 0.8:
            break
        size -= 2
    f = font('Anton-Regular.ttf', size)
    d.text(((W - d.textlength(t, font=f)) / 2, 400 - size // 2), t, font=f, fill=ORANGE)

    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, 'WEBP', quality=88)
    print('Saved', out)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    make(sys.argv[1], sys.argv[2])
