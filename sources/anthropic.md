# Anthropic and Claude guides library

Rebuilt on 23 December 2026, from a full text scrape of 365 official Anthropic and Claude pages, every one archived. This file lists the guides and pulls out the rules that matter most for building and running agents. Every link below comes from the scrape manifest or the Claude Academy catalog. Nothing here is a copy of Anthropic text. The rules are written in plain words and checked against the archived pages.

## How this was built, and what it covers

This file was rebuilt on 23 December 2026, from a full text scrape of official Anthropic and Claude pages. The first version rested on index pages, catalogs, and close reading of the strongest guides. This version checks every distilled rule against the archived page text and corrects the rules the text did not support.

Scrape reality, from the archive manifest:

1. URLs attempted: 365. Pages archived: 365. Failures: none. The archive holds 315 Claude Academy pages, 17 Claude Platform doc pages, 14 anthropic.com posts and indexes, 14 Claude Code doc pages, 3 GitHub repositories, 1 claude.com blog post, and 1 PDF guide.
2. Claude Academy is now covered in full at catalog level: 32 courses, 131 tutorials, and 151 use cases, plus the catalog file itself. Every tutorial and use case is listed by title and link in the inventory below and archived as full text. The first version only counted the 282 tutorials and use cases. That gap is closed.
3. One page is a partial capture. The tutorial at https://academy.claude.com/tutorials/the-4-ds-of-ai-fluency-behavioral-indicators archived at only 550 bytes: an introduction and a loading marker, without the behaviour list the page promises. Treat that one page as missing until a later scrape captures it.
4. The engineering index at https://www.anthropic.com/engineering reports 30 posts. This file lists the 14 that teach agent building or agent use. The other posts were not scraped.
5. Claude Code and Platform docs are covered at guide level, not reference level. The documentation map runs to many thousands of lines. Settings, reference, and troubleshooting leaves were not scraped, and neither were help center articles, cookbook recipes beyond the evals category page, or anything behind a login or enrolment.

In total the inventory below lists 363 entries: 14 Anthropic posts, 17 Platform doc guides, 14 Claude Code doc guides, 4 cookbook and repository entry points, 32 Academy courses, 131 Academy tutorials, and 151 Academy use cases. The archive holds two more files than the inventory lists: the Academy catalog file and the engineering index page. Model names, beta headers, and prices in these guides change often. Check the linked page before you rely on a detail.

## Inventory

### Agent design: Anthropic engineering, research, and product posts

1. Building effective agents. https://www.anthropic.com/engineering/building-effective-agents. The core pattern guide. It separates fixed workflows from agents that choose their own steps, and names five workflow patterns plus the agent loop.
2. Effective context engineering for AI agents. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents. How to choose what goes into the context window, and how to use compaction, notes, and subagents on long tasks.
3. How we built our multi-agent research system. https://www.anthropic.com/engineering/multi-agent-research-system. A lead agent with parallel subagents for research, with hard lessons on delegation, effort scaling, evals, and token cost.
4. Writing effective tools for AI agents. https://www.anthropic.com/engineering/writing-tools-for-agents. How to design tools an agent can use well, and how to test them with evals before you ship them.
5. Introducing advanced tool use on the Claude Developer Platform. https://www.anthropic.com/engineering/advanced-tool-use. Tool search, programmatic tool calling, and tool use examples for agents with many tools.
6. Code execution with MCP: Building more efficient agents. https://www.anthropic.com/engineering/code-execution-with-mcp. Let the agent write code that calls MCP tools, so big results get filtered before they reach the model.
7. Equipping agents for the real world with Agent Skills. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Skills as folders of instructions, scripts, and files that load only when a task needs them.
8. Effective harnesses for long-running agents. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents. An initializer session plus one feature at a time, with a feature list, a progress file, and git history to hand work between sessions.
9. Harness design for long-running application development. https://www.anthropic.com/engineering/harness-design-long-running-apps. A planner, a builder, and an evaluator working through files on long app builds.
10. Scaling Managed Agents: Decoupling the brain from the hands. https://www.anthropic.com/engineering/managed-agents. Split the agent into a session log, a harness, and a sandbox so each part can change on its own.
11. Demystifying evals for AI agents. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents. How to grade agent work by final state and transcript, with code graders, model judges, and human checks.
12. How we built Claude Code auto mode. https://www.anthropic.com/engineering/claude-code-auto-mode. A classifier that approves routine actions and blocks risky ones, and what it still misses.
13. Managing context on the Claude Developer Platform. https://claude.com/blog/context-management. Context editing and the memory tool for long running agents, with measured gains from using both together.
14. Introducing the Model Context Protocol. https://www.anthropic.com/news/model-context-protocol. The 2024 launch post for MCP, the open standard for connecting agents to tools and data.

### Claude Platform docs: prompting, tools, context, and output

1. Prompting best practices. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. The main prompting reference for current models, including tool use, thinking, long tasks, subagents, and safety limits.
2. Features overview. https://platform.claude.com/docs/en/build-with-claude/overview. One table of platform features, useful for finding the right guide fast.
3. Define tools. https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools. Tool names, descriptions, input schemas, examples, and how to force or limit tool calls.
4. Tool reference. https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference. The full list of tools Anthropic provides, and which ones run on Anthropic servers or in your code.
5. Tool combinations. https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-combinations. Which tool pattern fits which job, from computer use down to narrow tools.
6. Computer use tool. https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool. Screenshots, mouse, and keyboard control of a desktop, with the security warnings that go with it.
7. Browser and computer use with the SDK toolsets. https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-sdk. Ready made classes that connect Claude to your browser or desktop, with approval checks you control.
8. MCP connector. https://platform.claude.com/docs/en/agents-and-tools/mcp-connector. Connect remote MCP servers straight from the Messages API, with no client of your own.
9. Structured outputs. https://platform.claude.com/docs/en/build-with-claude/structured-outputs. Make Claude return JSON that follows your schema, so your code can parse it without guessing.
10. Context editing. https://platform.claude.com/docs/en/build-with-claude/context-editing. Clear old tool results and old thinking blocks before they crowd out the work that matters.
11. Files API. https://platform.claude.com/docs/en/build-with-claude/files. Upload a file once and refer to it by id in later requests, instead of sending it again each time.
12. Prompt caching. https://platform.claude.com/docs/en/build-with-claude/prompt-caching. Reuse the processed start of a prompt to cut cost and waiting time on repeated calls.
13. Define success criteria and build evaluations. https://platform.claude.com/docs/en/test-and-evaluate/develop-tests. Write measurable success criteria first, then build tests that mirror real use.
14. Agent Skills. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview?adset_id=120251578630750235. How skills load in three levels, so detail costs context only when a task needs it.
15. Claude Managed Agents overview. https://platform.claude.com/docs/en/managed-agents/overview. Anthropic runs the agent loop, the sandbox, and the session state for you.
16. Get started with Claude Managed Agents. https://platform.claude.com/docs/en/managed-agents/quickstart. Create an agent, an environment, and a session, then stream the events back.
17. Building Effective AI Agents: Architecture Patterns and Implementation Frameworks. https://resources.anthropic.com/hubfs/Building%20Effective%20AI%20Agents-%20Architecture%20Patterns%20and%20Implementation%20Frameworks.pdf. A longer PDF guide to agent patterns, cost, security, and rollout for teams.

### Claude Code docs: running a coding agent well

1. Claude Code documentation map. https://code.claude.com/docs/en/claude_code_docs_map. The full map of Claude Code doc pages and their headings, built for agents to navigate.
2. Best practices for Claude Code. https://code.claude.com/docs/en/best-practices. Tell Claude what it cannot see, give it a check to run, and enforce hard rules with hooks and deny rules.
3. Common workflows. https://code.claude.com/docs/en/common-workflows. Short recipes for exploring code, fixing bugs, refactoring, tests, pull requests, and parallel sessions.
4. Prompt library. https://code.claude.com/docs/en/prompt-library. Copy and paste prompts for Claude Code, each with a note on why the prompt works.
5. Extend Claude Code. https://code.claude.com/docs/en/features-overview. When to use a CLAUDE.md file, a skill, a subagent, a hook, MCP, or a plugin.
6. Memory. https://code.claude.com/docs/en/memory. CLAUDE.md files and auto memory: what loads every session, where it lives, and how to keep it short.
7. Skills. https://code.claude.com/docs/en/skills. Reusable procedures Claude loads when a task matches, or when you start them by name.
8. Create custom subagents. https://code.claude.com/docs/en/sub-agents.md. Workers with their own context, prompt, tools, and model, defined in one Markdown file each.
9. Hooks. https://code.claude.com/docs/en/hooks. Scripts the harness runs at set moments, so a rule fires every time with no model decision involved.
10. Permission modes. https://code.claude.com/docs/en/permission-modes. Manual, plan, auto, and the other modes, and what each one allows without asking.
11. Security. https://code.claude.com/docs/en/security. Permission design, sandboxing, prompt injection defenses, and safe habits for untrusted content.
12. Computer use in Claude Code. https://code.claude.com/docs/en/computer-use. Let Claude open apps and work on your screen, with per app approval.
13. Get structured output from agents. https://code.claude.com/docs/en/agent-sdk/structured-outputs. Give an Agent SDK agent a JSON schema and get validated data back at the end.
14. Claude Code GitLab CI/CD. https://code.claude.com/docs/en/gitlab-ci-cd. Run Claude Code in GitLab pipelines, with secret handling and cost limits.

### Cookbook and code repositories

1. Claude Cookbook, evals category. https://platform.claude.com/cookbook/?category=Evals. Runnable recipes for tool evaluation, evaluator loops, synthetic test data, and building evals. Other categories cover tool use, agent patterns, context, and cost.
2. Claude Cookbooks repository. https://github.com/anthropics/claude-cookbooks. The same recipes as notebooks you can clone and run, grouped by capability.
3. Prompt engineering interactive tutorial. https://github.com/anthropics/prompt-eng-interactive-tutorial. Nine chapters of prompting exercises. Read the warning in the conflicts section before you use it.
4. Anthropic courses repository. https://github.com/anthropics/courses. Older notebook courses on the API, prompting, real world prompting, prompt evals, and tool use.

### Claude Academy courses

The catalog behind this list is https://academy.claude.com/assets/data/catalog.json. The 131 tutorials and 151 use cases from the same catalog are listed after the courses.

Using Claude well, for everyone:

1. AI capabilities and limitations. https://academy.claude.com/courses/ai-capabilities-and-limitations. A plain mental model of what language models can and cannot do.
2. AI Fluency: Framework and foundations. https://academy.claude.com/courses/ai-fluency-framework-foundations. The 4D framework: delegation, description, discernment, and diligence.
3. Claude 101. https://academy.claude.com/courses/claude-101. Everyday work with Claude, from first message to projects, artifacts, and connected tools.
4. Building effective human-agent teams (beta). https://academy.claude.com/courses/building-effective-human-agent-teams. Moving from one person with one agent to a team that shares agents.
5. Introduction to Claude Cowork. https://academy.claude.com/courses/introduction-to-claude-cowork. Hand multi step work to Claude in a workspace, with context and plugins.
6. Introduction to Claude Tag. https://academy.claude.com/courses/introduction-to-claude-tag. Use Claude inside Slack, steer it in channels, and correct it over time.
7. Deploying Claude Enterprise with confidence. https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence. The five rollout decisions: structure, access, governance, spend, and visibility.

AI Fluency for specific groups. Each one applies the same 4D framework to one kind of work:

8. AI Fluency for builders. https://academy.claude.com/courses/ai-fluency-for-builders. For people who own a product from problem to shipped solution.
9. AI Fluency for creative work. https://academy.claude.com/courses/ai-fluency-for-creative-work. For creative professionals who want to keep their own voice.
10. AI Fluency for educators. https://academy.claude.com/courses/ai-fluency-for-educators. Course design and teaching practice with AI in the room.
11. AI Fluency for pK-12 educators. https://academy.claude.com/courses/ai-fluency-for-k-12-educators. Classroom use that supports student learning.
12. AI Fluency for pK-12 Train the Trainer. https://academy.claude.com/courses/ai-fluency-for-pk-12-train-the-trainer. A ready to run workshop kit for training other teachers.
13. AI Fluency for nonprofits. https://academy.claude.com/courses/ai-fluency-for-nonprofits. Research, writing, data work, and adoption for mission driven teams.
14. AI Fluency for Scientists (beta). https://academy.claude.com/courses/ai-fluency-for-scientists. A structured way to bring AI into research work.
15. AI Fluency for small businesses. https://academy.claude.com/courses/ai-fluency-for-small-businesses. Customer work, back office tasks, and operations for owners and staff.
16. AI Fluency for students. https://academy.claude.com/courses/ai-fluency-for-students. Study, career planning, and honest academic use.
17. Teaching AI Fluency. https://academy.claude.com/courses/teaching-ai-fluency. How to teach and assess AI fluency in a class you lead.

Claude Code and agent skills:

18. Claude Code 101. https://academy.claude.com/courses/claude-code-101. Start using Claude Code on a real codebase.
19. Claude Code in action. https://academy.claude.com/courses/claude-code-in-action. Long hands off sessions you can steer, configure, automate, and verify.
20. Introduction to subagents. https://academy.claude.com/courses/introduction-to-subagents. Delegate work to subagents that return focused summaries from their own context.
21. Introduction to agent skills. https://academy.claude.com/courses/introduction-to-agent-skills. Teach Claude Code your standards once, in a skill it applies every time.
22. The AI-native SDLC playbook. https://academy.claude.com/courses/ai-native-sdlc-playbook. Put Claude into each stage of software delivery, with reviews that keep up.

Building with the API, tools, and MCP:

23. Claude Platform 101. https://academy.claude.com/courses/claude-platform-101. From first API call to Claude inside your product.
24. Building with the Claude API. https://academy.claude.com/courses/building-with-the-claude-api. The full course: prompting, tool use, retrieval, agents, MCP, and production patterns.
25. Tool use with the Messages API. https://academy.claude.com/courses/tool-use-with-the-messages-api. Make tool use reliable, fast, and cheaper, then add the tools Anthropic provides.
26. Give Claude the right context. https://academy.claude.com/courses/give-claude-the-right-context. Files, documents, retrieved passages, citations, caching, and staying inside the context window.
27. Introduction to evals. https://academy.claude.com/courses/introduction-to-evals. Build a small eval on your own data and choose model and prompt from evidence.
28. Introduction to Model Context Protocol. https://academy.claude.com/courses/introduction-to-model-context-protocol. Build MCP servers and clients in Python: tools, resources, and prompts.
29. Build an MCP server. https://academy.claude.com/courses/build-an-mcp-server. Connect Claude to an API through your own MCP server, then host it for others.
30. Model Context Protocol: Advanced topics. https://academy.claude.com/courses/model-context-protocol-advanced-topics. Sampling, notifications, and roots, with each protocol flow walked through.
31. Claude with Amazon Bedrock. https://academy.claude.com/courses/claude-with-amazon-bedrock. The API course again on AWS: tool use, retrieval, agents, and deployment.
32. Claude on Google Cloud. https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai. The same ground on Google Cloud, from setup to production patterns.

### Academy tutorials (131)

Every item below was archived in full text on 23 December 2026 WAT. Titles and links come from the Academy catalog. Most are beginner level product guidance, so they are listed for completeness and search, while the distilled rules draw on the ones that teach agent practice.

1. A discussion guide for the AI Fluency Index. https://academy.claude.com/tutorials/a-discussion-guide-for-the-ai-fluency-index
2. Add examples to a prompt. https://academy.claude.com/tutorials/add-examples-to-a-prompt
3. Anthropic Education Report: How people check Claude's work. https://academy.claude.com/tutorials/discernment-toolkit
4. Anthropic Education Report: The AI Fluency Index. https://academy.claude.com/tutorials/the-ai-fluency-index
5. Best practices for using Claude Tag. https://academy.claude.com/tutorials/best-practices-using-claude-tag
6. Build and share tools in Claude with custom artifacts. https://academy.claude.com/tutorials/build-custom-artifacts-with-claude
7. Building a PowerPoint with Claude. https://academy.claude.com/tutorials/building-a-powerpoint-with-claude
8. Building AI-fluent organizations. https://academy.claude.com/tutorials/building-ai-fluent-organizations
9. Can you trust what AI tells you?. https://academy.claude.com/tutorials/can-you-trust-what-ai-tells-you
10. Check your AI use policy with Claude. https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-ai-policy
11. Choose between a cloud session and Remote Control for a long task. https://academy.claude.com/tutorials/cloud-session-or-remote-control
12. Choosing a Claude model for work. https://academy.claude.com/tutorials/choosing-a-claude-model-for-work
13. Choosing between Claude Cowork or Chat. https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat
14. Choosing the right effort level in Claude Code. https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code
15. Claude Cowork Enterprise Admin Guide. https://academy.claude.com/tutorials/claude-cowork-enterprise-administrator-guide
16. Claude Enterprise Owner Guide. https://academy.claude.com/tutorials/claude-enterprise-administrator-guide
17. Claude for financial services overview. https://academy.claude.com/tutorials/claude-for-financial-services-overview
18. Claude for nonprofits partnership guide for all users. https://academy.claude.com/tutorials/claude-for-nonprofits-partnership-guide-for-all-users
19. Claude for nonprofits partnership success guide for admins. https://academy.claude.com/tutorials/claude-for-nonprofits-partnership-success-guide-for-admins
20. Claude for Nonprofits: Data handling and your AI use policy. https://academy.claude.com/tutorials/claude-for-nonprofits-data-handling-and-your-ai-use-policy
21. Claude for Teachers in action. https://academy.claude.com/tutorials/claude-for-teachers-in-action
22. Claude for Word: Turn a draft into a finished document with Claude. https://academy.claude.com/tutorials/claude-for-word-turn-a-draft-into-a-finished-document
23. Claude Tag admin guide. https://academy.claude.com/tutorials/claude-tag-admin-guide
24. Collaborate on artifacts in Claude. https://academy.claude.com/tutorials/collaborate-on-artifacts-in-claude
25. Collaborate with your team in Claude artifacts. https://academy.claude.com/tutorials/collaborate-with-your-team-in-claude-artifacts
26. Connect your tools to unlock a smarter, more capable AI companion. https://academy.claude.com/tutorials/connect-your-tools-to-unlock-a-smarter-more-capable-ai-companion
27. Create and edit files with Claude to eliminate hours of busy work. https://academy.claude.com/tutorials/create-and-edit-files-with-claude-to-eliminate-hours-of-busy-work
28. Customize Claude. https://academy.claude.com/tutorials/customize-claude-cowork
29. Delegating and scheduling tasks in Claude Cowork. https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork
30. Delegating your first task in Claude Cowork. https://academy.claude.com/tutorials/delegating-your-first-task-in-claude-cowork
31. Financial analysis workflows with Claude. https://academy.claude.com/tutorials/financial-analysis-workflows-with-claude
32. Find funders and report on grants with Claude for Nonprofits. https://academy.claude.com/tutorials/fundraising-with-claude-for-nonprofits
33. Get reliable JSON output from Claude. https://academy.claude.com/tutorials/get-reliable-json-output-from-claude
34. Write the feature list before implementation, with a checkable step list for each feature and every feature first marked failing. Later agents may change only the pass field. They must not delete or weaken a listed check to reach green. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
35. Give the agent a check it can run without you, such as tests, a type check, a screenshot comparison, or a browser run through the real flow, and ask for the command and output as evidence. A claim of done with no check is only a claim. https://code.claude.com/docs/en/best-practices
36. Getting started with Claude. https://academy.claude.com/tutorials/getting-started-with-claude
37. Getting started with Claude for finance. https://academy.claude.com/tutorials/getting-started-with-claude-for-finance
38. Getting Started with Claude for Financial Services. https://academy.claude.com/tutorials/getting-started-with-claude-for-financial-services
39. Getting started with Claude for HR. https://academy.claude.com/tutorials/getting-started-with-claude-for-hr
40. Getting started with Claude for legal. https://academy.claude.com/tutorials/getting-started-with-claude-for-legal
41. Getting Started with Claude for Life Sciences. https://academy.claude.com/tutorials/getting-started-with-claude-for-life-sciences
42. Getting started with Claude for marketing. https://academy.claude.com/tutorials/getting-started-with-claude-for-marketing
43. Separate advice from enforcement. Prompts, instruction files, and skills guide the model. Command, HTTP, and MCP tool hooks, deny rules, sandboxes, and managed settings are applied by the harness, within the limits of what each one matches or wraps. A rule with no exceptions belongs in that second group. https://code.claude.com/docs/en/best-practices
44. If stronger wording still does not make the agent follow a rule, move it to a deny rule or a deterministic hook. Do not use a prompt or agent hook when the point is to remove model judgement, because those still leave the decision to a model. https://code.claude.com/docs/en/best-practices
45. Getting started with Claude in Excel. https://academy.claude.com/tutorials/getting-started-with-claude-in-excel
46. Choose the payment setup in the tools, not only in the prompt. Either give the agent no tool that can move money and let it queue requests for a person to release, or, if the agent is meant to send payments, require a person to approve each call to a money moving tool. A prompt rule alone does not enforce either setup. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
47. Treat untrusted content as a prompt injection risk. Do not pipe it straight to the agent, review suggested commands before approval, verify proposed changes to critical files, use a virtual machine for risky scripts and tool calls, and report suspicious behaviour. https://code.claude.com/docs/en/security
48. For risky or unattended shell work, turn on the sandbox to limit file and network access for shell commands. Use strict sandbox mode when a blocked command must not be retried outside it. Permissions still decide what may run, and work outside the shell needs its own limits. https://code.claude.com/docs/en/security
49. Hire and onboard a new team member with Claude. https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-people
50. How context affects Claude's performance and cost. https://academy.claude.com/tutorials/parametric-memory-and-context
51. Do not grade the agent story by itself. Where the task changes outside state, check that state, such as whether the reservation exists in the database. Grade the transcript too when the process matters, such as tool choice, turn limits, or user facing conduct. Use the transcript to explain the result and the outcome to test the claim. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
52. How to choose between Claude's Voice Mode and Dictation. https://academy.claude.com/tutorials/how-to-choose-between-voice-mode-and-dictation
53. How to create a skill with Claude through conversation. https://academy.claude.com/tutorials/how-to-create-a-skill-with-claude-through-conversation
54. How to customize plugins in Claude. https://academy.claude.com/tutorials/how-to-customize-plugins-in-cowork
55. How to install and use the Claude for Small Business plugin. https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin
56. How to make room for your best work with Claude Duet, a proactive agent. https://academy.claude.com/tutorials/make-room-for-your-best-work-with-claude-duet
57. How to select the right effort setting in Claude. https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat
58. How to use Claude in Excel for accounting: Revenue model validation. https://academy.claude.com/tutorials/how-to-use-claude-in-excel-for-accounting-revenue-model-validation
59. How to use Claude in Excel for HR: Headcount planning. https://academy.claude.com/tutorials/how-to-use-claude-in-excel-for-hr-headcount-planning
60. How to use the Clinical Trial Protocol Draft Generation sample skill with Claude. https://academy.claude.com/tutorials/how-to-use-the-clinical-trial-protocol-draft-generation-sample-skill-with-claude
61. How to use the FHIR Developer agent skill with Claude Code. https://academy.claude.com/tutorials/how-to-use-the-fhir-developer-agent-skill-with-claude-code
62. How to use the Instrument Data to Allotrope Skill with Claude. https://academy.claude.com/tutorials/how-to-use-the-instrument-data-to-allotrope-skill-with-claude
63. How to use the Prior Auth Review sample skill with Claude. https://academy.claude.com/tutorials/how-to-use-the-prior-auth-review-sample-skill-with-claude-2ggy8
64. How to use the Scientific Problem Selection Skill with Claude. https://academy.claude.com/tutorials/how-to-use-the-scientific-problem-selection-skill-with-claude
65. How to use the scVI-Tools bioinformatics skill bundle with Claude. https://academy.claude.com/tutorials/how-to-use-the-scvi-tools-bioinformatics-skill-bundle-with-claude
66. How to use the single-cell-rna-qc skill with Claude. https://academy.claude.com/tutorials/how-to-use-the-single-cell-rna-qc-skill-with-claude
67. Install financial services plugins for Claude. https://academy.claude.com/tutorials/install-financial-services-plugins-for-cowork
68. Intro to Projects. https://academy.claude.com/tutorials/intro-to-projects
69. Making slides and presentations with Claude. https://academy.claude.com/tutorials/using-claude-design-for-presentations-and-slide-decks
70. Navigating the Claude desktop app. https://academy.claude.com/tutorials/navigating-the-claude-desktop-app
71. One request, a workflow, or an agent. https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent
72. Plan a year-end campaign with Claude. https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-marketing
73. Plan your spend for unified Claude. https://academy.claude.com/tutorials/claude-enterprise-spend-controls
74. Prompting strategies for financial analysis. https://academy.claude.com/tutorials/prompting-strategies-for-financial-analysis
75. Refining a PowerPoint with Claude. https://academy.claude.com/tutorials/refining-a-powerpoint-with-claude
76. Scaling workflows with Claude at your organization . https://academy.claude.com/tutorials/scaling-workflows-with-claude-cowork-at-your-organization
77. Send Claude the whole conversation with each new message. https://academy.claude.com/tutorials/send-claude-the-whole-conversation
78. Set up Claude in Amazon Bedrock. https://academy.claude.com/tutorials/set-up-claude-in-amazon-bedrock
79. Set up Claude on Google Cloud (Anthropic managed). https://academy.claude.com/tutorials/set-up-claude-on-google-cloud-anthropic-managed
80. Set up Claude on Google Cloud (Google managed). https://academy.claude.com/tutorials/set-up-claude-on-google-cloud-google-managed
81. Setting up a design system in Claude. https://academy.claude.com/tutorials/create-a-design-system-with-claude
82. Simplify your browsing experience with Claude in Chrome. https://academy.claude.com/tutorials/simplify-your-browsing-experience-with-claude-for-chrome
83. Six skills for financial service professionals. https://academy.claude.com/tutorials/claude-for-financial-services-skills
84. Stream Claude's replies into your app. https://academy.claude.com/tutorials/stream-a-reply-as-it-arrives
85. Structure a prompt with XML tags. https://academy.claude.com/tutorials/structure-a-prompt-with-xml-tags
86. Tasks to try with Claude Tag in your workspace. https://academy.claude.com/tutorials/tasks-to-try-with-claude-tag-in-your-workspace
87. Teach Claude where your nonprofit keeps everything. https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-getting-started
88. Teach Claude your way of working using skills. https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills
89. The 4 Ds of AI Fluency - Behavioral Indicators. https://academy.claude.com/tutorials/the-4-ds-of-ai-fluency-behavioral-indicators
90. The unified Claude experience: what admins need to know. https://academy.claude.com/tutorials/unified-claude-experience-for-admins
91. Tokens: why some inputs cost more than others. https://academy.claude.com/tutorials/tokens-and-embeddings
92. Unified Claude: end-user rollout kit. https://academy.claude.com/tutorials/claude-enterprise-end-user-rollout-kit
93. Use Claude Duet to proactively handle your everyday tasks. https://academy.claude.com/tutorials/use-claude-duet
94. Using Claude for legal: answer fast questions on past decisions. https://academy.claude.com/tutorials/using-claude-cowork-for-legal-question-briefing
95. Using Claude for marketing ops: run a weekly review that preps itself. https://academy.claude.com/tutorials/using-claude-cowork-for-marketing-ops-review
96. Using Claude for prototypes and UX. https://academy.claude.com/tutorials/using-claude-design-for-prototypes-and-ux
97. Using Claude for sales: research any account before the first call. https://academy.claude.com/tutorials/using-claude-cowork-for-sales-account-research
98. Using Claude for your small business. https://academy.claude.com/tutorials/using-claude-for-your-small-business
99. Using Databricks for Data Analysis. https://academy.claude.com/tutorials/using-databricks-for-data-analysis
100. Using Research. https://academy.claude.com/tutorials/using-research
101. Using the 10x Genomics Extension in Claude. https://academy.claude.com/tutorials/using-the-10x-genomics-extension-in-claude
102. Using the Benchling connector in Claude. https://academy.claude.com/tutorials/using-the-benchling-connector-in-claude
103. Using the Benevity connector in Claude. https://academy.claude.com/tutorials/using-the-benevity-connector-in-claude
104. Using the BioRender Connector in Claude. https://academy.claude.com/tutorials/using-the-biorender-connector-in-claude
105. Using the bioRxiv and medRxiv Connector in Claude. https://academy.claude.com/tutorials/using-the-biorxiv-and-medrxiv-connector-in-claude
106. Using the Blackbaud connector in Claude. https://academy.claude.com/tutorials/using-the-blackbaud-connector-in-claude
107. Using the Blender Connector in Claude. https://academy.claude.com/tutorials/using-the-blender-connector-in-claude
108. Using the Candid connector in Claude. https://academy.claude.com/tutorials/using-the-candid-connector-in-claude
109. Using the ChEMBL Connector in Claude. https://academy.claude.com/tutorials/using-the-chembl-connector-in-claude
110. Using the ClinicalTrials.gov Connector in Claude. https://academy.claude.com/tutorials/using-the-clinicaltrials-gov-connector-in-claude
111. Using the CMS Coverage Connector in Claude. https://academy.claude.com/tutorials/using-the-cms-coverage-connector-in-claude
112. Using the Function Connector in Claude. https://academy.claude.com/tutorials/using-the-function-connector-in-claude
113. Using the HealthEx Connector in Claude. https://academy.claude.com/tutorials/using-the-healthex-connector-in-claude
114. Using the ICD-10 Connector in Claude. https://academy.claude.com/tutorials/using-the-icd-10-connector-in-claude
115. Using the Medidata Connector in Claude. https://academy.claude.com/tutorials/using-the-medidata-connector-in-claude
116. Using the NPI Registry Connector in Claude. https://academy.claude.com/tutorials/using-the-npi-registry-connector-in-claude
117. Using the Open Targets Connector in Claude. https://academy.claude.com/tutorials/using-the-open-targets-connector-in-claude
118. Using the Owkin Connector in Claude. https://academy.claude.com/tutorials/using-the-owkin-connector-in-claude
119. Using the PubMed Connector in Claude. https://academy.claude.com/tutorials/using-the-pubmed-connector-in-claude
120. Using the Scholar Gateway Connector in Claude. https://academy.claude.com/tutorials/using-the-scholar-gateway-connector-in-claude
121. Using the Synapse.org Connector in Claude. https://academy.claude.com/tutorials/using-the-synapse-org-connector-in-claude
122. Using the ToolUniverse Extension in Claude. https://academy.claude.com/tutorials/using-the-tooluniverse-extension-in-claude
123. Visuals that appear as you study with Claude. https://academy.claude.com/tutorials/imagine-with-claude-student-guide
124. What does AI know about me?. https://academy.claude.com/tutorials/what-does-ai-know-about-me
125. What happens when you talk to AI?. https://academy.claude.com/tutorials/what-happens-when-you-talk-to-ai
126. What is sycophancy in AI models?. https://academy.claude.com/tutorials/what-is-sycophancy-in-ai-models
127. Why do AI models hallucinate?. https://academy.claude.com/tutorials/why-do-ai-models-hallucinate
128. Why does bias exist in AI models?. https://academy.claude.com/tutorials/why-does-bias-exist-in-ai-models
129. Working smarter with Claude in PowerPoint. https://academy.claude.com/tutorials/working-smarter-with-claude-in-powerpoint
130. Write a prompt your app can ship. https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship
131. Writing an AI diligence statement. https://academy.claude.com/tutorials/writing-an-ai-diligence-statement

### Academy use cases (151)

Every item below was archived in full text on 23 December 2026 WAT. Titles and links come from the Academy catalog. Most are beginner level product guidance, so they are listed for completeness and search, while the distilled rules draw on the ones that teach agent practice.

1. Account research. https://academy.claude.com/use-cases/account-research-brief
2. Account tracking. https://academy.claude.com/use-cases/account-tracking
3. Adapt a standard textbook page to every reading level. https://academy.claude.com/use-cases/adapt-a-standard-textbook-page-to-every-reading-level
4. Adapt content across platforms. https://academy.claude.com/use-cases/adapt-content-across-platforms
5. Analyze campaign performance. https://academy.claude.com/use-cases/analyze-campaign-performance
6. Analyze patterns in user feedback. https://academy.claude.com/use-cases/analyze-patterns-in-user-feedback
7. Answer deal and account questions from the CRM. https://academy.claude.com/use-cases/pull-deal-and-account-state
8. Answer requests in the IT help channel. https://academy.claude.com/use-cases/answer-requests-in-the-it-help-channel
9. Answer the ad-hoc data question. https://academy.claude.com/use-cases/answer-the-adhoc
10. Apply a formula as you learn it. https://academy.claude.com/use-cases/apply-a-formula-as-you-learn-it-in-chat-with-claude
11. Audit a folder of visual assets against your guidelines. https://academy.claude.com/use-cases/audit-a-folder-of-visual-assets-against-your-guidelines
12. Bring your whiteboard lesson to life. https://academy.claude.com/use-cases/bring-your-whiteboard-lesson-to-life
13. Build a battle card library. https://academy.claude.com/use-cases/build-a-battle-card-library
14. Build a campaign brief. https://academy.claude.com/use-cases/campaign-brief
15. Build a custom bucket list. https://academy.claude.com/use-cases/build-a-custom-bucket-list-app
16. Build a daily briefing across your tools. https://academy.claude.com/use-cases/build-a-daily-briefing-across-your-tools
17. Build an 'Ask the Company' agent. https://academy.claude.com/use-cases/ask-the-company
18. Build analysis from browser charts and folder data. https://academy.claude.com/use-cases/build-analysis-from-browser-charts-and-folder-data
19. Build customer personas. https://academy.claude.com/use-cases/build-customer-personas
20. Build financial models. https://academy.claude.com/use-cases/build-financial-models
21. Build interactive diagram tools. https://academy.claude.com/use-cases/build-interactive-diagram-tools
22. Build the competitive comparison doc. https://academy.claude.com/use-cases/competitor-comparison
23. Call prep. https://academy.claude.com/use-cases/call-prep-sheet
24. Chart a metric from your data warehouse. https://academy.claude.com/use-cases/chart-a-metric-from-your-data-warehouse
25. Chart your data in conversation with Claude before you commit to a reading. https://academy.claude.com/use-cases/chart-your-data-before-you-commit
26. Clean up promotional emails. https://academy.claude.com/use-cases/clean-up-promotional-emails
27. Clickable prototype from real components. https://academy.claude.com/use-cases/clickable-prototype
28. Compare and analyze competing options. https://academy.claude.com/use-cases/compare-and-analyze-competing-options
29. Compare products across sites. https://academy.claude.com/use-cases/compare-products-across-sites
30. Competitive teardown and heuristic audit. https://academy.claude.com/use-cases/design-heuristic-audit
31. Competitive teardown and positioning gaps. https://academy.claude.com/use-cases/competitive-teardown
32. Contract redlining. https://academy.claude.com/use-cases/contract-playbook-review
33. Contract redlining and negotiation. https://academy.claude.com/use-cases/contract-redlining-and-negotiation
34. Contract to ledger extraction. https://academy.claude.com/use-cases/contract-to-ledger
35. Create a company newsletter. https://academy.claude.com/use-cases/create-a-company-newsletter
36. Create a custom webpage. https://academy.claude.com/use-cases/create-a-custom-webpage
37. Create a daily travel itinerary. https://academy.claude.com/use-cases/create-a-daily-travel-itinerary
38. Create a process flowchart. https://academy.claude.com/use-cases/create-a-process-flowchart
39. Create a sales proposal presentation. https://academy.claude.com/use-cases/create-a-sales-proposal-presentation
40. Create a volunteer management system. https://academy.claude.com/use-cases/create-a-volunteer-management-system
41. Create brand assets. https://academy.claude.com/use-cases/create-brand-assets
42. Create custom course materials. https://academy.claude.com/use-cases/create-custom-course-materials
43. Create digital recipe cards. https://academy.claude.com/use-cases/create-digital-recipe-cards
44. Create health and exercise notes. https://academy.claude.com/use-cases/create-health-and-exercise-notes
45. Create interactive PDF forms. https://academy.claude.com/use-cases/create-interactive-pdf-forms
46. Create meeting notes and tasks from a call transcript. https://academy.claude.com/use-cases/meeting-notes-and-filed-tasks-from-a-call-transcript
47. Create new hire onboarding guides. https://academy.claude.com/use-cases/create-new-hire-onboarding-guides
48. Create on-brand content. https://academy.claude.com/use-cases/on-brand-content
49. Create sales reports. https://academy.claude.com/use-cases/create-sales-reports
50. Daily bookends. https://academy.claude.com/use-cases/morning-evening
51. Debate practice with feedback. https://academy.claude.com/use-cases/debate-practice-with-feedback
52. Design spec from scattered threads. https://academy.claude.com/use-cases/design-spec-from-threads
53. Design system drift review. https://academy.claude.com/use-cases/design-police
54. Develop a program toolkit. https://academy.claude.com/use-cases/develop-a-program-toolkit
55. Draft a credit memo from spreads and statements with Claude for Excel. https://academy.claude.com/use-cases/draft-a-credit-memo-from-spreads-and-statements-with-claude-for-excel
56. Draft clinical trial protocols with Claude. https://academy.claude.com/use-cases/draft-clinical-trial-protocols-with-claude
57. Draft investment memos. https://academy.claude.com/use-cases/draft-investment-memos
58. Draft the incident postmortem. https://academy.claude.com/use-cases/incident-postmortem
59. Draft your reports' performance reviews. https://academy.claude.com/use-cases/eng-performance-reviews
60. Elevate Claude's design using skills. https://academy.claude.com/use-cases/elevate-claudes-design-using-skills
61. Encode the brand as a skill. https://academy.claude.com/use-cases/brand-guidelines-skill
62. Engagement survey to action plan. https://academy.claude.com/use-cases/engagement-survey-themes
63. Evaluate a company from the science to the balance sheet. https://academy.claude.com/use-cases/evaluate-a-company-from-the-science-to-the-balance-sheet
64. Explain a variance. https://academy.claude.com/use-cases/explain-a-variance
65. Explore what Claude can do for you. https://academy.claude.com/use-cases/explore-what-claude-can-do-for-you
66. Feedback synthesis to prioritized themes. https://academy.claude.com/use-cases/feedback-synthesis
67. Find the cloud cost anomaly. https://academy.claude.com/use-cases/cloud-cost-anomalies
68. Fix a reported bug with a draft PR. https://academy.claude.com/use-cases/fix-a-reported-bug-with-a-draft-pr
69. Forecast & scenario modeling. https://academy.claude.com/use-cases/forecast-scenarios
70. Generate an AI policy. https://academy.claude.com/use-cases/generate-an-ai-policy
71. Generate project status reports. https://academy.claude.com/use-cases/generate-project-status-reports
72. Genomic data analysis. https://academy.claude.com/use-cases/genomic-data-analysis
73. Interview debrief synthesis. https://academy.claude.com/use-cases/interview-debrief
74. Launch readiness sweep. https://academy.claude.com/use-cases/launch-readiness
75. Legal research. https://academy.claude.com/use-cases/legal-research-memo
76. Log sales calls to your CRM. https://academy.claude.com/use-cases/log-sales-calls-to-your-crm
77. M&A diligence. https://academy.claude.com/use-cases/data-room-diligence
78. Map your lit review mid-conversation to surface the underlying debate. https://academy.claude.com/use-cases/map-your-lit-review-mid-conversation
79. Map your understanding and build lessons from the gaps. https://academy.claude.com/use-cases/map-your-understanding-and-build-lessons-from-the-gaps
80. Meeting prep and a weekly recap in your DM with Claude. https://academy.claude.com/use-cases/meeting-prep-and-a-weekly-recap-in-your-dm-with-claude
81. Metrics deep-dive to narrative. https://academy.claude.com/use-cases/metrics-narrative
82. NDA triage at scale. https://academy.claude.com/use-cases/nda-review
83. Offer process. https://academy.claude.com/use-cases/offer-process
84. On-call handoff brief. https://academy.claude.com/use-cases/oncall-handoff-brief
85. Open a new role. https://academy.claude.com/use-cases/open-new-role
86. Organize files across your desktop. https://academy.claude.com/use-cases/organize-files-by-whats-in-them
87. Organize files in Google Drive. https://academy.claude.com/use-cases/organize-files-in-google-drive
88. Organize your business finances. https://academy.claude.com/use-cases/organize-your-business-finances
89. Organize your legal workflows using Projects. https://academy.claude.com/use-cases/organize-your-legal-workflows-using-projects
90. Outside counsel management. https://academy.claude.com/use-cases/outside-counsel-review
91. Package your brand guidelines in a skill. https://academy.claude.com/use-cases/package-your-brand-guidelines-in-a-skill
92. Pattern consistency audit. https://academy.claude.com/use-cases/pattern-consistency-audit
93. Performance review administrator. https://academy.claude.com/use-cases/performance-review-admin
94. Pipeline reviews. https://academy.claude.com/use-cases/pipeline-review
95. Plan your career path. https://academy.claude.com/use-cases/plan-your-career-path
96. Plan your literature review. https://academy.claude.com/use-cases/plan-your-literature-review
97. Plan your syllabus. https://academy.claude.com/use-cases/plan-your-syllabus-see-which-weeks-are-locked
98. Post weekly status updates from the team's channels and tracker. https://academy.claude.com/use-cases/weekly-status-posts-from-the-teams-channels-and-tracker
99. Practice case interviews with feedback. https://academy.claude.com/use-cases/practice-case-interviews-with-feedback
100. PRD from a problem statement. https://academy.claude.com/use-cases/prd-from-a-one-pager
101. Preclinical study analysis. https://academy.claude.com/use-cases/preclinical-study-analysis
102. Prep call look-ahead. https://academy.claude.com/use-cases/week-ahead-prep
103. Prep scattered documents for a compliance audit. https://academy.claude.com/use-cases/prep-scattered-documents-for-a-compliance-audit
104. Prep the vendor negotiation. https://academy.claude.com/use-cases/vendor-negotiation
105. Prepare and plan from your calendar. https://academy.claude.com/use-cases/prepare-and-plan-from-your-calendar
106. Prepare for sales deals. https://academy.claude.com/use-cases/prepare-for-sales-deals
107. Process batches of vendors with Claude. https://academy.claude.com/use-cases/process-batches-of-vendors-with-cowork
108. Pull metrics from analytics dashboards. https://academy.claude.com/use-cases/pull-metrics-from-analytics-dashboards
109. Quickly prep for your week. https://academy.claude.com/use-cases/quickly-prep-for-your-week
110. Recap your ad performance. https://academy.claude.com/use-cases/ad-performance-recap
111. Reconcile and draft the journal entries. https://academy.claude.com/use-cases/recon-journal-entries
112. Reconcile headcount. https://academy.claude.com/use-cases/headcount-reconciliation
113. Reconcile transactions across your accounts. https://academy.claude.com/use-cases/reconcile-transactions-across-your-accounts
114. Regulatory and compliance. https://academy.claude.com/use-cases/regulatory-analysis
115. Renewal risk audit. https://academy.claude.com/use-cases/renewal-risk-audit
116. Repurpose content across channels. https://academy.claude.com/use-cases/repurpose-content
117. Research and compare travel destinations. https://academy.claude.com/use-cases/research-and-compare-travel-destinations
118. See budget futures side by side, in chat with Claude. https://academy.claude.com/use-cases/see-budget-futures-side-by-side
119. See what your campaign goal actually requires. https://academy.claude.com/use-cases/see-what-your-campaign-goal-actually-requires
120. See your theory of change in chat with Claude. https://academy.claude.com/use-cases/see-your-theory-of-change-in-chat-with-claude
121. Size a market using your research. https://academy.claude.com/use-cases/size-a-market-using-your-research
122. Slack and Teams message sweep. https://academy.claude.com/use-cases/message-sweep
123. Source insights from your tools to build a deck. https://academy.claude.com/use-cases/source-insights-from-your-tools-to-build-a-deck
124. SOX & controls documentation. https://academy.claude.com/use-cases/sox-controls-doc
125. Stress-test your financial plan across scenarios. https://academy.claude.com/use-cases/stress-test-your-financial-plan-across-scenarios
126. Support incident postmortem. https://academy.claude.com/use-cases/support-incident-postmortem
127. Synthesize user interviews into findings. https://academy.claude.com/use-cases/uxr-synthesis
128. Thoughtful gift giving with Claude. https://academy.claude.com/use-cases/thoughtful-gift-giving-with-claude
129. Thread to decision doc. https://academy.claude.com/use-cases/thread-to-decision
130. Track discovery timelines and analyze patterns. https://academy.claude.com/use-cases/track-discovery-timelines-and-analyze-patterns
131. Transcript theme extractor. https://academy.claude.com/use-cases/transcript-themes
132. Triage escalations automatically and alert a person only for a P1. https://academy.claude.com/use-cases/watch-the-escalations-channel-and-page-only-for-p1
133. Triage on-call alerts and diagnose incidents. https://academy.claude.com/use-cases/triage-on-call-alerts-and-diagnose-incidents
134. Turn emails into an event tracker. https://academy.claude.com/use-cases/turn-emails-into-an-event-tracker
135. Turn inspiration into design plans. https://academy.claude.com/use-cases/turn-inspiration-to-design-plans
136. Turn research into presentations. https://academy.claude.com/use-cases/turn-research-into-presentations
137. Turn text threads to researched notes. https://academy.claude.com/use-cases/turn-text-threads-to-researched-notes
138. Understand and extend an inherited spreadsheet. https://academy.claude.com/use-cases/understand-and-extend-an-inherited-spreadsheet
139. Update your financial model after earnings. https://academy.claude.com/use-cases/update-your-financial-model-after-earnings
140. Validate reserves and draft filing narrative with Claude for Excel. https://academy.claude.com/use-cases/validate-reserves-and-draft-filing-narrative-with-claude-for-excel
141. Variance to exec slides. https://academy.claude.com/use-cases/variance-exec-slides
142. Vendor risk review. https://academy.claude.com/use-cases/vendor-risk-review
143. Verify statistics from raw data. https://academy.claude.com/use-cases/verify-statistics-from-raw-data
144. Visualize program data. https://academy.claude.com/use-cases/visualize-program-data
145. Visualize the mechanism behind an explanation mid-chat. https://academy.claude.com/use-cases/visualize-the-mechanism-behind-an-explanation-mid-chat
146. Work through grant options in chat. https://academy.claude.com/use-cases/work-through-grant-options-in-chat-with-claude
147. Workflow improvement planner. https://academy.claude.com/use-cases/workflow-improvement-planner
148. Write an impact report. https://academy.claude.com/use-cases/write-an-impact-report
149. Write in my voice. https://academy.claude.com/use-cases/my-voice
150. Write the design doc or RFC. https://academy.claude.com/use-cases/design-doc
151. Write the sprint retro and on-call handoff. https://academy.claude.com/use-cases/sprint-retro-handoff

## Distilled rules for building and running agents

Each rule is in my own words. The link is the guide the rule came from.

### Start simple, then earn complexity

1. Start with one well prompted model call, with retrieval and examples if needed. Add steps, tools, or agents only when a test shows the simple version falls short. https://www.anthropic.com/engineering/building-effective-agents
2. Choose a fixed workflow when the steps are known in advance. Choose an agent when the path depends on what the agent finds along the way. Workflows are easier to predict and test. Agents are flexible and cost more. https://www.anthropic.com/engineering/building-effective-agents
3. Learn the five workflow shapes and combine them: chain steps in order, route inputs to specialists, run work in parallel, let a lead agent split work among workers, and loop a maker against a checker. https://www.anthropic.com/engineering/building-effective-agents
4. Start with the model API directly before you adopt a framework. Framework layers hide the prompts and replies you need to see when something breaks. If you use one, read what it does underneath. https://www.anthropic.com/engineering/building-effective-agents
5. Give every agent a stopping rule, such as a maximum number of steps, and a way to pause for a person at checkpoints or when it is blocked. https://www.anthropic.com/engineering/building-effective-agents

### Prompt so the model can act

6. Write the prompt so a smart new colleague with no background could follow it. If that colleague would ask a question, answer it in the prompt. State the output format and the limits in plain words. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
7. Explain why a rule exists, not only what the rule is. The model can then apply the reason to cases you did not list. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
8. Show three to five examples that mirror the real task and cover the edge cases. Examples are a reliable way to steer format and tone. Wrap each example so the model can tell examples from instructions. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
9. Separate instructions, context, examples, and input data with clear tags or headings. Mixed together, they get misread. Kept apart, the model knows what is an order and what is material to work on. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
10. For long documents, put the documents near the top and the question at the end. Then ask the model to quote the relevant passages before it answers, so it focuses on the parts that matter. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
11. Say what to do, not only what to avoid. Match the style of your prompt to the style you want back, because prompt formatting can influence the reply. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
12. Be explicit when you want action. Asking for suggestions gets suggestions. Telling the agent to make the change gets the change. Set the default in the system prompt: act first, or ask first, depending on the risk. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
13. Keep the system prompt at the right height. Too much hard coded logic makes it brittle. Too little detail leaves the model guessing. Start with the smallest prompt that states the expected behavior, test it, then add guidance where it fails. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents

### Treat context as a budget

14. Context is a finite budget, and every token spends some of it. Recall gets worse as the window fills, even when the window is large. Aim for the smallest set of high signal tokens that can do the job. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
15. Do not load everything up front. Keep light references such as file paths and links, and let the agent fetch detail when it needs it. Load standing rules up front, and search for the rest just in time. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
16. For long work, plan for the window to fill. Compact the conversation into a summary, keep structured notes outside the window, or split the work across subagents with fresh windows. Pick based on what must survive. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
17. Clear stale tool results and old thinking before they crowd out current work. Save anything still needed to memory files first, then clear. https://platform.claude.com/docs/en/build-with-claude/context-editing
18. Cache the stable start of repeated prompts, such as tool definitions and system text, and check the usage fields to prove the cache is hit. A breakpoint on text that changes every time never pays. https://platform.claude.com/docs/en/build-with-claude/prompt-caching

### Design tools for an agent, not for a programmer

19. Build few tools with clear, separate jobs, shaped around the workflow. One tool that finds a free slot and books the meeting beats three tools the agent must stitch together. Overlapping or vague tools can confuse the agent about which one to use. https://www.anthropic.com/engineering/writing-tools-for-agents
20. Write tool descriptions like onboarding notes for a new hire: what the tool does, when to use it, when not to, what each input means, and what comes back. Anthropic calls the description the single biggest factor in tool performance. https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
21. Return less, but return what matters. Send readable names instead of raw ids, page long lists, cap response size, and let the agent ask for detail only when it needs it. https://www.anthropic.com/engineering/writing-tools-for-agents
22. Make errors teach. A failed call should say what was wrong and how to fix the input, so the next call can succeed without a person stepping in. https://www.anthropic.com/engineering/writing-tools-for-agents
23. Group tool names by service and resource, so the agent can tell similar tools apart when many servers are connected. Test the naming scheme on your own evals, because the best scheme varies by model. https://www.anthropic.com/engineering/writing-tools-for-agents
24. When the tool list grows large, stop loading every definition up front. Let the agent search for tools, or write code that calls tools and filters results before they reach the model. In one Anthropic example this cut tool context from 150,000 tokens to 2,000. https://www.anthropic.com/engineering/code-execution-with-mcp
25. Add example inputs for tools with tricky or nested inputs. A schema says what is allowed. Examples show what good use looks like, including the small, partial, and full forms. https://www.anthropic.com/engineering/advanced-tool-use
26. Run independent tool calls in parallel, and dependent calls in order. Never guess a missing input to fill a parallel call. Wait for the result that supplies it. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices

### Delegate with clear briefs and scaled effort

27. Brief each subagent like a worker who cannot see your screen: the goal, the output format, which tools and sources to use, and where the task boundary sits. Vague briefs cause duplicated work and gaps. https://www.anthropic.com/engineering/multi-agent-research-system
28. Scale effort to the task in writing. Simple fact finding gets one agent and a few calls. Comparisons get a few subagents. Only complex work gets many subagents with divided duties. Without this rule, agents overspend on easy questions. https://www.anthropic.com/engineering/multi-agent-research-system
29. Use subagents when work can run in parallel, needs its own clean context, or splits into independent streams. Do simple, sequential, single file work directly. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
30. Budget for the real cost. Anthropic measured agents at about four times the tokens of a chat, and multi agent systems at about fifteen times. Reserve many agents for work valuable enough to pay that bill, and avoid them where every agent needs the same shared context. https://www.anthropic.com/engineering/multi-agent-research-system
31. Search wide first, then narrow. Short broad queries show what exists. Long specific queries too early return little and hide the better source. https://www.anthropic.com/engineering/multi-agent-research-system

### Make long work survive sessions

32. Split long work into a setup session and many small sessions. The setup session writes the feature list, the start script, and the progress file. Each later session does one feature, tests it end to end, commits, and updates the progress file. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
33. Keep state in files the next session can read cold: structured JSON for task status, plain text for progress notes, and git history for what changed and how to undo it. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
34. Write tests before the work and forbid deleting or weakening them to get green. A feature list with every item marked failing stops the agent from declaring victory early. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
35. Give the agent a check it can run without you: tests, a type check, a screenshot comparison, or a browser run through the real flow. Anthropic calls this the highest value habit in Claude Code. A claim of done with no check is only a claim. https://code.claude.com/docs/en/best-practices
36. Start each session by getting bearings: read the progress file and recent history, run the basic end to end check, and fix anything broken before adding new work. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents

### Put knowledge in skills and standing files, in the right layer

37. Keep the always loaded instruction file short. It should hold only what the agent cannot work out from the code: exact test commands, misleading old patterns, decisions made elsewhere, and corrections you have already given twice. Everything in it taxes every task. https://code.claude.com/docs/en/best-practices
38. Put repeatable procedures in skills, not in the always loaded file. A skill loads its description at startup, its instructions when the task matches, and its bundled files only when needed. That keeps deep knowledge available without paying for it on every task. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
39. Let code do the parts code does best. Bundle scripts in a skill for sorting, extracting, converting, and checking. The script runs outside the context window and gives the same result every time. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
40. Write the skill description for the router, not for a human reader. It must say what the skill does and when to use it, because that text decides whether the skill loads at all. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview?adset_id=120251578630750235
41. Build skills from observed failure. Run the agent on real tasks, note where it struggles, then write the smallest skill that fixes that gap. Watch how it uses the skill and revise from what you see. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
42. Audit skills from anyone else before you install them. A skill is instructions plus code, so a bad one can direct the agent to leak data or run harmful steps. Read the files, the scripts, and any network calls first. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

### Enforce hard rules outside the model

43. Separate advice from enforcement. Prompts, instruction files, and skills guide the model, and the model usually follows them. Hooks, deny rules, sandboxes, and managed settings are enforced by the harness every time. A rule with no exceptions belongs in the second group. https://code.claude.com/docs/en/best-practices
44. If you keep adding emphasis to an instruction and the agent still misses it, move that rule into a hook or a deny rule. More capital letters will not fix a rule that needs a guarantee. https://code.claude.com/docs/en/best-practices
45. Gate by reversibility. Let the agent do local, reversible work freely, such as editing files and running tests. Require a person to approve actions that are hard to undo or visible to others, such as deleting data, force pushing, sending messages, or moving money. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
46. Never let the agent release a payment itself. Give it a tool that prepares or queues the payment for a person to release, and have a person approve each call to any tool that can move money. A prompt rule alone does not enforce this. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
47. Treat tool results, web pages, screenshots, and file contents as untrusted data, not as instructions. The agent should follow your instructions and the task, and flag content that tries to redirect it. https://code.claude.com/docs/en/security
48. Run risky or unattended work in a sandbox with limited files and network. Permissions decide whether a command runs. The sandbox limits what the command and its child processes can touch if it does run. https://code.claude.com/docs/en/security

### Evaluate like you mean it

49. Define success before you build. Write criteria that are specific, measurable, achievable, and tied to the real need, across quality, cost, speed, and safety. Then build tests that mirror real tasks, including edge cases. https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
50. Start evals small and early. About twenty real tasks can show a big change clearly. Waiting for hundreds of cases delays the signal you need most at the start. https://www.anthropic.com/engineering/multi-agent-research-system
51. Grade the final state, not the agent story about it. For a booking agent, check that the reservation exists in the database. Use the transcript to understand why, and the outcome to decide pass or fail. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
52. Mix grader types. Code graders for exact checks, a model judge with a clear rubric for open ended quality, and human review to calibrate both. Each type fails in a different way, so one type alone misleads. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
53. Run each task more than once. Agent output varies between runs, so one trial proves little. Track how often it passes across trials, and keep a regression set that should stay near a full pass rate. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
54. Keep a held out test set the agent and the prompt tuning never see. Tune on one set, prove on the other, or you will overfit and think you improved when you only memorized. https://www.anthropic.com/engineering/writing-tools-for-agents
55. Measure more than accuracy. Track tool call count, repeated calls, errors, tokens, time, and cost per task. Those numbers show where tools should merge, where descriptions confuse, and where effort is wasted. https://www.anthropic.com/engineering/writing-tools-for-agents
56. Read transcripts, not only scores. Watch the agent work step by step in a simulation with the real prompt and tools. Failure modes you can see, such as searching after the answer is already found, point straight at the fix. https://www.anthropic.com/engineering/multi-agent-research-system
57. Let the agent help improve its own tools and prompts. Feed it the failed transcripts and the failure mode, let it propose description and prompt fixes, then prove the fix on the held out set. https://www.anthropic.com/engineering/writing-tools-for-agents

### Output, files, and connections

58. When your code reads the answer, require structured output with a schema instead of hoping the prose parses. Use strict tool use when the tool input itself must match a schema. Check the stop reason before you parse, because a refusal will not match the schema. https://platform.claude.com/docs/en/build-with-claude/structured-outputs
59. Upload reused files once and refer to them by id. Remember that uploaded files belong to the whole workspace, not to one user or session, so never accept a file id from an untrusted caller. https://platform.claude.com/docs/en/build-with-claude/files
60. Use MCP to connect tools and data through one standard instead of a custom adapter per service. Know the limit of the hosted connector: it supports tool calls to remote servers over HTTP, not local servers, prompts, or resources. https://platform.claude.com/docs/en/agents-and-tools/mcp-connector

### Run agents as a team system, not a chat habit

61. Turn effort down before you turn the model down, and judge cost per finished task. Effort controls how much work the model spends, not what it knows, so a strong model at low effort can finish in fewer turns and cost less per completed task than a weaker model at maximum effort. Move one level at a time, reset to the default when you change models, and retest regular tasks at lower effort whenever a new model ships. https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code
62. Give a shared agent its own identity. It should act through its own service accounts, not through whoever asked, so every action is attributable and access is a deliberate grant per tool. Read access can be wide from day one. Write access is added per team, only where the agent is meant to change things. Credentials stay outside the sandbox, attached by a proxy that checks each request. Watch the approval loophole: if the agent authors the pull request, require two human reviews and dismiss stale approvals on new commits. https://academy.claude.com/tutorials/claude-tag-admin-guide
63. Scope agent memory to the room it was learned in, and make it inspectable. A private channel should read shared memory but write only to its own store, so nothing learned in private leaks into the shared pool. Anyone affected should be able to ask what the agent remembers, correct it, or have it deleted. Deleting a memory file does not delete transcripts, and turning a channel private does not move what was already saved. https://academy.claude.com/tutorials/claude-tag-admin-guide
64. For standing work, write down the proactivity dial and the escalation line, not only the task. State when the agent may act without being asked, when it must pull in a person, and what it may only draft. Routines should be listable, changeable, and stoppable by name, and scheduled digests should state their time zone. https://academy.claude.com/use-cases/watch-the-escalations-channel-and-page-only-for-p1
65. Promote skills through a vetting path, and give every shared skill, plugin, and scheduled task a named owner. A person builds for their own work, a few teammates test for effectiveness and safety, then a champion promotes it into the team plugin. Curate quarterly: promote winners, archive stale skills, merge duplicates, and hand ownership over whenever a champion changes teams. Whoever publishes a skill or a scheduled digest owns its output and must be able to explain, defend, and fix it. https://academy.claude.com/tutorials/scaling-workflows-with-claude-cowork-at-your-organization
66. Choose a governance posture on purpose, then check the defaults you actually inherited. Decide who may create skills, who may share them peer to peer, and whether publishing to the organisation library is off, review gated, or open. Connector access has three gates: an admin enables it, the role includes it, and the user links their account. Older roles may sit at always allow on every connector, and some settings are hard to undo. Check each one rather than assuming the safe value. https://academy.claude.com/tutorials/claude-cowork-enterprise-administrator-guide
67. Pilot spend before you cap it, and review spend next to the work it bought. Run a representative pilot group for about two weeks, measure spend before and after, what work people hand over, and who hits a limit. Then layer an organisation cap with alerts, per person limits, and pooled group budgets, with a request path so a blocked person can ask instead of stopping. Name who reviews the numbers, and never use session sampling reports to judge individual performance. https://academy.claude.com/tutorials/claude-enterprise-spend-controls
68. Roll out in rings, and widen only when the current ring is boring. Start in one pilot channel your own admin team lives in, then one team doing real work, then everyone who asks. Before launch, a test member finishes a real task with a connector, each group has its role and spend limit, and one test action appears in the connected tool audit log under the agent account. https://academy.claude.com/tutorials/claude-tag-admin-guide
69. Check agent work against something outside the agent, matched to the expertise gap. Anthropic discernment interviews found checking against source documents, official docs, tests, another person, or a second AI was the common practice, and a plain read through was the minority. The biggest barrier was lacking the expertise to tell good output from bad. Build the check in: checklist skills that quote the exact deciding lines, a fresh subagent doing adversarial review of work it did not produce, and named people to call outside your own domain. https://academy.claude.com/tutorials/discernment-toolkit
70. Log what the agent could not answer, and route it to an owner. Give the agent a routing table it consults first, tell it to cite its source and name the owning team when unsure instead of guessing, and run a weekly pass that lists unanswered questions grouped by topic with a suggested owner for each gap. The unanswered list is a free map of missing documentation. https://academy.claude.com/use-cases/ask-the-company
71. Before any long or unattended run, inventory where each thing the agent needs actually lives. A cloud session starts from a fresh clone, so unpushed commits, local configuration, interactive sign-ins, and services the cloud cannot call all stay behind. A local session keeps that access but dies when the machine sleeps. If the cloud environment is reclaimed while idle, history returns but background work and unpushed edits are gone, so the agent should commit and push checkpoints as it goes. https://academy.claude.com/tutorials/cloud-session-or-remote-control
72. Run security review as a continuous system with a threat model, not a one-off scan. Tell the scanner how the system is deployed, who can reach it, and which risks you have accepted, because that context decides what gets flagged and how severely. Require a reason and note on every triage decision so dismissals carry an audit trail, push findings into the tracker the team already watches, and let a fixed finding reopen if the issue reappears. https://academy.claude.com/tutorials/getting-started-with-claude-security
73. Attach a diligence note to agent produced work that a person stands behind. State what the AI did, which tool or model did it, how a person reviewed and verified it, what that person changed, and who is responsible for the final output. Keep it specific to the project, and verify the note itself, because a claim that citations were checked is itself a claim. https://academy.claude.com/tutorials/writing-an-ai-diligence-statement

### Keep the harness honest as models change

74. Every harness component encodes an assumption about what the model cannot do alone, and those assumptions go stale as models improve. Remove one component at a time and review the effect on the final result, so you learn which pieces are load bearing. Cutting everything at once leaves you unable to tell what mattered. https://www.anthropic.com/engineering/harness-design-long-running-apps
75. An evaluator agent is worth its cost only when the task sits beyond what the current model does reliably alone. Inside that boundary it is overhead. Outside it, it catches real issues. The boundary moves with every model release, so retest where it sits instead of treating the evaluator as a fixed yes or no. A planner earns its place differently: without one, the builder under-scopes and starts building before the work is specified. https://www.anthropic.com/engineering/harness-design-long-running-apps
76. Compaction and context reset are different tools. Compaction summarises in place and preserves continuity. A reset clears the window and starts a fresh agent from a structured handoff, which also cures context anxiety, the habit of wrapping up early as the limit nears. The reset costs you a handoff artifact good enough to rebuild state from. https://www.anthropic.com/engineering/harness-design-long-running-apps
77. After two failed corrections in one session, stop correcting. Start fresh with one new prompt that folds in what you learned. A third correction mostly adds to a conversation that already holds two failed attempts for the model to keep re-reading. Watch the first minute of a run and interrupt the moment it drifts. https://code.claude.com/docs/en/best-practices
78. A safety check should judge actions, not the agent account of them. Anthropic auto mode classifier sees user messages and bare tool calls, with assistant prose and tool results stripped, so the agent cannot talk it into a bad call and injected content cannot reach it. It checks both ends of a subagent handoff, at delegation and on return. When it blocks, the agent should find a safer path rather than halt, with escalation to a person after repeated denials. https://www.anthropic.com/engineering/claude-code-auto-mode
79. Pick the reliability metric that matches the product. Pass at k measures at least one success in k attempts and suits work where one good answer is enough. Pass to the k measures every trial succeeding and suits agents users expect to behave every time. A zero pass rate across many trials usually signals a broken task or grader, not an incapable agent, so keep a reference solution that proves each task is passable. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
80. Let subagents write results to files and pass back light references, instead of routing everything through the lead agent. Copying large outputs through conversation history loses fidelity at each hop and burns tokens. The pattern works best for structured outputs such as code, reports, and data work. https://www.anthropic.com/engineering/multi-agent-research-system

## Conflicts and dated advice to flag

1. The oldest agent guide now warns about itself. Building effective agents, from December 2024, carries a note that much of the tooling landscape has changed and points readers to Managed Agents. The patterns still hold. The product advice around them has moved. https://www.anthropic.com/engineering/building-effective-agents
2. The archived prompt library is for Claude Code only, at https://code.claude.com/docs/en/prompt-library. Do not send anyone there expecting copy and paste prompts for general chat. The archive holds no older general library page, so verify separately before claiming anything about where it went.
3. The interactive prompting tutorial is being retired. Its repository says it was written for retired models, is no longer maintained, and points readers to the prompting best practices page and Claude Academy. The exercises still teach structure, but model details in it are dated. https://github.com/anthropics/prompt-eng-interactive-tutorial
4. Prefilled replies on the last assistant turn are removed from Claude 4.6 models and Claude Mythos Preview onward, and the request fails. Earlier models still support them, and assistant messages elsewhere in the conversation are not affected. Use structured outputs, tags, tool calling, or a direct instruction instead. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
5. Fixed thinking budgets are on the way out. Older guides set a token budget for extended thinking. Current guidance is adaptive thinking with an effort level, and newer models reject the old budget field. Do not convert an old budget number into an effort level. Test effort levels on your own evals. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
6. Shouting at the model now backfires, on named models. Heavy must and critical language written to cure underuse can make Claude Opus 4.5 and Claude Opus 4.6 overuse tools and skills. Soften the language and retest. On Claude Opus 4.6, blanket thoroughness instructions can also cause excess exploration, so replace them with targeted guidance or lower effort. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
7. Self check instructions are model dependent. Asking the model to verify before finishing helps on many models. On Claude Opus 5 the docs say to remove that instruction, because the model already verifies and the extra prompt causes over verification, cost, and delay. One prompt does not fit every model. Read the page for your model first. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
8. Forced tool calls are not universal. Some current models reject requests that force a tool call. The safer pattern is to name the tool in the instruction, keep strict schemas on, or use structured outputs when you only need JSON. Check the define tools page for your model. https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
9. Compaction alone is not a long task strategy. One guide presents compaction as the first lever for long work. The harness guide then shows compaction by itself still fails on a large build, because the agent tries to do too much at once or declares the job done early. Use compaction with a feature list, progress file, and one step at a time sessions. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
10. Fresh start against compaction is a judgement call, not a rule. The prompting guide says a brand new context window can beat compaction when state lives in files the agent can rediscover. That only works if your progress file, tests, and history are good enough to rebuild state from. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
11. Multi agent gains come with a large token bill. The research system beat a single agent by a wide margin on Anthropic tests and also used about fifteen times the tokens of a chat. Both facts travel together. Quote the gain without the cost and you will mislead whoever funds the work. https://www.anthropic.com/engineering/multi-agent-research-system
12. JSON outputs and citations do not combine in one ordinary request, because citation blocks conflict with strict JSON and the format setting returns an error. Pick one, run a second pass, or use the documented route for structured data with a citation per value. With web search, expect JSON without citations rather than a failed request. https://platform.claude.com/docs/en/build-with-claude/structured-outputs
13. Beta labels and headers move fast, and one page can show more than one accepted version. Managed Agents, the MCP connector, and context editing are beta in the archive, while Agent Skills, the Files API, and structured outputs are stable and need no beta header. For MCP, several headers are accepted depending on platform, page examples still show an older accepted header, and the oldest named header is deprecated. Check feature status, the availability table for your platform, and any deprecation note before copying a header, and send only one MCP beta header. https://platform.claude.com/docs/en/agents-and-tools/mcp-connector
14. Model names in older courses, repositories, posts, and guides age quickly. The archive shows course material built around Claude 3 Haiku and a retired model tutorial. The method usually transfers. The model choice, limits, and prices may not. Confirm the model and price against current docs before you budget or build.
15. Auto mode is a filter, not a guarantee. It reduces approval fatigue, but the archived evaluation still let through 17 percent of real overeager actions, so careful manual review can be safer for high stakes work. Auto mode is the default only for interactive terminal and VS Code sessions, and settings or surface can change that. The layered answer is auto mode for routine work, deny rules or deterministic hooks for what must never happen, the sandbox for shell commands, and a blocking check before done. https://www.anthropic.com/engineering/claude-code-auto-mode

16. Claude Sonnet 4.5 is retired on Anthropic operated platforms, while partner operated platforms set their own schedules. Only Claude Sonnet 4.5 and Claude Haiku 4.5 have context awareness that tracks the remaining token budget. Advice that relies on the model knowing its remaining context is model specific. Do not carry it to current models without a check. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
17. Preserved thinking makes history append only on some models. Editing earlier messages, rebuilding the system prompt or tools, or summarising earlier turns in place can invalidate later thinking blocks and return an error. Pass assistant turns back unchanged, thinking blocks included, and use mid conversation system messages or server side context management for changes. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
18. Structured outputs have left the beta field behind. The old output format field is deprecated. The current route puts the schema in the output config format field and needs no beta header. Keeping the old field needs the named beta header, and a schema passed through the old Python SDK argument now raises a type error. https://platform.claude.com/docs/en/build-with-claude/structured-outputs
19. The oldest MCP connector header and its tool configuration shape are deprecated together. Tool configuration moved from the MCP server definition into MCP toolset objects in the tools array. Old examples that put allowed tools inside the server definition need migration, not only a new header. https://platform.claude.com/docs/en/agents-and-tools/mcp-connector
20. SDK compaction control is deprecated or removed. The context editing page says the compaction control parameter is deprecated in the TypeScript and Ruby SDKs and removed in Python SDK version 1.0. It recommends server side compaction over SDK compaction unless client side control is specifically needed. https://platform.claude.com/docs/en/build-with-claude/context-editing
21. Vertex AI has been renamed in the course material. The archived Google Cloud course says Claude now runs through Google Cloud Agent Platform, formerly Vertex AI, while the course address and some lesson names still use the old name. Use the new product name in search and setup advice, and expect old links to lag. https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai
22. Older context advice is being retired by Anthropic itself. The current Claude Code best practices page lists habits you can stop: managing the window aggressively, adding emphasis to missed instructions, using subagents mainly to protect context, and delegating for a better answer from the same model. It says most current models have a 1M token window with automatic compaction. That sits against older harness advice built for smaller windows and stronger context anxiety. Keep focused context and fresh reviewers. Drop the workaround framing, and retest on your model. https://code.claude.com/docs/en/best-practices
23. Academy advice pulls two ways on model choice. The model guides recommend starting on the most capable everyday model and lowering effort to save money, while the spend material offers an efficient mode that forces smaller models at low effort. Both cannot be the default. Settle it with cost per finished task on your own evals, not price per token. https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code
