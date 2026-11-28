"""Render the SYMPHONY Prelude "Your Melody" presentation.

The winner of the internal shortlist: the site's own card copy, palette and
heading, with its eight notes enlarged into one aligned row for legibility.
Every value is fixed, so repeated runs give byte-identical PNGs.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (10, 17, 40)
SECTION = (14, 26, 61)
CARD = (17, 28, 66)
GOLD = (212, 175, 55)
GOLD2 = (240, 212, 122)
TEXT = (238, 241, 255)
MUTED = (169, 180, 216)
FONT_DIR = "C:/Windows/Fonts/"

MELODY_NO = 317
NOTES = ["C4", "G4", "E5", "A4", "D5", "C5", "G4", "E4"]
INTRO = [
    "Every wallet address carries its own melody — an 8-note phrase",
    "derived from the address itself, following a public recipe anyone",
    "can recompute (see the FAQ). It is an identity, not an asset:",
    "it grants no claim, bonus or value.",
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
    d.rectangle((18, 18, 1006, 1006), outline=(53, 71, 126), width=2)
    d.rectangle((34, 34, 990, 990), fill=SECTION, outline=(53, 71, 126), width=2)
    d.line((34, 34, 990, 34), fill=GOLD, width=3)

    centered(d, 52, "SYMPHONY  /  PRELUDE", font("segoeui.ttf", 19), GOLD, 5)
    d.rounded_rectangle((48, 96, 976, 924), radius=22, fill=CARD,
                        outline=(181, 148, 62), width=3)
    d.line((80, 96, 944, 96), fill=(181, 148, 62), width=3)

    d.text((86, 126), "Your Melody", font=font("segoeuib.ttf", 62), fill=GOLD2)
    f_intro = font("segoeui.ttf", 19)
    for i, line in enumerate(INTRO):
        d.text((86, 212 + i * 27), line, font=f_intro, fill=MUTED)
    d.line((86, 324, 938, 324), fill=(63, 70, 97), width=2)

    d.text((86, 344), "Melody No. " + str(MELODY_NO),
           font=font("segoeuib.ttf", 68), fill=GOLD2)
    d.line((86, 434, 938, 434), fill=(63, 70, 97), width=2)

    d.text((86, 452), "Notes", font=font("segoeui.ttf", 23), fill=MUTED)
    nf = font("consolab.ttf", 64)
    sf = font("segoeui.ttf", 19)
    x0, y0, cw, ch, gap = 86, 496, 96, 242, 12
    for i, note in enumerate(NOTES):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + ch), radius=12,
                            fill=(22, 35, 81), outline=(181, 148, 62), width=2)
        d.text((x + (cw - d.textlength(note, font=nf)) / 2, y0 + 46),
               note, font=nf, fill=GOLD2)
        s = str(i + 1)
        d.text((x + (cw - d.textlength(s, font=sf)) / 2, y0 + 180),
               s, font=sf, fill=MUTED)

    centered(d, 806, "symphony-opus.pages.dev  ·  Your Melody",
             font("segoeui.ttf", 18), (147, 159, 200), 2)
    img.save("assets/entry.png", optimize=True)


if __name__ == "__main__":
    main()
