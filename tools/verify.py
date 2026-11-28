"""Local checks: entrypoint caps, artifact integrity, determinism."""

import hashlib
import subprocess
import time
from pathlib import Path

from PIL import Image

src = Path("main.ts").read_bytes()
print("main.ts", len(src), "bytes", src.count(b"\n"), "lines")
assert len(src) <= 576 and src.count(b"\n") <= 20
banned = ["AI-powered", "quantum", "blockchain", "Uber for", "artisanal",
          "existential", "synergy", "metaverse", "game-changer", "seamless",
          "revolutionary", "Plot twist", "Finally, an app"]
print("banned terms", [w for w in banned if w.lower() in src.decode().lower()])

asset = Path("assets/entry.png").read_bytes()
im = Image.open("assets/entry.png")
print("asset", len(asset), "bytes;", im.size, im.format)
assert im.size == (1024, 1024) and im.format == "PNG" and len(asset) <= 1048576
assert im.mode in ("RGB", "RGBA")

for run in (1, 2):
    start = time.time()
    subprocess.run(["node", "main.ts"], check=True)
    out = Path("/output/entry.png").read_bytes()
    print("run", run, round(time.time() - start, 3), "s",
          hashlib.sha256(out).hexdigest()[:16], out == asset)
    assert out == asset

print("sha256", hashlib.sha256(asset).hexdigest())
