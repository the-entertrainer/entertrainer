# The Entertrainer rig

The studio mascot, as a live Synfig rig. Drawn in the flat style of the deck cards.

Synfig is 2D. Each vertex is a 3D point, and its position is worked out by Synfig's own value nodes from the dials below. There are no redrawn views. It is flat 3D: parts turn, foreshorten and pass in front of each other, but there are no meshes or lights.

| File | What it is |
|---|---|
| `entertrainer-360.sifz` | The turnaround. Opens in Synfig 1.5 |
| `entertrainer-acting-test.sifz` | Talking, a gesture, tapping the mark, a walk |
| `entertrainer.py` | The character: shapes, colours, hair |
| `synrig.py` | Turns 3D points into Synfig value nodes |
| `turnaround.py`, `acting.py` | Keyframes for the two clips |

## Dials (exported values in the Synfig Library panel)
| Dial | Range |
|---|---|
| `turn`, `head_turn` | degrees, any value |
| `head_nod`, `head_tilt` | about -0.15 to 0.15 |
| `blink` | 0 open, 0.2 resting, 1 shut |
| `brow`, `smile`, `mouth`, `glow` | 0 to 1 |
| `arm_a_*`, `arm_b_*` | `raise`, `swing`, `fore_raise`, `fore_swing`, in degrees |
| `leg_a_*`, `leg_b_*` | `thigh`, `shin`, in degrees |
| `bob` | up and down, about -0.1 to 0.1 |

## Render
Needs `synfig`, `ffmpeg`, and Python with `numpy` and `Pillow`.
```bash
studio/rig/render.sh turnaround out.mp4
```
