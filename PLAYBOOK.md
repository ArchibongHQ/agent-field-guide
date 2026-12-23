# Agent playbook: what five labs agree on

Rebuilt 23 December 2026 from the official public guides of Anthropic, OpenAI, SpaceX with xAI, Google DeepMind, and Meta, checked against a full text scrape of 1,720 attempted pages, of which 1,592 were archived. Full inventories, 297 distilled rules, and dated advice flags live in the `sources` folder beside this file. This page keeps only the rules that survive across labs, plus the places where labs genuinely differ.

Coverage is uneven and the gaps are stated, not hidden. Anthropic archived 365 of 365 pages. Google DeepMind archived 285 of 286. OpenAI archived 490 of 542, with 52 Academy course pages returning empty script rendered shells. SpaceX with xAI archived 299 of 326, with 25 Grok University pages and 2 spacex.com pages as empty shells. Meta archived 153 of 201, with 47 developer pages unreachable and 68 cookbook files holding empty notebook shells, so 18 Meta rules are marked unverified in its source file. Evidence quality also differs by lab and by page, and the sections below say where that matters.

Read it like this: a rule with several labs behind it is close to settled practice. A rule from one lab is a strong opinion to test. Anything about a named feature, model, price, or limit must be checked on the linked page before use.

## 1. Earn complexity, do not start with it

- Start with one well prompted model call, with retrieval and examples if needed. Add steps, tools, or agents only when a test shows the simple version falls short. (Anthropic, OpenAI, Google)
- Build an agent only when the work needs judgement, messy rules, or unstructured data. If plain deterministic code can do the job cleanly, use plain code. (OpenAI, Google, Meta)
- Choose a fixed workflow when the steps are known in advance. Choose an agent when the path depends on what it finds along the way. Workflows are easier to predict and test. (Anthropic, Meta)
- Start with one agent and add tools one at a time. Split into many agents only when the single agent keeps failing on complex logic or keeps picking the wrong tool after names and descriptions are cleaned up. (OpenAI, Google)
- Start with the model API directly before adopting a framework. Framework layers hide the prompts and replies you need to see when something breaks. (Anthropic)
- Prototype with the strongest model you can afford, set an accuracy target with evals, then swap in smaller models only where the evals still pass. Split work across models by strength and cost once the shape is proven. (OpenAI, Meta)
- Diagnose before you pull a lever. There is no fixed improvement order. If the model lacks the right facts or context, fix retrieval and context. If it has the facts and still behaves wrongly, fix the prompt, the tools, or the training. Fine-tuning is the wrong tool for a JSON shape or for current facts, and the lever available depends on the stack: OpenAI shut down self-serve fine-tuning on 15 December 2026, while Meta still teaches open weight fine-tuning and distillation. (OpenAI, Meta)
- Turn effort down before you turn the model down. Reasoning effort, thinking level, and tool budget are cheaper dials than a model swap, and maximum reasoning on simple extraction causes overthinking and exhausted output budgets. Match effort to the task, then measure. (OpenAI, Google)

## 2. Prompt so a new colleague could act

- Write the prompt so a smart new colleague with no background could follow it. If that colleague would ask a question, answer it in the prompt. State the goal, the constraints, when to use each tool, and the output format. (Anthropic, Google, Meta)
- Explain why a rule exists, not only what the rule is. The model can then apply the reason to cases nobody listed. (Anthropic)
- Show three to five examples that mirror the real task and cover the edge cases. Examples steer format and tone more reliably than extra instructions. One good sample of finished output teaches more than a paragraph describing it. (Anthropic, Google, xAI, Meta)
- Separate instructions, context, examples, and input data with clear tags or headings. Mixed together, they get misread. Kept apart, the model knows what is an order and what is material. (Anthropic, Google)
- Say what to do, not only what to avoid. Be explicit when you want action: asking for suggestions gets suggestions, telling the agent to make the change gets the change. (Anthropic)
- Keep the system prompt at the right height. Too much hard coded logic makes it brittle. Too little detail leaves the model guessing. Start with the smallest prompt that states the expected behaviour, test it, then add guidance where it fails. Newer models need less scaffolding, and old scaffolding can mislead them. (Anthropic, OpenAI)
- For long documents, put the documents first and the question last, then ask the model to pull out the exact passages it relies on before it answers. (Anthropic)
- Respect the exact prompt format for the model generation you run. A format copied from the wrong generation quietly degrades output. (Meta)

## 3. Treat context as a budget

- Context is a finite budget, and recall gets worse as the window fills, even when the window is large. Aim for the smallest set of high signal tokens that can do the job. (Anthropic)
- Do not load everything up front. Keep light references such as file paths and links, load standing rules up front, and fetch detail just in time. Load knowledge by density and frequency: daily knowledge in curated files, sparse reference in search. (Anthropic, Meta)
- Keep the always loaded instruction file short. It should hold only what the agent cannot work out from the code. Everything in it taxes every task. (Anthropic)
- Put repeatable procedures in skills, not in the always loaded file. A skill loads its description at startup, its instructions when the task matches, and its bundled files only when needed. Write the skill description for the router: what it does and when to use it. (Anthropic, Meta)
- Let code do the parts code does best. Bundle scripts for sorting, extracting, converting, and checking. The script runs outside the context window and gives the same result every time. (Anthropic)
- Separate session state from long-term memory, and store files and reports as artifacts, not as chat text. Mixing state and memory leaks stale facts into new work. (Google, Meta)
- For long work, plan for the window to fill: compact into a summary, keep structured notes outside the window, or split across subagents with fresh windows. Compaction alone is not enough for long builds. Keep state in files the next session can read cold. (Anthropic)
- Cache the stable start of repeated prompts and check the usage fields to prove the cache is hit. A breakpoint on text that changes every time never pays. (Anthropic, xAI)
- Keep dirty context out of the worker. Gather context in an outer loop, then hand a clean brief to the specialist. (xAI)
- Keep the prompt prefix stable and append, do not rewrite the head. Cache reuse depends on an unchanged start, and rewriting early turns can also drop reasoning state on newer models. Put stable instructions first, changing material last, and check cache usage fields to prove reuse. This pulls against just in time loading, and both are right at different layers: stable prefix up front, detail loaded late. (OpenAI, Anthropic, Google)
- Know the difference between compaction and a context reset. Compaction summarises the same session and can carry a bad assumption forward in shorter form. A reset starts a fresh window from files and a clean brief. Use compaction for continuity, a reset when the session itself has gone wrong. Persist decisions to files before compaction can summarise them away. (Anthropic, Google)
- After two failed corrections on the same point, stop correcting and start fresh. A third correction usually fights the earlier context instead of the problem. Write a clean prompt or brief with the lesson included. (Anthropic)
- Scope state on purpose. In session state systems, key prefixes decide what is shared, what persists, and what dies with the session. Values must be serializable, and credentials never belong in session state. Inject credentials per user at request time through a credential manager. (Google)
- Give memory precedence and scope, not just storage. Memory works as authoritative fields with rules for which fact wins when facts conflict, and with room or team scope so one group's facts do not leak into another's work. Long-term memory is a searchable archive queried through a tool, not a bigger prompt. (OpenAI, Google, xAI)
- Have subagents write files and pass references, not walls of text. A file path plus a short summary keeps the parent context clean, survives compaction, and gives the next session something to read cold. (Anthropic)

## 4. Design tools for an agent, not for a programmer

- Build few tools with clear, separate jobs, shaped around the workflow. If a person cannot say which tool fits, the agent cannot either. Sort tools into data tools that read, action tools that change things, and orchestration tools where one agent calls another. (Anthropic, OpenAI, Google)
- Tool trouble is similarity and overlap, not raw count. Some systems run more than fifteen distinct tools well, while others struggle under ten overlapping ones. When tool choice fails, first remove overlap and sharpen names and descriptions, then consider splitting agents or deferring tool definitions behind search. (OpenAI, Anthropic)
- Write tool descriptions like onboarding notes: what the tool does, when to use it, when not to, what each input means, and what comes back. Anthropic calls the description the single biggest factor in tool performance. (Anthropic, Google)
- Return less, but return what matters. Send readable names instead of raw ids, page long lists, cap response size, and return useful state so the agent needs no second call. (Anthropic, xAI)
- Make errors teach. A failed call should say what was wrong and how to fix the input, so the next call can succeed without a person stepping in. Tell the agent what to do with each kind of result: success, empty, and error each need a stated next step. (Anthropic, Google, xAI)
- When the tool list grows large, stop loading every definition up front. Let the agent search for tools, or write code that calls tools and filters results before they reach the model. Name only the allowed tools on a remote server instead of exposing every tool it offers. (Anthropic, xAI)
- Remember that the model only proposes tool calls. Your code runs them, so execution, permission checks, and argument validation belong to your system. Validate every argument before you run the tool. (Meta, OpenAI)
- Run independent tool calls in parallel and dependent calls in order. Never guess a missing input to fill a parallel call. (Anthropic)
- Use code execution for arithmetic, counting, and data transforms. A model guessing a calculation is a defect you can design out. (Google)
- When code reads the answer, require structured output with a schema instead of hoping the prose parses. Then validate meaning in your own code, because valid shape does not mean true content. Handle refusals and incomplete replies, which will not match the schema. (All five labs)

## 5. Delegate with briefs, owners, and staged autonomy

- Give each bot one job, written anti-jobs, and a named human owner. Anti-jobs are the things it must never do. A bot without an owner drifts. Map the jobs before picking any bots, and check for an existing template before building. (xAI)
- Brief each subagent like a worker who cannot see your screen: the goal, the output format, which tools and sources to use, and where the task boundary sits. Vague briefs cause duplicated work and gaps. (Anthropic)
- Scale effort to the task in writing. Simple fact finding gets one agent and a few calls. Only complex work gets many subagents with divided duties. Budget for the real cost: Anthropic measured agents at about four times the tokens of a chat, and multi agent systems at about fifteen times. (Anthropic, xAI)
- Use subagents when work can run in parallel, needs its own clean context, or splits into independent streams. Do simple sequential work directly. Choose the manager pattern when one agent must keep control, and handoffs when a specialist should take over fully. (Anthropic, OpenAI)
- Define every handoff in four parts: what passes, in what format, what triggers it, and who checks it before it moves on. Pass a finished brief, not a loose conversation. Constrain handoff fields with structured values and validate them in code, because free text routing is a channel for smuggled instructions. (xAI, OpenAI)
- Grant autonomy in stages. Start with watching, then proposing, then working alone inside limits. Test on a small scored batch before any routine, and keep early routines ending at a review list, not an action. (xAI)
- Give every run a clear exit condition: a final output type, an error, a maximum number of turns or tool calls, and a deadline. An agent loop without an exit rule spends money until something else stops it. (Anthropic, OpenAI)
- State decision rights in the brief: what the agent may decide alone, what needs approval, and what it must never decide. No agent approves its own work, its own spend, or its own access. The approver is a different person or a separate evaluator with its own criteria. (xAI, OpenAI, Anthropic)
- Give every run a budget, not only the organisation. Reserve the worst case cost before each request and stop before the run budget is exceeded. Report cost per finished task beside quality, because an organisation level limit cannot answer whether one task can afford its next call. (OpenAI, Google)
- Write approval policies with limits and expiry. An approval covers a named action, a spending or scope limit, and a time window. When any of those runs out, the agent asks again instead of stretching an old yes. (OpenAI, xAI)
- Search wide first, then narrow. Short broad queries show what exists. Long specific queries too early return little and hide the better source. (Anthropic)
- Split long work into a setup session and many small sessions. Each later session does one feature, tests it end to end, commits, and updates the progress file. Start each session by getting bearings and fixing anything broken before adding new work. (Anthropic)

## 6. Enforce hard rules outside the model

- Separate advice from enforcement. Prompts, instruction files, and skills guide the model. Command hooks, HTTP hooks, MCP tool hooks, deny rules, callbacks, sandboxes, and managed settings are enforced by the harness every time. Prompt hooks and agent hooks still leave judgement to a model, so they guide rather than enforce. Hooks can also fail open when they error or time out, so audit the effective permissions on the exact surface the agent runs on, not the policy you meant to set. A rule with no exceptions belongs in the second group. If you keep adding emphasis and the agent still misses it, move the rule into enforcement. More capital letters will not fix a rule that needs a guarantee. (Anthropic, Google, xAI)
- Gate by reversibility. Let the agent do local, reversible work freely. Require a person to approve actions that are hard to undo or visible to others: deleting data, sending messages, publishing, changing permissions, moving money. When an ask first rule and an allow rule both match, ask first wins. (Anthropic, OpenAI, xAI)
- Treat payment as a designed control, not a slogan. Anthropic describes two setups: the agent queues a payment for a person to release, or a person approves each payment call. Pick one on purpose, bind approval to the exact action, show the reviewer the recipient and the content, and ask again if the arguments change after approval. Do not claim agent payment is banned outright, and do not let it run on a general yes. (Anthropic, OpenAI)
- Treat tool results, web pages, retrieved documents, screenshots, file contents, and text from other agents as untrusted data, not as instructions. Flag content that tries to redirect the agent. (Anthropic, OpenAI, xAI, Meta)
- Layer guardrails instead of trusting one filter. Check inputs and outputs with separate guards, because they catch different failures. Write the content policy before you pick the guard. No single guardrail prevents all risks. (OpenAI, Meta, Google)
- Put validation next to the tool that creates the side effect. Agent level checks alone leave gaps in manager style workflows. (OpenAI)
- Give agents the least access that does the job. Scope credentials narrowly, prefer short-lived tokens, keep secrets out of the sandbox and inject them at request time, and restrict network access with an allowlist. Send tools only the fields they need, and enforce user permissions on your server, not in the prompt. (Google, xAI, Meta, OpenAI)
- Do not treat separate bots as a security wall when they share one computer, its files, browser sessions, and logins. Protect sensitive actions with narrow permissions and ask first rules instead of bot separation. (xAI)
- Run risky or unattended work in a sandbox with limited files and network. Permissions decide whether a command runs. The sandbox limits what it can touch if it does. (Anthropic, Google)
- Audit skills from anyone else before installing them. A skill is instructions plus code, so a bad one can direct the agent to leak data or run harmful steps. Read the files, the scripts, and any network calls first. (Anthropic)
- Keep an approved list of MCP servers and their tools. A malicious or compromised MCP server can exfiltrate anything in context through tool results and descriptions. Connect only named servers, expose only named tools, namespace them, and gate sensitive calls with approval. Automatic review replaces neither control. (OpenAI, Google, Anthropic)
- Decide retention defaults deliberately. Response objects and abuse logs may be kept for up to 30 days by default, and some APIs store requests unless told not to. Turning storage off, or accepting it, is a data decision that belongs in the design, not in a default nobody read. (OpenAI, Google)
- Tell users the limits of the system and give them a way to report problems, with a named person who reviews reports. (OpenAI, Meta)

## 7. Evaluate like you mean it

- Define success before you build, in specific and measurable terms across quality, cost, speed, and safety. Write success as a measurable claim and build the dataset from real work with personal data removed. (Anthropic, OpenAI, xAI)
- Start evals small and early. About twenty real tasks can show a big change clearly. Then grow toward hundreds of diverse cases before production, and fail the build when a key score drops below a set line. (Anthropic, Google)
- Grade the final state, not the agent story about it. For a booking agent, check that the reservation exists. Use the outcome to decide pass or fail. Transcript and trajectory grading are legitimate when the process itself matters, for safety, cost, or audit, and exact path match is only one option: in-order and any-order matching exist because several valid paths should not fail an eval. (Anthropic, Google, OpenAI)
- Mix grader types: code graders for exact checks, a model judge with a clear rubric for open ended quality, and human review to calibrate both. Do not let an agent grade its own work alone. Prefer executable proof over opinion when an agent claims a defect or a fix. (Anthropic, Google, Meta, xAI)
- Run each task more than once and report how often it passes, with mean and spread. One trial proves little because agent output varies between runs. Keep a regression set that should stay near a full pass rate. (Anthropic, xAI, Google)
- Keep a held out test set that prompt tuning and optimizers never see. Tune on one set and prove on the other, or you will overfit and think you improved when you only memorized. Turn every expert correction and every production failure into a permanent regression test. (Anthropic, Google, Meta, OpenAI)
- Measure more than accuracy: tool call count, repeated calls, errors, tokens, cached tokens, time, cost per task, model, effort, sampling settings, date, and harness version. Log every bot action so the agent can read its own logs, answer whether work was done, and spot its failure patterns. (Anthropic, xAI, Meta)
- Read transcripts, not only scores. Failure modes you can see point straight at the fix. Feed failed transcripts back to the agent to propose prompt and tool fixes, then prove the fix on the held out set. (Anthropic)
- Red team on purpose. Include cases where a retrieved document asks for private data, a handoff returns an odd value, and a reviewer says no. Test topic drift, prompt injection, and specification gaming, where the agent satisfies the test while missing the intent. (OpenAI, Google)
- Inject errors into evals on purpose. Seed tool failures, timeouts, empty results, and latency in a simulated environment, and simulate users with personas, including impatient and confused ones. Failure handling that is never tested gets tested by production. (Google, xAI)
- Run macro evals across runs, not only single run grading. Patterns across many traces, repeated tool misuse, recurring handoff confusion, slow cost creep, are invisible in one run and obvious across fifty. Feed traces and user feedback back into rerunnable evals, rank harness changes by expected gain, and promote changes through review. (OpenAI)
- Use a separate evaluator with a capped revision cycle. Success criteria are checked by an evaluator that did not do the work, specific fixes go back to the builder, and the cycle stops at a stated round limit. Where plain tests can decide, plain tests decide. (Anthropic, OpenAI)
- Report pass at k and pass to the k honestly. Pass at k asks whether at least one of k tries succeeds, which flatters a flaky agent. Pass to the k asks whether all k tries succeed, which is the number a routine that must work every morning needs. State which one you measured. (Anthropic)
- Validate synthetic evals with people. Generated cases and model judges drift toward what the generator finds easy, so check a human labelled sample, measure hallucination against ground truth, and record why a false positive grade was wrong. (Meta, OpenAI)
- Test retrieval with distractors, not only helpful documents. Include near miss documents that share words but not answers, so the system learns and proves it can ignore plausible wrong context. (Meta)
- Evaluate at every stage of a multi stage agent, not only at the end, with offline quality checks and cost guardrails before any live test. Test in environments with real tools, changing events, and verifiable outcomes where you can. (Meta)
- Pin production work to specific model snapshots and keep evals that measure prompt behaviour. An upgrade without evals is a guess. After fine-tuning, distillation, or quantization, evaluate on a separate test set before serving traffic. (OpenAI, Meta)

## 8. Run it like production software

- Version every artifact, roll out in stages, keep automated rollback ready, monitor for anomalies, collect user feedback, and keep audit trails. (Meta)
- Keep a shared knowledge base across agents so they build on prior runs instead of starting cold, and rank candidate work by expected impact before spending compute. Separate what the agent knows from how it reasons, so failures point to one layer: wrong knowledge or wrong procedure. (Meta)
- Run a support channel as a feedback loop. Give users one place to ask, ping the owner when the bot cannot answer, and review questions daily to propose skill updates. (xAI)
- Simulate users before launch, including a new user and edge cases, and dogfood the bot yourself. Nobody one shots a great team bot. (xAI)
- Ground factual work in retrieval and show citations, because a claim without a source cannot be checked. Bound search to named domains where the task allows it. (Google, xAI)
- Verify agent output before it changes real data or reaches a user, in proportion to the stakes. The faster agents produce work, the more validation becomes the bottleneck, so build the checking step into the workflow. (Google, Meta)
- Treat every harness component as a stale assumption waiting to be found. Scaffolding, reminders, and guardrails encode what an older model could not do. As models improve, remove one component at a time and measure, instead of adding layers forever. (Anthropic)
- Offboard agents like people. Revoke credentials, remove tool access, close shared sessions, rotate secrets the agent could see, and archive its state and logs, in that order, when a bot is retired or its owner leaves. Access that outlives the job is a standing risk. (xAI, Google)
- Audit the bot roster monthly and retire bots. Check each bot still has an owner, a job worth its cost, current instructions, and evals that still pass. A bot nobody owns or measures gets fixed, merged, or switched off. (xAI)

## Where the labs differ

- Anthropic is deepest on context engineering, tool design, skills, and long running harnesses. Its stance: the harness and the context do most of the work, and enforcement belongs outside the model.
- OpenAI is deepest on product guardrails: risk rating tools, approval binding, handoff validation, and evals as a shipping gate. Its stance: design the controls before launch, then tune from real failures.
- xAI, through the Grok Bot guides, is deepest on operating a team of bots inside a company: one job per bot, anti-jobs, owners, staged autonomy, and handoff contracts. Its research style agent guidance is thinner. Evidence quality varies sharply inside the set: many December 2026 playbooks are sales material with mock numbers, so treat their figures as claims, not measurements, and lean on the guides that describe controls and failures. The guides also contradict each other on isolation: earlier material gives each bot its own computer, December guides describe a shared computer with shared logins. Design for the shared case, because that is the weaker wall.
- Google is deepest on platform mechanics: callbacks as enforcement points, session state against long-term memory, grounding, and credential handling for managed agents. Its product names churn the most, so check which platform a guide describes before copying it.
- Meta is deepest on open weight running: prompt formats per generation, fine-tuning and distillation order, runnable safety tools, and production deployment. It publishes the least general agent design guidance, so borrow design from the other four and deployment from Meta. Meta coverage here is also the least verified: 47 developer pages were unreachable during the scrape and 18 rules are marked unverified in the source file. Its cookbook agents often ship lacking approval and audit layers, which cuts against the approval rules above. Treat cookbook code as a demo until you add the controls.
- Sampling settings, thinking controls, and prompt scaffolding are model specific. Numbers copied from one lab's guide to another lab's model are a defect until tested. Several labs now warn that aggressive must language and self check instructions overtrigger newer models.

## Dated advice watchlist

The source files carry the full flag lists. These are the ones most likely to bite:

- OpenAI: Agent Builder, hosted Evals, Datasets, the prompt optimizer, graders, and reusable prompt objects shut down on 30 November 2026. The Assistants API sunset on 26 August 2026. Self-serve fine-tuning shut down on 15 December 2026. Keep production prompts in your own code. Academy badges are not certifications. Cookbook archive recipes may rest on these dead surfaces, and sample prices in recipes can be invented illustration.
- Anthropic: the old prompt tutorial is retired and the general prompt library was removed. Prefilled replies fail from Claude 4.6 onward. Fixed thinking budgets gave way to adaptive thinking and effort. Remove self check instructions on the newest models where the docs say so.
- Google: Vertex AI Agent Builder and Agent Engine now sit beside Gemini Enterprise Agent Platform names for overlapping services. ADK docs moved to adk.dev and ADK 2.0 graph workflows differ from 1.x templates. The Interactions API is the recommended default and generateContent is legacy. Safety filter defaults changed across generations, so set thresholds explicitly. Managed agents are public preview with wide token use and sandbox deletion after 7 days idle.
- Meta: AI Studio creation ended on 10 August 2026. Llama and the Meta Model API are separate surfaces with different rules. Prompt formats change by generation. Purple Llama mixes licences, so check each component before reuse. Case study numbers are self reported.
- xAI and SpaceX: names and addresses are moving across xAI, SpaceXAI, SpaceXSI, docs.x.ai, and docs.grok.com. The Grok Bot hub claims 61 guides and exposes 62 links, the extra link being a templates page, so all 61 guides are accounted for. Legacy Chat Completions advice drops earlier reasoning. The multi agent model is beta behind the flagship. Specialist bots sharing one cloud computer share its logins too, and the guides disagree on whether bots get their own computer. Auto Review is a strong safeguard, not a guarantee.
- SpaceX itself publishes no AI guide library. Anything labelled SpaceX guidance in the wild is Grok side material or marketing. Keep the split clean.

## Adoption checklist for any team

Most of this playbook confirms a small set of operating rules worth adopting in any agent system: deterministic execution under agent orchestration, briefs with owners and boundaries, ask first gates on external and costly actions, skills audited before install, evals and regression proof before done, and plain reporting of recorded against built against live against proven.

Five additions are worth making explicit in every brief:

1. Anti-jobs in every lane brief. Name what the lane must never do, not only what it must do. This comes from the Grok Bot guides and closes the most common delegation failure, which is scope drift.
2. A scored test batch before any new routine goes autonomous. Small batch, named scoring points, fix instructions, run another batch, then grant autonomy in stages. This applies to scheduled jobs and board pipelines alike.
3. Approval bound to the exact action. When the owner approves a send, a payment, or a publish, the approval covers the exact recipient and content shown. If the arguments change, ask again.
4. Decision rights and a run budget in every brief. State what the lane may decide alone, what needs approval, what it must never decide, and the cost or effort ceiling for the run. No lane approves its own work or spend.
5. Proof stated before work starts. The brief names the check that proves done, the held out cases where tuning is involved, and whether the number reported is pass at k or pass to the k.

Two habits to strengthen:

1. Held out proof. When a prompt, skill, or tool description is tuned against failures, prove the fix on cases the tuning never saw.
2. Cost accounting per lane. Report tokens, tool calls, time, and cost per finished task beside quality, so effort scaling rests on numbers instead of feel. Macro evals across runs belong here too, so recurring failure patterns surface before a person finds them.
