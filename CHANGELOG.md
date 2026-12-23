# Changelog

## 23 December 2026: initial rebuilt release

First public release of the guide, skill, and scripts, rebuilt from a full text scrape of the official public guides of Anthropic, OpenAI, SpaceX with xAI, Google DeepMind, and Meta.

- Coverage: 1,720 pages attempted, 1,592 archived in a private maintainer archive. Anthropic 365 of 365, OpenAI 490 of 542, SpaceX with xAI 299 of 326, Google DeepMind 285 of 286, Meta 153 of 201.
- Distilled rules: 297 in total. Anthropic 80, OpenAI 60, SpaceX with xAI 70, Google DeepMind 48, Meta 39. Every rule carries its official source link. Rules checked against archived page text where captured, and 18 Meta rules marked unverified because their pages were unreachable.
- Gaps stated: 52 OpenAI Academy course pages and 25 Grok University pages returned empty script rendered shells, 47 Meta developer pages were unreachable, 68 Meta cookbook files are empty notebook shells, 2 spacex.com pages and 1 Kaggle page returned no text.
- Guide: README with purpose, goals, objective, coverage table, and install instructions. Playbook merged across labs with corrections absorbed, including diagnosis over fixed improvement order, payment control setups, tool overlap over tool count, trajectory grading options, and hook enforcement limits. Dated advice watchlist states shutdowns in past tense with dates.
- Skill: `skills/ai-agent-guides` bundles the playbook and search script, with a brief checklist covering anti-jobs, decision rights, run budget, exit condition, approval binding, and proof stated before work.
- Scripts: keyword search, library validator, and a skill install script with dry run, all Python 3 standard library only, with tests.
- Agent entry points: `AGENTS.md` for coding agents and `llms.txt` as a short index.
- Monthly refresh rebuilds the guide, skill, and scripts together and retries the gap pages.
