# Instructions for coding agents

This repository is AI Agent Guides: a plain language guide and an installable skill distilled from the official public AI and agent guides of Anthropic, OpenAI, SpaceX with xAI, Google DeepMind, and Meta. It stores paraphrased rules with exact source links, not copies of the guides. The linked official page is always the authority.

Purpose: turn what the labs publish about using AI and building agents into judgement agent systems can use. Goals: rules with source links and dated advice flags, coverage stated with numbers and gaps named, and an installable skill plus scripts so the guidance reaches working systems. Objective: verified counts, rules checked against source text or marked unverified, a skill that installs cleanly, and no stale advice presented as current.

## If you were sent here to use the guidance

1. Read `PLAYBOOK.md` first. For most agent design decisions it is enough.
2. For lab-specific depth, read the matching file in `sources/`: `anthropic.md` for context engineering, tool design, skills, and long running harnesses; `openai.md` for guardrails, approval binding, handoffs, budgets, and evals; `spacex-xai.md` for bot team operations; `google-deepmind.md` for callbacks, state, memory, grounding, and credentials; `meta.md` for open weight deployment and safety tools.
3. Search instead of reading everything: `python3 scripts/search_guides.py <words>`, or add `--source <lab>` to limit to one lab.
4. Open the linked official guide before relying on any named feature, model, price, limit, or setting. When this repository and a live official page disagree, the live page wins.

## If you were sent here to install the skill

Install `skills/ai-agent-guides` into the skills folder your agent reads:

```bash
python3 scripts/install_skill.py ~/.claude/skills
```

Targets: `~/.claude/skills` for Claude Code, `~/.codex/skills` for Codex, a project `.claude/skills` or `.agents/skills` folder, or any agent skills folder. Add `--dry-run` to preview and `--force` to replace an existing install. Manual route: copy the `skills/ai-agent-guides` folder into the skills folder. The skill bundles the playbook and the search script, so it works alone after install with no account, keys, or network. Read the skill files before installing, as with any skill.

## If you were sent here to maintain or refresh it

Scope: official public guides only, five labs, Anthropic, OpenAI, SpaceX with xAI, Google DeepMind, and Meta. SpaceX itself publishes no AI guide library. Keep that split clean.

Rules for editors:

- Paraphrase in plain words. Never paste long excerpts from a guide into this repository.
- Every distilled rule carries its exact official source link on the rule line. Never invent a URL.
- State coverage with numbers: attempted, archived, failed, and why. Mark rules unverified when their source page could not be captured. Never count an empty shell file as coverage.
- Flag dated advice with dates, in past tense once a shutdown has happened.
- Keep the playbook, the skill bundle copy at `skills/ai-agent-guides/references/PLAYBOOK.md`, and the bundled search script byte identical to the guide copies. Update counts in `README.md` whenever rules change.
- No em dash or en dash characters anywhere in the repository. No local machine paths. The maintainer is named only in the README maintainer line and the LICENSE copyright.
- Add a dated entry to `CHANGELOG.md` for every rebuild.

Before committing any change, run both checks from the repository root and make them pass:

```bash
python3 scripts/validate_library.py
python3 -m unittest discover -s tests
```

The validator proves structure, the dash ban, name and path rules, a source link on every rule, the rule total against the README, and bundle copies matching byte for byte.
