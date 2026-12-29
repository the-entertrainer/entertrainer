# Pigeons of U Block explainers

Explainers acted by the U-Block cast. The canon rigs and sets are not in this repository. Point `POUB_STUDIO` at the `shared_studio` folder of the POUB codebase.

- `stage.py`: the camera. Things stand at real depths, so they shift and blur properly, and wet floors reflect them.
- `sunk_cost_world.py`: the bus stop, the crow and what happens to him.
- `sunk_cost.py`: the edit of The Sunk Cost Fallacy. Every shot, gesture and subtitle is timed to the narration.
- `sunk_cost_sound.py`: the soundtrack. Set `SFX` to a folder with the recorded effects it names (from the Cardboard library).
- `voice/`: the narration in Hindi and English, raw takes. The film uses only the phrases listed in `VOICE`, because each take can start with the spoken direction.
- `render.sh FILM OUTDIR LANG...`: draws the film once, then writes a web-ready film and captions for each language, at -14 LUFS.

Give the output folder to `studio/stitch`, which adds the opening card and writes the site copies in `public/videos/elevate`. Use `CRF=12` so the picture is not compressed twice.

Needs `ffmpeg`, the fonts Bebas Neue and Inter, and `pip install pycairo numpy opencv-python-headless pillow`.
