"""Read the JSON chunk of a .glb file and report its structure (read-only, no execution).

Run with: python3 -I inspect_glb.py <path-to-glb>
"""
import json
import struct
import sys

path = sys.argv[1]
with open(path, "rb") as f:
    magic, version, length = struct.unpack("<4sII", f.read(12))
    assert magic == b"glTF", "not a glb file"
    clen, ctype = struct.unpack("<II", f.read(8))
    assert ctype == 0x4E4F534A, "first chunk is not JSON"
    doc = json.loads(f.read(clen).decode("utf-8"))

print("glTF version:", version, "file bytes:", length)
print("asset:", doc.get("asset"))
print("extensionsUsed:", doc.get("extensionsUsed", []))
print("scenes:", len(doc.get("scenes", [])), "nodes:", len(doc.get("nodes", [])))
print("meshes:", len(doc.get("meshes", [])), "materials:", len(doc.get("materials", [])))
print("textures:", len(doc.get("textures", [])), "images:", len(doc.get("images", [])))
print("skins (rig):", len(doc.get("skins", [])), "joints:",
      sum(len(s.get("joints", [])) for s in doc.get("skins", [])))
print("animations:", [a.get("name") for a in doc.get("animations", [])])
tris = 0
for m in doc.get("meshes", []):
    for p in m.get("primitives", []):
        acc = doc["accessors"][p["indices"]] if "indices" in p else None
        if acc:
            tris += acc["count"] // 3
print("triangles (from index accessors):", tris)
