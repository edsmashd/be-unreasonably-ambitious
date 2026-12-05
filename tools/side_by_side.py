"""Write SIDE-BY-SIDE.md: S01, S07, S12 for A-v4.3 vs C-none, and S13 for A-v4.3 vs B-v4.2.1.
Usage: python3 tools/side_by_side.py [S01 S07 S12]"""
import os, re, sys, pathlib
E = pathlib.Path(__file__).resolve().parent.parent / os.environ.get("EVALS_DIR", "evals")
def load(n):
    parts = re.split(r"^## (S\d\d)\s*$", (E / "responses" / f"{n}.md").read_text(), flags=re.M)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}
A, B, C = load("A-v4.3"), load("B-v4.2.1"), load("C-none")
A2 = load("A2-final") if (E / "responses" / "A2-final.md").exists() else None
import json
prompts = {s["id"]: s["prompt"] for s in json.loads((E / "scenarios.json").read_text())}
picks = sys.argv[1:] or ["S01", "S07", "S12"]
md = ["# Side by side: with the v4.3 skill vs without (and v4.3 vs v4.2.1 on the magnitude scenario)\n"]
def block(sid, l, la, r, ra):
    md.extend([f"\n## {sid}: {la} vs {ra}\n", f"> {prompts[sid]}\n", f"\n### {la}\n", l[sid], f"\n\n### {ra}\n", r[sid], "\n"])
for s in picks: block(s, A, "A: v4.3 skill", C, "C: no skill")
block("S13", A, "A: v4.3 skill", B, "B: v4.2.1 skill")
if A2:
    for s in picks: block(s, A2, "A2: v4.3 final", C, "C: no skill")
    block("S13", A2, "A2: v4.3 final", B, "B: v4.2.1 skill")
    block("S13", A2, "A2: v4.3 final", A, "A: v4.3 first draft")
(E / ("SIDE-BY-SIDE-4arm.md" if A2 else "SIDE-BY-SIDE.md")).write_text("\n".join(md))
print("wrote", "SIDE-BY-SIDE-4arm.md" if A2 else "SIDE-BY-SIDE.md")
