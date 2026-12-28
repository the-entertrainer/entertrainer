"""
A small compiler from 3D points to a live Synfig rig.

Synfig is 2D. Every vertex here is written as a chain of Synfig's own value
nodes (sine, cos, range, atan2, add, scale), so the rotation is worked out
inside Synfig from the dials, not baked into drawings. Identical nodes are
shared by guid.

Space: x is the character's left/right, y is up, z is toward the viewer at
turn 0. Positive turn faces the character to screen right.
"""
import contextlib
import hashlib
import math

INK = '#15151A'


# Synfig sorts by z_depth plus the layer's index, so real depths must dwarf the index.
DEPTH = 1e7


class Node:
    __slots__ = ('tag', 'typ', 'kids', 'key')

    def __init__(self, tag, typ, **kids):
        self.tag, self.typ, self.kids = tag, typ, kids
        raw = tag + typ + '|'.join(f'{k}={v.key if isinstance(v, Node) else v!r}' for k, v in kids.items())
        self.key = hashlib.md5(raw.encode()).hexdigest().upper()


class Dial:
    """An exported, keyframed value: what an animator touches."""
    def __init__(self, name, typ='real', rest=0.0):
        self.name, self.typ, self.rest, self.key = name, typ, rest, 'dial:' + name


def num(v):
    return isinstance(v, (int, float))


def add(a, b, s=1.0):
    """a + b*s"""
    if num(b) and num(a):
        return a + b * s
    if num(b) and b == 0:
        return a
    if num(a) and a == 0:
        return mul(b, s)
    # Synfig's own scalar multiplies the whole sum, so scale b first.
    return Node('add', 'real', lhs=a, rhs=mul(b, s), scalar=1.0)


def mul(a, b):
    if num(a) and num(b):
        return a * b
    if num(a):
        a, b = b, a
    if num(b) and b == 0:
        return 0.0
    if num(b) and b == 1:
        return a
    return Node('scale', 'real', link=a, scalar=b)


def aadd(a, deg):
    """angle + constant or angle + angle"""
    if num(a) and num(deg):
        return a + deg
    if num(deg) and deg == 0:
        return a
    return Node('add', 'angle', lhs=a, rhs=deg, scalar=1.0)


def sin(a, amp=1.0):
    return 0.0 if num(amp) and amp == 0 else Node('sine', 'real', angle=a, amp=amp)


def cos(a, amp=1.0):
    return 0.0 if num(amp) and amp == 0 else Node('cos', 'real', angle=a, amp=amp)


def wrap(a):
    """Fold any angle into -180..180, so the turn dial can run on for ever."""
    return Node('atan2', 'angle', y=sin(a), x=cos(a))


def limb(a):
    """Stop at the edge of the form: nothing drawn on a surface leaves it."""
    return Node('range', 'angle', min=-90.0, max=90.0, link=a)


def vec(x, y):
    return Node('composite', 'vector', x=x, y=y)


def vsub(a, b, s):
    return Node('subtract', 'vector', lhs=a, rhs=b, scalar=s)


def soft(v, typ='real'):
    """A bare dial cannot be a layer parameter; wrap it in a node."""
    return Node('scale', typ, link=v, scalar=1.0) if isinstance(v, Dial) else v


def recip(v):
    return Node('reciprocal', 'real', link=v, epsilon=1e-6, infinite=1e6)


def mag(v):
    """Absolute value."""
    return Node('range', 'real', min=mul(v, -1.0), max=1e6, link=v)


def hexrgb(h):
    return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]


class Rig:
    def __init__(self, w=1920, h=1080, fps=24, bg='#C8B8FF', view=4.5):
        self.w, self.h, self.fps, self.bg, self.view = w, h, fps, bg, view
        self.layers, self.dials, self.keys, self.seen = [], {}, {}, set()
        self.scale = None  # (size, pivot y, lift): shrinks a whole part, line widths included

    def dial(self, name, typ='real', rest=0.0):
        self.dials[name] = Dial(name, typ, rest)
        return self.dials[name]

    # ── XML ─────────────────────────────────────────────────────
    def x(self, v, typ='real'):
        if isinstance(v, bool):
            return f'<bool value="{str(v).lower()}"/>'
        if num(v):
            return f'<{typ} value="{v:.5f}"/>'
        if v.key in self.seen:
            return f'<{v.tag} type="{v.typ}" guid="{v.key}"/>'
        attrs, body = '', ''
        for k, c in v.kids.items():
            if isinstance(c, Dial):
                attrs += f' {k}="{c.name}"'
                continue
            t = 'real'
            if v.tag in ('sine', 'cos') and k == 'angle':
                t = 'angle'
            elif v.typ == 'angle' and v.tag in ('add', 'range', 'scale') and k != 'scalar':
                t = 'angle'
            body += f'<{k}>{self.x(c, t)}</{k}>'
        self.seen.add(v.key)
        return f'<{v.tag} type="{v.typ}" guid="{v.key}"{attrs}>{body}</{v.tag}>'

    def param(self, name, v, typ='real'):
        if isinstance(v, Dial):
            return f'<param name="{name}" value="{v.name}"/>'
        return f'<param name="{name}">{self.x(v, typ)}</param>'

    def color(self, h, a=1):
        r, g, b = hexrgb(h)
        return f'<param name="color"><color><r>{r:.6f}</r><g>{g:.6f}</g><b>{b:.6f}</b><a>{a}</a></color></param>'

    def bline(self, pts, loop, smooth, corners=(), widths=None):
        n = len(pts)
        P = [vec(*self.sized(p)) for p in pts]
        out = f'<param name="bline"><bline type="bline_point" loop="{str(loop).lower()}">'
        for i in range(n):
            here = self.x(P[i])  # first, because shared nodes must be defined where they first appear
            w = self.x(widths[i] if widths else 1.0)
            a, b = (i - 1) % n if loop else max(i - 1, 0), (i + 1) % n if loop else min(i + 1, n - 1)
            if not smooth or i in corners:
                t = '<vector><x>0</x><y>0</y></vector>'
                t1 = t2 = t
            else:
                k = 0.5 if (loop or 0 < i < n - 1) else 1.0
                T = vsub(P[b], P[a], k * (smooth if num(smooth) and smooth is not True else 1.0))
                t1, t2 = self.x(T), self.x(T)
            out += (f'<entry><composite type="bline_point"><point>{here}</point><width>{w}</width>'
                    f'<origin><real value="0.5"/></origin><split><bool value="false"/></split>'
                    f'<split_radius><bool value="false"/></split_radius><split_angle><bool value="false"/></split_angle>'
                    f'<t1>{t1}</t1><t2>{t2}</t2></composite></entry>')
        return out + '</bline></param>'

    # Note: x() records emission order, so layers must be written as they are made.
    def sized(self, p):
        if not self.scale:
            return p
        k, py, up = self.scale
        return mul(p[0], k), add(mul(p[1], k), py * (1 - k) + up)

    def fill(self, desc, pts, color, depth, smooth=True, corners=(), alpha=1.0, evenodd=False, ink=0, swell=.45):
        """ink: outline width. swell: how much the line thickens and thins along its length."""
        if ink:
            n = len(pts)
            w = [1 + swell * math.cos(2 * math.pi * i / n * (2 if n > 9 else 1) + .6) for i in range(n)]
            self.line(desc + ' ink', pts, INK, add(depth, .0004), ink, w, smooth, True, corners)
        z = self.param('z_depth', mul(depth, -DEPTH))
        body = self.color(color) + self.param('amount', soft(alpha))
        if evenodd:
            body += '<param name="winding_style"><integer value="1"/></param>'
        body += self.bline(pts, True, smooth, corners)
        self.layers.append(f'<layer type="region" active="true" version="0.1" desc="{desc}">{z}{body}</layer>')

    def line(self, desc, pts, color, depth, width, widths=None, smooth=True, loop=False, corners=(), alpha=1.0, round_ends=True, ink=0, behind=.0006):
        """ink: an ink stroke this wide shows round the shape, a little heavier on the shadow side."""
        if ink:
            base = widths or [1.0] * len(pts)
            fat = width + 2 * ink
            self.line(desc + ' ink', [(add(p[0], ink * .22), add(p[1], -ink * .22)) for p in pts], INK, add(depth, -behind), fat,
                      [(width * b + 2 * ink) / fat for b in base], smooth, loop, corners, 1.0, round_ends)
        z = self.param('z_depth', mul(depth, -DEPTH))
        body = self.color(color) + self.param('amount', soft(alpha)) + self.bline(pts, loop, smooth, corners, widths) + self.param('width', width * (self.scale[0] if self.scale else 1))
        caps = ''.join(f'<param name="{c}"><bool value="{str(round_ends).lower()}"/></param>' for c in ('round_tip[0]', 'round_tip[1]'))
        body += caps + '<param name="sharp_cusps"><bool value="false"/></param>'
        self.layers.append(f'<layer type="outline" active="true" version="0.3" desc="{desc}">{z}{body}</layer>')

    def dot(self, desc, p, r, color, depth, alpha=1.0, ink=0, behind=.0006):
        if ink:
            self.dot(desc + ' ink', (add(p[0], ink * .22), add(p[1], -ink * .22)), r + ink, INK, add(depth, -behind))
        z = self.param('z_depth', mul(depth, -DEPTH))
        body = self.color(color) + self.param('amount', soft(alpha)) + self.param('radius', r * (self.scale[0] if self.scale else 1)) + f'<param name="origin">{self.x(vec(*self.sized(p)))}</param>'
        self.layers.append(f'<layer type="circle" active="true" version="0.2" desc="{desc}">{z}{body}</layer>')

    @contextlib.contextmanager
    def group(self, desc, depth=0.0, offset=(0.0, 0.0), angle=0.0, scale=(1.0, 1.0), amount=1.0, blend=0, blur=0, blur_type=1):
        """Everything drawn inside moves, fades, blends and blurs as one. blur is in the group's outer units."""
        head = self.param('z_depth', mul(depth, -DEPTH)) + self.param('amount', soft(amount)) + f'<param name="blend_method"><integer value="{blend}"/></param>'
        tr = (f'<param name="transformation"><composite type="transformation"><offset>{self.x(vec(*offset))}</offset><angle>{self.x(soft(angle, "angle"), "angle")}</angle>'
              f'<skew_angle><angle value="0"/></skew_angle><scale>{self.x(vec(*scale))}</scale></composite></param>')
        keep, self.layers = self.layers, []
        try:
            yield self
            inner, self.layers = self.layers, keep
        except BaseException:
            self.layers = keep
            raise
        body = '\n'.join(inner)
        if num(blur) and blur == 0:
            self.layers.append(f'<layer type="group" active="true" version="0.3" desc="{desc}">{head}{tr}<param name="canvas"><canvas>{body}</canvas></param></layer>')
            return
        size = self.x(vec(blur, blur))
        lens = (f'<layer type="blur" active="true" version="0.3" desc="lens blur"><param name="z_depth"><real value="-90000000000"/></param><param name="blend_method"><integer value="1"/></param>'
                f'<param name="size">{size}</param><param name="type"><integer value="{blur_type}"/></param></layer>')
        self.layers.append(f'<layer type="group" active="true" version="0.3" desc="{desc}">{head}<param name="canvas"><canvas>'
                           f'<layer type="group" active="true" version="0.3" desc="{desc} art">{tr}<param name="canvas"><canvas>{body}</canvas></param></layer>{lens}</canvas></param></layer>')

    def key(self, name, frames):
        """frames: [(frame, value)] or [(frame, value, 'linear')]"""
        self.keys[name] = frames

    def write(self, path, end, title, offset=(0, 0), zoom=1.0):
        v = self.view / zoom
        a = v * self.w / self.h
        ox, oy = offset
        r, g, b = hexrgb(self.bg)
        defs = ''
        for d in self.dials.values():
            ks = self.keys.get(d.name, [(0, d.rest)])
            defs += f'<animated type="{d.typ}" id="{d.name}">'
            for k in ks:
                mode = k[2] if len(k) > 2 else 'halt'
                defs += f'<waypoint time="{k[0]}f" before="{mode}" after="{mode}"><{d.typ} value="{k[1]:.5f}"/></waypoint>'
            defs += '</animated>'
        with open(path, 'w') as f:
            f.write(f'''<?xml version="1.0" encoding="UTF-8"?>
<canvas version="1.2" width="{self.w}" height="{self.h}" xres="2834.645669" yres="2834.645669" view-box="{ox - a:.5f} {oy + v:.5f} {ox + a:.5f} {oy - v:.5f}" antialias="1" fps="{self.fps}" begin-time="0f" end-time="{end}f" bgcolor="{r:.5f} {g:.5f} {b:.5f} 1">
<name>{title}</name>
<defs>{defs}</defs>
<layer type="SolidColor" active="true" version="0.1" desc="ground"><param name="z_depth"><real value="90000000000"/></param>{self.color(self.bg)}</layer>
''' + '\n'.join(self.layers) + '\n</canvas>\n')
