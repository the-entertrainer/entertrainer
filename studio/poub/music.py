"""music.py OUT SEED [FILM_CUE...]: plays the score on this machine, with ACE-Step 1.5 XL Turbo (open weights, MIT, no GPU needed).

Make a few seeds of each cue, keep the best, and save it as music/FILM_CUE.m4a. Needs diffusers 0.44 with PyTorch 2.9,
about 11 GB of memory, and the model folder in ACESTEP.
"""
import os
import sys
import wave
from types import SimpleNamespace

import numpy as np
import torch
from diffusers import AceStepPipeline

SOUND = 'instrumental, no vocals, cinematic score for an animated short film, intimate acoustic chamber ensemble, warm close-miked recording, high fidelity, tasteful, sparse, lots of space, '
# seconds, beats a minute, key, what it plays
CUES = {
    'spotlight_open': (36,96,'D minor','nervous comic tiptoe, pizzicato strings, muted upright bass, soft tabla with fingers, clarinet asking little questions, night street, dry humour, tension building to a sudden stop'),
    'spotlight_main': (95,100,'D minor','curious and playful, pizzicato strings and santoor pattern, upright bass, brushed hand percussion, harmonium pad, gradually opening up, thoughtful wonder'),
    'spotlight_end': (34,72,'D major','tender relief, solo piano and bansuri flute, soft harmonium, warm strings swelling gently, a kind smile, resolves on a final chord'),
    'dunning_kruger_open': (34,112,'C major','pompous little march, bassoon and tuba melody, pizzicato strings, woodblock, light tabla, comic overconfidence, proud and slightly wrong'),
    'dunning_kruger_main': (95,104,'C major','witty investigative theme, bassoon and pizzicato cello, santoor, upright bass, woodblocks, brushed percussion, clever, building curiosity, midway more serious with harmonium'),
    'dunning_kruger_end': (46,70,'C major','humble and warm, solo cello and felt piano, soft harmonium, bansuri answers, a master and an apprentice, gentle hope, resolves on a final chord'),
    'zeigarnik_open': (32,84,'B minor','sleepless two in the morning, celesta and harp harmonics, fluttering flute tremolo, soft double bass pizzicato, ticking pulse, mischievous, mysterious'),
    'zeigarnik_main': (100,108,'B minor','old European cafe waltz feeling turning into curious pulse, accordion, clarinet, pizzicato strings, upright bass, celesta, light brushes, nostalgic, inquisitive'),
    'zeigarnik_end': (52,60,'B major','lullaby, felt piano and celesta, soft bansuri flute, warm low strings, very quiet, falling asleep, moonlight, slows down and resolves, fades to silence'),
    'song_main': (95,96,'C major','curious and light-footed, santoor plucking short notes, pizzicato strings, upright bass, soft hand claps and finger clicks, muted celesta, a puzzle with a smile, gradually warmer, never sad'),
    'feathers_open': (48,88,'F major','sweet and busy morning in a tree, bansuri flute and santoor, pizzicato strings, light tabla, generous and sunny, then slowly thinner, one instrument leaving at a time, a little lonely at the end'),
    'feathers_main': (95,92,'D minor','thoughtful and wry, pizzicato cello, santoor pattern, upright bass, brushed hand percussion, harmonium pad, gentle questions, slowly opening into relief'),
    'feathers_end': (44,66,'F major','thaw at first light, felt piano and solo bansuri, soft harmonium, warm strings arriving one by one, tender, quietly joyful, resolves on a final chord'),
    'elephant_game': (40,126,'G major','bouncy circus warm-up, pizzicato strings, xylophone, light hand drum, tuba, playful counting game, steady pulse, mischievous, loops happily'),
    'elephant_main': (100,98,'G minor','sly detective theme, muted upright bass, santoor, pizzicato strings, soft brushes, clarinet, curious, later warmer with harmonium and a tender tune'),
    'holes_main': (100,84,'A minor','patient and thoughtful, plucked cello, santoor, low harmonium drone, soft frame drum like a slow heartbeat, a mystery being worked out, dignified, midway lighter and witty'),
    'holes_end': (36,72,'A major','dusk homecoming, bansuri flute over warm strings, felt piano, soft tabla entering, hope arriving bird by bird, resolves on a final chord'),
    'reel_open': (36,104,'E major','breezy seaside holiday, ukulele-like santoor, whistling bansuri, shaker, upright bass, sunny and lazy, small joyful lift in the middle'),
    'reel_main': (95,92,'E minor','quirky editing room, ticking pizzicato, celesta, muted bass, brushes, clarinet, dry humour, later gentle and reflective with harmonium pad'),
    'reel_end': (42,66,'E major','quiet afternoon by the sea, felt piano and bansuri, soft santoor ripples, warm low strings, nothing happening beautifully, resolves and fades'),
    'lost_main': (100,90,'D minor','awkward classroom silence turned into a tiptoe tune, pizzicato strings, muted celesta, clarinet, clock-like woodblock, santoor, dry and funny, warmer and braver midway with harmonium and soft tabla'),
    'lost_end': (40,80,'D major','one brave voice and then many, felt piano, santoor, hand claps joining one by one, warm strings, smiling relief, resolves on a final chord'),
    'tents_main': (100,112,'F major','late again, scurrying pizzicato strings, bouncing upright bass, xylophone, shaker, light tabla, clarinet running out of breath, comic hurry, never frantic'),
    'tents_end': (40,76,'F major','unhurried evening with friends, bansuri, acoustic santoor chords, soft brushes, felt piano, laughing and easy, resolves on a final chord'),
    'scooters_main': (100,104,'A major','zippy city street, santoor riff, funky upright bass, hand claps, rim clicks, muted trumpet winks, something is following you, playful and clever, midway curious and softer'),
    'scooters_end': (40,78,'A major','kindness in the rain, felt piano, bansuri, warm strings, soft santoor drops, city lights coming on, tender, resolves and fades'),
    'stamps_main': (100,108,'G major','a small race to a free cup of tea, pizzicato strings speeding along, tabla, santoor, upright bass, bicycle-bell percussion, cheeky, midway sly with bassoon'),
    'stamps_end': (40,84,'G major','first steps up a hill, felt piano, hand drum like footsteps, bansuri, strings opening slowly, encouraging, resolves on a final chord'),
    'web_main': (100,88,'E minor','a spider working at night, plucked cello and harp, celesta, muted bass, soft ticking brushes, santoor threads, fussy and funny, midway lonely with a harmonium drone'),
    'web_end': (46,68,'E major','sunrise and dew, harp and celesta ripples, bansuri, felt piano, warm low strings, letting go, shimmering, resolves and fades'),
    'roti_main': (100,96,'C major','kitchen comedy, santoor and pizzicato strings, tabla, upright bass, clarinet sighs, a little jealous, warm and witty, midway slower and thoughtful with harmonium'),
    'roti_end': (40,70,'C major','sharing food under the moon, bansuri and felt piano, soft harmonium, gentle santoor, full and content, resolves on a final chord'),
    'bamboo_open': (28,76,'D major','patient morning, solo bansuri flute over tanpura drone, sparse santoor, dry earth, waiting, lonely'),
    'bamboo_main': (40,92,'D major','sudden joyful growth, santoor arpeggios racing upward, tabla, bansuri soaring, strings swelling, big open sky, then calms down to a gentle ending'),
    'bamboo_end': (80,80,'D major','quiet wonder growing slowly, santoor and felt piano pattern layering, soft tabla, bansuri melody, warm strings joining one by one, hopeful, generous, uplifting ending chord'),
}


def in_parts(decode, z, n=300, c=32):
    """The same sound as decoding it all at once, in a quarter of the memory."""
    whole, out = z.shape[-1], []
    for i in range(0, whole, n):
        a, b = max(0, i - c), min(whole, i + n + c)
        y = decode(z[..., a:b]).sample
        r = y.shape[-1] // (b - a)
        out.append(y[..., (i - a) * r:(min(whole, i + n) - a) * r])
    return SimpleNamespace(sample=torch.cat(out, -1))


if __name__ == '__main__':
    out, seed = sys.argv[1], int(sys.argv[2])
    band = AceStepPipeline.from_pretrained(os.environ['ACESTEP'], torch_dtype=torch.bfloat16)
    band.vae.to(torch.float32)
    decode = band.vae.decode
    band.vae.decode = lambda z, *a, **k: in_parts(decode, z.float())
    for cue in sys.argv[3:] or CUES:
        sec, bpm, key, plays = CUES[cue]
        with torch.inference_mode():
            x = band(prompt=SOUND + plays, lyrics='[Instrumental]', audio_duration=float(sec), num_inference_steps=8, bpm=bpm, keyscale=key,
                     timesignature='3' if cue == 'zeigarnik_main' else '4', generator=torch.Generator().manual_seed(seed)).audios[0]
        x = np.asarray(x.float().cpu() if torch.is_tensor(x) else x, np.float32)
        x = (x if x.shape[0] < x.shape[-1] else x.T) / np.abs(x).max() * .9
        with wave.open(f'{out}/{cue}_{seed}.wav', 'wb') as w:
            w.setnchannels(x.shape[0]); w.setsampwidth(2); w.setframerate(48000)
            w.writeframes((x.T * 32767).astype('<i2').tobytes())
        print(cue, seed, flush=True)
