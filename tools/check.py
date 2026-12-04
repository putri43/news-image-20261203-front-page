# Constraint Loop: verifies the entry mechanically (script, not re-reading).
# Checks: story/region/field/scene counts from data.py; PNG size + dimensions;
# two-run byte-identical main.ts output; repo file inventory + size_bytes.
# Run: python3 tools/check.py  (from the repo root)

import hashlib
import os
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))

import data  # noqa: E402


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ok = True

    # --- counts from the build data (not from reading the image) ---
    panels = data.PANELS
    n_stories = len(panels) + len(data.ALSO)
    regions = Counter(p["region"] for p in panels)
    for _n, _t, _s, r, _f in data.ALSO:
        regions[r] += 1
    fields = {p["field"] for p in panels} | {a[4] for a in data.ALSO}
    scenes = {p["scene"] for p in panels}
    print(f"stories={n_stories} regions={len(regions)} fields={len(fields)} "
          f"scenes={len(scenes)} leads={sum(1 for p in panels if p.get('lead'))} "
          f"small={sum(1 for p in panels if not p.get('lead'))}")
    for label, got, lo, hi in (("stories", n_stories, 40, 49),
                               ("regions", len(regions), 10, 15),
                               ("fields", len(fields), 10, 20),
                               ("scenes", len(scenes), 12, 15)):
        good = lo <= got <= hi
        ok &= good
        print(f"  {label}: {got} (target {lo}-{hi}) {'OK' if good else 'FAIL'}")

    # --- PNG gate ---
    png = os.path.join(ROOT, "entry.png")
    size = os.path.getsize(png)
    from PIL import Image
    img = Image.open(png)
    print(f"entry.png: {size} bytes, {img.size[0]}x{img.size[1]}, {img.mode}")
    good = size <= 1048576 and img.size == (1024, 1024)
    ok &= good
    print(f"  gate <=1MiB and 1024x1024: {'OK' if good else 'FAIL'}")
    good = 200_000 <= size <= 300_000
    print(f"  target 200-300 KB: {'OK' if good else 'MISS (not a gate fail)'}")

    # --- determinism: run main.ts twice into fresh dirs, compare sha256 ---
    hashes = []
    for i in (1, 2):
        outdir = tempfile.mkdtemp(prefix=f"main-run{i}-")
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=outdir)
        r = subprocess.run(["node", "main.ts"], cwd=ROOT, env=env,
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            print(f"  main.ts run {i} FAILED rc={r.returncode}: {r.stderr[:300]}")
            ok = False
            break
        hashes.append(sha256(os.path.join(outdir, "entry.png")))
    if len(hashes) == 2:
        good = hashes[0] == hashes[1] == sha256(png)
        ok &= good
        print(f"  2-run byte-identical: {'OK' if good else 'FAIL'}")
        print(f"    run1={hashes[0]}\n    run2={hashes[1]}")

    # --- repo inventory (size_bytes counts every repo file) ---
    total = 0
    print("  repo files:")
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "build", "out")]
        for fn in sorted(filenames):
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, ROOT)
            s = os.path.getsize(p)
            total += s
            print(f"    {rel}: {s} B")
    print(f"  repo size_bytes (excl .git/build/out): {total} B")

    print("CONSTRAINT LOOP:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
