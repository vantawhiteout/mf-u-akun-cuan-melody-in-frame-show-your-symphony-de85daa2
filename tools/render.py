"""Render the SYMPHONY Prelude "Your Melody" presentation image.

All values are fixed so the artifact is reproducible byte for byte.
The design mirrors the site's navy-and-gold card, enlarged and framed.
"""

from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os

W = H = 1024
NAVY = (10, 17, 40)
NAVY2 = (14, 26, 61)
CARD = (17, 28, 66)
LINE = (42, 58, 110)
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
        if t < 0.45:
            a, b, u = NAVY, NAVY2, t / 0.45
        else:
            a, b, u = NAVY2, NAVY, (t - 0.45) / 0.55
        d.line([(0, y), (W, y)], fill=tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3)))
    glow = Image.new("L", (256, 256), 0)
    gd = ImageDraw.Draw(glow)
    for r in range(128, 0, -1):
        gd.ellipse((128 - r, 128 - r, 128 + r, 128 + r), fill=int(26 * (1 - r / 128)))
    glow = glow.filter(ImageFilter.GaussianBlur(18)).resize((W, H), Image.Resampling.BICUBIC)
    overlay = Image.new("RGB", (W, H), GOLD)
    return Image.composite(overlay, img, glow)


def letterspaced(draw, xy, text, f, fill, tracking=4):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking
    return x


def centered(draw, y, text, f, fill, tracking=5):
    width = sum(draw.textlength(c, font=f) + tracking for c in text) - tracking
    letterspaced(draw, ((W - width) / 2, y), text, f, fill, tracking)


def wrap(draw, text, f, max_width):
    lines, line = [], ""
    for word in text.split(" "):
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_width:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def main():
    img = canvas()
    d = ImageDraw.Draw(img)

    # Quiet double-rule mat around the presentation.
    d.rounded_rectangle((28, 28, 996, 996), radius=22, outline=(94, 79, 41), width=2)
    d.rounded_rectangle((36, 36, 988, 988), radius=17, outline=(52, 45, 28), width=1)
    centered(d, 74, "S Y M P H O N Y   /   P R E L U D E", font("segoeui.ttf", 19), (196, 168, 88), 0)

    # Soft drop shadow, then the card itself.
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((64, 144, 976, 874), radius=20, fill=(0, 0, 0, 150))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(18))).convert("RGB"))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((56, 128, 968, 858), radius=20, fill=CARD, outline=GOLD, width=3)
    d.line((84, 135, 940, 135), fill=(86, 72, 38), width=2)

    # Heading.
    d.text((112, 172), "Your Melody", font=font("segoeuib.ttf", 64), fill=GOLD2)
    d.line((112, 262, 912, 262), fill=(110, 91, 43), width=2)

    # Melody No — the Prelude Pass number.
    d.text((112, 292), "Melody No. " + str(MELODY_NO), font=font("segoeuib.ttf", 52), fill=GOLD2)

    # The site's "Notes" label, then the eight notes plainly, then as tiles.
    d.text((112, 388), "Notes", font=font("segoeui.ttf", 25), fill=MUTED)
    d.text((112, 424), " ".join(NOTES), font=font("consolab.ttf", 39), fill=GOLD2)

    x0, y0, cw, ch, gap = 112, 506, 88, 104, 9
    for i, note in enumerate(NOTES):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + ch), radius=12, fill=(22, 35, 90), outline=GOLD, width=2)
        f = font("consolab.ttf", 34)
        tw = d.textlength(note, font=f)
        d.text((x + (cw - tw) / 2, y0 + 22), note, font=f, fill=GOLD2)
        fs = font("segoeui.ttf", 15)
        sw = d.textlength(str(i + 1), font=fs)
        d.text((x + (cw - sw) / 2, y0 + 74), str(i + 1), font=fs, fill=(150, 162, 202))

    # The card's own explanatory line, verbatim from the site, kept secondary.
    intro = ("Every wallet address carries its own melody — an 8-note phrase "
             "derived from the address itself, following a public recipe anyone can "
             "recompute (see the FAQ). It is an identity, not an asset: it grants "
             "no claim, bonus or value.")
    f = font("segoeui.ttf", 18)
    for row, line in enumerate(wrap(d, intro, f, 800)):
        d.text((112, 646 + row * 27), line, font=f, fill=MUTED)

    # The site's Play button, drawn as a quiet gold pill.
    d.rounded_rectangle((112, 750, 350, 806), radius=14, fill=GOLD)
    d.line((126, 755, 336, 755), fill=GOLD2, width=2)
    bf = font("segoeuib.ttf", 21)
    d.text((231 - d.textlength("Play my melody", font=bf) / 2, 766),
           "Play my melody", font=bf, fill=(20, 20, 10))

    centered(d, 920, "symphony-opus.pages.dev  ·  Your Melody  ·  Prelude Pass",
             font("segoeui.ttf", 18), (150, 162, 202), 2)

    os.makedirs("assets", exist_ok=True)
    img.save("assets/entry.png", optimize=True)


if __name__ == "__main__":
    main()
