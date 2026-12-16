import csv, json, struct, re, os, sys
B = "work/T001/beggar/"
print("== CHECK1 lines.csv")
rows = list(csv.DictReader(open(B + "lines.csv", newline="", encoding="utf-8")))
print("rows", len(rows), "header", list(rows[0].keys()))
empty = [(r["string_id"], k) for r in rows for k, v in r.items() if v is None or not v.strip()]
print("empty cells", empty)
stages = {}
for r in rows:
    m = re.match(r"beggar_(\w+?)_(greeting|ask_for_coin|rumor|farewell)$", r["string_id"])
    stages.setdefault(m.group(1), []).append(m.group(2))
print("stages", {k: len(v) for k, v in stages.items()})
print("dup ids", len(rows) - len({r["string_id"] for r in rows}))
fields = set()
for r in rows:
    fields |= set(re.findall(r"\{[^}]*\}", r["text"]))
print("fields in text", sorted(fields))
cf = set()
for r in rows:
    cf |= set(re.findall(r"\{[^}]*\}", r["context"]))
print("fields declared in context", sorted(cf))
for r in rows:
    d = set(re.findall(r"\{[^}]*\}", r["text"])) - set(re.findall(r"\{[^}]*\}", r["context"]))
    if d: print("undeclared", r["string_id"], d)
    if re.search(r"\b(TODO|TBD|XXX|lorem)\b|\[|\]|<|>", r["text"], re.I): print("placeholder-like", r["string_id"])
print("statuses", {r["status"] for r in rows})
print("== CHECK2 glb")
d = open(B + "beggar.glb", "rb").read()
magic, ver, ln = struct.unpack("<4sII", d[:12])
print("magic", magic, "ver", ver, "len", ln, "filesize", len(d), "match", ln == len(d))
cl, ct = struct.unpack("<II", d[12:20])
print("chunk0", ct == 0x4E4F534A, cl)
j = json.loads(d[20:20 + cl])
print("asset", j["asset"])
print("skins", len(j.get("skins", [])), "joints", [len(s["joints"]) for s in j.get("skins", [])])
for a in j.get("animations", []):
    mx = 0
    for s in a["samplers"]:
        acc = j["accessors"][s["input"]]
        mx = max(mx, acc["max"][0])
    print("anim", a.get("name"), "channels", len(a["channels"]), "duration", mx)
print("images", [{k: (v if k != 'uri' else 'uri..') for k, v in i.items()} for i in j.get("images", [])])
print("textures", len(j.get("textures", [])), "materials", len(j.get("materials", [])), "meshes", len(j.get("meshes", [])))
off = 20 + cl
if off < len(d):
    bl, bt = struct.unpack("<II", d[off:off + 8]); print("chunk1 BIN", bt == 0x004E4942, bl)
    bv = j["bufferViews"][j["images"][0]["bufferView"]] if j.get("images") and "bufferView" in j["images"][0] else None
    if bv:
        s = 28 + cl + bv["byteOffset"]; print("embedded image PNG sig", d[s:s+8] == b"\x89PNG\r\n\x1a\n", bv["byteLength"])
print("== CHECK3 manifest/licence")
for f in ["manifest.csv", "licence.csv"]:
    rs = list(csv.DictReader(open(B + f, newline="", encoding="utf-8")))
    print(f, len(rs), [(k) for r in rs for k, v in r.items() if not v.strip()])
for f in ["beggar.glb", "beggar_texture.png", "make_beggar.py", "asset_notes.md"]:
    print(f, os.path.exists(B + f))
print("== CHECK4 grep placeholder")
for f in os.listdir(B):
    p = B + f
    if f.endswith((".md", ".csv", ".py", ".log")):
        for i, l in enumerate(open(p, encoding="utf-8", errors="replace"), 1):
            if re.search("placeholder", l, re.I): print(f, i, l.strip()[:160])
