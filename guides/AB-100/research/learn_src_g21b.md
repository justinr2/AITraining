# Research notes g21b (objectives 2.1.9 – 2.1.16) — paraphrased from public Microsoft Learn

## 2.1.9 Code-first generative pages and agent feed
- Generative pages: AI-built React/TypeScript pages in **model-driven apps only** (not canvas). Describe the page; data from Dataverse tables (up to 6 linked in the in-browser designer), Power Platform connectors (preview), Dataverse custom APIs (preview).
- Two authoring paths: (1) recommended — AI code-generation tools (GitHub Copilot CLI, Claude Code) with the `model-apps` plugin from power-platform-skills; local IDE, npm/IntelliSense, worldwide public clouds, multiple pages + supporting tables per run, deploys via PAC CLI generative-page commands; needs Node.js 18+, PAC CLI authenticated to the environment, general-purpose/advanced reasoning model. (2) in-browser at make.powerapps.com (Add page > Generative page > Describe a page); environment must be in US, Great Britain, Australia or Singapore; optional GitHub account connection for extra models (preview, consumes GitHub AI credits).
- In-browser build flow: thought streaming → code generation → transpilation → final rendering; Code tab lets you edit code, Compare iterations, accessibility assistant w/ Auto fix; Save and Publish. Maker remains responsible for validating generated code.
- Pages accept input parameters `recordId`, `entityName`, `data`; can be embedded on a form (publish page that accepts recordId, then Components > Display in form designer). Custom API for explicit server-side logic (global and table-bound actions/functions); plug-ins that fire on row create/update/delete already run on dataApi operations. Application Insights telemetry export (preview) for page loads, exceptions, dataApi dependencies, navigation.
- Agent feed: surfaces agent-generated actionable tasks in model-driven apps for human supervision (preview). Since May 1 2026 only agents that use the **Power Apps MCP server** create feed tasks; autonomous agents built in Copilot Studio (tool "Power Apps MCP Server", maker-provided credentials, trigger e.g. Dataverse row change). Tools: `request_assistance` and `invoke_data_entry` → "Needs attention"; `log_for_review` → "Completed" (passive supervision). Actions: Complete, Accept and complete, Dismiss. 20 tasks per section lazy load. Insights panel. Access limited by default to System Administrator and System Customizer; grant org-level read/write on agenthubgoal, agenthubinsight, agenthubmetric, agenttask, bot to others. All users with Agent Task table access see items → do not target tasks at specific users. Limits: model-driven only (not canvas/vibe), apps with another left pane (e.g., Customer Service workspace) unsupported, MCP server only via Copilot Studio, English only. Two agent types in model-driven apps: autonomous agents and app assistant agents (custom topics/knowledge).
Sources:
- https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/generative-pages
- https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/generative-page-external-tools
- https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/add-agents-to-app
- https://learn.microsoft.com/en-us/power-apps/user/supervise-agents-with-agent-feed

## 2.1.10 Topics incl. fallback
- Topic = portion of conversation made of nodes (Message, Question, Adaptive Card, Condition, Variable management, Topic management, Tool, Advanced incl. generative answers/HTTP/events). Node names up to 500 chars.
- System topics auto-added; can't create or delete, can turn off; can edit. Conversation Start, Conversational boosting (generative answers when no topic match), End of Conversation, Escalate, Fallback (no topic match, asks to retry), Multiple Topics Matched ("did you mean"), On Error (user errors only; shows error code, conversation ID, timestamp), Reset Conversation (clears variables, uses latest published version; doesn't clear history by default), Sign in.
- Teams-plan classic bots: Greeting, Thank you, Goodbye, Start over, etc.
- Classic orchestration: trigger phrases (5–10 per topic, <10 words, avoid single words, vary structure, entity normalization). Generative: topic descriptions.
- Best practices: bite-size reusable topics (redirects, inputs/outputs), avoid overlap (frequent "did you mean" = overlap), disambiguation topic, use entities to reduce topic count; with generative orchestration return outputs rather than messages. Topics can also be triggered by events. Copilot can author topics from description (creates Message, Question, Condition nodes only).
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-system-topics
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-create-edit-topics
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/trigger-phrases-best-practices
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/topic-authoring-best-practices
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/nlu-authoring

## 2.1.11 Data processing for AI models and grounding
- Knowledge sources ground responses: public websites (Bing; 25 sites generative / 4 classic), documents in Dataverse, SharePoint (25 URLs / 4), Dataverse tables (generative unlimited; classic 2 sources × 15 tables), enterprise connectors via Microsoft Search (unlimited / 2). User-auth sources (SharePoint, Dataverse, connectors) return only content the signed-in user can access. Classic orchestration limits table (Azure OpenAI 5, Bing Custom Search 2, custom data 3, uploaded files unlimited). >25 sources → generative orchestration filters by descriptions; uploaded files don't count. Custom data/Bing Custom Search only inside generative answers node (Classic data). Citations can't be inputs to other tools.
- Uploaded/OneDrive/SharePoint files and Salesforce/ServiceNow/Confluence/Zendesk KB articles are ingested to Dataverse, chunked, semantic indexed with vector embeddings; live permission check at query time; scheduled sync refreshes; SharePoint via search indexing (delay for new items); no SharePoint Pages.
- Dataverse tables as knowledge: requires Dataverse search enabled; Authenticate with Microsoft required; up to 15 tables per source; add synonyms and glossary terms (acronyms, custom fields, complex filters); changes up to ~15 min to apply; describe numeric/code columns. Multiline text and file columns preview.
- Knowledge settings: allow ungrounded responses, web search, moderation, tenant graph grounding w/ semantic search, official sources.
- WAF intelligent app guidance: data sources reliable/accessible, silos (spreadsheets), RAG-optimized (clean/structured data, embeddings/indexes), privacy (GDPR/HIPAA), bias.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-unstructured-data
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-dataverse

## 2.1.12 AI components in a Power Apps canvas app
- AI Builder models (prebuilt/custom) added via Data > Add data > AI models, called with Power Fx `'Model name'.Predict(...)`; requires environment with Dataverse database + AI Builder license (trial/paid); re-add the model after moving app to a new environment; best practice: trigger from OnSelect button not OnChange, store result in variable (credits).
- AI Builder custom prompts (prompt builder) used as Power Fx function: Add data > your prompt, `'Prompt name'.Predict(input)`, response in `.text`; prompts run on GPT-4o / 4o mini via Azure OpenAI; region limited; usage limits/throttling; human review option.
- Copilot control for canvas apps (preview) — from Feb 2, 2026 can't be added to new apps; Microsoft Copilot in canvas apps (preview) is the recommended natural-language path: read-only data insights over Dataverse/SharePoint, can use any agent via @mention/nav; changes require an agent.
- Copilot in Power Apps builds apps/data models from natural language.
Sources:
- https://learn.microsoft.com/en-us/ai-builder/powerfx-in-powerapps
- https://learn.microsoft.com/en-us/ai-builder/use-a-custom-prompt-in-app
- https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/add-ai-copilot
- https://learn.microsoft.com/en-us/power-apps/user/use-microsoft-365-copilot-canvas-apps

## 2.1.13 Power Platform Well-Architected for intelligent app workloads
- Five pillars: Reliability, Security, Operational Excellence, Performance Efficiency, Experience Optimization. Workload = resources, data, infra, processes delivering business outcomes; workload team + central teams (CoE, platform, security). Assessment tool exists.
- Intelligent application workload = Power Platform apps integrating generative AI. Guidance themes: inventory data sources/silos and integration points; transparency that users interact with AI; encryption, access controls, audits, GDPR/HIPAA; bias testing; observability (monitoring/logging/alerting); scalability for fluctuating demand; validate volumes of conversations (licensing, Dataverse storage for transcripts); RAG optimization (clean data, embeddings/indexes, feedback); effective prompts; conversation design with fallback for topics gen AI can't handle; collect user feedback; load-test external integrations (Power Automate, HTTP); error handling/recovery. (Original page now redirects into Copilot Studio guidance: Plan/Implement/Adopt/Manage/Improve.)
Sources:
- https://learn.microsoft.com/en-us/power-platform/well-architected/
- https://learn.microsoft.com/en-us/power-platform/well-architected/workloads
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/architecture-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/overview

## 2.1.14 Standard NLP vs CLU vs generative orchestration
- Generative orchestration (default for new agents): LLM chooses topics (by description), tools, knowledge, child/connected agents; multi-intent; auto asks for missing inputs; unified answer. Limits: five messages per topic/action chain, 128 topics/actions per orchestration. Admin can disable per environment → classic only. Prebuilt agent config determines mode. Toggle in Settings > Generative AI > Orchestration.
- Classic orchestration: trigger phrases + NLU; single intent per query; tools only from topics; knowledge as fallback (Conversational boosting).
- Built-in NLU (fallback default, can't be extended; closed-list/regex custom entities); NLU+ for high accuracy large enterprise apps with many topics/entities/training samples; voice agents use NLU+ data to tune speech recognition.
- Azure CLU: Azure AI Language feature; needs classic orchestration; prerequisites: trained CLU model with intents for all system topics + custom topics, key + prediction URL, project and deployment names, language connector with maker-provided credentials, CLU region equivalent to Copilot Studio region; Settings > Language understanding > Utilize prebuilt Azure NLU; adds "Analyze Text" system topic; map intent names (case-sensitive) to topics as External intent; entities registered as external; OnRecognize trigger; System.Recognizer.IntentOptions / ExtractedEntities; extra Azure costs; keep intents/topics in sync; better for non-English, industry vocabulary, complex entity extraction.
- Harnesses: standard (rule-based topics, agent flows), Microsoft Copilot harness (reasoning, workflows, Copilot Credits), Customer Conversation harness (voice/chat customer facing). Generative orchestration, classic and CLU apply to standard harness.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/language-understanding
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-clu-get-started
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-clu-integration
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview

## 2.1.15 Agents and workflows with Copilot Studio
- Harness model: Microsoft Copilot harness (reasoning, skills, memory, workflows, Copilot Credits), Customer Conversation harness, standard harness (topics, agent flows).
- Agent flows (standard harness): deterministic, trigger + ≥1 action; actions: AI capabilities (generate text, process documents, run a prompt, call agent), human in the loop, built-in tools, connectors; live in solutions (drafts, versioning, export); "When an agent calls the flow" trigger lets an agent use it as tool; consume Copilot Studio capacity per action (topic run = 1 Classic answer + actions; generative = 1 Autonomous action + actions); no credits → new runs blocked; test runs free; convert Power Automate cloud flow in a solution to agent flow (one-way, billing changes).
- Workflows (Microsoft Copilot harness): predefined path with AI nodes (classification, inline agents, published agents, Microsoft Copilot), functions, flow control, human input (review request, approvals), triggers (schedule, connector event, HTTP, manual). AI prompts not available as workflow building blocks — use inline agent.
- Decision: workflow when path predictable/approvals/compliance/cost predictability/traceability; agent when next step unknown until info gathered; combine (agent calls workflow as tool, workflow calls agent for judgment). Mapping: event-triggered autonomous agent → workflow; agent flow → workflow called as tool; prompt node → inline agent; cloud flow stays unless needed.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/ai-powered-automation
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/workflows-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview

## 2.1.16 Prompt actions in Copilot Studio
- Custom prompts (prompt builder) configure instructions for an Azure OpenAI / Foundry model; standard harness. Add at agent level (Agent > Tools > New tool > Prompt; reusable in any agent/topic), topic level (Add node > Add a tool > New prompt), or agent flow ("Run a prompt" under AI capabilities).
- Editor: write manually, Copilot-generated instructions, or prompt library template; configure model, temperature, knowledge retrieval, include links, code interpreter, reasoning; inputs (text, image/document) via "/" or Add content; knowledge from Dataverse tables; output format; sample data + Test. Anonymous (no-auth) agents can't use Dataverse tables as knowledge in a prompt.
- Prompt = instruction + context; best practices: specific, examples, simple, brief, give a way out, test/refine. Region limited, usage limits. Same prompts accessible via AI hub in Power Apps/Power Automate. Workflows (Copilot harness) don't offer AI prompts — use inline agents.
Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/nlu-prompt-node
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/create-custom-prompt
- https://learn.microsoft.com/en-us/ai-builder/use-a-custom-prompt-in-app
