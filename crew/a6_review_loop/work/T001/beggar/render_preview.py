#!/usr/bin/env python3
# render_preview.py: reads beggar.glb back (JSON + BIN chunks), applies the skin and the idle animation,
# and draws flat-shaded views with a z-buffer into PNG files. Standard library only.
# This is NOT the three.js viewer of agent_design/3d_viewing (that needs npm and Playwright, which this role cannot run).
# It shows silhouette, pose, colours and animation from the file itself; no texture is drawn (base colours only).
# Usage: python3 render_preview.py <beggar.glb> <outdir>
import math, os, struct, sys, zlib

GLB, OUTDIR = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.makedirs(OUTDIR, exist_ok=True)
data = open(GLB, "rb").read()
magic, ver, total = struct.unpack_from("<4sII", data, 0)
assert magic == b"glTF" and ver == 2 and total == len(data), "not a valid GLB 2.0 header"
jlen, _ = struct.unpack_from("<I4s", data, 12)
import json
G = json.loads(data[20:20 + jlen])
BIN = data[20 + jlen + 8:]
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
FM = {5126: "f", 5121: "B", 5125: "I"}


def acc(i):
    a = G["accessors"][i]; v = G["bufferViews"][a["bufferView"]]
    n = a["count"] * NC[a["type"]]
    vals = struct.unpack_from("<%d%s" % (n, FM[a["componentType"]]), BIN, v["byteOffset"] + a.get("byteOffset", 0))
    k = NC[a["type"]]
    return [tuple(vals[j:j + k]) for j in range(0, n, k)]


def matmul(A, B):
    return [[sum(A[r][k] * B[k][c] for k in range(4)) for c in range(4)] for r in range(4)]


def trs(t, q):
    x, y, z, w = q
    R = [[1 - 2*(y*y + z*z), 2*(x*y - z*w), 2*(x*z + y*w), 0],
         [2*(x*y + z*w), 1 - 2*(x*x + z*z), 2*(y*z - x*w), 0],
         [2*(x*z - y*w), 2*(y*z + x*w), 1 - 2*(x*x + y*y), 0],
         [0, 0, 0, 1]]
    R[0][3], R[1][3], R[2][3] = t
    return R


def pose(t):
    """Joint world matrices at animation time t (seconds), with the looping idle sampled linearly."""
    anim = G["animations"][0]
    local = {}
    for n, nd in enumerate(G["nodes"]):
        local[n] = [list(nd.get("translation", [0, 0, 0])), list(nd.get("rotation", [0, 0, 0, 1]))]
    for ch in anim["channels"]:
        s = anim["samplers"][ch["sampler"]]
        ts = [v[0] for v in acc(s["input"])]; outs = acc(s["output"])
        tt = t % ts[-1]
        for k in range(len(ts) - 1):
            if ts[k] <= tt <= ts[k + 1]:
                f = (tt - ts[k]) / (ts[k + 1] - ts[k])
                q = [outs[k][j] * (1 - f) + outs[k + 1][j] * f for j in range(4)]
                L = math.sqrt(sum(c * c for c in q)); local[ch["target"]["node"]][1] = [c / L for c in q]
                break
    parent = {}
    for n, nd in enumerate(G["nodes"]):
        for c in nd.get("children", []): parent[c] = n
    W = {}
    def world(n):
        if n in W: return W[n]
        m = trs(*local[n])
        if n in parent: m = matmul(world(parent[n]), m)
        W[n] = m; return m
    skin = G["skins"][0]
    ibm = acc(skin["inverseBindMatrices"])
    S = []
    for j, node in enumerate(skin["joints"]):
        c = ibm[j]  # column-major 4x4
        IB = [[c[col * 4 + row] for col in range(4)] for row in range(4)]
        S.append(matmul(world(node), IB))
    return S


def xf(M, p):
    return (M[0][0]*p[0] + M[0][1]*p[1] + M[0][2]*p[2] + M[0][3],
            M[1][0]*p[0] + M[1][1]*p[1] + M[1][2]*p[2] + M[1][3],
            M[2][0]*p[0] + M[2][1]*p[1] + M[2][2]*p[2] + M[2][3])


def xn(M, n):
    return tuple(M[r][0]*n[0] + M[r][1]*n[1] + M[r][2]*n[2] for r in range(3))


# geometry: per primitive, bind-pose positions/normals, joint index, indices, base colour
PR = []
for prim in G["meshes"][0]["primitives"]:
    a = prim["attributes"]
    pos = acc(a["POSITION"]); nrm = acc(a["NORMAL"]); jnt = acc(a["JOINTS_0"]); ind = [v[0] for v in acc(prim["indices"])]
    mat = G["materials"][prim["material"]]
    col = mat["pbrMetallicRoughness"]["baseColorFactor"][:3]
    PR.append({"pos": pos, "nrm": nrm, "jnt": [j[0] for j in jnt], "ind": ind,
               "col": col, "name": mat["name"]})


def skinned(S):
    out = []
    for p in PR:
        P = [xf(S[p["jnt"][i]], p["pos"][i]) for i in range(len(p["pos"]))]
        N = [xn(S[p["jnt"][i]], p["nrm"][i]) for i in range(len(p["pos"]))]
        out.append((P, N))
    return out


def enc(c):
    return 255 * (1.055 * c ** (1 / 2.4) - 0.055 if c > 0.0031308 else 12.92 * c)


def render(frame_t, az, el, size):
    sk = skinned(pose(frame_t))
    a, e = math.radians(az), math.radians(el)
    def view(p):
        x, y, z = p
        x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
        y, z = y * math.cos(e) + z * math.sin(e), -y * math.sin(e) + z * math.cos(e)
        return x, y, z
    tris = []
    for (P, N), p in zip(sk, PR):
        V = [view(q) for q in P]
        for k in range(0, len(p["ind"]), 3):
            i0, i1, i2 = p["ind"][k], p["ind"][k + 1], p["ind"][k + 2]
            tris.append((V[i0], V[i1], V[i2], p["col"]))
    xs = [v[0] for t in tris for v in t[:3]]; ys = [v[1] for t in tris for v in t[:3]]
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    scale = (size * 0.86) / max(max(xs) - min(xs), max(ys) - min(ys))
    W = H = size
    bg = (58, 58, 62)
    img = [bg] * (W * H); zb = [-1e9] * (W * H)
    L = (0.35, 0.55, 0.75); ln = math.sqrt(sum(c * c for c in L)); L = tuple(c / ln for c in L)
    for v0, v1, v2, col in tris:
        ux, uy, uz = v1[0]-v0[0], v1[1]-v0[1], v1[2]-v0[2]
        wx, wy, wz = v2[0]-v0[0], v2[1]-v0[1], v2[2]-v0[2]
        nx, ny, nz = uy*wz - uz*wy, uz*wx - ux*wz, ux*wy - uy*wx
        nl = math.sqrt(nx*nx + ny*ny + nz*nz) or 1.0
        dot = abs((nx*L[0] + ny*L[1] + nz*L[2]) / nl)
        shade = 0.45 + 0.55 * dot  # ambient plus lambert, double-sided
        c = tuple(max(0, min(255, enc(col[k]) * shade)) for k in range(3))
        pts = [((v[0] - cx) * scale + W / 2, H / 2 - (v[1] - cy) * scale, v[2]) for v in (v0, v1, v2)]
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = pts
        area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(area) < 1e-9: continue
        minx = max(0, int(math.floor(min(x0, x1, x2)))); maxx = min(W - 1, int(math.ceil(max(x0, x1, x2))))
        miny = max(0, int(math.floor(min(y0, y1, y2)))); maxy = min(H - 1, int(math.ceil(max(y0, y1, y2))))
        for py in range(miny, maxy + 1):
            for px in range(minx, maxx + 1):
                w0 = ((x1 - px - .5) * (y2 - py - .5) - (x2 - px - .5) * (y1 - py - .5)) / area
                w1 = ((x2 - px - .5) * (y0 - py - .5) - (x0 - px - .5) * (y2 - py - .5)) / area
                w2 = 1 - w0 - w1
                if w0 < 0 or w1 < 0 or w2 < 0: continue
                z = w0 * z0 + w1 * z1 + w2 * z2
                idx = py * W + px
                if z > zb[idx]:
                    zb[idx] = z; img[idx] = c
    return img, W, H


def png(img, W, H):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        for x in range(W):
            raw += bytes(int(v) for v in img[y * W + x])
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def strip(frames, W, H):
    out = []
    for y in range(H):
        row = []
        for img, w, h in frames:
            row += img[y * w:(y + 1) * w]
        out.append(row)
    return [px for row in out for px in row], W * len(frames), H


SIZE = 320
views = {"front": (0, 10), "side": (90, 10), "back": (180, 10), "threequarter": (35, 22)}
log = []
for name, (az, el) in views.items():
    img, W, H = render(0.0, az, el, SIZE)
    with open(os.path.join(OUTDIR, name + ".png"), "wb") as f: f.write(png(img, W, H))
    log.append("OK " + name + ".png (bind pose, t=0)")
frames = [render(t, 35, 22, 240) for t in (0.0, 0.5, 1.0, 1.5)]
img, W, H = strip(frames, 240, 240)
with open(os.path.join(OUTDIR, "idle_frames.png"), "wb") as f: f.write(png(img, W, H))
log.append("OK idle_frames.png (t = 0.0, 0.5, 1.0, 1.5 s, three-quarter)")
# animation checks on the file itself
def maxdisp(t1, t2):
    A, B_ = skinned(pose(t1)), skinned(pose(t2))
    return max(math.dist(p, q) for (P, _), (Q, _) in zip(A, B_) for p, q in zip(P, Q))
print("\n".join(log))
print("model: %d primitives, %d joints, %d skin joints" % (len(PR), len(G["skins"][0]["joints"]), len(G["skins"][0]["joints"])))
print("animation: %s, %d channels, sampler times %s" % (G["animations"][0]["name"], len(G["animations"][0]["channels"]),
      "0.0..%.1f s" % acc(G["animations"][0]["samplers"][0]["input"])[-1][0]))
print("max vertex displacement t=0 -> t=0.5: %.4f m; t=0 -> t=1.0: %.4f m; t=0 -> t=2.0 (loop): %.6f m" % (maxdisp(0.0, 0.5), maxdisp(0.0, 1.0), maxdisp(0.0, 2.0)))
