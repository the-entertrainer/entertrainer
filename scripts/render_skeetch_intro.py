#!/usr/bin/env python3
"""
Reusable, Goofy & Funny Unified Start Title Screen Intro for "Skeetch Explains" (1280x720, 24 fps).
Designed to be prepended to any Skeetch Explains episode (3.8 seconds, crisp hand-drawn felt-tip marker style
with 12fps-on-2s authentic line boil, goofy peeking Skeetch gag, tipping 'C' marker bonk, and bouncy tagline!).

Outputs:
  - public/videos/elevate/skeetch-explains-intro.mp4
  - public/videos/elevate/skeetch-explains-intro-poster.jpg
  - /tmp/skeetch_intro_qa.png (6-frame QA contact sheet)
"""

import math
import subprocess
from pathlib import Path
import cairo
import numpy as np
from PIL import Image

W, H = 1280, 720
FPS = 24
DUR = 3.8
N_FRAMES = int(round(DUR * FPS))  # 91 frames

REPO = Path("/working_dir/c_fa70cc66f245d7fb/artifacts/file_generation/ttl=63d/intermediate/entertrainer")
OUT_MP4 = REPO / "public/videos/elevate/skeetch-explains-intro.mp4"
OUT_POSTER = REPO / "public/videos/elevate/skeetch-explains-intro-poster.jpg"
QA_PNG = Path("/tmp/skeetch_intro_qa.png")

# Hand-drawn marker sketchbook palette (warm paper + green board frame + felt-tip ink)
PAPER = (0.985, 0.968, 0.922)     # warm cream sketchpad
INK = (0.09, 0.09, 0.11)          # thick black felt-tip marker
SUN = (1.00, 0.83, 0.23)          # playful marker yellow
CORAL = (0.94, 0.35, 0.24)        # goofy coral red
TEAL = (0.11, 0.65, 0.59)         # chalkboard teal
BOARD = (0.11, 0.28, 0.21)        # classic green chalkboard
WOOD = (0.58, 0.38, 0.20)


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def ease_out_back(x: float) -> float:
    x = clamp01(x)
    return 1.0 + 2.70158 * ((x - 1.0) ** 3) + 1.70158 * ((x - 1.0) ** 2)


def ease_out_cubic(x: float) -> float:
    x = clamp01(x)
    return 1.0 - (1.0 - x) ** 3


def jitter(seed: int, boil_step: int, amp=2.2) -> float:
    return math.sin(seed * 12.9898 + boil_step * 78.233) * amp


def wobbly_line(ctx, x0, y0, x1, y1, boil, seed=1, amp=2.4, segs=8):
    ctx.new_path()
    for i in range(segs + 1):
        u = i / float(segs)
        x = x0 + (x1 - x0) * u + (0 if i in (0, segs) else jitter(seed + i * 7, boil, amp))
        y = y0 + (y1 - y0) * u + (0 if i in (0, segs) else jitter(seed + i * 13 + 3, boil, amp))
        if i == 0:
            ctx.move_to(x, y)
        else:
            ctx.line_to(x, y)
    ctx.stroke()


def draw_goofy_skeetch(ctx, cx, cy, scale, boil, t, eye_look_x=0.0, eye_look_y=0.0, mouth_mode="grin", marker_bonk=0.0):
    """Hand-drawn Graham-Shaw-inspired goofy cartoon Skeetch peeking in with giant felt-tip marker!"""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(scale, scale)

    # Goofy bouncy head wobble
    head_rot = math.sin(t * 7.5) * 0.06 + marker_bonk * -0.14
    ctx.rotate(head_rot)

    # Spiky hand-drawn hair tuft on top
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(6.5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for idx, (dx, dy) in enumerate([(-26, -86), (-4, -104), (20, -90)]):
        wobbly_line(ctx, dx * 0.4, -64, dx, dy, boil, seed=40 + idx, amp=2.0, segs=4)

    # Round goofy head (cream fill + chunky marker outline)
    ctx.new_path()
    ctx.arc(jitter(1, boil, 1.5), jitter(2, boil, 1.5), 68, 0, 2 * math.pi)
    ctx.set_source_rgb(*PAPER)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(7.0)
    ctx.stroke()

    # Big asymmetrical googly eyes! (left huge, right slightly smaller & cheeky)
    for side, rad, ox, oy in ((-1, 22, -23, -12), (1, 17, 22, -16)):
        ctx.new_path()
        ctx.arc(ox + jitter(10 + side, boil, 1.0), oy, rad, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5.0)
        ctx.stroke()
        # Pupils darting around
        px = ox + eye_look_x * (rad * 0.36)
        py = oy + eye_look_y * (rad * 0.36)
        ctx.new_path()
        ctx.arc(px, py, 6.5, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.fill()

    # Goofy upturned nose squiggle
    ctx.new_path()
    ctx.move_to(-2, 0)
    ctx.curve_to(14, 4, 14, 16, -2, 16)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5.0)
    ctx.stroke()

    # Expressive goofy mouth (big toothy grin or surprised O)
    if mouth_mode == "oops":
        ctx.new_path()
        ctx.arc(2, 34, 15, 0, 2 * math.pi)
        ctx.set_source_rgb(*CORAL)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5.0)
        ctx.stroke()
    else:
        ctx.new_path()
        ctx.move_to(-32, 24)
        ctx.curve_to(-14, 54, 22, 54, 34, 22)
        ctx.close_path()
        ctx.set_source_rgb(*CORAL)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5.0)
        ctx.stroke()
        # Silly single buck-tooth / bright grin strip
        ctx.rectangle(-16, 25, 32, 10)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()

    # Chunky black felt-tip marker held in right hand (swings up to bonk the tipping letter!)
    ctx.save()
    ctx.translate(76, 18)
    ctx.rotate(-0.55 - marker_bonk * 0.95)
    # Marker barrel
    ctx.set_source_rgb(*SUN)
    ctx.rectangle(-12, -78, 24, 78)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5.0)
    ctx.stroke()
    # Felt tip nib
    ctx.new_path()
    ctx.move_to(-10, -78)
    ctx.line_to(0, -104)
    ctx.line_to(10, -78)
    ctx.close_path()
    ctx.set_source_rgb(*INK)
    ctx.fill()
    # Hand fingers gripping marker
    ctx.new_path()
    ctx.arc(0, -14, 17, 0, 2 * math.pi)
    ctx.set_source_rgb(*PAPER)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5.0)
    ctx.stroke()
    ctx.restore()

    ctx.restore()


def draw_star_doodle(ctx, cx, cy, r, col, boil, seed):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(jitter(seed, boil, 0.14))
    ctx.new_path()
    for i in range(10):
        ang = i * (math.pi / 5) - math.pi * 0.5
        rad = r if i % 2 == 0 else r * 0.44
        px, py = math.cos(ang) * rad, math.sin(ang) * rad
        if i == 0:
            ctx.move_to(px, py)
        else:
            ctx.line_to(px, py)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.restore()


def render_frame(fi: int) -> bytes:
    t = fi / float(FPS)
    boil = fi // 2  # authentic 12fps-on-2s hand-drawn line boil!

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)

    # Sketchpad warm cream background + subtle ruled notebook lines
    ctx.set_source_rgb(*PAPER)
    ctx.paint()
    ctx.set_source_rgba(0.18, 0.45, 0.72, 0.09)
    ctx.set_line_width(1.6)
    for y in range(72, H, 46):
        ctx.new_path()
        ctx.move_to(0, y)
        ctx.line_to(W, y)
        ctx.stroke()

    # Hand-drawn sketchy outer doodle frame
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5.5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    wobbly_line(ctx, 42, 38, W - 42, 38, boil, seed=1, amp=2.8)
    wobbly_line(ctx, W - 42, 38, W - 42, H - 38, boil, seed=2, amp=2.8)
    wobbly_line(ctx, W - 42, H - 38, 42, H - 38, boil, seed=3, amp=2.8)
    wobbly_line(ctx, 42, H - 38, 42, 38, boil, seed=4, amp=2.8)

    # Beat 1 (0.00 - 0.75s): Skeetch pops up goofily from bottom!
    pop = ease_out_back(clamp01(t / 0.55))
    skeetch_y = (H + 140) - pop * 225

    # Beat 2 (0.65 - 1.95s): "SKEETCH" slams in letter-by-letter, but the 'C' tips sideways (oops!)
    # Beat 3 (1.55 - 2.15s): Skeetch bonks the tipping 'C' upright with his giant marker!
    bonk = 0.0
    if 1.50 <= t <= 2.05:
        bonk = math.sin(((t - 1.50) / 0.55) * math.pi)

    # Draw "SKEETCH" big bouncy cartoon letters
    word1 = "SKEETCH"
    base_x = 260
    step_x = 124
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(126)

    for i, ch in enumerate(word1):
        lt = clamp01((t - (0.55 + i * 0.09)) / 0.26)
        if lt <= 0.01:
            continue
        sc = ease_out_back(lt)
        lx = base_x + i * step_x + jitter(20 + i, boil, 1.8)
        ly = 278 + jitter(30 + i, boil, 1.8)

        # Goofy gag: the 'C' (index 5) falls sideways at 42 degrees until Skeetch bonks it upright at t=1.75!
        rot = jitter(50 + i, boil, 0.03)
        if i == 5:
            if t < 1.72:
                rot = 0.72 * ease_out_cubic(clamp01((t - 1.05) / 0.35))
                ly += 24 * ease_out_cubic(clamp01((t - 1.05) / 0.35))
            else:
                fix = ease_out_back(clamp01((t - 1.72) / 0.28))
                rot = 0.72 * (1.0 - fix)
                ly += 24 * (1.0 - fix)

        ctx.save()
        ctx.translate(lx, ly)
        ctx.rotate(rot)
        ctx.scale(sc, sc)
        # Chunky yellow/coral drop-shadow sticker offset
        ext = ctx.text_extents(ch)
        ox, oy = -(ext.width * 0.5 + ext.x_bearing), ext.height * 0.35
        ctx.move_to(ox + 7, oy + 7)
        ctx.set_source_rgb(*(CORAL if i == 5 else SUN))
        ctx.show_text(ch)
        ctx.move_to(ox, oy)
        ctx.set_source_rgb(*INK)
        ctx.show_text(ch)
        ctx.restore()

    # Squiggly marker underline zips beneath SKEETCH
    if t > 1.25:
        ul = ease_out_cubic(clamp01((t - 1.25) / 0.38))
        ctx.set_source_rgb(*CORAL)
        ctx.set_line_width(10.0)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        wobbly_line(ctx, 210, 324, 210 + 860 * ul, 324, boil, seed=99, amp=4.5, segs=16)

    # Beat 4 (1.95 - 3.30s): "EXPLAINS!" slams in on a tilted chalkboard banner + goofy "(mostly accurately!)" pill
    if t > 1.95:
        ex_p = ease_out_back(clamp01((t - 1.95) / 0.34))
        ctx.save()
        ctx.translate(640, 442)
        ctx.rotate(-0.035 + jitter(77, boil, 0.012))
        ctx.scale(ex_p, ex_p)

        # Tilted green chalkboard ribbon
        ctx.rectangle(-315, -56, 630, 112)
        ctx.set_source_rgb(*BOARD)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(7.0)
        ctx.stroke()

        ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(82)
        txt = "EXPLAINS!"
        ext = ctx.text_extents(txt)
        ctx.move_to(-(ext.width * 0.5 + ext.x_bearing), ext.height * 0.35)
        ctx.set_source_rgb(*SUN)
        ctx.show_text(txt)
        ctx.restore()

        # Goofy comic stars popping around EXPLAINS!
        for sx, sy, sr, col, sd in [
            (255, 425, 26, SUN, 11),
            (1030, 410, 30, CORAL, 12),
            (1065, 225, 22, TEAL, 13),
            (195, 215, 20, SUN, 14),
        ]:
            draw_star_doodle(ctx, sx, sy, sr * ex_p, col, boil, sd)

    # Cheeky subtitle pill "(mostly accurately!)" pops in at 2.38s
    if t > 2.38:
        sub_p = ease_out_back(clamp01((t - 2.38) / 0.28))
        ctx.save()
        ctx.translate(640, 548)
        ctx.rotate(0.025)
        ctx.scale(sub_p, sub_p)
        ctx.set_source_rgb(*SUN)
        ctx.rectangle(-195, -24, 390, 48)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(4.5)
        ctx.stroke()
        ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(24)
        st = "(mostly accurately!)"
        ext = ctx.text_extents(st)
        ctx.move_to(-(ext.width * 0.5 + ext.x_bearing), ext.height * 0.36)
        ctx.set_source_rgb(*INK)
        ctx.show_text(st)
        ctx.restore()

    # Draw goofy Skeetch peeking up from bottom-left (looking at the tipping C, then grinning at viewer!)
    eye_x = 0.85 if t < 1.95 else 0.0
    eye_y = -0.75 if t < 1.95 else 0.0
    mouth = "oops" if (1.15 <= t <= 1.75) else "grin"
    draw_goofy_skeetch(ctx, 215, skeetch_y, 1.05, boil, t, eye_look_x=eye_x, eye_look_y=eye_y, mouth_mode=mouth, marker_bonk=bonk)

    # Snappy comic iris-wipe out in final 0.35s so it transitions seamlessly into any episode!
    if t > DUR - 0.35:
        wp = ease_out_cubic((t - (DUR - 0.35)) / 0.35)
        ctx.set_source_rgba(INK[0], INK[1], INK[2], wp)
        ctx.paint()

    buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape((H, W, 4))
    return buf[:, :, [2, 1, 0]].copy().tobytes()


def main():
    OUT_MP4.parent.mkdir(parents=True, exist_ok=True)
    # Encode MP4 with silent stereo AAC track (ready to concat with any episode audio cleanly!)
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-",
        "-f", "lavfi", "-t", str(DUR), "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "128k", "-shortest",
        str(OUT_MP4),
    ], stdin=subprocess.PIPE)

    qa_picks = {8, 22, 36, 48, 66, 76}
    qa_imgs = {}
    for fi in range(N_FRAMES):
        raw = render_frame(fi)
        ff.stdin.write(raw)
        if fi in qa_picks:
            qa_imgs[fi] = Image.frombytes("RGB", (W, H), raw)
        if fi == 70:
            Image.frombytes("RGB", (W, H), raw).save(OUT_POSTER, quality=92)

    ff.stdin.close()
    ff.wait()
    if ff.returncode != 0:
        raise RuntimeError("FFmpeg failed encoding skeetch-explains-intro.mp4")

    # 6-frame QA contact sheet
    tw, th = 426, 240
    sheet = Image.new("RGB", (tw * 3, th * 2), (24, 24, 26))
    for idx, fi in enumerate(sorted(qa_imgs)):
        sheet.paste(qa_imgs[fi].resize((tw, th), Image.Resampling.LANCZOS), ((idx % 3) * tw, (idx // 3) * th))
    sheet.save(QA_PNG)
    print(f"Encoded unified goofy Skeetch Explains intro -> {OUT_MP4} ({OUT_MP4.stat().st_size / 1024:.1f} KB)")
    print(f"Saved QA contact sheet -> {QA_PNG}")


if __name__ == "__main__":
    main()
