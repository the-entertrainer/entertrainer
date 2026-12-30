"""The clock and the frame loop shared by the explainers after the first one.

A film is a list of shots hung on the ids in lines.py. Each line starts when the slower of the two languages has
finished the one before it, so one picture fits both narrations and a new recording moves everything with it.
"""
import json
import os
import re

from lines import LINES
from stage import *

HERE = os.path.dirname(os.path.abspath(__file__))


class Film:
    def __init__(self, name, title, lead=.8, title_y=250):
        self.name, self.title, self.title_y = name, title, title_y
        self.takes = {}
        for lang in ('hi', 'en'):
            p = f'{HERE}/voice/{name}_{lang}.json'
            if os.path.exists(p):
                self.takes[lang] = json.load(open(p))
        self.on, self.off, t = {}, {}, lead
        for id_, gap, en, hi in LINES[name]:
            self.on[id_] = round(t, 3)
            t += max((b - a for a, b in (k[id_] for k in self.takes.values())), default=len(en) * .07)  # a guess until it is recorded
            self.off[id_] = round(t, 3)
            t += gap
        self.end = round(t, 2)
        self.shots = []

    def at(self, id_, plus=0.0):
        """When a line starts, plus some seconds."""
        return self.on[id_] + plus

    def past(self, id_, plus=0.0):
        """When a line has been said, plus some seconds."""
        return self.off[id_] + plus

    def shot(self, start):
        def keep(f):
            self.shots.append((start, f)); self.shots.sort(key=lambda s: s[0])
            return f
        return keep

    def frame(self, T):
        T += 1e-6
        i = [k for k, (a, _) in enumerate(self.shots) if T >= a or k == 0][-1]
        a, f = self.shots[i]
        b = self.shots[i + 1][0] if i + 1 < len(self.shots) else self.end
        sh = f(T, T - a, (T - a) / (b - a))
        k = self.on['title']
        if k - .2 < T < self.off['title'] + 1.7:
            sh.title(self.title, ease((T - k) / .7) * (1 - ease((T - self.off['title'] - 1.1) / .5)), self.title_y)
        sh.wash((0, 0, 0), max(ease((T - self.end + 1.1) / 1.0), 1 - ease(T / .35)))
        return sh.s

    def voice(self, lang):
        """(film time, from, to) in the take, line by line."""
        return [(self.on[i], *self.takes[lang][i]) for i in self.on]

    def vtt(self, lang):
        stamp = lambda s: f'{int(s // 60):02d}:{s % 60:06.3f}'
        out = 'WEBVTT\n\n'
        for id_, _, en, hi in LINES[self.name]:
            a, b = self.takes[lang][id_]
            t, d = self.on[id_], b - a
            text = en if lang == 'en' else hi
            parts = [text]
            while max(map(len, parts)) > 84:  # two short captions read better than one long one
                p = max(parts, key=len)
                cut = min((m.end() for m in re.finditer(r'[.,?:।…] ', p)), key=lambda c: abs(c - len(p) / 2), default=None)
                cut = cut or p.rfind(' ', 0, len(p) // 2 + 8) + 1
                i = parts.index(p); parts[i:i + 1] = [p[:cut].strip(), p[cut:].strip()]
            n = sum(map(len, parts))
            for i, p in enumerate(parts):
                e = t + d * len(p) / n
                stop = e if i + 1 < len(parts) else min(e + .35, self.off[id_] + .35)
                out += f'{stamp(t)} --> {stamp(stop)}\n{p}\n\n'
                t = e
        return out

    def main(self, argv):
        """SECOND OUT.png, or vtt LANG OUT.vtt"""
        if argv[1] == 'vtt':
            open(argv[3], 'w').write(self.vtt(argv[2]))
        else:
            self.frame(float(argv[1])).write_to_png(argv[2])


def bounce(u):
    return 0 if u <= 0 else 1 - math.exp(-5 * u) * math.cos(11 * u)


def pop(u):
    return clamp(bounce(u * 1.6), .02, 1.3)


def hit(t, at, w=.07):
    """A bump around one moment."""
    return math.exp(-((t - at) / w) ** 2)
