"""OG image + touch icon for The Exit: a green exit sign over a lit strip at night, drawn in code. No brand marks."""
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("EXIT_OUT", "/home/claude/exit")
T = lambda n, s: ImageFont.truetype(f"{H}/ttf/{n}.ttf", s)
W, Hh = 1200, 630
BG, WHITE, GREEN, AMBER, MUTED = (11, 16, 14), (255, 255, 255), (10, 107, 61), (255, 179, 63), (147, 160, 151)
random.seed(14)
im = Image.new("RGB", (W, Hh), BG)
glow = Image.new("RGB", (W, Hh), (0, 0, 0)); g = ImageDraw.Draw(glow)
g.ellipse([560, 420, 1240, 820], fill=(120, 80, 20))
im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(90)), .55)
d = ImageDraw.Draw(im)
# the strip: a row of lit storefront panels
x = 600
for w in (110, 70, 95, 80, 120, 70, 100):
    lit = random.random() > .18
    d.rectangle([x, 470, x + w - 8, 500], fill=(250, 248, 238) if lit else (40, 46, 42))
    d.rectangle([x, 500, x + w - 8, 560], fill=(28, 33, 30))
    x += w
d.rectangle([0, 560, W, Hh], fill=(18, 22, 20))
for i in range(0, W, 80):
    d.rectangle([i, 592, i + 40, 598], fill=(200, 170, 70))
# green sign
d.rounded_rectangle([640, 70, 1140, 330], 18, fill=GREEN)
d.rounded_rectangle([652, 82, 1128, 318], 12, outline=WHITE, width=5)
d.rounded_rectangle([680, 104, 850, 150], 6, outline=WHITE, width=4)
d.text((694, 108), "EXIT 14", font=T("overpass-latin-900-normal", 32), fill=WHITE)
d.text((680, 170), "Hotels · Food", font=T("overpass-latin-900-normal", 56), fill=WHITE)
d.text((680, 245), "1 MILE", font=T("overpass-latin-800-normal", 40), fill=WHITE)
n_src = sys.argv[1] if len(sys.argv) > 1 else ""
d.text((60, 92), "COLD.FYI DEEP DIVE NO. 14", font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.text((56, 128), "THE", font=T("overpass-latin-900-normal", 108), fill=WHITE)
d.text((56, 236), "EXIT", font=T("overpass-latin-900-normal", 108), fill=AMBER)
d.text((60, 392), "Two hotels, a strip mall and a sign", font=T("source-serif-4-latin-400-italic", 30), fill=WHITE)
d.text((60, 432), "glowing at 3 AM: how it all got built.", font=T("source-serif-4-latin-400-italic", 30), fill=WHITE)
d.text((60, 520), "EXIT.COLD.FYI" + (f"  ·  {n_src} SOURCES" if n_src else ""), font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
im.save(f"{OUT}/og.png", optimize=True)
ic = Image.new("RGB", (180, 180), GREEN); di = ImageDraw.Draw(ic)
di.rounded_rectangle([10, 10, 170, 170], 16, outline=WHITE, width=7)
di.text((30, 58), "EXIT", font=T("overpass-latin-900-normal", 60), fill=WHITE)
ic.save(f"{OUT}/apple-touch-icon.png")
print("og ok")
