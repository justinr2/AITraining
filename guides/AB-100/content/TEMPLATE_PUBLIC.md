# Study Guide — PUBLIC EDITION — CONTENT TEMPLATE CONTRACT

> **This is an agent-facing contract.** The `GENERATE_PUBLIC_STUDY_GUIDE` prompt fills in `AB-100` and
> the objective outline (bottom section) from the official Skills Measured page, then hands one copy of
> this contract to each domain-authoring sub-agent. You don't edit it by hand.
> 

You are authoring ONE domain of a **shareable, clean-room** study guide for exam **`AB-100`** as an **HTML fragment**. A separate build step (`engine/build_public.py`) wraps it with CSS/JS and injects original SVG diagrams.

Audio lessons are optional and are not part of this domain-fragment authoring task. Do not generate
recordings or call paid services unless explicitly requested and cost-approved. For an existing
audio-enabled guide, preserve objective IDs where possible and follow the audio refresh workflow in
`GENERATE_PUBLIC_STUDY_GUIDE.prompt.md`; source changes may require transcript and recording review.

## ⛔ CLEAN-ROOM SOURCING RULE (most important)
- Ground **every** fact ONLY in your assigned **public Microsoft Learn source pack** (`learn_src_dN.md`), gathered from public Microsoft Learn documentation via the Microsoft Learn MCP tools.
- Do **NOT** use, reference, quote, or paraphrase any PowerPoint / instructor-deck / courseware / brain-dump material. If a fact isn't supported by the public source pack, omit it or keep it to well-known, non-copyrightable product facts — never invent specifics.
- Paraphrase in your own words. Never paste passages from Learn verbatim.
- Every external link must resolve to `learn.microsoft.com` (the build fails otherwise).

## Heading hierarchy (drives the auto Table of Contents)
- `<h1>` = the Domain (one per file). `<h2>` = skill group. `<h3>` = individual objective.
- EVERY h1/h2/h3 MUST have the stable `id` specified in the outline below.

## Wrapper structure
```html
<section class="domain" id="domainN" data-domain="N">
  <h1 id="dN">Domain N — ... <span class="weight">25–30%</span></h1>
  <p class="domain-intro">1–3 sentence orientation.</p>
  <section class="skillgroup" id="sg-N-1">
    <h2 id="g-N-1">N.1 ...</h2>
    <section class="objective" id="obj-N-1-1" data-skill="...">
      <h3 id="o-N-1-1">N.1.1 ...</h3>
      ...blocks...
    </section>
  </section>
</section>
```

## Blocks INSIDE each `<section class="objective">` (in order; omit a block only if truly N/A)
1. **Concept** — `<div class="concept"><p>...</p></div>` — what it is / why / how. 1–3 short paragraphs, own words.
2. **Key facts** — `<div class="facts"><h4>Key facts</h4><ul><li>...</li></ul></div>` — testable specifics (settings, roles, limits, steps, defaults).
3. **Diagram** (where a visual genuinely helps) — reference an ORIGINAL SVG from the diagram library BY ID:
   `<figure class="diagram" data-svg="DIAGRAM-ID"><figcaption>Caption in your words.</figcaption></figure>`
   Use only ids listed in `diagram_catalog.md`. Do NOT write raster `<img>` tags or reference any .png/slide. The build injects the inline SVG.
4. **Code** (for query/scripting objectives) — `<div class="code"><pre><code class="lang-sql">...</code></pre></div>`.
   Supported languages: `lang-sql`, `lang-kql`, `lang-dax`, `lang-python`, `lang-m`, `lang-json`,
   `lang-powershell`, `lang-bash`, `lang-csharp`, `lang-javascript`, `lang-typescript`, `lang-yaml`,
   `lang-bicep`. Any other `lang-<x>` still gets generic highlighting; to enrich one, add it to
   `engine/languages.json` (never edit the engine code). Use lowercase/alphanumeric ids (e.g. `csharp`, not `c#`).
   Author minimal, correct, ORIGINAL examples. HTML-escape `<`, `>`, `&` inside code.
5. **Callouts** (optional): `<div class="callout key">`, `<div class="callout tip">`, `<div class="callout warn">` with `<b>Key:/Tip:/Gotcha:</b>`.
6. **Exam tips & gotchas** — `<div class="tips"><h4>Exam tips &amp; gotchas</h4><ul><li>...</li></ul></div>` — 2–5 distinguishing points.
7. **Practice** — `<div class="practice"><h4>Practice</h4>` then 2–4 ORIGINAL questions:
```html
<details class="q"><summary><b>Q1.</b> Scenario/question?</summary>
<div class="answer"><b>Answer:</b> correct choice. <em>Why:</em> concise rationale.</div></details>
```
then `</div>`. Questions must be your own original scenarios — never reproduce real exam items.
8. **Learn more (citations)** — REQUIRED, last block in each objective:
```html
<div class="learn-more"><b>Learn more</b>
<ul>
  <li><a href="FULL_LEARN_URL">Page title</a></li>
</ul></div>
```
Use the real public Microsoft Learn URLs recorded in your source pack for this objective (1–3 links).

## Writing rules
- Technical accuracy is paramount; follow the source pack's specifics exactly.
- Depth: thorough but tight — precise bullets and short paragraphs.
- Cover EVERY objective in the outline; don't merge or skip.
- Include ≥1 code example for every query/scripting/optimize objective.
- SCOPE GUARD: include exactly the measured skills; exclude anything not on the published Skills Measured list.
- Output ONLY the HTML fragment (one top-level `<section class="domain">…</section>`). No markdown, no code fences, no commentary.

## Objective outline & required IDs

Group fragments live in `content/parts/g-N-M.html` (one `<section class="skillgroup">` each, NO domain wrapper); `domainN.html` is assembled from them.

### Domain 1 — Plan AI-powered business solutions (35–40%) → domain1.html, id="domain1"
- h2 `g-1-1` "1.1 Analyze requirements for AI-powered business solutions" (section id `sg-1-1`)
  - `o-1-1-1` 1.1.1 Assess the use of agents in task automation, data analytics, and decision-making
  - `o-1-1-2` 1.1.2 Review data for grounding, including accuracy, relevance, timeliness, cleanliness, and availability
  - `o-1-1-3` 1.1.3 Organize business solution data to be available for other AI systems
- h2 `g-1-2` "1.2 Design overall AI strategy for business solutions" (section id `sg-1-2`)
  - `o-1-2-1` 1.2.1 Implement the AI adoption process from the Cloud Adoption Framework for Azure
  - `o-1-2-2` 1.2.2 Design the strategy for building AI and agents in business solutions
  - `o-1-2-3` 1.2.3 Design a multi-agent solution by using platforms such as Microsoft Copilot, Copilot Studio, and Microsoft Foundry
  - `o-1-2-4` 1.2.4 Develop the use cases for prebuilt agents in the solution
  - `o-1-2-5` 1.2.5 Define the solution rules and constraints when building AI components with Copilot Studio, Microsoft Foundry and Microsoft Foundry Tools
  - `o-1-2-6` 1.2.6 Determine the use of generative AI and knowledge sources in agents built with Copilot Studio
  - `o-1-2-7` 1.2.7 Determine when to build custom agents or extend Microsoft Copilot
  - `o-1-2-8` 1.2.8 Determine when custom AI models should be created
  - `o-1-2-9` 1.2.9 Provide guidelines for creating a prompt library
  - `o-1-2-10` 1.2.10 Develop the use cases for customized small language models for the solution
  - `o-1-2-11` 1.2.11 Provide prompt engineering guidelines and techniques for AI-powered business solutions
  - `o-1-2-12` 1.2.12 Include the elements of the Microsoft AI Center of Excellence
  - `o-1-2-13` 1.2.13 Design AI solutions that use multiple Dynamics 365 apps
- h2 `g-1-3` "1.3 Evaluate the costs and benefits of an AI-powered business solution" (section id `sg-1-3`)
  - `o-1-3-1` 1.3.1 Select ROI criteria for AI-powered business solutions, including the total cost of ownership
  - `o-1-3-2` 1.3.2 Create an ROI analysis for the proposed AI solution for a business process
  - `o-1-3-3` 1.3.3 Analyze whether to build, buy, or extend AI components for business solutions
  - `o-1-3-4` 1.3.4 Implement a model router to intelligently route requests to the most suitable model

### Domain 2 — Design AI-powered business solutions (30–35%) → domain2.html, id="domain2"
- h2 `g-2-1` "2.1 Design AI and agents for business solutions" (section id `sg-2-1`)
  - `o-2-1-1` 2.1.1 Design business terms for Copilot in Dynamics 365 apps for customer experience and service
  - `o-2-1-2` 2.1.2 Design customizations of Copilot in Dynamics 365 apps for customer experience and service
  - `o-2-1-3` 2.1.3 Design connectors for Copilot in Dynamics 365 Sales
  - `o-2-1-4` 2.1.4 Design agents for integration with Dynamics 365 Contact Center channels
  - `o-2-1-5` 2.1.5 Design task agents
  - `o-2-1-6` 2.1.6 Design autonomous agents
  - `o-2-1-7` 2.1.7 Design prompt and response agents
  - `o-2-1-8` 2.1.8 Propose Microsoft Foundry Tools for a given requirement
  - `o-2-1-9` 2.1.9 Propose code-first generative pages and the use of an agent feed for apps
  - `o-2-1-10` 2.1.10 Design topics for Copilot Studio, including fallback
  - `o-2-1-11` 2.1.11 Design data processing for AI models and grounding
  - `o-2-1-12` 2.1.12 Design a business process to include AI components in a Power Apps canvas app
  - `o-2-1-13` 2.1.13 Apply the Microsoft Power Platform Well-Architected Framework to intelligent application workloads
  - `o-2-1-14` 2.1.14 Determine when to use standard natural language processing, conversational language understanding, or generative AI orchestration in Copilot Studio
  - `o-2-1-15` 2.1.15 Design agents and workflows with Copilot Studio
  - `o-2-1-16` 2.1.16 Design prompt actions in Copilot Studio
- h2 `g-2-2` "2.2 Design extensibility of AI solutions" (section id `sg-2-2`)
  - `o-2-2-1` 2.2.1 Design AI solutions by using custom models in Microsoft Foundry
  - `o-2-2-2` 2.2.2 Design agents in Microsoft Copilot
  - `o-2-2-3` 2.2.3 Design agent extensibility in Copilot Studio
  - `o-2-2-4` 2.2.4 Design agent extensibility with Model Context Protocol in Copilot Studio
  - `o-2-2-5` 2.2.5 Design agents to automate tasks in apps and websites by using Computer Use in Copilot Studio
  - `o-2-2-6` 2.2.6 Design agent behaviors in Copilot Studio, including reasoning and voice mode
  - `o-2-2-7` 2.2.7 Optimize solution design by using agents in Microsoft 365, including Teams and SharePoint
- h2 `g-2-3` "2.3 Orchestrate configuration for prebuilt agents and apps" (section id `sg-2-3`)
  - `o-2-3-1` 2.3.1 Orchestrate AI features in Dynamics 365 apps for finance and supply chain
  - `o-2-3-2` 2.3.2 Orchestrate AI features in Dynamics 365 apps for customer experience and service
  - `o-2-3-3` 2.3.3 Propose Microsoft 365 agents for business scenarios
  - `o-2-3-4` 2.3.4 Orchestrate the configuration of Sales agent in Microsoft Copilot and Service agent in Microsoft Copilot
  - `o-2-3-5` 2.3.5 Propose Microsoft Power Platform AI features, including AI hub
  - `o-2-3-6` 2.3.6 Design interoperability of the finance and operations agent chats to use additional knowledge sources
  - `o-2-3-7` 2.3.7 Recommend the process of adding knowledge sources to in-app help and guidance for Dynamics 365 Finance or Dynamics 365 Supply Chain Management apps

### Domain 3 — Deploy AI-powered business solutions (20–25%) → domain3.html, id="domain3"
- h2 `g-3-1` "3.1 Analyze, monitor, and tune AI-powered business solutions" (section id `sg-3-1`)
  - `o-3-1-1` 3.1.1 Recommend the process and tools required for monitoring agents
  - `o-3-1-2` 3.1.2 Analyze backlog and user feedback of AI and agent usage
  - `o-3-1-3` 3.1.3 Apply AI-based tools to analyze and identify issues and perform tuning
  - `o-3-1-4` 3.1.4 Monitor agent performance and metrics
  - `o-3-1-5` 3.1.5 Interpret telemetry data for performance and model tuning
- h2 `g-3-2` "3.2 Manage the testing of AI-powered business solutions" (section id `sg-3-2`)
  - `o-3-2-1` 3.2.1 Recommend the process and metrics to test agents
  - `o-3-2-2` 3.2.2 Create validation criteria of custom AI models
  - `o-3-2-3` 3.2.3 Validate effective Copilot prompt best practices
  - `o-3-2-4` 3.2.4 Design end-to-end test scenarios of AI solutions that use multiple Dynamics 365 apps
  - `o-3-2-5` 3.2.5 Build the strategy for creating test cases by using Copilot
- h2 `g-3-3` "3.3 Design the ALM process for AI-powered business solutions" (section id `sg-3-3`)
  - `o-3-3-1` 3.3.1 Design the ALM process for data used in AI models and agents
  - `o-3-3-2` 3.3.2 Design the ALM process for Copilot Studio agents, connectors, and actions
  - `o-3-3-3` 3.3.3 Design the ALM process for Microsoft Foundry Agents Service
  - `o-3-3-4` 3.3.4 Design the ALM process for custom AI models
  - `o-3-3-5` 3.3.5 Design the ALM process for AI in Dynamics 365 apps for finance and supply chain
  - `o-3-3-6` 3.3.6 Design the ALM process for AI in Dynamics 365 apps for customer experience and service
- h2 `g-3-4` "3.4 Design responsible AI, security, governance, risk management, and compliance" (section id `sg-3-4`)
  - `o-3-4-1` 3.4.1 Design security for agents
  - `o-3-4-2` 3.4.2 Design governance for agents
  - `o-3-4-3` 3.4.3 Design model security
  - `o-3-4-4` 3.4.4 Analyze solution and AI vulnerabilities and mitigations, including prompt manipulation
  - `o-3-4-5` 3.4.5 Review solution for adherence to responsible AI principles
  - `o-3-4-6` 3.4.6 Validate data residency and movement compliance
  - `o-3-4-7` 3.4.7 Design access controls on grounding data and model tuning
  - `o-3-4-8` 3.4.8 Design audit trails for changes to models and data
