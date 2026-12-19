import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
top = (0x35, 0xB0, 0xE8)
bot = (0x0E, 0x6F, 0xA6)
img = Image.new('RGB', (W, W), bot)
d = ImageDraw.Draw(img)
for y in range(W):
    t = y / (W - 1)
    d.line([(0, y), (W, y)], fill=(int(top[0] + (bot[0] - top[0]) * t),
                                  int(top[1] + (bot[1] - top[1]) * t),
                                  int(top[2] + (bot[2] - top[2]) * t)))

card = (196, 158, 828, 866)
d.rounded_rectangle(card, radius=76, fill=(255, 255, 255))

bar = (0xD3, 0xE1, 0xEA)
d.rounded_rectangle((272, 272, 620, 316), radius=22, fill=bar)
d.rounded_rectangle((272, 372, 752, 416), radius=22, fill=bar)
d.rounded_rectangle((272, 472, 684, 516), radius=22, fill=bar)
d.rounded_rectangle((272, 572, 560, 616), radius=22, fill=(0x1F, 0x9C, 0xD6))

d.ellipse((600, 600, 790, 790), fill=(0x14, 0x81, 0xB4))
font = None
for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
          '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
    if os.path.exists(p):
        font = ImageFont.truetype(p, 118)
        break
if font is None:
    font = ImageFont.load_default()
text = '\u00a5'
bb = d.textbbox((0, 0), text, font=font)
d.text((695 - (bb[2] - bb[0]) / 2, 695 - (bb[3] - bb[1]) / 2 - bb[1]), text, font=font, fill=(255, 255, 255))

for size in (512, 192, 180):
    img.resize((size, size), Image.LANCZOS).save('icon-%d.png' % size, optimize=True)
print('icons written')
