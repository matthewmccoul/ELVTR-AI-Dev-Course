# How to VIEW a 3D model without Unreal Engine

Keep this file on hand. Everything needed is in it, including both scripts (section 5).
Written and verified 2026-12-09 by following it myself (see section 7 for exactly what was and was not tested).

## 1. What this is for, and the result

Purpose: look at a 3D model (character, prop) when the model cannot be opened in Unreal Engine (it is installed on the user's PC, but the agents' wrappers only build and run committed tests; they do not open the editor window).
Result: PNG files you have actually opened and looked at: `front.png`, `side.png`, `back.png`, `threequarter.png` (one view each) and `turntable_contact_sheet.png` (8 angles, 45 degrees apart, in one image). You open them with the Read tool and describe only what you saw.

How it works: three.js (a JavaScript 3D library) is loaded by a tiny local web page; headless Chromium draws the model with software rendering (no GPU) and saves screenshots.

## 2. Tools an agent needs

| Need | Exactly what |
|---|---|
| Shell: `python3` | Only for the Python route (section 4). `python3 render3d.py <model> <outdir>` runs node itself. |
| Shell: `node` + `npm` | `node` runs the script (Node 22 here). `npm` is needed once, to install three.js, and by the Python wrapper (it calls `npm root -g`; if `npm` is not runnable the wrapper falls back to the existing NODE_PATH). |
| Chromium via Playwright | Playwright for **node**, installed globally (`npm root -g` contains `playwright`), with Chromium in `/opt/pw-browsers` (env `PLAYWRIGHT_BROWSERS_PATH`). Playwright for Python is NOT installed here (`import playwright` fails), so the Python route goes through node. |
| `curl` | Optional. Only to download a model or test file. Python (`urllib`) can do the same. |
| Read tool | To look at the PNGs. Required. |
| Write tool | To save the scripts (section 5) if they are not already on disk. |
| Network hosts | `registry.npmjs.org` (npm install of three, one time). `raw.githubusercontent.com` (to download sample models; tested reachable 2026-12-09). cdnjs / jsdelivr / unpkg are NOT needed: three.js is served from the local `lib/` folder. |
| Where files may be written | Anywhere the agent is allowed to write. In the scratchpad this was the folder `view3d/` (script, `lib/`, model, outputs). Crew agents can only work inside their project folder. |

### What the crew agents have today (re-checked from the files, read-only)

Source: `crew/a6_review_loop/orchestration/allowlists.json` (read by `invoke_agent.sh` with `a.get(KEY)`; the key is the agent name), and the `tools:` line of each role file in `agent_design/development_candidates/`.

- Asset Curator: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, `Bash(python3:*)`, `Bash(orchestration/run_check.sh:*)`. No node, no npm, no curl. (matches the earlier report)
- Critic: Read, Write, Edit, Glob, Grep, `Bash(python3:*)`, `Bash(ls:*)`, `Bash(wc:*)`, `Bash(orchestration/run_check.sh:*)`. No node, no npm. (matches)
- Style Guide Agent: Read, Write, Edit, Glob, Grep only. No Bash at all. (matches)
- CORRECTION: it is NOT true that "none has node". `development-software-engineer` has `Bash(node:*)` (plus python3, git status/diff, compilers, run_check.sh, dispatch_batch.sh). It has no npm, so it could run the script but not install three. The Curator and Critic have no node.
- Nobody in the allowlist has `npm`, `curl`, or `chromium`/`playwright` as a direct Bash grant. Only `python3` (most roles) can start them, which is why the Python wrapper matters.
- The Curator's role text says it "cannot open a 3D model file here" and may download with Python only.
- The older `definition-*` entries in the same json file are not the active `development-*` agents; ignore them.

Note: `Bash(python3:*)` allows any python3 command, and a python3 script can itself launch node (`subprocess`). Whether the crew's policy intends that is a decision for the owner; this document only describes it.

## 3. Setup, step by step (one simple command per step)

Let `V` be the folder that holds the scripts, e.g. `/tmp/.../scratchpad/view3d`. Use absolute paths so no `cd` is needed.

1. Make the folders (Write the scripts in step 3 into `V`):
   `mkdir -p V/lib`
2. Write `V/render3d.js` and `V/render3d.py` (copy from section 5).
3. Create the npm project file (skip if `V/lib/package.json` exists): `npm init -y --prefix V/lib`
4. Install three.js, exact version: `npm install --prefix V/lib three@0.160.0`
   Check: `V/lib/node_modules/three/build/three.module.js` must exist (`ls` it).
   Agents with only `python3`: this step cannot be done by them. Ask someone with npm to do it once (or copy a ready-made `lib/` folder in). See section 9.
5. Get a model file (if it is inside a zip or other pack, see section 10 first). Example (tested): `curl -L -o V/dl/Duck.glb https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Models/main/2.0/Duck/glTF-Binary/Duck.glb` (make `V/dl` first with `mkdir -p V/dl`). Python-only equivalent: `python3 -c "import urllib.request as u;u.urlretrieve('https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Models/main/2.0/Duck/glTF-Binary/Duck.glb','V/dl/Duck.glb')"` (use the full path for V). The URL for Duck was not re-fetched in this verification (the Duck.glb already on disk was used); the three.js sample URLs in section 7 were fetched and worked.
6. Run, node route: `env NODE_PATH=$(npm root -g) node V/render3d.js V/dl/Duck.glb V/out`
   (`NODE_PATH` must contain the folder with `playwright`.) Optional 3rd argument: image size in pixels (default 512).
7. Run, Python route (section 4): `python3 V/render3d.py V/dl/Duck.glb V/out`
8. Open the PNGs with Read (section 6).

## 4. Python-only route (TESTED, works)

`render3d.py` (section 5) finds `render3d.js` and `lib/` next to itself, sets NODE_PATH from `npm root -g`, runs node with `subprocess`, then lists which PNGs exist.

Tested exactly like this, from a clean (nonexistent) output folder, no cd, no chaining:

`python3 /tmp/claude-0/-home-user-elvtr-ai-dev-course/9ec83008-c730-5ae8-965b-72bf1f5016ce/scratchpad/view3d/render3d.py /tmp/claude-0/-home-user-elvtr-ai-dev-course/9ec83008-c730-5ae8-965b-72bf1f5016ce/scratchpad/view3d/dl/Duck.glb /tmp/claude-0/-home-user-elvtr-ai-dev-course/9ec83008-c730-5ae8-965b-72bf1f5016ce/scratchpad/view3d/out_py`

Result: model info line (1 mesh, 4212 triangles), five `OK <path>` lines, and `out_py/threequarter.png` showed a yellow rubber duck with orange beak and black eye, correctly lit. Takes well under a minute.

Limits of this route: the python3 needs `node` on PATH, `npm` (for `npm root -g`; if missing the wrapper still runs if NODE_PATH is already set), global playwright with Chromium, and `lib/node_modules/three` already installed. Python's own Playwright package is not installed, so a pure-Python Chromium route was not possible; it was not tried to install it (not needed).

## 5. Full script contents

Save these two files side by side in `V`. The Python file is the exact tested one; the JS file is the proven earlier script with one tested extension (loader chosen by file extension, files served from the model's own folder, so OBJ/FBX and external glTF files work).

### V/render3d.js

```js
// Usage: NODE_PATH=$(npm root -g) node render3d.js <model.glb|gltf|obj|fbx> <outdir> [size=512]
// Renders front/side/back/three-quarter + contact sheet with three.js in headless Chromium. Three.js is served from ./lib/node_modules (local, no CDN needed).
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const [model, outdir, sz] = [process.argv[2], process.argv[3], +(process.argv[4]||512)];
const root = path.resolve(__dirname); const modelAbs = path.resolve(model); const mdir = path.dirname(modelAbs); const base = encodeURIComponent(path.basename(modelAbs)); const ext = path.extname(modelAbs).slice(1).toLowerCase(); fs.mkdirSync(outdir,{recursive:true});
const html = `<!doctype html><body style="margin:0"><script type="importmap">{"imports":{"three":"/lib/node_modules/three/build/three.module.js","three/addons/":"/lib/node_modules/three/examples/jsm/"}}</script>
<canvas id=c width=${sz} height=${sz}></canvas><script type=module>
import * as THREE from 'three'; import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'; import {OBJLoader} from 'three/addons/loaders/OBJLoader.js'; import {FBXLoader} from 'three/addons/loaders/FBXLoader.js';
const r=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true}); r.setSize(${sz},${sz},false);
const s=new THREE.Scene(); s.background=new THREE.Color(0xd8dde6);
s.add(new THREE.HemisphereLight(0xffffff,0x555566,1.6)); const d=new THREE.DirectionalLight(0xffffff,2); d.position.set(3,5,4); s.add(d);
const ext='${ext}'; let obj; if(ext==='obj'){obj=await new OBJLoader().loadAsync('/m/${base}');} else if(ext==='fbx'){obj=await new FBXLoader().loadAsync('/m/${base}');} else {obj=(await new GLTFLoader().loadAsync('/m/${base}')).scene;} const g={scene:obj}; s.add(g.scene);
const box=new THREE.Box3().setFromObject(g.scene), ctr=box.getCenter(new THREE.Vector3()), size=box.getSize(new THREE.Vector3()), R=size.length();
const cam=new THREE.PerspectiveCamera(35,1,R/100,R*10);
window.shot=(az,el)=>{const a=az*Math.PI/180,e=el*Math.PI/180,D=R*1.3;cam.position.set(ctr.x+D*Math.sin(a)*Math.cos(e),ctr.y+D*Math.sin(e),ctr.z+D*Math.cos(a)*Math.cos(e));cam.lookAt(ctr);r.render(s,cam);return 1;};
window.info={size:size.toArray(),meshes:(()=>{let n=0,t=0;g.scene.traverse(o=>{if(o.isMesh){n++;t+=(o.geometry.index?o.geometry.index.count:o.geometry.attributes.position.count)/3}});return {meshes:n,tris:t}})()};
window.ready=true;</script>`;
const srv = http.createServer((q,res)=>{ let u=q.url.split('?')[0];
  if(u==='/') {res.setHeader('content-type','text/html');return res.end(html);}
  const f = u.startsWith('/m/')?path.join(mdir,decodeURIComponent(u.slice(3))):path.join(root,u); if(!f.startsWith(root)&&!f.startsWith(mdir+path.sep)){res.statusCode=403;return res.end();}
  fs.readFile(f,(e,b)=>{ if(e){res.statusCode=404;return res.end();} res.setHeader('content-type',f.endsWith('.js')?'text/javascript':'application/octet-stream'); res.end(b);});
}).listen(0, async()=>{
  const b = await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p = await b.newPage({viewport:{width:sz,height:sz},deviceScaleFactor:1});
  p.on('console',m=>console.log('[page]',m.text())); p.on('pageerror',e=>console.log('[pageerror]',e.message));
  await p.goto('http://localhost:'+srv.address().port+'/'); await p.waitForFunction('window.ready',null,{timeout:60000});
  console.log('model info', JSON.stringify(await p.evaluate('window.info')));
  const views={front:[0,10],side:[90,10],back:[180,10],threequarter:[35,22]}; const files=[];
  for (const [n,[az,el]] of Object.entries(views)) { await p.evaluate(`window.shot(${az},${el})`); const f=path.join(outdir,n+'.png'); await p.locator('#c').screenshot({path:f}); files.push(f); }
  // turntable contact sheet: 8 azimuths
  const N=8, t=Math.floor(sz/2); const imgs=[]; for(let i=0;i<N;i++){await p.evaluate(`window.shot(${i*45},15)`); imgs.push((await p.locator('#c').screenshot()).toString('base64'));}
  await p.setViewportSize({width:t*4,height:t*2});
  await p.setContent(`<body style="margin:0;background:#222">${imgs.map((x,i)=>`<img src="data:image/png;base64,${x}" width=${t} height=${t} style="display:block;position:absolute;left:${(i%4)*t}px;top:${Math.floor(i/4)*t}px">`).join('')}`);
  await p.screenshot({path:path.join(outdir,'turntable_contact_sheet.png')}); console.log('wrote', files.concat('turntable_contact_sheet.png'));
  await b.close(); srv.close();
});

```

### V/render3d.py

```python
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
```

## 6. How to look at the result

Open with Read, in this order (all are small, 512 px):
1. `turntable_contact_sheet.png` (8 angles, left to right then second row: 0, 45, 90 ... 315 degrees) for a whole-model overview.
2. `front.png`, `side.png`, `back.png`, `threequarter.png` for detail.

On a character model check and write down:
- Silhouette: head, torso, arms, legs, feet all present and connected; no spikes, holes, stretched or collapsed parts; left/right look symmetric if they should.
- Proportions: head-to-body ratio, limb lengths, hands/feet size against the brief; compare front and side (depth is invisible from the front).
- Colours and materials: colours match the brief or style guide; flat white or grey where colour is expected, or a pink/black checker, means a missing texture or material.
- Missing textures: everything one flat colour; faces that look inside-out or see-through (flipped normals).
- Scale and pose: `model info` prints the bounding-box size in model units (Duck 1.65 x 1.54 x 1.15; the FBX sample 195 x 180 x 36, i.e. centimetre units). Units differ per file; a human-sized character should be roughly 1.7 (metres) or 170 (cm). Note the pose (T-pose, idle). Only a still pose is shown.

RULE: never describe an image you have not opened with Read in this task. If a PNG did not render or you did not view it, say "not viewed". Label what you say as "seen in <filename>". Do not infer detail you cannot see (back of the head in a front view, textures at 512 px).

## 7. Other formats

| Format | Status |
|---|---|
| `.glb` | TESTED (Duck.glb, via Python route and earlier via node). |
| `.obj` | TESTED. A hand-written 12-triangle cube (`testfiles/cube.obj`) rendered with OBJLoader. Plain white default material: OBJ colours come from a separate `.mtl` file, which this script does NOT load. |
| `.fbx` | TESTED. three.js sample `Samba Dancing.fbx` (3.7 MB, 2 meshes, 55k triangles, downloaded from `https://raw.githubusercontent.com/mrdoob/three.js/r160/examples/models/fbx/Samba%20Dancing.fbx`) rendered with FBXLoader: a dark blue-grey humanoid in T-pose, viewed in the contact sheet. Its embedded textures were not checked. Binary FBX only is likely safe; ASCII FBX old versions may fail. |
| `.gltf` + external `.bin`/textures | NOT tested separately. The script serves every file in the model's folder, so relative references should load; keep the folder together. |
| `.usd` / `.usdz` | NOT supported (three.js has USDZLoader only for a limited subset; not wired in, not tested). Convert to glb first. |
| `.blend`, `.max`, `.ma` | Not supported; export to glb. |

## 8. Known limits and pitfalls

- Console lines "GPU stall due to ReadPixels" are harmless: software rendering (SwiftShader), not a failure.
- Chromium must be launched with `--use-gl=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist` (already in the script) or WebGL may be unavailable.
- Textures: embedded in a `.glb` they just work. External files (gltf/obj+mtl/fbx) must sit next to the model with the paths the file expects. Missing ones give flat colour and a 404 may be logged as `[page]` text.
- Large files: the sample 8 MB FBX downloads fine; very big models (hundreds of MB) may time out (the script waits 60 s to load; the Python wrapper kills at 300 s).
- Camera framing is automatic: it centres on the bounding box and sets the distance to 1.3 times the box diagonal. Tall thin characters leave space on the sides; a cube-like object (the test cube) comes out cropped at the corners, widen it by raising `D=R*1.3` in the script. A model far from the origin is still centred; one with a stray distant object shrinks everything.
- No animation is played, only the default/bind pose. Skinned models may show T-pose, not the idle.
- Viewing does NOT produce licence or attribution records. Licence wording, source URL and SHA-256 must still be recorded separately.
- Chromium missing: check `ls /opt/pw-browsers`; with network access run `npx playwright install chromium` (needs npm and Playwright download hosts; here downloads are disabled by `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`). If impossible, report "cannot render; not viewed" and fall back to preview images, labelled as such.
- npm blocked: try the other hosts (cdnjs / jsdelivr / unpkg) to download `three.module.js` plus the loader files into `lib/node_modules/three/build` and `.../examples/jsm/...` (the importmap in the script expects that folder layout); or have someone copy a finished `lib/` folder. If nothing works, say so; do not guess what the model looks like.
- The script only opens a local server on a random port; nothing leaves the machine except the npm and download steps.

## 9. What would have to change in the crew (description only, nothing was changed)

1. Allow the way to run it: either let the roles that need to look (Asset Curator, Critic) keep using `Bash(python3:*)` and explicitly accept that `render3d.py` launches node, or add `Bash(node:*)` for them. Someone must also allow `npm install` once (or supply `lib/` ready-made).
2. Copy `render3d.js`, `render3d.py` and the finished `lib/node_modules/three` folder inside the project folder (agents can only work inside it), plus note that Playwright-for-node and Chromium must exist on the machine that runs the agents.
3. Reword the role-file lines that say "You cannot open a 3D model file here" (Asset Curator in `development_candidates/development-asset-curator.md` and `agents_ten_development_roles_bundle.md`, and the matching README sentence) so they say it can render a model to PNG with the script and then must Read the PNGs.
4. Have the Style Guide Agent (Read/Write/Edit/Glob/Grep only, no Bash) read the PNGs that the Curator or Critic rendered, using Read, and judge only those; it does not need Bash.
(Per the repo rule, only the current crew folder `a6_review_loop` may be edited, never `[old]` folders.)

## 10. The model is inside a pack (.zip, .tar.gz, .unitypackage, .7z, .rar)

Helper script `V/unpack_pack.py` (full text below). Let `P` be the pack, `W` a NEW EMPTY folder inside the project work area (never next to the scripts, never an existing folder; the helper refuses a non-empty folder). Python's own `zipfile` / `tarfile` do the work; no shell tools needed. TESTED on 2026-12-09 with a zip made from Duck.glb plus a fake LICENSE.txt.

1. List without extracting (one command): `python3 V/unpack_pack.py list P`
   Alternatives: `python3 -c "import zipfile;print(*zipfile.ZipFile('P').namelist(),sep='\n')"` ; `unzip -l P` (exists here; `7z l P` also exists here but is not in the crew allowlist).
   Tested output: three lines (`TestPack/models/Duck.glb`, `TestPack/LICENSE.txt`, `TestPack/README.txt`) and a total size. An `ENCRYPTED` prefix marks password-protected entries.
2. Find candidates in the listing by name: models `*.glb *.gltf *.obj *.fbx` (also `*.blend`, `*.dae`, `*.usd*`, see 8); textures `*.png *.jpg *.tga *.bmp` in the same or a `textures/` folder; `*.bin` next to a `.gltf`; `*.mtl` next to an `.obj`; licence/readme: `LICENSE*`, `LICENCE*`, `COPYING*`, `README*`, `credits*`, `*terms*`. Write down the exact in-archive path of each.
3. Extract only what is needed (one command; members are named exactly as listed, after the pack and the NEW outdir):
   `python3 V/unpack_pack.py extract P W TestPack/models/Duck.glb TestPack/LICENSE.txt`
   Whole pack into its own new empty folder: `python3 V/unpack_pack.py extract P W`
   Guards (tested): a second extract into the same non-empty folder was refused; a zip containing `../evil.txt` was refused ("unsafe path"; the empty folder it had just created stays, harmless). Also refuses absolute paths, more than 5000 files, more than 1 GB uncompressed (zip bomb), password-protected entries, and entries that grow past their declared size. Size of every entry is printed by `list`; read it before extracting.
4. External files: a `.gltf` needs its `.bin` and texture files; an `.obj` its `.mtl` (colours are NOT loaded by this script, see section 7) and textures; an `.fbx` often its textures. Extract them in the same extract command, so the helper keeps the folder structure (it recreates the in-archive paths under `W`). When unsure, extract the whole pack (step 3, second form).
5. Render the extracted model with the same script: `python3 V/render3d.py W/TestPack/models/Duck.glb OUT` (tested; the front view showed the yellow duck with orange beak, as before).
6. Source record: write down the pack path (`P`, its SHA-256 if you have a way to compute it, its download URL) AND the path inside the pack (`TestPack/models/Duck.glb`). Keep the pack's own `LICENSE`/`README` text: copy the extracted file (or its text, verbatim) into the record. Viewing does not create the licence record; the wording, URL and file hashes are still your job. If the pack has no licence file, record "no licence file in pack" and look for the licence on the download page.
7. Stop and report (do not guess, do not try passwords or tools you do not have) when: the pack is password-protected; it contains another archive (nested zip; unpack that one only if the user/brief says so, again into a new empty folder); the listing or the size is very large (over 1 GB uncompressed or thousands of files; extract only the named members, or ask); `.7z` / `.rar` (python3 cannot open them: the helper says so; `7z x` exists on this machine but is not allowed to crew agents, so ask for the pack to be re-zipped); extraction was refused by the guards.
8. Pitfalls and formats inside packs:
   - Several models in one pack: extract all of them and run `render3d.py` once per model into separate output folders (e.g. `OUT/<modelname>`), then Read each `turntable_contact_sheet.png`. Do not pick a model by name alone.
   - `.glb`, `.gltf`+`.bin`, `.obj`, `.fbx`: viewable (glb, obj, fbx tested; gltf+bin not tested).
   - `.unitypackage`: a gzip tar. `python3 V/unpack_pack.py list X.unitypackage` works with Python `tarfile` (NOT tested here: no sample was available). Inside, each asset is a folder named by a GUID holding `asset` (the file itself), `pathname` (its original name, text) and `asset.meta`. Extract all into a new empty folder, read each `pathname`, and copy the `asset` file to a name with the right extension before rendering. Unity prefabs/materials (`.prefab`, `.mat`) cannot be rendered.
   - `.blend`: needs Blender; not available and not tested. Ask for a glb/fbx export.
   - `.dae`, `.3ds`, `.stl`, `.ply`: three.js has loaders, but this script does not wire them; not tested.
   - `.max`, `.ma`/`.mb`, `.usd*`: not viewable here.

### V/unpack_pack.py

```python
#!/usr/bin/env python3
"""Usage:
  python3 unpack_pack.py list <pack.zip|.tar.gz|.tgz|.unitypackage>
  python3 unpack_pack.py extract <pack> <NEW_EMPTY_outdir> [member1 member2 ...]   (no members = whole pack)
Lists/extracts without shell tools. Refuses: path traversal (zip-slip), absolute paths, links, non-empty outdir,
more than 5000 files, more than 1 GB total, password-protected or unreadable archives. Nothing is guessed: on refusal it exits non-zero."""
import os, sys, zipfile, tarfile
MAXN, MAXB = 5000, 1 << 30
def entries(p):
    if zipfile.is_zipfile(p):
        z = zipfile.ZipFile(p); return z, [(i.filename, i.file_size, bool(i.flag_bits & 1), i.is_dir()) for i in z.infolist()]
    if tarfile.is_tarfile(p):
        t = tarfile.open(p); return t, [(m.name, m.size, False, m.isdir()) for m in t.getmembers() if m.isfile() or m.isdir()]
    sys.exit("not a zip or tar archive (.7z/.rar are not supported by python3 alone; stop and report): " + p)
def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd, pack = sys.argv[1], os.path.abspath(sys.argv[2]); a, es = entries(pack)
    if cmd == "list":
        for n, s, enc, d in es: print(("ENCRYPTED " if enc else "") + str(s).rjust(10) + "  " + n)
        print(len(es), "entries,", sum(e[1] for e in es), "bytes uncompressed"); return
    if cmd != "extract" or len(sys.argv) < 4: sys.exit(__doc__)
    out = os.path.abspath(sys.argv[3]); want = sys.argv[4:]
    if os.path.exists(out) and os.listdir(out): sys.exit("refusing: outdir exists and is not empty: " + out)
    os.makedirs(out, exist_ok=True)
    pick = [e for e in es if not e[3] and (not want or e[0] in want)]
    miss = [w for w in want if w not in [e[0] for e in es]]
    if miss: sys.exit("member not in archive: " + repr(miss))
    if len(pick) > MAXN or sum(e[1] for e in pick) > MAXB: sys.exit("refusing: too many files or over 1 GB uncompressed (possible zip bomb)")
    if any(e[2] for e in pick): sys.exit("refusing: password-protected entries; stop and report")
    for n, s, enc, d in pick:
        dest = os.path.abspath(os.path.join(out, n))
        if os.path.isabs(n) or not dest.startswith(out + os.sep): sys.exit("refusing: unsafe path in archive: " + n)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        src = a.open(n) if isinstance(a, zipfile.ZipFile) else a.extractfile(n)
        with src, open(dest, "wb") as f:
            got = 0
            while True:
                b = src.read(1 << 20)
                if not b: break
                got += len(b)
                if got > s + 1024: sys.exit("refusing: entry larger than declared: " + n)
                f.write(b)
        print("extracted", dest)
main()
```
