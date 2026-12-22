#!/usr/bin/env python3
"""Rebuild the saddle's individual STEP and STL files from saved SolidCraft designs."""
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
CAD = ROOT / "cad"
OUTPUT = ROOT / "parts"
CLI = (os.environ.get("SOLIDCRAFT_CLI") or shutil.which("solidcraft-cli")
       or "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli")
CONFIG = "Raised - printed plates and risers"
PLATE = "M6 heat insert test plate"
# Explicit selection excludes hardware and the second rail in the accessory assembly.
PARTS = [
    "Front base", "Center base", "Rear base", "Front shell", "Rear shell",
    "Internal Support Front", "Internal Support Back", "Toy Mount Internal",
    "Full-length attachment rail",
    *(f"{side} {pos} riser" for side in ("Left", "Right")
      for pos in ("front", "center", "rear")),
]


def export(stage, source, names, config=None):
    commands = []
    if config:
        commands.append({"command": "config.activate",
                         "params": {"row": config, "refuse_failures": True}})
    for name in names:
        for ext in ("step", "stl"):
            params = {"bodies": [name], "path": str(stage / f"{name}.{ext}")}
            if ext == "stl":
                params.update(quality="fine", flat_faces="compact", curved_faces="chord")
            commands.append({"command": "file.export", "params": params})
    print(f"Building {source.name}", flush=True)
    subprocess.run([CLI, "run", "-", "--in", str(source), "--quiet", "--param-check", "strict"],
                   input=json.dumps({"commands": commands}), text=True, check=True)


def check(stage, name):
    step = (stage / f"{name}.step").read_bytes()
    if step.count(b"MANIFOLD_SOLID_BREP(") != 1 or b"END-ISO-10303-21;" not in step:
        raise ValueError(f"{name}: expected one complete STEP solid")
    mesh = (stage / f"{name}.stl").read_bytes()
    count, = struct.unpack_from("<I", mesh, 80)
    if not count or len(mesh) != 84 + 50 * count:
        raise ValueError(f"{name}: invalid binary STL")
    edges = Counter()
    for face in struct.iter_unpack("<12fH", memoryview(mesh)[84:]):
        a, b, c = face[3:6], face[6:9], face[9:12]
        for u, v in ((a, b), (b, c), (c, a)):
            edges[(u, v) if u < v else (v, u)] += 1
    if any(n != 2 for n in edges.values()):
        raise ValueError(f"{name}: open or non-manifold STL edges")
    print(f"Checked {name} ({count:,} triangles)")


def main():
    # Keep existing exports intact until every new file passes validation.
    OUTPUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT) as tmp:
        stage = Path(tmp)
        export(stage, CAD / "SaddleVibe.sc", PARTS, CONFIG)
        export(stage, CAD / f"{PLATE}.sc", [PLATE])
        names = PARTS + [PLATE]
        for name in names:
            check(stage, name)
        for ext in ("step", "stl"):
            folder = OUTPUT / ext
            folder.mkdir(exist_ok=True)
            for name in names:
                path = stage / f"{name}.{ext}"
                path.replace(folder / path.name)
        print(f"Exported {len(names)} pairs under {OUTPUT}")


if __name__ == "__main__":
    main()
