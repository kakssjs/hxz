# -*- coding: utf-8 -*-
"""校验子集字体覆盖游戏全部文本字符 + 繁体/文本比对审计"""
import glob, re, zipfile
from fontTools.ttLib import TTFont

BASE = r"D:\chatgpt\hxz"
GAME = BASE + r"\夜宴谜局\game"

font = TTFont(GAME + r"\fonts\WenKaiGB.ttf")
cmap = font.getBestCmap()

def texts():
    for f in glob.glob(GAME + r"\**\*.rpy", recursive=True):
        yield f, open(f, encoding="utf-8").read()

missing = {}
for f, src in texts():
    for ch in set(src):
        if ord(ch) >= 0x20 and ord(ch) not in cmap:
            missing.setdefault(f, set()).add(ch)
print("== 子集字体缺字 ==")
if missing:
    for f, cs in missing.items():
        print(" ", f, "".join(sorted(cs)))
else:
    print("  无（全部覆盖）")

# 繁体字扫描：常见繁体专用字
TRAD = "們歲東車馬鳥語書長門開關間問聞閱閉陽陰際隨難雲電飛餘飯館馬驚鳴齊龍龜億員喚喜圓場壞夢媒媽嬰學寬層島嶼嶺幣帶廣廢強徵從志態擁撥據攝敵斷於為爲發見說對時這來個們嗎麽裡後薦術補裝製複視證評詞試話該調談請課誰護變讓贊質賽購贏轉辦農邊達運過遲適選還進遠違連遲遺釋鋼錢鐵門關閒"
TRAD_SET = set(TRAD)
print("== rpy 中的繁体专用字 ==")
hits = 0
for f, src in texts():
    for m in set(src) & TRAD_SET:
        print(" ", f, repr(m), "出现", src.count(m), "次")
        hits += 1
if not hits:
    print("  未发现")

# docx 权威文本 vs rpy 台词比对
with zipfile.ZipFile(BASE + r"\前三幕对话(1).docx") as z:
    xml = z.read("word/document.xml").decode("utf-8")
docx_text = re.sub(r"<[^>]+>", "", xml)
docx_chars = set(docx_text)

print("== docx 有而全 rpy 没有的字（可能漏抄/被改写） ==")
all_rpy = "".join(src for _, src in texts())
only_docx = docx_chars - set(all_rpy)
only_docx = {c for c in only_docx if ord(c) >= 0x20 and not c.isspace()}
print(" ", "".join(sorted(only_docx)) if only_docx else "无")
