"""Render the SYMPHONY Prelude "Your Melody" presentation.

One site-faithful navy-and-gold card, one thin frame. The eight notes are the
largest type in the frame; the Melody No sits immediately above them. Every
value is fixed, so repeated runs produce a byte-identical PNG.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (10, 17, 40)
CARD = (17, 28, 66)
GOLD = (212, 175, 55)
GOLD2 = (240, 212, 122)
MUTED = (169, 180, 216)
RULE = (63, 70, 97)
TILE = (22, 35, 81)
F = "C:/Windows/Fonts/"
NO = "317"
NOTES = ["C4", "G4", "E5", "A4", "D5", "C5", "G4", "E4"]


def font(name, size):
    return ImageFont.truetype(F + name, size)


def spaced(d, x, y, text, f, fill, step=3):
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + step


def centered(d, y, text, f, fill, step=3):
    width = sum(d.textlength(c, font=f) + step for c in text) - step
    spaced(d, (W - width) / 2, y, text, f, fill, step)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line((0, y, W, y), fill=(int(14 - 4 * t), int(23 - 9 * t), int(52 - 19 * t)))
    d.rectangle((18, 18, 1006, 1006), outline=RULE, width=2)
    d.rounded_rectangle((40, 40, 984, 984), radius=22, fill=CARD,
                        outline=GOLD, width=2)
    d.rounded_rectangle((52, 52, 972, 972), radius=14,
                        outline=(44, 58, 104), width=1)

    centered(d, 70, "SYMPHONY / PRELUDE", font("segoeui.ttf", 18), GOLD, 4)
    d.line((84, 106, 940, 106), fill=RULE, width=2)
    d.text((84, 126), "Your Melody", font=font("segoeuib.ttf", 68), fill=GOLD2)
    d.text((86, 212), "Every wallet carries its own eight-note melody.",
           font=font("segoeui.ttf", 19), fill=MUTED)
    d.line((84, 250, 940, 250), fill=RULE, width=2)

    spaced(d, 86, 270, "PRELUDE PASS", font("segoeuib.ttf", 17), GOLD, 3)
    d.text((82, 294), "Melody No. " + NO,
           font=font("segoeuib.ttf", 80), fill=GOLD2)
    d.line((84, 400, 940, 400), fill=RULE, width=2)

    d.text((86, 414), "Notes:", font=font("segoeui.ttf", 22), fill=MUTED)
    size = 88
    nf = font("consolab.ttf", size)
    while d.textlength("C4", font=nf) > 95:
        size -= 2
        nf = font("consolab.ttf", size)
    sf = font("segoeui.ttf", 21)
    x0, y0, cw, ch, gap = 54, 452, 109, 320, 6
    for i, note in enumerate(NOTES):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + ch), radius=10,
                            fill=TILE, outline=GOLD, width=2)
        d.text((x + (cw - d.textlength(note, font=nf)) / 2, y0 + 80),
               note, font=nf, fill=GOLD2)
        d.line((x + 16, y0 + 194, x + cw - 16, y0 + 194),
               fill=(58, 72, 116), width=1)
        s = str(i + 1)
        d.text((x + (cw - d.textlength(s, font=sf)) / 2, y0 + 216),
               s, font=sf, fill=MUTED)

    d.line((84, 812, 940, 812), fill=RULE, width=2)
    centered(d, 886, "symphony-opus.pages.dev  ·  Your Melody",
             font("segoeui.ttf", 18), (147, 159, 200), 2)
    img.save("assets/entry.png", optimize=True)


if __name__ == "__main__":
    main()
