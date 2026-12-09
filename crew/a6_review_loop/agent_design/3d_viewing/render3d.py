#!/usr/bin/env python3
"""Usage: python3 render3d.py <model.glb|gltf|obj|fbx> <outdir> [size=512]
Renders front/side/back/threequarter PNGs + turntable_contact_sheet.png using only python3 to launch node.
Needs: node, global playwright (npm) with Chromium, and three@0.160.0 in lib/node_modules next to this file."""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 3:
    sys.exit(__doc__)
model, outdir = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
size = sys.argv[3] if len(sys.argv) > 3 else "512"
if not os.path.isfile(model): sys.exit("model not found: " + model)
if not os.path.isfile(os.path.join(here, "lib/node_modules/three/build/three.module.js")):
    sys.exit("three not installed: run npm install three@0.160.0 inside " + os.path.join(here, "lib"))
env = dict(os.environ)
try:
    root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True, timeout=60).stdout.strip()
except Exception:
    root = ""
env["NODE_PATH"] = os.pathsep.join(x for x in [root, env.get("NODE_PATH", "")] if x)
r = subprocess.run(["node", os.path.join(here, "render3d.js"), model, outdir, size], env=env, text=True, capture_output=True, timeout=300)
print(r.stdout); print(r.stderr[-2000:], file=sys.stderr)
if r.returncode: sys.exit("render failed, exit " + str(r.returncode))
for n in ["front", "side", "back", "threequarter", "turntable_contact_sheet"]:
    p = os.path.join(outdir, n + ".png")
    print(("OK   " if os.path.isfile(p) else "MISSING ") + p)
