---
name: elevate-explainer
description: Builds 16:9 bilingual (English and Hindi) visual-storytelling explainer videos with five clear visual chapters, animated diagrams, an expressive host character, external WebVTT (.vtt) subtitles, and -14 LUFS audio. Portable across Claude, ChatGPT, and Gemini with any vector animation and video pipeline.
---

# elevate-explainer

Creates crisp 16:9 (1280x720, 24 fps) bilingual (English and Hindi) visual-storytelling explainer videos. This guide is tool-agnostic: use any vector animation renderer (`pycairo`, SVG/Canvas, After Effects, Motion, or Remotion), any recorded or synthesized narration, and FFmpeg for final mastering.

## When to use
- Creating a fast-paced science, psychology, AI, space, or technology explainer.
- Producing paired English and Hindi video tracks with external WebVTT (`.vtt`) captions instead of burned-in subtitles.

## Workflow

### 1. Ask for the topic and outline five visual chapters
If the user has not shared a topic yet, ask what idea they want to explain and whether they need both English and Hindi tracks.

Structure the video as five distinct visual chapters (45 to 75 seconds total). Each chapter centers on one animated mechanism, never a slide full of bullet points:
1. **Hook (dark stage):** Open with a bold scale comparison or surprising paradox.
2. **Mechanism part 1 (light paper):** Show how the concept works in motion (flow diagram, timeline, or side-by-side contrast).
3. **Challenge or tension (dark stage):** Show the obstacle or bottleneck with live gauges, counters, or moving parts.
4. **Breakthrough (dark stage):** Deliver the visual payoff that resolves the tension.
5. **Why it matters (light paper):** Land real-world impact in up to 3 compact visual cards and one short takeaway line.

### 2. Write and record bilingual narration
- Write two tight, natural spoken scripts (~115 to 140 words each) in English and Hindi, written for the ear rather than literal word-for-word translation.
- Mark short breathing pauses between story beats.
- Keep narration at natural `1.0x` speed with no aggressive silence stripping.
- Extract a frame-by-frame audio amplitude envelope at `24 fps` (RMS per frame) to drive simple open/closed/wide mouth animation on the host character.

### 3. Render 16:9 visuals (Entertrainer palette)
Render directly at `1280x720`, `24 fps`, anti-aliased, using a clean high-contrast light/dark rhythm:
- **Dark stage:** `#0B0B0C` ground, `#F4F2EC` ink, `#FFD43B` accent fill/progress bar.
- **Light paper:** `#FFFFFF` ground, `#161618` ink, `#FFD43B` accent fill paired with `#161618` text (never use yellow text directly on white; use `#8A6500` if yellow-family text is needed).
- **Host framing:** Place a simple vector or sprite host on the lower-left (around `x = 185, y = 622`) with gentle breathing, subtle lean on emphasis, and distinct idle, talk, think, and point poses.
- **Chrome:** Keep a subtle top-left label (`TOPIC`) and a thin bottom 4 to 5 px `#FFD43B` progress bar across all scenes.
- **No burned-in captions:** Leave the lower frame clear so external `.vtt` tracks and language toggles work cleanly.

### 4. Inspect a 5-scene contact sheet first
Before rendering the full animation, export one representative frame per chapter into a 5-frame contact sheet and check:
- Zero text overlapping diagrams, gauges, icons, or card edges.
- Strong foreground/background contrast in both light and dark scenes.
- Clear safe margins around the lower caption zone.

### 5. Master bilingual MP4s, VTTs, and poster
1. Mix each narration track with a subtle ambient music bed (ducked well under speech, around `-22` to `-26 dB`) and normalize with `loudnorm=I=-14:TP=-1.0:LRA=11` to stereo 48 kHz (or 44.1 kHz if required by your target player).
2. Encode both language tracks as `libx264 -preset medium -crf 22 -pix_fmt yuv420p -movflags +faststart` with AAC `128k` audio.
3. Export matching external subtitles (`<slug>-en.vtt` and `<slug>-hi.vtt`) and one crisp 16:9 poster (`<slug>-poster.jpg`).
4. Verify decode integrity with `ffmpeg -v error -i <file>.mp4 -f null -` before sharing.

## Common pitfalls
- **Normalized chapter timing:** Drive visual chapter transitions from normalized progress `p = frame_index / (total_frames - 1)` so English and Hindi tracks of slightly different durations stay cleanly synced to all five visual beats.
- **Path leaks in vector renderers:** In `pycairo` and Canvas, always start a new path (`new_path()` / `beginPath()`) before drawing independent circles or arcs so stray connector lines do not appear.
- **Never bake captions in:** Keep captions external as `.vtt` files so viewers can switch languages or turn captions off.
