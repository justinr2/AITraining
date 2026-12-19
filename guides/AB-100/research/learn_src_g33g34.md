# Research notes — objectives 3.3.1–3.3.6, 3.4.1–3.4.8 (paraphrased from public Microsoft Learn)

## 3.3.1 ALM for data used in AI models and agents
- Agents change often; instructions, knowledge, tools, and model all change behavior; treat each as a release (Copilot Studio ALM guidance).
- Separate config from agent: environment variables for environment-specific settings (secret data type reads from Azure Key Vault), connection references for connections.
- Knowledge-source governance: admins choose which knowledge sources makers may add (uploads, SharePoint/OneDrive, public sites); apply same settings in every stage so a source blocked in prod does not break a tested agent.
- Knowledge sources/topics stored as Dataverse tables or separate resources may not be carried by agent export; add required objects to solution.
- Azure AI Search / Foundry IQ: indexes carry document-level security via ACL support or security-filter pattern (principal string field + search.in filter); app must apply filter on every query.
- Azure ML MLOps: reproducible pipelines for data prep/training, registered/versioned assets, lineage, data-drift alerts.
- Environment data: Dataverse dev/test/prod; test data separate per stage.

## 3.3.2 ALM for Copilot Studio agents, connectors, actions
- Agent created inside a Power Platform solution; custom solution needed to move between environments; preferred solution setting; solution explorer inherits user's security role; at least System Customizer needed for import/export.
- Min three environments dev/test/prod; production type for prod, sandbox for dev/test; Entra security group per environment; Managed Environments on test/prod.
- Golden rules: no customizing outside dev; work in solutions; custom publisher+prefix; export managed (unless dev); promote same artifact; automate.
- Import custom connectors BEFORE connection references and the agent solution. Connection references + environment variables.
- Not solution-aware (post-deploy config): App Insights, manual authentication, Direct Line/web channel security, deployed channels (Teams, Microsoft Copilot), sharing, connections bound by references.
- Export limits: topic/node comments not exported; icon/channel details may be missing; period in topic name blocks export; can't change unmanaged solution to managed then export (managed solutions can't be exported); use Add required objects.
- Pipelines in Power Platform: in-product CI/CD, admin-configured, prevalidation of target (dependencies, connections, env vars), approval-based delegated deployments, audit log; extensible with Power Automate / `pac pipeline`.
- Other CI/CD: Azure DevOps, GitHub Actions, Power Platform Build Tools; Dataverse Git integration; VS Code extension clone agent as YAML; Copilot Studio CLI (preview).
- Model lifecycle: can pin current model up to 30 days when default model upgrades; treat model change as release, run evaluations.
- Managed agents on Microsoft Copilot harness open read-only in target; upgrade to that harness creates new agent.
- Channel display name suffix (preview) distinguishes (TEST).
- Data policies (DLP) apply by environment; connectors same data group; groups Business/Non-business/Blocked.

## 3.3.3 ALM for Foundry Agent Service
- Agent types: prompt agents (config only), voice-based prompt agents, hosted agents (own container code). Agents are named, versioned assets; conversation/response runtime components.
- Publishing: version agents, stable endpoints, share via Teams/Microsoft Copilot/Entra Agent Registry. Toolboxes share curated tools through one managed MCP endpoint with versioning.
- CI/CD: GitHub Action microsoft/ai-agent-evals runs offline evaluation of agent-name:version, multi-agent pairwise statistical compare; azure/login with federated credentials (OIDC). Hosted agent CD: GitHub Actions + azd (azd provision/deploy, azd ai agent invoke smoke test), staging azd env.
- Agent identity & blueprint (Entra) provisioned per lifecycle; RBAC roles Foundry User, Foundry Agent Consumer etc.
- Model lifecycle: Preview (min 15-day notice), GA 6 or 12-month minimum, 60-day notice, retired = 410 Gone. Deployment types and order.
- Agent optimizer (preview).

## 3.3.4 ALM for custom AI models
- Azure ML MLOps: register/version models in registry, reproducible pipelines & environments, lineage, alerts for registration/deployment/data drift, CI/CD with Azure Pipelines/GitHub Actions.
- Foundry model lifecycle; fine-tuned models; Developer deployment type for evaluating fine-tuned models; managed compute for custom/open models doesn't use serverless deployment types.
- Validate with evaluations before promotion; keep prior version for rollback.

## 3.3.5 ALM for AI in D365 finance and supply chain
- Copilot in F&O built from UX components, app code, and LLMs on Azure connected through Dataverse via Power Platform Integration (enabled in LCS). Sidecar features vs summary/content-gen features.
- Required Dataverse apps: Copilot for finance and operations apps; Copilot in Dynamics 365 Supply Chain Management; Copilot in Dynamics 365 Finance. Finance Copilot requires version 10.0.38 or later.
- Copilot and AI agents not supported in LCS-deployed developer environments. Tenant-level setting for deployment of Copilot bots in Dataverse enabled by default but can be disabled. Generative answers need Bing Search; cross-region data movement may be required; if not allowed, sidecar/summaries fail.
- Enable per environment (sandbox before production) — apply per environment, regional availability.

## 3.3.6 ALM for AI in D365 customer experience and service
- Customer Service Copilot: two admin centers — Power Platform admin center (enable AI-powered Copilot features per environment, cross-region movement, data sharing) and Copilot Service admin center (opt in, experiences, agents like Service Agent/Customer Intent Agent, translation/transcripts). Custom apps need PPAC enabling. Region/licensing prereqs.
- Agents built in Copilot Studio inside D365 follow solution ALM.

## 3.4.1 Security for agents
- Copilot Studio controls: data policies (auth, knowledge, connectors, HTTP, channels, App Insights, triggers), runtime protection status, security scan, run tools with user credentials, certificate user auth, CMK, Purview audit, Sentinel, environment routing, Agent 365 identity/Conditional Access, Entra network controls.
- Authenticate with Microsoft default; No authentication option; DLP can require authentication.
- Foundry: agent identity (Entra), blueprint, RBAC (Foundry User, Agent Consumer), key auth bypasses RBAC; content filters; VNet isolation.
- Agent 365: registry, Agent Map, risk signals Defender/Entra/Purview, block agent.

## 3.4.2 Governance for agents
- Agent 365 pillars: management, governance, security, business value; ownership, approval workflows, policy templates, access controls, Purview activity records.
- Power Platform: Managed Environments, data policies, environment routing, Copilot credit caps, Copilot Hub, usage visibility.
- Foundry: toolbox governance, Azure Policy, publishing via Entra Agent Registry.

## 3.4.3 Model security
- Entra auth over keys; RBAC roles; managed identity; customer-managed keys; private networking; guardrails (content filters) on deployments; deployment types (data zone). Model lifecycle: retirement. Prompt Shields.

## 3.4.4 Vulnerabilities & mitigations incl. prompt manipulation
- Prompt Shields: user prompt attacks (formerly jailbreak) — default on, scan at user input; document (indirect) attacks — off by default, must be enabled; for agents also tool response (preview). Spotlighting tags documents as lower trust (base64). Detected/filtered annotations.
- Mitigations: least privilege tools, user-credential tools, DLP, security scan for data exfiltration, Purview DLP, red teaming.

## 3.4.5 Responsible AI
- Microsoft Responsible AI Standard; four stages Identify, Measure, Mitigate, Operate; aligned to NIST AI RMF; red-teaming, impact assessment, guardrails, prompt engineering, Transparency Note.

## 3.4.6 Data residency/movement
- Copilot Studio geo data residency, EU Data Boundary (billing address EU/EFTA + all environments in EU region).
- Power Platform: Move data across regions checkbox per environment (not shown for US/government); Bing search in US; mapping table (Europe→EU Data Boundary; Brazil, Canada, Japan, Korea, South Africa, UAE→US; etc.); GA features on by default; doesn't train foundation models.
- Foundry deployment types: Global (any region), Data Zone (US/EU/APAC), Standard/Regional (geography). At rest stays in geography. Batch 50%.
- Connectors dataflows.

## 3.4.7 Access controls on grounding data & tuning
- Azure AI Search native ACL/document-level access or security filter pattern (principal string field, search.in; app responsible).
- Purview DSPM for AI: oversharing assessments (weekly top 100 SharePoint sites), DLP to block Copilot from summarizing labeled data, sensitivity labels.
- Foundry RBAC scopes (resource, project, agent). Copilot Studio knowledge source controls via data policy; user-credential tools.

## 3.4.8 Audit trails
- Purview unified audit log captures prompts/responses (Copilot Interaction) for Copilot Studio agents; DSPM Activity Explorer; non-Microsoft channels require pay-as-you-go; Sentinel alerts; Copilot Studio maker audit logs; Git deploy history; pipelines audit log; Azure ML lineage; Foundry tracing & App Insights; Agent 365 Purview records.

Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/alm
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/geo-data-residency
- https://learn.microsoft.com/en-us/azure/foundry/agents/overview
- https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/runtime-components
- https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity
- https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry
- https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-prompt-shields
- https://learn.microsoft.com/en-us/azure/foundry/how-to/evaluation-github-action
- https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/set-up-cicd-hosted-agent
- https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types
- https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements
- https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/overview
- https://learn.microsoft.com/en-us/microsoft-agent-365/overview
- https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-management-and-deployment
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/enable-copilot
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/enable-copilot-in-finance
- https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-copilot-features
- https://learn.microsoft.com/en-us/power-platform/admin/geographical-availability-copilot
- https://learn.microsoft.com/en-us/power-platform/alm/pipelines
- https://learn.microsoft.com/en-us/purview/ai-copilot-studio
- https://learn.microsoft.com/en-us/purview/dspm-for-ai
- https://learn.microsoft.com/en-us/azure/search/search-security-trimming-for-azure-search
