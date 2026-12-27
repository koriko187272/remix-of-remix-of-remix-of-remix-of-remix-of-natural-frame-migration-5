"""GGS Beauty "We are open" feed slide with one photo above and one below, 2160x2880: the top photo
runs to the top edge under the Beauty logo and keylined wordmark, a plain paper band across the middle
carries the title and the opening-hours pill, and the second photo fills the rest behind the scalloped
contact footer. Photos are already passed through scripts/beauty_light.py and scripts/perbesar_foto.py.
Environment as build_hair_duo_beauty.py (BEAUTY_BASE, NAIL_LOGO_FROM, NAIL_FONTS); CENTER_TOP and
CENTER_BOTTOM set each photo's vertical crop centering (0-1) and BAND_Y the top of the paper band.
Usage: build_open_atas_bawah_beauty.py OUT.png TOP.png BOTTOM.png"""
import os, sys
OUTPUT, SHOTS = sys.argv[1], sys.argv[2:4]
sys.argv = [sys.argv[0], os.path.dirname(OUTPUT) + '/nail-frame/']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read().split('# --- pages')[0])
from pertajam_foto import tajam

TITLE, HOURS_TEXT = 'We are open', 'Setiap hari  09.00 \u2013 21.00'
GOLD = (177, 137, 91)
BAND_Y0 = int(os.environ.get('BAND_Y', 1420)); BAND_Y1 = BAND_Y0 + 360   # the paper band between the two photos
CENTER = (float(os.environ.get('CENTER_TOP', .5)), float(os.environ.get('CENTER_BOTTOM', .5)))

img = Image.new('RGB', (W, H), PAPER)
for shot, cy, (y0, y1) in zip(SHOTS, CENTER, ((0, BAND_Y0), (BAND_Y1, H))):
    photo = ImageOps.fit(Image.open(shot).convert('RGB'), (W, y1 - y0), method=Image.Resampling.LANCZOS, centering=(.5, cy))
    img.paste(tajam(photo, 1.2, 50, 2), (0, y0))
d = ImageDraw.Draw(img)
d.rectangle((0, BAND_Y0, W, BAND_Y1), fill=PAPER)
d.rectangle((0, BAND_Y0, W, BAND_Y0 + 7), fill=GOLD); d.rectangle((0, BAND_Y1 - 8, W, BAND_Y1 - 1), fill=GOLD)
f1 = ImageFont.truetype(FONTS + 'PlayfairDisplay-Italic.ttf', 176); f1.set_variation_by_axes([700])
f2 = ImageFont.truetype(FONTS + 'Nunito.ttf', 64); f2.set_variation_by_axes([800])
d.text((W // 2, BAND_Y0 + 122), TITLE, font=f1, fill=INK, anchor='mm')
hw = d.textlength(HOURS_TEXT, font=f2)
d.rounded_rectangle((W / 2 - hw / 2 - 64, BAND_Y0 + 218, W / 2 + hw / 2 + 64, BAND_Y0 + 322), radius=52, fill=INK)
d.text((W // 2, BAND_Y0 + 270), HOURS_TEXT, font=f2, fill='white', anchor='mm')
img.paste(logo, LOGO_BOX, logo)
img.paste(word_keyline, WORD_POS, word_keyline)
img.paste(word_big, WORD_POS, word_big)
img.paste(base, (0, 0), pm)
img.save(OUTPUT, optimize=True)
