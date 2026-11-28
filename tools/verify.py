"""Local checks for the artifact and its entrypoint."""

import hashlib
import subprocess
import time
from pathlib import Path

from PIL import Image

src = Path("main.ts").read_bytes().decode()
print("main.ts bytes", len(src.encode()), "lines", src.count("\n"))
banned = ["AI-powered", "quantum", "blockchain", "Uber for", "artisanal",
          "existential", "synergy", "metaverse", "game-changer", "seamless",
          "revolutionary", "Plot twist", "Finally, an app"]
print("banned terms", [w for w in banned if w.lower() in src.lower()])

asset = Path("assets/entry.png").read_bytes()
im = Image.open("assets/entry.png")
print("asset bytes", len(asset), "under 1 MiB", len(asset) <= 1048576)
print("asset size", im.size, "format", im.format)

for run in (1, 2):
    start = time.time()
    subprocess.run(["node", "main.ts"], check=True)
    elapsed = time.time() - start
    out = Path("/output/entry.png").read_bytes()
    print("run", run, "seconds", round(elapsed, 3),
          "sha256", hashlib.sha256(out).hexdigest()[:16],
          "byte-identical", out == asset)

print("notes", len(["C4", "G4", "E5", "A4", "D5", "C5", "G4", "E4"]))
