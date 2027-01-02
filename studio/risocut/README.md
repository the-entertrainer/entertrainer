# The films about your mind

Braincurd, drawn as flat cut paper. Every scene grows out of the one before it, and the picture does the teaching: minutes you have paid become the chain, the ruler you check with is the one you built with, a letter you did not finish is a moth round the lamp.

```bash
node studio/risocut/render.mjs WORK spotlight en every 2      # a contact sheet, one picture every 2 seconds
node studio/risocut/render.mjs WORK spotlight en 14.5 41      # only these moments
node studio/risocut/render.mjs WORK spotlight en              # the whole picture, and its list of sounds
python3 studio/risocut/sound.py WORK spotlight en             # the sound, the captions and the finished shot
node studio/stitch/stitch.mjs WORK spotlight-en               # the intro, the opening card, and the files for the site
```

`braincurd` is the intro that opens every film: your mind in a pot of curd, churned until the name splashes out. Render it in `en` and `hi` before you stitch. The logo itself is `utils/braincurd.ts`, which also draws the card on the site. Its music, `braincurd.m4a`, is cut from a clip of logo music Naveen made with Gemini.

The films are `sunk_cost`, `spotlight`, `dunning_kruger`, `zeigarnik`, `bamboo`, `song` (The Curse of Knowledge), `feathers` (People-Pleasing), `elephant` (Inattentional Blindness), `holes` (Survivorship Bias), `reel` (The Peak-End Rule), `lost` (Pluralistic Ignorance), `tents` (The Planning Fallacy), `scooters` (The Frequency Illusion), `stamps` (The Goal Gradient), `web` (Perfectionism), `roti` (Social Comparison), each in `en` and `hi`. The words in the picture are in the language you hear, so each language is drawn on its own.

- `films/FILM.js`: the scenes, when each one starts, how it turns into the next, and the sounds it makes. Everything is timed to a line of the script by name: `on('cafe', .5)` is half a second after the line called cafe starts, `off` is when it ends, `during('cafe', .3)` is part of the way through.
- `kit.js`: the colours, easing, shapes, characters (`rat`, `pigeon`, `crow`) and turns (`TURN`). A frame depends only on its time, so any moment can be drawn alone.
- `page.html`: the stage, with the fonts and the grain of the paper.
- `times.py`: when every line is said. The script, recordings and timing come from `studio/poub` and have not changed.
- `sound.py`: the narrator as always, the music each film has always had (`studio/poub/music`), and the recorded effects in `studio/about/sfx`.

`studio/poub` still holds the older, painted pictures of these films. They are no longer on the site.

Needs `ffmpeg`, `playwright` and `pip install numpy`.
