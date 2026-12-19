from dgl import *


def _glossary():
    b = defs_arrow()
    b += txt(30, 34, "Seller asks: \"What is the opportunity revenue?\"", fill=NAVY, fs=15, w="600")
    b += box(30, 60, 190, 70, BLUE, "Business term", "\"opportunity revenue\"")
    b += box(290, 40, 220, 50, PURP, "Glossary", "term + description", fs=15)
    b += box(290, 100, 220, 50, PURP, "Synonym", "alt. name for a column", fs=15)
    b += box(590, 60, 220, 70, NAVY, "Dataverse column", "opportunity.custom revenue")
    b += arrow(220, 85, 290, 65, BLUE) + arrow(220, 105, 290, 125, BLUE)
    b += arrow(510, 65, 590, 85, BLUE) + arrow(510, 125, 590, 105, BLUE)
    b += chip(30, 175, 250, 28, "Copilot Studio > Knowledge > SalesSpecificQnA")
    b += chip(300, 175, 150, 28, "Publish to apply", fill=PALE2)
    b += chip(470, 175, 340, 28, "Needs Copilot Studio Author role; table must be in scope")
    return svg(840, 225, b, "Mapping business terms to Dataverse columns with glossary and synonyms")


def _agent_types():
    b = defs_arrow()
    cols = [("Prompt & response", "User asks, agent answers", "Topics + knowledge", BLUE),
            ("Task agent", "Agent performs defined actions", "Tools, flows, connectors", OK),
            ("Autonomous agent", "Acts on events, no user turn", "Triggers + maker auth", PURP)]
    for i, (t, s, m, c) in enumerate(cols):
        x = 30 + i * 270
        b += box(x, 20, 250, 70, c, t, s, fs=17)
        b += box(x, 100, 250, 40, PALE, m, tc=NAVY, fs=14, stroke=LINE)
    b += arrow(280, 55, 300, 55, MUTE) + arrow(550, 55, 570, 55, MUTE)
    b += txt(30, 170, "Increasing autonomy  →  increasing governance need (credentials, quotas, human escalation)", fill=MUTE, fs=13, italic=True)
    b += chip(30, 185, 250, 28, "Trigger: user message")
    b += chip(300, 185, 250, 28, "Trigger: user request or flow")
    b += chip(570, 185, 250, 28, "Trigger: event payload / schedule", fill=PALE2)
    return svg(850, 235, b, "Spectrum from prompt and response to task to autonomous agents")


def _contact_center():
    b = defs_arrow()
    b += box(20, 70, 130, 60, NAVY, "Customer", "voice / chat / digital", fs=15, sfs=11.5)
    b += box(200, 70, 150, 60, BLUE, "Omnichannel", "channel + routing rules", fs=15, sfs=11.5)
    b += box(400, 20, 190, 60, PURP, "Copilot Studio agent", "self-service, no channel code", fs=15, sfs=11.5)
    b += box(400, 120, 190, 60, OK, "Service rep", "gets transcript + variables", fs=15, sfs=11.5)
    b += box(640, 70, 170, 60, MUTE, "Dataverse", "transcripts, analytics", fs=15, sfs=11.5)
    b += arrow(150, 100, 200, 100, BLUE)
    b += arrow(350, 90, 400, 55, BLUE) + arrow(350, 110, 400, 150, BLUE)
    b += arrow(495, 80, 495, 120, OK)
    b += arrow(590, 55, 640, 85, MUTE) + arrow(590, 150, 640, 115, MUTE)
    b += txt(505, 104, "escalate", fill=OK, fs=12, w="600")
    b += chip(20, 205, 790, 28, "Same environment · agent = application user · use D365 chat-widget embed code · explicit end-of-conversation on voice")
    return svg(830, 250, b, "Copilot Studio agent integrated with Dynamics 365 Contact Center")


def _foundry_tools():
    b = defs_arrow()
    b += box(300, 10, 240, 40, NAVY, "Requirement", fs=16)
    items = [("Speech", "audio ↔ text, voice", 20), ("Translator", "100+ languages", 175),
             ("Language", "NLU, extraction", 330), ("Vision", "image / video", 485),
             ("Content Safety", "harm detection", 640)]
    for t, s, x in items:
        b += box(x, 80, 150, 55, BLUE, t, s, fs=15, sfs=11.5)
        b += arrow(420, 50, x + 75, 80, MUTE)
    b += box(20, 165, 380, 60, PURP, "Documents / multimodal", "DI prebuilt · DI custom · CU analyzer", fs=15, sfs=12)
    b += box(430, 165, 360, 60, OK, "Retrieval", "Foundry IQ (Azure AI Search)", fs=15, sfs=12)
    b += arrow(420, 50, 210, 165, MUTE, dash=True) + arrow(420, 50, 610, 165, MUTE, dash=True)
    b += txt(20, 250, "Retired for new work: LUIS, QnA Maker, Content Moderator, Personalizer, Anomaly Detector, Metrics Advisor", fill=DANGER, fs=12)
    return svg(810, 265, b, "Mapping requirements to Foundry Tools")


def _doc_decision():
    b = defs_arrow()
    b += box(270, 10, 300, 40, NAVY, "Document processing need", fs=16)
    rows = [("OCR / layout only", "CU prebuilt-read / layout", BLUE),
            ("Standard forms (invoice, receipt, ID)", "DI prebuilt model", OK),
            ("No labels, unstructured, inferred fields", "CU custom analyzer", PURP),
            ("Labeled, highly structured forms", "DI custom model (5+ samples)", OK),
            ("On-premises / air-gapped", "DI containers", WARN)]
    for i, (q, a, c) in enumerate(rows):
        y = 70 + i * 52
        b += box(30, y, 360, 40, PALE, q, tc=NAVY, fs=13.5, stroke=LINE)
        b += arrow(390, y + 20, 450, y + 20, MUTE)
        b += box(450, y, 360, 40, c, a, fs=14)
    b += arrow(420, 50, 210, 70, MUTE, dash=True)
    return svg(840, 340, b, "Choosing Document Intelligence versus Content Understanding")


D["g21a-glossary-synonyms"] = _glossary
D["g21a-agent-spectrum"] = _agent_types
D["g21a-contact-center"] = _contact_center
D["g21a-foundry-tools"] = _foundry_tools
D["g21a-doc-decision"] = _doc_decision
