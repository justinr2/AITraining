"""Assemble content/domainN.html and questions/domainN.json from per-group authoring parts.

Reads content/parts/*.html (objective sections only) and questions/_parts/*.json, wraps the
objectives in the skill-group/domain structure from blueprint.json, and writes the fragments
the engine consumes. Run before engine/build_all.py.
"""
import glob
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
bp = json.load(open(os.path.join(HERE, "blueprint.json"), encoding="utf-8"))

INTROS = {
    1: "This domain covers deciding where agents and AI add value, preparing grounding data, setting the AI strategy (adoption, build-versus-extend, prompt practices, Center of Excellence), and justifying the investment with ROI and cost analysis. It is the heaviest domain, so expect scenario questions that ask you to choose an approach and defend it.",
    2: "This domain covers designing agents and AI features across Copilot Studio, Microsoft Foundry, Microsoft 365, Power Platform, and Dynamics 365; extending agents with custom models, connectors, MCP, and computer use; and configuring prebuilt agents and in-app AI. Expect many 'which tool fits this requirement' decisions.",
    3: "This domain covers operating AI solutions: monitoring and tuning, testing agents and models, application lifecycle management, and the responsible AI, security, governance, and compliance controls that protect agents, models, and data.",
}

objs = {}
for path in sorted(glob.glob(os.path.join(HERE, "content", "parts", "*.html"))):
    text = open(path, encoding="utf-8").read()
    for m in re.finditer(r'<section class="objective" id="(obj-\d+-\d+-\d+)".*?(?=<section class="objective" id="obj-|\Z)', text, re.S):
        if m.group(1) in objs:
            sys.exit(f"duplicate objective {m.group(1)}")
        objs[m.group(1)] = m.group(0).rstrip()

missing = []
for d in bp["domains"]:
    n = d["n"]
    out = [f'<section class="domain" id="domain{n}" data-domain="{n}">',
           f'<h1 id="d{n}">Domain {n} — {html.escape(d["title"])} <span class="weight">{d["weight"]}</span></h1>',
           f'<p class="domain-intro">{INTROS[n]}</p>']
    for m, g in enumerate(d["groups"], 1):
        out.append(f'<section class="skillgroup" id="sg-{n}-{m}">\n<h2 id="g-{n}-{m}">{n}.{m} {html.escape(g["title"])}</h2>')
        for k in range(1, len(g["objectives"]) + 1):
            oid = f"obj-{n}-{m}-{k}"
            if oid in objs:
                out.append(objs[oid])
            else:
                missing.append(oid)
        out.append("</section>")
    out.append("</section>")
    open(os.path.join(HERE, "content", d["file"]), "w", encoding="utf-8").write("\n\n".join(out) + "\n")

qs = {}
for path in sorted(glob.glob(os.path.join(HERE, "questions", "_parts", "*.json"))):
    for q in json.load(open(path, encoding="utf-8"))["questions"]:
        qs.setdefault(int(q["objective"].split(".")[0]), []).append(q)
for d in bp["domains"]:
    n = d["n"]
    items = sorted(qs.get(n, []), key=lambda q: [int(x) for x in q["objective"].split(".")])
    json.dump({"domain": n, "domain_title": d["title"], "questions": items},
              open(os.path.join(HERE, "questions", f"domain{n}.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)

print("objectives assembled:", len(objs), "missing:", missing)
print("questions per domain:", {n: len(v) for n, v in sorted(qs.items())})
