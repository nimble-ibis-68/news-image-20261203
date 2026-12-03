#!/usr/bin/env python3
"""Compose the 3 December 2026 world-news front page (1024x1024 PNG).

Draws a newspaper front page: masthead, dateline, a generated hero photo of
Kim Jong Un's armoured train arriving in Beijing, and four more verified
3 December stories (US Senate Epstein bill, India delimitation bill, Trump's
$1.5tn military budget ask, California storm), plus a Huang/Congress strip.
All text is drawn with PIL so every letter is exact - no garbled text.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "news-image-assets")

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (18, 18, 18)
RED = (166, 25, 46)
GREY = (90, 86, 78)
MARGIN = 40


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def crop_to(img, tw, th, y_bias=0.5):
    """Centre-crop img to the target aspect (y_bias shifts the window)."""
    sw, sh = img.size
    target = tw / th
    if sw / sh > target:  # too wide: crop width
        nw = int(sh * target)
        x0 = (sw - nw) // 2
        return img.crop((x0, 0, x0 + nw, sh)).resize((tw, th), Image.LANCZOS)
    nw_h = int(sw / target)
    y0 = int((sh - nw_h) * y_bias)
    return img.crop((0, y0, sw, y0 + nw_h)).resize((tw, th), Image.LANCZOS)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # --- top red rule + masthead ---
    d.rectangle([0, 0, W, 10], fill=RED)
    f_mast = font(SERIF_B, 66)
    d.text((W // 2, 22), "THE WORLD TODAY", font=f_mast, fill=INK, anchor="ma")

    # --- dateline band ---
    d.line([(MARGIN, 104), (W - MARGIN, 104)], fill=INK, width=2)
    f_date = font(SANS_B, 34)
    d.text((W // 2, 114), "THURSDAY, 3 DECEMBER 2026", font=f_date, fill=INK, anchor="ma")
    d.line([(MARGIN, 158), (W - MARGIN, 158)], fill=INK, width=2)

    # --- hero photo ---
    hero = Image.open(os.path.join(ASSETS, "hero-beijing-train.png")).convert("RGB")
    hero = crop_to(hero, 944, 360, y_bias=0.42)
    page.paste(hero, (MARGIN, 170))
    f_cap = font(SERIF_I, 19)
    d.text((MARGIN, 536), "Kim Jong Un's armoured train arrives in Beijing for his first state visit to China in 15 years.",
           font=f_cap, fill=GREY)

    # --- lead headline + subhead ---
    f_head = font(SERIF_B, 58)
    d.text((W // 2, 564), "KIM ARRIVES IN BEIJING", font=f_head, fill=INK, anchor="ma")
    f_sub = font(SANS_R, 23)
    sub = "North Korean leader begins first state visit to China in 15 years — Xi pledges tighter ties"
    lines = wrap(d, sub, f_sub, 944)
    y = 636
    for ln in lines:
        d.text((W // 2, y), ln, font=f_sub, fill=INK, anchor="ma")
        y += 30

    d.line([(MARGIN, 704), (W - MARGIN, 704)], fill=INK, width=2)

    # --- story grid: two illustrated, two text-only ---
    stories = [
        dict(kicker="UNITED STATES", head="Senate passes Epstein files bill",
             sub="Unanimous vote sends disclosure bill to Trump", img="thumb-capitol.png"),
        dict(kicker="WEATHER", head="Storm batters California",
             sub="Floods and mudslides swamp Los Angeles", img="thumb-flood.png"),
        dict(kicker="INDIA", head="India votes to expand parliament",
             sub="Lok Sabha passes delimitation bill: 850 seats, 33% for women", img=None),
        dict(kicker="DEFENCE", head="Trump seeks $1.5 trillion military budget",
             sub="President urges Congress to match China", img=None),
    ]
    f_kick = font(SANS_B, 19)
    f_h2 = font(SERIF_B, 27)
    f_s2 = font(SANS_R, 19)
    cell_w, cell_h = 462, 128
    for i, s in enumerate(stories):
        cx = MARGIN + (i % 2) * (cell_w + 20)
        cy = 718 + (i // 2) * (cell_h + 14)
        tx = cx
        if s["img"]:
            th = Image.open(os.path.join(ASSETS, s["img"])).convert("RGB")
            th = crop_to(th, 150, cell_h, y_bias=0.5)
            page.paste(th, (cx, cy))
            tx = cx + 162
            tw = cell_w - 162
        else:
            d.rectangle([cx, cy + 4, cx + 6, cy + cell_h - 4], fill=RED)
            tx = cx + 18
            tw = cell_w - 18
        d.text((tx, cy), s["kicker"], font=f_kick, fill=RED)
        y = cy + 26
        for ln in wrap(d, s["head"], f_h2, tw):
            d.text((tx, y), ln, font=f_h2, fill=INK)
            y += 32
        for ln in wrap(d, s["sub"], f_s2, tw):
            d.text((tx, y), ln, font=f_s2, fill=GREY)
            y += 24

    # --- bottom strip ---
    d.line([(MARGIN, 988), (W - MARGIN, 988)], fill=INK, width=1)
    f_bot = font(SANS_B, 17)
    d.text((W // 2, 994), "ALSO TODAY: Nvidia chief Jensen Huang faces Congress over China chip claims",
           font=f_bot, fill=INK, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    page.save(out, "PNG", optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
