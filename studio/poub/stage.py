"""A layered stage for Pigeons of U Block: real depth, focus and wet-floor reflections around the canon Cairo rigs.

Units are rig units (a rat is about 150 tall). x runs right, y runs DOWN, the floor is y = 0, and z is distance from the camera.
Set POUB_STUDIO to the `shared_studio` folder of the POUB codebase. That code is not kept in this repository.
"""
import math
import os
import sys
from functools import lru_cache

import cairo
import cv2
import numpy as np

sys.path.insert(0, os.environ['POUB_STUDIO'])
W, H, FPS = 1440, 1080, 24
cv2.setNumThreads(1)


def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def key(t, *points):
    """Eased value at t through (time, value) points."""
    if t <= points[0][0]:
        return points[0][1]
    for (t0, a), (t1, b) in zip(points, points[1:]):
        if t < t1:
            return a + (b - a) * ease((t - t0) / (t1 - t0))
    return points[-1][1]


def mix(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def surface(w=W, h=H):
    return cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h))


def pixels(s):
    s.flush()
    return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))


def blur(s, r):
    a = pixels(s)
    k = max(1, int(r / 3))  # soft pictures need fewer pixels
    if k > 1:
        small = cv2.resize(a, (a.shape[1] // k, a.shape[0] // k), interpolation=cv2.INTER_AREA)
        a[:] = cv2.resize(cv2.GaussianBlur(small, (0, 0), r / k), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_LINEAR)
    else:
        a[:] = cv2.GaussianBlur(a, (0, 0), r)
    s.mark_dirty()


class Plate:
    """A still picture standing at one depth, drawn once and kept, sharp and at each blur it needs."""

    def __init__(self, x0, y0, x1, y1, ppu, draw):
        self.box, self.ppu, self.draw = (x0, y0, x1, y1), ppu, draw

    @lru_cache(maxsize=24)
    def at(self, step):
        x0, y0, x1, y1 = self.box
        if step == 0:
            s = surface((x1 - x0) * self.ppu, (y1 - y0) * self.ppu)
            c = cairo.Context(s)
            c.scale(self.ppu, self.ppu)
            c.translate(-x0, -y0)
            self.draw(c)
            return s
        sharp = self.at(0)
        s = surface(sharp.get_width(), sharp.get_height())
        pixels(s)[:] = pixels(sharp)
        s.mark_dirty()
        blur(s, step * .75)
        return s


class Shot:
    def __init__(self, x, y, zoom, focus, z=0.0, aperture=6.0, shake=0.0, t=0.0):
        """The camera looks at (x, y) and `zoom` is the size of things at z = 1. `focus` is the depth that is sharp."""
        self.x = x + shake * math.sin(t * 61)
        self.y = y + shake * math.sin(t * 47 + 1)
        self.zoom, self.z, self.focus, self.aperture = zoom, z, focus, aperture
        self.s = surface()
        self.c = cairo.Context(self.s)

    def size(self, z):
        return self.zoom / max(.05, z - self.z)

    def soft(self, z):
        return self.aperture * abs(self.size(z) - self.size(self.focus)) / self.size(self.focus) * 2.2

    def at(self, x, y, z):
        k = self.size(z)
        return W / 2 + (x - self.x) * k, H / 2 + (y - self.y) * k

    def place(self, c, z, x=0.0, y=0.0):
        k = self.size(z)
        c.translate(W / 2 + (x - self.x) * k, H / 2 + (y - self.y) * k)
        c.scale(k, k)

    def plate(self, p, z, x=0.0, y=0.0, tint=None, mirror=0.0, alpha=1.0):
        c, k = self.c, self.size(z)
        step = int(round(min(40, self.soft(z) / k * p.ppu / .75)))
        pic = p.at(step)
        for flip, a in ((-1, mirror), (1, alpha)):
            if a <= 0:
                continue
            c.push_group()
            self.place(c, z, x, y)
            c.scale(1 / p.ppu, flip / p.ppu)
            c.set_source_surface(pic, p.box[0] * p.ppu, p.box[1] * p.ppu)
            c.paint()
            if tint:
                c.identity_matrix()
                c.set_operator(cairo.OPERATOR_ATOP)
                c.set_source_rgba(*tint)
                c.paint()
            c.pop_group_to_source()
            c.paint_with_alpha(a)
            c.identity_matrix()

    def live(self, z, draw, tint=None, mirror=0.0, alpha=1.0, rim=None, soft=None):
        """Draws something that moves. rim = (dx, dy, (r, g, b), strength): an edge of light from one side."""
        r = self.soft(z) if soft is None else soft
        for flip, a in ((-1, mirror), (1, alpha)):
            if a <= 0:
                continue
            s = surface()
            c = cairo.Context(s)
            c.save()
            self.place(c, z)
            c.scale(1, flip)
            draw(c)
            c.restore()
            if tint:
                c.set_operator(cairo.OPERATOR_ATOP)
                c.set_source_rgba(*tint)
                c.paint()
            if rim and flip > 0:
                p = pixels(s)
                al = p[..., 3].astype(np.float32) / 255
                moved = cv2.warpAffine(al, np.float32([[1, 0, -rim[0]], [0, 1, -rim[1]]]), (W, H))
                edge = cv2.GaussianBlur(np.clip(al - moved, 0, 1), (0, 0), 1.2) * al * rim[3] * 255
                add = np.dstack([edge * rim[2][2], edge * rim[2][1], edge * rim[2][0]])
                p[..., :3] = np.minimum(p[..., 3:4], np.clip(p[..., :3] + add, 0, 255)).astype(np.uint8)
                s.mark_dirty()
            if r > .6:
                blur(s, r)
            self.c.set_source_surface(s)
            self.c.paint_with_alpha(a)

    def glow(self, x, y, z, r, col, a, op=cairo.OPERATOR_ADD):
        c = self.c
        sx, sy = self.at(x, y, z)
        r *= self.size(z)
        g = cairo.RadialGradient(sx, sy, 0, sx, sy, r)
        g.add_color_stop_rgba(0, *col, a)
        g.add_color_stop_rgba(.35, *col, a * .38)
        g.add_color_stop_rgba(1, *col, 0)
        c.save()
        c.set_operator(op)
        c.set_source(g)
        c.arc(sx, sy, r, 0, math.tau)
        c.fill()
        c.restore()

    def wash(self, col, a, op=cairo.OPERATOR_OVER):
        if a > 0:
            self.c.save()
            self.c.set_operator(op)
            self.c.set_source_rgba(*col, a)
            self.c.paint()
            self.c.restore()

    def vignette(self, a=.5):
        g = cairo.RadialGradient(W / 2, H / 2, H * .42, W / 2, H / 2, H * .92)
        g.add_color_stop_rgba(0, .01, .02, .05, 0)
        g.add_color_stop_rgba(1, .01, .02, .05, a)
        self.c.set_source(g)
        self.c.paint()

    def subtitle(self, text, a):
        if a <= 0:
            return
        c = self.c
        c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(42)
        w = c.text_extents(text).width
        for dx, dy, col in ((0, 3, (0, 0, 0, .75 * a)), (0, 0, (.98, .96, .90, a))):
            c.move_to((W - w) / 2 + dx, H - 74 + dy)
            c.text_path(text)
            c.set_source_rgba(*col)
            if col[0] == 0:
                c.set_line_width(7)
                c.set_line_join(cairo.LINE_JOIN_ROUND)
                c.stroke_preserve()
            c.fill()

    def title(self, lines, a, y=430):
        """Series lettering: Bebas Neue, bone to amber."""
        c = self.c
        c.select_font_face('Bebas Neue', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        for text, size, track in lines:
            c.set_font_size(size)
            adv = [c.text_extents(ch).x_advance + track for ch in text]
            for off, dark in ((6, True), (0, False)):
                x = (W - sum(adv) + track) / 2
                c.new_path()
                for ch, d in zip(text, adv):
                    c.move_to(x, y + off)
                    c.text_path(ch)
                    x += d
                if dark:
                    c.set_source_rgba(.10, .05, .03, .5 * a)
                else:
                    g = cairo.LinearGradient(0, y - size * .72, 0, y)
                    g.add_color_stop_rgba(0, 1, .98, .92, a)
                    g.add_color_stop_rgba(1, .98, .80, .52, a)
                    c.set_source(g)
                c.fill()
            y += size * .98
