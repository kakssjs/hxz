# -*- coding: utf-8 -*-
"""生成夜宴古风 UI 装饰素材：垂幡 / 立轴画卷 / 漆盘 / 整屏边框 / 通用漆面板"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

GOLD = (201, 164, 92)
GOLD_DIM = (138, 107, 51)
OUT = r"D:\chatgpt\hxz\夜宴谜局\game\gui\\"

# ---------------------------------------------------------------- 垂幡
W, H = 156, 430
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
# 绢底：纵向渐变 深赭 → 墨
for y in range(H):
    t = y / H
    r = int(38 + (23 - 38) * t)
    g = int(27 + (16 - 27) * t)
    b = int(15 + (8 - 15) * t)
    d.line([(4, y), (W - 4, y)], fill=(r, g, b, 246))
# 中缝绢丝高光
for y in range(H):
    a = int(14 * (1 - abs(y - H / 2) / (H / 2)))
    d.line([(52, y), (104, y)], fill=(255, 236, 200, a))
# 挂边（顶部深条）
d.rectangle([0, 0, W, 3], fill=(10, 7, 4, 255))
# 金包边 + 内衬线
d.line([(2, 0), (2, H)], fill=GOLD + (230,), width=2)
d.line([(W - 3, 0), (W - 3, H)], fill=GOLD + (230,), width=2)
d.line([(6, 6), (6, H - 6)], fill=GOLD_DIM + (150,), width=1)
d.line([(W - 6, 6), (W - 6, H - 6)], fill=GOLD_DIM + (150,), width=1)
# 底部金横杆 + 燕尾坠
d.rectangle([2, 396, W - 3, 402], fill=(26, 17, 9, 255))
d.line([(2, 396), (W - 3, 396)], fill=GOLD + (220,), width=1)
d.line([(2, 402), (W - 3, 402)], fill=GOLD_DIM + (180,), width=1)
# 中央菱形坠
cx, cy = W // 2, 414
d.polygon([(cx, cy - 7), (cx + 6, cy), (cx, cy + 7), (cx - 6, cy)], outline=GOLD + (220,), fill=(26, 17, 9, 255))
# 两侧流苏线
for x in (W // 2 - 34, W // 2 + 34):
    d.line([(x, 404), (x, 424)], fill=GOLD_DIM + (200,), width=2)
    d.line([(x - 3, 424), (x + 3, 424)], fill=GOLD + (160,), width=1)
img.save(OUT + "mm_banner.png")

# ---------------------------------------------------------------- 立轴画卷（右侧）
W2, H2 = 168, 450
img = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

def rod(dd, y0, y1):
    """上下轴杆：深木 + 轴头"""
    dd.rounded_rectangle([10, y0, W2 - 10, y1], radius=(y1 - y0) // 2 - 1, fill=(42, 28, 16, 255))
    dd.line([(14, (y0 + y1) // 2), (W2 - 14, (y0 + y1) // 2)], fill=(74, 51, 28, 255), width=1)
    dd.ellipse([4, (y0 + y1) // 2 - 7, 18, (y0 + y1) // 2 + 7], fill=(58, 40, 22, 255), outline=GOLD_DIM + (180,))
    dd.ellipse([W2 - 18, (y0 + y1) // 2 - 7, W2 - 4, (y0 + y1) // 2 + 7], fill=(58, 40, 22, 255), outline=GOLD_DIM + (180,))

rod(d, 0, 16)
rod(d, 434, 450)
# 绢黄画心
paper_top, paper_bot = 20, 430
d.rectangle([8, paper_top, W2 - 8, paper_bot], fill=(246, 238, 219, 255))
# 贴工笔画（等比缩放内含）
paint = Image.open(r"D:\chatgpt\hxz\夜宴谜局\game\images\cards\hanxizai_gongbi.jpg").convert("RGB")
pw, ph = paint.size
avail_w, avail_h = W2 - 28, paper_bot - paper_top - 16
scale = min(avail_w / pw, avail_h / ph)
paint = paint.resize((max(1, int(pw * scale)), max(1, int(ph * scale))))
px = (W2 - paint.size[0]) // 2
py = paper_top + 8 + (avail_h - paint.size[1]) // 2
img.paste(paint, (px, py))
# 画心内衬金线
d.rectangle([10, paper_top + 2, W2 - 10, paper_bot - 2], outline=(181, 162, 110, 200), width=1)
img.save(OUT + "mm_scroll.png")

# ---------------------------------------------------------------- 菜单漆盘
W3, H3 = 368, 264
img = Image.new("RGBA", (W3, H3), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle([0, 0, W3 - 1, H3 - 1], radius=8, fill=(15, 12, 8, 224))
d.rounded_rectangle([1, 1, W3 - 2, H3 - 2], radius=7, outline=GOLD + (130,), width=1)
d.rounded_rectangle([5, 5, W3 - 6, H3 - 6], radius=5, outline=GOLD + (60,), width=1)
# 四角回纹角标（小 L 金线）
L = 12
for cx, cy, dx, dy in ((14, 14, 1, 1), (W3 - 14, 14, -1, 1), (14, H3 - 14, 1, -1), (W3 - 14, H3 - 14, -1, -1)):
    d.line([(cx, cy), (cx + L * dx, cy)], fill=GOLD + (200,), width=2)
    d.line([(cx, cy), (cx, cy + L * dy)], fill=GOLD + (200,), width=2)
img.save(OUT + "mm_panel.png")

# ---------------------------------------------------------------- 整屏鎏金边框
W4, H4 = 1280, 720
img = Image.new("RGBA", (W4, H4), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rectangle([10, 10, W4 - 11, H4 - 11], outline=GOLD + (90,), width=1)
d.rectangle([17, 17, W4 - 18, H4 - 18], outline=GOLD + (48,), width=1)
for cx, cy in ((10, 10), (W4 - 11, 10), (10, H4 - 11), (W4 - 11, H4 - 11)):
    d.polygon([(cx, cy - 4), (cx + 4, cy), (cx, cy + 4), (cx - 4, cy)], fill=GOLD + (170,))
img.save(OUT + "mm_frame.png")

# ---------------------------------------------------------------- 通用漆面板（game_menu / 确认框 9-patch）
W5, H5 = 96, 96
img = Image.new("RGBA", (W5, H5), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W5 - 1, H5 - 1], fill=(15, 12, 8, 228))
d.rectangle([1, 1, W5 - 2, H5 - 2], outline=GOLD + (140,), width=1)
d.rectangle([6, 6, W5 - 7, H5 - 7], outline=GOLD + (55,), width=1)
img.save(OUT + "gm_panel.png")

print("UI assets generated")
