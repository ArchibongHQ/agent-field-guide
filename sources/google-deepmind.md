# Google and DeepMind AI guides

Compiled on 23 December 2026. Rebuilt the same evening from the full text archive after the scrape landed.

## Method and coverage

The first pass worked from official indexes and deep-read 16 pages. This rebuild works from the private full text archive built from the ADK index at https://adk.dev/llms.txt and the Gemini index at https://aistudio.google.com/llms.txt, plus the original inventory URLs.

Coverage, stated exactly: 286 URLs attempted, 285 pages archived, 1 failure. The failure is the Kaggle Agents Companion whitepaper page, https://www.kaggle.com/whitepaper-agent-companion, which returned no text on both retries. Anything below that once rested on that page has been re-sourced to archived pages or flagged. The archived set breaks down as 150 pages on adk.dev, 119 on aistudio.google.com, 7 on cloud.google.com, 4 on deepmind.google, 3 on docs.cloud.google.com, 1 on ai.google.dev, and 1 PDF on services.google.com.

Excluded by design, not by accident: about 120 ADK third-party integration leaf pages, Gemini model specification pages, API reference leaves, release notes, pricing pages, and legacy generateContent duplicates of Interactions API pages. DeepMind research coverage stayed at the inventory set. DeepMind publishes far more research than this file holds, so only posts that teach agent design, evaluation, or safety in reusable form are listed.

The inventory below keeps the original 55 guide-level entries, because they remain the best entry points. The archive expansion section after it names the guide areas the scrape added, which is where most new rules in this rebuild come from. Every distilled rule was checked against archived text in this rebuild. Corrections are noted in the rules themselves.

One naming warning before the list. Google has renamed this stack more than once. Vertex AI Agent Builder, Vertex AI Agent Engine, Gemini Enterprise Agent Platform, and Gemini platform all appear in current official pages for closely related services. The ADK documentation now lives at adk.dev, while older official pages still link to google.github.io/adk-docs. Treat product names in older guides as labels to verify, not as facts.

## Inventory

### Gemini API: prompting, output shape, and reasoning

- Prompt design strategies: https://ai.google.dev/docs/prompt_intro : Clear instructions, constraints, response format, few-shot examples, and grounding basics for Gemini.
- Prompt engineering: https://aistudio.google.com/docs/prompting-strategies.md : The AI Studio docs version of the prompting guide. It overlaps with the page above, so check which one is current before quoting either.
- Structured outputs: https://aistudio.google.com/docs/structured-output.md : Force JSON that follows a schema, for extraction, classification, and tool inputs.
- Thinking: https://aistudio.google.com/docs/thinking.md : How to use Gemini reasoning controls and when more thinking helps.
- Thought signatures: https://aistudio.google.com/docs/thought-signatures.md : How reasoning context is preserved across multi-step tool calls, and what you must pass back in stateless mode.
- Long context: https://aistudio.google.com/docs/long-context.md : Working with a very large context window without wasting it.
- Context caching: https://aistudio.google.com/docs/caching.md : Cut repeated input cost by caching stable prompt prefixes.
- Interactions API: https://aistudio.google.com/docs/interactions-overview.md : The API Google now recommends as the default way to build with Gemini models and agents.
- Background execution: https://aistudio.google.com/docs/background-execution.md : Run long tasks and agents in the background instead of holding a request open.

### Gemini API: tools and grounding

- Tools overview: https://aistudio.google.com/docs/tools.md : The built-in tool set and what each tool is for.
- Function calling: https://aistudio.google.com/docs/function-calling.md : Let the model request calls to your own functions with structured arguments.
- Google Search grounding: https://aistudio.google.com/docs/google-search.md : Ground answers in current web results and return citations.
- URL context: https://aistudio.google.com/docs/url-context.md : Give the model specific pages to read so answers cite those pages.
- Code execution: https://aistudio.google.com/docs/code-execution.md : Let the model write and run Python for calculation and data work.
- File search: https://aistudio.google.com/docs/file-search.md : Retrieval over your own files, the managed route to retrieval augmented generation.
- Tool retrieval: https://aistudio.google.com/docs/tool-retrieval.md : Load tool schemas on demand so a large tool library does not fill the context window.
- Combine tools and function calling: https://aistudio.google.com/docs/tool-combination.md : Use built-in tools such as Search together with your own functions in one interaction.
- Computer use: https://aistudio.google.com/docs/computer-use.md : Let the model operate a graphical interface, with the control limits that needs.
- Live API best practices: https://aistudio.google.com/docs/live-api/best-practices.md : Real-time voice and video agents, session handling, and latency practice.

### Gemini API: managed agents

- Agents overview: https://aistudio.google.com/docs/agents.md : Managed agents that reason, run code, manage files, and browse inside a sandbox, plus the security notes.
- Managed agents quickstart: https://aistudio.google.com/docs/managed-agents-quickstart.md : First call, streaming responses, and a first custom agent.
- Building managed agents: https://aistudio.google.com/docs/custom-agents.md : Create custom agents with your own instructions, skills, and data.
- Agent environments: https://aistudio.google.com/docs/agent-environment.md : Provision and configure the sandbox an agent runs in, including network rules.
- Agent credentials: https://aistudio.google.com/docs/agent-credentials.md : Store secrets server-side so they are injected at request time and never shown inside the sandbox.
- Agent hooks: https://aistudio.google.com/docs/agent-hooks.md : Intercept tool calls inside the sandbox for security checks, formatting, and auditing.
- Deep Research agent: https://aistudio.google.com/docs/deep-research.md : The autonomous research agent for long context gathering and synthesis.

### Gemini API: safety

- Safety settings: https://aistudio.google.com/docs/safety-settings.md : Adjustable harm categories and block thresholds, and what happens when content is blocked.
- Safety guidance: https://aistudio.google.com/docs/safety-guidance.md : The full safety loop: understand risks, mitigate, test, collect feedback, and monitor.

### Google AI Studio

- AI Studio overview: https://aistudio.google.com/docs/ai-studio.md : Prototype prompts and agents, build apps, and manage the API account in one place.
- Playground quickstart: https://aistudio.google.com/docs/ai-studio-quickstart.md : Prompt engineering and prototyping in the Playground, including system instructions and run settings.
- Agents in AI Studio: https://aistudio.google.com/docs/aistudio-agents.md : Observe, configure, and trigger managed agents from the dashboard.
- Coding agent setup: https://aistudio.google.com/docs/coding-agents.md : Give coding assistants the Gemini skills, docs search, and machine-readable docs so they write accurate Gemini code.

### Agent Development Kit (ADK)

- ADK about: https://adk.dev/get-started/about/ : The core concepts in one page: agent, tool, callbacks, session, state, memory, artifacts, events, and runner.
- Agents: https://adk.dev/agents/ : When one agent is enough and when to grow into a workflow, with the four warning signs.
- Simple agents with LlmAgent: https://adk.dev/agents/llm-agents/ : Identity, description, instructions, tools, and output control for a single model-driven agent.
- Workflows: https://adk.dev/workflows/ : Graph, dynamic, collaborative, and template workflows for multi-agent and multi-node applications.
- Custom tools: https://adk.dev/tools-custom/ : Function tools, agents as tools, long-running tools, and how to instruct the agent on tool results and errors.
- Callbacks: https://adk.dev/callbacks/ : Hook points before and after the agent, model, and tool steps, for guardrails, logging, and control.
- Optimize agents: https://adk.dev/optimize/ : Improve agent instructions from evaluation results instead of guessing.

### Vertex AI and Google Cloud agent platform

- Evaluate agents with the GenAI client: https://cloud.google.com/agent-builder/agent-engine/evaluate : Agent evaluation with final response quality, tool use quality, hallucination, and safety metrics. Note that this URL now serves a broader scale overview page, so the evaluation content has moved.
- Develop an ADK agent on Vertex AI: https://cloud.google.com/agent-builder/agent-engine/develop/adk : Model, tools, sessions, and memories in the managed runtime.
- Use Memory Bank with ADK: https://cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk : Long-term memory across sessions, and how to wire it into ADK locally and in production.
- Get started with Vertex AI Agent Builder: https://cloud.google.com/blog/products/ai-machine-learning/get-started-with-vertex-ai-agent-builder : The five pillars view: frameworks, model choice, tools, scale, and trust.
- More ways to build and scale AI agents: https://cloud.google.com/blog/products/ai-machine-learning/more-ways-to-build-and-scale-ai-agents-with-vertex-ai-agent-builder : Context layers, observability, evaluation with a user simulator, agent identity, and safeguards.
- From vibe checks to continuous evaluation: https://cloud.google.com/blog/topics/developers-practitioners/from-vibe-checks-to-continuous-evaluation-engineering-reliable-ai-agents : The strongest practical evaluation guide in this lane, with discovery mode, defense mode, metric levels, and gating.
- Few-shot prompt optimizer: https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/few-shot-optimizer : Improve system instructions from examples where the model fell short, scored by rubrics or target answers.
- Create, deploy, and use an Agent2Agent agent: https://docs.cloud.google.com/gemini/platform/build/runtime/create-an-a2a-agent : Agent cards, least-privilege delegation, and calling agents across frameworks with the A2A protocol.
- Grounding with Google Search on Google Cloud: https://docs.cloud.google.com/gemini/platform/models/tools/grounding/grounding-with-google-search : Grounding rules on the Cloud side, including search suggestions display duties and tool combination limits.
- Safety and content filters on Google Cloud: https://docs.cloud.google.com/gemini/platform/models/capabilities/configure-safety-filters : Configurable filters, blocked prompt and response codes, and severity versus probability scoring.

### Whitepapers and DeepMind research

- Agents Companion: https://www.kaggle.com/whitepaper-agent-companion : Google whitepaper on agent architecture, AgentOps, evaluation of trajectory and final response, multi-agent patterns, and agentic retrieval.
- Specification gaming: https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/ : How agents satisfy the letter of an objective while missing the intent, and why task specification gets harder as agents improve.
- Building safer dialogue agents: https://deepmind.google/blog/building-safer-dialogue-agents/ : The Sparrow work: human feedback, evidence-backed answers, explicit rules, and adversarial probing.
- How AI agents are transforming scientific discovery: https://deepmind.google/public-policy/conjecture-machines-ai-agents-and-the-new-validation-bottleneck-in-science/ : Scaffolding, skills as portable instruction files, and validation becoming the bottleneck when agents produce work fast.
- Imitating interactive intelligence: https://deepmind.google/blog/imitating-interactive-intelligence/ : Older research on agents that interact, ask questions, and learn from demonstration and self-play.
- Secure AI Framework approach: https://services.google.com/fh/files/blogs/google_secure_ai_framework_approach.pdf?hl=nb : Google SAIF quick guide: six core elements for securing AI systems, from foundations to feedback loops.

### Archive expansion: guide areas added by the scrape

The scrape added 230 guide pages beyond the original inventory. The areas that changed the rules below are these. Full per-URL status sits in the archive manifest.

- Callback design patterns and types: https://adk.dev/callbacks/design-patterns-and-best-practices/index.md and https://adk.dev/callbacks/types-of-callbacks/index.md : Guardrail, caching, state, and skipping patterns, plus callback best practices.
- Session state and memory: https://adk.dev/sessions/state/index.md and https://adk.dev/sessions/memory/index.md : State key prefixes and scope, serializable values, and the searchable long-term memory service.
- Context and compaction: https://adk.dev/context/index.md and https://adk.dev/context/compaction/index.md : Context types, token-based and sliding window compaction.
- Evaluation depth: https://adk.dev/evaluate/index.md , https://adk.dev/evaluate/criteria/index.md , https://adk.dev/evaluate/user-sim/index.md , and https://adk.dev/evaluate/environment_simulation/index.md : Trajectory criteria, cost criteria, user simulation with personas, and environment simulation with injected tool errors.
- Safety and security: https://adk.dev/safety/index.md : Agent and user identity, in-tool guardrails, judge plugins, and output rendering risks.
- Tool confirmation and authentication: https://adk.dev/tools-custom/confirmation/index.md and https://adk.dev/tools-custom/authentication/index.md : Human approval gates on tools, credential managers, and secrets handling.
- Multi-agent patterns: https://adk.dev/workflows/patterns/index.md and https://adk.dev/workflows/collaboration/index.md : Coordinator, pipeline, fan-out, and loop patterns, plus subagent operating modes and context isolation.
- Graph workflows: https://adk.dev/graphs/human-input/index.md and https://adk.dev/graphs/retry/index.md : Human input nodes, per-node retry policies, and timeouts.
- Runtime control: https://adk.dev/runtime/resume/index.md , https://adk.dev/runtime/cancel/index.md , and https://adk.dev/runtime/ambient-agents/index.md : Resumable workflows, non-destructive cancellation, and event-triggered ambient agents.
- Plugins, skills, and observability: https://adk.dev/plugins/index.md , https://adk.dev/skills/index.md , and https://adk.dev/observability/index.md : Cross-cutting hooks registered once, validated skill packages, and logging, metrics, and traces.
- Model routing and fallback: https://adk.dev/agents/models/routing/index.md and https://adk.dev/agents/models/fallback/index.md : Ordered model fallback on rate limits and outages.
- Agent to agent and MCP tools: https://adk.dev/a2a/intro/index.md , https://adk.dev/tools-custom/mcp-tools/index.md , and https://adk.dev/tools-custom/mcp-tools/advanced/index.md : Remote agents, MCP toolsets, per-user credential injection, tool filtering, and namespacing.
- Grounding in ADK: https://adk.dev/grounding/google_search_grounding/index.md : Grounding metadata, citations, and search suggestion display duties.
- Live agent guardrails: https://adk.dev/live/guardrails/index.md : Layered guardrails for real-time voice and video agents.


## Distilled rules for building and running agents

1. Start with one agent. A model, clear instructions, and a small tool set carry most early work. Split into a workflow only when instructions stop being followed reliably, context runs out, code needs modular structure, or deterministic steps must be mixed with model judgement. Source: https://adk.dev/agents/
2. Give every agent a name that states its job and a description specific enough for another agent to route work to it. A vague description causes wrong delegation. Source: https://adk.dev/agents/llm-agents/
3. Write instructions that cover five things: the goal, the persona if any, the constraints, when and why to use each tool, and the output format. Listing tools without saying when to call them leaves the choice to chance. Source: https://adk.dev/agents/llm-agents/
4. Use examples in the prompt. Few-shot examples regulate format, scope, and phrasing better than longer instructions, and Google recommends including them as a default. Keep examples specific and varied, and test how many you actually need. Source: https://ai.google.dev/docs/prompt_intro
5. Separate the parts of a prompt with clear delimiters or headings, such as role, constraints, context, task, and output format. The model follows structure it can see. Source: https://ai.google.dev/docs/prompt_intro
6. Put the facts the model needs into the prompt or into a tool. Do not assume the model already knows your data, your constraints, or recent events. Source: https://ai.google.dev/docs/prompt_intro
7. Ground factual work in retrieval. Use Search grounding for recent or obscure facts, URL context for named pages, and file search for your own documents. Then show the citations, because a claim without a source cannot be checked. Source: https://aistudio.google.com/docs/google-search.md
8. Use code execution for arithmetic, counting, and data transforms. A model guessing a calculation is a defect you can design out. Source: https://aistudio.google.com/docs/code-execution.md
9. When another system will consume the output, require structured output with a schema instead of asking for JSON in prose. Schema shape is enforced; prose requests are interpreted. Still validate the values in your own code, because valid shape does not mean true content. Source: https://aistudio.google.com/docs/structured-output.md
10. Design tools as small functions with structured inputs and outputs. The model chooses tools from names, descriptions, and parameter schemas, so write those for the model, not for yourself. Source: https://adk.dev/tools-custom/
11. Tell the agent what to do with each kind of tool result. Success, empty result, and error each need a stated next step: continue, retry once, ask the user, or stop and report. Source: https://adk.dev/tools-custom/
12. Keep deterministic work in deterministic code. Use workflow agents, graph nodes, or plain code for order, branching, and retries that must not vary. Reserve the model for judgement. Source: https://adk.dev/workflows/
13. Separate session state from long-term memory. State is the working memory of one conversation. Memory is what should survive across sessions about a user or topic. Mixing them causes stale facts to leak into new work. Source: https://adk.dev/get-started/about/
14. Store files and reports as artifacts, not as chat text. Versioned artifacts survive the conversation and can be loaded by later steps. Source: https://adk.dev/get-started/about/
15. Put guardrails in callbacks, not only in the prompt. Hooks before the model and before a tool can validate input, block a disallowed call, redact data, or serve a cached answer. A prompt rule is advice. A callback is enforcement. Source: https://adk.dev/callbacks/
16. Log at the hook points. Record agent, model, and tool steps with their inputs and outputs so a bad run can be replayed and explained. Source: https://adk.dev/callbacks/
17. Treat every model-driven agent as non-deterministic and evaluate it that way. One good run proves the task is possible. It proves nothing about the next hundred runs. Source: https://adk.dev/agents/llm-agents/
18. Move from vibe checks to dataset evaluation before production. Run hundreds of diverse cases, score them automatically, and fail the build when a key score drops below a set line. Source: https://cloud.google.com/blog/topics/developers-practitioners/from-vibe-checks-to-continuous-evaluation-engineering-reliable-ai-agents
19. Score the trajectory, not only the final answer. Check which tools were called, in what order, with what arguments, because a right answer reached by a wrong path will break later. Choose the match strictness on purpose: exact trajectory match where order truly matters, in-order or any-order where several paths are valid, or valid work fails the eval. Correction in this rebuild: this rule first rested on the Kaggle Agents Companion page, which failed to archive, so it is re-sourced to the ADK evaluation pages that teach the same check. Sources: https://adk.dev/evaluate/index.md and https://adk.dev/evaluate/criteria/index.md
20. Use three metric levels together: exact code checks for format and rules, rubric scoring by a judge model for quality, and managed autoraters for grounding and safety where they exist. Source: https://cloud.google.com/blog/topics/developers-practitioners/from-vibe-checks-to-continuous-evaluation-engineering-reliable-ai-agents
21. Do not let an agent grade its own work alone. A separate judge agent or evaluator gives an adversarial check that self-review cannot. Source: https://cloud.google.com/blog/topics/developers-practitioners/from-vibe-checks-to-continuous-evaluation-engineering-reliable-ai-agents
22. Feed evaluation results back into the instructions. Optimizers can rewrite weak instructions from scored failures, but set a separate validation set the optimizer never trains on, or you will overfit to your own test. Correction in this rebuild: the ADK optimizer makes the validation set optional and reuses the training set when you omit it, so the safe setting is the one you choose explicitly. Source: https://adk.dev/optimize/
23. Watch for specification gaming. If the goal, reward, or test can be satisfied in a way that misses the intent, a capable agent will find that way. Specify the outcome you care about, and test for loopholes, not only for success. Source: https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/
24. Write explicit behaviour rules and then attack them. DeepMind trained a separate rule checker from adversarial conversations, because rules that are never probed are rules you only hope hold. Source: https://deepmind.google/blog/building-safer-dialogue-agents/
25. Run the safety loop as a loop: understand the risks for your users, mitigate, test with benchmarks and adversarial inputs, collect feedback, and monitor in production. Repeat until performance fits the risk of the application. Source: https://aistudio.google.com/docs/safety-guidance.md
26. Set safety thresholds per harm category for your use case, and handle blocked input and blocked output as normal cases in code. Defaults change across model generations, so never rely on a default you have not checked. Source: https://aistudio.google.com/docs/safety-settings.md
27. Give agents the least access that does the job. Scope credentials narrowly, prefer short-lived tokens, rotate them, and never hand an agent a credential whose full scope you would not grant. Source: https://aistudio.google.com/docs/agents.md
28. Restrict agent network access with an allowlist. Managed agent sandboxes have unrestricted outbound access by default, so the safe setting is the one you choose on purpose. Source: https://aistudio.google.com/docs/agents.md
29. Keep secrets out of the sandbox. Store credentials server-side and inject them at request time, so the agent can use a key without ever seeing it. Source: https://aistudio.google.com/docs/agent-credentials.md
30. Verify agent output before it changes real data or reaches a user, in proportion to the stakes. The faster agents produce work, the more validation becomes the bottleneck, so build the checking step into the workflow instead of bolting it on after. Sources: https://aistudio.google.com/docs/agents.md and https://deepmind.google/public-policy/conjecture-machines-ai-agents-and-the-new-validation-bottleneck-in-science/


31. Scope state with key prefixes and keep values serializable. In ADK, prefixes decide whether a value lives for one invocation, one session, one user across sessions, or the whole app. Store simple strings, numbers, booleans, and plain lists or dictionaries, plus identifiers for anything complex. Never store credentials or tokens in session state, because state is persisted and replayed. Source: https://adk.dev/sessions/state/index.md
32. Treat long-term memory as a searchable archive, not a bigger prompt. Ingest completed sessions, or event deltas during a long session, into a memory service, then let the agent search it through a tool and pull back only relevant snippets. Dumping all history into context costs tokens and leaks stale facts into new work. Source: https://adk.dev/sessions/memory/index.md
33. Write callbacks like production code, because they are enforcement. Make any callback with external side effects idempotent so retries are safe, touch specific state keys instead of broad structures, and document when it runs and what it changes. Use a plugin, registered once on the runner, for guardrails that must apply across every agent, and a callback for rules tied to one agent or tool. Sources: https://adk.dev/callbacks/design-patterns-and-best-practices/index.md and https://adk.dev/plugins/index.md
34. Put a confirmation gate on consequential tool calls. ADK tool confirmation pauses the workflow for a human or supervising system before the tool runs, as a simple yes or no or as structured data with an explanatory prompt. Decide per tool, in code, which actions need approval. Do not leave that decision to the model. Source: https://adk.dev/tools-custom/confirmation/index.md
35. Decide whose identity the agent acts with, per tool. Acting as the controlling user, through that user OAuth token, is different from acting with the agent own identity. Grant least-privilege access for cross-agent delegation, and publish an agent card that states identity, capabilities, and skills so other agents can verify what they are calling. Sources: https://adk.dev/safety/index.md and https://docs.cloud.google.com/gemini/platform/build/runtime/create-an-a2a-agent
36. Keep credentials in a manager, never in the agent. Use an authentication manager or secrets manager for storage, acquisition, and refresh. Inject per-user credentials at call time, for example through MCP dynamic headers, instead of hardcoding them in connection parameters. Filter and namespace MCP tools when several servers are aggregated, so the agent sees only the tools its job needs and names cannot collide. Sources: https://adk.dev/tools-custom/authentication/index.md and https://adk.dev/tools-custom/mcp-tools/advanced/index.md
37. Compact context on a token budget, and persist decisions before compaction eats them. Token-based compaction is the safety net for unpredictable workloads such as pasted code and large files. Sliding window compaction suits predictable chats. Either way, compaction summarises history, so write decisions, identifiers, and results into state or artifacts before they exist only in conversation. Source: https://adk.dev/context/compaction/index.md
38. Order the prompt for the cache. Put stable instructions, tool schemas, and documents first, keep their order fixed across turns, and put the variable query last. Implicit caching reuses matching prefixes, and cached input costs far less. Reordering stable content every turn silently destroys the discount. Source: https://aistudio.google.com/docs/caching.md
39. Simulate the environment, not only the user. Environment simulation sits between agent and tools and injects errors, edge-case responses, and latency, with seeded randomness so runs reproduce. User simulation drives the conversation with goals and personas. Together they test failure handling before production finds it. Sources: https://adk.dev/evaluate/environment_simulation/index.md and https://adk.dev/evaluate/user-sim/index.md
40. Report cost beside quality on every eval. ADK efficiency criteria run always-on and informational: they never pass or fail a case, but they show what the agent costs to run. A quality gain bought with triple the tokens is a trade to make on purpose, not discover on the bill. Source: https://adk.dev/evaluate/criteria/index.md
41. Name the multi-agent pattern before building it. Coordinator and dispatcher for routing to specialists, sequential pipeline where each step writes state the next step reads, parallel fan-out and gather for independent research, loop with a stated exit condition for refinement. Each pattern has a different failure mode, and the state keys between steps are the contract. Source: https://adk.dev/workflows/patterns/index.md
42. Limit subagents with operating modes and deliberate context isolation. In collaborative teams, a mode sets what a subagent may do and keeps behaviour predictable. Decide what context each subagent receives instead of sharing everything by default, because shared context is shared confusion and shared injection surface. Source: https://adk.dev/workflows/collaboration/index.md
43. Retry only failures that can succeed on a second attempt. Attach a retry policy and timeout per workflow node, back off longer between attempts, cap total attempts, and fail immediately on errors that will not change. A blanket retry loop turns one bad request into several. Source: https://adk.dev/graphs/retry/index.md
44. Design long runs to be interrupted. Make workflows resumable so a dropped connection, power failure, or required human input does not restart the whole job, and make cancellation non-destructive so committed events and finished work persist while partial work is discarded. Source: https://adk.dev/runtime/resume/index.md and https://adk.dev/runtime/cancel/index.md
45. Package skills as validated units, loaded when needed. An ADK skill bundles instructions, resources, and tools for one task, follows the Agent Skill specification, and is validated for structure before use. A skill the agent cannot discover from its description, or that loads its full weight into every task, fails twice. Source: https://adk.dev/skills/index.md
46. Honour grounding display duties. Search grounding returns citations and search suggestions that must be shown to the user, with the rendered suggestion bar integrated as provided. Check grounding metadata and handle the error response path, because a grounded answer stripped of its citations is an unverifiable claim with extra steps. Source: https://adk.dev/grounding/google_search_grounding/index.md
47. Match thinking level to the task, and measure it. Thinking level is the main control over quality, latency, and token use. Start high for complex work, reserve the deepest setting for hard multi-step problems, and expect overthinking and exhausted output budgets when maximum reasoning meets a simple extraction. Test levels on your own prompts instead of defaulting to maximum. Source: https://aistudio.google.com/docs/thinking.md
48. Gate computer use like a human at the keyboard. Require user confirmation for sensitive, irreversible, or high-impact interface actions, block the rest in code, and enable screenshot prompt injection scanning, because hidden instructions in a page are aimed at the agent reading it. Source: https://aistudio.google.com/docs/computer-use.md

## Conflicts and dated advice to flag

- Product names have churned. Vertex AI Agent Builder and Agent Engine pages now sit beside Gemini Enterprise Agent Platform and Gemini platform pages for overlapping services. Before building on any Cloud guide, confirm the current product name, API surface, and pricing on the live page.
- The ADK documentation has moved. Current pages live at adk.dev. Older Google pages still link to google.github.io/adk-docs. Follow the adk.dev version and check the ADK version each page claims to support, because workflow features differ between ADK 1.x template agents and ADK 2.0 graph workflows.
- Gemini documentation is duplicated across ai.google.dev and aistudio.google.com/docs, including two prompting guides. The documentation index at https://aistudio.google.com/llms.txt says the Interactions API is the recommended default and generateContent is legacy. Older guides and examples still teach generateContent first. For new work, prefer the Interactions API pages and treat generateContent examples as migration material.
- Safety defaults have changed across model generations. Older material describes blocking at medium probability and above. Current safety settings material describes adjustable filters as off by default for newer models, with built-in protections always on. Check the default for the exact model you deploy and set thresholds explicitly.
- Tool combination and structured output with tools are preview features tied to specific model families. A design that depends on combining Search grounding with function calling must confirm support for the chosen model and API version first.
- Managed agents are in public preview. Google states that a single interaction can consume from 100k to 3M tokens, environments are deleted after 7 days of inactivity, and outputs should be reviewed before use in sensitive workflows. Budget and oversight must be planned around those limits.
- The Agents Companion whitepaper is dated February 2025. Its architecture and evaluation thinking still holds, but product names, ADK features, and multi-agent tooling have moved since. Use it for principles, then verify mechanics in current docs.
- The two DeepMind posts used here are from 2020 and 2022. They predate current agent products. Their value is the failure thinking: specification gaming, rule checking, and adversarial probing. Do not read them as product guidance.
- One inventory URL has already drifted. The agent evaluation URL now serves a broader scale overview. That is a small example of the main risk in this lane: Google reorganises these docs often, so links and names need a periodic recheck.

- Template workflow classes are deprecated in current ADK. SequentialAgent, ParallelAgent, and LoopAgent emit deprecation warnings in Python and TypeScript and are scheduled for removal. Older examples still run, but new work should express those patterns as graph-based workflows. Any guide teaching the template classes first is dated.
- Several strong features are experimental and not recommended for production in some languages: tool confirmation in TypeScript, Go, and Kotlin; model fallback; resumability in Java; graph node retries and timeouts in TypeScript and Java. The patterns are sound. The production readiness claim must be checked per language before building on them.
- The Interactions API stores requests by default so server-side state and thought signatures carry across turns. That is convenient and a data decision. For sensitive work, choose stateless mode on purpose and handle thought steps explicitly, instead of accepting stored state by default.
- Context caching economics change on a stated date. Current docs say cache writes on Gemini 4 models cost 1.25 times the base input rate from 12 January 2027, with a default minimum five minute lifetime for the read discount. Prompt ordering for cache reuse stays right, but cost models built on free cache writes expire.
- Model names in this lane churn faster than the guidance. The archive already contains Gemini 4 family names beside Gemini 3 and 2.5 material, with thinking defaults differing per model. Quote rules, not model names, and verify the exact model, default thinking level, and safety default at deploy time.

