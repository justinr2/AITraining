# Research notes — AB-100 objectives 3.1.1–3.1.5, 3.2.1–3.2.5 (public Microsoft Learn only; paraphrased)

## 3.1.1 Process and tools for monitoring agents
- Copilot Studio **Monitor** page: Summary (Copilot-generated AI summary), Overview KPIs, Savings, Effectiveness/Use sections. Data kept up to 360 days; session details/transcripts 28 days; timestamps UTC; test-panel activity NOT shown.
- Analytics tailored for conversational agents vs autonomous (event-trigger) agents; hybrid view when both exist.
- Share *Analytics Viewer* role (individuals only, not groups) for Monitor-only access; transcripts need *Bot Transcript Viewer*.
- Active-user (DAU/MAU) metrics require authentication enabled.
- Conversation times out after 30 min inactivity (3 min after End Conversation on Telephony).
- Application Insights (agent-level): Settings > Advanced > connection string; options: enable logging, log conversation details, log sensitive activity properties, node execution events. Query `customEvents`; `designMode` custom dimension excludes test-canvas traffic.
- Environment-level telemetry (preview) via Power Platform admin center export package; OpenTelemetry-aligned spans in `dependencies` table (InvokeAgent root, ExecuteTool, OutputMessages); group turns with gen_ai.conversation.id; delivery may take up to 24 h.
- Agent Insights Hub (Copilot Agent Kit): aggregates App Insights + conversation transcripts + PPAC credit usage into Dataverse.
- Microsoft Foundry: observability = evaluation + monitoring + tracing; Agent Monitoring Dashboard (Build > Agents > Monitor) needs Application Insights connected to project; token usage, latency, run success rate, evaluation scores, red-team results. Needs Log Analytics Reader (and Privileged Monitoring Data Reader for protected tables).
- Microsoft 365: Viva Insights Copilot Dashboard / Agent Dashboard (Copilot Agent Dashboard + Agent 365 Dashboard; needs >=50 Copilot licenses assigned); Microsoft 365 admin center Copilot usage report.
- Dynamics 365 Customer Service: Copilot analytics report; rep feedback stored in msdyn_copilotinteraction / msdyn_copilotevent Dataverse tables.

## 3.1.2 Backlog and user feedback
- Reactions (thumbs up/down + comments), CSAT, sentiment (preview), conversation outcomes (Resolved [confirmed/implied], Escalated [system intended/unintended/user requested], Abandoned, Unengaged). Stored in conversationtranscript Dataverse table.
- Customer comments summary (preview) groups & prioritizes comments by volume and significance.
- Themes (preview): cluster generative-answer questions; weekly suggestions (up to 10 themes), daily classification; need >=50 questions from 50 sessions in 7 days; Unclassified bucket; metrics: total questions, answered %, response quality, reactions; Bot Transcript Viewer role + transcripts stored in Dataverse; "Evaluate" button turns a theme into a test set.
- Custom metrics (preview): up to 3 natural-language metrics, computed for previous 7 days then daily.
- Dynamics 365 Customer Service: Copilot rep feedback verbatims in Dataverse tables.
- M365 Copilot in apps: thumbs up/down controls on each response.

## 3.1.3 AI-based tools to identify issues and tune
- Copilot Studio Summary (AI-generated insights); themes; custom metrics; activity map (test panel real-time map showing generated plan, errors for missing/invalid parameters, step timing); Review agent activity.
- Foundry cluster analysis (preview) of evaluation runs: embedding-based grouping of failures with recommendations; needs a deployed model to generate; result not stored—download CSV. Built-in evaluators with LLM judge. Tracing for step-level debugging.
- Foundry benchmark evaluations (preview): built-in benchmark datasets compare deployments & check fine-tuning regressions; separate judge model.

## 3.1.4 Agent performance and metrics
- Conversational: conversation outcomes, engagement, CSAT, answer/response quality, tool use, knowledge-source use, agent (child/connected) success rates.
- Autonomous: run outcomes, trigger use, tool use (success %), knowledge source use & error rates, session duration; failed triggers with no payload not recorded.
- Savings area: time and cost savings. Copilot credit consumption in PPAC / Agent Insights Hub.
- Foundry dashboard thresholds: latency >10 s suggests throttling/complex tool calls/network; run success <95% warrants investigation; high token usage -> verbose prompts.

## 3.1.5 Telemetry for performance and model tuning
- KQL on customEvents (dcount(user_Id) by bin(timestamp,1d)); designMode filter; customDimensions fields (type, channelId, fromId, locale, text, designMode).
- OTel spans: traces/spans/attributes/exporters; Foundry traces stored in App Insights; capture inputs, outputs, tool usage, retries, latency, costs.
- Interpret: anonymous user IDs unreliable for unique-user counts; latency vs token usage; tool failure; knowledge source errors -> tune instructions/knowledge/tool descriptions; model benchmark + evaluators for model tuning; re-baseline after changes.

## 3.2.1 Process and metrics to test agents
- Agent evaluation (Copilot Studio): test case, test set (up to 100 cases single response); creation: quick set (10 Qs), full set (knowledge/topics), test chat, import CSV (Question, Expected response; <=1,000 chars/question), manual, theme-based. Test methods: Answer quality (relevance, groundedness, completeness, abstention; no expected answer; scored %), Content safety (pass/fail; severity 0–7; hate/unfairness, sexual, violence, self-harm), Meaning match, Tool use, Keyword match, Text match, Exact match, Custom. Run as current signed-in user; results retained 89 days (export CSV); REST API / Power Automate/CI-CD; GCC: no text match, no user profile. Test chat vs evaluation.
- Evaluation frameworks guidance: baseline, capacity planning, scenario validation (temporal, location, completeness, language, compliance, role-specific, prompt leakage, ugly links, globalization, pronouns); continuous re-evaluation after model/orchestrator/tool changes.
- Foundry: evaluators (quality, RAG, safety, agent-specific: intent resolution, tool call accuracy, task adherence, task completion), turn vs conversation level, simulated conversations, synthetic data, red teaming, CI/CD (GitHub Actions/Azure DevOps).
- Dynamics 365 implementation guide: test plan, test types, test cycles, environments (never prod except mock cutover), ownership of outcomes.

## 3.2.2 Validation criteria for custom AI models
- Foundry evaluation workflow: choose what to evaluate -> evaluators -> run -> review; datasets, benchmark evaluations (judge model separate from target), custom evaluators, regression check after fine-tuning, model selection by quality/safety.
- Fine-tuning guidance: analyze customized model (training/validation loss metrics) — see fine-tuning article.
- Baseline comparison, thresholds, safety evaluators, red teaming.

## 3.2.3 Copilot prompt best practices validation
- Four prompt elements: goal, context, source, expectations (Copilot Chat training module). Prompt Lab for saving/sharing prompts; custom instructions and memory.
- Validate by running prompt against test set; Copilot Studio evaluation (answer quality/custom); AI Builder/prompt testing; Foundry evaluators for prompts; regression on model change.

## 3.2.4 End-to-end tests across multiple Dynamics 365 apps
- Implementation guide: test types (unit, integration, system, UAT, performance, security, usability, data migration); scope proportional to risk; test cases = process, prerequisites, steps, expected outcome; positive & negative; Azure DevOps / Task recorder; RSAT (Regression suite automation tool) for F&O; sandbox/staging; solution versions; mock cutover only in prod; role involvement.
- Task guides + BPM for UAT.

## 3.2.5 Strategy for creating test cases by using Copilot
- Copilot Studio evaluation: AI-generated test sets from agent description/knowledge/topics; limits; generated cases may contain sensitive data; content moderation can make generation fail; generation best for validating existing coverage, not gaps; theme/production-based cases.
- Power Platform Playwright toolkit: record with codegen -> AI rewrite -> review; GitHub Copilot Chat in VS Code; best practices: review selectors, timeouts, unique data, add assertions.
- GitHub Copilot testing for .NET (unit tests).

Sources:
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-themes
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-improve-agent-effectiveness
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-improve-agent-health
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-bot-framework-composer-capture-telemetry
- https://learn.microsoft.com/microsoft-copilot-studio/advanced-environment-level-agent-telemetry
- https://learn.microsoft.com/microsoft-copilot-studio/guidance/kit-agent-insights-hub
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-overview
- https://learn.microsoft.com/microsoft-copilot-studio/analytics-agent-evaluation-create
- https://learn.microsoft.com/microsoft-copilot-studio/authoring-review-activity
- https://learn.microsoft.com/azure/foundry/concepts/observability
- https://learn.microsoft.com/azure/foundry/concepts/evaluation-overview
- https://learn.microsoft.com/azure/foundry/observability/how-to/how-to-monitor-agents-dashboard
- https://learn.microsoft.com/azure/foundry/observability/concepts/trace-agent-concept
- https://learn.microsoft.com/azure/foundry/observability/how-to/cluster-analysis
- https://learn.microsoft.com/azure/foundry/observability/how-to/benchmark-evaluations
- https://learn.microsoft.com/en-us/azure/foundry-classic/how-to/develop/agent-evaluate-sdk
- https://learn.microsoft.com/en-us/agents/agent-evaluation/
- https://learn.microsoft.com/en-us/agents/architecture/evaluation-frameworks
- https://learn.microsoft.com/viva/insights/org-team-insights/agent-dashboard
- https://learn.microsoft.com/dynamics365/customer-service/administer/faq-copilot-features
- https://learn.microsoft.com/dynamics365/guidance/implementation-guide/testing-strategy-planning
- https://learn.microsoft.com/power-platform/developer/playwright-samples/ai-authoring
- https://learn.microsoft.com/training/modules/write-effective-prompts-do-more-prompting/
