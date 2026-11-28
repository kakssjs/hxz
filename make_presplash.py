# -*- coding: utf-8 -*-
"""夜宴谜局加载/启动/主菜单背景生成脚本。
来源：素材/原画/hxz_original_painting.jpg（高清《韩熙载夜宴图》原画扫描）。
生成三张 1280x720 图：
  1. 夜宴谜局/web-presplash.jpg          网页加载主视觉（压暗 + 底部标题带 + 金线框）
  2. 夜宴谜局/game/gui/ancient_painting.jpg  启动古画（轻微压暗）
  3. 夜宴谜局/game/gui/main_menu_still.jpg   主菜单新画静帧（压暗渐变，保证菜单可读）
运行：python make_presplash.py
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
PAINTING = os.path.join(ROOT, "素材", "原画", "hxz_original_painting.jpg")
GAME_DIR = os.path.join(ROOT, "夜宴谜局")
OUT_PRESPLASH = os.path.join(GAME_DIR, "web-presplash.jpg")
OUT_SPLASH = os.path.join(GAME_DIR, "game", "gui", "ancient_painting.jpg")
OUT_MENU = os.path.join(GAME_DIR, "game", "gui", "main_menu_still.jpg")
FONT_PATH = os.path.join(GAME_DIR, "game", "fonts", "WenKaiGB.ttf")
GOLD = (201, 164, 92)
W, H = 1280, 720


def load_painting():
    """读取高清原画；不存在时报错并提示放置路径。"""
    if not os.path.exists(PAINTING):
        raise SystemExit("找不到原画素材：%s" % PAINTING)
    return Image.open(PAINTING).convert("RGB")


def letterbox_720(img, bg=(12, 9, 6)):
    """保持原画完整（不裁切）：按宽 1280 等比缩放（约 1.92 倍放大，保留原画细节），
    上下以深绢色填充，横卷完整呈现于画面中央。"""
    scale = W / img.width
    h = min(H, round(img.height * scale))
    img = img.resize((W, h), Image.LANCZOS)
    img = img.filter(ImageFilter.UnsharpMask(radius=1.6, percent=90, threshold=2))
    canvas = Image.new("RGB", (W, H), bg)
    canvas.paste(img, (0, (H - h) // 2))
    return canvas


def save_jpeg(img, path):
    """高质量保存：quality 95 + 4:4:4 无色度抽样，避免细节发闷。"""
    img.save(path, quality=95, subsampling=0)
    print("saved:", path)


def darken(img, top_a=70, mid_y=360):
    """整体压暗 + 下半渐黑，返回 RGB 图。"""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    do = ImageDraw.Draw(ov)
    for y in range(H):
        if y < mid_y:
            a = int(top_a * (1 - y / float(mid_y)))
        else:
            a = int(top_a + 165 * ((y - mid_y) / float(H - mid_y)) ** 1.3)
        do.line([(0, y), (W, y)], fill=(8, 6, 4, a))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")


def frame(img):
    """整屏金线框 + 菱角。"""
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([16, 16, W - 17, H - 17], outline=GOLD + (130,), width=1)
    d.rectangle([26, 26, W - 27, H - 27], outline=GOLD + (60,), width=1)
    for cx, cy in ((16, 16), (W - 17, 16), (16, H - 17), (W - 17, H - 17)):
        d.polygon([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)], fill=GOLD + (200,))
    return img


def make_presplash(img):
    """网页加载页：压暗 + 金线框 + 底部标题带。"""
    img = frame(darken(img))
    d = ImageDraw.Draw(img, "RGBA")

    # 底部标题带：主标题 + 朱印 + 副题（居中）
    f80 = ImageFont.truetype(FONT_PATH, 80)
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
    d.text((sx + 34, sy + 34), "夜宴\n谜局", font=ImageFont.truetype(FONT_PATH, 24),
           fill=(247, 239, 226), anchor="mm", spacing=5, align="center")

    # 副题
    d.text((W // 2, 648), "改编自五代顾闳中《韩熙载夜宴图》　互动搜证推理",
           font=ImageFont.truetype(FONT_PATH, 17), fill=(196, 182, 148), anchor="mm",
           stroke_width=1, stroke_fill=(10, 7, 4, 180))

    save_jpeg(img, OUT_PRESPLASH)
    print("presplash done")


def make_splash(img):
    """启动古画：仅轻度压暗，突出原画细节。"""
    img = darken(img, top_a=40)
    save_jpeg(img, OUT_SPLASH)
    print("splash done")


def make_menu(img):
    """主菜单静帧：上半轻压暗、下半渐黑，保证竖排标题与菜单文字可读。"""
    img = darken(img, top_a=90, mid_y=280)
    save_jpeg(img, OUT_MENU)
    print("menu done")


def main():
    img = letterbox_720(load_painting())
    make_presplash(img.copy())
    make_splash(img.copy())
    make_menu(img.copy())


if __name__ == "__main__":
    main()
