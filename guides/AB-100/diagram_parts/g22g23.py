from dgl import *


def _tools_orch():
    b = defs_arrow()
    b += txt(480, 30, "Extending a Copilot Studio agent", NAVY, 18, "700", "middle")
    b += box(330, 50, 300, 56, BLUE, "Generative orchestration", "picks by name + description", fs=16)
    items = [("Connectors", "prebuilt / custom"), ("Agent flows", "multi-step actions"), ("Prompts", "single-turn model call"),
             ("REST API", "chosen endpoints"), ("MCP server", "tools + resources"), ("Computer use", "GUI automation")]
    x = 20
    for t, s in items:
        b += box(x, 190, 148, 56, PALE, t, s, tc=NAVY, fs=14, sfs=11.5, stroke=LINE)
        b += arrow(480, 106, x + 74, 190, BLUE)
        x += 156
    b += box(20, 300, 450, 56, PALE2, "Child agents", "same agent, shared settings", tc=NAVY, fs=15, stroke=LINE)
    b += box(490, 300, 450, 56, PALE2, "Connected agents", "Copilot Studio, A2A, Foundry, Fabric, Agents SDK", tc=NAVY, fs=15, stroke=LINE)
    b += arrow(430, 106, 245, 300, MUTE, True)
    b += arrow(530, 106, 715, 300, MUTE, True)
    b += txt(480, 390, "Classic orchestration: tools run only when a topic calls them.", MUTE, 13, "400", "middle", True)
    return svg(960, 410, b, "Copilot Studio extensibility options")


def _cu_runs():
    b = defs_arrow()
    b += txt(480, 28, "Computer use: where it runs and how it is controlled", NAVY, 18, "700", "middle")
    b += box(20, 60, 230, 70, BLUE, "Agent + computer use tool", "name, instructions, model", fs=15)
    cols = [("Hosted browser", "preview, Microsoft-managed", "not Entra joined; not for production", WARN),
            ("Cloud PC pool", "preview, Windows 365 for Agents", "Entra joined + Intune; autoscale", BLUEL),
            ("Bring your own machine", "Power Automate for desktop 2.61+", "registered; computer use turned on", OK)]
    y = 40
    for t, s, s2, c in cols:
        b += box(350, y, 300, 76, c, t, s, fs=15, sfs=12)
        b += txt(660, y + 44, s2, INK, 12.5)
        b += arrow(250, 95, 350, y + 38, MUTE)
        y += 92
    b += txt(20, 190, "Guardrails", NAVY, 14, "700")
    for i, g in enumerate(["Access control allow-list", "Enforce HTTPS", "Human supervision (email)", "Stored credentials: internal or Key Vault"]):
        b += chip(20, 200 + i * 34, 280, 26, g, PALE, NAVY, 12.5)
    return svg(960, 360, b, "Computer use runtime options")


def _fno_knowledge():
    b = defs_arrow()
    b += txt(480, 28, "Knowledge for finance and operations Copilot", NAVY, 18, "700", "middle")
    b += box(20, 60, 270, 90, PALE, "Help and guidance", "unstructured files (PDF, Word, RTF)", tc=NAVY, fs=15, stroke=LINE)
    b += box(20, 200, 270, 90, PALE, "Structured ERP data", "virtual entities (mserp_) or Dataverse tables", tc=NAVY, fs=15, stroke=LINE)
    b += box(380, 130, 240, 90, BLUE, "Copilot Studio", "Copilot for finance and operations apps", fs=15)
    b += arrow(290, 105, 380, 160, BLUE)
    b += arrow(290, 245, 380, 195, BLUE)
    b += box(700, 40, 240, 70, OK, "In-app help", "conversational boosting", fs=15)
    b += box(700, 140, 240, 70, OK, "Sidecar chat", "data Q&A, per-user access", fs=15)
    b += box(700, 240, 240, 70, PURP, "Microsoft Copilot", "via declarative agent", fs=15)
    for yy in (75, 175, 275):
        b += arrow(620, 175, 700, yy, OK)
    b += txt(20, 335, "Virtual entities are NOT supported as help-and-guidance knowledge; use uploaded files or your own topic.", WARN, 12.5)
    return svg(960, 355, b, "Knowledge sources for finance and operations Copilot")


def _m365_agent_paths():
    b = defs_arrow()
    b += txt(480, 28, "Choosing a Microsoft 365 Copilot agent approach", NAVY, 18, "700", "middle")
    b += box(340, 50, 280, 56, BLUE, "Need a tailored agent?", "", fs=16)
    rows = [("Existing approved agent fits", "Reuse / configure", OK, 20),
            ("Instructions + knowledge only", "Agent Builder (declarative)", BLUEL, 270),
            ("Low-code actions, connectors, flows", "Copilot Studio", PURP, 520),
            ("Own orchestrator / models", "Custom engine agent", WARN, 770)]
    for q, a, c, x in rows:
        b += box(x, 180, 170, 60, PALE, q, "", tc=NAVY, fs=12.5, stroke=LINE)
        b += box(x, 270, 170, 60, c, a, "", fs=13.5)
        b += arrow(480, 106, x + 85, 180, MUTE)
        b += arrow(x + 85, 240, x + 85, 270, c)
    b += txt(480, 370, "Declarative agents reuse Copilot's orchestrator and models; custom engine agents bring their own.", MUTE, 12.5, "400", "middle", True)
    return svg(960, 390, b, "Agent approach decision")


D["g22g23-extend-options"] = _tools_orch
D["g22g23-computer-use"] = _cu_runs
D["g22g23-fno-knowledge"] = _fno_knowledge
D["g22g23-m365-agent-paths"] = _m365_agent_paths
