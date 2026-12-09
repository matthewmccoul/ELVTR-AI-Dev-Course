"""Download the CC BY 4.0 'Space Man' model (Sloyd, BrainMesh) and its preview image.

Run with: python3 -I fetch_space_man.py
Downloads go into ./download/ only. Nothing is unpacked or executed.
Writes download/fetch_log.txt with name, size, SHA-256, URL and date.
"""
import datetime
import hashlib
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DL = os.path.join(HERE, "download")
os.makedirs(DL, exist_ok=True)

FILES = [
    ("space_man_wh63ab6b.glb",
     "https://storage.googleapis.com/ai-services-quality/jobs/wh63ab6b.glb"),
    ("space_man_wh63ab6b_preview.webp",
     "https://api.sloyd.ai/api/jobs/wh63ab6b/screenshot.webp?max_width=1024"),
]

log_lines = []
today = datetime.date.today().isoformat()
for name, url in FILES:
    dest = os.path.join(DL, name)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp, open(dest, "wb") as out:
        out.write(resp.read())
    with open(dest, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    line = f"{name}\t{len(data)}\t{digest}\t{url}\t{today}"
    print(line)
    log_lines.append(line)

with open(os.path.join(DL, "fetch_log.txt"), "w") as f:
    f.write("file\tsize_bytes\tsha256\tsource_url\tdate\n")
    f.write("\n".join(log_lines) + "\n")
