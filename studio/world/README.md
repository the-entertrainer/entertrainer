# Tukka's world

Short films that act an idea out instead of explaining it. The first is the Spotlight Effect.

**Tukka** (तुक्का, "a wild guess") always guesses wrong first. Then the world shows him how it really is. He is an original character: marker outlines, big touching eyes, a sausage nose, and one curl that reacts before he does.

| File | What it is |
|---|---|
| `spotlight.sifz` | The film as a Synfig project |
| `spotlight.py` | The film: every camera move, light and gesture, by frame |
| `world.py` | The wedding, the camera, the light |
| `cast.py` | Tukka and the guests |
| `sound.py` | The soundtrack, made from scratch and timed to the frames |
| `../rig/synrig.py` | Writes shapes and dials as a Synfig file |

## The camera
Everything stands at a real depth. Synfig works out its size, position and blur from these dials, so parallax and depth of field come from one camera.

| Dial | What it does |
|---|---|
| `cam_x`, `cam_y`, `cam_z`, `cam_lens` | Where the camera is, and how long its lens is |
| `focus_z`, `aperture` | What is sharp, and how soft the rest gets |
| `dark`, `lamps`, `warm` | The light in the room |
| `beam`, `beam_x`, `guest_*_beam`, `crowd_beam_*` | The spotlights |
| `stare` | The eyes Tukka imagines |
| `guest_*_act` | Each guest hiding their own small disaster |
| `t_*` | Tukka: limbs, face, curl, stain |

## Render
Needs `synfig`, `ffmpeg`, and Python with `numpy`. A full render takes about 10 to 15 minutes on four cores. Set `FRAMES=some/dir` to keep finished frames and resume.
```bash
studio/world/render.sh out.mp4
```
