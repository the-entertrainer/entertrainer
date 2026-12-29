"""The stand-in voice, until Naveen records his own. Not his voice, and not a copy of it.

    python studio/about/voice.py MODEL_FOLDER

MODEL_FOLDER holds kokoro-v1.0.onnx and voices-v1.0.bin. Needs ffmpeg and
`pip install kokoro-onnx scipy numpy`. The words are in sound.py.
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from kokoro_onnx import Kokoro

HERE, M = Path(__file__).parent, Path(sys.argv[1])
LINES = [('hey', "Hey y'all, I'm Naveen.", .95), ('design', 'I love design.', .9), ('hmm', 'Hmm.', .8), ('this', "Let's go with this one.", .95),
         ('better', 'There. Hello again.', .95), ('hotel1', 'I started out in a hotel, cleaning rooms.', .95),
         ('hotel2', 'Nobody notices a clean room. They just feel looked after.', .95), ('hotel3', "I still think that's the best description of design.", .95),
         ('story1', "I love stories. A good one gets in before you've even decided to listen.", .95),
         ('cog1', 'I love cognitive science. What your mind holds on to, and what it lets go.', .95),
         ('meth1', 'And I love methods. Basically, the science of learning.', .95), ('meth2', 'No, wait.', .95), ('meth3', 'The science of knowing.', .88),
         ('diff', 'You can learn a thing, and still not know it.', .92), ('q0', 'As I always believe,', .88),
         ('q1', "if you don't know what the verse means,", .88), ('q2', 'what will you do with the verse?', .85)]
k = Kokoro(str(M / 'kokoro-v1.0.onnx'), str(M / 'voices-v1.0.bin'))
voice = k.get_voice_style('am_michael') * .55 + k.get_voice_style('hm_omega') * .45
for name, words, speed in LINES:
    a, sr = k.create(words, voice=voice, speed=speed, lang='en-us')
    a = np.asarray(a, np.float32).squeeze(); i = np.where(np.abs(a) > .012)[0]; a = a[max(0, i[0] - 600):i[-1] + 2400]
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-ar', '48000', '-c:a', 'aac', '-b:a', '96k', str(HERE / f'voice/{name}.m4a')], input=a.tobytes(), check=True)
