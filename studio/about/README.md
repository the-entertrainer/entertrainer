# The film about Naveen

What plays when you open his card. One photograph, redrawn in 24 styles until they fill a room, then the drawn Naveen he picks tells you about himself.

```bash
python studio/about/styles.py WORK/art     # the photograph in every style
python studio/about/sound.py WORK          # timing, captions, sound
node studio/about/render.mjs WORK          # the film, into public/videos/elevate
node studio/about/render.mjs WORK 3 20.5   # or just these moments, as pictures
```

- `film.html`: every picture in the film, worked out from the time alone. `naveen()` is the character, `SCENES` is the edit.
- `sound.py`: `VOICE` holds the script and when each line starts. Mouth shapes come from the voice, so a new take lip-syncs itself.
- `voice/`: **a stand-in voice, not Naveen.** To replace it, save his takes under the same names and run the last two steps again. `voice.py` is how the stand-in was made (Kokoro, Apache 2.0).
- `naveen.jpg`: the opening is this still photograph. To open on him talking, film the first two lines in the same suit and use that clip for the first 4.2 seconds.

The verse is Rig Veda 1.164.39, यस्तन्न वेद किमृचा करिष्यति: one who does not know that, what will they do with the verse? The English in the film is a free rendering, so it says "After".

Needs `ffmpeg`, `playwright`, and `pip install numpy scipy opencv-python-headless`. Kalam is under the SIL Open Font License.
