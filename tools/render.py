"""Render the SYMPHONY Prelude "Your Melody" presentation image.

Concept 13: a site-faithful card with the melody as the only large element.
All numbers are fixed so the artifact is reproducible byte for byte.
"""

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
NAVY = (10, 17, 40)
NAVY2 = (14, 26, 61)
CARD = (17, 28, 66)
GOLD = (212, 175, 55)
GOLD2 = (240, 212, 122)
TEXT = (238, 241, 255)
MUTED = (169, 180, 216)
FONT_DIR = "C:/Windows/Fonts/"

MELODY_NO = 317
NOTES = ["C4", "G4", "E5", "A4", "D5", "C5", "G4", "E4"]


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def canvas():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        a, b, u = (NAVY, NAVY2, t / 0.45) if t < 0.45 else (NAVY2, NAVY, (t - 0.45) / 0.55)
        d.line([(0, y), (W, y)], fill=tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3)))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((160, -420, 864, 300), fill=32)
    glow = glow.filter(ImageFilter.GaussianBlur(60))
    img = Image.composite(Image.new("RGB", (W, H), GOLD), img, glow)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((24, 24, 1000, 1000), radius=16, outline=(92, 78, 43), width=2)
    return img, d


def spaced(d, xy, text, f, fill, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tracking


def centered(d, y, text, f, fill, tracking):
    w = sum(d.textlength(c, font=f) + tracking for c in text) - tracking
    spaced(d, ((W - w) / 2, y), text, f, fill, tracking)


def main():
    img, d = canvas()
    centered(d, 50, "SYMPHONY / PRELUDE", font("segoeui.ttf", 18), (190, 162, 88), 4)

    # One soft shadow under a single, clean card.
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((52, 100, 988, 848), radius=18, fill=(0, 0, 0, 140))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(16))).convert("RGB"))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((44, 92, 980, 840), radius=18, fill=CARD, outline=GOLD, width=3)
    d.line((88, 146, 936, 146), fill=(86, 72, 38), width=2)

    d.text((92, 170), "Your Melody", font=font("segoeuib.ttf", 74), fill=GOLD2)
    d.line((92, 268, 932, 268), fill=(110, 91, 43), width=2)

    d.text((92, 300), "PRELUDE PASS", font=font("segoeui.ttf", 19), fill=MUTED)
    d.text((92, 332), "Melody No. " + str(MELODY_NO), font=font("segoeuib.ttf", 60), fill=GOLD2)

    d.text((92, 438), "Notes", font=font("segoeui.ttf", 24), fill=MUTED)
    x0, y0, cw, ch, gap = 92, 572, 100, 128, 8

    # One aligned row: the plain site-style line sits over the eight tiles.
    nf = font("consolab.ttf", 48)
    for i, note in enumerate(NOTES):
        cx = x0 + i * (cw + gap) + cw / 2
        d.text((cx - d.textlength(note, font=nf) / 2, 472), note, font=nf, fill=GOLD2)

    for i, note in enumerate(NOTES):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + ch), radius=12, fill=(22, 35, 90), outline=GOLD, width=2)
        f = font("consolab.ttf", 42)
        d.text((x + (cw - d.textlength(note, font=f)) / 2, y0 + 22), note, font=f, fill=GOLD2)
        s = str(i + 1)
        fs = font("segoeui.ttf", 16)
        d.text((x + (cw - d.textlength(s, font=fs)) / 2, y0 + 90), s, font=fs, fill=(150, 162, 202))

    d.text((92, 768), "An 8-note phrase derived from the address — identity, not an asset.",
           font=font("segoeui.ttf", 20), fill=MUTED)
    centered(d, 898, "symphony-opus.pages.dev  ·  Your Melody", font("segoeui.ttf", 18),
             (150, 162, 202), 2)

    import os
    os.makedirs("assets", exist_ok=True)
    img.save("assets/entry.png", optimize=True)


if __name__ == "__main__":
    main()
