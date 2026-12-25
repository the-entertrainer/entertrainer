---
name: mythos-director
description: Directs widescreen 2.39:1 (1920x804) 12 fps-on-2s animated short films with multi-plane 2D+3D parallax, volumetric lighting, a bespoke sculpted title card, slow-motion climax choreography, 3D LUT grading, and -14 LUFS cinematic audio. Portable across Claude, ChatGPT, and Gemini with Blender EEVEE and Grease Pencil.
---

# mythos-director

Directs theatrical 2.39:1 widescreen (`1920x804`, stylized 12 fps animation delivered inside a 24 fps H.264 Main-profile MP4) animated short films from any story, genre, or idea using Blender EEVEE and Grease Pencil. Every creative choice (art style, color script, title design, lighting mood, voice casting, instrumentation, and LUT) comes directly from the user's story.

## Non-negotiable craft rules

1. **True 3D multi-plane depth.** Do not replace a multi-plane Blender scene with a flat 2D Ken Burns slideshow. Solve bottlenecks cleanly with chunked frame ranges, hard `CLIP` alpha sorting, and localized volume cubes.
2. **Rigid, true-to-model character cels.** Do not rubber-warp 2D character cutouts (`scale.x` / `scale.z` squash-and-stretch) to fake motion. Create energy through 3D camera choreography, parallax layers, 3D projectiles/particles, drifting smoke, pose-to-pose match cuts, and 2D Grease Pencil smear and impact frames.
3. **Character-free background plates.** Never place a foreground character cutout in front of a background plate that already contains a central figure.
4. **Bespoke sculpted title card.** Avoid plain system fonts or abrupt cuts. Composite a story-specific sculpted title emblem over pitch black using additive blending so it floats inside atmospheric smoke with zero visible box edges.
5. **Organic atmosphere.** Avoid flat glowing spheres as embers or sparks. Use real volumetric lighting, soft shadows, ambient occlusion, drifting mist planes with vertical alpha fade, and thin directional particles (ash, rain streaks, dust motes).
6. **Mandatory visual QA.** Render and inspect a contact sheet of every scene before full rendering, and check a final 8-frame contact sheet from the LUT-graded MP4 before delivering.

## Workflow

### 1. Build a short Production Bible from the story
If the user has not shared a story or idea yet, ask what they want to turn into a film first. Then lock:
- **Art style:** One cohesive hand-inked 2D look suited to the genre (dark seinen anime, graphic noir, painterly chiaroscuro, neo-anime sci-fi).
- **3-tone color script:** Deep shadow, atmospheric midtone, and one highlight accent, plus an optional climax palette shift.
- **Title emblem:** Material and letterform rooted in the world (antique gold, brushed chrome, weathered stone, etched ink).
- **Audio direction:** Narration language, vocal tone, musical palette, and diegetic sound effects.

### 2. Multi-act storyboard and audio-first pacing (45 to 150 s, 12 fps)
- **Act I (World scale and hero intro):** Wide 3D parallax fly-in, then an intimate hero beat.
- **Title card:** Timed to the spoken reveal of the title or hero name, fading smoothly in and out through mist.
- **Act II (Escalation):** Dynamic multi-plane action with 3D elements crossing in front of and behind the hero, revealing the obstacle or antagonist via lateral trucking.
- **Silence void (0.8 to 1.2 s):** Brief dip to black, music drop (`-28 dB`), isolated heartbeat or wind, tight macro detail shot.
- **Act III (Speed-ramp climax):** Fast pre-climax beat, 2-frame Grease Pencil impact burst on the sub-bass drop, then a dramatic slow-motion low-angle crane-up through light and smoke.
- Keep the frame free of burned-in karaoke captions; let composition and the title card carry the cinema feel.

### 3. Generate style-locked depth layers
Generate one hero reference portrait first and reuse it across every character cel for consistent face, hair, costume, and line weight. Keep cutout layers on pure flat white (`#FFFFFF`):
- **Foreground framing:** Rocks, arches, or foliage strictly on the outer 20% left and right edges.
- **Midground strip:** Silhouetted architecture, trees, or crowds along the lower 55%, top 45% pure white.
- **Hero and antagonist cels:** Rigid full-body poses with no baked ground shadow.
- **Far backdrop (21:9):** Sky and world vista completely free of characters.
- **Title emblem (21:9):** Sculpted letters centered on pure pitch black (`#000000`).

Key pure-white layers with connected-component alpha extraction (preserving small interior highlights like eyes and teeth), 1 px edge erosion, and darkened anti-aliased fringe.

### 4. Stage the Blender EEVEE multi-plane world
- Set `BLENDER_EEVEE` to `960x402` or `1280x536` (exact 2.39:1, Lanczos-upscaled to `1920x804` in post), `12 fps`, `taa_render_samples = 2-4`, `use_gtao = True`, `use_soft_shadows = True`, `use_volumetric_lights = True` (`volumetric_tile_size = '16'`, `volumetric_samples = 8`), subtle bloom (`threshold = 1.15`, `intensity = 0.09`), and `Filmic` + `Medium High Contrast`.
- Place a localized `Principled Volume` haze cube (`Density = 0.015-0.022`, `Anisotropy = 0.62`) lit by a 3D volumetric key spotlight and subtle ground fill.
- Separate planes along Y: foreground framing (`Y = -3.0 m`), 3D projectiles/particles (`-1.6 m` to `+2.6 m`), hero cel (`Y = 0 m`), drifting smoke (`Y = +4.2 m`), midground strip (`+7.5 m` to `+9.0 m`), far backdrop (`+15 m` to `+19 m`).
- Use `Principled BSDF` (`Emission Strength = 0.72`) with `blend_method = 'CLIP'` (`alpha_threshold = 0.45`) on RGBA cutouts for crisp Z-sorting and fast renders.
- Blend the pitch-black title emblem using `ShaderNodeAddShader` (`Transparent BSDF + Emission`).
- Fade drifting smoke planes vertically with a bell-curve alpha gradient (`0.06 -> 0`, `0.45 -> 1`, `0.94 -> 0`) so horizontal edges never show.

### 5. Camera choreography and Grease Pencil FX
- Drive the master camera with a `TRACK_TO` constraint on a target empty. Use `CONSTANT` interpolation on the final frame of each shot so cameras never drift across cuts.
- Mix motivated moves: crane-in for scale, slow dolly for intimacy, lateral truck for parallax, subtle handheld tremor for tension, and a low-angle crane-up with orbital sweep for the climax.
- Parent a 2D Grease Pencil FX object to the camera for 1 to 3 frame smear arcs and a 2-frame radial impact burst timed to the climax drop.

### 6. Score, voiceover, and `-14 LUFS` master
- Generate narration in act segments so silence voids and climax hits land on the exact frame.
- Apply clean vocal shaping (`highpass=f=55`, gentle warmth around `110 Hz`, mud cut at `320 Hz`, presence at `3.2 kHz`, `4:1` compression).
- Build a 3-stem dynamic score (atmosphere, tension build, `-28 dB` silence void, climax drop) with frequency-selective ducking above `120 Hz`, normalized to **`-14 LUFS`, `-1.0 dBTP`**.

### 7. Chunked render, 3D LUT grade, and final encode
- Render 1 QA frame per scene into a contact sheet and fix any ghosted figures, box seams, mist edges, or tight headroom (keep heads inside an 88% vertical safe box).
- Render full `12 fps` frames in chunks (`~160` frames per batch) in headless Blender (`blender -b master.blend -s <start> -e <end> -a`; add `xvfb-run -a` if running on a headless Linux box without a display).
- Apply a `33x33x33` theme-matched film print `.cube` LUT and encode via FFmpeg to **Full HD `1920x804`, `24 fps` container (holding each 12 fps frame for 2 ticks), H.264 Main Profile Level 4.0, `+faststart`**.
- Use `split`, `trim`, `fade`, and `concat` for transitions around the title card and silence void (never chain `fade=out` and `fade=in` back-to-back on one stream).
- Check an 8-frame contact sheet from the final MP4 before delivery.
