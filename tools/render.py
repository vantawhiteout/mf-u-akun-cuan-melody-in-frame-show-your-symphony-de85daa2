"""Render the winning SYMPHONY Prelude "Your Melody" presentation.

One large row of eight numbered notes and a large Melody No., on the
site's navy-and-gold palette. Every number is fixed: repeated runs give
byte-identical PNGs. Winning concept 9; seeds 4-6 were discarded.
"""

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
NAVY = (11, 18, 42)
NAVY2 = (8, 13, 32)
CARD = (16, 27, 63)
GOLD = (212, 175, 55)
GOLD2 = (240, 212, 122)
TEXT = (238, 241, 255)
MUTED = (171, 181, 216)
FAINT = (150, 162, 202)
FONT_DIR = "C:/Windows/Fonts/"

MELODY_NO = 317
NOTES = ["C4", "G4", "E5", "A4", "D5", "C5", "G4", "E4"]


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def spaced(d, xy, text, f, fill, tracking=3):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tracking


def centered(d, y, text, f, fill, tracking=2):
    w = sum(d.textlength(c, font=f) + tracking for c in text) - tracking
    spaced(d, ((W - w) / 2, y), text, f, fill, tracking)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(round(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))

    # Soft shadow under one clean card; no glow over any text.
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((54, 104, 982, 896), radius=20, fill=(0, 0, 0, 150))
    img = Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(18))).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((24, 24, 1000, 1000), radius=16, outline=(74, 64, 38), width=2)
    d.rounded_rectangle((48, 92, 976, 884), radius=20, fill=CARD, outline=GOLD, width=3)

    centered(d, 52, "SYMPHONY  /  PRELUDE", font("segoeui.ttf", 18), (190, 162, 88), 5)
    d.text((92, 140), "Your Melody", font=font("segoeuib.ttf", 62), fill=GOLD2)
    d.line((92, 232, 932, 232), fill=(86, 72, 38), width=2)

    spaced(d, (92, 262), "PRELUDE PASS", font("segoeui.ttf", 20), MUTED, 2)
    d.text((92, 292), "Melody No. " + str(MELODY_NO), font=font("segoeuib.ttf", 66), fill=GOLD2)
    d.line((92, 382, 932, 382), fill=(86, 72, 38), width=2)

    d.text((92, 402), "Notes", font=font("segoeui.ttf", 22), fill=MUTED)
    x0, y0, cw, ch, gap = 91, 452, 100, 210, 6
    nf = font("consolab.ttf", 70)
    sf = font("segoeui.ttf", 20)
    for i, note in enumerate(NOTES):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + ch), radius=10, fill=(21, 34, 84), outline=GOLD, width=2)
        d.text((x + (cw - d.textlength(note, font=nf)) / 2, y0 + 30), note, font=nf, fill=GOLD2)
        s = str(i + 1)
        d.text((x + (cw - d.textlength(s, font=sf)) / 2, y0 + 148), s, font=sf, fill=FAINT)

    d.text((92, 704), "An 8-note phrase derived from the address - identity, not an asset.",
           font=font("segoeui.ttf", 19), fill=MUTED)
    d.line((92, 770, 932, 770), fill=(54, 47, 30), width=1)
    centered(d, 804, "symphony-opus.pages.dev  ·  Your Melody", font("segoeui.ttf", 17), FAINT, 2)

    img.save("assets/entry.png", optimize=True)


if __name__ == "__main__":
    main()
