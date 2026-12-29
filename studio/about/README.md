# The film about Naveen

What plays when you open his card. Naveen says hello, then splits into every style of art there is until they fill a room, then the drawn one he picks tells you about himself.

Everything hangs off `film.json`. One command does the rest, and only redoes what changed:

```bash
python studio/about/make.py WORK                               # sound, mouths, pictures, film, checks
python studio/about/make.py WORK --me ME.wav                   # a new read in his voice first
python studio/about/make.py WORK --check                       # only the checks
node studio/about/render.mjs WORK 3 20.5                       # just these moments, as pictures
```

1. **`film.json`**: the script (`say` for the voice, `show` for the caption), how long he rests after each line, how fast he talks, and which word each picture lands on. `title` times the card that says what he does. `"hotel1/cleaning-.15"` means just before he says cleaning. `clips` says when each word is said in the painted clips.
2. **`voice.py`**: reads the whole script in his voice, in one go, several times. It runs on this computer with Qwen3-TTS, so it is free and nothing is uploaded. Whisper checks the words, a forced aligner finds each one to a fiftieth of a second, and the take kept is the one that sounds most like him without running its lines together. It takes only the tone of his voice from the recording: short samples of unrelated words first, then the one most like him holds the full read steady. Copying how he said the lines in it too made some of them sound like the recording and others not. Listen to the others too: `--use TAKE.wav` picks one yourself.
3. **`sound.py`**: slows the read to his own pace, opens up the breaths, sets the pauses, and works out when every word, picture, mouth, caption and sound is due. It also makes the mix, from real recordings in `sfx/`.
4. **`wall.py`**: eases the filmed and painted Naveens so each mouth is on its word, and lays out the wall of screens.
5. **`film.html`** and **`render.mjs`**: draw every frame from the time alone, and write the web files. `room()` is the opening, `naveen()` the drawn character, `SCENES` the rest.
6. **`make.py`** then checks the finished film: no picture jumps, the loudness is right, every word is heard and is where its picture is, and no caption sits on another.

- `voice/naveen.m4a`: the narration in one take, cloned at his request from a recording he made for this, with `words.json` saying where each word is. The recording itself is kept out of this repository. Use the clone only for words he has approved. He turned down a deep library voice, and a rushed read, so keep it natural, close to him and unhurried, with no added bass. To change a word, make the whole read again instead of patching a line.
- `sfx/`: every sound, all CC0 recordings of real things. `SOURCES.md` lists them. No synthesized sounds.
- `clips/`: `real.mp4` is the opening shot, which Naveen made from his own photo with Gemini and chose himself. It is AI video, cropped to the film's 4:3 and eased to the voice (`real` in `film.json`). If anyone asks, say so. The rest are the painted Naveens, lip-synced on Sogni from `naveen.jpg`, and always clearly artwork.
- `sogni.mjs`: how the painted clips were made. It only ever uses the plan, never paid credits.

The verse is Rig Veda 1.164.39, यस्तन्न वेद किमृचा करिष्यति: one who does not know that, what will they do with the verse? The English in the film is a free rendering, so it says "After".

Needs `ffmpeg`, `playwright`, and `pip install numpy scipy opencv-python-headless pedalboard faster-whisper transformers torchaudio`, plus `qwen-tts sherpa-onnx soundfile` for a new read. Kalam is under the SIL Open Font License.
