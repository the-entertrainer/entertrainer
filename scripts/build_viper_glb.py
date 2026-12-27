"""Build a SINGLE SEAMLESS sculpted, weight-painted 3D monochrome pit viper
matching Entertrainer's exact `e` logo silhouette in Blender 4.0+, export to
public/brand/viper-e.glb, and render 3 Cycles dark-studio proof images.

Upgrades in v2:
- One continuous seamless mesh flowing from whip tail -> coiled body -> muscular neck ->
  broad triangular viper jaw flare -> supraocular brow ridges -> loreal pits -> rounded snout
  (zero neck collar seam!)
- Physical eyelid hemispheres tucked cleanly behind the upper brows so glossy vertical-slit
  eyes read unmistakably open and alive
- Organic satin-keratin PBR shader (no plastic laser clearcoat stripes!)
- Broad soft-studio monochrome lighting carving a luminous dark silhouette
"""
import math
import os
import re
import sys

import bpy
import bmesh
from mathutils import Matrix, Vector

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEX_DIR = os.path.join(REPO_ROOT, "scripts", "viper_textures")
OUT_GLB = os.path.join(REPO_ROOT, "public", "brand", "viper-e.glb")
RENDER_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/cf239df4-1e55-4b4c-ace2-5ff75796d433/scratch/blender_renders"
os.makedirs(RENDER_DIR, exist_ok=True)


def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


def lerp(a, b, t):
    return a + (b - a) * t


def smoothstep(e0, e1, x):
    t = clamp((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def extract_spine_from_brandmark(num_body=136):
    """Extract exact e-snake centerline from utils/brandMark.ts, extend smoothly into head."""
    bm_path = os.path.join(REPO_ROOT, "utils", "brandMark.ts")
    txt = open(bm_path, "r", encoding="utf-8").read()
    m = re.search(r"SNAKE_BODY_PATH =\s*'([^']+)'", txt)
    if not m:
        raise RuntimeError("Could not locate SNAKE_BODY_PATH in utils/brandMark.ts")
    coords = [(float(x), float(y)) for x, y in re.findall(r"([0-9.]+)\s+([0-9.]+)", m.group(1))]
    half = len(coords) // 2

    raw = []
    for k in range(half):
        a = coords[half - 1 - k]
        b = coords[half + k]
        raw.append(((a[0] + b[0]) * 0.5, (a[1] + b[1]) * 0.5))

    for _ in range(5):
        sm = [raw[0]]
        for i in range(1, len(raw) - 1):
            sm.append((
                (raw[i - 1][0] + 2.0 * raw[i][0] + raw[i + 1][0]) * 0.25,
                (raw[i - 1][1] + 2.0 * raw[i][1] + raw[i + 1][1]) * 0.25,
            ))
        sm.append(raw[-1])
        raw = sm

    pts2 = []
    cx, cy = 112.0, 121.0
    scale = 2.65 / 190.0
    for x, y in raw:
        pts2.append(((x - cx) * scale, -(y - cy) * scale))

    cum = [0.0]
    for i in range(1, len(pts2)):
        cum.append(cum[-1] + math.hypot(pts2[i][0] - pts2[i - 1][0], pts2[i][1] - pts2[i - 1][1]))
    total_len = cum[-1]

    pts = []
    idx = 0
    for i in range(num_body):
        u = i / float(num_body - 1)
        target_s = u * total_len
        while idx < len(cum) - 2 and cum[idx + 1] < target_s:
            idx += 1
        span = max(1e-6, cum[idx + 1] - cum[idx])
        f = clamp((target_s - cum[idx]) / span, 0.0, 1.0)
        px = lerp(pts2[idx][0], pts2[idx + 1][0], f)
        py = lerp(pts2[idx][1], pts2[idx + 1][1], f)
        z_outer = 0.03 * smoothstep(0.08, 0.45, u) * (1.0 - smoothstep(0.55, 0.72, u))
        z_neck_lift = 0.30 * smoothstep(0.75, 0.89, u)
        pts.append((Vector((px, py, z_outer + z_neck_lift)), u, False))

    # Build straight forward anatomical head axis continuing directly from neck tangent!
    head_origin = pts[-1][0].copy()
    neck_fwd = (pts[-1][0] - pts[-4][0]).normalized()
    # Keep head gently horizontal & proud
    neck_fwd = Vector((neck_fwd.x, neck_fwd.y, 0.03)).normalized()
    # Head length ~ 0.30m from neck join to broad rounded blunt snout tip
    head_offsets = [0.024, 0.052, 0.084, 0.118, 0.152, 0.186, 0.218, 0.248, 0.272, 0.289, 0.298, 0.303]
    for off in head_offsets:
        hp = head_origin + neck_fwd * off
        pts.append((hp, 1.0 + off / 0.303, True))

    frames = []
    up_hint = Vector((0.0, 0.0, 1.0))
    for i in range(len(pts)):
        a = pts[max(0, i - 2)][0]
        b = pts[min(len(pts) - 1, i + 2)][0]
        t = (b - a).normalized()
        side = t.cross(up_hint)
        if side.length < 1e-4:
            side = Vector((1.0, 0.0, 0.0))
        else:
            side.normalize()
        up = side.cross(t).normalized()
        if up.z < 0:
            up = -up
            side = -side
        frames.append((pts[i][0], t, side, up, pts[i][1], pts[i][2]))

    # Exact head transform at neck join (used to anchor eyes, lids, tongue, head bone)
    head_side = neck_fwd.cross(up_hint).normalized()
    head_up = head_side.cross(neck_fwd).normalized()
    head_left = -head_side
    rot_mat = Matrix((neck_fwd, head_left, head_up)).transposed().to_4x4()
    head_world = Matrix.Translation(head_origin) @ rot_mat

    return frames, head_origin, neck_fwd, head_world


def body_radius(u):
    tip = math.pow(clamp(u, 0.0, 1.0), 0.56)
    mid_swelling = 1.0 + 0.22 * math.sin(u * math.pi * 0.96)
    neck_pinch = 1.0 - 0.25 * smoothstep(0.84, 1.0, u)
    return 0.011 + 0.106 * tip * mid_swelling * neck_pinch


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_viper_material():
    mat = bpy.data.materials.new("ViperSkin")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    # Authentic organic keratin sheen (satin dark silhouette, NOT plastic bowling-ball stripes!)
    bsdf.inputs["Metallic"].default_value = 0.06
    bsdf.inputs["Specular IOR Level"].default_value = 0.58
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.24
        bsdf.inputs["Coat Roughness"].default_value = 0.34
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    def load_img(fname, colorspace="sRGB"):
        img = bpy.data.images.load(os.path.join(TEX_DIR, fname), check_existing=True)
        img.colorspace_settings.name = colorspace
        img.pack()
        return img

    tex_alb = nt.nodes.new("ShaderNodeTexImage")
    tex_alb.image = load_img("viper_albedo.png", "sRGB")
    tex_ao = nt.nodes.new("ShaderNodeTexImage")
    tex_ao.image = load_img("viper_ao.png", "Non-Color")

    mix_ao = nt.nodes.new("ShaderNodeMix")
    mix_ao.data_type = "RGBA"
    mix_ao.blend_type = "MULTIPLY"
    mix_ao.inputs["Factor"].default_value = 0.55
    nt.links.new(tex_alb.outputs["Color"], mix_ao.inputs[6])
    nt.links.new(tex_ao.outputs["Color"], mix_ao.inputs[7])
    nt.links.new(mix_ao.outputs[2], bsdf.inputs["Base Color"])

    tex_rgh = nt.nodes.new("ShaderNodeTexImage")
    tex_rgh.image = load_img("viper_roughness.png", "Non-Color")
    nt.links.new(tex_rgh.outputs["Color"], bsdf.inputs["Roughness"])

    tex_nrm = nt.nodes.new("ShaderNodeTexImage")
    tex_nrm.image = load_img("viper_normal.png", "Non-Color")
    nmap = nt.nodes.new("ShaderNodeNormalMap")
    nmap.inputs["Strength"].default_value = 1.15
    nt.links.new(tex_nrm.outputs["Color"], nmap.inputs["Color"])
    nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_eye_material():
    mat = bpy.data.materials.new("ViperEye")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.035
    bsdf.inputs["Specular IOR Level"].default_value = 1.0
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 1.0
        bsdf.inputs["Coat Roughness"].default_value = 0.02
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(TEX_DIR, "viper_eye.png"), check_existing=True)
    img.colorspace_settings.name = "sRGB"
    img.pack()
    tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_tongue_material():
    mat = bpy.data.materials.new("ViperTongue")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.04, 0.04, 0.045, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.22
    return mat


def build_seamless_viper_mesh(frames, mat, radial_segs=32):
    """Build ONE seamless continuous mesh: tail -> body -> neck -> broad sculpted viper head."""
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    ring_verts = []
    UV_TILE_V = 10.5

    # Exact smooth head cross-section envelope indexed by hu = (u - 1.0) in [0..1]
    def head_profile(hu):
        # Smooth anatomical curve: neck (0) -> broad cheek/temporal jaw flare (0.28) ->
        # heavy brow/eye (0.52) -> loreal pit (0.72) -> nostrils (0.88) -> broad rounded blunt snout (1.0)
        flare = math.exp(-((hu - 0.28) / 0.26) ** 2) * 0.68
        taper = 1.0 - smoothstep(0.42, 1.0, hu) * 0.64
        hw = 0.098 * (1.0 + flare) * taper
        hw = max(0.036, hw)
        h_top = 0.082 * (1.0 + 0.16 * math.exp(-((hu - 0.30) / 0.26) ** 2)) * (1.0 - smoothstep(0.48, 1.0, hu) * 0.58)
        h_bot = 0.072 * (1.0 + 0.10 * math.exp(-((hu - 0.28) / 0.26) ** 2)) * (1.0 - smoothstep(0.50, 1.0, hu) * 0.60)
        brow = 0.036 * math.exp(-((hu - 0.52) / 0.17) ** 2)
        pit = math.exp(-((hu - 0.74) / 0.10) ** 2)
        return hw, max(0.026, h_top), max(0.022, h_bot), brow, pit

    for pos, t, side, up, u, is_head in frames:
        verts = []
        rad = body_radius(min(u, 1.0))
        if is_head:
            hu = clamp(u - 1.0, 0.0, 1.0)
            hw, h_top, h_bot, brow, pit = head_profile(hu)
            # Smoothly blend from last neck ring radius over first 18% of head so zero lip ever exists!
            blend = smoothstep(0.0, 0.20, hu)
        else:
            hu = 0.0
            hw = rad * 1.08
            h_top = rad * 0.94
            h_bot = rad * 0.84
            brow = 0.0
            pit = 0.0
            blend = 0.0

        for j in range(radial_segs):
            theta = (j / float(radial_segs)) * 2.0 * math.pi
            sx = math.sin(theta)   # +1 right (+side), -1 left (-side)
            cz = math.cos(theta)   # +1 dorsal (+up), -1 ventral (-up)
            abs_sx = abs(sx)

            # Body anatomical shape
            bx = sx * rad * 1.08
            bz = cz * rad * (0.94 if cz >= 0 else 0.72 + 0.28 * (1.0 + cz))
            keel = 0.08 * math.exp(-((theta if theta <= math.pi else 2 * math.pi - theta) / 0.30) ** 2) * smoothstep(0.06, 0.30, min(u, 1.0))
            bz += keel * rad

            if is_head:
                # Broad flat-topped triangular lancehead viper skull
                crown_flat = 0.84 if cz > 0.35 else 1.0
                jaw_bulge = 1.0 + 0.14 * math.exp(-((hu - 0.24) / 0.20) ** 2) * smoothstep(-0.4, 0.15, -cz)
                hx = sx * hw * jaw_bulge
                hz = (cz * h_top * crown_flat) if cz >= 0 else (cz * h_bot)

                # Overhanging supraocular brow ridges framing both glossy eyes
                brow_m = math.exp(-((abs_sx - 0.60) / 0.22) ** 2) * smoothstep(0.18, 0.74, cz)
                hz += brow * brow_m
                hx += math.copysign(brow * 0.38 * brow_m, sx)

                # Recessed eye sockets tucked directly beneath the brow ridges
                sock_env = math.exp(-((hu - 0.50) / 0.11) ** 2)
                sock_m = math.exp(-((abs_sx - 0.90) / 0.18) ** 2) * math.exp(-((cz - 0.08) / 0.28) ** 2)
                hx -= math.copysign(0.024 * sock_env * sock_m, sx)

                # Loreal heat-sensing pit dimples
                pit_m = math.exp(-((abs_sx - 0.84) / 0.18) ** 2) * math.exp(-((cz + 0.06) / 0.20) ** 2)
                hx -= math.copysign(0.016 * pit * pit_m, sx)

                # Crisp lateral mouth crease
                mouth_m = math.exp(-((cz + 0.30) / 0.09) ** 2) * smoothstep(0.08, 0.32, hu) * smoothstep(0.70, 0.94, abs_sx)
                hx -= math.copysign(0.011 * mouth_m, sx)

                ox = lerp(bx, hx, blend)
                oz = lerp(bz, hz, blend)
            else:
                ox = bx
                oz = bz

            verts.append(bm.verts.new(pos + side * ox + up * oz))
        ring_verts.append((verts, u))

    # Build continuous quad strips (seam-free tail to snout!)
    for i in range(len(ring_verts) - 1):
        r0, u0 = ring_verts[i]
        r1, u1 = ring_verts[i + 1]
        v0 = u0 * UV_TILE_V if u0 <= 1.0 else UV_TILE_V + (u0 - 1.0) * 0.78
        v1 = u1 * UV_TILE_V if u1 <= 1.0 else UV_TILE_V + (u1 - 1.0) * 0.78
        for j in range(radial_segs):
            jn = (j + 1) % radial_segs
            ua = j / float(radial_segs)
            ub = (j + 1) / float(radial_segs)
            f = bm.faces.new((r0[j], r1[j], r1[jn], r0[jn]))
            f.smooth = True
            f.loops[0][uv_layer].uv = (ua, v0)
            f.loops[1][uv_layer].uv = (ua, v1)
            f.loops[2][uv_layer].uv = (ub, v1)
            f.loops[3][uv_layer].uv = (ub, v0)

    # Cap tail tip
    tail_v = bm.verts.new(frames[0][0] - frames[0][1] * 0.02)
    r_tail = ring_verts[0][0]
    for j in range(radial_segs):
        jn = (j + 1) % radial_segs
        f = bm.faces.new((tail_v, r_tail[jn], r_tail[j]))
        f.smooth = True
        for lp in f.loops:
            lp[uv_layer].uv = (j / float(radial_segs), 0.0)

    # Cap rounded blunt snout tip
    snout_v = bm.verts.new(frames[-1][0] + frames[-1][1] * 0.018)
    r_snout = ring_verts[-1][0]
    for j in range(radial_segs):
        jn = (j + 1) % radial_segs
        f = bm.faces.new((r_snout[j], snout_v, r_snout[jn]))
        f.smooth = True
        for lp in f.loops:
            lp[uv_layer].uv = (j / float(radial_segs), UV_TILE_V + 0.78)

    mesh = bpy.data.meshes.new("ViperMesh")
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new("ViperBody", mesh)
    obj.data.materials.append(mat)
    bpy.context.collection.objects.link(obj)
    return obj


def build_eyes_lids_tongue(head_world, mat, eye_mat, tongue_mat):
    eye_objs, lid_objs = [], []
    # Match broader head profile hu=0.52 -> x = 0.52 * 0.303 = 0.158m forward from neck join
    for side_sign, label in [(1.0, "L"), (-1.0, "R")]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.0255)
        eye = bpy.context.active_object
        eye.name = f"ViperEye_{label}"
        eye.data.materials.append(eye_mat)
        for p in eye.data.polygons:
            p.use_smooth = True

        e_local = Vector((0.158, side_sign * 0.098, 0.022))
        e_dir = Vector((0.40, side_sign * 0.87, 0.22)).normalized()
        e_up = Vector((0.0, 0.0, 1.0))
        e_side = e_up.cross(e_dir).normalized()
        e_up_ortho = e_dir.cross(e_side).normalized()
        eye_rot = Matrix((e_side, e_up_ortho, e_dir)).transposed().to_4x4()
        eye.matrix_world = head_world @ Matrix.Translation(e_local) @ eye_rot

        # Planar circular UV facing outward along e_dir (+Z local) so vertical slit pupil is crystal sharp!
        if not eye.data.uv_layers:
            eye.data.uv_layers.new(name="UVMap")
        uv_l = eye.data.uv_layers[0]
        for poly in eye.data.polygons:
            for li in poly.loop_indices:
                co = eye.data.vertices[eye.data.loops[li].vertex_index].co
                u = clamp(co.x / 0.052 + 0.5, 0.0, 1.0)
                v = clamp(co.y / 0.052 + 0.5, 0.0, 1.0)
                uv_l.data[li].uv = (u, v)
        eye_objs.append(eye)

        # Physical eyelid shell tucked CLEANLY ABOVE the eye socket (+Y local!) when open
        bpy.ops.mesh.primitive_uv_sphere_add(segments=18, ring_count=10, radius=0.0295)
        lid = bpy.context.active_object
        lid.name = f"ViperLid_{label}"
        lid.data.materials.append(mat)
        bm_l = bmesh.new()
        bm_l.from_mesh(lid.data)
        # Keep only the cap sitting in +Y local hemisphere (upper eyelid)
        bmesh.ops.delete(bm_l, geom=[v for v in bm_l.verts if v.co.y < 0.002], context="VERTS")
        bm_l.to_mesh(lid.data)
        bm_l.free()
        for p in lid.data.polygons:
            p.use_smooth = True
        # Rest pose rotated UP/BACK so pupil & iris are 100% open & gleaming!
        lid.matrix_world = head_world @ Matrix.Translation(e_local) @ eye_rot @ Matrix.Rotation(math.radians(-78.0), 4, "X")
        lid_objs.append(lid)

    # Forked tongue tucked subtly inside mouth
    bm_t = bmesh.new()
    segs = [(0.22, 0.0, 0.0038), (0.31, 0.0, 0.0034), (0.40, 0.0, 0.0026)]
    prev_ring = None
    for tx, ty, tr in segs:
        ring = [bm_t.verts.new(Vector((tx, ty + math.sin(k/6*2*math.pi)*tr, -0.020 + math.cos(k/6*2*math.pi)*tr*0.7))) for k in range(6)]
        if prev_ring:
            for k in range(6):
                kn = (k + 1) % 6
                f = bm_t.faces.new((prev_ring[k], prev_ring[kn], ring[kn], ring[k]))
                f.smooth = True
        prev_ring = ring
    for fsign in (1.0, -1.0):
        f = bm_t.faces.new((
            bm_t.verts.new(Vector((0.39, 0.0, -0.020))),
            bm_t.verts.new(Vector((0.48, fsign * 0.024, -0.019))),
            bm_t.verts.new(Vector((0.48, fsign * 0.019, -0.021))),
            bm_t.verts.new(Vector((0.39, fsign * 0.003, -0.022))),
        ))
        f.smooth = True
    t_mesh = bpy.data.meshes.new("ViperTongueMesh")
    bm_t.to_mesh(t_mesh)
    bm_t.free()
    tongue_obj = bpy.data.objects.new("ViperTongue", t_mesh)
    tongue_obj.data.materials.append(tongue_mat)
    tongue_obj.matrix_world = head_world @ Matrix.Translation(Vector((-0.18, 0.0, 0.0)))
    bpy.context.collection.objects.link(tongue_obj)
    return eye_objs, lid_objs, tongue_obj


def build_armature_and_weights(frames, body_obj, eye_objs, lid_objs, tongue_obj, head_origin, neck_fwd, head_world):
    NUM_SPINE = 30
    body_frames = [f for f in frames if not f[5]]

    arm_data = bpy.data.armatures.new("ViperRig")
    arm_obj = bpy.data.objects.new("ViperArmature", arm_data)
    bpy.context.collection.objects.link(arm_obj)
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode="EDIT")

    eb = arm_data.edit_bones
    root = eb.new("root")
    root.head = Vector((0.0, 0.0, 0.0))
    root.tail = Vector((0.0, 0.25, 0.0))

    spine_bones, spine_u = [], []
    for i in range(NUM_SPINE):
        u0 = i / float(NUM_SPINE)
        u1 = (i + 1) / float(NUM_SPINE)
        f0 = body_frames[min(len(body_frames) - 1, int(u0 * (len(body_frames) - 1)))]
        f1 = body_frames[min(len(body_frames) - 1, int(u1 * (len(body_frames) - 1)))]
        b = eb.new(f"spine_{i:02d}")
        b.head = f0[0].copy()
        b.tail = f1[0].copy() if (f1[0] - f0[0]).length > 1e-4 else (f0[0] + f0[1] * 0.05)
        b.parent = spine_bones[-1] if spine_bones else root
        b.use_connect = (i > 0)
        spine_bones.append(b)
        spine_u.append((u0 + u1) * 0.5)

    head_bone = eb.new("head")
    head_bone.head = head_origin.copy()
    head_bone.tail = head_origin + neck_fwd * 0.30
    head_bone.parent = spine_bones[-1]
    head_bone.use_connect = True

    for side_sign, label in [(1.0, "L"), (-1.0, "R")]:
        ew = head_world @ Vector((0.158, side_sign * 0.098, 0.022))
        lb = eb.new(f"lid_{label}")
        lb.head = ew
        lb.tail = ew + neck_fwd * 0.04
        lb.parent = head_bone

    tb = eb.new("tongue")
    tb.head = head_world @ Vector((0.10, 0.0, -0.020))
    tb.tail = head_world @ Vector((0.30, 0.0, -0.020))
    tb.parent = head_bone

    bpy.ops.object.mode_set(mode="OBJECT")

    for obj in [body_obj, *eye_objs, *lid_objs, tongue_obj]:
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    # Smooth Gaussian vertex weights along the ENTIRE seamless body+head mesh
    body_vgs = [body_obj.vertex_groups.new(name=f"spine_{i:02d}") for i in range(NUM_SPINE)]
    body_head_vg = body_obj.vertex_groups.new(name="head")
    SIGMA = 0.046
    for v in body_obj.data.vertices:
        best_i, best_d = 0, 1e9
        for fi, fr in enumerate(frames):
            d = (v.co - fr[0]).length_squared
            if d < best_d:
                best_d = d
                best_i = fi
        u = frames[best_i][4]
        if u >= 1.0:
            # Rigidly bind head region with smooth neck blend at collar
            hu = u - 1.0
            hw = smoothstep(0.0, 0.16, hu)
            body_head_vg.add([v.index], 0.45 + 0.55 * hw, "REPLACE")
            if hw < 0.99:
                body_vgs[-1].add([v.index], 0.55 * (1.0 - hw), "REPLACE")
        else:
            ws = []
            for bi in range(NUM_SPINE):
                du = u - spine_u[bi]
                w = math.exp(-(du * du) / (2.0 * SIGMA * SIGMA))
                if w > 0.01:
                    ws.append((bi, w))
            ws.sort(key=lambda x: x[1], reverse=True)
            top = ws[:3]
            sw = sum(w for _, w in top) or 1.0
            hb = smoothstep(0.92, 1.0, u) * 0.45
            if hb > 0.01:
                body_head_vg.add([v.index], hb, "REPLACE")
            for bi, w in top:
                body_vgs[bi].add([v.index], (w / sw) * (1.0 - hb), "REPLACE")

    for eye in eye_objs:
        evg = eye.vertex_groups.new(name="head")
        evg.add([v.index for v in eye.data.vertices], 1.0, "REPLACE")
    for lid, label in zip(lid_objs, ["L", "R"]):
        lvg = lid.vertex_groups.new(name=f"lid_{label}")
        lvg.add([v.index for v in lid.data.vertices], 1.0, "REPLACE")
    tvg = tongue_obj.vertex_groups.new(name="tongue")
    tvg.add([v.index for v in tongue_obj.data.vertices], 1.0, "REPLACE")

    all_meshes = [body_obj, *eye_objs, *lid_objs, tongue_obj]
    for obj in all_meshes:
        mod = obj.modifiers.new(name="Armature", type="ARMATURE")
        mod.object = arm_obj
        obj.parent = arm_obj
    return arm_obj, all_meshes


def setup_studio_lighting_and_render():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 28
    scene.cycles.use_denoising = False
    scene.render.resolution_x = 768
    scene.render.resolution_y = 768
    scene.view_settings.view_transform = "AgX" if "AgX" in [e.identifier for e in scene.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"

    world = bpy.data.worlds.new("DarkStudio")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.002, 0.002, 0.003, 1.0)
    bg.inputs["Strength"].default_value = 1.0

    bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, -0.115))
    floor = bpy.context.active_object
    fmat = bpy.data.materials.new("StudioFloor")
    fmat.use_nodes = True
    fb = fmat.node_tree.nodes.get("Principled BSDF")
    fb.inputs["Base Color"].default_value = (0.004, 0.004, 0.005, 1.0)
    fb.inputs["Roughness"].default_value = 0.85
    floor.data.materials.append(fmat)

    def add_area(name, loc, target, energy, sx, sy):
        ld = bpy.data.lights.new(name, type="AREA")
        ld.shape = "RECTANGLE"
        ld.energy = energy
        ld.size = sx
        ld.size_y = sy
        ld.color = (1.0, 1.0, 1.0)
        lo = bpy.data.objects.new(name, ld)
        lo.location = Vector(loc)
        lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(lo)

    # Wide soft gallery softboxes for sculptural monochrome silhouette (no thin laser stripes!)
    add_area("KeySoft",   (-2.0,  2.2, 2.5), (0.0, 0.0, 0.14), 220.0, 3.8, 2.2)
    add_area("RimSoft",   ( 2.8, -1.6, 1.3), (0.0, 0.0, 0.14), 175.0, 3.2, 1.8)
    add_area("HeadFill",  (-0.8, -0.7, 1.8), (-0.12, -0.02, 0.25), 48.0, 1.4, 1.4)

    cam_d = bpy.data.cameras.new("Cam")
    cam_o = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam_o)
    scene.camera = cam_o

    def render_shot(fname, loc, target, lens=56):
        cam_d.lens = lens
        cam_o.location = Vector(loc)
        cam_o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(RENDER_DIR, fname)
        bpy.ops.render.render(write_still=True)

    render_shot("viper_v3_top.png",  (0.0, -0.06, 4.9),     (0.0, -0.02, 0.08), lens=54)
    render_shot("viper_v3_head.png", (-0.65, -0.62, 0.85),  (-0.14, -0.03, 0.27), lens=72)


def main():
    clear_scene()
    frames, head_origin, neck_fwd, head_world = extract_spine_from_brandmark(num_body=136)
    skin_mat = make_viper_material()
    eye_mat = make_eye_material()
    tongue_mat = make_tongue_material()

    body_obj = build_seamless_viper_mesh(frames, skin_mat)
    eye_objs, lid_objs, tongue_obj = build_eyes_lids_tongue(head_world, skin_mat, eye_mat, tongue_mat)
    arm_obj, all_meshes = build_armature_and_weights(frames, body_obj, eye_objs, lid_objs, tongue_obj, head_origin, neck_fwd, head_world)

    bpy.ops.object.select_all(action="DESELECT")
    arm_obj.select_set(True)
    for m in all_meshes:
        m.select_set(True)
    os.makedirs(os.path.dirname(OUT_GLB), exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=OUT_GLB,
        export_format="GLB",
        use_selection=True,
        export_apply=False,
        export_skins=True,
        export_yup=True,
        export_normals=True,
        export_tangents=True,
        export_materials="EXPORT",
        export_image_format="AUTO",
    )
    print(f"Exported seamless 3D viper GLB -> {OUT_GLB} ({os.path.getsize(OUT_GLB)} bytes)")

    if "--no-render" not in sys.argv:
        setup_studio_lighting_and_render()
        print("Rendered v2 proof shots to", RENDER_DIR)


if __name__ == "__main__":
    main()
