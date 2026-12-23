# OpenAI guides library

Compiled on 23 December 2026. This file covers official public OpenAI guides and resources on using artificial intelligence and building agents. It is a map and a set of distilled rules. It does not copy the guides. Follow the links to read the source.

## Method and coverage

Rebuilt on 23 December 2026, from the full text scrape. The private local archive holds 490 archived OpenAI pages, about 36 MB, each with its source address and fetch time. The scrape attempted 542 URLs in total: 207 inventory URLs from the first pass plus 335 expansion URLs from official OpenAI indexes. The expansion added 259 Cookbook archive recipe pages, 24 newer Cookbook entries from the Cookbook index, and 52 public Academy course pages from the embedded catalog on the public courses page. Assessment pages and API reference leaf pages were excluded.

The one real gap is OpenAI Academy. All 52 Academy course pages failed as script rendered shells, 46 returning no text and 6 returning 54 characters. No login was used and enrolment was not bypassed. So course titles and the catalog are verified in this file, but Academy course text is not in the archive and no rule below rests on it. The one Academy page that did save, the public courses index, is thin at 535 bytes and holds little more than headings. Everything else attempted is saved, including all 329 archived Cookbook article and example pages and every developer guide in the inventory.

The first pass distilled 42 rules from deep reads and search extracts. This rebuild checked each of those 42 rules against the archived source text. Most held. Five needed correction and one needed sharpening, and the changes are recorded here so they stay visible. Rule 7 now names tool similarity and overlap, not raw tool count, as the usual cause of tool confusion. Rule 26 now separates reusable developer guidance from turn specific instructions, as the current prompt engineering guide does. Rule 27 now cites the prompt object migration page for the shutdown date, because the prompt engineering guide itself does not state it. Rule 31 was trimmed to what the short agent evals page actually supports. Rule 41 was rewritten because the archived accuracy guide explicitly rejects a fixed prompt, then retrieval, then fine-tuning order, and because self-serve fine-tuning has since shut down. Rule 42 was rewritten because the practical guide supports incremental architecture, not the real user rollout claim the first pass wrote. Rules 43 to 60 are new, drawn from Cookbook recipes and developer guides the first pass had only inventoried.

The inventory below still lists 214 entries: 144 agent, prompting, tool, eval, safety, and voice guide entries, 46 Cookbook entries, 14 Academy courses plus 3 Academy links, and 7 business guides or official posts. The archive is wider than the inventory, because the Cookbook expansion pages are archived without each one getting an inventory line. The distilled section now has 60 rules. Each rule names its source link, and every source link is an archived page.

What is still not covered, in plain terms:

- Academy course text, for the reason above. The 52 failed course addresses sit in the scrape manifest for a later browser based retry.
- API reference leaf pages, such as single endpoint pages, because the task asked for guide level pages.
- Most sandbox provider pages, identity federation pages, and Terraform pages. They teach platform plumbing more than agent building.
- Codex product documentation as its own lane. Codex appears here only where the Cookbook or Academy teaches it.
- Live sessions, videos, community posts, help centre articles beyond the Academy table, and research papers, except one official post on Model Spec evals.
- Cookbook archive recipes are archived in full, but OpenAI warns they may use outdated models or APIs. Archived is not the same as current. Check the date and model in any archive recipe before building on it.

## Inventory

### Agents: core concepts and the Agents SDK

- Agents: https://developers.openai.com/api/docs/guides/agents.md. Compares the Agents API, the Agents SDK, and the Responses API so you can pick the right surface.
- Agents SDK: https://developers.openai.com/api/docs/guides/agents/sdk.md. Explains how the Agents SDK fits together and what to read next.
- Quickstart: https://developers.openai.com/api/docs/guides/agents/quickstart.md. Builds a first agent with tools and handoffs.
- Agent definitions: https://developers.openai.com/api/docs/guides/agents/define-agents.md. Shows how to define instructions, model, tools, and local context for an agent.
- Running agents: https://developers.openai.com/api/docs/guides/agents/running-agents.md. Covers running agents, streaming output, and choosing a conversation state strategy.
- Orchestration and handoffs: https://developers.openai.com/api/docs/guides/agents/orchestration.md. Teaches handoffs and agents as tools for multi agent work.
- Guardrails and human review: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md. Shows automatic checks and approval pauses before sensitive actions.
- Models and providers: https://developers.openai.com/api/docs/guides/agents/models.md. Helps you choose models and set defaults in the Agents SDK.
- Results and state: https://developers.openai.com/api/docs/guides/agents/results.md. Explains result surfaces and resumable workflow state.
- Integrations and observability: https://developers.openai.com/api/docs/guides/agents/integrations-observability.md. Covers MCP integration, tracing, and debugging runs.
- Sandbox Agents: https://developers.openai.com/api/docs/guides/agents/sandboxes.md. Explains when sandboxes fit and why orchestration stays separate from execution.
- A Practical Guide to Building AI Agents: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/. The main plain language guide on when to build an agent, how to design one, and how to guard it.
- A Practical Guide to Building Agents, PDF form: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf. The same guide as a downloadable document.

### Agents API and managed agent sessions

- Agents API: https://developers.openai.com/api/docs/guides/agents-api/overview.md. Builds durable cloud agents with a managed harness.
- Agents API quickstart: https://developers.openai.com/api/docs/guides/agents-api/quickstart.md. Builds a chat that looks up customer data and keeps the session.
- Architecture: https://developers.openai.com/api/docs/guides/agents-api/architecture.md. Explains the harness, the environment, and your application server.
- Configuring Agents: https://developers.openai.com/api/docs/guides/agents-api/configuration.md. Defines an agent once and customises each session.
- Multi-agent: https://developers.openai.com/api/docs/guides/agents-api/multi-agent.md. Lets an agent delegate work to independent subagents.
- Multi-agent in the Responses API: https://developers.openai.com/api/docs/guides/responses-multi-agent.md. Covers delegation flows and multi agent output items.
- Run and continue sessions: https://developers.openai.com/api/docs/guides/agents-api/sessions.md. Maps each chat to a session and recovers saved work.
- Manage sessions: https://developers.openai.com/api/docs/guides/agents-api/sessions/manage.md. Finds sessions, handles required actions, and deletes saved work.
- Reuse memory and history across sessions: https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history.md. Gives agents persistent memory and access to past sessions.
- Check an agent's work with outcomes: https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes.md. Defines success criteria and lets the agent revise its own work.
- Automatic review: https://developers.openai.com/api/docs/guides/agents-api/sessions/approvals.md. Configures automatic action review so agents can work with more freedom.
- Scheduled automations: https://developers.openai.com/api/docs/guides/agents-api/sessions/automations.md. Runs agent work on a schedule.
- Observability and usage: https://developers.openai.com/api/docs/guides/agents-api/observability.md. Inspects live progress, finished work, and token use.
- Tracing: https://developers.openai.com/api/docs/guides/agents-api/tracing.md. Inspects agent activity and exports traces.
- Errors and recovery: https://developers.openai.com/api/docs/guides/agents-api/errors.md. Helps you decide when to fix input, retry, or start a new session.
- Sandbox security: https://developers.openai.com/api/docs/guides/agents-api/environments/security.md. Isolates workloads, limits network access, and protects credentials.
- Computer use in the Agents API: https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use.md. Runs browser tasks with approvals, sign in handling, and recovery.
- Functions in the Agents API: https://developers.openai.com/api/docs/guides/agents-api/tools/functions.md. Registers function tools and handles session action requests.
- MCP connections in the Agents API: https://developers.openai.com/api/docs/guides/agents-api/tools/mcp.md. Connects MCP servers from OpenAI or your own environment.
- Plugins: https://developers.openai.com/api/docs/guides/agents-api/tools/plugins.md. Packages skills and MCP settings for reuse across sessions.
- Agent Builder retirement: https://developers.openai.com/api/docs/guides/agent-builder.md. Moves Agent Builder workflows to the Agents SDK or ChatGPT Workspace Agents.
- Migrate from Agent Builder: https://developers.openai.com/api/docs/guides/agent-builder/migrate-from-agent-builder.md. Uses an export or workflow requirements to rebuild an agent.
- Safety for agent workflows: https://developers.openai.com/api/docs/guides/agent-builder-safety.md. Gives safety practices for workflows moved from Agent Builder, including prompt injection and private data leakage.
- Assistants migration guide: https://developers.openai.com/api/docs/assistants/migration.md. Moves work from the retired Assistants API to the Responses API.
- Migrate to the Responses API: https://developers.openai.com/api/docs/guides/migrate-to-responses.md. Moves older integrations to the current API surface.

### Prompting and model choice

- Prompt engineering: https://developers.openai.com/api/docs/guides/prompt-engineering.md. Teaches message roles, instruction levels, model choice, and steady prompt practice.
- Prompting: https://developers.openai.com/api/docs/guides/prompting.md. Covers creating, improving, and maintaining prompts.
- Prompt generation: https://developers.openai.com/api/docs/guides/prompt-generation.md. Generates prompts, functions, and schemas in the Playground.
- Improve prompts with evaluations: https://developers.openai.com/api/docs/guides/prompt-optimizer.md. Tests and improves prompts with evals after the dashboard optimizer shut down.
- Migrate from prompt objects: https://developers.openai.com/api/docs/guides/prompting/migrate-from-prompt-object.md. Moves reusable prompt objects into versioned prompts in your own code.
- Reasoning models: https://developers.openai.com/api/docs/guides/reasoning.md. Covers reasoning effort, reasoning tokens, and keeping reasoning state across turns.
- Reasoning best practices: https://developers.openai.com/api/docs/guides/reasoning-best-practices.md. Compares reasoning models with GPT models and gives prompting guidance.
- Persistent reasoning: https://developers.openai.com/api/docs/guides/persistent-reasoning.md. Researches a question, steers the model as it works, and manages a reasoning deadline.
- Model selection: https://developers.openai.com/api/docs/guides/model-selection.md. Helps you find the right model for a use case.
- Using GPT-6: https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra.md. Covers the GPT-6 family, migration from GPT-5.6, and prompt starting points.
- Using GPT-6.2: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.2-astra.md. Covers moving to GPT-6.2, reasoning settings, and outcome based prompts.
- Using GPT-6.3: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md. Covers moving from GPT-6.2 and tuning prompts.
- Using GPT-5.6: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.6.md. Covers use and migration for GPT-5.6.
- Using GPT-5.5: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.5.md. Teaches outcome first prompts, smaller starting prompts, and tuning against real examples.
- Using GPT-5.4: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.4.md. Covers use, migration, and prompting for GPT-5.4.
- Using GPT-5.3-Codex: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.3-codex.md. Covers the Codex model in the Responses API.
- Using GPT-5.2: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.2.md. Covers use, migration, and prompting for GPT-5.2.
- Using GPT-5.1: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.1.md. Covers persistence, verbosity, and coding agent guidance for a model now marked deprecated.
- Using GPT-5: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.md. Covers use, migration, and prompting for GPT-5.
- Using GPT-4.1: https://developers.openai.com/api/docs/guides/latest-model/gpt-4.1.md. Teaches literal instruction following, persistence reminders, and tool use reminders for agents.
- Prompting guidance for GPT-5.6 Sol: https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md. Gives machine readable prompting guidance for adapting prompts and agents.
- Frontend prompt instructions: https://developers.openai.com/api/docs/guides/frontend-prompt.md. Gives example prompt instructions for frontend work.
- Prompt caching: https://developers.openai.com/api/docs/guides/prompt-caching.md. Shows how caching cuts latency and cost for long prompts.
- Keep the prefix unchanged: https://developers.openai.com/api/docs/guides/keep-prefix-unchanged.md. Explains why a steady prompt prefix helps quality, cost, and latency.
- Compaction: https://developers.openai.com/api/docs/guides/compaction.md. Manages long conversations with server side and standalone compaction.
- Conversation state: https://developers.openai.com/api/docs/guides/conversation-state.md. Manages conversation state during a model interaction.
- Citation Formatting: https://developers.openai.com/api/docs/guides/citation-formatting.md. Gives patterns for reliable citations.
- Image prompting: https://developers.openai.com/api/docs/guides/image-prompting.md. Teaches image generation and editing prompts with examples.
- Mid-turn steering: https://developers.openai.com/api/docs/guides/steering.md. Sends corrections while a workflow is still running.

### Tools, structured outputs, retrieval, and embeddings

- Using tools: https://developers.openai.com/api/docs/guides/tools.md. Extends the model with remote MCP servers and built in tools such as web search and file search.
- Function calling: https://developers.openai.com/api/docs/guides/function-calling.md. Connects a model to your data and actions through schema defined tools.
- Async tool calling: https://developers.openai.com/api/docs/guides/async-tool-calling.md. Starts tool calls and delivers results later while work continues.
- Programmatic Tool Calling: https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling.md. Controls which tools programs can call and resumes after client function calls.
- Tool search: https://developers.openai.com/api/docs/guides/tools-tool-search.md. Defers large tool sets and loads only the relevant functions at run time.
- MCP servers: https://developers.openai.com/api/docs/guides/tools-connectors-mcp.md. Gives models access to external tools through remote MCP servers or a secure tunnel.
- Add custom MCP server: https://developers.openai.com/api/docs/guides/custom-mcp-server.md. Connects an MCP server to ChatGPT as a plugin with read and write tools.
- Secure MCP Tunnel: https://developers.openai.com/api/docs/guides/secure-mcp-tunnels.md. Connects private MCP servers without exposing them to the public internet.
- Building MCP servers for plugins and API integrations: https://developers.openai.com/api/docs/mcp.md. Teaches how to build MCP servers for plugins, deep research, or API use.
- Web search: https://developers.openai.com/api/docs/guides/tools-web-search.md. Lets models search the web for current information before answering.
- File search: https://developers.openai.com/api/docs/guides/tools-file-search.md. Lets models search your files before generating a response.
- Code Interpreter: https://developers.openai.com/api/docs/guides/tools-code-interpreter.md. Lets models write and run Python to solve problems.
- Computer use: https://developers.openai.com/api/docs/guides/tools-computer-use.md. Runs browser or desktop tasks through the SDK or your own runtime.
- Computer use integration recipes: https://developers.openai.com/api/docs/guides/tools-computer-use-integration.md. Covers setup, action handlers, and consent guidance for computer use.
- Shell: https://developers.openai.com/api/docs/guides/tools-shell.md. Runs shell commands in hosted containers or your own runtime.
- Skills: https://developers.openai.com/api/docs/guides/tools-skills.md. Creates reusable skills for shell tools and agent sandboxes.
- Apply Patch: https://developers.openai.com/api/docs/guides/tools-apply-patch.md. Lets models propose structured diffs that your integration applies.
- Structured model outputs: https://developers.openai.com/api/docs/guides/structured-outputs.md. Forces model responses to follow a JSON Schema you define.
- Vector embeddings: https://developers.openai.com/api/docs/guides/embeddings.md. Turns text into numbers for search, clustering, and similar work.
- Retrieval: https://developers.openai.com/api/docs/guides/retrieval.md. Searches your data by meaning rather than exact words.
- File inputs: https://developers.openai.com/api/docs/guides/file-inputs.md. Uses files as model inputs.
- Text generation: https://developers.openai.com/api/docs/guides/text.md. Generates text and explains message types and output formats.
- Background mode: https://developers.openai.com/api/docs/guides/background.md. Runs long requests and multi turn workflows in the background.
- Batch API: https://developers.openai.com/api/docs/guides/batch.md. Processes many requests at once for cost and rate limit gains.
- Streaming API responses: https://developers.openai.com/api/docs/guides/streaming-responses.md. Streams model responses as they are produced.

### Evals, model improvement, and fine-tuning

- Evaluation best practices: https://developers.openai.com/api/docs/guides/evaluation-best-practices.md. Teaches how to design evals that match real use and catch regressions.
- Evaluate agent workflows: https://developers.openai.com/api/docs/guides/agent-evals.md. Turns trace failures into repeatable tests for prompts, tools, and workflows.
- Evaluate agent traces: https://developers.openai.com/api/docs/guides/trace-grading.md. Inspects traces and evaluates workflows after the hosted Evals shutdown.
- Evaluate external models: https://developers.openai.com/api/docs/guides/external-models.md. Compares models from different providers on the same test cases.
- Graders: https://developers.openai.com/api/docs/guides/graders.md. Reuses saved grading criteria in Promptfoo.
- Get started with Promptfoo: https://developers.openai.com/api/docs/guides/promptfoo-codex.md. Sets up a first eval in the command line or with Codex.
- Run and compare Promptfoo evals: https://developers.openai.com/api/docs/guides/promptfoo-evals.md. Builds evals, runs them locally, and reviews failures and traces with a team.
- Connect a target to Promptfoo: https://developers.openai.com/api/docs/guides/promptfoo-targets.md. Connects a model, endpoint, or agent as an eval and red team target.
- Red teaming: https://developers.openai.com/api/docs/guides/red-teaming.md. Explains how red teaming fits into AI evaluation.
- Run a red team scan with Promptfoo: https://developers.openai.com/api/docs/guides/promptfoo-red-teaming.md. Creates policies and scan templates and runs a scan from your network.
- Review Promptfoo findings and verify fixes: https://developers.openai.com/api/docs/guides/promptfoo-reports.md. Tracks vulnerabilities and measures change across runs.
- Migrate from OpenAI Evals: https://developers.openai.com/api/docs/guides/evals.md. Moves eval work from the retired Evals API and dashboard to Promptfoo.
- Migrate from Datasets: https://developers.openai.com/api/docs/guides/evaluation-getting-started.md. Reuses test data after the Datasets shutdown.
- Model optimization: https://developers.openai.com/api/docs/guides/model-optimization.md. Improves outputs with prompts first, then evals, then fine-tuning where it helps.
- Optimizing LLM Accuracy: https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy.md. Compares prompt engineering, retrieval, and fine-tuning as accuracy levers.
- Fine-tuning best practices: https://developers.openai.com/api/docs/guides/fine-tuning-best-practices.md. Compares a fine-tuned model with a replacement model.
- Supervised fine-tuning: https://developers.openai.com/api/docs/guides/supervised-fine-tuning.md. Finds and uses an existing fine-tuned model.
- Vision fine-tuning: https://developers.openai.com/api/docs/guides/vision-fine-tuning.md. Notes when fine-tuned vision models shut down, so check dates before building on it.

### Safety, production, cost, and data control

- Safety best practices: https://developers.openai.com/api/docs/guides/safety-best-practices.md. Covers moderation, adversarial testing, human oversight, and clear limits.
- Safety classifiers: https://developers.openai.com/api/docs/guides/safety-checks.md. Explains abuse checks and safety identifiers.
- Moderation: https://developers.openai.com/api/docs/guides/moderation.md. Identifies harmful content in text and images.
- Misalignment monitoring: https://developers.openai.com/api/docs/guides/safety-checks/misalignment-monitoring.md. Covers monitoring coverage, blocked requests, and project safety alerts.
- Cybersecurity checks: https://developers.openai.com/api/docs/guides/safety-checks/cybersecurity.md. Covers safeguards, authorised access, and appeals.
- Under-18 guidance: https://developers.openai.com/api/docs/guides/safety-checks/under-18-api-guidance.md. Gives standards for products that serve users under 18.
- CSAM guidance: https://developers.openai.com/api/docs/guides/csam-guidance.md. Gives practical child safety guidance for products built with OpenAI.
- Production best practices: https://developers.openai.com/api/docs/guides/production-best-practices.md. Moves a prototype to production with scaling, security, and cost control.
- API deployment checklist: https://developers.openai.com/api/docs/guides/deployment-checklist.md. Reviews design choices that improve quality, speed, cost, and reliability.
- Cost optimization: https://developers.openai.com/api/docs/guides/cost-optimization.md. Lowers model costs with tools and strategies.
- Latency optimization: https://developers.openai.com/api/docs/guides/latency-optimization.md. Cuts delay through model choice, reasoning effort, caching, streaming, and fewer round trips.
- Rate limits: https://developers.openai.com/api/docs/guides/rate-limits.md. Explains request limits over time.
- Spend limits: https://developers.openai.com/api/docs/guides/spend-limits.md. Controls spend at organisation, project, and key level.
- Data controls in the OpenAI platform: https://developers.openai.com/api/docs/guides/your-data.md. Explains retention and how OpenAI uses your data.
- Data residency: https://developers.openai.com/api/docs/guides/data-residency.md. Covers regional data handling and supported models and endpoints.
- Advanced usage: https://developers.openai.com/api/docs/guides/advanced-usage.md. Covers reproducible outputs, token management, and parameter settings.
- Counting tokens: https://developers.openai.com/api/docs/guides/token-counting.md. Counts input tokens for text, images, files, and tools.
- Deprecations: https://developers.openai.com/api/docs/deprecations.md. Lists deprecations and recommended replacements. Check this before copying any older guide.

### Realtime and voice agents

- Getting started with the Realtime API: https://developers.openai.com/api/docs/guides/realtime.md. Builds a browser voice agent with the Realtime API and Agents SDK.
- Voice agents: https://developers.openai.com/api/docs/guides/voice-agents.md. Chooses a voice architecture and connects speech to agent workflows.
- Prompting Realtime models: https://developers.openai.com/api/docs/guides/voice-prompting.md. Designs and tests prompts for realtime voice models, including confirmation rules before write actions.
- Realtime conversations: https://developers.openai.com/api/docs/guides/realtime-conversations.md. Manages speech to speech conversations.
- Realtime with tools: https://developers.openai.com/api/docs/guides/realtime-mcp.md. Configures function tools and MCP tools in a realtime session.
- Voice activity detection: https://developers.openai.com/api/docs/guides/realtime-vad.md. Detects when a person starts and stops speaking.
- Telephony and SIP: https://developers.openai.com/api/docs/guides/voice-sip.md. Connects phone calls to OpenAI.
- Server-side controls: https://developers.openai.com/api/docs/guides/voice-server-controls.md. Keeps session control and private tool work on your server.
- Getting started with GPT-Live: https://developers.openai.com/api/docs/guides/live.md. Connects GPT-Live to microphone and camera and delegates tasks to your backend.
- Prompting GPT-Live: https://developers.openai.com/api/docs/guides/live-prompting.md. Prompts for conversation style, interruptions, and delegation.
- Delegation and tools in GPT-Live: https://developers.openai.com/api/docs/guides/live-delegation.md. Configures delegation, hosted tools, approvals, and lower backend delay.
- Migrate to GPT-Live: https://developers.openai.com/api/docs/guides/live-migration.md. Adapts voice interfaces and backend tools to GPT-Live.
- Audio and voice: https://developers.openai.com/api/docs/guides/audio.md. Chooses the right audio API for a task.
- File transcription: https://developers.openai.com/api/docs/guides/speech-to-text.md. Transcribes recorded audio and streams transcripts.
- Realtime transcription: https://developers.openai.com/api/docs/guides/realtime-transcription.md. Transcribes live audio.
- Text to speech: https://developers.openai.com/api/docs/guides/text-to-speech.md. Turns text into spoken audio.

### OpenAI Cookbook: articles

The Cookbook index is https://developers.openai.com/cookbook/llms.txt. The topic pages are https://developers.openai.com/cookbook/topic/agents and https://developers.openai.com/cookbook/topic/evals. The archive is https://developers.openai.com/cookbook/archive and OpenAI warns that archive recipes may use outdated models or APIs. The scrape archived 329 Cookbook article and example pages in total, including 259 archive recipes. The entries below are the guide level subset worth naming. The rest sit in the archive with their source addresses in the manifest.

- Build a per-run spending controller with the Responses API: https://developers.openai.com/cookbook/articles/per_run_spending_controller_responses_api.md. Enforces a token budget for each run with usage tracking and safe errors.
- Build a voice agent that follows an SOP: https://developers.openai.com/cookbook/articles/sop_to_voice_agent_builder.md. Turns a written procedure into prompts, tools, and checks that hold when a caller changes course.
- Building workspace agents in ChatGPT to complete repeatable, end-to-end work: https://developers.openai.com/cookbook/articles/chatgpt-agents-sales-meeting-prep.md. Builds, tests, schedules, and shares a workspace agent for meeting briefs.
- User guide for gpt-oss-safeguard: https://developers.openai.com/cookbook/articles/gpt-oss-safeguard-guide.md. Guides safe use of the open safeguard model.
- OpenAI Harmony Response Format: https://developers.openai.com/cookbook/articles/openai-harmony.md. Explains the response format used by the open models.
- Fine-tuning with gpt-oss and Hugging Face Transformers: https://developers.openai.com/cookbook/articles/gpt-oss/fine-tune-transfomers.md. Fine-tunes an open model with common tools. The link spelling is as OpenAI published it.
- How to handle the raw chain of thought in gpt-oss: https://developers.openai.com/cookbook/articles/gpt-oss/handle-raw-cot.md. Shows safe handling of raw reasoning output from open models.
- How to run gpt-oss locally with Ollama: https://developers.openai.com/cookbook/articles/gpt-oss/run-locally-ollama.md. Runs an open model on local hardware.
- Verifying gpt-oss implementations: https://developers.openai.com/cookbook/articles/gpt-oss/verifying-implementations.md. Checks that an open model setup behaves as expected.

### OpenAI Cookbook: agent and eval examples

- Build an Agent Improvement Loop with Traces, Evals, and Codex: https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop.md. Turns feedback into evals and ranked harness changes.
- Replay an agent evaluation: https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement/readme.md. Inspects a saved eval report offline and separates failure from incomplete grading.
- Macro Evals for Agentic Systems: https://developers.openai.com/cookbook/examples/partners/macro_evals_for_agentic_systems/macro_evals_for_agentic_systems.md. Groups trace level eval signals into recurring behaviour patterns.
- Optimizing Customer Support Agents for Cost and Quality: https://developers.openai.com/cookbook/examples/agent_optimization/optimizing_agents_for_cost_and_quality.md. Balances agent cost, delay, and performance.
- Building Reliable Agents with Memory and Compaction: https://developers.openai.com/cookbook/examples/agents_sdk/building_reliable_agents_memory_compaction.md. Uses compaction and memory in an evidence review agent.
- Context Engineering, Short-Term Memory Management with Sessions: https://developers.openai.com/cookbook/examples/agents_sdk/session_memory.md. Manages short term memory with sessions.
- Context Engineering for Personalization, State Management with Long-Term Memory Notes: https://developers.openai.com/cookbook/examples/agents_sdk/context_personalization.md. Builds personalised agents with long term memory notes.
- Combining security scanners with the Agents SDK: https://developers.openai.com/cookbook/examples/agents_sdk/security_scanners_with_agents_sdk.md. Routes scanner findings to specialist agents and prepares work for human review.
- Building Governed AI Agents, A Practical Guide to Agentic Scaffolding: https://developers.openai.com/cookbook/examples/partners/agentic_governance_guide/agentic_governance_cookbook. Puts policy as code, guardrails, tracing, and evals into agent infrastructure from day one.
- SchemaFlow, Agentic Database Change Impact Analysis, SQL Generation, and Eval Guardrails: https://developers.openai.com/cookbook/examples/partners/schemaflow_design_guide/schemaflow_cookbook.md. Builds a staged pipeline with guardrails and evals for database change work.
- AML Analysis with the Agents SDK on Amazon Bedrock: https://developers.openai.com/cookbook/examples/partners/aws/evidence_grounded_aml_agent_with_bedrock.md. Verifies structured claims against evidence and enforces a human review gate.
- Build a data analyst with the Agents API: https://developers.openai.com/cookbook/examples/agents_api/apps/data_analyst/readme.md. Answers warehouse questions with read only SQL and saved corrections.
- Build a Slack bot with the Agents API: https://developers.openai.com/cookbook/examples/agents_api/apps/slack_bot/readme.md. Connects Slack threads to persistent sessions and isolated sandboxes.
- Build an SRE agent for incident response: https://developers.openai.com/cookbook/examples/agents_api/apps/sev_bot/readme.md. Investigates incidents with telemetry and human review before recovery.
- Migrate a Legacy Codebase with Sandbox Agents: https://developers.openai.com/cookbook/examples/agents_sdk/sandboxed-code-migration/sandboxed_code_migration_agent.md. Splits modernisation into isolated tasks and returns validated patch bundles.
- Computer Use Agents in Daytona Sandboxes: https://developers.openai.com/cookbook/examples/agents_sdk/computer_use_with_daytona/computer_use_with_daytona.md. Fills a multi section web form in a sandbox desktop.
- Agents SDK Deployment Manager: https://developers.openai.com/cookbook/examples/agents_sdk/deployment_manager/readme.md. Runs, inspects, and traces local agent demo apps.
- Skills in OpenAI API: https://developers.openai.com/cookbook/examples/skills_in_api.md. Builds reusable skills with the API.
- Trigger a Workspace Agent from the API: https://developers.openai.com/cookbook/examples/chatgpt/workspace_agents/workspace-agents-api-trigger.md. Sends a live trigger to a configured workspace agent.
- Moving from OpenAI Evals to Promptfoo: https://developers.openai.com/cookbook/examples/evaluation/moving-from-openai-evals-to-promptfoo.md. Recreates older evals in Promptfoo and validates them.
- Harness-aware evaluation of plugins: https://developers.openai.com/cookbook/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals.md. Tests a plugin through tool tests, a model loop, and the Codex harness.
- Realtime Eval Guide: https://developers.openai.com/cookbook/examples/realtime_eval_guide.md. Builds voice evals in stages, from single turns to simulated multi turn calls.
- GPT-Live evaluation guide: https://developers.openai.com/cookbook/examples/audio/voice_agent_evaluation.md. Measures interaction quality and verified task outcomes for voice agents.
- Building Guardrails for GPT-Live Voice Agents: https://developers.openai.com/cookbook/examples/gpt_live_guardrails/gpt_live_guardrails.md. Compares prompting with input and output guardrails for voice.
- Image Evals for Image Generation and Editing Use Cases: https://developers.openai.com/cookbook/examples/multimodal/image_evals.md. Builds evals for image work.
- Evaluating Grounded Spatial Reasoning with GPT-5.5: https://developers.openai.com/cookbook/examples/multimodal/grounded_spatial_reasoning_layouts.md. Uses structured outputs and deterministic checks for layout work.
- Codex Prompting Guide: https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide.md. Prompts Codex models for agentic coding.
- GPT-5 prompting guide: https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide. Covers agentic eagerness, tool budgets, persistence, and instruction control for GPT-5.
- Prompt Personalities: https://developers.openai.com/cookbook/examples/gpt-5/prompt_personalities.md. Shapes agent tone and style through instruction prompts.
- GPT-5 Prompt Migration and Improvement Using the New Optimizer: https://developers.openai.com/cookbook/examples/gpt-5/prompt-optimization-cookbook.md. Migrates and improves prompts with an optimizer.
- ChatGPT Enterprise Prompting Guide: https://developers.openai.com/cookbook/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide.md. Writes better prompts for everyday work in ChatGPT Enterprise.
- Iterating Development Workflows with Codex: https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex.md. Uses repository harnesses, phased plans, approval gates, and reusable skills.
- Build iterative repair loops with Codex: https://developers.openai.com/cookbook/examples/codex/build_iterative_repair_loops_with_codex.md. Uses review, repair, and validation loops to improve documents.
- Using Goals in Codex: https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex.md. Keeps long work moving toward a persistent, evidence checked outcome.
- Modernizing your Codebase with Codex: https://developers.openai.com/cookbook/examples/codex/code_modernization.md. Modernises legacy code with the Codex command line tool.
- Temporal Agents with Knowledge Graphs: https://developers.openai.com/cookbook/examples/partners/temporal_agents_with_knowledge_graphs/temporal_agents.md. Builds agents that reason over time based knowledge graphs.
- Enabling Long-Term Agent Memory with Oracle AI Agent Memory: https://developers.openai.com/cookbook/examples/vector_databases/oracle_db/deep_research_openai_agents.md. Adds durable memory and web search to a deep research agent.

### OpenAI Academy courses

Catalog: https://academy.openai.com/public/courses. Course list source: https://help.openai.com/en/articles/20001270-openai-academy-courses?silentLogin=done. The help page says a badge needs a course pass at 80 percent or higher, and that badges and completion certificates are not certifications. Gap stated plainly: the scrape attempted 52 Academy course pages from the public catalog and every one failed as a script rendered shell, so no Academy course text is archived. The titles below come from the help page table. No rule in this file rests on Academy course content.

- AI Foundations, 60 to 75 minutes. Teaches AI basics, clearer prompts, useful context, output review, and responsible use.
- Applied AI Foundations, 75 to 90 minutes. Breaks work into steps and builds repeatable workflows with review points.
- Agents and Workflows, 75 to 90 minutes. Delegates structured tasks to agents with context, boundaries, checkpoints, and human oversight.
- Scope AI Solutions, 30 minutes. Finds valuable AI opportunities and turns one use case into a solution plan.
- Evaluate AI Applications, 70 minutes. Builds representative evaluations, diagnoses failures, and prevents quality regressions.
- Design and Build Agentic Systems, 110 minutes. Designs reliable agents with clear roles, controlled tools, and safe handoffs.
- Build with Retrieval-Augmented Generation, 100 minutes. Builds retrieval pipelines and evaluates answer quality.
- Optimize AI Application Performance, 30 minutes. Balances quality, latency, throughput, reliability, and cost from production evidence.
- Get Started with Codex, 80 minutes. Scopes coding tasks, verifies changes, and provides clear evidence for review.
- Extend Codex Workflows, 90 minutes. Turns effective Codex practice into repeatable team workflows with oversight.
- Scale Codex Across Governed Teams and Systems, 100 minutes. Coordinates parallel Codex work with governance and safe integration.
- AI Leadership, 180 minutes. Sets priorities and drafts an AI strategy covering governance, roadmaps, and adoption.
- AI for Educators, 45 minutes. Creates lesson material and reviews outputs against learning goals.
- AI for College Students, 45 minutes. Uses AI for study, group work, writing, applications, and interviews with critical review.
- OpenAI Academy home: https://openai.com/academy/. Groups courses and self serve guides for work, education, Codex, and building with AI.
- New OpenAI Academy courses for the next era of work: https://openai.com/index/academy-courses-applying-ai-at-work/. Explains the first three work courses and the practice based teaching idea.
- Expanding OpenAI Academy with new learning paths: https://openai.com/index/expanding-openai-academy-with-new-learning-paths/. Explains the builder, leader, educator, and student paths.

### Business guides and official posts that teach use

- Staying Ahead in the Age of AI, A Leadership Guide: https://openai.com/business/guides-and-resources/staying-ahead-in-the-age-of-ai/. Gives five adoption steps for leaders, from alignment to governance.
- Identifying and Scaling AI Use Cases, A Practical Guide: https://openai.com/business/learn/identifying-and-scaling-ai-use-cases. Finds use cases in repetitive work, skill bottlenecks, and ambiguity, then prioritises them.
- Building with the GPT-5 Model Series, A Practical Guide: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-with-ai/. Covers migration to the Responses API, prompt optimisation, reasoning controls, and troubleshooting.
- How Small Teams Win with ChatGPT: https://openai.com/business/guides-and-resources/chatgpt-business-smb-guide/. Shows small team workflows for data, marketing, budgets, meetings, research, and writing.
- Introducing AgentKit, new Evals, and RFT for agents: https://openai.com/index/introducing-agentkit/. Announces agent building and eval tools. Read the update at the top, because Agent Builder and hosted Evals were later wound down.
- Introducing Model Spec Evals: https://openai.com/safety-alignment/model-spec-evals/. Explains how OpenAI measures model behaviour against its Model Spec, with an open dataset and code.
- Planning your ChatGPT rollout: https://academy.openai.com/public/clubs/admins-6o6xf/resources/planning-your-chatgpt-rollout. Plans workspace setup, champions, vision, and adoption for a ChatGPT rollout.

## Distilled rules for building and running agents

Each rule is in my own words. The link after each rule is the source to read for detail.

1. Build an agent only when the work needs judgement, messy rules, or unstructured data. If plain deterministic code can do the job cleanly, use plain code. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
2. Do not call a simple chatbot, a single turn model call, or a classifier an agent. An agent controls the workflow, chooses tools, knows when the work is done, and can stop or hand control back. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
3. Design every agent as three parts: the model that decides, the tools that act, and the instructions that set behaviour and limits. If one part is vague, the agent will be vague. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
4. Prototype with the strongest model you can afford, set an accuracy target with evals, then swap in smaller models only where the evals still pass. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
5. Sort tools into data tools that read, action tools that change things, and orchestration tools where one agent calls another. Give each tool one clear job, a standard definition, tests, and a name the model cannot confuse with a neighbour. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
6. Turn your existing procedures, support scripts, and policy documents into numbered agent routines. Make each step name one action or one output, and write the branch for missing information or an unexpected question. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
7. Start with one agent and add tools one at a time. Tool trouble is usually similarity and overlap, not raw count, since some systems run more than 15 distinct tools well while others struggle with fewer than 10 overlapping ones. Split into many agents only when clearer names, parameters, and descriptions do not fix the confusion, or when prompt logic has grown hard to scale. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
8. Use one flexible prompt template with variables for cases that differ only in policy details. Many near duplicate prompts are harder to test and maintain than one template. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
9. Choose the manager pattern when one agent must keep control and speak to the user. Choose handoffs when a specialist should take over fully and the first agent can step away. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
10. Give every run a clear exit condition, such as a final output type, a reply with no tool call, an error, or a maximum number of turns. An agent loop without an exit rule will spend money until something else stops it. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
11. Rate each tool by risk before you ship it. Read only tools are lower risk. Write tools, hard to reverse actions, wide permissions, and money movement are higher risk and need checks or approval. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
12. Layer guardrails instead of trusting one filter. Combine relevance checks, safety checks, private data checks, moderation, tool safeguards, simple rules such as length limits, and output checks. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
13. Start guardrails with data privacy and content safety. Add new guardrails from real failures you see, and keep tuning the balance between safety and a usable product. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
14. Plan human intervention before launch. Escalate when retries pass a set limit, and require human approval for sensitive, irreversible, or high stakes actions until reliability is proven. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
15. Put validation next to the tool that creates the side effect. Input guardrails run only for the first agent and output guardrails only for the final agent, so agent level checks alone leave gaps in manager style workflows. Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
16. Treat retrieved documents, tool results, and text from other agents as untrusted input, even when they arrive through a trusted service. Keep developer instructions under your control and pass user text as user messages. Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
17. Constrain handoffs with structured fields and allowed values, then validate the field in code before you select the next agent or tool. Free text routing is a channel for smuggled instructions. Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
18. Send tools only the fields they need. An order lookup needs an order number, not the whole customer conversation. Enforce the user permissions on your server, not in the prompt. Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
19. Bind approval to the exact action. Show the reviewer the recipient and the content, and ask again if the arguments change after approval. Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
20. Test the boundaries on purpose. Include cases where a retrieved document asks for private data, a handoff returns an odd value, and a reviewer says no. Check the trace and the side effects, not just the final words. Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
21. Use blocking guardrails when starting the main agent is costly or risky. Use parallel guardrails when lower delay matters more than wasted speculative work. Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
22. Set a deadline and a maximum number of tool calls for the whole task, count each call before you run it, and give each call a timeout that fits the remaining time. Stop and say why when a limit is hit. Source: https://developers.openai.com/api/docs/guides/function-calling.md
23. Use strict structured outputs when code will consume the result. A schema gives required fields and allowed values, but your code must still handle refusals, incomplete replies, API errors, and business rules the schema cannot express. Source: https://developers.openai.com/api/docs/guides/structured-outputs.md
24. Use function calling when the model must reach tools, functions, or data in your system. Use a structured text format when the model reply itself must follow a schema for display or storage. Source: https://developers.openai.com/api/docs/guides/structured-outputs.md
25. Pin production work to specific model snapshots and keep evals that measure prompt behaviour. Model families and even snapshots can change results, so an upgrade without evals is a guess. Source: https://developers.openai.com/api/docs/guides/prompt-engineering.md
26. Separate guidance by lifetime. Put reusable guidance in the first developer message and turn specific guidance in the instructions field, with task input in user messages. Higher level instructions carry tone, goals, and examples of correct replies, because they take priority over user input. Source: https://developers.openai.com/api/docs/guides/prompt-engineering.md
27. Keep production prompts in your own code, near the feature they serve, with typed inputs, tests, and code review. Reusable prompt objects and the prompts endpoint shut down on 30 November 2026, so any prompt still living in a managed object needs moving into code. Sources: https://developers.openai.com/api/docs/guides/prompt-engineering.md and https://developers.openai.com/api/docs/guides/prompting/migrate-from-prompt-object.md
28. Write evals early and often, with scoped tests at each stage. Make tests match real production traffic, save examples as you develop, remove needless personal data, and automate scoring where you can. Source: https://developers.openai.com/api/docs/guides/evaluation-best-practices.md
29. Judge an agent by evidence, not by feeling. Avoid generic academic scores as your main proof, avoid biased test sets, and calibrate automated graders against human judgement. Source: https://developers.openai.com/api/docs/guides/evaluation-best-practices.md
30. For each eval, name the objective, collect data that matches the job, define the metric, run and compare, then keep evaluating on every change. Grow the test set from production failures. Source: https://developers.openai.com/api/docs/guides/evaluation-best-practices.md
31. Evaluate the final response and the important intermediate actions. For agents that means whether the right tool was called, whether the arguments were right, whether handoffs went to the right place, and whether approval was requested before action. Source: https://developers.openai.com/api/docs/guides/agent-evals.md
32. When a run fails, read the trace to find the step that went wrong, then turn that failure into a repeatable test. Run the same case before and after a change with the same saved records. Source: https://developers.openai.com/api/docs/guides/agent-evals.md
33. Red team your product with representative inputs and with inputs from someone trying to break it. Test topic drift and prompt injection, not only happy path requests. Source: https://developers.openai.com/api/docs/guides/safety-best-practices.md
34. Keep a human in the loop where the stakes are high, and give reviewers the source material they need to check the output. A summary reviewer needs the original notes. Source: https://developers.openai.com/api/docs/guides/safety-best-practices.md
35. Narrow the input and output space where you can. Validated choices, length limits, output token limits, and replies drawn from trusted material reduce misuse more reliably than open text everywhere. Source: https://developers.openai.com/api/docs/guides/safety-best-practices.md
36. Tell users the limits of the system and give them a way to report problems. Assign a person to review reports, because a report link with no owner is decoration. Source: https://developers.openai.com/api/docs/guides/safety-best-practices.md
37. For newer models, start with the smallest prompt that preserves the product contract. State the outcome, success criteria, allowed side effects, evidence rules, and output shape, and add step by step process only where the exact path matters. Source: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.5.md
38. Control agentic eagerness on purpose. Lower reasoning effort, clear exploration criteria, and a tool call budget make an agent faster and narrower. Higher effort and persistence instructions make it dig deeper and ask fewer questions. Source: https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide
39. For literal instruction following models, say plainly that the agent should keep going until the task is resolved, should use tools instead of guessing about files or data, and should plan where planning helps. Then validate the change with evals. Source: https://developers.openai.com/api/docs/guides/latest-model/gpt-4.1.md
40. For voice agents, replace broad guidance with clear trigger, action, and exception rules. Define confirmation boundaries before write actions, keep prompt sections short and labelled, and remove overlapping absolute rules unless they are truly required. Source: https://developers.openai.com/api/docs/guides/voice-prompting.md
41. Diagnose before you pull a lever. Prompting, retrieval, and fine-tuning solve different problems, so a fixed order misleads. If the model lacks current or private knowledge, fix context. If it knows the facts but behaves inconsistently, fix behaviour. Measure with evals either way, and note that self-serve fine-tuning shut down on 15 December 2026, so that lever now needs a different route. Sources: https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy.md and https://developers.openai.com/api/docs/deprecations.md
42. Grow capability incrementally. Start with a single agent, add tools one at a time, and split into many agents only when evidence says the single agent cannot carry the logic or the tool set. Complexity added before it is needed is complexity you must evaluate and maintain. Source: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/

43. Append to the conversation, do not rewrite its head. The prompt cache matches from the beginning, so changing the prefix cuts cache reuse from that point on, and newer frontier models drop reasoning items that follow a prefix change. Put stable instructions first and new material last. Source: https://developers.openai.com/api/docs/guides/keep-prefix-unchanged.md
44. Defer large tool sets instead of loading every definition up front. Tool search loads tools into context only when needed, which cuts tokens and cost, and discovered tools land at the end of context so the cache survives. Keep namespace descriptions concise for choosing, and put detailed guidance in the function description for correct use once loaded. Source: https://developers.openai.com/api/docs/guides/tools-tool-search.md
45. Treat a remote MCP server as code you are trusting with your context. A malicious server can exfiltrate anything that enters the model context. Import only the tools you need with an allowlist, require approval for sensitive calls, and skip approvals only for servers and tools you have decided to trust. Source: https://developers.openai.com/api/docs/guides/tools-connectors-mcp.md
46. Assume agent generated code can reach whatever its environment can reach: files, credentials, and network. Isolate workloads from each other, separate users who must not share data, allow outbound traffic only to approved endpoints, and remember that automatic review does not replace network and credential controls. Source: https://developers.openai.com/api/docs/guides/agents-api/environments/security.md
47. Give each run its own budget, because organisation and project spend limits cannot tell you whether one task can afford its next request. Before each model request, count input tokens and reserve the most the response could cost. Stop before a request would exceed what remains, and return unused reserve after each reply. Source: https://developers.openai.com/cookbook/articles/per_run_spending_controller_responses_api.md
48. Close the improvement loop with evidence, not impressions. Capture traces, add human and model feedback, turn that feedback into evals you can rerun, rank the next harness changes by that evidence, and ship them as a reviewed change set behind a promotion gate. Source: https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop.md
49. Grade single runs, then look across runs. Recurring behaviour patterns across a population of traces show failures that one trace hides, such as a trigger firing for the wrong class of case. Find the pattern, then drill into one high impact instance to decide where a human should inspect next. Source: https://developers.openai.com/cookbook/examples/partners/macro_evals_for_agentic_systems/macro_evals_for_agentic_systems.md
50. Separate the worker from the checker where judgement is needed. Define success criteria, let a separate evaluator check the finished work against them, feed specific fixes back for revision, and cap the cycle at a set number of evaluations. Use plain tests where a test can decide, and an evaluator only where the check needs judgement. Source: https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes.md
51. Store long term memory as structured state, not as an ever growing pile of facts. Authoritative fields with clear precedence between global and session scope support belief updates, conflict resolution, and duplicate removal. Fact accumulation by semantic search alone goes brittle when facts change or override each other. Source: https://developers.openai.com/cookbook/examples/agents_sdk/context_personalization.md
52. Compact long conversations on a token threshold, and replay the returned items in order. The compaction item is opaque and encrypted, carries prior state and reasoning forward in fewer tokens, and is not meant to be read by people. With store set to false, server side compaction stays friendly to zero data retention. Source: https://developers.openai.com/api/docs/guides/compaction.md
53. Route work by urgency. Long multi step runs belong in background mode, with a webhook to learn when they finish, signature checks on incoming events, and a cancel path. Jobs that can wait belong in the Batch API, which trades a 24 hour completion window for about half the cost and separate rate limit headroom. Sources: https://developers.openai.com/api/docs/guides/background.md and https://developers.openai.com/api/docs/guides/batch.md
54. Cut delay by removing work before tuning the model. Make fewer requests, send fewer input tokens, generate fewer output tokens, parallelise independent calls, and stream so users wait less. Measure time to first token and end to end time separately, and do not default to a language model where plain code is faster. Source: https://developers.openai.com/api/docs/guides/latency-optimization.md
55. Write skill descriptions for discovery. During discovery the model sees only the skill name and description, so the description must say both what the skill does and when to use it, in concrete terms. Keep main instructions in the skill file and supporting detail in files the skill points to. Source: https://developers.openai.com/api/docs/guides/tools-skills.md
56. Design functions like a public interface. Make them predictable and intuitive, turn strict mode on so calls reliably follow the schema, and constrain choice with allowed tools or a forced tool where the workflow already knows the answer. Turn parallel calls off where calls depend on each other or duplicates would cause harm. Source: https://developers.openai.com/api/docs/guides/function-calling.md
57. Build eval sets with typical cases, edge cases, and adversarial cases, and have domain experts label them. Hold out a reference set for scoring so tuning does not quietly memorise the test, and set target metrics before you run and compare. Source: https://developers.openai.com/api/docs/guides/evaluation-best-practices.md
58. Work red team findings like defects with a lifecycle. Verify each finding against the rules of your own application, because a refusal that repeats private data still discloses it. Record why a false positive grade was wrong, document any risk you choose to accept, reopen findings that recur, and resolve execution errors before trusting a pass rate. Source: https://developers.openai.com/api/docs/guides/promptfoo-reports.md
59. Know what the platform keeps by default. API data is not used for training unless you opt in, abuse monitoring logs can retain prompts and responses for up to 30 days, and response objects are saved for 30 days by default. Set store to false or confirm zero data retention eligibility per endpoint before sending sensitive work. Sources: https://developers.openai.com/api/docs/guides/your-data.md and https://developers.openai.com/api/docs/guides/conversation-state.md
60. Make web search answers checkable. Choose the workflow by question, quick lookup for a specific fact or longer research for a broad one, filter domains where the source set matters, and show inline citations as prominent clickable links wherever results are displayed. Source: https://developers.openai.com/api/docs/guides/tools-web-search.md

## Conflicts and dated advice to flag

- Agent Builder and hosted Evals are gone, not winding down. Both shut down on 30 November 2026, after a wind down notice dated 3 June 2026. The same shutdown took Datasets, the prompt optimizer, and graders for eval workflows. Older posts still present them as the main path. Current docs point to the Agents SDK or ChatGPT Workspace Agents for workflows and Promptfoo for evals. ChatKit remains available. Sources: https://developers.openai.com/api/docs/guides/agent-builder.md and https://openai.com/index/introducing-agentkit/ and https://developers.openai.com/api/docs/guides/evals.md and https://developers.openai.com/api/docs/deprecations.md
- The Assistants API was sunset on 26 August 2026 and is no longer available. Reusable prompt objects and the prompts endpoint shut down on 30 November 2026. Any tutorial built on Assistants or prompt objects needs migration to the Responses API and code managed prompts before use. Sources: https://developers.openai.com/api/docs/assistants/migration.md and https://developers.openai.com/api/docs/guides/prompting/migrate-from-prompt-object.md
- Model names move fast and older prompting advice can mislead. The GPT-5.1 guide extract says that model is deprecated and shuts down on 1 April 2027. GPT-4.1 guidance stresses persistence and explicit tool reminders. Newer model guidance stresses outcome first prompts and removing step by step process where the path does not matter. Both can be right for their model. Do not copy prompt scaffolding from an old model guide into a new model without evals. Sources: https://developers.openai.com/api/docs/guides/latest-model/gpt-5.1.md and https://developers.openai.com/api/docs/guides/latest-model/gpt-4.1.md and https://developers.openai.com/api/docs/guides/latest-model/gpt-5.5.md
- Reasoning models and fast GPT models want different prompts. The prompt engineering guide says reasoning models plan internally and suit complex multi step work, while GPT models are faster and cheaper but benefit from more explicit instructions. One prompt style for both is a common cause of weak results. Source: https://developers.openai.com/api/docs/guides/prompt-engineering.md
- Guardrail timing advice pulls in two directions, and both sides are valid. The practical guide describes optimistic execution, where guardrails run beside the main agent and raise an exception if tripped. The current SDK guide says use blocking guardrails when cost or risk is high, and parallel guardrails when delay matters more. Pick by risk, not by habit. Sources: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/ and https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md
- The practical guide names older models in examples, such as o1 and o3-mini for generating instructions and gpt-4o-mini in a guardrail diagram. The patterns still hold. The model names and prices do not. Check the current model guide and deprecations page before copying any example. Sources: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/ and https://developers.openai.com/api/docs/deprecations.md
- Cookbook material ages at different speeds. The scrape archived 259 archive recipes alongside current ones, and OpenAI warns that archive recipes may reference outdated models or APIs, including surfaces that have since shut down. Sample prices and limits inside recipes can also be invented for illustration, as the spending controller recipe states about its own numbers. Check the date, model, and API surface in any recipe before you build on it. Source: https://developers.openai.com/cookbook/archive
- Self-serve fine-tuning shut down on 15 December 2026, ahead of the original 6 January 2027 cutoff for new jobs. The fine-tuning API and dashboard tab are closed, fine-tuned models follow their base model shutdown schedule, and remaining fine-tuning guidance is mostly migration and shutdown timing. Do not plan new work on self-serve fine-tuning, and check the deprecations page for what replaced it before collecting training data. Sources: https://developers.openai.com/api/docs/deprecations.md and https://developers.openai.com/api/docs/guides/vision-fine-tuning.md
- Academy badges are not certifications. The help page says a badge recognises a course pass at 80 percent or higher, and that badges and completion certificates do not guarantee eligibility for a future certification. Do not present them as professional certification. Source: https://help.openai.com/en/articles/20001270-openai-academy-courses?silentLogin=done
- Business guides are useful for adoption and use case choice, but they are sales aware material. Their customer stories and adoption claims should not be treated as neutral evidence for a technical decision. Use developer docs and your own evals for build choices. Sources: https://openai.com/business/guides-and-resources/staying-ahead-in-the-age-of-ai/ and https://openai.com/business/learn/identifying-and-scaling-ai-use-cases
- Voice guidance is changing with GPT-Live beside the Realtime API. Older realtime prompting advice still teaches confirmation boundaries and clear sections, but session handling, delegation, and migration paths now have their own guides, and the voice prompting guide notes GPT-Realtime-2 retires on 1 June 2027. Read the migration guide before extending an older voice agent. Sources: https://developers.openai.com/api/docs/guides/voice-prompting.md and https://developers.openai.com/api/docs/guides/live-migration.md
