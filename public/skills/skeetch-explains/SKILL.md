---
name: skeetch-explains
description: Produces animated "Skeetch Explains" 2D explainer videos in Graham Shaw's hand-drawn felt-tip marker style using solo Skeetch in Blender Grease Pencil, Spriter-inspired Bendy Bones (Flexi-Bones), 6 phonetic lip-sync mouth visemes, animated chalkboard illustrations, 3-layer multiplane environments, and full-screen animated scribble title cards with zero generative video or Sogni API dependencies. Use whenever the user asks for a Skeetch Explains episode, a hand-drawn marker explainer video, or wants to pose or animate Skeetch.
---
# Skeetch Explains (Skeetch)

Directs, animates, lip-syncs, and masters solo-host **"Skeetch Explains"** 2D cartoon explainer videos in headless Blender (`BLENDER_EEVEE` 1-sample flat emissive multiplane + Grease Pencil Flexi-Bones) with animated chalkboard doodles, full-screen scribble title cards, pycairo complex visual cutaways, and broadcast `-14 LUFS` stereo audio, without using Sogni or generative video APIs.

## Core Creative Rules (Non-Negotiable)

1. **Solo Host Only (Skeetch)**: Use ONLY **Skeetch** (`Voice: Puck`) as the on-screen character. Do not crowd the frame with multi-character group banter.
2. **Animated Full-Screen Scribble Opening Title Card (No Spoken Intro Tag, No End Card)**:
   - NEVER say "Skeetch explains" or "Sketch explains" in the voiceover. Begin the spoken narration directly with the topic hook.
   - Open every video with a full-screen hand-drawn cartoony scribble animation: energetic marker strokes sketch **"Skeetch Explains"**, followed in the same continuous animation by the episode's topic title (for example, *"Why sharks are older than trees..."*).
   - Do NOT add an end title card. End cleanly on Skeetch's closing visual beat and punchline.
3. **Unique, Non-Templated Intros Every Episode**: Never reuse the exact same opening blocking across videos. Vary how Skeetch enters and how the camera discovers him (for example: walking in from off-screen to his blackboard as the camera pans and zooms closer; starting tight on a chalk doodle and pulling back to reveal Skeetch; popping up from behind the foreground desk; or strolling past the starry window).
4. **Context-Based Acting (Zero Constant Wiggling)**: Never spam continuous rubber-hose noodle waves or constant idle flailing. Keep Skeetch grounded with natural weight, calm breathing, subtle blinks, and purposeful gestures driven strictly by the narration (walking to the board, turning to sketch/point at a chalk doodle, shrugging at an absurd fact, leaning in on a key twist).
5. **Interactive Blackboard + Complex Full-Screen Cutaways**:
   - Use the room's **green blackboard** inside the 3D scene as an active animated canvas for visual concepts, labels, and funny hand-drawn chalk illustrations that appear in sync with Skeetch's explanation.
   - Reserve **full-screen animated pycairo cutaways** for complex multi-part visual explanations (timelines, orbital mechanics, anatomical diagrams) that need the full canvas.

## Mandatory 3-Layer Multiplane Staging and Spatial Audit

Never bake foreground furniture into the flat background plane. Always separate every room into three depth layers:

1. **Layer 1 - Empty Room Background (`Y = +1.40`)**: Empty room shell (walls, wooden plank floor, window, bookshelves, blackboard, lamp) placed via `add_image_plane(..., y=1.40, use_alpha=False)`.
2. **Layer 1b - Animated Blackboard Canvas (`Y = +1.34`)**: An emissive plane aligned flush inside the room's green blackboard frame displaying sequential hand-drawn chalk sketches and funny doodles synced to the voiceover.
3. **Layer 2 - Ground Contact Shadow & Solo Skeetch (`Y = +0.02..+0.14`)**: Feet planted squarely on the wooden floor (`Z = 0.04`), realistic human-to-room scale verified by `audit_scene_spatial_layout(...)`.
4. **Layer 3 - Foreground Furniture (`Y = -0.38`)**: Border-floodfill chromakeyed RGBA foreground props (`matte_chromakey_rgba`) rendered with `Principled BSDF` + `blend_method = 'CLIP'` (`alpha_threshold = 0.45`, `use_pass_z = True`) so EEVEE writes Z-depth and occludes Skeetch cleanly whenever he walks or stands behind foreground furniture.

## Production Workflow

### Step 1: Script and Solo Voiceover

1. Write a sharp, witty 32-45 second solo script for Skeetch (`Puck`) starting directly with the hook (never saying "Skeetch explains").
2. Generate clean `1.0x` voice narration via `text_to_speech:generate_speech` (splitting by major story beat if helpful for exact beat-sync timestamps).
3. Mix with a sidechain-ducked ambient score normalized to `-14 LUFS` stereo 48 kHz WAV and generate synced `.vtt` subtitles.

### Step 2: Storyboard Unique Intro, Chalkboard Gags, and Complex Cutaway

1. Design a fresh opening entrance (e.g., walking from off-screen left to the blackboard while the camera pans and pushes in).
2. Draw funny, hand-sketched chalk illustrations directly on the blackboard canvas (`Y = +1.34`) timed to each beat of the script.
3. Build one bespoke 24 fps full-screen pycairo cutaway for the episode's most complex visual comparison.

### Step 3: Animate, Audit, Master, and Watch-and-Judge

1. Animate Skeetch with `scripts/skeetch_cast_rig.py` (`walk_pose` for forward walks with `assert_forward_walk()`, smooth 8-12 frame eased pose transitions, purposeful pointing/turning/shrugging, and WAV-driven phonetic lip-sync).
2. Run `audit_scene_spatial_layout(...)` and inspect a multi-shot QA contact sheet via `view_file` before full rendering.
3. Composite the animated full-screen scribble `"Skeetch Explains"` + topic intro, live 3-layer Blender shots (with active blackboard doodles), and full-screen complex cutaway into a universal H.264 Main Profile Level 4.0 MP4 (`<= 6.5 MB` for Drive and web streaming) with NO end card.
4. Watch the finished MP4 directly via `view_file` (`watch-and-judge`) to verify natural context-based acting, clean blackboard timing, and zero awkward motion.

## Gotchas

- Never spam `noodle_arm_wave` or `jellify_shock` during normal narration; save exaggerated Flexi-Bone moves strictly for 1-second comedic punchlines if the script truly earns it.
- Never say "Skeetch explains" in the spoken audio track, and never append a static end title card.
- Always use `Principled BSDF` + `blend_method = 'CLIP'` on Layer 3 foreground props so Blender EEVEE writes depth and occludes Grease Pencil strokes behind the furniture.
- Always clean `__pycache__` out of `scripts/` before calling `skills:update_skill`.
