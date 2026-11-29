"""Render the SYMPHONY Prelude "Your Melody" presentation.

The site's own heading, palette and wording, with the eight notes enlarged
into one aligned row. One frame only: the notes and the Melody No lead.
Every value is fixed, so repeated runs give byte-identical PNGs.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (10, 17, 40)
CARD = (17, 28, 66)
GOLD = (212, 175, 55)
GOLD2 = (240, 212, 122)
TEXT = (238, 241, 255)
MUTED = (169, 180, 216)
RULE = (63, 70, 97)
FONT_DIR = "C:/Windows/Fonts/"

MELODY_NO = 317
NOTES = ["C4", "G4", "E5", "A4", "D5", "C5", "G4", "E4"]
INTRO = [
    "Every wallet address carries its own melody — an 8-note phrase derived from the address",
    "itself, following a public recipe anyone can recompute (see the FAQ). It is an identity,",
    "not an asset: it grants no claim, bonus or value.",
]


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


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
    d.rectangle((14, 14, 1010, 1010), outline=(53, 71, 126), width=2)
    d.rounded_rectangle((36, 36, 988, 988), radius=24, fill=CARD,
                        outline=(181, 148, 62), width=3)

    centered(d, 58, "SYMPHONY  /  PRELUDE", font("segoeui.ttf", 18), GOLD, 5)
    d.line((80, 96, 944, 96), fill=RULE, width=2)

    d.text((80, 120), "Your Melody", font=font("segoeuib.ttf", 66), fill=GOLD2)
    fi = font("segoeui.ttf", 17)
    for i, line in enumerate(INTRO):
        d.text((82, 208 + i * 26), line, font=fi, fill=MUTED)
    d.line((80, 292, 944, 292), fill=RULE, width=2)

    d.text((80, 308), "Melody No. " + str(MELODY_NO),
           font=font("segoeuib.ttf", 72), fill=GOLD2)
    d.line((80, 410, 944, 410), fill=RULE, width=2)

    d.text((82, 428), "Notes:", font=font("segoeui.ttf", 21), fill=MUTED)
    nf = font("consolab.ttf", 78)
    sf = font("segoeui.ttf", 20)
    x0, y0, cw, ch, gap = 60, 470, 106, 270, 8
    for i, note in enumerate(NOTES):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + ch), radius=12,
                            fill=(22, 35, 81), outline=(181, 148, 62), width=2)
        d.text((x + (cw - d.textlength(note, font=nf)) / 2, y0 + 58),
               note, font=nf, fill=GOLD2)
        s = str(i + 1)
        d.text((x + (cw - d.textlength(s, font=sf)) / 2, y0 + 205),
               s, font=sf, fill=MUTED)

    d.line((80, 844, 944, 844), fill=RULE, width=2)
    centered(d, 878, "symphony-opus.pages.dev  ·  Your Melody",
             font("segoeui.ttf", 18), (147, 159, 200), 2)
    img.save("assets/entry.png", optimize=True)


if __name__ == "__main__":
    main()
