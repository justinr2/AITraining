from dgl import *


def adoption():
    b = defs_arrow()
    steps = [("Plan", "use cases, skills,", "data, PoC", BLUE),
             ("Ready", "landing zone,", "governance baseline", BLUEL),
             ("Govern", "RAI policies,", "standards", NAVY),
             ("Secure", "identity, data,", "endpoints", PURP),
             ("Manage", "ops, lifecycle,", "KPIs", OK)]
    x = 20
    for n, l1, l2, c in steps:
        b += box(x, 70, 150, 90, c, n, "", fs=20)
        b += txt(x + 75, 188, l1, MUTE, 12.5, anchor="middle")
        b += txt(x + 75, 205, l2, MUTE, 12.5, anchor="middle")
        if n != "Manage":
            b += arrow(x + 152, 115, x + 178, 115, BLUE)
        x += 180
    b += txt(460, 32, "Cloud Adoption Framework: AI adoption phases", NAVY, 18, "700", "middle")
    b += box(20, 235, 860, 40, PALE, "AI Center of Excellence + executive sponsorship span every phase", "", tc=NAVY, fs=14, stroke=LINE)
    return svg(920, 295, b, "AI adoption phases")


def decision():
    b = defs_arrow()
    b += box(330, 15, 260, 48, NAVY, "Identify the AI use case", "", fs=16)
    b += arrow(400, 63, 200, 100, BLUE)
    b += arrow(520, 63, 720, 100, BLUE)
    b += box(60, 100, 280, 44, BLUEL, "Individual productivity", "", fs=15)
    b += box(580, 100, 280, 44, BLUEL, "Automate business functionality", "", fs=15)
    left = [("Microsoft 365 Copilot", "work + web grounded, licensed"),
            ("In-product / role-based agents", "Dynamics 365, Sales, Service, Finance"),
            ("Extend Copilot", "declarative or custom engine agents")]
    y = 175
    for t, s in left:
        b += box(60, y, 280, 52, PALE, t, s, tc=NAVY, fs=14, sfs=12, stroke=LINE, tcsub=MUTE)
        y += 62
    right = [("Copilot Studio", "SaaS, low-code, credits"),
             ("Microsoft Foundry + Foundry Tools", "PaaS, custom apps/agents"),
             ("Azure ML / Fabric", "train models on your data"),
             ("Azure infrastructure (VMs/AKS)", "last resort: bring your own model")]
    y = 175
    for t, s in right:
        b += box(580, y, 280, 52, PALE, t, s, tc=NAVY, fs=14, sfs=12, stroke=LINE, tcsub=MUTE)
        y += 62
    b += arrow(720, 144, 720, 172, BLUE)
    b += arrow(200, 144, 200, 172, BLUE)
    b += txt(460, 225, "Choose the", MUTE, 13, "600", "middle")
    b += txt(460, 243, "least operational", MUTE, 13, "600", "middle")
    b += txt(460, 261, "responsibility that", MUTE, 13, "600", "middle")
    b += txt(460, 279, "meets the need", MUTE, 13, "600", "middle")
    b += txt(460, 330, "more control = more skills + ops", OK, 12.5, "600", "middle")
    return svg(920, 440, b, "Microsoft AI decision tree")


def multiagent():
    b = defs_arrow()
    b += box(300, 15, 320, 70, NAVY, "Main (orchestrator) agent", "descriptions drive routing", fs=17)
    b += box(30, 140, 190, 62, BLUE, "Child agent", "same settings, auth, ALM")
    b += box(250, 140, 200, 62, BLUE, "Connected agent", "own model, channel, ALM")
    b += box(480, 140, 200, 62, PURP, "External agent via A2A", "agent card, tasks")
    b += box(710, 140, 190, 62, PURP, "Foundry / Fabric / SDK", "preview connections")
    for x in (125, 350, 580, 805):
        b += arrow(460, 85, x, 140, BLUE)
    b += box(250, 250, 200, 48, PALE, "Tools / topics / knowledge", "", tc=NAVY, fs=13, stroke=LINE)
    b += box(480, 250, 200, 48, PALE, "MCP servers (tools, data)", "", tc=NAVY, fs=13, stroke=LINE)
    b += arrow(350, 202, 350, 250, MUTE, True)
    b += arrow(580, 202, 580, 250, MUTE, True)
    b += chip(30, 330, 860, 36, "Split when 30-40+ choices degrade routing, teams differ, or you need reuse. Cost: extra hops (latency) and wider test surface.", PALE, NAVY, 12.5)
    return svg(920, 385, b, "Multi-agent topology")


def customize():
    b = defs_arrow()
    steps = [("Prompt", "instructions, examples", BLUEL),
             ("Ground / RAG", "missing context", BLUE),
             ("Fine-tune", "style, format, task skill", NAVY),
             ("Custom / SLM", "own training, control", PURP)]
    x = 20
    for i, (t, s, c) in enumerate(steps):
        b += box(x, 90 + (3 - i) * 0 , 200, 80, c, t, s, fs=17, sfs=12.5)
        if i < 3:
            b += arrow(x + 202, 130, x + 228, 130, BLUE)
        x += 230
    b += txt(460, 40, "Customization ladder: climb only when the lower rung fails", NAVY, 17, "700", "middle")
    b += txt(120, 205, "cheapest, fastest", OK, 12.5, "600", "middle")
    b += txt(810, 205, "costliest, most skills", DANGER, 12.5, "600", "middle")
    b += chip(20, 235, 880, 34, "Gap is knowledge -> retrieval. Gap is behavior/format at scale or latency/cost -> fine-tune or SLM.", PALE, NAVY, 12.5)
    return svg(920, 290, b, "Customization ladder")


def coe():
    b = defs_arrow()
    b += box(340, 130, 240, 80, NAVY, "AI Center of Excellence", "sponsor + leader + team", fs=17)
    items = [(20, 20, "Strategy & use cases"), (330, 20, "Skills & training"), (640, 20, "Pilots / PoCs"),
             (20, 250, "Standards & RAI"), (330, 250, "Intake & prioritization"), (640, 250, "Reusable assets & KPIs")]
    for x, y, t in items:
        b += box(x, y, 260, 52, PALE, t, "", tc=NAVY, fs=14, stroke=LINE)
        tx = x + 130
        b += arrow(460, 170, tx, y + 52 if y < 100 else y, BLUE, True, 1.5)
    b += chip(20, 330, 880, 34, "Start centralized, move to an advisory model as governance is embedded in platform operations.", PALE, NAVY, 12.5)
    return svg(920, 385, b, "AI CoE responsibilities")


D["g12-adoption-phases"] = adoption
D["g12-ai-decision"] = decision
D["g12-multi-agent"] = multiagent
D["g12-customize-ladder"] = customize
D["g12-coe"] = coe
