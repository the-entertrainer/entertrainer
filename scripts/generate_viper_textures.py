"""Generate seamless, cinema-grade monochrome pit-viper PBR textures.
Organic rounded overlapping keeled scales (zero sharp grid/waffle look),
rich dark velvet markings with luminous silver margins, and razor-sharp eye iris.
"""
import math
import os
from PIL import Image

OUT_DIR = "scripts/viper_textures"
os.makedirs(OUT_DIR, exist_ok=True)


def clamp(v, lo=0.0, hi=1.0):
    return lo if v < lo else hi if v > hi else v


def smoothstep(e0, e1, x):
    t = clamp((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def hash2(ix, iy):
    n = (ix * 374761393 + iy * 668265263) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFFFF) / float(0x1000000)


def value_noise(x, y, px, py):
    ix = int(math.floor(x)) % px
    iy = int(math.floor(y)) % py
    fx = x - math.floor(x)
    fy = y - math.floor(y)
    ux = fx * fx * (3.0 - 2.0 * fx)
    uy = fy * fy * (3.0 - 2.0 * fy)
    ix1 = (ix + 1) % px
    iy1 = (iy + 1) % py
    a = hash2(ix, iy)
    b = hash2(ix1, iy)
    c = hash2(ix, iy1)
    d = hash2(ix1, iy1)
    return (a + (b - a) * ux) + ((c - a) + (a - b - c + d) * ux) * uy


def fbm(u, v, base_x=8, base_y=8, octaves=4):
    val = 0.0
    amp = 0.5
    norm = 0.0
    fx, fy = base_x, base_y
    for _ in range(octaves):
        val += amp * value_noise(u * fx, v * fy, fx, fy)
        norm += amp
        amp *= 0.5
        fx *= 2
        fy *= 2
    return val / norm


def build_body_maps(size=1024):
    COLS = 26  # natural rounded overlapping scales around circumference
    ROWS = 34  # staggered rows per tile
    SADDLES = 3

    heights = [0.0] * (size * size)
    albedo = bytearray(size * size * 3)
    rough = bytearray(size * size)
    ao = bytearray(size * size)

    # Evaluate overlapping imbricated scales from 2 adjacent rows so tips genuinely overlap lower row!
    def scale_eval(u, v):
        best_h = 0.0
        best_ao = 0.35
        best_keel = 0.0
        best_id = 0.5
        best_inside = 0.0
        gy = v * ROWS
        base_row = int(math.floor(gy))
        # Check current row and previous/next staggered row for genuine physical overlap
        for dr in (-1, 0, 1):
            ri = base_row + dr
            fy = gy - ri  # 0 = trailing tip pointing toward tail, 1 = root under upper row
            if fy < -0.22 or fy > 1.05:
                continue
            stagger = 0.5 if (ri % 2 == 1) else 0.0
            gx = u * COLS + stagger
            base_col = int(math.floor(gx))
            for dc in (-1, 0, 1):
                ci = base_col + dc
                fx = gx - ci
                # Rounded lancehead/teardrop viper scale SDF (organic, smooth curves!)
                dx = (fx - 0.5) * 2.0
                # Center shifted slightly toward root
                dy = (fy - 0.42) * 1.95
                # Taper width gently toward trailing tip (fy small)
                taper = 0.65 + 0.45 * clamp(fy, 0.0, 1.0)
                dist = math.sqrt((dx / (taper * 0.98)) ** 2 + (dy / 1.15) ** 2)
                if dist < 1.06:
                    inside = 1.0 - smoothstep(0.76, 1.04, dist)
                    # Overlapping ramp: tip floats prouder over the row behind it!
                    ramp = 0.25 + 0.75 * smoothstep(1.0, 0.0, clamp(fy, 0.0, 1.0))
                    # Soft organic dome + subtle central longitudinal keel
                    dome = math.sqrt(max(0.0, 1.0 - min(1.0, dist * 0.92) ** 2))
                    keel = math.exp(-((dx * 3.8) ** 2)) * smoothstep(0.0, 0.35, fy) * (1.0 - smoothstep(0.72, 1.0, fy))
                    h = inside * (0.48 * dome * ramp + 0.22 * keel * ramp + 0.14 * ramp)
                    # Higher row slightly overlaps lower row
                    priority_h = h + (dr * 0.06)
                    if priority_h > best_h:
                        best_h = priority_h
                        best_inside = inside
                        best_keel = keel * inside
                        best_ao = clamp(0.45 + 0.55 * smoothstep(0.02, 0.38, inside), 0.0, 1.0)
                        best_id = hash2(ci % COLS, ri % ROWS)
        return clamp(best_h, 0.0, 1.0), best_ao, best_keel, best_id, best_inside

    for y in range(size):
        v = y / float(size)
        sad_phase = v * SADDLES * 2.0 * math.pi
        for x in range(size):
            u = x / float(size)
            d_top = min(u, 1.0 - u)
            belly_m = smoothstep(0.32, 0.43, d_top)

            n_lo = fbm(u, v, 6, 6, 3)
            n_hi = fbm(u, v, 22, 22, 3)

            h_s, ao_s, keel_s, sid, ins_s = scale_eval(u, v)

            # Ventral smooth transverse belly plates
            by = v * (ROWS * 0.5)
            bfy = by - math.floor(by)
            bp = smoothstep(0.04, 0.18, bfy) * (1.0 - smoothstep(0.88, 1.0, bfy))
            h_b = bp * (0.34 + 0.22 * (1.0 - bfy))
            ao_b = 0.52 + 0.48 * bp

            h_val = h_s * (1.0 - belly_m) + h_b * belly_m + (n_hi - 0.5) * 0.045
            heights[y * size + x] = h_val
            ao_val = ao_s * (1.0 - belly_m) + ao_b * belly_m

            # Organic monochrome pit-viper diamond saddle markings (like a Gaboon / Russell's / silver viper!)
            wob = (n_lo - 0.5) * 1.15
            sad = math.cos(sad_phase + wob + math.sin(d_top * 5.0) * 1.8)
            lat = math.cos(sad_phase * 2.0 + d_top * 13.0 + wob * 1.2)
            # Broad dark obsidian saddle cores
            core = smoothstep(0.05, 0.48, sad) * (1.0 - smoothstep(0.16, 0.34, d_top))
            # Luminous pale silver-ivory halo border around each saddle
            halo = smoothstep(-0.22, 0.10, sad) * (1.0 - smoothstep(0.15, 0.48, sad)) * (1.0 - smoothstep(0.22, 0.38, d_top))
            flank = smoothstep(0.20, 0.65, lat) * smoothstep(0.12, 0.23, d_top) * (1.0 - smoothstep(0.30, 0.40, d_top))

            # Rich obsidian-graphite natural skin tone (Leica monochrome silhouette!)
            base = 0.22 + (sid - 0.5) * 0.065 + (n_hi - 0.5) * 0.06
            base += keel_s * 0.095 * (1.0 - belly_m)
            lum = base
            lum = lum * (1.0 - core * 0.62) + 0.045 * (core * 0.62)
            lum = lum * (1.0 - flank * 0.44) + 0.06 * (flank * 0.44)
            lum = lum + halo * 0.14

            # Subtle charcoal-slate underside plates
            belly_lum = 0.28 + (n_lo - 0.5) * 0.06 - bfy * 0.05
            lum = lum * (1.0 - belly_m) + belly_lum * belly_m

            lum *= (0.52 + 0.48 * ao_val)
            lum_u8 = int(clamp(lum, 0.03, 0.94) * 255.0)
            i3 = (y * size + x) * 3
            albedo[i3] = lum_u8
            albedo[i3 + 1] = lum_u8
            albedo[i3 + 2] = lum_u8

            # Organic satin-keratin roughness: smooth scale tops (0.28..0.38), velvety dark saddles (0.52), matte crevices (0.88)
            wet = clamp(ins_s * (1.0 - belly_m) + bp * belly_m, 0.0, 1.0)
            r_val = 0.88 - wet * (0.48 + keel_s * 0.14) + core * 0.12 + (n_hi - 0.5) * 0.07
            rough[y * size + x] = int(clamp(r_val, 0.24, 0.92) * 255.0)
            ao[y * size + x] = int(clamp(ao_val, 0.22, 1.0) * 255.0)

    # Tangent-space normal map (gentle organic relief, zero jagged waffle artifacts)
    normal = bytearray(size * size * 3)
    STRENGTH = 3.2
    for y in range(size):
        ym = (y - 1) % size
        yp = (y + 1) % size
        for x in range(size):
            xm = (x - 1) % size
            xp = (x + 1) % size
            tl = heights[ym * size + xm]; t = heights[ym * size + x]; tr = heights[ym * size + xp]
            l  = heights[y  * size + xm];                              r  = heights[y  * size + xp]
            bl = heights[yp * size + xm]; b = heights[yp * size + x]; br = heights[yp * size + xp]
            gx = ((tr + 2.0 * r + br) - (tl + 2.0 * l + bl)) * STRENGTH
            gy = ((bl + 2.0 * b + br) - (tl + 2.0 * t + tr)) * STRENGTH
            nx, ny, nz = -gx, gy, 1.0
            inv = 1.0 / math.sqrt(nx * nx + ny * ny + nz * nz)
            i3 = (y * size + x) * 3
            normal[i3]     = int((nx * inv * 0.5 + 0.5) * 255.0)
            normal[i3 + 1] = int((ny * inv * 0.5 + 0.5) * 255.0)
            normal[i3 + 2] = int((nz * inv * 0.5 + 0.5) * 255.0)

    Image.frombytes("RGB", (size, size), bytes(albedo)).save(f"{OUT_DIR}/viper_albedo.png", "PNG")
    Image.frombytes("RGB", (size, size), bytes(normal)).save(f"{OUT_DIR}/viper_normal.png", "PNG")
    Image.frombytes("L",   (size, size), bytes(rough)).save(f"{OUT_DIR}/viper_roughness.png", "PNG")
    Image.frombytes("L",   (size, size), bytes(ao)).save(f"{OUT_DIR}/viper_ao.png", "PNG")


def build_eye_map(size=512):
    """High-contrast monochrome viper iris with razor-sharp vertical slit pupil."""
    rgb = bytearray(size * size * 3)
    cx = cy = size * 0.5
    for y in range(size):
        dy = (y - cy) / cx
        for x in range(size):
            dx = (x - cx) / cx
            r = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)
            if r > 1.0:
                lum = 0.04
            else:
                fibers = 0.5 + 0.5 * math.sin(ang * 42.0 + fbm(r, (ang + math.pi) / (2 * math.pi), 6, 12, 3) * 4.5)
                iris_lum = 0.56 + fibers * 0.22 - r * 0.34
                limbal = smoothstep(0.72, 0.96, r)
                iris_lum *= (1.0 - limbal * 0.85)
                slit_w = 0.105 * math.sqrt(max(0.0, 1.0 - min(1.0, (dy / 0.85) ** 2)))
                if abs(dy) < 0.845 and slit_w > 1e-4:
                    slit = 1.0 - smoothstep(slit_w * 0.72, slit_w * 1.15, abs(dx))
                    pupil_rim = math.exp(-((abs(dx) - slit_w * 1.18) / 0.042) ** 2) * (1.0 - smoothstep(0.70, 0.84, abs(dy)))
                else:
                    slit = 0.0
                    pupil_rim = 0.0
                lum = iris_lum * (1.0 - slit) + 0.01 * slit + pupil_rim * 0.18
            v = int(clamp(lum, 0.0, 1.0) * 255.0)
            i3 = (y * size + x) * 3
            rgb[i3] = v; rgb[i3 + 1] = v; rgb[i3 + 2] = v
    Image.frombytes("RGB", (size, size), bytes(rgb)).save(f"{OUT_DIR}/viper_eye.png", "PNG")


if __name__ == "__main__":
    build_body_maps(1024)
    build_eye_map(512)
    print("Regenerated organic PBR viper textures in", OUT_DIR)
