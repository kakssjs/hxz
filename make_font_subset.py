# -*- coding: utf-8 -*-
"""从游戏全部文本提取用字 → fontTools 子集化霞鹜文楷 GB → 覆盖率校验"""
import os, re, zipfile, glob

BASE = r"D:\chatgpt\hxz"
GAME = BASE + r"\夜宴谜局\game"

chars = set()

# 1. 游戏 rpy（含 tl 翻译）
for f in glob.glob(GAME + r"\**\*.rpy", recursive=True):
    chars.update(open(f, encoding="utf-8").read())

# 2. 权威剧本 docx（word/document.xml 去标签）
docx = BASE + r"\前三幕对话(1).docx"
with zipfile.ZipFile(docx) as z:
    xml = z.read("word/document.xml").decode("utf-8")
chars.update(re.sub(r"<[^>]+>", "", xml))

# 3. 其他文档（第四五幕将来出自大纲，把项目文档也纳入余量）
for f in ["工作大纲.md", "工作流.md", "README.md", "素材对照表.md"]:
    chars.update(open(BASE + "\\" + f, encoding="utf-8").read())

# 4. ASCII 可打印 + 常用全角/中文标点 + 特殊符号
for c in range(0x20, 0x7F):
    chars.add(chr(c))
chars.update("，。！？：；、""''《》〈〉（）【】〔〕—…·～＄％＋－＝＜＞＆＠＿＊＃　")
chars.update("「」『』◆◇○●▲△■□★☆✦✧▸►▶◀‧•")
chars.update("{}[]()<>=+-*/%$#@!&|~^'\"_:;,.?\\\n\r\t\v\f")
chars.update("「」『』。、．：；！？％＋")

# 5. GB2312 全字集（后续剧本/台词的余量）
for hi in range(0xB0, 0xF8):
    for lo in range(0xA1, 0xFF):
        try:
            chars.add(bytes([hi, lo]).decode("gb2312"))
        except Exception:
            pass

# 只保留 fontTools 能安全处理的字符（去控制字符）
chars = {c for c in chars if ord(c) >= 0x20 or c in "\n\r\t"}
text = "".join(sorted(chars))
open(BASE + r"\_webtemp\subset_chars.txt", "w", encoding="utf-8").write(text)
print("charset size:", len(chars))
