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
