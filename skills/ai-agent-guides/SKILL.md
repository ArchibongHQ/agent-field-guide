---
name: ai-agent-guides
description: Consult the AI guides library distilled from Anthropic, OpenAI, SpaceX with xAI, Google DeepMind, and Meta official guides before designing, building, reviewing, or running an AI agent, bot team, prompt, tool set, eval suite, guardrail, or agent skill. Use when choosing agent architecture, delegation shape, tool design, context strategy, autonomy level, approval gates, or evaluation method.
---

# AI agent guides

This skill bundles the merged playbook from a guide library rebuilt 23 December 2026 from a full text scrape of 1,720 attempted pages, 1,592 archived, holding 297 distilled rules, and refreshed monthly by the maintainer with the guide and scripts rebuilt together. The playbook holds paraphrased rules from the official public guides of five labs, checked against archived page text where captured. The linked official guide is always the authority.

Coverage gaps to keep in mind: 52 OpenAI Academy course pages and 25 Grok University pages returned empty shells, 47 Meta developer pages were unreachable so 18 Meta rules are marked unverified, and many December 2026 Grok playbooks are sales material with mock numbers. Anthropic and Google coverage is near complete. The guide README states the full table.

Paths below are relative to this skill folder unless a full address is given.

## Read order

1. Read `references/PLAYBOOK.md` first. It holds the rules that hold across labs, where labs differ, a dated advice watchlist, and an adoption checklist. For most agent design decisions, the playbook is enough.
2. For lab-specific depth, open the matching source file in the guide repository. Each holds the verified inventory, every distilled rule with its source link, and dated advice flags:
   - Anthropic and Claude, 80 rules, for context engineering, tool design, skills, and long running harnesses: https://github.com/ArchibongHQ/agent-field-guide/blob/main/sources/anthropic.md
   - OpenAI, 60 rules, for guardrails, approval binding, handoffs, per-run budgets, and evals as a shipping gate: https://github.com/ArchibongHQ/agent-field-guide/blob/main/sources/openai.md
   - SpaceX with xAI and Grok, 70 rules, for bot team operations such as one job per bot, anti-jobs, owners, staged autonomy, and handoff contracts: https://github.com/ArchibongHQ/agent-field-guide/blob/main/sources/spacex-xai.md
   - Google DeepMind and Gemini, 48 rules, for callbacks, session state against memory, grounding, and credential handling: https://github.com/ArchibongHQ/agent-field-guide/blob/main/sources/google-deepmind.md
   - Meta and Llama, 39 rules with 18 marked unverified, for open weight deployment, prompt formats per generation, fine-tuning order, and runnable safety tools: https://github.com/ArchibongHQ/agent-field-guide/blob/main/sources/meta.md
3. To find rules by topic without reading the whole playbook, run `python3 scripts/search_guides.py <words>`. Inside a full repository checkout, the same script also searches the source files, and `--source <lab>` limits it to one lab.
4. Open the linked official guide before relying on any named feature, model, price, limit, or setting. Those move fast and the library is a snapshot.

SpaceX itself publishes no AI guide library. The teaching material sits with the Grok side, formerly xAI. Keep that split clean.

## Rules for using the library

- A rule backed by several labs is close to settled practice. A rule from one lab is a strong opinion to test on your own evals before adopting.
- Read the dated advice flags before copying any pattern. Several patterns have been retired by their own publishers, including OpenAI Agent Builder, hosted Evals, Datasets, and reusable prompt objects, shut down 30 November 2026, the Assistants API, sunset 26 August 2026, OpenAI self-serve fine-tuning, shut down 15 December 2026, the old Anthropic prompt tutorial, and Meta AI Studio creation, ended 10 August 2026. Improvement has no fixed lever order: diagnose context problems against behaviour problems first.
- Sampling settings, thinking controls, and prompt scaffolding are model specific. Never copy numbers from one lab's guide to another lab's model without testing.
- Restate rules in your own words and cite the source link. Do not paste long excerpts from the guides into deliverables.
- When the library and a live official page disagree, the live page wins. Note the disagreement so the library can be refreshed.

## Brief checklist drawn from the playbook

Before launching agent work, confirm the brief states: one job and written anti-jobs, a named owner, decision rights covering what the agent may decide alone, what needs approval, and what it must never decide, the output format, tools and sources to use, the task boundary, effort scaled to the task, a run budget with a cost or effort ceiling, an exit condition, ask first gates on external or costly actions, and the proof stated before work starts, meaning the exact check that proves done and whether the reported number is pass at k or pass to the k. No agent approves its own work, spend, or access. Before a new routine goes autonomous, run a small scored test batch, include error injected cases, and grant autonomy in stages. Bind every approval to the exact recipient and content shown, with limits and expiry, and ask again if the arguments change. Have subagents write files and pass references instead of walls of text.

## Refresh

When flags start firing in real work, or a lab ships a major guide change, refresh the five lanes against the same scope: official public guides only, inventory with exact links, distilled rules with sources, dated advice flags, counts stated plainly with gaps, and gap pages retried. Rebuild the guide, this skill, and the scripts together. Update the playbook only where the evidence moved. In the full repository, run `python3 scripts/validate_library.py` and `python3 -m unittest discover -s tests` from the repository root before committing a refresh. The validator also proves the playbook bundled in this skill still matches the guide copy.
