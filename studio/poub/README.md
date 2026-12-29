# Pigeons of U Block explainers

Explainers acted by the U-Block cast. The canon rigs and sets are not in this repository. Point `POUB_STUDIO` at the `shared_studio` folder of the POUB codebase.

- `stage.py`: the camera. Things stand at real depths, so they shift and blur properly, and wet floors reflect them.
- `sunk_cost.py`: The Sunk Cost Fallacy, with Pappu Kauwa. `sunk_cost_sound.py` makes its sound.
- `render.sh FILM OUT.mp4`: draws the film, 1440x1080 at 24 frames a second, at -14 LUFS.

Needs `ffmpeg`, the fonts Bebas Neue and Inter, and `pip install pycairo numpy opencv-python-headless pillow`.
