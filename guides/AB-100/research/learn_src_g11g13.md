# Source notes g11g13 (objectives 1.1.1-1.1.3, 1.3.1-1.3.4) — paraphrased from public Microsoft Learn

## 1.1.1 Assess agents for task automation, data analytics, decision-making
- CAF: an agent = software using AI models + tools to pursue goals; reasons and picks next action; traditional automation follows fixed rules.
- When to use: rule-based automation/code for structured predictable tasks (Power Automate, Copilot Studio workflows); RAG for answers from org knowledge (retrieves + generates, does not select/execute actions); agents when AI must reason and decide/coordinate actions dynamically; agents may recommend for human approval or act within permissions.
- Agent building blocks: model, instructions, retrieval (grounding), actions (tools).
- Agent types: retrieval/knowledge agents (accelerate decision-making by retrieving/synthesizing) and action agents (update records, trigger processes; knowledge + action tools).
- Decision tree: no business case -> code or non-generative AI; static Q&A/content gen without reasoning -> not an agent; SaaS agents (M365 Copilot agents, Fabric data agents, Dynamics 365 agents, Security Copilot, GitHub Copilot) if they meet needs; else build: Copilot Studio (SaaS low-code), Foundry (PaaS pro-code), Azure infrastructure (IaaS). Start multi-agent if use case crosses security/compliance boundaries, multiple teams, or expected growth; otherwise start with single-agent test.
- Prioritization: business impact, user desirability, technical feasibility (reversible actions, safeguards, technology fit).
- Risk: greater autonomy = greater impact of errors; limit access, human approval for high-risk actions; Agent 365 (governance), Entra Agent ID + Defender (security), Purview (data governance).
- Fabric data agents: conversational Q&A over OneLake data (analytics/decision support), consumable from Foundry via Fabric IQ/MCP.

## 1.1.2 Review data for grounding
- CAF: agents synthesize rather than create info; accuracy depends on quality/accessibility of sources; fragmented/ungoverned data -> misleading results and security risk. Retrieval needs relevant high-quality data to reduce hallucination.
- Copilot Studio SharePoint knowledge: retrieved via search indexing; new/updated items may not be available until indexing completes; needs permissions (Sites.Read.All, Files.Read.All) and supported file formats. Agent-user auth: user only sees content they can access.
- Tenant graph grounding keeps grounding up to date (optional, 10 credits per message).
- M365 Copilot retrieves via Graph honoring permissions, sensitivity labels.
- CAF: classify retrieval method per data domain; read-only vs read-write access.

## 1.1.3 Organize data for other AI systems
- CAF unified data platform: Fabric OneLake central lake; shortcuts (virtualization) and mirroring (replication) connect existing systems without migration; governed data products consumed by agents via Fabric IQ, Foundry IQ, Copilot Studio; Purview for catalog/classification/policy.
- Fabric IQ (preview): ontology (entity types, properties, relationships, bindings to OneLake), Fabric data agent, Power BI semantic models. Data agent exposed as MCP endpoint; requires paid F2+ (or P1+) capacity, at least one source (warehouse, lakehouse, Power BI semantic model, KQL DB, mirrored DB), read access; cross-geo AI tenant settings.
- Copilot Studio knowledge: public website (25 under generative orchestration), SharePoint (25 URLs), Dataverse (unlimited generative), documents uploaded to Dataverse (indexed into vector embeddings), enterprise connectors via Microsoft Search/Graph connectors. Classic orchestration limits: 4 websites, 4 SharePoint URLs, 2 Dataverse sources w/ 15 tables each.
- Unstructured files chunked and vector-indexed in Dataverse; connectors to Salesforce, ServiceNow, Confluence, Zendesk knowledge bases.

## 1.3.1 / 1.3.2 ROI and TCO
- CAF org readiness ROI four elements: business baseline (measure process before), total cost (implementation + ongoing ops: licensing, consumption, integration, governance/monitoring), net business value (time savings = capacity, not automatically financial savings; distinguish financial vs productivity benefits), further investment decision (expand/improve/retire). Pilots need stop criteria.
- FinOps: pricing models (per-user license vs consumption; consumption flexible but uncertain, fixed predictable but unused), funding (central shared + business-unit), showback vs chargeback, budgets (Cost Management; Copilot Studio billing management).
- Prioritization framework: business impact / user desirability / technical feasibility.
- Cost factors by platform: M365 Copilot = license; Copilot Studio = credits per agent usage; Foundry = model usage + tools; Fabric = capacity compute/storage/replication; AML = compute; infrastructure = compute etc.
- Copilot Credits rates: classic answer 1, generative answer 2, agent action 5, tenant graph grounding 10, agent flow actions 13 per 100; text/gen AI tools basic 1 per 10 responses, standard 15 per 10 responses, premium 10 per 1000 tokens; content processing 8/page. Voice: classic 10/min, GenAI 35/min, premium 75/min. Employee-facing use by M365 Copilot-licensed user with their identity: no charge for covered features; autonomous runs and CUA not covered. BYO model (incl. Foundry) billed separately. Credits pooled across tenant. Agent usage estimator available.
- M365 Copilot extensibility cost categories: licenses, consumption, dev tools, hosting (APIs, remote MCP servers), identity/monitoring, marketplace, support. Custom engine agents: budget orchestration, models, hosting.

## 1.3.3 Build / buy / extend
- CAF: approve the solution that meets requirements with least operational responsibility; greater customization = more skills/ops ownership. Buy = prebuilt SaaS agents (less dev effort, less customization). Extend = Microsoft 365 Copilot extensibility tools. Build low-code = Copilot Studio; pro-code = Foundry; Azure infrastructure not default (use when control over models/runtime or specialized performance/compliance).
- AI decision tree: individual productivity -> M365 Copilot / in-product Copilots / role-based; automate business functionality -> Copilot Studio (SaaS), Foundry (PaaS), Fabric/AML for ML training, Container Apps serverless GPU, VMs/AKS for BYO models.
- Skilling and sourcing: partners for complex or temporary needs; retain accountability.

## 1.3.4 Model router
- Trained routing model; one deployment/model name; evaluates each prompt and sends to suitable model from pool (as of Nov 18 2026, version 2025-11-18 routes across 45 models from OpenAI, Anthropic, Microsoft AI, xAI, DeepSeek, Meta, Fireworks). Version 2025-11-18 GA, default for new deployments; preview versions 2025-08-07 and 2025-05-19 retire Jan 27 2027.
- Modes: Balanced (default; within ~1–2% quality of best, cheapest), Quality (highest quality, ignore cost), Cost (wider ~5–6% band, cheapest). Per-request override (preview).
- Ways: Auto (preview; model = "auto", no deployment, Balanced, Global Standard only) vs own deployment (dedicated rate limits, custom mode and model subset, custom content filter, Data Zone Standard, production).
- APIs: Responses, Chat Completions, Messages (preview, Claude only, resource endpoint). Entra callers need Foundry User role.
- Pricing: routing fee per 1M input tokens + selected model usage; PTU-served requests pay only routing fee. Monitor tab compares to single-model baselines.
- Privacy: prompts not stored; Global Standard vs Data Zone Standard; content filter set on router deployment; Azure Policy for model subset; not in Azure Government.
- Limits: effective context window = smallest in pool; text and image input but routing based on text, no audio; Claude must be deployed in same resource; Fireworks must be enabled; unsupported optional params dropped; quotas TPM/RPM per deployment. Failover on retryable errors; session affinity (preview). Evaluate on own prompts before production.

Sources:
- https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-router
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/executive-strategy
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/architecture-governance
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/organizational-readiness
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/strategy
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/data/executive-strategy-unified-data-platform
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-unstructured-data
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
- https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/cost-considerations (redirects to learn.microsoft.com/en-us/plugins/cost-considerations)
- https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/fabric-iq
- https://learn.microsoft.com/en-us/fabric/data-science/data-agent-foundry-fabric-iq

Thin coverage: 1.1.2 has no single Learn page defining accuracy/relevance/timeliness/cleanliness/availability as a checklist; framed from CAF data-architecture and Copilot Studio indexing/permission guidance. 1.3.2 has no Learn ROI calculator; uses CAF four-element ROI.
