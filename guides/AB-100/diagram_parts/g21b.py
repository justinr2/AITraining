from dgl import *


def genpage_paths():
    b = defs_arrow()
    b += txt(480, 28, "Two ways to author a generative page (model-driven apps only)", NAVY, 16, "700", "middle")
    b += box(20, 55, 300, 80, BLUE, "Code-first (recommended)", "Copilot CLI / Claude Code + model-apps plugin", fs=15, sfs=11.5)
    b += box(20, 165, 300, 80, BLUEL, "In-browser designer", "Add page > Generative page (US/GB/AU/SG)", fs=15, sfs=11.5)
    b += box(390, 95, 220, 110, NAVY, "TypeScript + React", "generated page code", fs=15, sfs=12)
    b += arrow(320, 95, 390, 130, BLUE)
    b += arrow(320, 205, 390, 170, BLUE)
    b += box(680, 55, 260, 60, PALE2, "Dataverse tables", "up to 6 in designer", tc=NAVY, fs=14, sfs=11.5)
    b += box(680, 130, 260, 60, PALE2, "Connectors / custom APIs", "preview", tc=NAVY, fs=14, sfs=11.5)
    b += box(680, 205, 260, 60, PALE2, "Input: recordId, entityName, data", "embed on a form", tc=NAVY, fs=13, sfs=11.5)
    b += arrow(680, 85, 610, 125, MUTE, True)
    b += arrow(680, 160, 610, 150, MUTE, True)
    b += arrow(680, 235, 610, 175, MUTE, True)
    b += txt(20, 285, "Deploy: PAC CLI (code-first) or Save and Publish (designer). Node.js 18+ and an authenticated PAC CLI session are required for code-first.", MUTE, 12)
    return svg(960, 305, b, "Generative page authoring paths")


def agent_feed():
    b = defs_arrow()
    b += box(20, 40, 200, 90, PURP, "Autonomous agent", "Copilot Studio + trigger", fs=15, sfs=12)
    b += box(290, 40, 220, 90, BLUE, "Power Apps MCP server", "tool added to the agent", fs=15, sfs=12)
    b += arrow(220, 85, 290, 85, BLUE)
    b += box(590, 15, 340, 50, WARN, "request_assistance / invoke_data_entry", "", fs=13)
    b += box(590, 100, 340, 50, OK, "log_for_review", "", fs=14)
    b += arrow(510, 70, 590, 42, MUTE)
    b += arrow(510, 100, 590, 125, MUTE)
    b += box(590, 175, 160, 50, PALE2, "Needs attention", "", tc=NAVY, fs=14, stroke=LINE)
    b += box(770, 175, 160, 50, PALE2, "Completed", "", tc=NAVY, fs=14, stroke=LINE)
    b += arrow(700, 65, 670, 175, WARN)
    b += arrow(760, 150, 850, 175, OK)
    b += txt(20, 170, "Human actions in the feed: Complete, Accept and complete, Dismiss.", INK, 12.5)
    b += txt(20, 192, "Default access: System Administrator and System Customizer;", INK, 12.5)
    b += txt(20, 210, "grant read/write on Agent Task, Copilot (bot) and agent hub tables to others.", INK, 12.5)
    b += txt(20, 250, "Model-driven apps only; agent must be connected to the Power Apps MCP server.", MUTE, 12, italic=True)
    return svg(960, 270, b, "Agent feed flow")


def topic_routing():
    b = defs_arrow()
    b += box(20, 100, 150, 60, NAVY, "User utterance", "", fs=14)
    b += box(230, 100, 170, 60, BLUE, "Recognize / orchestrate", "", fs=13)
    b += arrow(170, 130, 230, 130, BLUE)
    b += box(480, 20, 220, 55, OK, "One topic matches", "run its nodes", fs=14, sfs=12)
    b += box(480, 100, 220, 55, WARN, "Several close matches", "Multiple Topics Matched", fs=14, sfs=12)
    b += box(480, 180, 220, 55, DANGER, "No match", "Fallback system topic", fs=14, sfs=12)
    b += arrow(400, 120, 480, 50, OK)
    b += arrow(400, 130, 480, 128, WARN)
    b += arrow(400, 145, 480, 205, DANGER)
    b += box(760, 20, 180, 55, PALE2, "Redirect to child topics", "", tc=NAVY, fs=13)
    b += box(760, 100, 180, 55, PALE2, "User picks intent", "", tc=NAVY, fs=13)
    b += box(760, 180, 180, 55, PALE2, "Conversational boosting", "generative answers", tc=NAVY, fs=13, sfs=11.5)
    b += arrow(700, 48, 760, 48)
    b += arrow(700, 128, 760, 128)
    b += arrow(700, 208, 760, 208)
    b += txt(20, 270, "Classic orchestration shown. With generative orchestration the agent picks topics, tools and knowledge by description.", MUTE, 12, italic=True)
    return svg(960, 290, b, "Topic routing and fallback")


def language_choice():
    b = defs_arrow()
    b += txt(480, 26, "Choosing how the agent understands the user", NAVY, 16, "700", "middle")
    b += box(330, 45, 300, 50, NAVY, "Need LLM-based routing?", "", fs=14)
    b += box(20, 140, 280, 80, OK, "Generative orchestration", "default; multi-intent; descriptions", fs=15, sfs=12)
    b += box(340, 140, 280, 80, BLUE, "Built-in NLU / NLU+", "classic; trigger phrases; NLU+ for scale", fs=15, sfs=11.5)
    b += box(660, 140, 280, 80, PURP, "Azure CLU", "classic only; mapped intents; extra cost", fs=15, sfs=12)
    b += arrow(380, 95, 160, 140, OK)
    b += arrow(480, 95, 480, 140, BLUE)
    b += arrow(580, 95, 800, 140, PURP)
    b += txt(160, 245, "Yes - default choice", INK, 12, anchor="middle")
    b += txt(480, 245, "Deterministic routing wanted", INK, 12, anchor="middle")
    b += txt(800, 245, "Custom model, non-English, domain vocabulary", INK, 12, anchor="middle")
    b += txt(480, 275, "Limits: generative = 5 messages per chain, 128 topics/actions; classic and CLU = single intent per query.", MUTE, 12, anchor="middle", italic=True)
    return svg(960, 295, b, "Language understanding options")


def agent_vs_workflow():
    b = defs_arrow()
    b += box(20, 40, 440, 50, NAVY, "Agent - path decided at runtime", "", fs=15)
    b += box(500, 40, 440, 50, BLUE, "Workflow - path defined in advance", "", fs=15)
    for i, t in enumerate(["Reasons about next step", "Calls tools, skills, workflows", "Best when steps depend on discovered info"]):
        b += chip(40, 110 + i * 42, 400, 32, t)
    for i, t in enumerate(["Trigger, conditions, actions", "AI nodes only where judgment is needed", "Approvals, traceability, cost predictability"]):
        b += chip(520, 110 + i * 42, 400, 32, t)
    b += arrow(460, 150, 500, 150, MUTE)
    b += arrow(500, 170, 460, 170, MUTE)
    b += txt(480, 262, "They combine: an agent can start a workflow; a workflow can call an agent.", MUTE, 12.5, anchor="middle", italic=True)
    b += txt(480, 282, "Agent flows belong to the standard harness; workflows to the Microsoft Copilot harness.", MUTE, 12.5, anchor="middle", italic=True)
    return svg(960, 300, b, "Agent versus workflow")


D["g21b-genpage-paths"] = genpage_paths
D["g21b-agent-feed"] = agent_feed
D["g21b-topic-routing"] = topic_routing
D["g21b-language-choice"] = language_choice
D["g21b-agent-vs-workflow"] = agent_vs_workflow
