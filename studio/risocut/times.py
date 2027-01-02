"""When every line is said, in each language: python3 times.py FILM LANG -> JSON {lang, end, lines: {id: [from, to]}, voice: [[film time, take, from, to]]}.

Each line starts when the slower of the two languages has finished the one before it, so both languages share one clock. The clock and the
recordings are the ones the films have always had. sunk_cost was timed by hand, so its lines are the phrases in LINES_1 below.
"""
import json
import sys
from pathlib import Path

VOICE = Path(__file__).resolve().parent.parent / 'poub'
sys.path.insert(0, str(VOICE))
from lines import LINES  # noqa: E402
import sunk_cost_lines as first  # noqa: E402

SHARED = 'spotlight', 'dunning_kruger', 'zeigarnik', 'bamboo'


def times(film, lang):
    if film == 'braincurd':  # the intro says nothing
        return dict(lang=lang, end=5.6, lines={}, voice=[])
    if film == 'sunk_cost':
        said = first.VOICE[lang]
        lines = {f'{a:g}': [a, b] for a, b, *_ in first.SUBS}
        return dict(lang=lang, end=first.END, lines=lines, voice=[[t, f'sunk_cost_{lang}_{k}', a, b] for t, k, a, b in said])
    # The films made for risocut keep a clock for each language, so one can be recorded without moving the other.
    takes = {k: json.loads((VOICE / f'voice/{film}_{k}.json').read_text()) for k in (('hi', 'en') if film in SHARED else (lang,))}
    t, lines, voice = .8, {}, []
    for id_, gap, *_ in LINES[film]:
        a, b = takes[lang][id_]
        lines[id_] = [round(t, 3), round(t + b - a, 3)]
        voice.append([round(t, 3), f'{film}_{lang}', a, b])
        t += max(x[id_][1] - x[id_][0] for x in takes.values()) + gap
    return dict(lang=lang, end=round(t, 2), lines=lines, voice=voice)


if __name__ == '__main__':
    print(json.dumps(times(*sys.argv[1:3])))
