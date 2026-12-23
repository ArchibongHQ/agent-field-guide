<!-- master-readme-template: skill profile | adopted: 2026-12-23 -->

<div align="center">

# Agent Field Guide

**Agent Field Guide is a plain language guide and installable skill to help a builder using Claude, Codex or any coding agent design, run and evaluate AI agents with 297 rules distilled from the official public guides of Anthropic, OpenAI, SpaceX with xAI, Google DeepMind and Meta, each rule tied to its source link.**

[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)
[![Release: latest](https://img.shields.io/badge/release-latest-green.svg)](../../releases)
[![Rules: 297](https://img.shields.io/badge/rules-297-informational.svg)](#coverage-stated-plainly)

[Quick Start](#quick-start) · [Playbook](PLAYBOOK.md) · [Sources](#sources) · [Install](#install-the-skill) · [Changelog](CHANGELOG.md)

</div>

**Status:** v0.1.0, first release, 23 December 2026. Guide, skill, and scripts live in this repository and refresh monthly. Coverage is stated with counts and gaps below. It is not full coverage of every page the five labs publish, and no section claims otherwise.

## What It Does

The labs publish hundreds of guides on using AI and building agents. This repository reads them so you do not have to start from zero. It stores paraphrased rules and exact links, not copies of the guides. The linked page is always the authority.

Purpose: capture what the labs themselves publish about using AI and building agents, check it against the source text, and turn it into judgement that agent systems can actually use, instead of folklore copied from summaries.

Goals:

1. A distilled rule set with source links, lab differences stated, and dated advice flagged before it bites.
2. Coverage stated with numbers and gaps named, so nobody mistakes a partial read for a complete one.
3. Injection into working systems through an installable skill, search, validation, and install scripts, and a guide any person or coding agent can use.

Objective, meaning how success is judged: verified counts, rules checked against source text or marked unverified, gaps stated with numbers, a skill that installs cleanly into any agent skills folder, and no stale advice presented as current. If the library does not change how briefs, approvals, evals, and enforcement are done, it is a trophy, not a tool.

```mermaid
flowchart LR
    A[Official lab guides] --> B[Private full text archive]
    B --> C[297 distilled rules with source links]
    C --> D[Playbook]
    C --> E[Installable skill]
    D --> F[Briefs, approvals, evals, enforcement]
    E --> F
```

## Quick Start

Read [PLAYBOOK.md](PLAYBOOK.md) first. It holds the rules that hold across labs, where the labs differ, a dated advice watchlist, and an adoption checklist. A rule backed by several labs is close to settled practice. A rule from one lab is a strong opinion to test on your own evals.

Install the skill into any agent skills folder:

```bash
python3 scripts/install_skill.py ~/.claude/skills --dry-run
python3 scripts/install_skill.py ~/.claude/skills
```

Search the rules by keyword:

```bash
python3 scripts/search_guides.py anti-jobs
python3 scripts/search_guides.py --source openai approval
```

Coding agents: read [AGENTS.md](AGENTS.md) for install, search, and maintenance instructions. [llms.txt](llms.txt) is a short index of every file.

## Coverage, stated plainly

Rebuilt 23 December 2026 from a full text scrape held privately by the maintainer: 1,720 pages attempted, 1,592 archived. The archive itself is not in this repository. Rules below were checked against archived page text where the page was captured, and marked unverified where it was not.

| Source file | Lab | Attempted | Archived | Failed | Distilled rules |
| --- | --- | ---: | ---: | ---: | ---: |
| [sources/anthropic.md](sources/anthropic.md) | Anthropic and Claude | 365 | 365 | 0 | 80 |
| [sources/openai.md](sources/openai.md) | OpenAI | 542 | 490 | 52 | 60 |
| [sources/spacex-xai.md](sources/spacex-xai.md) | SpaceX with xAI and Grok | 326 | 299 | 27 | 70 |
| [sources/google-deepmind.md](sources/google-deepmind.md) | Google DeepMind and Gemini | 286 | 285 | 1 | 48 |
| [sources/meta.md](sources/meta.md) | Meta and Llama | 201 | 153 | 48 | 39 |
| Total | Five labs | 1,720 | 1,592 | 128 | 297 |

Total distilled rules: 297, each tied to its official source link.

Gaps, named:

- OpenAI: all 52 failures are Academy course pages that returned empty script rendered shells. Course text is not archived and no rule rests on it. Every Cookbook recipe page is archived.
- SpaceX with xAI: 25 Grok University pages and 2 spacex.com pages returned empty shells. The Grok Bot hub claims 61 guides and exposes 62 links, the extra link being a templates page, so all 61 guides are archived in full. SpaceX itself publishes no AI guide library. The teaching material sits with the Grok side, formerly xAI.
- Google DeepMind: 1 Kaggle whitepaper page returned no text. About 120 ADK integration leaves and Gemini model spec pages were excluded by design as reference, not guides.
- Meta: 47 dev.meta.ai developer pages were unreachable, 1 page archived thin, and 68 of 143 cookbook files are empty notebook shells, so substantive cookbook text is 75 recipes. Only 10 of 58 inventory pages have archived full text, and 18 Meta rules are marked unverified in the source file. Meta coverage is not complete.
- Anthropic: complete at catalog level, including all 32 Academy courses, 131 tutorials, and 151 use cases. One tutorial archived as a partial capture and is flagged in the source file.
- Evidence quality differs. Many December 2026 Grok playbooks are sales material with mock numbers. The playbook says where to lean on controls and failures instead of claimed figures.

No file claims to list every page a company has published. API reference leaf pages, help centre articles, videos, community posts, and anything behind a login or enrolment are out of scope unless a file says otherwise.

## Usage

Use the playbook when designing or reviewing an agent system: delegation briefs, tool design, context budgets, approval gates, evaluation before unattended runs, and production rollout. Use the source files when one lab's position matters, for example Anthropic on context engineering, OpenAI on approval binding, Grok guides on bot team operations, Google on callbacks as enforcement, or Meta on open weight deployment. Use the search script to find every rule on a topic before deciding. Where labs conflict, the playbook names the conflict instead of picking a winner silently.

## Install the skill

This repository is a guide for people and a skill for agents. The guide is this README, the playbook, and the source files. The skill at [skills/ai-agent-guides/SKILL.md](skills/ai-agent-guides/SKILL.md) bundles the playbook under `references/` plus the search script, so it works on its own after install and loads a small context budget instead of the full library. For lab-specific depth it links back to the source files in this repository.

With a skills installer, for example:

```bash
npx skills add ArchibongHQ/agent-field-guide
```

With the install script in this repository, into any agent skills folder:

```bash
python3 scripts/install_skill.py ~/.claude/skills
python3 scripts/install_skill.py ~/.codex/skills --dry-run
```

The target is the skills folder itself. The script creates `ai-agent-guides` inside it, prints every file it copies, and refuses to overwrite an existing install unless you pass `--force`. Common targets: `~/.claude/skills` for Claude Code, `~/.codex/skills` for Codex, a project `.claude/skills` or `.agents/skills` folder, or any folder your agent reads skills from. Manual route: copy the `skills/ai-agent-guides` folder into that skills folder by hand. No account, no keys, and no network are needed after install.

Audit any skill before you install it, including this one. A skill is instructions plus code references, so read the files first. That rule comes from the guides themselves.

## Agent Skill + MCP

The agent surface is the skill at [skills/ai-agent-guides/SKILL.md](skills/ai-agent-guides/SKILL.md). It bundles the playbook under `references/` plus the search script, so it works on its own after install and loads a small context budget instead of the full library. For lab-specific depth it links back to the source files in this repository. There is no MCP server in this repository. Nothing here runs a service, holds credentials, or sends data anywhere. The scripts read local files and, for install, copy the skill folder to a target you name.

## Scripts

Three small scripts, Python 3 standard library only, no installs:

```bash
python3 scripts/search_guides.py anti-jobs
python3 scripts/search_guides.py --source openai approval
python3 scripts/validate_library.py
python3 scripts/install_skill.py ~/.claude/skills --dry-run
```

`search_guides.py` finds rules and inventory lines by keyword across the playbook and source files, with file and line references. It also works inside the installed skill, where it searches the bundled playbook. `validate_library.py` checks the repository structure, the dash ban, personal name rules, local path leaks, that every distilled rule carries a source link, that the rule total matches this README, and that the skill bundle copies match the guide files byte for byte. `install_skill.py` copies the skill into a target skills folder with a dry run option. Run the validator before committing a refresh.

Tests live in `tests/` and run with `python3 -m unittest discover -s tests`.

## Sources

Every distilled rule links to the official page it came from. The five source files are the reference list: [Anthropic](sources/anthropic.md), [OpenAI](sources/openai.md), [SpaceX with xAI](sources/spacex-xai.md), [Google DeepMind](sources/google-deepmind.md), and [Meta](sources/meta.md). Each states its method, its verified counts, its gaps, and its dated advice flags. Before you rely on any named feature, model, price, limit, or setting, open the linked official page. Several patterns in these guides have already been retired by their own publishers, including OpenAI Agent Builder and hosted Evals, shut down 30 November 2026, the Assistants API, sunset 26 August 2026, OpenAI self-serve fine-tuning, shut down 15 December 2026, and Meta AI Studio creation, ended 10 August 2026.

## Keeping it current

Guide libraries rot quietly. Product names change, preview features ship or die, and prompting advice for one model generation misleads on the next. The maintainer refreshes this library monthly against the same scope: official public guides only, scrape archive refreshed with gap pages retried, inventory with exact links, distilled rules with sources, dated advice flags, counts stated plainly with gaps. Each refresh rebuilds this guide, the skill, and the scripts together, then runs the validator and tests before anything is pushed. The playbook changes only where the evidence moved. [CHANGELOG.md](CHANGELOG.md) records each rebuild.

## Contributing

Corrections are welcome where a rule misstates its linked source, a link has moved, or dated advice needs a new flag. Open an issue naming the rule and the official page that proves the correction. Rules change only with source evidence. New companies enter scope only by maintainer decision, so the five-lab boundary stays honest. Run `python3 scripts/validate_library.py` and `python3 -m unittest discover -s tests` before opening a pull request.

## Licence

MIT. See [LICENSE](LICENSE). The distilled rules and inventories in this repository are original paraphrase. The linked guides belong to their publishers.

Maintainer: Peter Archibong (ArchibongHQ)
