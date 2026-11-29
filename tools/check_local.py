"""Independent local verification of the melody entry (not shipped)."""
from PIL import Image
from pathlib import Path
import struct, zlib, hashlib, subprocess, time

root = Path(r"C:\makefun\bots\u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2")
p = root / "assets/entry.png"
raw = p.read_bytes()
im = Image.open(p)
im.verify()
im = Image.open(p)
print("PIL verify OK:", im.size, im.mode, im.format)
assert len(raw) <= 1048576 and im.size == (1024, 1024) and im.format == "PNG"

o = 8
seen = []
idat = 0
while o + 12 <= len(raw):
    n = struct.unpack(">I", raw[o:o+4])[0]
    t = raw[o+4:o+8].decode("ascii")
    got = struct.unpack(">I", raw[o+8+n:o+12+n])[0]
    exp = zlib.crc32(raw[o+4:o+8+n]) & 0xffffffff
    assert got == exp, (t, got, exp)
    seen.append(t)
    idat += (t == "IDAT")
    o += 12 + n
print("chunks:", seen, "end:", o, "len:", len(raw))
assert o == len(raw) and seen[-1] == "IEND" and seen[0] == "IHDR" and idat == 1

src = (root / "main.ts").read_bytes()
print("main.ts:", len(src), "bytes /", src.count(b"\n"), "lines")
assert len(src) <= 576 and src.count(b"\n") <= 20

t0 = time.time()
subprocess.run(["node", "main.ts"], check=True, cwd=root)
dt = time.time() - t0
print("runtime:", round(dt, 3), "s")
assert dt < 2
out = Path("/output/entry.png").read_bytes()
print("deterministic:", out == raw, hashlib.sha256(raw).hexdigest()[:16])
assert out == raw

banned = ["AI-powered", "quantum", "blockchain", "Uber for", "artisanal",
          "existential", "synergy", "metaverse", "game-changer", "seamless",
          "revolutionary", "Plot twist", "Finally, an app"]
# verify.py and this scanner hold the blacklist as data, not as prose.
for f in ["main.ts", "README.md", "tools/render.py"]:
    txt = (root / f).read_text().lower()
    hits = [b for b in banned if b.lower() in txt]
    print(f, "banned:", hits)
    assert not hits
for bad in ["process.env", "fetch(", "require("]:
    assert bad not in (root / "main.ts").read_text(), bad
print("no env/network reads in main.ts")
print("ALL LOCAL CHECKS PASSED")
