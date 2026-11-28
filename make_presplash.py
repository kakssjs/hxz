# -*- coding: utf-8 -*-
"""夜宴谜局网页加载页 v2：原画 → 3D 宴会同景渐变融合 + 底部标题带
用游戏自己的开场演出画面（18.mp4 原画帧 / 1409ea 宴会帧），与游戏直接相关。"""
from PIL import Image, ImageDraw, ImageFont

font_path = r"D:\chatgpt\hxz\夜宴谜局\game\fonts\WenKaiGB.ttf"
GOLD = (201, 164, 92)
W, H = 1280, 720

painting = Image.open(r"D:\chatgpt\hxz\_webtemp\frame_painting.png").convert("RGB").resize((W, H))
hall = Image.open(r"D:\chatgpt\hxz\_webtemp\frame_banquet.png").convert("RGB").resize((W, H))

# 左右渐变融合：左 1/3 全原画，右 1/3 全 3D，中间柔过渡
mask = Image.new("L", (W, H))
for x in range(W):
    t = (x - 280) / 700.0
    v = max(0, min(255, int(t * 255)))
    for y in range(H):
        mask.putpixel((x, y), v)
img = Image.composite(hall, painting, mask)
d = ImageDraw.Draw(img, "RGBA")

# 整体压暗 + 底部渐黑（标题带）
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
do = ImageDraw.Draw(ov)
for y in range(H):
    if y < 360:
        a = int(70 * (1 - y / 360.0))
    else:
        a = int(70 + 165 * ((y - 360) / 360.0) ** 1.3)
    do.line([(0, y), (W, y)], fill=(8, 6, 4, a))
img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# 整屏金线框 + 菱角
d.rectangle([16, 16, W - 17, H - 17], outline=GOLD + (130,), width=1)
d.rectangle([26, 26, W - 27, H - 27], outline=GOLD + (60,), width=1)
for cx, cy in ((16, 16), (W - 17, 16), (16, H - 17), (W - 17, H - 17)):
    d.polygon([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)], fill=GOLD + (200,))

# 底部标题带：主标题 + 朱印 + 副题（居中）
f80 = ImageFont.truetype(font_path, 80)
title = "夜宴谜局"
tw = 80 * len(title) + 16 * (len(title) - 1)  # 字距 16
tx0 = (W - tw) // 2
ty = 548
x = tx0
for ch in title:
    d.text((x + 40, ty), ch, font=f80, fill=(240, 226, 189), anchor="mm",
           stroke_width=2, stroke_fill=(10, 7, 4))
    x += 96
# 朱印（标题右侧）
sx, sy = x + 26, ty - 34
d.rounded_rectangle([sx, sy, sx + 68, sy + 68], 6, fill=(161, 43, 35, 255))
d.text((sx + 34, sy + 34), "夜宴\n谜局", font=ImageFont.truetype(font_path, 24),
       fill=(247, 239, 226), anchor="mm", spacing=5, align="center")
print("title span:", tx0, "->", sx + 68)

# 副题
d.text((W // 2, 648), "改编自五代顾闳中《韩熙载夜宴图》　互动搜证推理",
       font=ImageFont.truetype(font_path, 17), fill=(196, 182, 148), anchor="mm",
       stroke_width=1, stroke_fill=(10, 7, 4, 180))

img.save(r"D:\chatgpt\hxz\夜宴谜局\web-presplash.jpg", quality=90)
print("presplash v2 saved")
