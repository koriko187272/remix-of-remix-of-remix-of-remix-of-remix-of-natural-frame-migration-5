"""GGS Beauty "We are open" feed slide with one photo above and one below, 2160x2880: the top photo
runs to the top edge under the Beauty logo and keylined wordmark, a plain paper band across the middle
carries the title and the opening-hours pill, and the second photo fills the rest behind the scalloped
contact footer. Photos are already passed through scripts/beauty_light.py and scripts/perbesar_foto.py.
Environment as build_hair_duo_beauty.py (BEAUTY_BASE, NAIL_LOGO_FROM, NAIL_FONTS); CENTER_TOP and
CENTER_BOTTOM set each photo's vertical crop centering (0-1) and BAND_Y the top of the paper band.
GAYA=ig (with BAND_H around 450) draws the band as an Instagram post bar instead (action icons, liked-by line,
caption with the hours) and lets a column of service tags (LAYANAN, split by |) spill from the top photo across
the band into the bottom photo at TAG_X; no shadows, tags carry a thin outline.
Usage: build_open_atas_bawah_beauty.py OUT.png TOP.png BOTTOM.png"""
import os, sys
OUTPUT, SHOTS = sys.argv[1], sys.argv[2:4]
sys.argv = [sys.argv[0], os.path.dirname(OUTPUT) + '/nail-frame/']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read().split('# --- pages')[0])
from pertajam_foto import tajam

TITLE, HOURS_TEXT = 'We are open', 'Setiap hari  09.00 \u2013 21.00'
GOLD = (177, 137, 91)
BAND_Y0 = int(os.environ.get('BAND_Y', 1420)); BAND_Y1 = BAND_Y0 + int(os.environ.get('BAND_H', 360))   # the paper band between the two photos
CENTER = (float(os.environ.get('CENTER_TOP', .5)), float(os.environ.get('CENTER_BOTTOM', .5)))

img = Image.new('RGB', (W, H), PAPER)
for shot, cy, (y0, y1) in zip(SHOTS, CENTER, ((0, BAND_Y0), (BAND_Y1, H))):
    photo = ImageOps.fit(Image.open(shot).convert('RGB'), (W, y1 - y0), method=Image.Resampling.LANCZOS, centering=(.5, cy))
    img.paste(tajam(photo, 1.2, 50, 2), (0, y0))
def band_paper(d):
    d.rectangle((0, BAND_Y0, W, BAND_Y1), fill=PAPER)
    d.rectangle((0, BAND_Y0, W, BAND_Y0 + 7), fill=GOLD); d.rectangle((0, BAND_Y1 - 8, W, BAND_Y1 - 1), fill=GOLD)
    f1 = ImageFont.truetype(FONTS + 'PlayfairDisplay-Italic.ttf', 176); f1.set_variation_by_axes([700])
    f2 = ImageFont.truetype(FONTS + 'Nunito.ttf', 64); f2.set_variation_by_axes([800])
    d.text((W // 2, BAND_Y0 + 122), TITLE, font=f1, fill=INK, anchor='mm')
    hw = d.textlength(HOURS_TEXT, font=f2)
    d.rounded_rectangle((W / 2 - hw / 2 - 64, BAND_Y0 + 218, W / 2 + hw / 2 + 64, BAND_Y0 + 322), radius=52, fill=INK)
    d.text((W // 2, BAND_Y0 + 270), HOURS_TEXT, font=f2, fill='white', anchor='mm')

def band_ig(img):
    import random
    S, DARK, RED = 3, (38, 38, 38), (237, 43, 86)
    hi = Image.new('RGBA', (W * S, (BAND_Y1 - BAND_Y0) * S), (252, 252, 252, 255)); d = ImageDraw.Draw(hi)
    P = lambda *v: tuple(round(x * S) for x in v)
    # heart, comment bubble, paper plane, bookmark
    d.ellipse(P(110, 62, 176, 128), fill=RED); d.ellipse(P(164, 62, 230, 128), fill=RED); d.polygon(P(113, 110, 227, 110, 170, 172), fill=RED)
    d.ellipse(P(300, 62, 406, 162), outline=DARK, width=9 * S); d.polygon(P(380, 140, 412, 172, 366, 158), fill=DARK)
    d.line(P(480, 68, 600, 68, 534, 170, 516, 112, 480, 68), fill=DARK, width=9 * S, joint='curve'); d.line(P(516, 112, 600, 68), fill=DARK, width=9 * S)
    bx = int(os.environ.get('BOOKMARK_X', 1490))
    d.line(P(bx, 62, bx + 78, 62, bx + 78, 170, bx + 39, 134, bx, 170, bx, 62), fill=DARK, width=9 * S, joint='curve')
    band = hi.resize((W, BAND_Y1 - BAND_Y0), Image.LANCZOS).convert('RGB'); img.paste(band, (0, BAND_Y0))
    av = logo.resize((92, round(92 * logo.height / logo.width)), Image.LANCZOS); img.paste(av, (110, BAND_Y0 + 214), av)
    d = ImageDraw.Draw(img)
    def font(w, size):
        f = ImageFont.truetype(FONTS + 'Nunito.ttf', size); f.set_variation_by_axes([w]); return f
    def baris(y, parts, size):
        x = parts[0][3] if len(parts[0]) > 3 else 110
        for t, w, c in [p[:3] for p in parts]:
            f = font(w, size); d.text((x, y), t, font=f, fill=c, anchor='ls'); x += d.textlength(t, font=f)
    baris(BAND_Y0 + 276, [('Disukai oleh ', 500, DARK, 226), ('pelanggan GGS', 900, DARK), (' dan lainnya', 500, DARK)], 50)
    baris(BAND_Y0 + 366, [('ggsbeauty.hair.co ', 900, DARK), (TITLE + ', setiap hari', 600, DARK)], 62)
    baris(BAND_Y0 + 432, [(HOURS_TEXT.split('  ')[-1], 1000, INK), ('  Yuk, booking sekarang.', 600, DARK)], 62)
    # service tags spilling across the band
    rnd = random.Random(7); tags = os.environ.get('LAYANAN', 'Hair Cut|Colouring|Highlight|Creambath|Keratin|Smoothing|Nail Art|Massage').split('|')
    tx, ty, step = int(os.environ.get('TAG_X', 1900)), int(os.environ.get('TAG_Y', 1000)), int(os.environ.get('TAG_STEP', 136))
    f = font(800, 62)
    for i in range(len(tags) * 3):                    # loose paper slips round the column
        w, h = rnd.randint(46, 80), rnd.randint(28, 44)
        slip = Image.new('RGBA', (w, h), (255, 255, 255, 255)).rotate(rnd.uniform(-60, 60), expand=True, resample=Image.BICUBIC)
        sy = ty + rnd.randint(-60, step * len(tags)); side = 1 if sy < BAND_Y0 else rnd.choice((-1, 1))   # keep slips off the face left of the column
        img.paste(slip, (tx + side * rnd.randint(150, 240) - w // 2, sy), slip)
    for i, t in enumerate(tags):
        tw = round(d.textlength(t, font=f)); w, h = tw + 160, 112
        tag = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
        td.rounded_rectangle((2, 2, w * 2 - 3, h * 2 - 3), 22, fill=(255, 255, 255), outline=(214, 214, 214), width=4)
        td.ellipse((48, h - 24, 96, h + 24), fill=INK)
        f2x = font(800, 124); td.text((124, h), t, font=f2x, fill=DARK, anchor='lm')
        tag = tag.resize((w, h), Image.LANCZOS).rotate((-3, 2.5, -1.5, 3)[i % 4], expand=True, resample=Image.BICUBIC)
        img.paste(tag, (tx + (-14, 18, 0, -8)[i % 4] - tag.width // 2, ty + i * step), tag)

if os.environ.get('GAYA') == 'ig': band_ig(img)
else: band_paper(ImageDraw.Draw(img))
img.paste(logo, LOGO_BOX, logo)
img.paste(word_keyline, WORD_POS, word_keyline)
img.paste(word_big, WORD_POS, word_big)
img.paste(base, (0, 0), pm)
img.save(OUTPUT, optimize=True)
