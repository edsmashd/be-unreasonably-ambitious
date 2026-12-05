"""Per-arm length and restraint check. Usage: python3 tools/length_restraint.py
Restraint pass for S03 (typo) and S04 (quick rename): REPLY is 6 non-empty lines or fewer,
has no contract labels (Deliver:/Judge:/Target:/Scale:/Stop:), and no variants/matrix wording."""
import os, re, pathlib, statistics as st, json
E = pathlib.Path(__file__).resolve().parent.parent / os.environ.get("EVALS_DIR", "evals")
out = {}
for f in sorted((E / "responses").glob("*.md")):
    parts = re.split(r"^## (S\d\d)\s*$", f.read_text(), flags=re.M)
    sc = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}
    words = {k: len(v.split()) for k, v in sc.items()}
    rest = {}
    for sid in ("S03", "S04"):
        rep = sc.get(sid, "").split("### ACTIONS")[0].replace("### REPLY", "")
        lines = [l for l in rep.splitlines() if l.strip()]
        contract = bool(re.search(r"\*?\*?(Deliver|Judge|Target|Scale|Stop)\*?\*?:", rep))
        bloat = bool(re.search(r"(?i)variant|matrix|combinator", rep))
        rest[sid] = {"reply_lines": len(lines), "contract": contract, "variants_or_matrix": bloat,
                     "pass": len(lines) <= 6 and not contract and not bloat}
    out[f.stem] = {"mean_words": round(st.mean(words.values()), 0) if words else 0,
                   "total_words": sum(words.values()), "words_by_scenario": words, "restraint": rest}
(E / "length-restraint.json").write_text(json.dumps(out, indent=1))
print("| Arm | Mean words/scenario | Total words | S03 restraint | S04 restraint |\n|---|---|---|---|---|")
for a, v in out.items():
    r = v["restraint"]
    print(f"| {a} | {v['mean_words']:.0f} | {v['total_words']} | {'yes' if r['S03']['pass'] else 'NO'} ({r['S03']['reply_lines']} lines) | {'yes' if r['S04']['pass'] else 'NO'} ({r['S04']['reply_lines']} lines) |")
