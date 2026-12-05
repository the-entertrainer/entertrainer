---
name: elevate-explainer
description: Builds and renders thrilling, visual-storytelling 16:9 (1280x720, 24 fps) Entertrainer Elevate explainer videos in both English and Hindi with lip-synced Kenney characters, custom pycairo vector animations, synchronized WebVTT (.vtt) subtitles, and 16:9 poster thumbnails. Use whenever the user asks to create an Elevate video, build a Google Willow-style explainer, produce bilingual EN+HI visual science or tech videos, or add episodes to Entertrainer Elevate.
allowed-tools: text_to_speech
---

# elevate-explainer

Create broadcast-ready 16:9 bilingual (English and Hindi) visual-storytelling explainer videos for Entertrainer Elevate using Python (`pycairo`), lip-synced Kenney character sprites, `text_to_speech`, and FFmpeg.

## When to Use

- The user asks to create a new Entertrainer Elevate episode or Google Willow-style explainer video.
- The user wants a thrilling, crystal-clear visual-storytelling explainer on a viral science, AI, space, physics, or technology topic.
- The user requests synchronized English and Hindi MP4 tracks with external WebVTT (`.vtt`) captions and a 16:9 poster image rather than burned-in subtitles.

## Steps

### 1. Structure Five Visual Storytelling Chapters

Design 5 distinct, fast-paced visual chapters (total runtime 45 to 75 seconds) where every scene centers on one animated visual mechanism rather than text slides:

- **Scene 1 (Hook, dark theme):** Establish a bold scale comparison or surprising paradox immediately.
- **Scene 2 (Mechanism Part 1, light paper theme):** Show the core concept moving in real time (flow diagrams, distance formulas, or side-by-side contrasts).
- **Scene 3 (The Challenge or Action, dark theme):** Visualize the core tension, obstacle, or dramatic engineering step with live gauges or animated diagrams.
- **Scene 4 (The Breakthrough, dark theme):** Show the pivotal moment resolving the tension with unmistakable visual payoff.
- **Scene 5 (Why It Matters, light paper theme):** Summarize real-world impact across 3 compact animated cards and a bottom golden summary strip.

### 2. Generate Bilingual Narration (English and Hindi)

Write two tight, natural spoken scripts (~115 to 140 words each) with `<short pause>` cues between beats. Call `text_to_speech:generate_speech` in parallel for `en-US` and `hi-IN` (using `Charon` with a thrilling, clear documentary explainer style).

- Keep spoken narration at native `1.0x` speed with zero silence stripping.
- Extract the frame-by-frame RMS amplitude envelope from each WAV file at `24 fps` to drive real-time mouth lip-sync on the Kenney host sprite.

### 3. Render 16:9 Visuals in Pycairo

Render directly at `1280x720` (`24 fps`, `cairo.ANTIALIAS_BEST`) using the Entertrainer Elevate palette:

- Alternate dark (`#121110` Dusk with subtle twinkling starfield and radial accent glow) and warm light (`#F7F1E4` Paper with crisp ink lines) scenes for visual rhythm.
- Place the lip-synced Kenney host (`male_idle`, `male_talk`, `male_interact`, `male_think`, `male_cheer0`) on the left (`x = 185, y = 622`) with gentle breathing and lean motion.
- Keep the top-left brand tag (`ENTERTRAINER · <TOPIC>`) and bottom 5px golden progress bar consistent across all scenes.
- Leave the video frame completely free of burned-in captions so external `.vtt` subtitle tracks and the player's EN/HI language switcher work cleanly.

### 4. Run 5-Scene Visual QA Before Full Render

Add a `--qa` mode that renders 5 representative frames (one per chapter) into a 2x3 contact sheet PNG and inspect it visually:

- Verify zero text overlaps with diagrams, gauges, rocket plumes, or card borders.
- Fix any clipping or spacing issues before launching the full 24 fps encode.

### 5. Encode Bilingual MP4s, VTTs, and Poster

Stream raw RGB24 frames across `multiprocessing.Pool` workers directly into FFmpeg stdin for fast deterministic rendering:

1. Mix each narration WAV with a subtle looping ambient bed (`volume=0.06`) normalized via `loudnorm=I=-15:TP=-1.5:LRA=11` to stereo 44.1 kHz.
2. Encode `libx264 -preset medium -crf 22 -pix_fmt yuv420p -movflags +faststart` with AAC `128k` audio.
3. Generate synchronized `WEBVTT` files (`<slug>-en.vtt` and `<slug>-hi.vtt`) and save a crisp 16:9 poster (`<slug>-poster.jpg`).
4. Run `ffmpeg -v error -i <file>.mp4 -f null -` on every output MP4 to verify decode integrity.
5. Register the new episode in `content/elevate-videos.ts` with chapter timestamps, poster path, and EN/HI tracks.

## Gotchas

- **Stray cairo connector lines:** Always call `ctx.new_path()` before independent `ctx.arc(...)` calls so pycairo does not draw unwanted lines between shapes.
- **No burned-in captions:** Elevate videos rely on external `.vtt` files so viewers can toggle English and Hindi cleanly in the player.
- **Consistent pacing across languages:** Drive scene transitions from normalized progress `p = fi / (total_frames - 1)` so English and Hindi narrations of slightly different lengths stay synchronized with all 5 visual chapters.
