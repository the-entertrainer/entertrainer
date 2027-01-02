# Pigeons of U Block explainers

Explainers acted by the U-Block cast. The canon rigs and sets are not in this repository. Point `POUB_STUDIO` at the `shared_studio` folder of the POUB codebase.

- `stage.py`: the camera. Things stand at real depths, so they shift and blur properly, and wet floors reflect them.
- `sunk_cost_world.py`: the bus stop, the crow and what happens to him.
- `sunk_cost.py`: the edit of The Sunk Cost Fallacy. Every shot, gesture and subtitle is timed to the narration.
- `sunk_cost_sound.py`: the soundtrack. Set `SFX` to a folder with the recorded effects it names (from the Cardboard library).
- `lines.py`, `film.py`: the words of the four films after it, and the clock they set. Each line starts when the slower language has finished the one before, so one picture fits both.
- `cast.py`: the characters and the street, one call each.
- `spotlight.py`, `dunning_kruger.py`, `zeigarnik.py`, `bamboo.py`: the pictures. `sound.py` is their sound kit, and each has its own `FILM_sound.py`.
- `voice.py`: speaks the lines and checks every one against the script. The narrators are fixed: Qwen3-TTS for English in the first six films (this machine, copying `voice/narrator_en.flac`, a made-up voice) and Sarvam Bulbul v3, speaker shubh, for Hindi in the first five films. To change a line, edit `lines.py` and give `voice.py` its id.
- `takes.py`: from film six on the Hindi, and from film seven on the English too, is the ElevenLabs voice Niraj, read in one go. This cuts that reading into lines and checks each one against the script.
- `music.py`: plays the score on this machine with ACE-Step 1.5 XL (open model, MIT). The chosen pieces are in `music/`.
- `voice/`: the narration in Hindi and English, raw takes. Sunk Cost uses only the phrases listed in `VOICE`, because each take can start with the spoken direction. The others are cut from `FILM_LANG.json`.
- `render.sh FILM OUTDIR LANG...`: draws the film once, then writes a web-ready film and captions for each language, at -14 LUFS.

Give the output folder to `studio/stitch`, which adds the opening card and writes the site copies in `public/videos`. Use `CRF=12` so the picture is not compressed twice.

Needs `ffmpeg`, the fonts Bebas Neue and Inter, and `pip install pycairo numpy opencv-python-headless pillow`.
