from dgl import *


def monitor_layers():
    b = defs_arrow()
    b += txt(450, 28, "Where agent telemetry is monitored", NAVY, 18, "700", "middle")
    cols = [
        (30, "Agent maker", BLUE, ["Copilot Studio Monitor", "Themes + Custom metrics", "Agent evaluation"]),
        (245, "Platform admin", PURP, ["Power Platform admin center", "Agent Insights Hub", "Environment export"]),
        (460, "Azure engineering", OK, ["Application Insights", "KQL on customEvents / dependencies", "Foundry Monitor dashboard"]),
        (675, "Business leaders", WARN, ["Viva Insights Agent Dashboard", "Agent 365 Dashboard", "M365 Copilot usage report"]),
    ]
    for x, title, col, items in cols:
        b += box(x, 50, 195, 40, col, title, fs=15)
        for i, it in enumerate(items):
            b += chip(x, 102 + i * 44, 195, 36, it, PALE, NAVY, 11.5)
    b += box(30, 250, 840, 44, PALE2, "", stroke=LINE)
    b += txt(450, 277, "Signals: sessions, outcomes, reactions, CSAT, tool/knowledge use, latency, tokens, errors, credits", INK, 13, "600", "middle")
    return svg(900, 310, b, "Monitoring tools by audience")


def feedback_loop():
    b = defs_arrow()
    b += txt(450, 26, "Improvement loop: signal to tuned agent", NAVY, 18, "700", "middle")
    steps = [
        (20, "1 Collect", "reactions, CSAT,\noutcomes, transcripts", BLUE),
        (200, "2 Cluster", "Themes, custom metrics,\ncluster analysis", PURP),
        (380, "3 Prioritize", "volume x impact\nbacklog items", WARN),
        (560, "4 Tune", "instructions, knowledge,\ntool descriptions", OK),
        (740, "5 Re-evaluate", "same test set,\ncompare to baseline", NAVY),
    ]
    for x, t, s, c in steps:
        l1, l2 = s.split("\n")
        b += box(x, 60, 140, 40, c, t, fs=15)
        b += chip(x, 108, 140, 30, l1, PALE, NAVY, 11)
        b += chip(x, 142, 140, 30, l2, PALE, NAVY, 11)
    for x in (160, 340, 520, 700):
        b += arrow(x, 80, x + 38, 80, BLUE)
    b += f"<path d='M810 178 L810 215 L90 215 L90 180' fill='none' stroke='{MUTE}' stroke-width='2' stroke-dasharray='6 5' marker-end='url(#ah)'/>"
    b += txt(450, 236, "Repeat after every model, orchestrator, knowledge or tool change", MUTE, 13, "400", "middle", True)
    return svg(900, 255, b, "Feedback to tuning loop")


def trace_spans():
    b = defs_arrow()
    b += txt(450, 26, "One agent turn = one trace (OpenTelemetry-style spans)", NAVY, 18, "700", "middle")
    b += box(40, 50, 820, 40, NAVY, "InvokeAgent  (root span, shared operation_Id)", fs=15)
    b += box(90, 110, 360, 36, BLUE, "ExecuteTool: lookup order (duration, success)", fs=13)
    b += box(90, 156, 360, 36, BLUE, "ExecuteTool: knowledge search (error rate)", fs=13)
    b += box(490, 110, 330, 36, OK, "OutputMessages (final reply)", fs=13)
    for y in (128, 174):
        b += arrow(60, 90, 88, y, MUTE)
    b += arrow(470, 90, 488, 128, MUTE)
    b += chip(40, 215, 400, 34, "Group turns of a conversation: gen_ai.conversation.id", PALE, NAVY, 12)
    b += chip(460, 215, 400, 34, "Parent link: operation_ParentId = root span id", PALE, NAVY, 12)
    return svg(900, 265, b, "Trace and span hierarchy")


def eval_pipeline():
    b = defs_arrow()
    b += txt(450, 26, "Agent evaluation workflow", NAVY, 18, "700", "middle")
    b += box(20, 50, 190, 40, BLUE, "Build test set", fs=15)
    for i, s in enumerate(["AI-generated (knowledge/topics)", "Import CSV (<=100)", "Theme / production Qs", "Manual or test chat"]):
        b += chip(20, 98 + i * 36, 190, 30, s, PALE, NAVY, 11)
    b += box(260, 50, 190, 40, PURP, "Pick test methods", fs=15)
    for i, s in enumerate(["Answer quality (no expected)", "Content safety 0-7", "Meaning / text / exact match", "Tool use, keyword, custom"]):
        b += chip(260, 98 + i * 36, 190, 30, s, PALE, NAVY, 11)
    b += box(500, 50, 190, 40, WARN, "Run as signed-in user", fs=14)
    for i, s in enumerate(["UI, REST API or flow", "Uses that user's access", "Results kept 89 days"]):
        b += chip(500, 98 + i * 36, 190, 30, s, PALE, NAVY, 11)
    b += box(740, 50, 140, 40, OK, "Analyze", fs=15)
    for i, s in enumerate(["Aggregate score", "Per-case transcript", "Export CSV"]):
        b += chip(740, 98 + i * 36, 140, 30, s, PALE, NAVY, 11)
    for x in (212, 452, 692):
        b += arrow(x, 70, x + 46, 70, BLUE)
    return svg(900, 255, b, "Agent evaluation workflow")


D["g31g32-monitor-layers"] = monitor_layers
D["g31g32-feedback-loop"] = feedback_loop
D["g31g32-trace-spans"] = trace_spans
D["g31g32-eval-pipeline"] = eval_pipeline
