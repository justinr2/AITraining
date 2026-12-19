# Research notes g21a — objectives 2.1.1–2.1.8 (paraphrased from public Microsoft Learn)

## 2.1.1 Business terms for Copilot in Dynamics 365 customer experience & service
- Copilot in D365 Sales: customize in Copilot Studio (Agents > Copilot in Dynamics 365 Sales; may display as "Sales Copilot Power Virtual Agents Bot"). Needs Copilot Studio Author role. Glossary maps business terms to table columns; synonyms add alternate names for columns. Example: "opportunity revenue" synonym for custom revenue column on opportunity. Path: Knowledge > SalesSpecificQnA > Glossary / Synonyms > Publish.
- Custom topics are billed per Copilot Studio credits consumed. Use a solution to move customizations across environments. SalesSparks topic = prompt guide.
- Sales agent in M365 Copilot: accesses D365 tables that have synonyms in Copilot Studio; if none, a default table list (lead, product, opportunity, account, contact, quote, etc.). Synonyms entered comma-separated + description, Save. Dataverse search is used to query CRM data (index storage impact). Tables must be in scope; semantic model via Work IQ.
- Customer Service: vocabulary = glossary terms + column synonyms bound to the CustomerServiceQnA skill; synonyms only for tables already in QnA scope; editing requires maker customize privilege; unmanaged (own) entries editable; MCP tools manage_service_vocabulary / get_service_glossary_synonyms.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/sales/extend-copilot-chat
- https://learn.microsoft.com/en-us/microsoft-sales-copilot/set-up-sales-chat
- https://learn.microsoft.com/en-us/dynamics365/developer/reference/mcp-tools/manage_service_vocabulary
- https://learn.microsoft.com/en-us/dynamics365/developer/reference/mcp-tools/get_service_glossary_synonyms

## 2.1.2 Customize Copilot in D365 customer experience & service
- Customer Service: extend Copilot with Copilot Studio (preview): needs System Administrator or Customer Service admin role, Copilot Studio license, Copilot enabled. Enable in Copilot Service admin center > Productivity > Copilot settings > Manage > Agent within Copilot > Customer Support > Settings > Extend agent tab > "Extend agent with Copilot Studio".
- Flow: if enabled, request + context go to Copilot Studio agent ("Customer Service Copilot Bot"); confident answer shown; else fall back to configured knowledge sources. Rephrase/summarize/translate take priority.
- Default context: current record, user role, session metadata; custom context = entity + data field + description (description guides orchestrator).
- Extensibility types: knowledge, tools (connectors, MCP), agents, topics. Limits: can't change agent model, instructions, topics prefixed msdyn_, OAuth custom connectors; not in GCC-M/H. Existing plugins keep working.
- Sales: topics, prompt guide (SalesSparks), glossary/synonyms. Model-driven apps: each standalone model-driven app has own agent; "Configure in Copilot Studio"; publish after change; standalone apps without both lead+opportunity.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/extend-copilot-with-copilot-studio
- https://learn.microsoft.com/en-us/dynamics365/sales/extend-copilot-chat
- https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/customize-copilot-chat

## 2.1.3 Connectors for Copilot in Dynamics 365 Sales
- Custom connector (Power Platform) -> create connector action in Copilot Studio -> Sales admin enables it -> optional certification to make available to all Sales users. Must use environment with Dynamics 365 apps (default env unsupported). Auth: OAuth 2.0 with Microsoft Entra ID; set "Enable on-behalf-of login" true for auto-creating connections. Actions can take up to 7 days to ingest; users re-sign-in to speed. Enabling an action for Sales may permit data flow even if connector blocked for M365 directly; third-party terms.
- Sales agent: extend with custom tools & knowledge from ONE custom declarative agent (API plugin / MCP), copied as snapshot (no auto-update), combined size ≤150 KB, assign users/groups, up to 24 h to propagate; built-in tools can't be removed; manage in M365 admin center > Agents > All agents > Sales > Custom tools & knowledge. Business skills in Dataverse via Dataverse MCP server.
- Sales agent licensing: M365 Copilot + D365 Sales/Salesforce = CRM + Graph grounding; D365 Sales Enterprise/Premium w/o M365 Copilot = CRM data only. Supports D365 Sales and Salesforce.
Sources:
- https://learn.microsoft.com/en-us/microsoft-sales-copilot/custom-connector-action
- https://learn.microsoft.com/en-us/microsoft-sales-copilot/extend-sales-chat-custom-tools
- https://learn.microsoft.com/en-us/microsoft-sales-copilot/set-up-sales-chat
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/extend-agent-capabilities (connectors let tools/knowledge reach enterprise systems; prebuilt or custom)

## 2.1.4 Agents integrated with Dynamics 365 Contact Center channels
- Build/govern agents in Copilot Studio; create in Copilot Service admin center or Copilot Studio; reuse across channels without channel-specific code. Real-time voice agents (barge-in, multilingual switching, DTMF fallback), IVR, contextual transfer with full transcript, routing rules, supervisor dashboard, historical metrics (resolution/escalation rate etc.).
- Roles: CCI Admin; Omnichannel administrator. Consumption-based Copilot credits. Classic orchestration (topics/trigger phrases) vs generative; NLU vs NLU+ (NLU+ processes inside Dynamics 365). Voice agents created in Copilot Service admin center work only with enhanced voice workstreams. In voice, must configure explicit end-of-conversation (CloseOmnichannelConversation=true).
- Handoff (standard harness): Channels > Dynamics 365 Customer Service (customer engagement hub) > Connect; roles OC_Admin + Agent Author; Copilot Studio license + Chat add-in; agent and D365 CS in same environment; agent name < 30 chars; use the embed code from D365 chat widget (Copilot Studio embed code breaks handoff); agent is an application user, unique Application ID; escalation topic needed; full history + variables shared.
- Prebuilt Contact Center agents: Customer Assist Agent, Quality Assurance Agent, Service Operations Agent.
Sources:
- https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-bot-virtual-agent
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-hand-off-omnichannel
- https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-contact-center-agents

## 2.1.5 Task agents / 2.1.6 Autonomous agents / 2.1.7 Prompt and response agents
- Copilot Studio harnesses: Microsoft Copilot harness (reasoning-heavy multistep, files, skills, memory, sandbox, Copilot Credits); Customer Conversation harness (voice/chat, primary + sub-agents, escalation); standard harness (rule-based topics, predictable). Agents can call workflows, connectors, REST APIs, MCP servers, other agents.
- Tool types: prebuilt connector, custom connector, agent flow, prompt (single-turn), REST API, MCP, computer use. Generative orchestration chooses tools/topics/knowledge/agents by name+description; classic uses trigger phrases and topic-only tool calls. Generative orchestration default for new agents. Tools in an agent vs plugin (plugin managed in M365 admin center).
- Event triggers: act autonomously on events; require generative orchestration; trigger payload (JSON/plain text) + instructions; author (maker) credentials only; billed as a message per payload (Copilot Credits); recurrence trigger cost; solution-aware cloud flow sharing must be on; admins can block triggers via data policies; keep < 15 consecutive actions/topics; test triggers before publishing; configure maker authentication so autonomous actions don't wait for user input.
- M365 agent design: declarative agents (use Copilot orchestrator/models; knowledge + actions; no hosting) vs custom engine agents (own orchestration/models; extra hosting; autonomy).
- Taxonomy (prompt-and-response vs task vs autonomous) is an industry/Microsoft framing: respond to input; execute defined actions/workflows; operate toward goals with triggers & human escalation. Applied via the mechanisms above.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-trigger-event
- https://learn.microsoft.com/en-us/agents/design-guidelines/intro-to-agents

## 2.1.8 Foundry Tools for a requirement
- Foundry Tools (formerly Azure AI services): Speech (STT, TTS, translation, speaker recognition), Translator (100+ languages), Language (NLU), Content Understanding (multimodal docs/image/audio/video), Document Intelligence, Vision, Foundry IQ (Azure AI Search), Content Safety, Custom Vision, Immersive Reader. Retired/no new use: Anomaly Detector, Content Moderator, LUIS, Metrics Advisor, Personalizer, QnA Maker.
- Billing by transactions per pricing tier (TPS limits); F0 free SKU. Access via REST/SDK; containers for on-prem/compliance for many services; CI/CD for Custom Speech.
- Doc processing decision: DI prebuilt (invoice, receipt, ID, tax; structured, low latency, confidence); DI custom models (labeled, as few as 5 samples); CU custom analyzer (zero-shot, no labels, unstructured, inferred fields); CU prebuilt-read/layout for OCR/layout; CU for multimodal & RAG prep; DI containers for on-prem/air-gapped (only option); build-your-own with Foundry models when full control needed (no built-in confidence scores/grounding).
Sources:
- https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services
- https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/choosing-right-ai-tool
