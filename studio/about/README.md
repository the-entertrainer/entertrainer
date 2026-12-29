# The film about Naveen

What plays when you open his card. Naveen says hello, then splits into every style of art there is until they fill a room, then the drawn one he picks tells you about himself.

Everything hangs off `film.json`. One command does the rest, and only redoes what changed:

```bash
python studio/about/make.py WORK                               # sound, mouths, pictures, film, checks
python studio/about/voice.py WORK --use VO.wav                 # first, if there is a new voiceover
python studio/about/make.py WORK --check                       # only the checks
node studio/about/render.mjs WORK 3 20.5                       # just these moments, as pictures
```

1. **`film.json`**: the script (`say` for the voice, `show` for the caption), the rests worth stretching (`pause`), which lines want to start on a beat of the music (`opens`, in seconds before the words), and which word each picture lands on. `title` times the card that says what he does. `"hotel1/cleaning-.15"` means just before he says cleaning. `clips` says when each word is said in the painted clips.
2. **`voice.py`**: finds every word in the voiceover to a fiftieth of a second, and checks it against the script. `--use VO.wav` takes a finished voiceover, which is how the film is made now. `--me ME.wav` makes a read from the tone of a recording instead, on this computer, with Qwen3-TTS.
3. **`sound.py`**: sets the voice on the music. The words are never sped up, slowed or cut. Only the rests between lines move, so that scenes open on a beat of the piano and its last chord falls just after his last word. Then every picture moves to the nearest note. It also makes the mix, from real recordings in `sfx/`.
4. **`wall.py`**: eases the filmed and painted Naveens so each mouth is on its word, and lays out the wall of screens.
5. **`film.html`** and **`render.mjs`**: draw every frame from the time alone, and write the web files. `room()` is the opening, `naveen()` the drawn character, `SCENES` the rest. `TURN` is how one scene becomes the next: something in the last picture always grows into the new one, so there are no plain cuts.
6. **`make.py`** then checks the finished film: no picture jumps, the loudness is right, every word is heard and is where its picture is, and no caption sits on another.

- `voice/naveen.m4a`: the voiceover Naveen supplied, whole and unprocessed, with `words.json` saying where each word is. To change a word, ask him for a new one instead of patching a line.
- `sfx/`: every sound, all CC0 recordings of real things. `SOURCES.md` lists them. The music is one piano performance from start to finish. No loops, no kalimba, no synthesized sounds.
- `clips/`: `real.mp4` is the opening shot, which Naveen made from his own photo with Gemini and chose himself. It is AI video, cropped to the film's 4:3 and eased to the voice (`real` in `film.json`). If anyone asks, say so. The rest are the painted Naveens, lip-synced on Sogni from `naveen.jpg`, and always clearly artwork.
- `sogni.mjs`: how the painted clips were made. It only ever uses the plan, never paid credits.

The verse is Rig Veda 1.164.39, यस्तन्न वेद किमृचा करिष्यति: one who does not know that, what will they do with the verse? The English in the film is a free rendering, so it says "After".

Needs `ffmpeg`, `playwright`, and `pip install numpy scipy opencv-python-headless pedalboard faster-whisper transformers torchaudio`, plus `qwen-tts sherpa-onnx soundfile` for a new read. Kalam is under the SIL Open Font License.
