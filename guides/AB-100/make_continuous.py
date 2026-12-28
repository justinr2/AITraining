"""Join per-objective MP3s into one continuous file per skill group (car / background listening).

Same synthesis settings (CBR mono MP3, no ID3 tags), so byte concatenation is valid.
Writes docs/audio/AB-100-continuous/s-N-M.mp3 and sections.json.
"""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
src = root / "docs" / "audio" / "AB-100"
out = root / "docs" / "audio" / "AB-100-continuous"
out.mkdir(parents=True, exist_ok=True)
bp = json.loads((Path(__file__).parent / "blueprint.json").read_text(encoding="utf-8"))

sections = []
for d in bp["domains"]:
    for m, g in enumerate(d["groups"], 1):
        files = [src / f"{d['n']}-{m}-{k}.mp3" for k in range(1, len(g["objectives"]) + 1)]
        data = b""
        for f in files:
            b = f.read_bytes()
            if b.startswith(b"ID3"):
                raise SystemExit(f"{f.name} has an ID3 tag; strip it before joining")
            data += b
        name = f"s-{d['n']}-{m}.mp3"
        (out / name).write_bytes(data)
        sections.append({
            "file": name,
            "title": f"Domain {d['n']}, section {m}: {g['title']}",
            "lessons": len(files),
            "minutes": round(len(data) * 8 / 48000 / 60),
        })
        print(name, len(files), "lessons", sections[-1]["minutes"], "min")

(out / "sections.json").write_text(json.dumps(sections, indent=1), encoding="utf-8")
