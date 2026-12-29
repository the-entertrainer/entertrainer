"""voice.py WORK FILM LANG [ID...]: speaks lines.py on this machine, with VoxCPM2 (open weights, Apache 2.0, no GPU needed).

voice/narrator.flac is the narrator: a voice VoxCPM2 made up from a written description, not a real person. Every line is
said on its own and kept in WORK, so naming ids says only those again. Writes voice/FILM_LANG.m4a and .json, {id: [from, to]}.
Needs voxcpm with PyTorch 2.9, and the model folder in VOXCPM.
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

from lines import LINES

HERE, SR = os.path.dirname(os.path.abspath(__file__)), 48000
work, film, lang, again = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
os.makedirs(work, exist_ok=True)
ref_text = 'इस कबूतर के साथ, एक छोटा-सा हादसा हुआ है। गले में… ब्रेड फँस गई है। और अभी सबके सामने से गुज़रना बाक़ी है।'
seeds = json.load(open(f'{work}/seeds.json')) if os.path.exists(f'{work}/seeds.json') else {}
model = None


def trim(x):
    db = 20 * np.log10(np.sqrt((x[:len(x) // 480 * 480].reshape(-1, 480) ** 2).mean(1)) + 1e-6)
    on = np.flatnonzero(db > db.max() - 40)
    return x[max(0, on[0] - 4) * 480:(on[-1] + 8) * 480]


out, spans, t = [], {}, .3
out.append(np.zeros(int(.3 * SR)))
for id_, _, en, hi in LINES[film]:
    path = f'{work}/{film}_{lang}_{id_}.wav'
    if id_ in again or not os.path.exists(path):
        if model is None:
            import torch
            from voxcpm import VoxCPM
            torch.set_num_threads(int(os.environ.get('THREADS', 4)))
            model = VoxCPM.from_pretrained(os.environ['VOXCPM'], load_denoiser=False, optimize=False)
        k = f'{film}_{lang}_{id_}'
        seeds[k] = seeds.get(k, 10) + 1
        torch.manual_seed(seeds[k])
        text = (hi if lang == 'hi' else en).strip('“”')
        sf.write(path, trim(model.generate(text=text, reference_wav_path=f'{HERE}/voice/narrator.flac', cfg_value=2.0, inference_timesteps=10)), SR)
        json.dump(seeds, open(f'{work}/seeds.json', 'w'))
        print(id_, flush=True)
    x = sf.read(path)[0]
    x = x * .06 / np.sqrt((x[np.abs(x) > .01] ** 2).mean())  # every line equally loud
    spans[id_] = [round(t, 3), round(t + len(x) / SR, 3)]
    out += [x, np.zeros(int(.4 * SR))]
    t += len(x) / SR + .4
sf.write(f'{work}/{film}_{lang}.wav', np.concatenate(out), SR)
json.dump(spans, open(f'{HERE}/voice/{film}_{lang}.json', 'w'))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{work}/{film}_{lang}.wav', '-c:a', 'aac', '-b:a', '128k', f'{HERE}/voice/{film}_{lang}.m4a'], check=True)
