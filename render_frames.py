#!/usr/bin/env python3
"""Render the prompt + code frames for 'Paddle Panic' (post-x-the-agent-builds-a-game).
1080x1920, ink background, make.fun magenta accents. All text is real:
the prompt is the one prompt this game was built from; the code lines are
verbatim lines from paddle-panic.html (wrapped, never edited).
Structure: 5 prompt frames (1s each) + 4 code frames (1s each) + 1 title
frame (1s) = 10s, then 13s of real gameplay frames, then the press end card
over the last 2.5s (applied by ffmpeg, not here).
"""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
INK = (25, 20, 25)
MAGENTA = (196, 28, 131)
WHITE = (255, 255, 255)
GREY = (150, 142, 150)
DIM = (90, 84, 90)
CYAN = (46, 196, 182)
YELLOW = (255, 209, 102)
PINK = (255, 95, 162)

F_BIG = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_MED = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F_MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

os.makedirs("frames", exist_ok=True)

def font(path, size):
    return ImageFont.truetype(path, size)

def centre(draw, y, text, fnt, fill):
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw = bb[2] - bb[0]
    draw.text(((W - tw) / 2 - bb[0], y), text, font=fnt, fill=fill)

def base():
    img = Image.new("RGB", (W, H), INK)
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        r = int(INK[0] + (60 - INK[0]) * max(0, t - 0.75) / 0.25 * 0.55)
        g = int(INK[1] + (10 - INK[1]) * max(0, t - 0.75) / 0.25 * 0.55)
        b = int(INK[2] + (50 - INK[2]) * max(0, t - 0.75) / 0.25 * 0.55)
        draw.line([(0, y), (W, y)], fill=(r, g, b))
    return img, draw

def header(draw, kicker, title):
    centre(draw, 110, kicker, font(F_MONO_B, 44), MAGENTA)
    centre(draw, 180, title, font(F_BIG, 78), WHITE)

def progress(draw, frac, label):
    bar_y = H - 90
    draw.rectangle([70, bar_y, W - 70, bar_y + 14], fill=DIM)
    draw.rectangle([70, bar_y, 70 + int((W - 140) * frac), bar_y + 14], fill=MAGENTA)
    centre(draw, H - 160, label, font(F_MONO, 36), GREY)

PROMPT = ("Build a tiny Breakout game in one self-contained HTML file: neon style "
          "on a dark background, paddle at the bottom controlled by mouse or "
          "arrow keys, a ball that bounces off walls, paddle and bricks, five "
          "rows of coloured bricks, a score counter, lives, and a twist — every "
          "brick broken makes the ball a little faster and the paddle a little "
          "shorter. Show 'GAME OVER' when lives run out and 'YOU WIN' when all "
          "bricks are cleared. No external files, no network.")

prompt_lines = textwrap.wrap(PROMPT, width=32)
print("prompt lines:", len(prompt_lines))

# --- prompt frames: 5 x 1s, cumulative reveal ---
per = (len(prompt_lines) + 4) // 5
for i in range(5):
    img, draw = base()
    header(draw, "ONE PROMPT", "THE AGENT BUILDS")
    shown = prompt_lines[: (i + 1) * per]
    y = 360
    for ln in shown:
        draw.text((70, y), ln, font=font(F_MED, 52), fill=WHITE)
        y += 74
    # blinking caret after last shown line
    if i < 4:
        last = shown[-1] if shown else ""
        bb = draw.textbbox((70, y - 74), last, font=font(F_MED, 52))
        draw.rectangle([bb[2] + 12, y - 74 + 6, bb[2] + 24, y - 74 + 58], fill=MAGENTA)
    else:
        centre(draw, y + 40, "— one prompt. that's the whole brief. —",
               font(F_MONO, 36), CYAN)
    progress(draw, (i + 1) / 10.0, "PROMPT  •  1 OF 1")
    img.save(f"frames/prompt-{i}.png")
    print(f"frames/prompt-{i}.png lines={len(shown)}")

# --- code frames: verbatim lines from paddle-panic.html ---
with open("paddle-panic.html") as f:
    srclines = [l.rstrip("\n") for l in f]
# pick real lines: HTML skeleton (1-14) + JS setup consts (29-40)
pick = list(range(1, 15)) + list(range(29, 41))
code_src = []
for n in pick:
    ln = srclines[n - 1]
    code_src.extend(textwrap.wrap(ln, width=48, subsequent_indent="  ") or [""])
code_src = code_src[:28]
print("code lines:", len(code_src))

for i in range(4):
    img, draw = base()
    header(draw, "THE AGENT WORKING", "WRITING THE GAME")
    shown = code_src[: (i + 1) * 7]
    y = 340
    for ln in shown:
        col = PINK if ln.strip().startswith(("/*", "*", "*/")) else (
              CYAN if ln.strip().startswith(("const", "let", "function")) else WHITE)
        draw.text((60, y), ln, font=font(F_MONO, 30), fill=col)
        y += 42
    centre(draw, 1620, "paddle-panic.html  •  written in this session",
           font(F_MONO, 34), GREY)
    progress(draw, (5 + i + 1) / 10.0, "CODE  •  FROM THE REAL FILE")
    img.save(f"frames/code-{i}.png")
    print(f"frames/code-{i}.png lines={len(shown)}")

# --- title frame before gameplay ---
img, draw = base()
centre(draw, 700, "IT RUNS.", font(F_BIG, 200), WHITE)
centre(draw, 940, "built from one prompt —", font(F_MED, 56), CYAN)
centre(draw, 1020, "now watch it play itself", font(F_MED, 56), CYAN)
centre(draw, 1200, "come build yours on make.fun", font(F_MONO_B, 44), MAGENTA)
progress(draw, 1.0, "GAMEPLAY  •  REAL, RECORDED IN-SESSION")
img.save("frames/title.png")
print("frames/title.png")

# concat list: prompt 5x1s, code 4x1s, title 1s, gameplay 130 x 0.1s
with open("frames/concat.txt", "w") as f:
    for i in range(5):
        f.write(f"file 'prompt-{i}.png'\nduration 1.0\n")
    for i in range(4):
        f.write(f"file 'code-{i}.png'\nduration 1.0\n")
    f.write("file 'title.png'\nduration 1.0\n")
    for i in range(130):
        f.write(f"file '../gameplay/frame-{i:03d}.png'\nduration 0.1\n")
    f.write("file '../gameplay/frame-129.png'\n")
print("wrote frames/concat.txt — total 10 + 13 = 23.0s")
