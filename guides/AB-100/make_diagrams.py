"""Build the original AB-100 SVG diagram library.

Primitives live in dgl.py. Each file in diagram_parts/ registers diagrams into dgl.D
(see diagram_parts/README.txt). This script loads them all and writes assets/diagrams/*.svg
plus content/diagram_catalog.md.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dgl  # noqa: E402

PARTS = os.path.join(HERE, "diagram_parts")


def main():
    for name in sorted(os.listdir(PARTS)) if os.path.isdir(PARTS) else []:
        if name.endswith(".py"):
            spec = importlib.util.spec_from_file_location(name[:-3], os.path.join(PARTS, name))
            spec.loader.exec_module(importlib.util.module_from_spec(spec))
    cat = ["# Diagram catalog (id). Reference in HTML via <figure class=\"diagram\" data-svg=\"ID\">.", ""]
    for did, fn in dgl.D.items():
        with open(os.path.join(dgl.OUT, did + ".svg"), "w", encoding="utf-8") as f:
            f.write(fn())
        cat.append(f"- {did}")
    with open(os.path.join(HERE, "content", "diagram_catalog.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(cat))
    print(f"wrote {len(dgl.D)} SVG diagrams")


if __name__ == "__main__":
    main()
