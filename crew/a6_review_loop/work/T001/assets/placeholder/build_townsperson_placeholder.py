#!/usr/bin/env python3
"""PLACEHOLDER townsperson model generator (Asset Curator, task T001).

Writes a glTF 2.0 binary (.glb) with: box primitives, a 7-joint skeleton (glTF skin,
rigid one-joint skinning), a small neon texture PNG generated here, and a 2-second
looping idle animation (slight chest and head sway). Standard library only.

Output is a PLACEHOLDER. Not tested in Unreal. Not reviewed for look.
Run:  python3 build_townsperson_placeholder.py
Log:  build_log.txt in this folder.
"""
import hashlib
import json
import math
import os
import shutil
import struct
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
GLB_PATH = os.path.join(HERE, "townsperson_placeholder_neon_spaceman.glb")
PNG_PATH = os.path.join(HERE, "townsperson_placeholder_neon_texture.png")
LOG_PATH = os.path.join(HERE, "build_log.txt")

ARRAY_BUFFER = 34962
ELEMENT_ARRAY_BUFFER = 34963
FLOAT = 5126
UBYTE = 5121
USHORT = 5123


def log(msg):
    print(msg)
    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write(msg + "\n")


# ---------- texture (PNG, stdlib only) ----------
def pixel(x, y):
    if x % 8 == 0 or y % 8 == 0:
        return bytes((26, 16, 48))          # dark seam
    if ((x // 8) + (y // 8)) % 2 == 0:
        return bytes((255, 43, 214))        # magenta
    return bytes((0, 229, 255))             # cyan


def make_png(w, h):
    raw = bytearray()
    for y in range(h):
        raw.append(0)                       # filter type: none
        for x in range(w):
            raw.extend(pixel(x, y))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)  # 8-bit RGB
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


# ---------- geometry ----------
def box_parts(cx, cy, cz, sx, sy, sz):
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    faces = [
        ((1, 0, 0), [(hx, -hy, hz), (hx, -hy, -hz), (hx, hy, -hz), (hx, hy, hz)]),
        ((-1, 0, 0), [(-hx, -hy, -hz), (-hx, -hy, hz), (-hx, hy, hz), (-hx, hy, -hz)]),
        ((0, 1, 0), [(-hx, hy, hz), (hx, hy, hz), (hx, hy, -hz), (-hx, hy, -hz)]),
        ((0, -1, 0), [(-hx, -hy, -hz), (hx, -hy, -hz), (hx, -hy, hz), (-hx, -hy, hz)]),
        ((0, 0, 1), [(-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)]),
        ((0, 0, -1), [(hx, -hy, -hz), (-hx, -hy, -hz), (-hx, hy, -hz), (hx, hy, -hz)]),
    ]
    pos, nrm, uv, idx = [], [], [], []
    uvs = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for n, corners in faces:
        base = len(pos)
        for (px, py, pz), t in zip(corners, uvs):
            pos.append((cx + px, cy + py, cz + pz))
            nrm.append(n)
            uv.append(t)
        idx += [base, base + 1, base + 2, base, base + 2, base + 3]
    return pos, nrm, uv, idx


def quat_axis(axis, angle):
    s = math.sin(angle / 2)
    return (axis[0] * s, axis[1] * s, axis[2] * s, math.cos(angle / 2))


def main():
    open(LOG_PATH, "w").close()
    log("PLACEHOLDER build: townsperson_placeholder_neon_spaceman.glb (glTF 2.0 binary, metres)")

    # ----- skeleton: node index, name, parent, local translation, world bind position
    joints = [
        # idx name     parent local-translation   world-bind
        (0, "Hips",  None, (0.0, 0.95, 0.0), (0.0, 0.95, 0.0)),
        (1, "Spine", 0,    (0.0, 0.20, 0.0), (0.0, 1.15, 0.0)),
        (2, "Head",  1,    (0.0, 0.45, 0.0), (0.0, 1.60, 0.0)),
        (3, "ArmL",  1,    (0.32, 0.30, 0.0), (0.32, 1.45, 0.0)),
        (4, "ArmR",  1,    (-0.32, 0.30, 0.0), (-0.32, 1.45, 0.0)),
        (5, "LegL",  0,    (0.12, 0.0, 0.0), (0.12, 0.95, 0.0)),
        (6, "LegR",  0,    (-0.12, 0.0, 0.0), (-0.12, 0.95, 0.0)),
    ]

    # ----- parts: (name, joint, centre, size, material)
    parts = [
        ("leg_L", 5, (0.12, 0.47, 0.0), (0.16, 0.90, 0.16), 0),
        ("leg_R", 6, (-0.12, 0.47, 0.0), (0.16, 0.90, 0.16), 0),
        ("torso", 1, (0.0, 1.20, 0.0), (0.46, 0.50, 0.26), 0),
        ("pack", 1, (0.0, 1.20, -0.20), (0.30, 0.45, 0.12), 0),
        ("arm_L", 3, (0.36, 1.25, 0.0), (0.14, 0.55, 0.14), 0),
        ("arm_R", 4, (-0.36, 1.25, 0.0), (0.14, 0.55, 0.14), 0),
        ("head", 2, (0.0, 1.70, 0.0), (0.24, 0.26, 0.24), 0),
        ("visor", 2, (0.0, 1.72, 0.125), (0.22, 0.12, 0.03), 1),
    ]

    buf = bytearray()
    views, accs = [], []

    def add_view(data, target=None):
        pad = (-len(buf)) % 4
        buf.extend(b"\0" * pad)
        off = len(buf)
        buf.extend(data)
        v = {"buffer": 0, "byteOffset": off, "byteLength": len(data)}
        if target is not None:
            v["target"] = target
        views.append(v)
        return len(views) - 1

    def add_acc(view, comp, count, typ, mn=None, mx=None):
        a = {"bufferView": view, "componentType": comp, "count": count, "type": typ}
        if mn is not None:
            a["min"], a["max"] = mn, mx
        accs.append(a)
        return len(accs) - 1

    primitives = []
    for name, joint, c, s, mat in parts:
        pos, nrm, uv, idx = box_parts(c[0], c[1], c[2], s[0], s[1], s[2])
        n = len(pos)
        flat_p = [v for p in pos for v in p]
        xs, ys, zs = [p[0] for p in pos], [p[1] for p in pos], [p[2] for p in pos]
        pv = add_view(struct.pack("<%df" % len(flat_p), *flat_p), ARRAY_BUFFER)
        pa = add_acc(pv, FLOAT, n, "VEC3", [min(xs), min(ys), min(zs)], [max(xs), max(ys), max(zs)])
        nv = add_view(struct.pack("<%df" % (3 * n), *[v for q in nrm for v in q]), ARRAY_BUFFER)
        na = add_acc(nv, FLOAT, n, "VEC3")
        tv = add_view(struct.pack("<%df" % (2 * n), *[v for t in uv for v in t]), ARRAY_BUFFER)
        ta = add_acc(tv, FLOAT, n, "VEC2")
        jv = add_view(bytes([joint, 0, 0, 0] * n), ARRAY_BUFFER)
        ja = add_acc(jv, UBYTE, n, "VEC4")
        wv = add_view(struct.pack("<%df" % (4 * n), *([1.0, 0.0, 0.0, 0.0] * n)), ARRAY_BUFFER)
        wa = add_acc(wv, FLOAT, n, "VEC4")
        iv = add_view(struct.pack("<%dH" % len(idx), *idx), ELEMENT_ARRAY_BUFFER)
        ia = add_acc(iv, USHORT, len(idx), "SCALAR")
        primitives.append({
            "attributes": {"POSITION": pa, "NORMAL": na, "TEXCOORD_0": ta,
                           "JOINTS_0": ja, "WEIGHTS_0": wa},
            "indices": ia, "material": mat, "mode": 4,
        })
        log("part %-6s joint=%d verts=%d tris=%d material=%d" % (name, joint, n, len(idx) // 3, mat))

    # ----- inverse bind matrices (column-major, translation by -world bind position)
    ibm = []
    for _, _, _, world in [(j[0], j[1], j[2], j[4]) for j in joints]:
        x, y, z = world
        ibm += [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -x, -y, -z, 1]
    ibm_view = add_view(struct.pack("<%df" % len(ibm), *ibm))
    ibm_acc = add_acc(ibm_view, FLOAT, len(joints), "MAT4")

    # ----- idle animation: chest sway about X and head turn about Y, loops at 2.0 s
    times = [0.0, 0.5, 1.0, 1.5, 2.0]
    spine_out, head_out = [], []
    for t in times:
        spine_out += quat_axis((1, 0, 0), 0.03 * math.sin(math.pi * t))
        head_out += quat_axis((0, 1, 0), 0.04 * math.sin(math.pi * t))
    t_view = add_view(struct.pack("<5f", *times))
    t_acc = add_acc(t_view, FLOAT, 5, "SCALAR", [min(times)], [max(times)])
    s_view = add_view(struct.pack("<20f", *spine_out))
    s_acc = add_acc(s_view, FLOAT, 5, "VEC4")
    h_view = add_view(struct.pack("<20f", *head_out))
    h_acc = add_acc(h_view, FLOAT, 5, "VEC4")

    # ----- texture image stored in the BIN chunk
    png = make_png(64, 64)
    with open(PNG_PATH, "wb") as fh:
        fh.write(png)
    img_view = add_view(png)

    gltf = {
        "asset": {"version": "2.0",
                  "generator": "build_townsperson_placeholder.py (project PLACEHOLDER, no third-party source)"},
        "scene": 0,
        "scenes": [{"nodes": [0, 7]}],
        "nodes": [
            {"name": "PLACEHOLDER_Hips", "translation": list(joints[0][3]), "children": [1, 5, 6]},
            {"name": "PLACEHOLDER_Spine", "translation": list(joints[1][3]), "children": [2, 3, 4]},
            {"name": "PLACEHOLDER_Head", "translation": list(joints[2][3])},
            {"name": "PLACEHOLDER_ArmL", "translation": list(joints[3][3])},
            {"name": "PLACEHOLDER_ArmR", "translation": list(joints[4][3])},
            {"name": "PLACEHOLDER_LegL", "translation": list(joints[5][3])},
            {"name": "PLACEHOLDER_LegR", "translation": list(joints[6][3])},
            {"name": "PLACEHOLDER_townsperson_mesh", "mesh": 0, "skin": 0},
        ],
        "meshes": [{"name": "PLACEHOLDER_townsperson_neon", "primitives": primitives}],
        "skins": [{"name": "PLACEHOLDER_skeleton", "joints": [0, 1, 2, 3, 4, 5, 6],
                   "inverseBindMatrices": ibm_acc, "skeleton": 0}],
        "materials": [
            {"name": "neon_suit_placeholder", "doubleSided": True,
             "pbrMetallicRoughness": {"baseColorTexture": {"index": 0},
                                      "metallicFactor": 0.0, "roughnessFactor": 0.8}},
            {"name": "visor_cyan_placeholder", "doubleSided": True,
             "pbrMetallicRoughness": {"baseColorFactor": [0.0, 0.9, 1.0, 1.0],
                                      "metallicFactor": 0.0, "roughnessFactor": 0.3}},
        ],
        "textures": [{"source": 0}],
        "images": [{"bufferView": img_view, "mimeType": "image/png"}],
        "animations": [{
            "name": "idle_PLACEHOLDER",
            "samplers": [
                {"input": t_acc, "output": s_acc, "interpolation": "LINEAR"},
                {"input": t_acc, "output": h_acc, "interpolation": "LINEAR"},
            ],
            "channels": [
                {"sampler": 0, "target": {"node": 1, "path": "rotation"}},
                {"sampler": 1, "target": {"node": 2, "path": "rotation"}},
            ],
        }],
        "bufferViews": views,
        "accessors": accs,
        "buffers": [{"byteLength": len(buf)}],
    }

    js = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    js += b" " * ((-len(js)) % 4)
    bin_data = bytes(buf) + b"\0" * ((-len(buf)) % 4)
    total = 12 + 8 + len(js) + 8 + len(bin_data)
    with open(GLB_PATH, "wb") as fh:
        fh.write(struct.pack("<4sII", b"glTF", 2, total))
        fh.write(struct.pack("<I4s", len(js), b"JSON") + js)
        fh.write(struct.pack("<I4s", len(bin_data), b"BIN\0") + bin_data)

    # ----- self-check: re-read the file and validate structure
    with open(GLB_PATH, "rb") as fh:
        data = fh.read()
    magic, ver, length = struct.unpack("<4sII", data[:12])
    assert magic == b"glTF" and ver == 2 and length == len(data), "bad GLB header"
    jlen, jtype = struct.unpack("<I4s", data[12:20])
    doc = json.loads(data[20:20 + jlen].decode("utf-8"))
    blen, btype = struct.unpack("<I4s", data[20 + jlen:28 + jlen])
    assert btype == b"BIN\0" and blen == len(bin_data)
    for a in doc["accessors"]:
        v = doc["bufferViews"][a["bufferView"]]
        assert v["byteOffset"] + v["byteLength"] <= blen, "accessor outside buffer"
    tri_count = sum(accs[p["indices"]]["count"] for p in primitives) // 3
    sha = hashlib.sha256(data).hexdigest()
    log("nodes=%d meshes=%d primitives=%d joints=%d animations=%d duration_s=2.0"
        % (len(doc["nodes"]), len(doc["meshes"]), len(primitives), len(doc["skins"][0]["joints"]),
           len(doc["animations"])))
    log("triangles=%d height_m=1.84 (approx, from box extents) units=metres" % tri_count)
    log("self-check OK: header, JSON, BIN chunk, accessor bounds")
    log("glb bytes=%d sha256=%s" % (len(data), sha))
    log("png bytes=%d sha256=%s" % (len(png), hashlib.sha256(png).hexdigest()))
    viewer = [t for t in ("blender", "gltf-viewer", "f3d") if shutil.which(t)]
    log("render preview: %s" % ("viewer on PATH: " + ", ".join(viewer) if viewer
                               else "NOT RUN - no viewer (none of blender, gltf-viewer, f3d on PATH)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
