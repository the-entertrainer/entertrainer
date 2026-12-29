"""Reads the script in Naveen's voice, on this computer, for free. Nothing is uploaded.

    python studio/about/voice.py WORK --me RECORDING.wav [--takes 4]   new takes, and keeps the best
    python studio/about/voice.py WORK --use TAKE.wav [--me RECORDING.wav]                    use a take you like better

Qwen3-TTS (Apache 2.0) reads all of film.json in one go, several times over. Whisper checks the
words, an aligner finds each one, and the take kept is the one that sounds most like the recording without
running its lines together.
RECORDING is Naveen, talking: 10 to 15 clean seconds sound more like him than a long file. Only the tone of his voice is used. Keep it out of the repository.
"""
import argparse, json, re, subprocess, urllib.request
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

HERE = Path(__file__).parent; FILM = json.loads((HERE / 'film.json').read_text())
ALIGNER = 'facebook/wav2vec2-base-960h'
MODEL, SPEAKER = 'Qwen/Qwen3-TTS-12Hz-1.7B-Base', 'https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/wespeaker_en_voxceleb_CAM++.onnx'
plain = lambda w: re.sub(r"[^a-z']", '', w.lower().replace('’', "'"))
SCRIPT = [(l['id'], plain(w)) for l in FILM['lines'] for w in l['say'].replace('-', ' ').split() if plain(w)]

ANCHOR = "The train was late again this morning. So I walked along the river instead... and honestly, I didn't mind. The air was cool, the shops were still closed, and somebody was frying onions."
def speak(me, takes, work, model):
    """Two steps. First a few short samples of unrelated words, taking only the tone of his voice from the recording,
    never how he said something in it. The one most like him then holds the voice steady through the whole script."""
    import torch
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained(model, device_map='cpu', dtype=torch.bfloat16); out, text, best = [], '', work / 'anchor.wav'
    if not best.exists():
        torch.manual_seed(5); ws, sr = m.generate_voice_clone(text=[ANCHOR] * 6, language=['English'] * 6, ref_audio=str(me), x_vector_only_mode=True, max_new_tokens=200); tries = []
        for k, w in enumerate(ws): p = work / f'anchor-{k}.wav'; sf.write(p, w, sr); tries.append(p)
        like = likeness(tries, me, work); print('samples', [round(x, 2) for x in like], flush=True); best.write_bytes(tries[int(np.argmax(like))].read_bytes())
    for l in FILM['lines']:  # a new paragraph wherever the film rests for a second
        text += l['say'][0].upper() + l['say'][1:] + ('\n\n' if l['pause'] >= 1 else ' ')
    for i in range(0, takes, 3):
        torch.manual_seed(100 + i); n = min(3, takes - i)
        ws, sr = m.generate_voice_clone(text=[text.strip()] * n, language=['English'] * n, ref_audio=str(best), ref_text=ANCHOR, max_new_tokens=1500)
        for k, w in enumerate(ws): p = work / f'take-{i + k}.wav'; sf.write(p, w, sr); out.append(p); print('made', p, round(len(w) / sr, 1), 's', flush=True)
    return out
def load(p, sr=16000):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).copy()
def hear(p, whisper):
    """How many of the script's words Whisper does not hear."""
    from difflib import SequenceMatcher
    said = ''.join(w.word for g in whisper.transcribe(load(p), word_timestamps=True, initial_prompt="Hey y'all, I'm Naveen. Hmm... let's go with this one. What will you do with the verse?")[0] for w in g.words)
    said = [plain(w) for w in re.sub(r"y\s*'\s*all", "y'all", said.lower().replace('’', "'")).replace('onto', 'on to').replace('-', ' ').split() if plain(w)]
    return sum(max(b - a, d - c) for op, a, b, c, d in SequenceMatcher(None, [w for _, w in SCRIPT], said, autojunk=False).get_opcodes() if op != 'equal')
def align(p, _net=[]):
    """When each word of the script starts and stops, to a fiftieth of a second. It knows the words already, and only looks for where they are."""
    import torch, torchaudio
    from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
    if not _net: _net += [Wav2Vec2Processor.from_pretrained(ALIGNER).tokenizer.get_vocab(), Wav2Vec2ForCTC.from_pretrained(ALIGNER).eval()]
    (V, net), a = _net, load(p); letters = [(V[c], i) for i, (_, w) in enumerate(SCRIPT) for c in [*w.upper(), '|']]
    with torch.no_grad(): x = torch.log_softmax(net(torch.tensor((a - a.mean()) / a.std())[None]).logits, -1)
    path, sure = torchaudio.functional.forced_align(x, torch.tensor([[v for v, _ in letters]]), blank=0); r = len(a) / 16000 / x.shape[1]; at = {}
    for s, (v, i) in zip(torchaudio.functional.merge_tokens(path[0], sure[0].exp()), letters):
        if v != V['|']: at.setdefault(i, [s.start * r, 0])[1] = s.end * r
    return [at[i] for i in range(len(SCRIPT))]
def edges(a, sr=16000):
    """Every silence in the take: from, to."""
    h = sr // 100; e = np.array([np.sqrt((a[i:i + 2 * h] ** 2).mean()) for i in range(0, len(a) - 2 * h, h)]); quiet = e < np.percentile(e, 90) * .09
    r, s = [], None
    for i, q in enumerate([*quiet, False]):
        if q and s is None: s = i
        if not q and s is not None:
            if i - s >= 5: r.append((s / 100, i / 100))
            s = None
    return r, e
def place(p, at):
    """Where each line starts and stops: the longest silence between its last word and the next line, or the quietest moment if he runs on."""
    a = load(p); gaps, e = edges(a); T = len(a) / 16000; ids = [l['id'] for l in FILM['lines']]; heads, tails, run = [next((y for x, y in gaps if x < .02), 0.)], [], []
    for n in ids[1:]:
        i = next(i for i, (l, _) in enumerate(SCRIPT) if l == n); lo, hi = at[i - 1][1] - .06, at[i][0] + .1
        inside = [(min(y, hi) - max(x, lo), x, y) for x, y in gaps if min(y, hi) - max(x, lo) > .03]
        if inside: x, y = min(x for _, x, _ in inside), max(y for _, _, y in inside)
        else: k = int(lo * 100); x = y = (k + int(np.argmin(e[k:int(hi * 100) + 1])) + 1) / 100; run.append(n)
        tails.append(x); heads.append(y)
    tails.append(next((x for x, y in reversed(gaps) if y > T - .1), T)); out = {}
    for n, h, t in zip(ids, heads, tails):
        ws = [[w, *np.clip(at[i], h, t).round(3).tolist()] for i, (l, w) in enumerate(SCRIPT) if l == n]; ws[0][1], ws[-1][2] = round(h, 3), round(t, 3); out[n] = dict(start=round(h, 3), end=round(t, 3), words=ws)
    return out, run
def likeness(paths, me, work):
    import sherpa_onnx as so
    model = work / 'speaker.onnx'
    if not model.exists(): urllib.request.urlretrieve(SPEAKER.replace('+', '%2B'), model)
    x = so.SpeakerEmbeddingExtractor(so.SpeakerEmbeddingExtractorConfig(model=str(model), num_threads=4))
    def emb(p): s = x.create_stream(); s.accept_waveform(16000, load(p)); s.input_finished(); v = np.array(x.compute(s)); return v / np.linalg.norm(v)
    r = emb(me); return [float(r @ emb(p)) for p in paths]

if __name__ == '__main__':
    q = argparse.ArgumentParser(); q.add_argument('work', type=Path); q.add_argument('--me', type=Path); q.add_argument('--takes', type=int, default=4); q.add_argument('--model', default=MODEL, help='a folder that already holds it'); q.add_argument('--use', type=Path, nargs='+'); o = q.parse_args(); o.work.mkdir(parents=True, exist_ok=True)
    takes = o.use or speak(o.me, o.takes, o.work, o.model)
    from faster_whisper import WhisperModel
    whisper = WhisperModel('small.en', compute_type='int8'); like = likeness(takes, o.me, o.work) if o.me else [0] * len(takes); best = None
    for p, k in zip(takes, like):
        wrong = hear(p, whisper); lines, run = place(p, align(p)); score = k - .03 * len(run) - .05 * max(0, wrong - 2)
        print(f'{p.name}: like him {k:.2f}, {wrong} words not heard right, {len(run)} lines run into the one before' + (f' ({", ".join(run)})' if run else ''), flush=True)
        if best is None or score > best[0]: best = (score, p, lines)
    _, p, lines = best; (HERE / 'voice').mkdir(exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(p), '-ac', '1', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-map_metadata', '-1', str(HERE / 'voice/naveen.m4a')], check=True)
    (HERE / 'voice/words.json').write_text(json.dumps(lines, ensure_ascii=False).replace('}, "', '},\n"') + '\n'); print('kept', p.name)
