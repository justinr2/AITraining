from dgl import *


def alm_flow():
    b = defs_arrow()
    b += txt(450, 30, "Solution-based promotion of an agent", NAVY, 18, "700", "middle")
    xs = [30, 330, 630]
    names = [("Development", "sandbox, unmanaged solution", BLUE),
             ("Test", "sandbox, Managed Environment", PURP),
             ("Production", "production type, managed only", OK)]
    for x, (n, s, c) in zip(xs, names):
        b += box(x, 55, 240, 80, c, n, s)
    b += arrow(270, 95, 330, 95, BLUE) + arrow(570, 95, 630, 95, BLUE)
    b += txt(300, 85, "export", MUTE, 12, "400", "middle") + txt(600, 85, "same artifact", MUTE, 12, "400", "middle")
    b += box(30, 160, 840, 52, PALE, "", "", INK, stroke=LINE)
    b += txt(450, 182, "Travels in the solution: agent, topics, tools/actions, flows, connection references, environment variables", NAVY, 13, "600", "middle")
    b += txt(450, 202, "Import custom connectors first, then connection references, then the agent solution", MUTE, 12.5, "400", "middle")
    b += box(30, 230, 840, 70, "#fff7ed", "", "", INK, stroke=WARN)
    b += txt(450, 252, "NOT solution-aware: reconfigure in each target environment", WARN, 13.5, "700", "middle")
    for i, s in enumerate(["App Insights", "Manual auth", "Channels / Direct Line", "Sharing", "Connections"]):
        b += chip(48 + i * 165, 264, 150, 26, s, "#fff", WARN, 12, 6, WARN)
    b += txt(450, 328, "Pipelines, Azure DevOps or GitHub Actions automate each arrow; Git holds the history.", MUTE, 12.5, "400", "middle", True)
    return svg(900, 345, b, "Dev to test to production solution promotion")


def foundry_cicd():
    b = defs_arrow()
    b += txt(450, 28, "CI/CD gates for a Foundry agent version", NAVY, 18, "700", "middle")
    steps = [("Commit", "agent definition /\ncode in Git"), ("Offline eval", "dataset + evaluators\nagent-name:version"),
             ("Deploy staging", "azd, OIDC login\nno stored secrets"), ("Smoke test", "invoke agent,\ncheck response"),
             ("Promote", "approve, deploy\nprod version")]
    x = 20
    for i, (t, s) in enumerate(steps):
        col = [BLUE, PURP, BLUE, PURP, OK][i]
        b += box(x, 60, 150, 70, col, t, "", fs=15)
        for j, line in enumerate(s.split("\n")):
            b += txt(x + 75, 155 + j * 16, line, INK, 12, "400", "middle")
        if i < 4:
            b += arrow(x + 150, 95, x + 175, 95, BLUE)
        x += 175
    b += box(20, 205, 860, 58, PALE, "", "", INK, stroke=LINE)
    b += txt(450, 229, "Fail the pipeline when quality scores drop below threshold; compare versions with pairwise statistics.", NAVY, 13, "600", "middle")
    b += txt(450, 250, "Rollback = point the endpoint back to the previous named version.", MUTE, 12.5, "400", "middle")
    return svg(900, 280, b, "Foundry agent CI/CD gates")


def agent_defense():
    b = defs_arrow()
    b += txt(450, 28, "Defense in depth for an enterprise agent", NAVY, 18, "700", "middle")
    layers = [("Identity", "Entra agent identity, Conditional Access, least-privilege RBAC", BLUE),
              ("Platform governance", "Data policies, Managed Environments, Agent 365 registry and policies", PURP),
              ("Runtime guardrails", "Prompt Shields, content filters, tool-level controls, user credentials", WARN),
              ("Data protection", "Sensitivity labels, Purview DLP, document-level ACLs / filters", OK),
              ("Audit and response", "Purview audit, Sentinel alerts, tracing, block risky agent", DANGER)]
    y = 50
    for n, s, c in layers:
        b += box(60, y, 780, 52, c, n, s, sfs=13)
        y += 60
    b += txt(450, 362, "Each layer assumes the one above can fail.", MUTE, 12.5, "400", "middle", True)
    return svg(900, 375, b, "Layered agent security")


def residency():
    b = defs_arrow()
    b += txt(450, 28, "Where inference data is processed", NAVY, 18, "700", "middle")
    cols = [("Global types", "Any Azure region", "Lowest price, highest quota", BLUE),
            ("Data Zone types", "Within US, EU or APAC zone", "Zone-level compliance", PURP),
            ("Standard / Regional", "Within the chosen geography", "Strictest residency, last to launch", OK)]
    for i, (t, s, d, c) in enumerate(cols):
        x = 30 + i * 285
        b += box(x, 55, 265, 90, c, t, s)
        b += txt(x + 132, 170, d, INK, 12.5, "400", "middle")
    b += box(30, 195, 840, 60, PALE, "", "", INK, stroke=LINE)
    b += txt(450, 220, "Data at rest stays in the designated geography for every type.", NAVY, 13, "600", "middle")
    b += txt(450, 241, "Copilot features may also need 'Move data across regions' consent per environment.", MUTE, 12.5, "400", "middle")
    return svg(900, 275, b, "Deployment type versus data processing location")


D["g33g34-alm-flow"] = alm_flow
D["g33g34-foundry-cicd"] = foundry_cicd
D["g33g34-agent-defense"] = agent_defense
D["g33g34-residency"] = residency
