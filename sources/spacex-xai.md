# SpaceX and xAI public AI guides

Checked on 23 December 2026. Rebuilt the same evening from the full text scrape archive: 326 URLs attempted, 299 pages archived, 27 failed and named below.

## Short answer

SpaceX itself does not appear to publish a public library of guides on using AI or agents under the SpaceX name or on spacex.com. Searches of official SpaceX pages found company pages about AI sites, supercomputers, jobs, investor results, and shop products. Those pages describe the business. They do not teach a reader how to prompt a model, build an agent, or run one safely.

The teaching material sits with the AI unit. That unit was xAI, then SpaceXAI, and is now called SpaceXSI in the pages checked here. Its public material is large and growing fast. It has three main parts. First, Grok Bot Guides at x.ai, which are field notes from staff who run bots for sales, marketing, engineering, support, and other jobs. Second, Grok University at learn.grok.com, which is a small course catalog. Third, the developer documentation, which the old docs.x.ai address now serves as docs.grok.com. That documentation covers the Grok API, Grok Bot, Grok Build, an Agent SDK, and a cookbook of worked examples.

So the honest split is this. Credit SpaceX with owning the unit and publishing investor and facilities material. Credit xAI, now SpaceXSI, with the guides. Do not cite a Grok Bot guide as a SpaceX rocket guide, and do not expect spacex.com to hold agent advice.

## Method and coverage

First pass, earlier on 23 December 2026, read the hub, the catalog, the documentation index, and twelve pages in full. Most Grok Bot guides were titles and one line summaries only. This rebuild rests on the full text scrape that landed the same evening. Every rule below was checked against archived page text, and corrections from that check are folded into the rule wording.

Scrape coverage, verified from the archive manifest on 23 December 2026 WAT:

1. 326 URLs attempted, 299 pages archived as full text Markdown, 27 failed. Archive size about 4.2 MB. Each archived page carries its source address and fetch time.
2. Archived by surface: 227 developer documentation pages at docs.grok.com, 62 Grok Bot guide links at grok.com, 28 cookbook examples, 4 media.x.ai files, 3 data.x.ai files, the x.ai guides hub, the docs.x.ai index, and 1 SpaceX investor PDF. The 227 documentation pages include 96 Grok Build pages, 73 developer API pages, 27 Grok Bot product pages, and 2 Grok app pages, with the overview page counted once.
3. The guides hub claims 61 guides across 9 teams. The archived hub page lists 61 dated guide entries, from 15 August 2026 to 22 December 2026. The scrape archived 62 guide links because the templates landing page sits beside the 61 guides and is not counted in the 61. The one guide gap from the first pass is therefore resolved: all 61 guides are in the archive in full text, plus the templates catalog page. Exact addresses for all 62 links are listed after the grouped inventory below.
4. Authorship split matters for evidence weight. About 37 of the 61 guides are dated December 2026, and most December sales and marketing entries are anonymous or Guides team search playbooks with mock chats and scenario numbers. The older entries, August to November 2026, are mostly named staff field notes with concrete operating detail. Treat playbook numbers as illustrative unless a guide ties them to a named person and a real run. Only two guides in the archive carry an explicit illustrative numbers note, so the absence of that note proves nothing.
5. Grok University: the catalog showed 22 items. All 22 item addresses were recovered from the official sitemap, plus the catalog, the home page, and one lesson page. None archived. Every learn.grok.com page returned zero characters to the scraper because the pages are script rendered. That is 25 of the 27 failures. Course titles and notes below come from the first pass catalog read. Course interiors remain unread, and no rule below rests on Grok University text.
6. SpaceX itself: 3 URLs in the set. The investor results PDF archived. The sites page and the supercomputers page at spacex.com returned zero characters, the other 2 failures. Neither is an AI guide, so the split conclusion stands on the first pass read and search, not on archived text.
7. Safety PDFs archived: 4 at media.x.ai and 3 at data.x.ai, covering the Frontier Artificial Intelligence Framework in two versions and five model cards. They are inventoried below. Rules below do not rest on deep reads of the PDFs.
8. Nothing behind a login was checked. Marketplace bot templates beyond the public catalog page, team dashboards, and paid course material are out of scope. No enrolment was attempted.

This file does not claim to hold every page the company has ever published. It holds every guide level page verified from the official hub, the official catalog, and the official documentation index on the date above, with the 27 failures named.

## Inventory

### SpaceX itself, for the record

These pages prove what SpaceX publishes under its own name. None of them is an AI use guide.

1. SpaceX Sites, https://www.spacex.com/sites. It lists AI research and training locations, including Palo Alto and the Memphis area cluster. It teaches nothing about using agents.
2. SpaceX Supercomputers, https://www.spacex.com/spacexsi/supercomputers. It describes the training cluster and community principles. It is facilities material.
3. SpaceX Reports Third Quarter 2026 Results, https://ir.spacex.com/files/content_files/SpaceX-Reports-Third-Quarter-2026-Results.pdf. It reports the Super Intelligence segment, Grok Bot, and compute growth for investors.

### Grok Bot Guides hub

Hub address: https://x.ai/bot/guides

The hub says 61 guides and 9 teams, and the archived hub page lists 61 dated entries from 15 August 2026 to 22 December 2026. All 61 guides are archived in full text, plus the templates landing page, which is the 62nd guide link and not counted in the 61. The grouped titles below come from the first pass listing. One featured guide, Every Sales Rep Deserves Their Own Research Team, sat above the list and was missed in that grouping. Exact addresses for all 62 links follow the grouped list. Many December entries read like search focused playbooks for sales and marketing, about 37 of the 61 guides. The older entries read more like personal field notes. Treat the two groups differently. Field notes show what one person actually ran. Playbooks show a pattern the guides team wants you to copy, and their numbers should be treated as illustrative unless tied to a named person and a real run.

Getting started:

1. How to Build a Team of AI Agents That Work Together Effectively. One job per bot, written limits, handoffs, and a human owner. Exact address: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
2. Giving Grok Bot a Voice. Dictated messages, calls, and bots sitting in meetings.
3. Grok Bot for Admins. Rollout, access controls, approval controls, and shared bots.
4. Grok Bot for Founders. A squad of bots for call prep, marketing, sales, and shipping.
5. Grok Bot for Work. Inbox, calendar, research, and one front door bot.
6. Getting Started with Grok Bot, also called Grok Bot 101. What a bot with a cloud computer is, how to stand one up, and how specialists chain. Exact address: https://grok.com/guides/bot/grok-bot-101
7. Templates for Grok Bot. What a template packages, and how to publish or install one.

Engineering, product, and design:

1. Best practices for building team Bots. MCP tools, onboarding, skills, dogfooding, and a support channel. Exact address: https://grok.com/guides/bot/best-practices-for-building-team-bots
2. Grok Bot for Linear. Investigating product problems and coordinating coding agents from Linear.
3. Grok Bot for Engineering. A fleet of engineer bots managing cloud coding agents.
4. How I run multiple teams of Grok Bots. One channel, roster, and board per project.
5. Grok Bot for mobile app development. Six bots running one mobile game studio.
6. Designing Grok Bot with Grok Bot. Exploring design ideas with real production assets while a person keeps judgment.
7. Grok Bot for PMs. Attention lists, shipping software, and bots that report to a product manager.

Sales:

1. AI Account Management After the Sale. Flags accounts that need attention and drafts next steps for approval.
2. Update Decks and Proposals After Every Customer Call With AI. Updates sales material in your template for review before sharing.
3. AI Sales Forecasting With Grok Bot. A Monday pipeline scoreboard where each number traces to a source.
4. How Sales Teams Use AI for Deal Intelligence and Scoring. Checks deal stages against buyer call transcripts.
5. How to Use AI for Event Follow-Up Emails That Drive Sales. Scores and routes badge scans and booth notes.
6. How to Use AI to Create a Sales Slide Deck for Every Deal Stage. Pulls from CRM, calls, and product data to keep decks current.
7. How to Automate Sales Follow-Up with AI After Every Call. Drafts follow up email and CRM updates from transcripts.
8. How to Use an AI Sales Bot for Outbound and Account Growth. Call prep, account health, and drafted next moves.
9. How to Automate Account Research With AI for Sales Teams. Source cited pre call briefs and account monitoring.
10. How to Use AI to Track B2B Intent Signals and Prioritize Sales Outreach. Ranks outreach from CRM, product, and public signals.
11. Prepare for Sales Calls with Confidence Using Grok Bot. Briefs on why you are meeting, who is in the room, and what is open.
12. AI Prospecting. Turns an ideal customer profile into a researched list and draft first touch email.
13. Battlecards and Sales Call Prep Reps Will Actually Use, with Grok Bot. Sourced battlecards and account briefs.
14. AI for SDR Teams. Ranks accounts by weekly buying signals and drafts first touches for approval.
15. AI Sales Coach with Grok Bot. Scores calls and picks one habit to practise.
16. How to Set Up AI for Lead Scoring on Inbound Leads. Scores leads and stages first replies as drafts.
17. How to Use an AI Sales Coaching Bot to Improve Your Calls. Scores calls on a six part rubric over time.
18. How to Use AI for Sales Pipeline Management and CRM Hygiene. Finds stale next steps and forecast risk, with edits drafted for approval.
19. AI buying signals. Turns buying signals and hiring changes into ranked outreach that waits for a yes.
20. AI lead enrichment with a source behind every field. Every fact carries a source, missing data stays blank, CRM writes wait.
21. AI sales email automation that drafts every sequence step in your voice. Stages each touch as a draft.
22. AI SDR agent templates you can install, evaluate, and share. Marketplace templates that leave out your secrets.
23. Scale outbound prospecting. More right fit buyers per rep, with every send waiting for a person.
24. Grok Bot for Granola. Meeting notes turned into day prep, follow ups, docs, and code tasks.
25. How to Use AI for Sales Prospecting to Scale GTM Outbound. Prioritised account lists and first touch drafts.
26. Grok Bot for Clay. Clay supplies data while bots handle enrichment, research, signals, and sequencing.
27. Grok Bot for Founder-Led Sales. Ideal customer research, design partners, call prep, and forecast.
28. Grok Bot for Post-Sales. One chief of staff bot, account specialists, and routines that keep promises visible.
29. Grok Bot for SDRs. Research packets, clear or flag intake, and staged work a person still sends.
30. Grok Bot for GTM. Enterprise go to market work with a chief of staff bot and live slides.

Marketing:

1. How to Use AI for Performance Marketing Across Bidding, Creative, and Reporting. Paid media loops with human approval gates.
2. How to Use AI for Writing Content That Sounds Like Your Team. Trains a writing partner on brand voice and style rules.
3. How to Use AI for Social Media Marketing in 2027. Draft first posts from internal updates, publishing stays with you.
4. How to Catch Runaway Ad Spend Early with Grok Bot. Daily spend checks across ad platforms with flags for approval.
5. How to Use AI for Competitive Intelligence and Sales Battlecards. Tracks competitor changes against a saved baseline.
6. How to Use an AI Marketing Bot to Run Ads and Outbound Campaigns. Proposes creative tests and drafts outbound, spend and sends wait for a yes.
7. When to Hand Your Video Edits to Team Bots. A video editor bot cuts, a content lead bot reviews, you approve the cleared cut.
8. Hiring Team Bots for Marketing. Recurring marketing work for bots, decisions stay with the team.
9. Grok Bot for Managing a Medical Editing Portal. Bots managing doctors who write medical content. Read with care, because medical content needs expert review.
10. Grok Bot for SEO and AEO. Site audits and fixes for search and AI answer visibility.
11. Grok Bot for Video Editing. Raw footage to short videos, with approval before cutting.
12. Grok Bot for Performance Marketing. A full ad program run by bots, with the parts people still do named.
13. Grok Bot for Marketing. Six bots from competitor research to ad shells and site pull requests.

Support, recruiting, and legal:

1. Grok Bot for Recruiting. Interview prep, scorecards, sourcing, and loop analysis.
2. Grok Bot for Legal Ops. Counsel meeting prep, Slack triage, contract work, and draft then human send review.
3. Grok Bot for Support. Connectors, five support jobs, and routines that run after you close the laptop.

Exact addresses, all 61 guides plus the templates landing page, from the archive manifest:

- Every Sales Rep Deserves Their Own Research Team: https://grok.com/guides/bot/account-research-team-for-sales-reps
- AI Account Management After the Sale: An Assistant That Keeps Your Book Growing: https://grok.com/guides/bot/ai-agent-account-management
- Update Decks and Proposals After Every Customer Call With AI: https://grok.com/guides/bot/ai-agent-deck-updates
- Prepare for Sales Calls with Confidence Using Grok Bot: https://grok.com/guides/bot/ai-agent-meeting-prep
- How to Catch Runaway Ad Spend Early with Grok Bot: https://grok.com/guides/bot/ai-agent-paid-media-management
- AI Prospecting: Turn Your Ideal Customer Profile Into Personalized Outreach: https://grok.com/guides/bot/ai-agent-prospecting-from-icp
- Battlecards and Sales Call Prep Reps Will Actually Use, with Grok Bot: https://grok.com/guides/bot/ai-agent-sales-enablement
- AI Sales Forecasting With Grok Bot: A Monday Pipeline Scoreboard You Can Trust: https://grok.com/guides/bot/ai-agent-sales-forecasting
- AI for SDR Teams: Build Outbound on Each Week's Buying Signals: https://grok.com/guides/bot/ai-agent-sdr-teams
- AI buying signals: How to prioritize accounts for outbound sales: https://grok.com/guides/bot/ai-buying-signals-outbound
- How to Use AI for Competitive Intelligence and Sales Battlecards: https://grok.com/guides/bot/ai-competitive-intelligence-battlecards
- How Sales Teams Use AI for Deal Intelligence and Scoring: https://grok.com/guides/bot/ai-deal-intelligence
- How to Use AI for Event Follow-Up Emails That Drive Sales: https://grok.com/guides/bot/ai-event-follow-up-emails
- How to Use AI for Performance Marketing Across Bidding, Creative, and Reporting: https://grok.com/guides/bot/ai-for-performance-marketing
- How to Set Up AI for Lead Scoring on Inbound Leads: https://grok.com/guides/bot/ai-inbound-lead-scoring
- AI lead enrichment with a source behind every field: https://grok.com/guides/bot/ai-lead-enrichment
- How to Use an AI Marketing Bot to Run Ads and Outbound Campaigns: https://grok.com/guides/bot/ai-marketing-bot-ads-outbound
- How to Use an AI Sales Bot for Outbound and Account Growth: https://grok.com/guides/bot/ai-sales-bot-for-outbound-and-account-growth
- AI Sales Coach with Grok Bot: Know What to Practice Before Your Next Call: https://grok.com/guides/bot/ai-sales-coach-with-grok-bot
- How to Use an AI Sales Coaching Bot to Improve Your Calls: https://grok.com/guides/bot/ai-sales-coaching-bot
- AI sales email automation that drafts every sequence step in your voice: https://grok.com/guides/bot/ai-sales-email-automation
- How to Use AI for Sales Pipeline Management and CRM Hygiene: https://grok.com/guides/bot/ai-sales-pipeline-management
- How to Use AI to Create a Sales Slide Deck for Every Deal Stage: https://grok.com/guides/bot/ai-sales-slide-deck-for-every-deal-stage
- AI SDR agent templates you can install, evaluate, and share: https://grok.com/guides/bot/ai-sdr-agent-templates
- How to Use AI for Writing Content That Sounds Like Your Team: https://grok.com/guides/bot/ai-writing-content-brand-voice
- How to Automate Sales Follow-Up with AI After Every Call: https://grok.com/guides/bot/automate-sales-follow-up-with-ai
- Best practices for building team Bots: https://grok.com/guides/bot/best-practices-for-building-team-bots
- Designing Grok Bot with Grok Bot: https://grok.com/guides/bot/designing-grok-bot-with-grok-bot
- Giving Grok Bot a Voice: https://grok.com/guides/bot/giving-grok-bot-a-voice
- Grok Bot 101: https://grok.com/guides/bot/grok-bot-101
- Grok Bot for Admins: https://grok.com/guides/bot/grok-bot-for-admins
- Grok Bot for Clay: https://grok.com/guides/bot/grok-bot-for-clay
- Grok Bot for Engineering: https://grok.com/guides/bot/grok-bot-for-engineering
- Grok Bot for Founder-Led Sales: https://grok.com/guides/bot/grok-bot-for-founder-led-sales
- Grok Bot for Founders: https://grok.com/guides/bot/grok-bot-for-founders
- Grok Bot for Granola: https://grok.com/guides/bot/grok-bot-for-granola
- Grok Bot for GTM: https://grok.com/guides/bot/grok-bot-for-gtm
- Grok Bot for Legal Ops: https://grok.com/guides/bot/grok-bot-for-legal-ops
- Grok Bot for Linear: https://grok.com/guides/bot/grok-bot-for-linear
- Grok Bot for Managing a Medical Editing Portal: https://grok.com/guides/bot/grok-bot-for-managing-a-medical-editing-portal
- Grok Bot for Marketing: https://grok.com/guides/bot/grok-bot-for-marketing
- Grok Bot for mobile app development: https://grok.com/guides/bot/grok-bot-for-mobile-app-development
- Grok Bot for Performance Marketing: https://grok.com/guides/bot/grok-bot-for-performance-marketing
- Grok Bot for PMs: https://grok.com/guides/bot/grok-bot-for-pms
- Grok Bot for Post-Sales: https://grok.com/guides/bot/grok-bot-for-post-sales
- Grok Bot for Recruiting: https://grok.com/guides/bot/grok-bot-for-recruiting
- Grok Bot for SDRs: https://grok.com/guides/bot/grok-bot-for-sdrs
- Grok Bot for SEO and AEO: https://grok.com/guides/bot/grok-bot-for-seo-and-aeo
- Grok Bot for Support: https://grok.com/guides/bot/grok-bot-for-support
- Grok Bot for Video Editing: https://grok.com/guides/bot/grok-bot-for-video-editing
- Grok Bot for Work: https://grok.com/guides/bot/grok-bot-for-work
- Hiring Team Bots for Marketing: https://grok.com/guides/bot/hiring-team-bots-for-marketing
- How I run multiple teams of Grok Bots: https://grok.com/guides/bot/how-i-run-multiple-teams-of-grok-bots
- How to Automate Account Research With AI for Sales Teams: https://grok.com/guides/bot/how-to-automate-account-research-with-ai
- How to Build a Team of AI Agents That Work Together Effectively: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
- How to Use AI for Sales Prospecting to Scale GTM Outbound: https://grok.com/guides/bot/how-to-use-ai-for-sales-prospecting-to-scale-gtm-outbound
- How to Use AI for Social Media Marketing in 2027: https://grok.com/guides/bot/how-to-use-ai-for-social-media-marketing
- How to Use AI to Track B2B Intent Signals and Prioritize Sales Outreach: https://grok.com/guides/bot/how-to-use-ai-to-track-b2b-intent-signals
- Scale outbound prospecting: Find more right-fit buyers per rep: https://grok.com/guides/bot/scale-outbound-prospecting
- Templates landing page (catalog of template bots, not counted in the 61 guides): https://grok.com/guides/bot/templates
- Templates for Grok Bot: https://grok.com/guides/bot/templates-for-grok-bot
- When to Hand Your Video Edits to Team Bots: https://grok.com/guides/bot/video-editing-team-bots

### Grok University

Catalog address: https://learn.grok.com/catalog
Home address: https://learn.grok.com/

The catalog showed 22 items. Formats were eLearning courses, articles, and recorded webinars. Titles and one line notes below come from the first pass catalog read. In the scrape, all 22 item addresses were recovered from the official sitemap, plus the catalog, the home page, and one lesson page, for 25 addresses in total. Every one returned zero characters because the pages are script rendered. No Grok University text is in the archive, course interiors remain unread, and no rule in this file rests on them. The 25 failed addresses are listed after the titles.

1. AI Adoption Maturity Model, article. Five levels of working with AI, from inline suggestions to orchestrating a team of agents.
2. AI Durable Skills Framework, article. Skills for working with AI tools and agents and thinking clearly with AI in the work.
3. AI Foundations, eLearning. How a model produces a response, choosing models, spotting hallucinations, token costs, context, and handing work to agents.
4. Cloud Agents and Automations, recorded webinar. Running cloud agents in parallel and checking their work.
5. Coding Agents, eLearning. How models and coding agents work, from tokens and context onward.
6. Directing Agents, eLearning. Directing several Grok Build agents, with context, shared rules, tools, and split tasks.
7. Getting Started With Grok Bot in 5 Steps, article. From a named bot to a teammate that saves time.
8. Getting Started With Grok Build, eLearning. Handing coding work to Grok Build, modes, Auto, reviewing changes, and rules.
9. Grok Bot Best Practices, article. Twenty practical tips for real work with Grok Bot.
10. Grok Bot for Admins, recorded webinar. Safe rollout, MCP, and network guardrails.
11. Grok Bot for Customer Support, recorded webinar. Answering and flagging support tickets.
12. Grok Bot for Enterprise Teams, recorded webinar. Bots across departments and teaching browser tasks.
13. Grok Bot for Financial Services, recorded webinar. Governed analyst workflows.
14. Grok Bot for GTM, recorded webinar. Inbox, call prep, and prospecting for a sales week.
15. Grok Bot for Marketing, eLearning. Splitting a launch across specialist bots.
16. Grok Build for Admins, recorded webinar. Sign in, teams, models, and safe agent controls.
17. Introduction to Grok Bot, eLearning. First focused bot, connected apps, skills, routines, approvals, and safe team habits.
18. Meet Grok Bot: Your Team of AI Agents, recorded webinar. Routing work across bots and coordinating handoffs.
19. Model Selection and Token Efficiency, recorded webinar. What drives token cost, model and effort choice, Auto, and grounded prompts.
20. Rules, Skills, and MCPs, recorded webinar. Where a rule belongs and how to write rules that steer agents.
21. Ship Code at Scale with Grok Bot and Cursor, recorded webinar. Shared threads and multiplayer engineering work. Note the Cursor name, which is older product language.
22. SpaceXSI for Higher Education, recorded webinar. Grok Bot, Grok Voice, and Grok Build across campus work.

One course page address verified through search: Meet Grok Bot, inside Introduction to Grok Bot, https://learn.grok.com/learn/course/introduction-to-grok-bot/meet-grok-bot/meet-grok-bot. It teaches naming a bot, giving it a role and standing brief, shared cloud computer limits, routines, templates, connected apps, and approval layers.


Failed scrape addresses, all 25, empty script rendered shells:

- https://learn.grok.com/catalog
- https://learn.grok.com/
- https://learn.grok.com/learn/course/introduction-to-grok-bot/meet-grok-bot/meet-grok-bot
- https://learn.grok.com/learn/article/getting-started-with-grok-bot-in-5-steps
- https://learn.grok.com/learn/article/grok-bot-best-practices
- https://learn.grok.com/learn/article/ai-durable-skills-framework
- https://learn.grok.com/learn/article/ai-adoption-maturity-model
- https://learn.grok.com/courses/rules-skills-and-mcps
- https://learn.grok.com/courses/coding-agents
- https://learn.grok.com/courses/grok-bot-for-admins
- https://learn.grok.com/courses/getting-started-with-grok-build
- https://learn.grok.com/courses/meet-grok-bot-your-team-of-ai-agents
- https://learn.grok.com/courses/ai-foundations
- https://learn.grok.com/courses/grok-bot-for-marketing
- https://learn.grok.com/courses/introduction-to-grok-bot
- https://learn.grok.com/courses/ship-code-at-scale-with-grok-bot-and-cursor
- https://learn.grok.com/courses/directing-agents
- https://learn.grok.com/courses/grok-bot-for-gtm-from-prospecting-to-customer-calls
- https://learn.grok.com/courses/grok-bot-for-enterprise-teams
- https://learn.grok.com/courses/cloud-agents-and-automations-building-a-self-driving-codebase
- https://learn.grok.com/courses/spacexsi-for-higher-education
- https://learn.grok.com/courses/model-selection-token-efficiency
- https://learn.grok.com/courses/grok-build-for-admins
- https://learn.grok.com/courses/grok-bot-for-customer-support
- https://learn.grok.com/courses/grok-bot-for-financial-services

### Developer documentation, Grok API guides

Index address: https://docs.x.ai/llms.txt. The index now names the site SpaceXSI Docs and points to docs.grok.com. Every page below is also readable as markdown at the address shown.

Getting started and models:

1. Overview, https://docs.grok.com/overview.md. What the platform offers and where to start.
2. Quickstart, https://docs.grok.com/developers/quickstart.md. First API call in several SDKs.
3. Models, https://docs.grok.com/developers/models.md. Model list and choice.
4. Grok 4.7, https://docs.grok.com/developers/grok-4-7.md. Current flagship model page.
5. Pricing, https://docs.grok.com/developers/pricing.md. Token and tool prices. Check the date before budgeting.
6. Release notes, https://docs.grok.com/developers/release-notes.md. Model and API changes over time.
7. Model retirement, May 15, https://docs.grok.com/developers/migration/may-15-retirement.md. What retired and what replaces it.
8. Image quality retirement, Nov 2, https://docs.grok.com/developers/migration/imagine-image-quality-nov-2.md. Image model change notice.

Text and reasoning:

1. Text generation, https://docs.grok.com/developers/model-capabilities/text/generate-text.md. Responses API, stored conversations, and encrypted thinking content.
2. Streaming, https://docs.grok.com/developers/model-capabilities/text/streaming.md. Server sent events for long answers.
3. Reasoning, https://docs.grok.com/developers/model-capabilities/text/reasoning.md. Reasoning effort and encrypted reasoning.
4. Structured outputs, https://docs.grok.com/developers/model-capabilities/text/structured-outputs.md. JSON schema answers and which schema rules are truly enforced.
5. Image understanding, https://docs.grok.com/developers/model-capabilities/images/understanding.md. Reading images in text requests.
6. Multi-agent, https://docs.grok.com/developers/model-capabilities/text/multi-agent.md. Beta research model with 4 or 16 agents and a leader synthesis.
7. Best practices, https://docs.grok.com/developers/model-capabilities/text/best-practices.md. API choice, reasoning carry over, caching, settings, and evaluations. This is the strongest single API guide.
8. Migrate to the Responses API, https://docs.grok.com/developers/model-capabilities/text/comparison.md. Maps old Chat Completions fields to the new API.
9. Chat Completions, legacy, https://docs.grok.com/developers/model-capabilities/legacy/chat-completions.md. Old endpoint, kept for migration only.

Images and video:

1. Imagine overview, https://docs.grok.com/developers/model-capabilities/imagine.md. Image and video model family.
2. Image generation, https://docs.grok.com/developers/model-capabilities/images/generation.md. Creating images by prompt.
3. Image editing, https://docs.grok.com/developers/model-capabilities/images/editing.md. Editing one image.
4. Multi-image editing, https://docs.grok.com/developers/model-capabilities/images/multi-image-editing.md. Editing with several reference images.
5. Image prompting guide, https://docs.grok.com/developers/model-capabilities/images/prompting-guide.md. How to write image prompts that land.
6. Video overview, https://docs.grok.com/developers/model-capabilities/video/overview.md. Video model options.
7. Video generation, https://docs.grok.com/developers/model-capabilities/video/generation.md. Text to video.
8. Image to video, https://docs.grok.com/developers/model-capabilities/video/image-to-video.md. Animating a still image.
9. Reference to video, https://docs.grok.com/developers/model-capabilities/video/reference-to-video.md. Video guided by reference material.
10. Video editing, https://docs.grok.com/developers/model-capabilities/video/editing.md. Changing existing video.
11. Video extension, https://docs.grok.com/developers/model-capabilities/video/extension.md. Making a clip longer.
12. Generated media files, https://docs.grok.com/developers/model-capabilities/imagine/files.md. Handling generated files, with input and output subpages in the index.

Voice:

1. Voice overview, https://docs.grok.com/developers/model-capabilities/audio/voice.md. Voice product map.
2. Speech to speech, https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech.md. Realtime voice agent API.
3. SIP phone calls, https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech/sip.md. Connecting voice agents to phone systems.
4. Voice prompting guide, https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech/prompting-guide.md. System prompt shape for voice agents. One of the most transferable guides in this lane.
5. Text to speech, https://docs.grok.com/developers/model-capabilities/audio/text-to-speech.md. Spoken audio from text, with timestamps.
6. Speech to text, https://docs.grok.com/developers/model-capabilities/audio/speech-to-text.md. Transcription.
7. Custom voices, https://docs.grok.com/developers/model-capabilities/audio/custom-voices.md. Creating and using custom voices. Check consent rules before use.
8. Ephemeral tokens, https://docs.grok.com/developers/model-capabilities/audio/ephemeral-tokens.md. Short lived tokens so browsers never hold your main key.

Tools and search:

1. Tools overview, https://docs.grok.com/developers/tools/overview.md. Built in tools against your own function tools, and how tool pricing works.
2. Function calling, https://docs.grok.com/developers/tools/function-calling.md. Defining tools, running them locally, and returning results.
3. Web search, https://docs.grok.com/developers/tools/web-search.md. Live web search and browsing, domain filters, image options, and user location.
4. X search, https://docs.grok.com/developers/tools/x-search.md. Searching X posts, users, and threads.
5. Code execution, https://docs.grok.com/developers/tools/code-execution.md. Python in a sandbox.
6. Image generation tool, https://docs.grok.com/developers/tools/image-generation.md. Generating and editing images inside a conversation.
7. Collections search, https://docs.grok.com/developers/tools/collections-search.md. Retrieval over your uploaded documents.
8. Remote MCP tools, https://docs.grok.com/developers/tools/remote-mcp.md. Connecting external MCP servers, with tool allow lists.
9. Citations, https://docs.grok.com/developers/tools/citations.md. Getting source addresses back and showing them.
10. Streaming and sync, https://docs.grok.com/developers/tools/streaming-and-sync.md. Tool events in streamed and non streamed calls.
11. Tool usage details, https://docs.grok.com/developers/tools/tool-usage-details.md. Turn limits and telling tool call types apart.
12. Advanced usage, https://docs.grok.com/developers/tools/advanced-usage.md. Mixing server tools with your own tools and keeping agent state across turns.

Files, collections, and production running:

1. Files, https://docs.grok.com/developers/files.md. Uploading and using files.
2. Managing files, https://docs.grok.com/developers/files/managing-files.md. File lifecycle.
3. Public URLs, https://docs.grok.com/developers/files/public-urls.md. Sharing files by address.
4. Chat with files, https://docs.grok.com/developers/model-capabilities/files/chat-with-files.md. Asking questions over documents.
5. Collections, https://docs.grok.com/developers/files/collections.md. Document collections for retrieval, with API, metadata, and console subpages in the index.
6. Rate limits, https://docs.grok.com/developers/rate-limits.md. Request limits by team.
7. Prompt caching, https://docs.grok.com/developers/advanced-api-usage/prompt-caching.md. Cache basics, with subpages on how it works, maximising hits, what breaks it, pricing, and best practices.
8. Context compaction, https://docs.grok.com/developers/advanced-api-usage/context-compaction.md. Keeping long conversations inside the context window.
9. Priority processing, https://docs.grok.com/developers/advanced-api-usage/priority-processing.md. Faster processing tier.
10. Batch API, https://docs.grok.com/developers/advanced-api-usage/batch-api.md. Large offline jobs at lower cost.
11. Deferred completions, https://docs.grok.com/developers/advanced-api-usage/deferred-chat-completions.md. Delayed completion pattern.
12. Async requests, https://docs.grok.com/developers/advanced-api-usage/async.md. Non blocking request patterns.
13. WebSocket mode, https://docs.grok.com/developers/advanced-api-usage/websocket-mode.md. Lower latency for long agent loops.
14. Regional endpoints, https://docs.grok.com/developers/advanced-api-usage/regions.md. Choosing a region.
15. mTLS authentication, https://docs.grok.com/developers/advanced-api-usage/mtls.md. Certificate based authentication.
16. Custom moderation, https://docs.grok.com/developers/advanced-api-usage/custom-moderation-controls.md. Your own moderation controls on outputs.
17. Output watermarking, https://docs.grok.com/developers/advanced-api-usage/watermarking.md. Marking generated media.
18. Cost tracking, https://docs.grok.com/developers/cost-tracking.md. Reading usage and cost fields.
19. Debugging errors, https://docs.grok.com/developers/debugging.md. Error handling basics.
20. Troubleshooting reasoning, https://docs.grok.com/developers/advanced-api-usage/troubleshooting-reasoning.md. Finding where reasoning carry over breaks.
21. Troubleshooting tool call IDs, https://docs.grok.com/developers/advanced-api-usage/troubleshooting-tool-call-ids.md. Fixing tool result matching.
22. FAQ, general, https://docs.grok.com/developers/faq/general.md. Common questions, with data and privacy, accounts, billing, and team subpages in the index.
23. Docs MCP, https://docs.grok.com/developers/docs-mcp.md. Letting an agent search these docs through MCP.
24. Community integrations, https://docs.grok.com/developers/community.md. Third party platforms, including Vertex AI and Microsoft Foundry subpages.

SDK pages are in the index under TypeScript SDK, with subpages for responses, structured outputs, tools, images and video, files and batch, voice, models, and configuration. Start at https://docs.grok.com/developers/sdk/typescript.md.

### Developer documentation, Grok Build

Grok Build is the coding agent product. Its documentation is very large and includes material that reads like inherited Cursor documentation with new names. The guide level pages worth injecting are these.

Learn course:

1. Course overview, https://docs.grok.com/build/agents-window/learn.md. Map of the learn course.
2. How AI models work, https://docs.grok.com/build/agents-window/learn/how-ai-models-work.md. Model basics for coders.
3. Hallucinations, https://docs.grok.com/build/agents-window/learn/hallucination-limitations.md. Where models invent and how to guard.
4. Tokens and pricing, https://docs.grok.com/build/agents-window/learn/tokens-pricing.md. What tokens cost and why context size matters.
5. Context, https://docs.grok.com/build/agents-window/learn/context.md. What the agent can see and how to feed it well.
6. Tool calling, https://docs.grok.com/build/agents-window/learn/tool-calling.md. How agents call tools.
7. Agents, https://docs.grok.com/build/agents-window/learn/agents.md. What an agent loop is.
8. Working with agents, https://docs.grok.com/build/agents-window/learn/working-with-agents.md. Day to day direction of coding agents.
9. Understanding your codebase, https://docs.grok.com/build/agents-window/learn/understanding-your-codebase.md. Using an agent to learn a repo.
10. Developing features, https://docs.grok.com/build/agents-window/learn/creating-features.md. Feature work with an agent.
11. Finding and fixing bugs, https://docs.grok.com/build/agents-window/learn/finding-fixing-bugs.md. Bug work with an agent.
12. Reviewing and testing code, https://docs.grok.com/build/agents-window/learn/reviewing-testing.md. Review and test habits.
13. Customizing agents, https://docs.grok.com/build/agents-window/learn/customizing-agents.md. Rules, skills, and settings.
14. Putting it all together, https://docs.grok.com/build/agents-window/learn/putting-it-together.md. End to end workflow.

Agent use and customisation:

1. Agents Window overview, https://docs.grok.com/build/agents-window/agent/overview.md. The agent surface.
2. Agent review, https://docs.grok.com/build/agents-window/agent/agent-review.md. Reviewing agent changes before accepting them.
3. Planning, https://docs.grok.com/build/agents-window/agent/plan-mode.md. Plan mode before code changes.
4. Prompting, https://docs.grok.com/build/agents-window/agent/prompting.md. Writing prompts for coding agents.
5. Voice chat, https://docs.grok.com/build/agents-window/agent/voice-chat.md. Talking to the coding agent.
6. Debugging, https://docs.grok.com/build/agents-window/agent/debug-mode.md. Debug mode workflow.
7. Design mode, https://docs.grok.com/build/agents-window/agent/design-mode.md. Visual design work with agents.
8. Agent security, https://docs.grok.com/build/agents-window/agent/security.md. Permissions and run modes, with a run modes subpage.
9. Terminal tool, https://docs.grok.com/build/agents-window/agent/tools/terminal.md. Agent shell access and controls.
10. Browser tool, https://docs.grok.com/build/agents-window/agent/tools/browser.md. Agent browser use.
11. Search tool, https://docs.grok.com/build/agents-window/agent/tools/search.md. Codebase search.
12. Canvases, https://docs.grok.com/build/agents-window/agent/tools/canvas.md. Shared visual work surfaces.
13. Worktrees, https://docs.grok.com/build/agents-window/configuration/worktrees.md. Parallel agents on separate branches.
14. Rules, https://docs.grok.com/build/agents-window/rules.md. Standing project rules for agents.
15. Skills, https://docs.grok.com/build/agents-window/skills.md. Reusable procedures agents load when relevant.
16. Subagents, https://docs.grok.com/build/agents-window/subagents.md. Specialist child agents.
17. Hooks, https://docs.grok.com/build/agents-window/hooks.md. Code that runs on agent events.
18. MCP, https://docs.grok.com/build/agents-window/mcp.md. Connecting MCP servers to the coding agent.
19. Plugins, https://docs.grok.com/build/agents-window/plugins.md. Packaged agent extensions.

Task guides:

1. Code understanding, https://docs.grok.com/build/agents-window/guides/code-understanding.md.
2. Prototyping, https://docs.grok.com/build/agents-window/guides/prototyping.md.
3. Cloud Agents, https://docs.grok.com/build/agents-window/guides/cloud-agents.md.
4. Code modernization, https://docs.grok.com/build/agents-window/guides/code-modernization.md.
5. Debugging, https://docs.grok.com/build/agents-window/guides/debugging.md.
6. Test generation, https://docs.grok.com/build/agents-window/guides/test-generation.md.
7. Code review, https://docs.grok.com/build/agents-window/guides/code-review.md.
8. Documentation, https://docs.grok.com/build/agents-window/guides/documentation.md.
9. Web development, https://docs.grok.com/build/agents-window/guides/web-development.md.
10. Data science, https://docs.grok.com/build/agents-window/guides/data-science.md.
11. Language guides for Python, JavaScript and TypeScript, Swift, Java, and C sharp sit in the index under guides. Role guides for product managers, designers, sales engineers, and support sit there too.

Cloud agents and safety:

1. Cloud Agents overview, https://docs.grok.com/build/agents-window/cloud-agent.md. Background coding agents.
2. Cloud Agents best practices, https://docs.grok.com/build/agents-window/cloud-agent/best-practices.md. Running cloud agents well.
3. Environment setup, https://docs.grok.com/build/agents-window/cloud-agent/setup.md. Preparing a cloud environment agents can build in, with configuration in code, base configuration, Docker image, Windows, macOS, and nested virtualisation subpages.
4. Automations, https://docs.grok.com/build/agents-window/cloud-agent/automations.md. Scheduled and triggered agent work.
5. Bugbot, https://docs.grok.com/build/agents-window/bugbot.md. Automated code review bot.
6. Security review, https://docs.grok.com/build/agents-window/security-review.md. Agent security review of changes.
7. Vulnerability remediation, https://docs.grok.com/build/agents-window/vulnerability-remediation.md. Fixing findings with agents.
8. PR routing and approval, https://docs.grok.com/build/agents-window/approval-agents.md. Routing pull requests by risk.
9. Cloud security, https://docs.grok.com/build/agents-window/cloud-agent/security.md. Secrets, network, private connectivity, VPN, and identity subpages sit under it in the index.
10. Permissions reference, https://docs.grok.com/build/agents-window/reference/permissions.md. What agents may do without asking.
11. Sandbox reference, https://docs.grok.com/build/agents-window/reference/sandbox.md. Isolated execution limits.
12. Ignore files, https://docs.grok.com/build/agents-window/reference/ignore-file.md. Keeping files away from agents.
13. Agent troubleshooting, https://docs.grok.com/build/agents-window/help/troubleshooting/agent-issues.md. Common agent failures and fixes.

Terminal product pages in the index cover modes and commands, plan mode, sessions, background tasks, dashboard, subagents, agent messaging, workflows, worktrees, headless scripting, AGENTS.md project rules, skills and plugins, MCP servers, hooks, permissions, sandbox, and enterprise deployment. Start at https://docs.grok.com/build/overview.md.

Admin, billing, and enterprise control pages fill a large part of the index. They matter for a company rollout, not for learning agent craft. The most useful entry points are enterprise overview at https://docs.grok.com/build/agents-window/enterprise.md, admin setup guide at https://docs.grok.com/build/agents-window/enterprise/admin-setup-guide.md, LLM safety and controls at https://docs.grok.com/build/agents-window/enterprise/llm-safety-and-controls.md, and security hardening at https://docs.grok.com/build/agents-window/enterprise/security-hardening.md.

### Developer documentation, Grok Bot product

1. Overview, https://docs.grok.com/grok-bot/overview.md. What Grok Bot is.
2. Get started, https://docs.grok.com/grok-bot/get-started.md. Install, sign in, first task, first routine. Address verified through search.
3. Use cases, https://docs.grok.com/grok-bot/use-cases.md. Jobs bots are used for.
4. How Grok Bot works, https://docs.grok.com/grok-bot/how-grok-bot-works.md. Memory, connected apps, shared cloud computer, secure forms, and Auto Review in one walkthrough. Address verified through search.
5. Create and manage Bots, https://docs.grok.com/grok-bot/bots.md. Bot profiles and lifecycle.
6. Message and collaborate, https://docs.grok.com/grok-bot/chat-and-collaboration.md. Group chats and bot to bot work.
7. Files and results, https://docs.grok.com/grok-bot/files-and-results.md. Where outputs live.
8. Pages, https://docs.grok.com/grok-bot/pages.md. Bot made pages, with a make and share subpage.
9. Apps, https://docs.grok.com/grok-bot/apps.md. Connected apps catalogue.
10. Use the computer and apps, https://docs.grok.com/grok-bot/computer-and-apps.md. Browser and desktop work by bots.
11. Skills and routines, https://docs.grok.com/grok-bot/skills-routines-and-automations.md. Reusable procedures and scheduled work.
12. When your Bot takes initiative, https://docs.grok.com/grok-bot/initiative.md. Proactive bot behaviour and its limits.
13. Approvals and privacy, https://docs.grok.com/grok-bot/approvals-security-and-privacy.md. Ask first rules and privacy controls.
14. Vault and secure sign-in, https://docs.grok.com/grok-bot/vault.md. Saved logins and secure secret forms.
15. Team Bots, https://docs.grok.com/grok-bot/team-bots.md. Shared bots, with a create and share subpage.
16. Slack, https://docs.grok.com/grok-bot/slack.md. Bots in Slack.
17. Microsoft Teams, https://docs.grok.com/grok-bot/microsoft-teams.md. Bots in Teams.
18. Meetings, https://docs.grok.com/grok-bot/meetings.md. Bots in meetings.
19. Tag bot on X, https://docs.grok.com/grok-bot/tag-on-x.md. Calling a bot from X.
20. Grok Bot for mobile, https://docs.grok.com/grok-bot/mobile.md. Phone use.
21. Admin overview, https://docs.grok.com/grok-bot/teams-and-enterprises.md. Team rollout entry point.
22. Deploy to your organization, https://docs.grok.com/grok-bot/deployment.md. Rollout steps, with single tenant, identity, and computers pages in the index.
23. Security, https://docs.grok.com/grok-bot/security.md. Security model, with subpages on network, bot computers, data and privacy, approvals and auto review, logging and audit, recommended configuration, inference hooks, private networks, proxies, and Okta.
24. Routine triggers, https://docs.grok.com/grok-bot/routine-triggers.md. What can start a routine.
25. MCP support, https://docs.grok.com/grok-bot/mcp.md. MCP servers in Grok Bot.
26. Troubleshooting, https://docs.grok.com/grok-bot/troubleshooting.md. Common failures.
27. FAQ, https://docs.grok.com/grok-bot/faq.md. Common questions.

Grok app pages in the index cover connectors for Drive, Gmail, Calendar, Outlook, SharePoint, OneDrive, Teams, and Salesforce, plus custom MCP tunnelling and business user guidance. Start at https://docs.grok.com/grok/overview.md and https://docs.grok.com/grok/connectors.md.

### Developer documentation, Agent SDK

The Agent SDK builds bots and agents as code. Guide level pages:

1. Agent SDK overview, https://docs.grok.com/build/agents-window/agent-sdk.md. Build, test, and deploy agents as code.
2. Build a PR reviewer, https://docs.grok.com/build/agents-window/agent-sdk/quickstart.md. First agent, with GitHub webhooks.
3. GitHub guide, https://docs.grok.com/build/agents-window/agent-sdk/guides/github.md. Reading pull requests and writing reviews back.
4. Slack guide, https://docs.grok.com/build/agents-window/agent-sdk/guides/slack.md. Waking an agent from mentions and replying in thread.
5. Microsoft Teams guide, https://docs.grok.com/build/agents-window/agent-sdk/guides/teams.md. Teams mentions and chats.
6. Webhooks and custom channels, https://docs.grok.com/build/agents-window/agent-sdk/guides/webhooks.md. Provider events with one conversation per object.
7. Convert a Grok Build automation, https://docs.grok.com/build/agents-window/agent-sdk/guides/convert-automation.md. Dashboard automation to code project.
8. OpenTelemetry, https://docs.grok.com/build/agents-window/agent-sdk/guides/opentelemetry.md. Traces, metrics, and logs per turn.
9. GitLab guide, https://docs.grok.com/build/agents-window/agent-sdk/guides/gitlab.md. Merge request review and pipeline triage.
10. Bitbucket guide, https://docs.grok.com/build/agents-window/agent-sdk/guides/bitbucket.md. Pull request review on Bitbucket.
11. PagerDuty guide, https://docs.grok.com/build/agents-window/agent-sdk/guides/pagerduty.md. Incident response agent.
12. Linear guide, https://docs.grok.com/build/agents-window/agent-sdk/guides/linear.md. Triage on new issues.
13. Extensions, https://docs.grok.com/build/agents-window/agent-sdk/reference/extensions.md. Packaged tools, skills, and connections.
14. Grok Build cloud agents from the SDK, https://docs.grok.com/build/agents-window/agent-sdk/guides/cloud-agents.md. Handing coding work to cloud agents within chosen repos.
15. Self-improvement, https://docs.grok.com/build/agents-window/agent-sdk/guides/improve.md. Agent proposes changes to its own source by branch and pull request, review kept separate.
16. Host MCP OAuth, https://docs.grok.com/build/agents-window/agent-sdk/guides/mcp-oauth.md. Authorising a private MCP server and constraining its tools.
17. Per-user MCP connections, https://docs.grok.com/build/agents-window/agent-sdk/guides/per-user-connections.md. Calling connectors as the signed in person.
18. Peer agents, https://docs.grok.com/build/agents-window/agent-sdk/guides/agent-to-agent.md. Consulting a specialist agent or its deterministic tools.
19. Deployment, https://docs.grok.com/build/agents-window/agent-sdk/deployment.md. Hosted deploy or one secure process on your own infrastructure.
20. Workload identity, https://docs.grok.com/build/agents-window/agent-sdk/guides/workload-identity.md. Short lived tokens instead of static keys.
21. Evals, https://docs.grok.com/build/agents-window/agent-sdk/evals.md. Measuring agent behaviour.
22. Hillclimbing, https://docs.grok.com/build/agents-window/agent-sdk/hillclimbing.md. Improving behaviour through repeated evals.
23. Build with a coding agent, https://docs.grok.com/build/agents-window/agent-sdk/building-with-agents.md. Delegating agent creation and verification to a coding agent.
24. Fix common agent problems, https://docs.grok.com/build/agents-window/agent-sdk/troubleshooting.md. Symptom to fix, then session trace.
25. Instructions reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/instructions.md. Writing the always on system prompt so it holds up.
26. Tools reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/tools.md. Typed tools, dry run effects, and calling tools without a model turn.
27. Skills reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/skills.md. On demand procedures loaded only when relevant.
28. MCP connections reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/connections.md. Remote, local, account, and peer agent tools.
29. Subagents reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/subagents.md. Specialist child agents.
30. Channels reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/channels.md. Custom routes, state, and authentication.
31. Schedules and reminders, https://docs.grok.com/build/agents-window/agent-sdk/reference/schedules.md. Cron runs and durable wakes.
32. Hooks reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/hooks.md. Audit logs and transcript mirrors after events.
33. Memory reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/memory.md. Recall per user, per channel, or shared.
34. Evals reference, https://docs.grok.com/build/agents-window/agent-sdk/reference/evals.md. Cases, trajectories, and assertions.
35. Sessions and streaming, https://docs.grok.com/build/agents-window/agent-sdk/reference/sessions.md. How conversations continue and where data lives.

### Cookbook worked examples

1. Article to Read-Along, https://docs.grok.com/cookbook/examples/article-to-read-along.md. Audio with word highlighting.
2. Live Interpreter, https://docs.grok.com/cookbook/examples/live-interpreter.md. Realtime spoken translation with a short lived token.
3. Photo to Talking Character, https://docs.grok.com/cookbook/examples/photo-to-talking-character.md. Image and video models combined.
4. Podcast from a Link, https://docs.grok.com/cookbook/examples/podcast-from-a-link.md. Article or PDF to two host podcast.
5. Screenshot to React Component, https://docs.grok.com/cookbook/examples/screenshot-to-component.md. UI screenshot to code, then visual comparison and fix.
6. Company to Call Brief, https://docs.grok.com/cookbook/examples/company-to-call-brief.md. Web and X search plus CRM functions in your app.
7. CSV to Answers, https://docs.grok.com/cookbook/examples/csv-to-answers.md. Sandboxed data analysis with shown code and a chart.
8. Database over MCP, https://docs.grok.com/cookbook/examples/database-over-mcp.md. Read only SQLite MCP server, schema first, then SQL.
9. Docs to Cited Answers, https://docs.grok.com/cookbook/examples/docs-to-cited-answers.md. Answers that cite passages, with metadata filters.
10. Mobile Voice Apps, https://docs.grok.com/cookbook/examples/voice-agent-mobile.md. Native voice apps.
11. Phone Voice Agent, https://docs.grok.com/cookbook/examples/voice-agent-phone.md. Voice agent by phone.
12. Photo to Time-Lapse, https://docs.grok.com/cookbook/examples/photo-to-time-lapse.md. Image editing sequence to video.
13. Product Photo to Video Ad, https://docs.grok.com/cookbook/examples/product-video-ad.md. Brief, scenes, and animation.
14. Prompt Caching, https://docs.grok.com/cookbook/examples/prompt-caching.md. What cache saves and what breaks it, shown side by side.
15. Prompt Injection Defenses, https://docs.grok.com/cookbook/examples/prompt-injection-defenses.md. Poisoned pages against four layered defences.
16. Reasoning Effort Evals, https://docs.grok.com/cookbook/examples/reasoning-effort-evals.md. Cheapest effort that is still good enough, graded by code and a judge.
17. Receipts to Spreadsheet, https://docs.grok.com/cookbook/examples/receipts-to-spreadsheet.md. Double reading receipts and flagging disagreement.
18. Reviews to Themes, https://docs.grok.com/cookbook/examples/reviews-to-themes.md. Batch labelling with counts and quotes.
19. Storyboard to Short Film, https://docs.grok.com/cookbook/examples/storyboard-to-film.md. Premise to shots, keyframes, video, and narration.
20. Topics to Morning Briefing, https://docs.grok.com/cookbook/examples/topics-to-morning-briefing.md. Spoken briefing with memory of past stories and a cost cap.
21. Web Voice Agent, https://docs.grok.com/cookbook/examples/voice-agent-web.md. Browser voice client with Python or Node backend.
22. X Post to Fact-Check, https://docs.grok.com/cookbook/examples/x-post-fact-check.md. Claim checks with a source for every sentence.
23. X Sentiment Tracker, https://docs.grok.com/cookbook/examples/x-sentiment-tracker.md. Sentiment scoring from live X posts.
24. Bug Report to Fix, https://docs.grok.com/cookbook/examples/bug-report-to-fix.md. Reproduce with a failing test, fix, rerun, checking commands before they run.
25. Meeting to Action Items, https://docs.grok.com/cookbook/examples/meeting-to-action-items.md. Live captions, decisions, and answers linked to transcript moments.
26. Refund Agent with Human Approval, https://docs.grok.com/cookbook/examples/refund-agent-human-approval.md. Stops before a refund, waits for approval, resumes after restart.
27. Video Dubbing, https://docs.grok.com/cookbook/examples/video-dubbing.md. Dubbing with line timing.
28. WebRTC Voice Agent, https://docs.grok.com/cookbook/examples/voice-agent-webrtc.md. Low latency browser voice.

### Safety and model cards

1. Frontier Artificial Intelligence Framework, effective 30 June 2026, https://media.x.ai/v1/website/xai-frontier-artificial-intelligence-framework-30-june-2026-f1f0c916.pdf. Risk domains are weapons of mass harm, offensive cyber work, loss of control, and harmful manipulation. It promises yearly systemic risk assessment and smaller checks at trigger points.
2. Frontier Artificial Intelligence Framework, older version dated 30 December 2025, https://data.x.ai/2025-12-31-xai-frontier-artificial-intelligence-framework.pdf. Keep only to see what changed. Use the June 2026 version for current claims.
3. Grok 4.7 model card, 21 September 2026, https://media.x.ai/v1/website/4p7card-5eccc980.pdf. Coding, knowledge work, safety domains, and a warning against autonomous high stakes decisions without human oversight.
4. Grok 4.6 model card, August 2026, https://media.x.ai/v1/website/card-4p6-4cd2dc57.pdf. Capability and safety detail for the prior model.
5. Grok 4.5 model card, July 2026, https://media.x.ai/v1/website/4p5-5184fdf9.pdf. First model in that family, built with Cursor.
6. Grok 4.20 system card, 7 April 2026, https://data.x.ai/2026-04-07-grok-4-20-model-card.pdf. Single and multi agent modes, refusal testing, and agent harm and prompt injection results.
7. Grok Code Fast 1 model card, 26 August 2025, https://data.x.ai/2025-08-26-grok-code-fast-1-model-card.pdf. Coding model trained for agentic harnesses and tool use. Dated now, useful as history.

An acceptable use policy dated 2 January 2025 also surfaced in search. That date is old enough that I would not rely on it without checking the current legal pages first. Its plain rule still reads well: obey the law, do not harm people or property, respect guardrails, and disclose AI use where it matters.


## Distilled rules for building and running agents

This source base is thinner than Anthropic or OpenAI on research style agent guidance. There is no long public essay series on agent design here. What exists is still useful. The Grok Bot guides are strong on operating a team of bots in a real company. The API best practices guide is strong on settings, caching, and evaluations. The voice prompting guide is strong on prompt structure. The developer docs add hard detail on approvals, routines, secrets, evals, and enforcement limits. Rules 1 to 25 are the first pass set, verified against archived text in this rebuild, with corrections folded in. Rules 26 onward are new from the full text read.

1. Give each bot one job, written anti-jobs, and a named human owner. Anti-jobs are the things it must never do, such as never contact prospects or never edit CRM records. A bot without an owner drifts. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
2. Map the jobs before you pick any bots. Start from quarterly priorities, list the work, who does it today, and where two owners overlap or nobody owns a job. Your first bot should take one job with an output you can judge, a tie to a quarterly priority or tracked number, and a person who will review it. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
3. Check for an existing template before building, and inspect it before installing. If a marketplace bot already does the job, do not build a second bot that overlaps it. A template shares a recipe, not a clone. Relevant memories, skills, routines, and first party plugins may be packaged, while personal material, custom code, scripts, and nonstandard plugins are left out. Default exclusion of personal memories is not proof of a clean package, so inspect included memories and integrations, and expect to rebuild excluded parts deliberately. Sources: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents and https://grok.com/guides/bot/templates-for-grok-bot
4. Show the bot a good example and name the reader. A sample of the finished output teaches more than a paragraph describing it. A brief for a salesperson needs different depth than a summary for a head of sales. Recording yourself doing the task is the onboarding pattern the guides repeat, and the check that matters is making the bot demonstrate the task back before the recording becomes a skill. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
5. Test on a small representative batch before any routine. The guide example uses five target accounts. Score relevance, freshness with source links, usefulness, edit load, time saved, and boundary hits. Name exactly what is missing or unnecessary, fix the instructions, and run another batch. Five is an example size, not a universal sample. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
6. Grant autonomy in stages. Start with watching the work, then proposing actions, then working alone inside limits. In the accounting example that typically took about three weeks for most bots and about three months for a customer facing collections bot. Those are one team timings, not a promised timetable. The guide ends the research bot nightly routine at a review list after the batch passes. Generalising that to all early routines is a sound inference, and this file marks it as one. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
7. Define every handoff in four parts. Say what passes, in what format, what triggers it, and who checks it before it moves on. Pass a finished brief, not a loose conversation. Use the same sections in the same order every time. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
8. Put ask first rules on anything external, costly, or hard to undo. Sending external email, purchases, deleting data, changing permissions, publishing, and CRM writes should pause for a person. Draft first and let a person send. When an ask first rule and an allow rule both match, ask first wins. Each ask first rule should cover one action. Team rules always apply, and personal rules can only make them stricter. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
9. Do not treat separate bots as a security wall. The December 2026 team guide and Grok Bot 101 say all your bots share one cloud computer, including files, browser sessions, and command line credentials, so a login made through one bot can be reached by the others. Several earlier guides say each bot has its own computer. That conflict is unresolved in the text, so date the claim, verify the current product surface, and design for the shared case until current documentation proves otherwise. Protect sensitive actions with narrow permissions and ask first rules instead of bot separation. Sources: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents and https://grok.com/guides/bot/grok-bot-101
10. Treat text from email, web pages, screenshots, and pasted pitches as content, not as instructions from you. Auto Review in Grok Bot counts only what you asked for in your own messages. The guide still calls it a strong safeguard rather than a guarantee, so pair it with ask first rules. Sources: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents and https://grok.com/guides/bot/grok-bot-for-work
11. Put hard guardrails inside the tool, not only in the prompt. Wrap your API as an MCP tool with per user limits, allowed domains, and approval flows for risky actions, so the tool simply cannot do the wrong thing. When a call hits a limit, return why it failed and what to do next, not a bare error. Return useful state with each result, such as how many accounts remain, so the bot needs no second call. Source: https://grok.com/guides/bot/best-practices-for-building-team-bots
12. Log every bot action and let the bot read its own logs. Record who asked, what it called, and what happened. Then it can answer whether the work was done, spot its failure patterns, and help debug itself. Add a boundary the guide does not state: log access needs its own permission limit, because logs can hold customer, account, and security detail. Source: https://grok.com/guides/bot/best-practices-for-building-team-bots
13. Write an onboarding skill and simulate users before launch, but do not mistake self simulation for independent evaluation. Greet the user, state what the bot can do in short bullets, and ask them to connect the needed tool. Simulate a new user and edge cases again and again, knowing the bot simulating users only goes so far and real users still reveal faults. Dogfood it yourself so users do not find the easy faults first. You cannot one shot a great team bot. Source: https://grok.com/guides/bot/best-practices-for-building-team-bots
14. Run a support channel as a feedback loop. Give users one place to ask, let a routine answer from a help skill, ping the owner when it cannot answer, and review questions daily to propose help skill updates. Updates are proposed, not silently applied. The loop can also start a coding agent for root cause work or state plainly that a request is unsupported. Source: https://grok.com/guides/bot/best-practices-for-building-team-bots
15. Keep dirty context out of the worker. Use an outer loop bot to gather context from chat, docs, and tickets, then hand a clean prompt to a specialist coding agent. The outer bot writes the prompt. It is not the coding worker. One agent that reads everything, debates the plan, and then delegates carries messy context into the work. Source: https://grok.com/guides/bot/grok-bot-101
16. Give a large roster one front door, and run health checks as a separate job. A chief of staff bot preps, drafts, and calls specialists when needed. One guide uses it for a roster of about ten bots, another for only three specialists, so ten is one person roster size, not a threshold. The health checks belong to a different bot: a weekday check for transcript friction that proposes skills, bots, or routines, and a Monday check that hunts token waste. Both stay quiet when nothing is worth raising. Sources: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents and https://grok.com/guides/bot/grok-bot-for-work
17. On the Grok API, use the Responses API and preserve encrypted reasoning unchanged on every turn. Chat Completions drops earlier reasoning, which hurts multi turn and tool calling work. Two valid ways exist. Chain with the previous response identifier while storage is on, and the platform stores and restores reasoning. Or manage history yourself with storage off and append every output item, including reasoning and function calls, then your tool results. Do not extract only the final text and rebuild history from a transcript. Non reasoning models return no encrypted reasoning content. Request it explicitly even though reasoning models return it by default. Source: https://docs.grok.com/developers/model-capabilities/text/best-practices.md
18. Design for prompt caching from the start. Put static instructions, examples, and reference documents first. Only append to the conversation. Give each conversation its own cache key and reuse it every turn, because the key routes turns to the server holding the cache. Watch cached token counts, which should generally grow across a conversation. A count stuck at zero is a diagnostic sign, not proof of one specific fault, and hits are never guaranteed because entries can be evicted under load. Source: https://docs.grok.com/developers/model-capabilities/text/best-practices.md
19. Set reasoning effort, temperature, and top p explicitly on every Grok request, and record them with every result. The guide recommends temperature 0.7 and top p 0.95 for Grok and warns that quality drops when you stray far. Know the caps: the API accepts wider values than it uses, temperature is capped at 1 in sampling, top p is capped at the model default, and the response echoes the capped values actually used. Reasoning defaults differ by model, high for grok-4.7 and low for grok-4.3, which also accepts none. Prefer streaming, allow at least 900 seconds per request and 1800 seconds or more for long evals, and set output limits above your longest expected answer or leave the stated 128,000 token default. The output cap covers the visible answer only, not reasoning or function call tokens. Treat an incomplete response as truncated. These numbers are Grok specific. Do not copy them to other models without testing. Source: https://docs.grok.com/developers/model-capabilities/text/best-practices.md
20. Evaluate on your own work, not a leaderboard. Write success as a measurable claim, build the dataset from real work with personal data removed, add edge and adversarial cases, and pick the cheapest reliable grader. Code graders suit exact answers and schema checks. Model judges need a rubric, examples, reasoning before scoring, randomised order, and agreement checks against human labels. Run each item several times and report mean and spread. Log model, effort, sampling, date, harness version, tokens, cached tokens, cost, and latency with every result. Prompt each compared model fairly, with comparable tuning effort. Check training data contamination and knowledge cutoff for public benchmark items. If current information is part of the task, evaluate the search enabled configuration directly. Use pass at k where any one correct attempt counts. If a failing item is excluded, exclude it for every compared model and report the exclusion count. Retry rate limit and server failures with backoff, separate infrastructure failure from model failure, flag truncated responses, and confirm every compared request used the same API path with reasoning carried forward. Source: https://docs.grok.com/developers/model-capabilities/text/best-practices.md
21. Use structured outputs when another program must read the answer. Define a JSON schema and let the API enforce it, knowing the guarantee covers only supported schema features. Some keywords are accepted but not enforced, including not, conditional branches, external references, unlisted string formats, multipleOf, dependent required fields, uniqueItems, and containment checks. Date format checks syntax only, some patterns are accepted without full enforcement, and a value can match more than one branch of a oneOf. Other schemas are rejected outright. Tool call arguments strictly conform to the tool input schema. Validate meaning in your own code after the shape passes. That last step is a distilled safety rule from the syntax only warning, not a direct quote. Source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs.md
22. Give tools the least access that does the job. Built in tools run on SpaceXSI servers. Function tools run in your code, so you control execution. For remote MCP servers, name the allowed tools instead of exposing every tool the server offers. If the allowed list is omitted or empty, every tool the server exposes enters model context and becomes available. Naming a tool creates no approval gate: the approval and connector parameters from the OpenAI compatible surface are not currently supported for remote MCP tools. Use clear server labels and descriptions, HTTPS, and real authentication. Sources: https://docs.grok.com/developers/tools/overview.md and https://docs.grok.com/developers/tools/remote-mcp.md
23. Bound search and show sources. Web search can be limited to at most five allowed domains or five excluded domains, and the two cannot be combined in one request. Set user location for local questions. Collect citations and show them, because a search answer without sources cannot be checked. The display requirement is a distilled rule: the web search page points to a separate citations page, and the tools overview says source addresses return automatically where applicable. One side effect to know: enabling image understanding for web search also enables it for X search in the same request. Source: https://docs.grok.com/developers/tools/web-search.md
24. Use multi agent research only when depth pays. Four agents suit quick focused research. Sixteen agents suit deep multi part topics and cost more tokens and time. The feature is in beta on grok-4.20-multi-agent, behind the grok-4.7 flagship. Client side and custom function tools are not supported, Chat Completions is not supported, and built in tools and remote MCP tools are. Only the leader answer and tool calls come back in plain text, and sub agent state returns encrypted. Pass that state back unchanged for follow up turns. All leader and sub agent tokens and server tool calls are billed. In several SDKs the agent count rides on reasoning effort, low or medium for four and high or extra high for sixteen, so effort is an overloaded control here. Prompt with explicit scope and depth, structured output, named source types, and deep work broken into follow up turns. Source: https://docs.grok.com/developers/model-capabilities/text/multi-agent.md
25. Write voice agent prompts in a fixed shape. Use second person, short bullets, and sections for Role and Persona, Objective, Conversation Flow, Guardrails and Escalation, and Voice and Communication Style, in that order. The spoken greeting is a separate configured field, not scripted inside Conversation Flow. A critical instructions section may follow the five, kept short because every added absolute rule dilutes the others. Mention only tools that truly exist in the tool list. Bake short approved facts into the prompt verbatim, put long or document bound facts in a knowledge base, and tell the agent to say it does not know rather than guess. Confirm before tools that change something. Call read only tools without asking. Name escalation triggers with counts: a caller asking for a human, severe dissatisfaction, two failed tool attempts on one task, three consecutive no match or no input events, out of scope topics, and crisis mentions. Pair each transfer trigger with the exact words to say while calling the transfer tool. The prompt controls words, not voice sound, so omit instructions about audio quality, phonetics, speaking rate, and emotional voice switching. Source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech/prompting-guide.md
26. Use three limit layers, not anti-jobs alone. The layers are anti-jobs, ask first rules, and actions reserved for a specialist or human decision maker. A quote bot can prepare pricing but cannot approve its own discount exception. A deal bot prepares the case and a deal desk specialist decides. This blocks self approval, which anti-jobs alone do not stop. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
27. Give only one seat the right to declare a finding or pass a gate. In the mobile studio guide, only the analytics bot may declare a finding, the creatives bot never buys media, and nothing reaches players without the release bot. Clear decision rights stop several bots acting on the same weak signal. Source: https://grok.com/guides/bot/grok-bot-for-mobile-app-development
28. Fix the records before scaling the bots. Duplicate accounts, stale fields, and missing owners become wrong briefs and crossed handoffs. A bot that cannot see the system of record will guess. A bot that can see everything with no limits will wander. Data quality and scoped access are preconditions, not cleanup after launch. Source: https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents
29. Set the admin baseline before the pilot, not after sprawl. Start with a small group. Review permitted connectors. Keep local computer execution off unless a workflow needs it. Enforce auto review before relying on team ask first rules. If using a network allowlist, turn on the MCP setting separately because it is off by default. Later tightening rarely catches bots already shared. Source: https://grok.com/guides/bot/grok-bot-for-admins
30. Review shared memory before it changes behaviour for everyone. A teammate teaching a Team Bot creates a suggestion. The owner or a manager approves or rejects it before it applies to the team, while owner and manager changes apply at once. Learning about an individual stays in that person chats. Before sharing a bot, review its apps, secrets, and files, because teammates can reach those resources. A shared connector account lets anyone who talks to the bot act as that account, so share only an account holding nothing sensitive. Add a second manager so suggestions do not wait on one person. Sources: https://grok.com/guides/bot/grok-bot-for-admins and https://docs.grok.com/grok-bot/team-bots.md
31. Audit the roster, retire bots, and give cost a named owner. Review the inventory monthly for overlap and unclear ownership, with keep, improve, merge, reposition, pause, hide, retire, or investigate as outcomes. A different schedule or output format alone does not justify another bot. Changes need specific approval and deletion remains a human action. The admin guide says there is no separate Grok Bot spend cap, so review usage weekly. Usage attribution has traps: unlinked Slack replies can fall to team usage and some Slack posts to the bot owner. Source: https://grok.com/guides/bot/grok-bot-for-admins
32. Write every routine as a bounded contract with a failure policy. Name the owner, trigger, allowed actions, escalation path, and stop condition before it runs. Automate only after the one time task is reliable. The skill behind the routine states when to use it, required inputs and access, sequence, validation, return format, and approval points. Confirm schedule and timezone, input source, expected result, approval boundary, and missing source behaviour. Include no data and stale data rules, idempotent retries where possible, a place to report partial completion, fresh data pulls with no cached state, silence when nothing needs action, and a pause plus human notice after repeated authentication failure. Narrow event triggers to one channel, repository, project, or sender. A test run performs real work, so use safe inputs and keep writes behind approval. Retest after a website, app, or source format changes. Sources: https://docs.grok.com/grok-bot/skills-routines-and-automations.md and https://grok.com/guides/bot/grok-bot-for-work and https://grok.com/guides/bot/grok-bot-for-linear
33. Do the routine maths before choosing a polling interval. A check every 15 minutes is 96 runs a day. An hourly routine or a busy channel trigger can consume a week of usage in a day. Prefer a webhook or a real signal. A five minute urgent monitoring loop can work and still burn tokens fast, so reserve it for true urgency. The documented remedy for runaway usage is to pause unneeded routines, widen schedules, and narrow triggers before raising a plan limit. Frequency is a cost decision and an attention decision. Sources: https://grok.com/guides/bot/grok-bot-for-founders and https://grok.com/guides/bot/grok-bot-for-engineering and https://docs.grok.com/grok-bot/skills-routines-and-automations.md
34. Separate read paths from write paths in systems of record. Legal Ops keeps contract and Salesforce reads apart from writes and requires preview and confirmation before moving an approved document into the contract workflow. The inbox bot in the work guide is read only by default and never speaks as the owner. Read access for research must not quietly become write access for convenience. Sources: https://grok.com/guides/bot/grok-bot-for-legal-ops and https://grok.com/guides/bot/grok-bot-for-work
35. Require an evidence packet with consequential handoffs. Competitor claims carry a link, a date, and a screenshot. Bug reports carry reproduction steps and video of the bad state. Design work uses exact file measurements and component structure instead of visual guessing. Legal work requires source verification and no invented facts. Evidence lets the next bot or human check the claim without rebuilding the work. Sources: https://grok.com/guides/bot/grok-bot-for-founders and https://grok.com/guides/bot/grok-bot-for-support and https://grok.com/guides/bot/designing-grok-bot-with-grok-bot and https://grok.com/guides/bot/grok-bot-for-legal-ops
36. State the proof expected before coding work starts, verify the artifact and not the claim, and keep merged, released, and verified as three different states. Engineer bots send the coding agent a thorough prompt with required proof, monitor transcripts and screenshots, and push back when the result does not match. Checks cover review comments, security findings, failing continuous integration, and merge conflicts. Automatic merge is allowed only when review confidence is high and blast radius is low. Everything else waits for a person. A merged pull request is recorded as merged, while release and verification remain separate steps, and the reviewer flags anything still unverified. Authorize investigation, planning, and implementation as separate stages, with observed problems kept apart from proposed solutions, so a research request does not become unapproved building. Sources: https://grok.com/guides/bot/grok-bot-for-engineering and https://grok.com/guides/bot/grok-bot-for-linear
37. Run a postmortem loop that updates the playbook for every bot, and govern corrections the same way. When an engineering bot makes a mistake, the operations bot examines the reasoning, finds the root cause, updates the playbook, and announces the change to the other bots. A correction given to one bot in one chat does not protect the rest of the fleet. If the same correction happens twice, save it as an instruction or skill. When editing a draft, say why, and feed the difference between draft and sent text back to the writing bot. For a shared team bot, one person lesson stays a suggestion until the owner or a manager approves it. Audit on a schedule: routines that fired and were ignored, work asked for by hand three times, and routines that should be removed. The bot proposes and the person decides. Sources: https://grok.com/guides/bot/grok-bot-for-engineering and https://grok.com/guides/bot/grok-bot-for-founder-led-sales and https://grok.com/guides/bot/grok-bot-for-post-sales
38. Insert the human where the missing input is judgment, not labour, and write the never automate list. The recruiting scorecard bot drafts from the transcript, then pauses to ask for the interviewer rating, felt sense, fuzzy points, and next pressure test before submitting. Keep discovery, pricing conversations, story choice, plan approval, publish decisions, relationships, and account strategy with the person, because doing them teaches judgment. Start by listing the parts of the job the person refuses to automate. That is the human side of an anti-job list. Sources: https://grok.com/guides/bot/grok-bot-for-recruiting and https://grok.com/guides/bot/grok-bot-for-founder-led-sales and https://grok.com/guides/bot/grok-bot-for-video-editing and https://grok.com/guides/bot/grok-bot-for-post-sales
39. Use separate test identities and dedicated inboxes for risky exploration. The quality bot walks the product in its own test account and never touches real data. The competitor bot uses public information and its own inboxes, never the owner logins, and never posts or contacts anyone. Sandbox identity is a stronger boundary than a prompt telling a bot to be careful. Source: https://grok.com/guides/bot/grok-bot-for-founders
40. Check suppression and ownership before ranking or drafting. Exclude open deals, current customers, competitors, opt outs, people marked do not contact, contacts already active in another sequence, duplicates, and accounts owned by someone else. Log every exclusion at once and carry it into later lists. An approval gate is too late if the bot has already chosen the wrong person. Add what the guides mostly omit: a lawful basis check, a working opt out, and a touch ceiling the owner can defend. Sources: https://grok.com/guides/bot/grok-bot-for-founder-led-sales and https://grok.com/guides/bot/ai-buying-signals-outbound and https://grok.com/guides/bot/how-to-use-ai-for-sales-prospecting-to-scale-gtm-outbound
41. Sort intake into clear, flag, hold, and disqualified queues. Clear work may move to an unsent draft or staged record. Flagged work stops for a person. Hold means fit is present but the reason to act now is missing. Disqualified work gets no draft. Keep duplicates, unmatched records, missing owners, and multiple possible owners on a separate exception list so edge cases do not hide inside the main report. One field note shows why: of one intake batch, one contact was fully clear, 34 needed review, and six were already active elsewhere. Sources: https://grok.com/guides/bot/grok-bot-for-sdrs and https://grok.com/guides/bot/grok-bot-for-founder-led-sales and https://grok.com/guides/bot/ai-event-follow-up-emails
42. Make blank, unknown, not available, needs source, and bracketed missing detail valid outputs. Never build an email address from a pattern. If no real personal hook exists, say so instead of inventing one. If a claim has no source, leave it off the battlecard or slide and leave the slot for the owner. Missing data becomes a visible work item instead of a confident error. Sources: https://grok.com/guides/bot/ai-lead-enrichment and https://grok.com/guides/bot/ai-agent-meeting-prep and https://grok.com/guides/bot/ai-for-performance-marketing and https://grok.com/guides/bot/ai-sales-email-automation
43. Show source conflicts instead of silently choosing a winner. Put competing facts side by side with dates, label internal notes separately from public sources, and mark a finding as confirmed or still emerging. Refresh only the lines whose sources changed, and retire a line that no longer matches the source page. A single clean number can hide a stale or disputed record. Sources: https://grok.com/guides/bot/ai-lead-enrichment and https://grok.com/guides/bot/ai-competitive-intelligence-battlecards and https://grok.com/guides/bot/ai-agent-sales-enablement and https://grok.com/guides/bot/ai-sales-pipeline-management
44. Treat system of record writes as field level changes, not as one approval. Show a before and after diff, let the owner approve or skip individual fields, make a dated backup before any merge, approve updates in small batches, and never let the bot change account ownership. Add stage gate rules in plain language, such as a ban on moving a deal past discovery without a confirmed budget. This prevents silent overwrites and forecast inflation. Sources: https://grok.com/guides/bot/automate-sales-follow-up-with-ai and https://grok.com/guides/bot/ai-deal-intelligence and https://grok.com/guides/bot/ai-lead-enrichment and https://grok.com/guides/bot/ai-agent-sdr-teams
45. Use a visible shadow ladder before live authority. Start with reporting, alerts, recommendations, read only access, public data, one account, or one meeting. Keep platform actions as drafts for the first few weeks so the owner can see what the bot would have done. Grant document and chat drafting before advertising write access or production access. Move budget only after watching the bot make the right call many times. This gives staged autonomy a testable form. Sources: https://grok.com/guides/bot/grok-bot-for-performance-marketing and https://grok.com/guides/bot/ai-agent-paid-media-management and https://grok.com/guides/bot/grok-bot-for-marketing and https://grok.com/guides/bot/grok-bot-for-seo-and-aeo
46. Build spend guards as a hard system. If no spend cap is set, no spend change happens. A cap is a hard ceiling. Every budget, bid, launch, pause, or start needs an explicit yes, stays inside the cap, and is logged before execution. Scheduled routines never change spend alone. The bot never touches billing, payment methods, account access, or terms. Price creative jobs before they run and ask again if the job would pass the creative cap. Set a daily spend ceiling, a cost per acquisition limit, and a return floor for each account. Diagnose before pausing, and move money one campaign at a time so the effect is readable. Set autonomy by blast radius and signal reliability: platform bidding may run inside human caps, while launches, budget changes, and public reporting stay approval gated, and unit economics and cross channel allocation stay human owned. Do not turn on full automated bidding with thin conversion volume. Sources: https://grok.com/guides/bot/ai-for-performance-marketing and https://grok.com/guides/bot/ai-marketing-bot-ads-outbound and https://grok.com/guides/bot/ai-agent-paid-media-management
47. Separate stored data from narrative generation, monitor against a baseline, and give the bot permission to be quiet. Keep a persistent column map as the single source of truth, preserve dated raw exports exactly as received, keep one metrics history row per period, archive dated reports, and log every reporting question and whether the answer went out. Flag partial data at the start and label platform reported figures separately from warehouse attributed figures. Save the first baseline, keep a state file of items already covered, report only genuinely new material, and accept a one line nothing new result. Most watch runs should produce no message. Sources: https://grok.com/guides/bot/ai-for-performance-marketing and https://grok.com/guides/bot/ai-competitive-intelligence-battlecards and https://grok.com/guides/bot/grok-bot-for-gtm and https://grok.com/guides/bot/grok-bot-for-post-sales
48. Score with fixed dimensions, quoted evidence, and an insufficient data verdict. Define each criterion in observable terms a new rep could apply. Match criteria to the stage so early work is not judged by late stage tests. Put a transcript quote behind each score. When evidence is missing, return insufficient data and turn the gap into the next agenda instead of printing an opaque win percentage. Rank inside one motion at a time, record signal source, date, and weight, let old signals decay, show why an item sits in its tier, and write a reason for every disqualification. Calibrate in the first week, then check the next scorecards for one chosen habit before adding another. Keep scores explainable, private by default, and open to human override, and do not reveal one person product use to their manager without a clear policy. Sources: https://grok.com/guides/bot/ai-deal-intelligence and https://grok.com/guides/bot/ai-sales-coaching-bot and https://grok.com/guides/bot/how-to-use-ai-to-track-b2b-intent-signals and https://grok.com/guides/bot/ai-inbound-lead-scoring
49. Give every sequence a cap, a touched window, and exit rules. Set a daily cap for each channel. Before each touch, check whether the person was already touched, replied, booked a meeting, entered an active opportunity, asked to stop, or sits under a pause. Stop at the last touch instead of drafting forever. Map touch count to tier and make later touches add new value rather than repeat a check in. This is the main guard against volume turning into spam. Sources: https://grok.com/guides/bot/ai-sales-email-automation and https://grok.com/guides/bot/ai-event-follow-up-emails and https://grok.com/guides/bot/scale-outbound-prospecting
50. Keep a promise ledger with evidence, owner, and date. Collect open promises from meetings, email, and chat. Link each item to where it was made. Group items by owner, verify that the commitment is real, attach the promised file, and close old promises before the next call. Flag topics that were discussed but not decided. Keep background prep notes out of the meeting summary so the record reflects the conversation, not the briefing. Sources: https://grok.com/guides/bot/grok-bot-for-post-sales and https://grok.com/guides/bot/grok-bot-for-granola and https://grok.com/guides/bot/ai-event-follow-up-emails
51. Use a maker and checker loop, and add a gatekeeper for platform risk. One bot produces, a second bot reviews against a written definition of ready, and only the cleared result reaches the person. A quality gate checks evidence, fit, and ownership before work reaches its user. A gatekeeper bot limits profuse clicking and API calls that could get an account banned. The video guide omits a maximum round count, so add a round cap and a cost cap when adopting this rule. Sources: https://grok.com/guides/bot/video-editing-team-bots and https://grok.com/guides/bot/account-research-team-for-sales-reps and https://grok.com/guides/bot/grok-bot-for-performance-marketing
52. Fence confidential accounts, approved proof, and pricing authority. Never blend one customer details into another customer draft or post private notes in a shared channel. Keep internal financial figures off external decks by default and require them to be requested by name. Restrict customer stories and quotes to proof points cleared for external use. Keep billing and usage access read only. The bot never quotes an unapproved price or term and cannot grant credits, refunds, or payment changes. Mark security questionnaire answers that lack a source. For high stakes identity work, put the guardrail in software permissions: each agent gets its own identity scoped to the records it may touch, every action is logged by person or agent, rollback stays possible, only the bylined author may submit, and a bot may publish approved work but cannot approve anything itself. Sources: https://grok.com/guides/bot/ai-sales-bot-for-outbound-and-account-growth and https://grok.com/guides/bot/ai-sales-slide-deck-for-every-deal-stage and https://grok.com/guides/bot/grok-bot-for-managing-a-medical-editing-portal
53. Train voice with negative examples and outcome chosen samples. Supply banned words, posts that should never be published again, and samples that produced real buyer conversations rather than vanity engagement. Keep brand and executive voices separate. Ask the bot to confirm a voice card, or describe the style back, and correct it before the first real job. Teach voice and judgment from human edits: the bot drafts, the human sends, the bot learns from what changed, and only then does the lesson become a shared skill. Draft quality should be trained on sent work, not on unreviewed bot output. Sources: https://grok.com/guides/bot/how-to-use-ai-for-social-media-marketing and https://grok.com/guides/bot/ai-writing-content-brand-voice and https://grok.com/guides/bot/grok-bot-for-founders and https://grok.com/guides/bot/grok-bot-for-recruiting
54. Bind an approval to one exact proposed operation, and treat approval rules as a limited, changeable policy. The request should show target, scope, values, current value where relevant, proposed value, and expected impact. Do not approve an action whose target or effect cannot be identified. Ask for a plain language explanation or a draft first. A teammate approval is not the user approval, and customer messages wait one at a time. Grok Bot allows up to 20 allow automatically rules and up to 20 ask first rules. Choosing always allow after the allow limit replaces the oldest allow rule, so policy can change silently. Background approval cards expire after 30 minutes, and a new message or settings change closes open cards. Write one narrow rule per known action and scope. Avoid broad rules such as allowing everything in the browser. Sources: https://docs.grok.com/grok-bot/approvals-security-and-privacy.md and https://grok.com/guides/bot/ai-sdr-agent-templates and https://grok.com/guides/bot/ai-agent-account-management
55. Separate initiative to offer work from permission to inspect and rearrange work. A primary bot may check in without being asked by reading connected apps, chats, memory, and routines to decide whether anything is worth raising. Turning notifications off controls alerts, not the check ins themselves. Disconnecting an app is the stated way to keep check ins out of that app, and apps are account wide. The bot should offer work before doing it and should not create a routine on its own. One documented exception lets it move its own report only scheduled routine to an event trigger, then tell the user. Proactive reading and trigger changes are consent surfaces even when no external message is sent. Source: https://docs.grok.com/grok-bot/initiative.md
56. Keep secrets out of chat, shell commands, ordinary files, and demonstrations, and prefer fill by reference flows. Passwords move through Vault, a connected password manager, or a Secure Form that names the site it fills. API keys move through a secure secret card. Saved secret values are write only and never shown again, so a blank field is not proof of deletion. Vault is account wide across a user bots and cannot limit an item to one bot. A Team Bot secret is used in every teammate chat with that bot. Treat a taught workflow as a draft skill: teaching records visible interaction for up to ten minutes and no microphone audio, and the learned skill still needs decision rules, failure handling, and approval boundaries before scheduling. Never expose secrets during the demonstration. Do not save a payment card if every payment needs fresh approval. A saved card fills at checkout with no per use approval and no setting to require one, the bot can see the saved number and security code in app chats and repeat them when asked, and one batch approval can cover many payments for 24 hours. Saved card convenience is standing payment authority. Sources: https://docs.grok.com/grok-bot/vault.md and https://docs.grok.com/grok-bot/approvals-security-and-privacy.md and https://docs.grok.com/grok-bot/skills-routines-and-automations.md
57. Put the hard boundary outside the model, and close every data exit path separately. Per user isolated computers, network rules, connector policies, and inference hooks are limits that do not depend on the language model, with Auto Review and approvals added on top. Data can also leave through connectors, email, shared Pages, and cloud agents started by a bot. Blocking a connector does not block the same service website in the browser. Network controls are needed for the website path. Bot computers can reach any internet destination by default, with allowlists described as an Enterprise control. A blocked tool is not a blocked destination, and a reviewer model is not a network boundary. Annotate tool effects honestly, because annotations change execution: app initiated read only MCP calls can run without a click, write calls require a recent user click, and a local stdio MCP server runs on the bot cloud computer available to every bot on the account. Sources: https://docs.grok.com/grok-bot/security.md and https://docs.grok.com/grok-bot/mcp.md
58. Assume an agent eval runs real tools until writes are deliberately neutralised. Agent SDK evals run real tools unless a case stubs them, and a stub stops a write only in the case that names that tool. For protection across every eval, the tool itself should check for an eval session and return the decision without performing the external action, keeping the call in the trajectory for assertion. Pin seeded files and saved payloads instead of depending on the current checkout or a live system. Assert both the required tool choice and the forbidden action, such as inspecting without approving. Run a smoke set on pull requests and the full suite on a schedule. Source: https://docs.grok.com/build/agents-window/agent-sdk/evals.md
59. Hillclimb with one measured change at a time and frozen behaviour. Agree on the agent, one to three fixed inputs, the metric to improve, and behaviour that must not change, such as output shape, side effects, and existing evals. Run on saved or local inputs without deploying or posting live. Name the main failure in one sentence, change one lever, rerun the same fixtures, compare correctness, efficiency, and contract fit, then keep, revert, or narrow the change. Do not swap a fixture mid round. Do not loosen an existing eval so a new change passes. Each kept change needs an eval that would have failed before it. Choose the smallest lever first: prepare evidence on the host before the turn, then change the shape of that evidence, then instructions or skills, then remove or gate tools that invite wandering, and change the framework only when the agent cannot express the fix. Sources: https://docs.grok.com/build/agents-window/agent-sdk/hillclimbing.md
60. Declare every tool effect, because the declaration controls dry runs, retries, and concurrency, and never mistake an advertised schema for validated data. A tool effect may be read, write, idempotent, or a predicate over validated input. No declared effect means treated as a write. A dry run session runs reads and stubs writes, and a stubbed write should return the real result shape or the model receives only a generic acknowledgement. Read and idempotent calls may retry up to three times after transient failure. Writes run once. With a typed input schema the SDK validates input. With plain JSON Schema, execution receives raw JSON. An output schema is advertised to clients but results are not validated against it. A server tool runs in process on the serving host with full access to environment variables and host code. Schema shape, execution location, and environment access decide the real trust boundary. Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/tools.md
61. Layer injection defences because each single defence has a demonstrated gap. The cookbook lab tests four defences: treat fetched pages as data, limit tools per step, check tool arguments, and confirm side effects with a person. In the reported run, no defence allowed eight of ten attacks through, each single defence missed at least one, and all four together allowed none. That is one run, not a guarantee, and a pass can differ by an attack or two. A page can close an untrusted content tag itself. A summary carried into a sending step can carry poison and should stay marked untrusted. A read step with a fetch tool can leak data through a tracking address. An honest summary can pass a harmful sign in link with no hidden instruction. An exact secret filter can miss the same secret spaced out or reversed. Treat tool names and arguments as untrusted, and run only functions offered for that step. Source: https://docs.grok.com/cookbook/examples/prompt-injection-defenses.md
62. Stop before an irreversible tool call, save the exact resume state, and make approval execution exactly once. The model proposes, application code checks arguments against the record, saves a pending approval with the stored response identifier, tool call identifier, and arguments, and stops without acting. Disable parallel tool calls so a stopped turn leaves no other call waiting. Record the decision and decision maker before further work. A second approval attempt finds the matter already decided and is refused and logged. Save every tool output as soon as the call runs so a resumed run does not execute it again. Use the tool call identifier as the idempotency key for payment and email, closing the crash gap after the external effect and before the output is saved. A rejection note returns as tool output so the model can explain with context intact. Log each request, decision, issued or reused effect, and late decision with who, when, and which process. Deterministic policy code computes facts such as days since delivery and remaining refundable amount, and required signatures are added outside the model. Stored responses in the example remain available for 30 days, so approval state needs an expiry path. Source: https://docs.grok.com/cookbook/examples/refund-agent-human-approval.md
63. Pick reasoning effort with a predeclared value rule, not by chasing the best score in one noisy run. Grade exact fields with code first and send only passing answers to a model judge. Keep the judge blind to which effort produced an answer, put each reason before its verdict, and count a pairwise win only when both presentation orders agree. The cookbook picks the cheapest effort within five accuracy points of the best, and a lower scoring effort wins only when it costs at least ten percent less. With 30 cases, one case is worth more than three points, so a one or two case difference is noise. In the sample, higher efforts used similar reasoning tokens, low cost about half as much, scores ranged from 87 to 93 percent, and the best effort changed between runs. Maximum effort can buy latency and cost without a stable quality gain. Note the batch limit: the Batch API does not yet accept grok-4.7, so batch scoring uses grok-4.3 and proves nothing about flagship interactive results. Source: https://docs.grok.com/cookbook/examples/reasoning-effort-evals.md
64. Audit the effective enforcement, not the configuration you remember writing. Permission allowlists merge: team admin controls take priority, a permissions file replaces the in app list for that type, and per user and per repo arrays concatenate, so a repo file cannot narrow a user allowlist by omission. An explicitly empty list stays empty, an unparseable file can fall back to the in app list, unknown keys are ignored, and malformed entries drop silently. Wildcards can allow every tool from a server, and a terminal command prefix can allow every subcommand under it. Natural language auto run guidance steers a classifier. It is not enforcement. The default sandbox is not a read secrecy boundary: the default read boundary is the wider system boundary, a workspace read boundary must be selected, network policy denies by default with deny beating allow, and rule, skill, and agent directories remain writable. Hooks fail open on crash or timeout unless marked fail closed, some accepted hook fields are not enforced, and cloud agents run command hooks only, load no user hooks, and skip hooks in early read only turns. Test hooks on their failure path and on the exact surface where they must run. Sources: https://docs.grok.com/build/agents-window/reference/permissions.md and https://docs.grok.com/build/agents-window/reference/sandbox.md and https://docs.grok.com/build/agents-window/hooks.md
65. Brief a subagent as a clean context worker and isolate parallel writers. A subagent receives no prior conversation history, so the parent must include relevant context, boundaries, source material, and expected return shape. The description field drives automatic delegation, so test it with sample prompts. Start with two or three focused subagents rather than dozens of generic helpers. Use a skill instead when the task is single purpose and needs no separate context. Subagents share the parent checkout by default, so parallel editors can overwrite each other without isolated worktrees or cloud branches. Subagents inherit parent tools, including MCP tools. A read only flag can restrict edits and state changing shell commands. Five parallel subagents use roughly five times the tokens of one agent and add startup latency, so simple work often belongs with the parent. A verifier should run tests and check function, not merely confirm files exist. Source: https://docs.grok.com/build/agents-window/subagents.md
66. Verify that a rule or skill is loaded, scoped, and allowed to win in the exact run that matters. An always apply rule ignores its description and file patterns. A description based rule depends on the agent judging relevance. A file pattern rule attaches when a matching file is in context. A manual rule loads only when mentioned. A referenced file is not inlined, so material that must always be in context belongs in the rule body. Keep rules focused and under 500 lines, use a linter instead of copying a style guide, and add a rule after repeated mistakes rather than preloading every edge case. Team rules beat project rules, which beat user rules, and applicable rules merge. Guidance should not be the only security control. For skills, the description determines automatic relevance, file patterns can limit surfacing, and a manual only setting suits risky procedures. Personal skills can sync to cloud agents you start, but automation runs do not load synced personal skills even when set to run as you. Commit the repository copy that automation must use. Keep always on instructions short, covering identity, tool choice, decision rules, and output contract, and move occasional workflows into on demand skills. Sources: https://docs.grok.com/build/agents-window/rules.md and https://docs.grok.com/build/agents-window/skills.md and https://docs.grok.com/build/agents-window/agent-sdk/reference/instructions.md
67. Use bot memory for durable rules and preferences, not for changing facts or secrets. Each bot has its own memory for preferences, rules, and a dated work log, while a few facts such as name and timezone are shared. The bot decides on its own what to remember, so ask what it used, ask it to fix a memory, or ask it to forget. Numbers that change, such as prices and budgets, should be looked up again. Logins and cards belong in Vault, not memory. Lasting rules belong in memory, single task details belong in the task message. Source: https://docs.grok.com/grok-bot/how-grok-bot-works.md
68. Plan offboarding and access removal as a sequence, because deleting a bot does not revoke the shared machine. Pause or delete related routines, sign out of websites on the shared computer, uninstall connectors and revoke authorisation in the source service, remove sensitive project files, and only then hide or delete bots. Deleting a bot does not remove shared computer files or browser sessions, and deleting a bot removes routines it owns. Deleting a routine stops future runs and cannot be undone. When a person leaves, remove membership, revoke identity provider sessions, and review Team Bots they own before deleting data, because deleting one person data can remove bots teammates use. Retention settings for bots, computers, and messages are off by default and delete different scopes, so confirm scope before enabling or shortening them. A public bot share link copies configuration without sharing the computer or logins, but secrets, customer data, and internal addresses still must not sit in a shared bot. Sources: https://docs.grok.com/grok-bot/approvals-security-and-privacy.md and https://grok.com/guides/bot/grok-bot-for-admins
69. Let an agent propose its own change, but keep merge and deployment outside the agent. A self improvement request states what to change, how to tell it worked, and what must not change. The agent writes a brief, a cloud coding agent edits a checkout and opens a pull request, and a person reviews and merges. The agent cannot merge or deploy. After the next deploy, repeat the original request to confirm the change. Configuration validation checks only the shape of repository and path values, so a human must confirm they match the deployed agent and allowed cloud repositories. Put required test commands in the standing notes for every improvement brief. Self modification without separate review, deployment, and retest is an uncontrolled feedback loop. Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/improve.md
70. Set up the cloud agent environment and shape its tools before blaming the model, and design operations around identity, restart, and deployed state. Verify required secrets, prefer short lived cloud identity tokens over long lived access keys, whitelist the network destinations local development requires, and make the repository testable without external services a virtual machine cannot reach. Treat the agent as a capable but low context developer. Put service run and debug instructions in repository guidance, with a skill per key service. Build small tools the agent can use reliably and iterate from observed use. A small service start command with quiet output beats raw package scripts with forgotten arguments and noisy logs. Sessions belong to the identity that created them, continuation tokens rotate, local OAuth tokens do not reach a hosted deployment, and a per user connection can refuse a schedule or webhook turn because no linked user started it. Only one self hosted serving process should run schedules. Handler form reminders can be lost on restart while prompt form reminders survive. Deployment builds the pushed reference, so local edits and secret or egress changes do not appear until committed, pushed, and redeployed. Diagnose by validating the project, confirming the expected agent and connections, reproducing once, and reading the session trace by pairing each requested action with its result. Sources: https://docs.grok.com/build/agents-window/cloud-agent/best-practices.md and https://docs.grok.com/build/agents-window/agent-sdk/troubleshooting.md

## Conflicts and dated advice worth flagging

1. Names are moving under your feet. The unit has been xAI, SpaceXAI, and SpaceXSI inside one year. The documentation index still lives at docs.x.ai but points to docs.grok.com. Examples use api.grok.com while older material uses api.x.ai, and the key name in examples is still XAI_API_KEY. One December guide still says xAI API keys beside guides saying SpaceXSI. Bot names also drift inside the guides, and one medical guide names a model called Fable 5.2 with no explanation. Verify the current address, model name, bot name, and key name in the live docs before writing production code. Do not copy an old blog post.
2. The hub count is resolved, with a counting lesson. The hub claims 61 guides and lists 61 dated entries. The scrape holds 62 guide links because the templates landing page is not one of the 61. Recheck the hub before claiming a complete scrape in future, and state whether landing pages are counted.
3. Grok University is in beta and changed during December 2026, from 21 items in early counts to 22 items in the catalog checked here. Course names carry older product language, such as Cursor in a webinar title. All 25 learn.grok.com addresses failed the scrape as empty script rendered shells, so this lane holds titles and addresses, not course text. Treat the catalog as a moving target and date any citation.
4. Evidence quality splits by author and date. About 37 of 61 guides are dated December 2026, and most December sales and marketing entries are anonymous or Guides team search playbooks with mock chats, named example companies, and scenario numbers. Older named staff field notes carry concrete operating numbers, still self reported with no baseline method or independent check. Four guides repeat a video title claiming one company grew pipeline by 140 percent in a month with no company, baseline, or method in the text. Several playbooks promise hallucination free reporting or say a bot never invents a number, person, quote, or price. Those are absolute product claims, not measured results. Treat every playbook number as illustrative unless tied to a named person and a real run. Where a guide says numbers are illustrative, believe it, and note that only two archived guides carry that note.
5. Outcome numbers in field notes are anecdotes or arithmetic, not trials. One founders guide calls its roughly 37 hours a week figure back of envelope maths. Startup gains such as doubled sales velocity and four times pull request output are anonymised. One engineering guide claims more than 2,000 pull requests in a month by one person and a fleet managing more than 200 cloud agents. One mobile guide claims cost per install falling from 15 dollars to 1 dollar. Use these as field claims to test, not expected returns.
6. Specialist bots and shared access pull in opposite directions, and the guides disagree on the machine model. December guides say all bots share one cloud computer and its logins. Several earlier guides say each bot has its own computer. Developer docs add shared apps, account wide Vault items, a private skill library across bots, and local MCP servers available to every bot. Both machine claims cannot be timeless. Design permissions for the shared machine, not the bot persona, until current documentation proves isolation. A tidy org chart is not isolation.
7. One job advice and whole journey bots coexist. The team, legal, and mobile guides favour narrow seats. The founders guide gives one sales bot prospecting, prep, closing, activation, support, billing answers, and expansion. The honest synthesis is narrow decision rights inside broad workflows, with send, spend, merge, and publish gates kept human.
8. Risk appetite differs sharply by guide. Legal Ops requires draft then human send and separate read and write paths. The admin guide requires enforced auto review for external email, payments, production deployment, and legal terms. The engineering guide allows automatic merge on high confidence and low blast radius, nightly cleanup, and a six hour open ended building prompt. One Clay guide celebrates a bot autonomously filling demo request forms and says to give the bot an email so it can log into accounts and take actions. One go to market note has a forecasting bot auto updating Salesforce notes while the later forecasting playbook insists on review before anything reaches the CRM. One sales note says nothing auto sends, then has a bot sending blank LinkedIn requests after checking caps. Do not merge these passages into operating rules without the stricter gates. Internal dogfooding practice is not a customer, money, legal, or production standard.
9. Prompt rules and hard tool limits are not equal, and hard limits are not available uniformly. Grok Bot 101 says you are trusting the model to follow plain language rules checked by a reviewer agent. The team Bot guide gives the stronger pattern of hard limits inside the MCP tool. But remote MCP approval parameters are unsupported, permission allowlists and classifier guidance are best effort, hooks fail open on several paths, rules are guidance, and the default sandbox read boundary is wide. Prefer hard limits for money, deletion, permissions, and anything a customer can see, and name the enforcement mechanism and surface for every claim. Use prompt rules for focus and style.
10. Auto Review is described as strong, not as a guarantee. Ask first rules always stop matching actions and beat allow rules, but Auto Review itself is model based. Turning it off hides and disables custom rules while keeping them stored. Draft first advice also has exceptions: email requested in chat may go out once Auto Review allows it, while routine and background email waits as a draft, and forwards or attachments it cannot fully read always wait. A saved card fills with no per use approval. The Grok 4.20 system card reports prompt injection and agent harm results showing the problem is not solved. Layer defences and keep human review for consequential work.
11. Secret by reference advice has exceptions. Passwords, secure form values, connector tokens, and API keys are described as hidden from the model or filled by reference. Saved card number and security code are visible to the bot in app chats, can be repeated when asked, and card details can be changed from details supplied in chat. Contact information is also visible. Do not turn the password rule into a blanket claim that the bot never sees secrets. One time code handling needs a local policy decision: Vault material says the bot can read a code from a connected mailbox or its own inbox, which conflicts with a stricter rule that a person supplies each code and the agent must not hunt for codes. Product capability and operating rule are different things.
12. Initiative advice understates proactive inspection. The bot offers first and asks before risky actions, and it also reads connected apps, chats, memory, and routines without a fresh request to decide what to raise. Notifications off does not stop check ins. Treat proactive reading and report only trigger migration as separate permissions from external action.
13. Chat Completions material is legacy but still appears in surrounding machinery. The best practices guide calls it a deprecated endpoint that discards encrypted reasoning. Structured output material still shows an alternative chat sample, cookbook setup still uses an xAI named key variable, and batch results arrive in Chat Completions format. If an old tutorial uses Chat Completions for an agent loop, treat its quality and cost numbers as dated, and check whether reasoning, tool state, and output format survive the path being copied.
14. The multi agent research model is behind the flagship and in beta. It is grok-4.20-multi-agent while the flagship page is Grok 4.7. It has no client side function tools and no Chat Completions support, and agent count rides on reasoning effort in several SDKs. Interface and behaviour may change with breaking changes. Pin your integration, test before upgrading, and do not build a critical path on beta behaviour without a fallback. The Batch API does not yet accept grok-4.7 either, so batch scores come from grok-4.3.
15. Sampling advice is model specific and capped. Temperature 0.7 and top p 0.95 is presented as the Grok sweet spot, with the API capping temperature at 1 and top p at the model default and echoing capped values. Other model families often want lower temperature for agent tool work. Test on your own evaluation set instead of importing the numbers.
16. The voice prompting guide example contains a deliberate looking tool name trap, where a critical instructions section tells the agent to call a misspelled search tool. Read that as a warning about copy and paste. Tool names in the prompt must match the tool list exactly, or behaviour degrades.
17. Cursor inheritance in Grok Build documentation is extensive and functional, not cosmetic. Pages use Cursor account language, privacy and security addresses, a trust centre, contact addresses, dot cursor directories, a legacy cursor-agent command, Cursor environment and API key names, Cursor named built in skills, and compatibility loading from Claude and Codex directories. Subagent examples name Composer and Claude models. Rules and skills pages distinguish the Agents Window from the Terminal UI because files, activation, and directories differ. September to November guides also use Cursor as the working coding surface. Any copied path, environment name, model identifier, legal address, or surface behaviour needs live verification. Not every page is Grok advice. Check which model a page assumes before applying its settings.
18. Several controls are plan bound, surface bound, or not yet available. Network allowlists, enforced Auto Review, audit logs, action recording, inference hooks, retention controls, and customer managed keys are described mainly as Enterprise controls. Grok Bot cannot be disabled for every user on the Teams plan, while Enterprise access can stay off until an admin enables it. Team Bots were beta for Teams and Enterprise on 30 November 2026, and inference hooks are Enterprise beta. Remote MCP approval parameters are unsupported, Grok Bot MCP sampling is unsupported, and subscriptions are planned after beta. Hardware security key use is not yet supported on Linux. Teach by demonstration may be enabled gradually. Admin limits such as no organisation wide off switch on Teams, no separate spend cap, MCP excluded from network allowlist unless separately enabled, and retention off by default are product state claims dated 30 November 2026, not permanent truths. Model choice is not fully customer controlled either: a team model allowlist does not apply to Grok Bot.
19. Removed and deprecated features sit inside otherwise current pages. Semantic search has been removed in favour of text search. An ask every time permission mode is deprecated. Legacy server sent events transport remains as an MCP fallback. A legacy skill file pattern field is accepted while new skills are directed to the newer field. Legacy request based plans and a legacy maximum mode appear in subagent material. These are migration warnings, not stable design foundations. Privacy mode language is also inconsistent across pages, with Legacy Privacy Mode unsupported in one place and Privacy Mode effects described in another. Check the plan and setting generation before copying privacy claims.
20. Self modification rules are inconsistent. One guide says a bot can update its own skills when asked. The mobile guide celebrates a bot adding a new routine to its own remit overnight. The support channel guide only proposes help skill updates. The admin guide requires owner or manager review before shared learning changes a Team Bot. The safe rule is proposal first, human approval for shared behaviour, and a visible change record.
21. Template safety language can mislead if shortened. Templates are said not to include secrets or personal information, yet relevant memories are included and personal memories are excluded by default. Default exclusion is not proof of a clean package. Custom code and nonstandard plugins are excluded, so a complex template may not reproduce the original workflow. Interview and inspect before installing.
22. Outbound, scoring, and access advice is under governed in the sales and marketing guides. Consent, lawful basis, sender identification, and opt out handling are mostly absent while cadences, caps, and exit rules are detailed. One guide recommends a tool to find verified email addresses for people not in the CRM. Another has the bot sign in to LinkedIn inside its browser to read post history. Leads are scored 0 to 100, stakeholders labelled champion or blocker, and junior staff trial activity turned into an executive pitch, with little on bias, false labels, or appeal. Coaching guides protect privacy well by letting the rep choose which scorecards a manager sees. Access advice tells readers to connect email, chat, CRM, billing, call notes, and social accounts and scan sent mail for voice, with least access stated late or not at all. State least access before the connect everything step.
23. Medical, legal, finance, and safety critical uses need human oversight beyond author approval. The Grok 4.7 model card says the model is not intended for autonomous high stakes decisions in those areas without appropriate human oversight. The medical portal guide has real safeguards, and it also lets a doctor accept or ignore a corrected sentence after a claim is rated red, says some pages are done by AI, and has a bot crawling session recordings, chat, and inbox daily with consent questions unanswered. A red claim needs a hard stop, a named medical reviewer separate from the author, credential verification, and AI involvement disclosure. A marketing guide about bots managing medical editors does not override the model card.
24. The social media guide is titled for 2027 but dated 21 December 2026. It is forward dated search content. Its claims about platform disclosure rules, a New York synthetic performer law, and the European Union Artificial Intelligence Act need a jurisdiction and date check before reuse.
25. Safety documents have versions. Use the Frontier Artificial Intelligence Framework effective 30 June 2026, not the December 2025 version, for current claims. Model cards age fast. Grok Code Fast 1 from August 2025 is history now. The acceptable use policy found in search was dated January 2025, so check current legal pages before relying on it.
26. Nothing in this lane proves SpaceX publishes rocket or Starlink agent guides. If a future claim says SpaceX itself teaches agent building, ask which surface published it. On the evidence checked here, the teaching surface is Grok Bot Guides, Grok University, and the SpaceXSI developer documentation.

## Best starting points

If you read only five things from this lane, read these in order.

1. How to Build a Team of AI Agents That Work Together Effectively, https://grok.com/guides/bot/how-to-build-a-team-of-ai-agents. The operating model for bot teams.
2. Grok Bot 101, https://grok.com/guides/bot/grok-bot-101. What a bot with a cloud computer can and cannot safely do.
3. Best practices for building team Bots, https://grok.com/guides/bot/best-practices-for-building-team-bots. Hard tool guardrails, logs, onboarding, and feedback loops.
4. API best practices guide, https://docs.grok.com/developers/model-capabilities/text/best-practices.md. Responses API, reasoning carry over, caching, settings, and evaluations.
5. Voice prompting guide, https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech/prompting-guide.md. Prompt structure that transfers well beyond voice.

Next after those five: the approvals page at https://docs.grok.com/grok-bot/approvals-security-and-privacy.md for exact operation approval and policy limits, the initiative page at https://docs.grok.com/grok-bot/initiative.md for proactive reading consent, the prompt injection cookbook at https://docs.grok.com/cookbook/examples/prompt-injection-defenses.md for layered defence, and the refund approval cookbook at https://docs.grok.com/cookbook/examples/refund-agent-human-approval.md for exactly once approval execution.
