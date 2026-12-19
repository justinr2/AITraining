from dgl import *


def agent_fit():
    b = defs_arrow()
    rows = [
        (20, "Fixed rules, predictable steps?", "Deterministic input to output",
         "Workflow automation or code", "Power Automate, agent flows, plain code", OK),
        (120, "Need answers from org knowledge only?", "No tool use or state change",
         "RAG / grounded Q&A", "M365 Copilot, Copilot Studio, Foundry + AI Search", BLUEL),
        (220, "Must reason, choose tools, act?", "Variable inputs, multi-step goals",
         "AI agent", "Prebuilt, then low-code, then pro-code", PURP),
    ]
    for y, q, qs, a, asub, col in rows:
        b += box(20, y, 330, 70, fill=PALE, txt_=q, sub=qs, tc=NAVY, fs=15, sfs=12.5, stroke=LINE, tcsub=MUTE)
        b += arrow(350, y + 35, 460, y + 35, color=BLUE)
        b += txt(405, y + 27, "Yes", fill=BLUE, fs=12.5, w="600", anchor="middle")
        b += box(460, y, 380, 70, fill=col, txt_=a, sub=asub, fs=16, sfs=12.5)
    for y in (90, 190):
        b += arrow(185, y, 185, y + 30)
        b += txt(195, y + 20, "No", fill=MUTE, fs=12.5, w="600")
    b += txt(430, 312, "Agents may recommend for human approval or act within granted permissions.",
             fill=MUTE, fs=12.5, anchor="middle", italic=True)
    return svg(860, 330, b, "Decision flow: automation, RAG, or agent")


def data_foundation():
    b = defs_arrow()
    srcs = ["Dataverse tables", "SharePoint / OneDrive files", "ERP and LOB systems", "Other clouds, on-premises"]
    for i, s in enumerate(srcs):
        y = 40 + i * 60
        b += chip(20, y, 230, 44, s, fs=13)
        b += arrow(250, y + 22, 330, 155, color=MUTE)
    b += txt(20, 24, "Sources", fill=MUTE, fs=13, w="600")
    b += box(330, 85, 210, 140, fill=NAVY, txt_="OneLake + governance", sub="shortcuts and mirroring",
             fs=16, sfs=12.5)
    b += txt(435, 215, "Purview: catalog, labels", fill=PALE2, fs=12, anchor="middle")
    cons = [("Fabric IQ / data agent", "MCP tool for agents"),
            ("Foundry IQ / AI Search", "retrieval for Foundry agents"),
            ("Copilot Studio knowledge", "Dataverse, SharePoint, connectors")]
    for i, (t, s) in enumerate(cons):
        y = 40 + i * 80
        b += box(620, y, 220, 56, fill=BLUE, txt_=t, sub=s, fs=14.5, sfs=12)
        b += arrow(540, 155, 620, y + 28, color=BLUE)
    b += txt(620, 24, "AI consumers", fill=MUTE, fs=13, w="600")
    b += txt(430, 290, "Permissions and sensitivity labels must flow with the data to every consumer.",
             fill=MUTE, fs=12.5, anchor="middle", italic=True)
    return svg(860, 310, b, "Organizing business data for AI consumers")


def model_router():
    b = defs_arrow()
    b += box(20, 110, 170, 70, fill=PALE, txt_="App or agent", sub="model = auto or deployment",
             tc=NAVY, fs=15, sfs=12, stroke=LINE, tcsub=MUTE)
    b += arrow(190, 145, 260, 145, color=BLUE)
    b += box(260, 90, 210, 110, fill=NAVY, txt_="Model router", sub="Balanced | Quality | Cost", fs=17, sfs=12.5)
    pool = [("Simple prompt", "small, fast, cheap model", OK),
            ("Typical prompt", "mid-tier model", BLUE),
            ("Deep reasoning, tools", "frontier / reasoning model", PURP)]
    for i, (t, s, c) in enumerate(pool):
        y = 25 + i * 80
        b += box(580, y, 260, 56, fill=c, txt_=t, sub=s, fs=14.5, sfs=12)
        b += arrow(470, 145, 580, y + 28, color=BLUE)
    b += txt(430, 270, "Response model field names the answering model; a retryable error fails over to the next best.",
             fill=MUTE, fs=12.5, anchor="middle", italic=True)
    return svg(860, 290, b, "Model router sends each prompt to a suitable model")


def build_buy_extend():
    b = defs_arrow()
    steps = [("Buy", "prebuilt SaaS agent", OK), ("Extend", "M365 Copilot agents", BLUEL),
             ("Low-code build", "Copilot Studio", BLUE), ("Pro-code build", "Microsoft Foundry", NAVY),
             ("Infrastructure", "VMs, AKS, BYO model", PURP)]
    for i, (t, s, c) in enumerate(steps):
        b += box(20 + i * 170, 70, 150, 90, fill=c, txt_=t, sub=s, fs=15, sfs=12)
    b += arrow(20, 200, 840, 200, color=BLUE, w=3)
    b += txt(20, 225, "Least effort, least control", fill=MUTE, fs=12.5, w="600")
    b += txt(840, 225, "Most control, skills, and ops cost", fill=MUTE, fs=12.5, w="600", anchor="end")
    b += txt(430, 40, "Pick the leftmost option that meets the requirement", fill=NAVY, fs=15, w="600", anchor="middle")
    return svg(860, 250, b, "Buy, extend, or build spectrum")


D["g11g13-agent-fit"] = agent_fit
D["g11g13-data-foundation"] = data_foundation
D["g11g13-model-router"] = model_router
D["g11g13-build-buy-extend"] = build_buy_extend
