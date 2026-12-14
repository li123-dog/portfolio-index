# -*- coding: utf-8 -*-
"""生成 1200x630 社交分享封面 og-cover.png（深色落日风）"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 1200, 630
BG_TOP = (16, 26, 36)
BG_BOT = (7, 11, 16)
HORIZON = 470

base = Image.new("RGB", (W, H), BG_BOT)
d = ImageDraw.Draw(base)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(BG_TOP[i] * (1 - t) + BG_BOT[i] * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

CX, CY, R = 946, 372, 104

# 落日辉光（screen 混合，保留背景层次）
glow = Image.new("RGB", (W, H), (0, 0, 0))
gd = ImageDraw.Draw(glow)
for mult, val in [(1.0, (150, 62, 30)), (1.7, (78, 30, 14)), (2.6, (34, 14, 8))]:
    r = int(R * mult)
    gd.ellipse([CX - r, CY - r, CX + r, CY + r], fill=val)
glow = glow.filter(ImageFilter.GaussianBlur(58))
base = ImageChops.screen(base, glow)
d = ImageDraw.Draw(base)

# 太阳本体（带一点上暖下淡的渐变）
sun = Image.new("RGB", (2 * R, 2 * R), (0, 0, 0))
sd = ImageDraw.Draw(sun)
for y in range(2 * R):
    t = y / (2 * R - 1)
    c = (int(255 * (1 - t * .12)), int(150 - t * 52), int(92 - t * 40))
    sd.line([(0, y), (2 * R, y)], fill=c)
mask = Image.new("L", (2 * R, 2 * R), 0)
ImageDraw.Draw(mask).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(1))
base.paste(sun, (CX - R, CY - R), mask)
d = ImageDraw.Draw(base)

# 海平线与倒影
d.line([(0, HORIZON), (W, HORIZON)], fill=(63, 169, 245), width=2)
for w_, y_, col in [(700, 505, (58, 140, 200)), (470, 540, (44, 108, 158)), (250, 572, (34, 84, 126))]:
    d.line([(CX - w_ // 2, y_), (CX + w_ // 2, y_)], fill=col, width=2)

# 字体
def load(size, bold=False):
    cands = ["C:/Windows/Fonts/msyhbd.ttc", "C:/Windows/Fonts/msyh.ttc"] if bold else \
            ["C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/msyhbd.ttc", "C:/Windows/Fonts/simhei.ttf"]
    for p in cands:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

f_small = load(25)
f_title = load(64, bold=True)
f_latin = load(21)
f_sub = load(26)

# 左上：身份
d.text((82, 70), "李岩松  ·  海口经济学院 雅和设计工程学院  ·  城乡规划", font=f_small, fill=(150, 167, 184))
d.line([(82, 114), (206, 114)], fill=(255, 122, 69), width=3)

# 主标题
d.text((82, 152), "在线作品索引", font=f_title, fill=(242, 247, 251))
d.text((84, 232), "PORTFOLIO   I N D E X", font=f_latin, fill=(232, 182, 76))

# 分隔细线
d.line([(84, 288), (560, 288)], fill=(40, 56, 72), width=2)

# 副标题两行
d.text((82, 312), "网页叙事 · 三维模型 · 生成式实验 · 方法记录", font=f_sub, fill=(158, 176, 192))
d.text((82, 356), "六个在线作品，收进同一张索引", font=f_sub, fill=(120, 138, 156))

# 底部
d.line([(82, 560), (1118, 560)], fill=(32, 45, 58), width=1)
d.text((82, 578), "github.com/li123-dog", font=f_latin, fill=(232, 182, 76))

img = base
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "og-cover.png"), "PNG", optimize=True)
print("saved og-cover.png")
