---
name: skeetch-explains
description: Directs solo-host hand-drawn 2D marker explainer videos ("Skeetch Explains") using an animated scribble opening title, unique non-templated intros, context-based acting, an active chalkboard canvas, full-screen diagram cutaways, and -14 LUFS audio. Portable across Claude, ChatGPT, and Gemini with any 2D animation or Blender Grease Pencil pipeline.
---

# skeetch-explains

Directs solo-host **Skeetch Explains** 2D felt-tip marker explainer videos. This guide is tool-agnostic: use any 2D animation engine (Blender Grease Pencil + EEVEE, After Effects, Cavalry, Rive, or Python `pycairo` + FFmpeg), any image generator for background plates, and any TTS or recorded voiceover tool.

## Core creative rules

1. **Solo host only.** Keep one host on screen (Skeetch). Avoid crowded group banter.
2. **Animated scribble opening title (no spoken intro tag, no end card).**
   - Never say "Skeetch explains" in the voiceover. Start the spoken hook on the very first second.
   - Open with an animated hand-drawn marker title: fast scribble strokes sketch "Skeetch Explains", then flow directly into the episode title (for example, "Why sharks are older than trees").
   - Skip end cards. Finish on the host's final visual beat and punchline.
3. **Unique opening blocking every episode.** Vary how the host enters and how the camera discovers them: walking in from off-screen while the camera tracks to the board, starting tight on a chalk doodle and pulling back, rising from behind a foreground desk, or strolling past a window.
4. **Context-based acting.** Avoid constant idle waving or rubber-hose looping. Keep the host grounded with subtle breathing, natural blinks, and purposeful poses driven by the narration: turning to sketch, pointing at a specific doodle, shrugging at an absurd fact, or leaning in on a twist.
5. **Active chalkboard + full-screen cutaways.**
   - Use the room's green blackboard as a live animated canvas for labels, quick diagrams, and chalk gags synced to the narration.
   - Save full-screen animated cutaways for complex multi-part explanations (timelines, scale comparisons, orbital mechanics, anatomy).

## Three-layer staging (multiplane depth)

Do not bake foreground furniture into the background plate. Separate every room into three depth layers so the host can walk naturally behind desks and props:

1. **Background layer (far plane, opaque):** Empty room shell (walls, wooden floor, window, bookshelves, blackboard frame, lamp). No characters.
   - **Chalkboard sub-layer (flush inside frame):** A separate plane or mask aligned inside the blackboard border that reveals sequential chalk drawings timed to voiceover beats.
2. **Character layer (mid plane):** Soft ground contact shadow plus the solo host with feet planted cleanly on the floor line. Verify head-to-room scale before animating.
3. **Foreground layer (near plane, RGBA cutout):** Desks, chairs, mugs, or plants on transparent backgrounds. Use hard alpha cutout (clipping threshold around `0.45`) instead of soft blended transparency so depth sorting stays clean when the host passes behind furniture.

If using Blender EEVEE, place the layers along the depth axis (for example: background at `Y = +1.40`, chalkboard at `Y = +1.34`, host around `Y = +0.05`, foreground props at `Y = -0.38`) and use `Principled BSDF` with `CLIP` alpha on foreground props so EEVEE writes accurate Z-depth.

## Production workflow

### 1. Script and voiceover
- Ask the user for the topic first if they have not given one.
- Write a sharp 32 to 45 second script (roughly 80 to 110 words) opening directly on the hook.
- Record or generate natural `1.0x` voiceover split by story beat (or timestamped with forced alignment) so chalk reveals land on the exact spoken word.
- Mix voiceover with a subtle sidechain-ducked ambient bed, normalize to **`-14 LUFS`, `-1.0 dBTP`**, stereo 48 kHz WAV, and export a synced `.vtt` subtitle file.

### 2. Storyboard and visual plan
Deliver a compact beat sheet before rendering:
- **Opening title beat:** What marker strokes draw first and how they transition into the topic title.
- **Unique entrance:** Host entry direction + camera move.
- **Chalkboard gags:** 3 to 5 quick hand-drawn chalk sketches with exact timestamps.
- **One complex cutaway:** A dedicated full-screen animated sequence (timeline, diagram, or side-by-side comparison) for the core mechanism.

### 3. Animate, inspect, and master
- Drive lip-sync from the voiceover's RMS amplitude or phoneme timings using 6 basic mouth shapes (rest, closed M/B/P, wide A/E, round O/U, teeth F/V, narrow S/T).
- Use eased 8 to 12 frame pose transitions and subtle anticipation before major gestures.
- Render a single contact sheet covering every major beat and inspect for: floating feet, awkward scale, clipped text, bad alpha edges, and mistimed chalk reveals.
- Export universal H.264 (`yuv420p`, Main Profile Level 4.0, `+faststart`) MP4, target `<= 6.5 MB` for easy web sharing, with no end card.
- Watch the finished MP4 end-to-end and note any stiff acting, pacing gaps, or audio clipping to fix before final delivery.

## Common pitfalls
- Do not overuse exaggerated wobble or shock effects during ordinary narration; save them for one short comedic beat only if the script earns it.
- Do not say the show name in the voiceover or tack on a static outro card.
- Always key foreground props with clean edges and clip alpha so the host occludes properly behind desks and chairs.
