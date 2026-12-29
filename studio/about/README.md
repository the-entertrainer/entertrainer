# The film about Naveen

What plays when you open his card. Naveen says hello, then splits into every style of art there is until they fill a room, then the drawn one he picks tells you about himself.

```bash
python studio/about/sound.py WORK                       # timing, captions, sound
python studio/about/wall.py studio/about/clips WORK/art # every moving screen, frame by frame
node studio/about/render.mjs WORK                       # the film, into public/videos/elevate
node studio/about/render.mjs WORK 3 20.5                # or just these moments, as pictures
```

- `film.html`: every picture in the film, worked out from the time alone. `room()` is the opening, one camera move with no cuts. `naveen()` is the drawn character, `SCENES` is the rest.
- `sound.py`: `LINES` holds the script and when each line is said, `BEATS` ties the drawn scenes to it. Mouth shapes come from the voice, so a new read lip-syncs itself.
- `voice/naveen.m4a`: the whole narration in one take, in Naveen's voice, cloned on Sogni at his request from a recording he made for this. The recording itself is kept out of this repository. Use the clone only for words he has approved. He turned down a deep library voice, so keep the sound natural and close to him, with no added bass. To change a word, make the whole read again with `sogni.mjs voice` instead of patching a line, then set `PAUSES`, `LINES` and `BEATS` in `sound.py` and `READ` in `wall.py`.
- `clips/`: `real.mp4` is the opening shot, which Naveen made from his own photo with Gemini and chose himself. It is AI video, cropped to the film's 4:3 and eased to the voice (`REAL` in `wall.py`). If anyone asks, say so. The rest are the painted Naveens, lip-synced on Sogni from `naveen.jpg`, and always clearly artwork.
- `sogni.mjs`: how the painted clips were made, and the clone of his voice. It only ever uses the plan, never paid credits. `python studio/about/sound.py WORK opening` writes the audio that `move` needs.

The verse is Rig Veda 1.164.39, यस्तन्न वेद किमृचा करिष्यति: one who does not know that, what will they do with the verse? The English in the film is a free rendering, so it says "After".

Needs `ffmpeg`, `playwright`, and `pip install numpy scipy opencv-python-headless`. Kalam is under the SIL Open Font License.
