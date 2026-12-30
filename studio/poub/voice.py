"""voice.py WORK FILM LANG [ID...]: speaks lines.py, checks every line by ear of machine, and writes the narration.

The two narrators are fixed. Do not change them unless Naveen asks.
- English: Qwen3-TTS 1.7B Base (open weights, Apache 2.0, this machine) copying voice/narrator_en.flac, a made-up voice that
  Qwen3-TTS VoiceDesign drew from a written description. Not a real person. Needs the model folder in QWEN.
- Hindi: Sarvam Bulbul v3, speaker shubh (Qwen3-TTS has no Hindi). The lines are sent to api.sarvam.ai. The key is added by
  the environment's proxy, or set SARVAM_API_KEY.

Each take is transcribed (Sarvam's speech to text for Hindi, Whisper for English) and compared with the script. A take that does not match is said again, and the best
one is kept. Lines that never match are listed at the end: listen to them. Takes are kept in WORK, so naming ids says only
those again. Writes voice/FILM_LANG.m4a and .json, {id: [from, to]}. Needs qwen-tts, faster-whisper, soundfile and scipy.
"""
import base64
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from difflib import SequenceMatcher

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel
from scipy.signal import resample_poly

from lines import LINES

HERE, SR = os.path.dirname(os.path.abspath(__file__)), 48000
REF_TEXT = ('Every morning, he waters a patch of bare earth. Nothing happens. A week goes by, then a month, then a year. '
            'Still nothing. And yet, he keeps coming back.')
GOOD, TRIES = .95, 4
work, film, lang, again = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
os.makedirs(work, exist_ok=True)
loaded = {}


def trim(x):
    db = 20 * np.log10(np.sqrt((x[:len(x) // 480 * 480].reshape(-1, 480) ** 2).mean(1)) + 1e-6)
    on = np.flatnonzero(db > db.max() - 40)
    return x[max(0, on[0] - 4) * 480:(on[-1] + 8) * 480]


def sarvam(path, body, kind):
    head = {'content-type': kind}
    if os.environ.get('SARVAM_API_KEY'):
        head['api-subscription-key'] = os.environ['SARVAM_API_KEY']
    for wait in (5, 15, 30, None):
        try:
            with urllib.request.urlopen(urllib.request.Request(f'https://api.sarvam.ai/{path}', body, head), timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 or wait is None:
                raise
            time.sleep(wait)


def english(text, take):
    import torch
    if 'qwen' not in loaded:
        from qwen_tts import Qwen3TTSModel
        torch.set_num_threads(int(os.environ.get('THREADS', 4)))
        m = Qwen3TTSModel.from_pretrained(os.environ['QWEN'], device_map='cpu', dtype=torch.bfloat16, attn_implementation='sdpa')
        loaded['qwen'] = m, m.create_voice_clone_prompt(ref_audio=f'{HERE}/voice/narrator_en.flac', ref_text=REF_TEXT)
    model, voice = loaded['qwen']
    torch.manual_seed(take)
    x, sr = model.generate_voice_clone(text=text, language='English', voice_clone_prompt=voice, max_new_tokens=int(len(text) * 1.6) + 60)
    return resample_poly(x[0], SR, sr)


def hindi(text, take):
    # Bulbul reads an ellipsis out as stray letters, so it gets a comma.
    body = {'text': text.replace('…', ','), 'language_code': 'hi-IN', 'model': 'bulbul:v3', 'speaker': 'shubh', 'pace': .95,
            'temperature': (.7, .6, .5, .4)[(take - 1) % 4], 'speech_sample_rate': SR}
    reply = sarvam('text-to-speech', json.dumps(body).encode(), 'application/json')
    return sf.read(io.BytesIO(base64.b64decode(reply['audios'][0])))[0]


def hear_hindi(x):
    wav, edge = io.BytesIO(), '----poubvoice'
    sf.write(wav, np.pad(x, SR // 4), SR, format='WAV')
    body = b''
    for k, v in (('model', 'saaras:v3'), ('language_code', 'hi-IN'), ('mode', 'verbatim')):
        body += f'--{edge}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    body += f'--{edge}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode()
    body += wav.getvalue() + f'\r\n--{edge}--\r\n'.encode()
    return sarvam('speech-to-text', body, f'multipart/form-data; boundary={edge}')['transcript']


ONES = ('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen '
        'eighteen nineteen').split()
TENS = 'twenty thirty forty fifty sixty seventy eighty ninety'.split()


def words(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10 - 2] + (' ' + ONES[n % 10] if n % 10 else '')
    return str(n)  # years and larger numbers stay as they are


def plain(s):
    if lang == 'en':  # Whisper writes "62" for "sixty-two"
        s = re.sub(r'\d+', lambda m: words(m[0]), s)
    # A nukta more or less, or one nasal mark for the other, is the same word.
    s = unicodedata.normalize('NFD', s.lower()).replace('\u093c', '').replace('\u0901', '\u0902')
    return ''.join(c for c in s if unicodedata.category(c)[0] in 'LN' or unicodedata.category(c).startswith('M'))


def match(x, text):
    if lang == 'hi':
        heard = hear_hindi(x)
    else:
        if 'ear' not in loaded:
            loaded['ear'] = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
        y = np.pad(resample_poly(x, 1, 3), 8000).astype(np.float32)
        heard = ' '.join(s.text.strip() for s in loaded['ear'].transcribe(y, language=lang, beam_size=5, condition_on_previous_text=False)[0])
    return SequenceMatcher(None, plain(text), plain(heard), autojunk=False).ratio(), heard


log = f'{work}/takes.json'
takes = json.load(open(log)) if os.path.exists(log) else {}
speak = hindi if lang == 'hi' else english
out, spans, doubts, t = [np.zeros(int(.3 * SR))], {}, [], .3
for id_, _, en, hi in LINES[film]:
    text = (hi if lang == 'hi' else en).strip('“”')
    path, key = f'{work}/{film}_{lang}_{id_}.wav', f'{film}_{lang}_{id_}'
    kept = takes.get(key, {})
    text_id = hashlib.sha1(text.encode()).hexdigest()
    if id_ in again or kept.get('text') != text_id or not os.path.exists(path):
        best, first = None, kept.get('tried', 0) + 1
        for take in range(first, first + TRIES):
            x = trim(speak(text, take))
            score, heard = match(x, text)
            if best is None or score > best[0]:
                best = score, heard, x
            if score >= GOOD:
                break
        kept = {'text': text_id, 'tried': take, 'score': round(best[0], 3), 'heard': best[1]}
        sf.write(path, best[2], SR)
        takes[key] = kept
        json.dump(takes, open(log, 'w'), ensure_ascii=False)
        print(f"{id_:10} {kept['score']:.2f} takes {take - first + 1}", flush=True)
    if kept['score'] < GOOD:
        doubts.append(f"{id_}: {kept['score']:.2f}\n   script: {text}\n   heard:  {kept['heard']}")
    x = sf.read(path)[0]
    x = x * .06 / np.sqrt((x[np.abs(x) > .01] ** 2).mean())  # every line equally loud
    spans[id_] = [round(t, 3), round(t + len(x) / SR, 3)]
    out += [x, np.zeros(int(.4 * SR))]
    t += len(x) / SR + .4
sf.write(f'{work}/{film}_{lang}.wav', np.clip(np.concatenate(out), -.99, .99), SR)
json.dump(spans, open(f'{HERE}/voice/{film}_{lang}.json', 'w'))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{work}/{film}_{lang}.wav', '-c:a', 'aac', '-b:a', '160k', f'{HERE}/voice/{film}_{lang}.m4a'], check=True)
print(f'{film} {lang}: {len(doubts)} to listen to', *doubts, sep='\n')
