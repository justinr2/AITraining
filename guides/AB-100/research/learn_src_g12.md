# Research notes g12 (objectives 1.2.1–1.2.13) — paraphrased from public Microsoft Learn

## 1.2.1 CAF AI adoption process
- Phases: Plan -> Ready -> Govern -> Secure -> Manage (diagram on CAF "AI adoption"). Plan = turn use cases into a production plan; Ready = AI in Azure landing zone (same landing-zone principles; extend governance baseline, no separate architecture); Govern/Secure/Manage = standards.
- Foundation actions: lead adoption (charter, outcomes, sponsorship), centralize governance (AI CoE, Responsible AI), give workforce access plus training.
- Plan article: use-case identification (business problem -> use case -> classify as Individual work vs Business automation -> AI type: generative non-deterministic vs nongenerative deterministic); assess skills (maturity Levels 1-4), inventory data quality, review infrastructure; acquire skills; access resources/licensing; proofs of concept.
- Maturity: L1 Copilot solutions/quickstarts; L2 Foundry Tools, fine-tuning, non-RAG chat; L3 RAG in Foundry, train ML models; L4 VMs/AKS/Container Apps for large training.
- Responsible AI policies: adopt Microsoft RAI principles/NIST AI RMF, align with corporate governance, cross-functional AI CoE, embed checkpoints.
Sources:
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/strategy
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/plan
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/ready
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/responsible-ai-policies

## 1.2.2 / 1.2.7 Strategy for building AI & agents; build vs extend
- AI decision tree: individual productivity -> Microsoft 365 Copilot / in-product / role-based Copilots / Copilot Chat (free, web-grounded); extend Copilot with extensibility tools; automate business functionality -> Copilot Studio (SaaS, low-code, credits) -> Foundry (PaaS; model usage cost) -> Foundry Tools (prebuilt non-generative, AI Search) -> Azure ML / Fabric for training -> Container Apps serverless GPU -> VMs/AKS only if control needed. Principle: pick the solution with least operational responsibility that meets needs.
- Agent 365 = central visibility/governance of agents across platforms.
- M365 Copilot extensibility: build a plugin (skills, tools/MCP, connectors, agents) vs build Copilot into own app (APIs/SDK/Graph). Declarative agents use Copilot's orchestrator & models, no hosting; custom engine agents bring own orchestrator/models, need hosting (e.g., Azure) at extra cost, support proactive/group scenarios and agent-to-agent.
- Copilot Studio harnesses: standard (classic/generative orchestration, topics, agent flows, bounded, existing licensing), Microsoft Copilot harness (reasoning loop, workflows, memory, larger/long-running tasks, usage-based billing), Customer Conversation harness (customer-facing voice/chat).
- Agent vs workflow: workflow when path predictable/approvals/compliance; agent when next step unknown; combine.
- Foundry: prompt agents (declarative, hosted by Foundry) vs hosted agents (your code, e.g., Microsoft Agent Framework/LangGraph).
Sources:
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/strategy
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/technical-readiness
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/choose-harness
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/ai-powered-automation
- https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview
- https://learn.microsoft.com/en-us/plugins/agents-overview
- https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
- https://learn.microsoft.com/en-us/azure/foundry/concepts/capabilities

## 1.2.3 Multi-agent
- Copilot Studio: child agents (lightweight, inside one agent, same settings/auth/deploy), connected Copilot Studio agents, external agents via A2A, Foundry agents (preview), Fabric data agents (preview), M365 Agents SDK agents (preview).
- Split into connected agents when >~30-40 action choices degrade selection; separate teams; separate publishing/model settings/ALM; reuse. Costs: extra orchestration hops latency; bigger test/governance surface.
- Patterns: prefer platform-native orchestration; MCP for tools/data; A2A for cross-platform agent messaging (agent cards, tasks/artifacts, contextId); Agent 365 for control plane; least privilege; human approval for high-impact actions; serial/concurrent/magentic hybrids.
- Foundry: workflows orchestrate multiple agents/steps; single agent with tools if enough.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents
- https://learn.microsoft.com/en-us/agents/architecture/multi-agent-patterns
- https://learn.microsoft.com/en-us/azure/foundry/concepts/capabilities

## 1.2.4 Prebuilt agents
- CAF role-based agents: Sales agent, Service agent, Finance agent, Security Copilot; in-product Copilots for Dynamics 365, Power Apps, etc. Copilot Studio prebuilt agent config determines orchestration method when you create an agent from one.
- Sales Agent example: lead management, turn contacts into leads in Dynamics or Salesforce, meetings, outreach.
- Dynamics 365 AI page: agents/Copilot across Sales, Customer Service, Finance, Supply Chain, Business Central, Field Service, Customer Insights, Commerce; ERP MCP server; agent feed.
Sources:
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/strategy
- https://learn.microsoft.com/en-us/dynamics365/copilot/ai-get-started
- https://learn.microsoft.com/en-us/plugins/agents-overview

## 1.2.5 Rules and constraints
- Copilot Studio standard harness quotas: 8,000 RPM messages per Dataverse env; generative AI messages 50 RPM/1,000 RPH (1-10 prepaid packs) up to 100 RPM/2,000 RPH (51-150), +1 RPM/+20 RPH per extra 10 packs; trial/dev 10 RPM/200 RPH; PAYG 100 RPM/2,000 RPH.
- Limits: 500 knowledge sources/agent; 512 MB file upload; 500 files; 100 skills; 1,000 topics; 200 trigger phrases/topic; connector payload 5 MB (450 KB GCC); 5-minute model response stream timeout; max 25 SharePoint URLs under generative orchestration.
- Moderation level configured at agent / topic / prompt (topic overrides agent); admin can disable generative orchestration in an environment.
- Foundry: responsible for choosing model, reviewing model cards, applying Content Safety; models sold by Azure vs partner/community; unified RBAC, networking, policy; Foundry roles renamed (Foundry User, Owner, Account Owner, Project Manager).
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-quotas
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-source-settings
- https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview
- https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry

## 1.2.6 Generative AI + knowledge in Copilot Studio
- Knowledge sources: public website (Bing; 25 sites generative, 4 classic), documents (Dataverse), SharePoint (25 URLs gen / 4 classic; user Entra auth), Dataverse (2 sources x 15 tables classic), enterprise connectors (Microsoft Search indexed; user auth).
- Generative orchestration: selects topics/tools/knowledge/agents by descriptions; slot-filling; default for new agents. Classic: trigger phrases; knowledge only as fallback (Conversational boosting topic) or generative answers node.
- >25 knowledge sources -> filtering; uploaded files excluded from that count. Custom data and Bing Custom Search not supported as agent-level knowledge under generative orchestration -> use generative answers node (Classic data).
- Allow ungrounded responses setting (needs generative orchestration); off blocks turns with no knowledge/tool -> fallback topic; web search setting; moderation Low..High; tenant graph grounding with semantic search (needs M365 Copilot license).
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-source-settings
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/understand-harnesses

## 1.2.8 / 1.2.10 Custom models, SLMs
- Foundry capability map: fine-tuning when prompting and retrieval can't reach quality; if gap is missing context use retrieval (Foundry IQ). Foundry Models catalog: 10,000+ models incl. SLMs, domain/industry models; compare models on own data.
- Fine-tuning (SFT): JSONL chat-format training and validation files, keep test data out of training; Foundry User role to train, Foundry Owner to deploy; hyperparameters batch size, learning rate multiplier, epochs (more epochs -> overfit risk).
- CAF maturity: fine-tuning is L2; training/running small model on VMs L3; large training L4. Azure ML to train ML with own data; Fabric if already there.
- Custom engine agents can use SLM, fine-tuned or industry models.
- Thin coverage: dedicated SLM guidance limited; rely on catalog facts.
Sources:
- https://learn.microsoft.com/en-us/azure/foundry/concepts/capabilities
- https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview
- https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/fine-tuning
- https://learn.microsoft.com/en-us/plugins/agents-overview

## 1.2.9 / 1.2.11 Prompt library & engineering
- Prompt components: instructions, primary content, examples, cues, supporting content; roles system/user/assistant; techniques (clear instructions, examples) not recommended as-is for reasoning models (gpt-5, o-series); each model behaves differently -> test.
- System message components: role/task, audience/tone, scope/boundaries, safety guidelines, tools/data. Treat as testable artifact: scenario, risks, boundary behavior, test set (benign + adversarial), evaluate/iterate. Safety system message is one layer with content filters, grounding.
- Copilot Studio: descriptions of tools/topics/agents drive selection; instructions design.
- Prompt library: Learn coverage thin; derive governance from CoE "reusable assets" (templates, shared repository) and system-message testing guidance.
Sources:
- https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering
- https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/system-message
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/center-of-excellence
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions

## 1.2.12 AI CoE
- Build team: exec sponsorship (steering committee), leader, multidisciplinary team (business leaders, data scientists, ML engineers, governance, security, AI ops), placement (integrate into existing Cloud CoE; standalone only if needed), operating model (centralized early -> advisory as mature).
- Responsibilities: define AI strategy (use AI decision tree, RAI policies), develop skills, lead pilots/PoCs, define/enforce standards, intake & prioritization workflows, reusable assets (templates, repos, checklists), measure/report outcomes (KPIs), manage AI services (optional).
- Evolve: watch approval delays/bottlenecks; embed delivery into platform teams; become advisory.
Sources:
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/center-of-excellence
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/responsible-ai-policies

## 1.2.13 Multiple Dynamics 365 apps
- Sales/Customer Service/Customer Insights are model-driven apps on Dataverse -> inherit Copilot/AI of model-driven apps (Copilot, agent feed, form fill assist, find data, visualize, row summary, timeline highlights). Some features need enabling.
- Finance & operations apps share Copilot (ERP apps agent, generative help and guidance, chat with F&O data, workflow history summary, feedback, Immersive Home, ERP MCP server for agents).
- "Use any D365 app alone or connect to unify teams." Agent feed gives a central activity feed for human-agent collaboration; Power Apps MCP server.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/copilot/ai-get-started
