# -*- coding: utf-8 -*-
"""人物介绍卡生成：从 char_N.webm 中段抽帧，白底转透明，裁出半身像。
输出到 game/images/intro/<tag>.png（约 500x650，含瘦边）。
映射按 素材对照表.md：0李姬 1郎粲 2韩熙载 3朱铣 4李家明 5德明 6韩熙载坐姿 7王屋山 8郎粲备用 9韩熙载特写 10李家明备用 11德明合掌 12李家明备用
"""
import os
import subprocess
import tempfile

from PIL import Image

ROOT = r"D:\chatgpt\hxz"
VID = os.path.join(ROOT, "夜宴谜局", "game", "videos")
OUT = os.path.join(ROOT, "夜宴谜局", "game", "images", "intro")
os.makedirs(OUT, exist_ok=True)

# tag -> (webm 序号, 抽帧比例 0~1)；横版视频用全身站姿帧
PLAN = {
    "liji":       ("char_0", 0.5),
    "lang":       ("char_1", 0.5),
    "han":        ("char_6", 0.5),
    "zhu":        ("char_3", 0.5),
    "lijiaming":  ("char_4", 0.5),
    "deming":     ("char_5", 0.5),
    "wangwushan": ("char_7", 0.3),
    "shuya":      ("char_8", 0.5),
}


def grab(webm, t_frac):
    """从 webm 的 t_frac 比例处抽一帧到临时 png。"""
    fd, tmp = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", os.path.join(VID, webm + ".webm")],
        capture_output=True, text=True, check=True)
    dur = float(probe.stdout.strip())
    ts = dur * t_frac
    subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", str(ts), "-i", os.path.join(VID, webm + ".webm"),
         "-frames:v", "1", "-y", tmp], check=True)
    return tmp


def white_to_alpha(im):
    """白底（含浅灰阴影）转透明：按亮度计算 alpha，保留彩色。
    背景有渐变灰影，用基于离中心距离的动态阈值。"""
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    cx, cy = w / 2, h * 0.45
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            lum = (r + g + b) / 3
            sat = max(r, g, b) - min(r, g, b)
            # 距中心的归一化距离，角落阈值更高（角落底色更暗）
            dist = ((x - cx) / w) ** 2 + ((y - cy) / h) ** 2
            thr = 190 + min(45, int(dist * 90))
            if lum > thr and sat < 26:
                px[x, y] = (r, g, b, 0)
            elif lum > thr - 25 and sat < 36:
                alpha = int(max(0, min(255, (thr - lum) / 25 * 255)))
                px[x, y] = (r, g, b, alpha)
    return im


def crop_content(im, pad=20):
    bbox = im.getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - pad); y0 = max(0, y0 - pad)
    x1 = min(im.width, x1 + pad); y1 = min(im.height, y1 + pad)
    return im.crop((x0, y0, x1, y1))


def main():
    for tag, (webm, frac) in PLAN.items():
        tmp = grab(webm, frac)
        with Image.open(tmp) as im:
            im.load()
        os.remove(tmp)
        im = white_to_alpha(im)
        im = crop_content(im)
        # 限制尺寸
        im.thumbnail((520, 700), Image.LANCZOS)
        out = os.path.join(OUT, tag + ".png")
        im.save(out)
        print(tag, webm, im.size)


if __name__ == "__main__":
    main()
