# -*- coding: utf-8 -*-
"""生成夜宴主题网页加载页素材：presplash 主视觉 + PWA 图标"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random

font_path = r"D:\chatgpt\hxz\夜宴谜局\game\fonts\WenKaiGB.ttf"
GOLD = (201, 164, 92)
GOLD_DIM = (138, 107, 51)
OUT = r"D:\chatgpt\hxz\夜宴谜局" + "\\"

import os
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- presplash 1280x720
W, H = 1280, 720
img = Image.new("RGB", (W, H), (16, 12, 9))
d = ImageDraw.Draw(img, "RGBA")

# 纵向漆色渐变
for y in range(H):
    t = y / H
    r = int(22 + (8 - 22) * t)
    g = int(17 + (6 - 17) * t)
    b = int(11 + (4 - 11) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# 绢丝竖纹（随机淡金线）
random.seed(11)
for i in range(46):
    x = random.randint(30, W - 30)
    a = random.randint(4, 11)
    d.line([(x, 40), (x, H - 40)], fill=(201, 164, 92, a))

# 四角暗角（vignette）
vig = Image.new("L", (W, H), 0)
dv = ImageDraw.Draw(vig)
dv.ellipse([-W // 3, -H // 3, W + W // 3, H + H // 3], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(120))
black = Image.new("RGB", (W, H), (4, 3, 2))
img = Image.composite(img, black, vig)
d = ImageDraw.Draw(img, "RGBA")

# 整屏金线框 + 菱角
d.rectangle([16, 16, W - 17, H - 17], outline=GOLD + (110,), width=1)
d.rectangle([26, 26, W - 27, H - 27], outline=GOLD + (60,), width=1)
for cx, cy in ((16, 16), (W - 17, 16), (16, H - 17), (W - 17, H - 17)):
    d.polygon([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)], fill=GOLD + (190,))

# 中央垂幡 240x540，从 y=70 垂到 610
bx, bw, by0, by1 = W // 2, 240, 70, 610
x0, x1 = bx - bw // 2, bx + bw // 2
for y in range(by0, by1):
    t = (y - by0) / (by1 - by0)
    r = int(40 + (20 - 40) * t)
    g = int(29 + (14 - 29) * t)
    b = int(17 + (7 - 17) * t)
    d.line([(x0, y), (x1, y)], fill=(r, g, b, 250))
# 绢丝高光
for y in range(by0, by1):
    a = int(16 * (1 - abs(y - (by0 + by1) / 2) / ((by1 - by0) / 2)))
    d.line([(bx - 70, y), (bx + 70, y)], fill=(255, 236, 200, a))
# 金包边
for xx in (x0 + 2, x0 + 3, x1 - 3, x1 - 2):
    d.line([(xx, by0), (xx, by1)], fill=GOLD + (235,), width=1)
d.line([(x0 + 8, by0 + 8), (x0 + 8, by1 - 8)], fill=GOLD_DIM + (150,), width=1)
d.line([(x1 - 8, by0 + 8), (x1 - 8, by1 - 8)], fill=GOLD_DIM + (150,), width=1)
# 幡底横杆 + 坠
d.rectangle([x0, by1 - 22, x1, by1 - 14], fill=(26, 17, 9, 255))
d.line([(x0, by1 - 22), (x1, by1 - 22)], fill=GOLD + (220,), width=1)
d.polygon([(bx, by1 - 6), (bx + 9, by1 + 3), (bx, by1 + 12), (bx - 9, by1 + 3)],
          outline=GOLD + (220,), fill=(26, 17, 9, 255))
for x in (bx - 55, bx + 55):
    d.line([(x, by1 - 12), (x, by1 + 14)], fill=GOLD_DIM + (210,), width=2)

# 幡上竖排标题
f88 = ImageFont.truetype(font_path, 88)
ty = 128
for ch in "夜宴谜局":
    d.text((bx, ty), ch, font=f88, fill=(240, 226, 189), anchor="mm",
           stroke_width=2, stroke_fill=(14, 9, 4))
    ty += 98
# 朱印
sy = 496
d.rounded_rectangle([bx - 36, sy, bx + 36, sy + 72], 6, fill=(161, 43, 35, 255))
d.text((bx, sy + 36), "夜宴\n谜局", font=ImageFont.truetype(font_path, 26),
       fill=(247, 239, 226), anchor="mm", spacing=6, align="center")

# 左右细金饰线
for xx in (180, W - 180):
    d.line([(xx, 220), (xx, 500)], fill=GOLD + (70,), width=1)
    d.polygon([(xx, 212), (xx + 4, 220), (xx, 228), (xx - 4, 220)], fill=GOLD + (140,))
    d.polygon([(xx, 492), (xx + 4, 500), (xx, 508), (xx - 4, 500)], fill=GOLD + (140,))

# 底部小字
d.text((W // 2, H - 44), "改编自五代顾闳中《韩熙载夜宴图》　互动搜证推理",
       font=ImageFont.truetype(font_path, 16), fill=(156, 146, 118), anchor="mm")

img.save(OUT + "web-presplash.jpg", quality=92)
print("presplash saved")

# ---------------------------------------------------------------- PWA 图标 512
W5 = 512
ic = Image.new("RGB", (W5, W5), (15, 12, 8))
d = ImageDraw.Draw(ic, "RGBA")
for y in range(W5):
    t = y / W5
    d.line([(0, y), (W5, y)], fill=(int(24 - 10 * t), int(18 - 7 * t), int(12 - 5 * t)))
d.rectangle([10, 10, W5 - 11, W5 - 11], outline=GOLD + (200,), width=2)
d.rounded_rectangle([W5 // 2 - 150, 56, W5 // 2 + 150, W5 - 56], 10, fill=(26, 17, 9, 255),
                    outline=GOLD + (230,), width=3)
d.text((W5 // 2, W5 // 2 - 60), "夜宴\n谜局", font=ImageFont.truetype(font_path, 120),
       fill=(240, 226, 189), anchor="mm", spacing=28, align="center")
d.rounded_rectangle([W5 // 2 - 52, W5 - 152, W5 // 2 + 52, W5 - 62], 6, fill=(161, 43, 35, 255))
d.text((W5 // 2, W5 - 107), "夜宴\n谜局", font=ImageFont.truetype(font_path, 30),
       fill=(247, 239, 226), anchor="mm", spacing=6, align="center")
ic.save(OUT + "web-icon.png")
print("icon saved")
