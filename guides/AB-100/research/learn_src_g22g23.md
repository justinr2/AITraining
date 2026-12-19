# Learn source notes — objectives 2.2.1–2.3.7 (paraphrased, public Microsoft Learn only)

## 2.2.1 Custom models in Microsoft Foundry
- Training (fine-tuning) adjusts weights of a pretrained model with task data; helps accuracy, lower prompt overhead, style/format, tool-use, specializing a smaller model. Benefits not guaranteed - compare with a baseline on held-out data; adds training + hosting cost; does not replace retrieval for current info or app-level safety.
- Two approaches: Managed Training (submit data+settings; Foundry runs job; recommended for beginners) and Programmed Training (preview, Python loop, requires access approval).
- Methods: SFT (prompt/response pairs), DPO (preferred vs rejected), RFT (grader scores responses); distillation via teacher-generated SFT data.
- Classic doc: serverless (consumption pricing, no GPU quota, OpenAI models, fewer hyperparameters) vs managed compute (own VMs/quota, wider model range via Azure ML, no OpenAI models). Start with GPT-4.1 for complex skills, GPT-4.1-mini for focused tasks/distillation.
- Open-source (Hugging Face collection) models deploy on managed compute; deployment types Global Managed Compute vs Data Zone Managed Compute (US/EU); deployment template + model instances size the capacity; deployment name is what apps pass as `model`.
- Bring your own weights (preview): upload a full-weight checkpoint you fine-tuned from a catalog model, register against base model, deploy with base model's templates on managed compute; same endpoint/auth/scaling/monitoring.
Sources:
- https://learn.microsoft.com/en-us/azure/foundry/fine-tuning/overview
- https://learn.microsoft.com/en-us/azure/foundry-classic/concepts/fine-tuning-overview
- https://learn.microsoft.com/en-us/azure/foundry/how-to/deploy-models-managed
- https://learn.microsoft.com/en-us/azure/foundry/how-to/deploy-custom-weights-managed-compute

## 2.2.2 Agents in Microsoft Copilot (Microsoft 365 Copilot)
- Two approaches: declarative agents (your instructions + knowledge + actions on Copilot's orchestrator and models; no hosting; low-code via Agent Builder; run in M365 Copilot and apps like Teams, Word, Excel, Outlook) vs custom engine agents (bring own orchestrator and models; full control).
- Declarative agent defined by identity/behavior, knowledge, capabilities (actions, skills, connectors, MCP), distribution metadata. Choose when a dedicated, named conversational experience is needed; don't build if an existing approved agent/plugin suffices.
- Plugin = installable package of skills, tools (Copilot connectors, remote MCP), and agents (declarative). Manifests: app manifest, declarative agent manifest, API/MCP plugin manifest.
- Agent Builder: natural-language declarative agent creation from microsoft365.com/chat, office.com/chat, Teams desktop/web; knowledge from SharePoint and Copilot connectors; can't author actions integrating external services -> copy agent to Copilot Studio for low-code actions/connectors/workflows; no Customer Managed Keys; not usable in Teams group or 1:1 chats; doesn't consume tenant Dataverse storage; needs *.api.powerplatform.com.
- Tools in a Copilot Studio agent vs plugin: agent tools run under that agent's orchestration, managed by makers; plugin surfaces capability in Copilot experiences, managed by admins in M365 admin center.
- Governance: Agent Registry / Tools Registry in M365 admin center; Agent 365.
Sources:
- https://learn.microsoft.com/en-us/plugins/agents-overview
- https://learn.microsoft.com/en-us/plugins/overview-declarative-agent
- https://learn.microsoft.com/en-us/plugins/overview
- https://learn.microsoft.com/en-us/plugins/agent-builder
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent

## 2.2.3 Agent extensibility in Copilot Studio
- Harnesses: Microsoft Copilot harness (reasoning-heavy, multi-step, files, skills, memory, sandbox, Copilot Credits), Customer Conversation harness (voice/chat customer-facing, multi-agent, escalation), standard harness (rule-based topics, agent flows).
- Generative orchestration (default for new agents) picks topics, tools, knowledge, child/connected agents by name+description; classic orchestration triggers topics by trigger phrases; tools only callable from topics in classic. Admin can disable generative orchestration in an environment.
- Tool types: prebuilt connector, custom connector (must be viewable/shared), agent flow, prompt, REST API, MCP, computer use. Also Azure Bot Service skills, client tools. Power Platform data policies (DLP) control which connectors makers can add.
- Add other agents: child agents (lightweight, same agent), connected Copilot Studio agents, A2A agents, Foundry agents (preview), Fabric data agents (preview), M365 Agents SDK agents (preview). Child agents for single use case/small team/no separate settings. Split to connected agents when >~30-40 choices degrade routing, separate teams, own model, own ALM, reuse.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents

## 2.2.4 MCP in Copilot Studio
- MCP exposes resources (file-like data), tools (callable functions), prompts; Copilot Studio supports tools and resources. Tool/resource names, descriptions, inputs, outputs come from server and update dynamically.
- Requires generative orchestration. Trust: only connect trusted servers; review exposed tools, confirm operator, control changes (tool descriptions can influence behavior).
- Connect via MCP onboarding wizard (Tools > Add a tool > New tool > Model Context Protocol; name, description, URL; description used by orchestrator) or custom connector via Power Apps. Transport: Streamable only; SSE unsupported after Aug 2025. Auth: None, API key (header or query), OAuth 2.0 (dynamic discovery, dynamic, manual).
- Register BYO MCP server with Agent 365 (preview) via CLI; admin approves in M365 admin center; may take up to 30 minutes to appear.
- Create new MCP server; optional publish MCP connector for cross-tenant.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent

## 2.2.5 Computer use
- Tool letting agent operate websites/desktop apps via GUI (virtual mouse/keyboard) on Windows machine; for systems with no API; Computer-Using Agent (vision + reasoning) adapts to UI changes; needs generative orchestration; not coauthoring-compatible connection.
- Config: Name, Description, Model, Instructions; optional Inputs, Machine, Connection, Credentials (maker-provided default - suitable for autonomous; end user credentials), Human supervision, Stored credentials (Power Platform internal storage or Azure Key Vault; PowerPlatform resource provider registered), Access control (allow-list URLs/apps; only blocks acting, not opening), Enforce HTTPS.
- Where it runs: hosted browser (preview, Windows 365 for Agents, Microsoft-managed, not Entra joined, not for production), Cloud PC pool (preview, Entra joined + Intune enrolled, autoscale), bring-your-own machine (Power Automate for desktop >= 2.61.132.25266, machine registered, computer use turned on in machine settings; dedicate machine).
- Human supervision: escalates via Outlook email/inline card; request expires (run stops) on timeout; probabilistic - not a fail-safe. Prompt injection risk from screenshots/web pages: use trusted, isolated environments.
- Models: OpenAI CUA, Claude Sonnet 4.5 etc.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-where-computer-use-runs
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/human-supervision-computer-use

## 2.2.6 Agent behaviors: reasoning and voice mode
- Deep reasoning (preview): needs generative orchestration + Settings > Deep reasoning on; Azure OpenAI o3 in US and EU (excl UK); no data residency commitments in preview; agent decides when, or put keyword "reason" in instructions for a step; slower, more accurate; consumes Copilot Credits; reasoning text may show in chat; multiple reason steps slow responses.
- Voice (IVR): basic voice agents (topics + classic orchestration, NLU, deterministic) vs real-time voice agents (generative orchestration, speech-to-speech low latency, barge-in, VAD, DTMF, PSTN/SIP). Phone number via Azure Communication Services; integrate with Dynamics 365 Contact Center; Settings > Voice > Enable voice; prerequisites include Contact Center, omnichannel admin role, maker role. Models GPT-Realtime / GPT-Realtime-Mini (preview) / GPT-5-Chat (preview) text-LLM voice (speech->text->LLM->TTS, custom neural voice); data processing regional notes.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-reasoning-models
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-realtime-voice-agents

## 2.2.7 Agents in Microsoft 365 incl. Teams and SharePoint
- Agent Builder runs in Teams client and M365 Copilot app; SharePoint files/sites as knowledge; permissions of the user respected; sharing to security groups auto-shares only with specific groups not everyone; Agent Builder agents not in Teams group/1:1 chats; Copilot Studio agents publish to Teams. Declarative agents run in Teams, Word, Excel, Outlook, SharePoint. Copilot-based SharePoint Admin agent is governance agent. Agent registry/admin controls.
- Solution design optimization: reuse approved agents, build only for gaps; choose declarative vs custom engine; ground in curated knowledge.
Sources:
- https://learn.microsoft.com/en-us/plugins/agent-builder
- https://learn.microsoft.com/en-us/plugins/overview-declarative-agent
- https://learn.microsoft.com/en-us/plugins/agents-overview
- https://learn.microsoft.com/en-us/sharepoint/content-governance-agent

## 2.3.1 AI features in D365 Finance / Supply Chain
- Copilot capabilities need Power Platform Integration enabled in LCS (dual-write not required); Dataverse env linked; apps/solutions installed; tenant setting "Publish Copilots with AI features" must be enabled; Finance needs 10.0.38+ for Copilot in Finance.
- Agent management: autonomous agents; prerequisites Immersive Home feature, version 10.0.44+, linked Dataverse env, msdyn_fnocopilot solution (>=1.0.03021.3), Copilot feature flag in PPAC, billing plan with Copilot Studio credits assigned to env; Agents page Library/Manage tabs; Agent activity page stored in msdyn_erpagentactivity, 90-day default retention via system job; billed per deployed agent; credit exhaustion may deactivate agents; no extensibility in current version.
- Agent deployment wizard in Copilot Hub (PPAC): checks prerequisites (Copilot enabled, generative AI setup, message consumption, DLP, advanced connector policies, virtual entities refresh), sets up dedicated agent identity; deploys Supplier Communications agent, Account Reconciliation agent, Expense, Time, Approvals agents.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/copilot/agent-mgmt
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/agent-deployment
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/enable-copilot
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/enable-copilot-in-finance

## 2.3.2 AI features in D365 customer experience and service
- Customer Service Copilot: ask question, compose email, summarize case/conversation; two admin centers: PPAC (Enable AI-powered Copilot features per environment; cross-region data movement; data sharing) and Copilot Service admin center (opt in/out; experience profiles; Copilot experiences; agents like Service Agent, Customer Intent Agent for next best actions; transcript recording). prvIntelligenceUsage privilege needed for case summary. Opt out erases training data. Summarize conversations only in Copilot Service workspace. Custom apps need PPAC enable too.
- Sales Qualification agent: modes Research-only vs Research and engage (upgrade one way only; cannot delete once configured); config steps: profile/company, selection criteria, email instructions, handoff (BANT), assignment rules, knowledge, connected skills, simulation.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-copilot-features
- https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-copilot-features
- https://learn.microsoft.com/en-us/dynamics365/sales/configure-sales-qualification-agent

## 2.3.3 Microsoft 365 agents for business scenarios
- Prebuilt agents from Microsoft (Researcher, Analyst, etc.; support.microsoft.com source only, so cited loosely); Agents bring D365 into Copilot (Sales agent, Service agent, Finance/ops agents). Agent Builder templates for scenarios (onboarding, coaching). Choose by scenario: M365 agents for knowledge work in Copilot; Copilot Studio for workflows/connectors/autonomy; custom engine for full control. Sales agent in M365 Copilot requires CRM (D365 Sales or Salesforce). Service agent for reps.
Sources:
- https://learn.microsoft.com/en-us/plugins/agent-builder
- https://learn.microsoft.com/en-us/plugins/agents-overview
- https://learn.microsoft.com/en-us/microsoft-sales-copilot/set-up-sales-chat
- https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-service-agent

## 2.3.4 Sales agent and Service agent in Microsoft Copilot
- Sales agent: conversational agent in M365 Copilot; CRM = D365 Sales or Salesforce. Licensing: M365 Copilot + CRM access -> CRM + Graph grounding (emails, meetings, Teams, people); D365 Sales Enterprise/Premium without M365 Copilot -> CRM data only. Prereqs: installed in Outlook and Teams, access to Sales agent admin settings, Sales Chat on in Access settings, connected to CRM, privileges/security role (msdyn_viva env for Salesforce). Step1 configure CRM entities (default list: Lead, Product, Opportunity, Account, Contact, Quote, Invoice, etc.; at least one required; all columns of added entities accessible; uses Dataverse search -> index storage). Step2 semantic model (Work IQ turned on). Step3 synonyms (Copilot Studio > Copilot in Dynamics 365 Sales > SalesSpecificQnA > Synonyms; Dynamics 365 only, not Salesforce; shared with Copilot in D365 Sales) and glossary terms (up to 15 min to apply). Home tab with recommended actions requires Sales Qualification and/or Opportunity agent.
- Service agent: extends Microsoft Copilot with customer service capabilities (cases, customer records, interactions); M365 admin installs/assigns Service app (auto-installed if Customer Service license); D365 admin adds Microsoft Copilot to Customer Service environment (model-driven app Copilot setup); separate tasks; tool availability depends on config and Dataverse security privileges; extend with Copilot Studio agents and MCP tools; knowledge from Dynamics 365 knowledge and SharePoint.
Sources:
- https://learn.microsoft.com/en-us/microsoft-sales-copilot/set-up-sales-chat
- https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-service-agent
- https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-service-agent

## 2.3.5 Power Platform AI features incl. AI hub
- AI Builder: prebuilt (no training; e.g., receipt, invoice, ID, business card, sentiment, language detection, key phrase, text translation, text recognition, entity extraction, category classification) vs custom (document processing, prediction, object detection, custom entity extraction/category classification). Many prebuilt models are not generative/LLM. Text generation (preview) prebuilt model is deprecated (use prompts). AI hub: Power Apps/Power Automate > More > AI hub > AI models. Use in Power Apps components and Power Fx; Power Automate actions. Credits via AI Builder credit management; admin preview toggle in PPAC.
- Copilot hub in Power Platform admin center for Dynamics 365 agent deployment.
Sources:
- https://learn.microsoft.com/en-us/ai-builder/overview
- https://learn.microsoft.com/en-us/ai-builder/model-types
- https://learn.microsoft.com/en-us/ai-builder/prebuilt-overview

## 2.3.6 F&O agent chats using additional knowledge sources
- Structured data as knowledge: virtual entities (mserp_ prefix) expose live F&O data in Dataverse; add in Copilot Studio Knowledge > Add knowledge > Dynamics 365 > pick table; publish; status Ready. Prereqs: Copilot for finance and operations apps enabled; virtual entities enabled and visible. Alternative: sync to Dataverse (dual-write) and add native table. Applies to Copilot for F&O in-app sidecar chat, custom agents, Microsoft Copilot via a declarative agent. Honors user's access to data. Preview feature.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/chat-with-fno-data
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/tutorial-agent-knowledge

## 2.3.7 Knowledge sources for in-app help/guidance (Finance, SCM)
- Help & guidance uses out-of-box conversational boosting topic with generative answers; default knowledge = published product documentation, respects user language. Add knowledge: Copilot Studio, Dataverse env tied to F&O, Agents > "Copilot for finance and operations apps" > Knowledge > Add knowledge > Upload files (PDF, RTF, Word...); wait for Ready; Test; Publish; new session needed. Other types (SharePoint etc.) require own topic. Virtual entities from F&O not supported as help knowledge. AI general knowledge toggle (off by default; may add incorrect content; used after custom knowledge exhausted). Unrelated knowledge may be presented as product functionality. Content limits by source type.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/extend-copilot-generative-help
