# Stitch

Puts the opening card on every film, joins its shots, and writes the web files.

```bash
node studio/stitch/stitch.mjs SHOTS_FOLDER [film ...]
```

- `films.mjs`: for each film, its opening cards, its shots in order and its captions.
- `disclaimer.html`: draws the opening cards in the site's type and colours, moving like the deck.
- `captions/`: English subtitles, timed within each shot. The tool moves them to the right place in the finished film.
- `stitch.mjs`: 1280x960, 24 fps (or the film's own `fps`), sound at -14 LUFS. Writes to `public/videos`.

The shots are not in this repository. `ep01_final.mp4` is Naveen's final cut of episode 1, `ep02_final.mp4` and `ep03_final.mp4` are the finished episodes 2 and 3, and `sunk_cost-en.mp4` comes from `studio/poub/render.sh`.

To add an episode, put its shots in the folder, add it to `films.mjs`, write its captions, then follow the note in `content/films.ts`.

Needs `ffmpeg` and `playwright`. `fonts/` holds Noto Sans Devanagari under the SIL Open Font License.
