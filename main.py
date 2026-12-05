#!/usr/bin/env python3
"""Deterministic one-image summary of the day's world news.

Renders NEWS (below) to output/entry.png, 1024x1024, PNG.
No network, no clock, no randomness: running this script twice
produces byte-identical output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

DATE_LABEL = "5 DECEMBER 2026"
DAY_LABEL = "SATURDAY"

STORIES = [
    ("Blast kills five at Russian nuclear centre",
     "An explosion at the Sarov research facility kills five staff. "
     "Officials say radiation levels are normal and there is no public risk."),
    ("Bolton jailed for six months",
     "Former Trump national security adviser John Bolton is sentenced "
     "to six months in prison for mishandling classified material."),
    ("Trump: TSMC to lift US investment to $365bn",
     "President Trump says TSMC will raise its US investment to $365 billion; "
     "the chipmaker puts its current committed total at $265 billion."),
    ("Bitcoin drops below $50,000",
     "Bitcoin falls under $50,000 as mounting encryption-security "
     "concerns rattle crypto markets and fear hits a record low."),
    ("Gukesh held again in chess title match",
     "World champion D Gukesh draws Game 9 against Javokhir Sindarov; "
     "the challenger keeps the lead in the 2026 title match."),
    ("India raises key rate to 6%",
     "The Reserve Bank of India lifts its repo rate by 50 basis points "
     "to 6% in a bid to tame inflation."),
    ("Russian strikes hit Kyiv, 25 killed",
     "Russian airstrikes on Ukraine kill 25 people and damage the "
     "German embassy building in downtown Kyiv."),
]

SOURCES = "Sources: AP, BBC, Reuters, WSJ, The Hindu, Al Jazeera"

W, H = 1024, 1024
BG = (13, 22, 38)        # deep navy
PANEL = (19, 32, 54)     # card navy
GOLD = (212, 175, 55)
WHITE = (245, 247, 250)
MUTED = (176, 190, 208)
LINE = (46, 64, 92)
RED = (224, 82, 82)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
TITLE = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 64)
KICKER = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 24)
HEAD = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 29)
BODY = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 22)
NUM = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 26)
FOOT = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 18)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mx = 56  # margin

    # Header
    d.text((mx, 44), "THE WORLD IN ONE IMAGE", font=KICKER, fill=GOLD)
    d.text((mx, 78), DATE_LABEL, font=TITLE, fill=WHITE)
    d.text((W - mx - d.textlength(DAY_LABEL, font=KICKER), 52),
           DAY_LABEL, font=KICKER, fill=MUTED)
    d.line([(mx, 168), (W - mx, 168)], fill=GOLD, width=3)

    y = 196
    card_h = 100
    gap = 8
    for i, (headline, summary) in enumerate(STORIES, 1):
        d.rounded_rectangle([mx, y, W - mx, y + card_h], radius=10, fill=PANEL)
        d.text((mx + 20, y + 16), "%d" % i, font=NUM, fill=GOLD)
        tx = mx + 64
        tw = W - mx - tx - 20
        d.text((tx, y + 12), headline, font=HEAD, fill=WHITE)
        lines = wrap(d, summary, BODY, tw)[:2]
        ly = y + 50
        for line in lines:
            d.text((tx, ly), line, font=BODY, fill=MUTED)
            ly += 27
        y += card_h + gap

    d.line([(mx, y + 2), (W - mx, y + 2)], fill=LINE, width=1)
    d.text((mx, y + 16), SOURCES, font=FOOT, fill=MUTED)
    d.text((mx, y + 44), "One image. Seven stories. The day, at a glance.",
           font=FOOT, fill=MUTED)

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG")
    # Also write the absolute path the bounty brief names, when possible.
    try:
        os.makedirs("/output", exist_ok=True)
        img.save("/output/entry.png", format="PNG")
    except OSError:
        pass


if __name__ == "__main__":
    main()
