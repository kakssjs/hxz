# -*- coding: utf-8 -*-
"""台词逐行比对：act*.rpy 里的每句台词应能在权威 docx 中找到出处"""
import re, zipfile, unicodedata

BASE = r"D:\chatgpt\hxz"
GAME = BASE + r"\夜宴谜局\game"

with zipfile.ZipFile(BASE + r"\前三幕对话(1).docx") as z:
    xml = z.read("word/document.xml").decode("utf-8")
docx = re.sub(r"<[^>]+>", "", xml)
# 规范化：去空白、统一常见标点
def norm(s):
    s = re.sub(r"\s+", "", s)
    table = str.maketrans({"（": "(", "）": ")", "‘": "'", "’": "'", "“": '"', "”": '"',
                           "—": "-", "…": ".", "：": ":", "；": ";", "，": ",", "。": ".",
                           "！": "!", "？": "?"})
    return s.translate(table)
docx_n = norm(docx)

# 提取 act*.rpy 的台词（字符对象 + narrator 的字符串字面量）
rpy_files = ["act1.rpy", "act2.rpy", "act3.rpy", "script.rpy"]
problems = []
for rf in rpy_files:
    src = open(GAME + "\\" + rf, encoding="utf-8").read()
    for m in re.finditer(r'"([^"\\]{8,})"', src):
        s = m.group(1)
        # 跳过纯 UI/标签行
        if s.startswith(("【", "images/", "videos/", "fonts/", "gui/", "clip_", "#")):
            continue
        # 去掉 {tags} 与 [插值]
        t = re.sub(r"\{[^}]*\}", "", s)
        t = re.sub(r"\[[^\]]*\]", "", t)
        # 台词里常见的前缀括注（动作描述）保留，只比对中文主体
        key = norm(t)
        # 取最长的连续中文片段（≥6字）去 docx 里找
        frags = re.findall(r"[\u4e00-\u9fff]{6,}", key)
        ok = True
        for frag in frags[:1]:
            if frag not in docx_n:
                # 宽一点：试前 8 字
                if frag[:8] not in docx_n:
                    ok = False
        if not ok:
            problems.append((rf, s[:60]))

print("未能在 docx 中定位的台词（前 40 条）：")
for rf, s in problems[:40]:
    print(" [%s] %s" % (rf, s))
print("共", len(problems), "条")
