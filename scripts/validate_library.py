#!/usr/bin/env python3
"""Validate the AI Agent Guides repository.

Checks structure, the dash ban, personal name rules, local path leaks,
and that every distilled rule carries a source link. Exits 0 when clean,
1 with one line per problem when not.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ["anthropic.md", "openai.md", "spacex-xai.md", "google-deepmind.md", "meta.md"]
REQUIRED = [
    "README.md",
    "PLAYBOOK.md",
    "AGENTS.md",
    "llms.txt",
    "CHANGELOG.md",
    "LICENSE",
    "scripts/search_guides.py",
    "scripts/validate_library.py",
    "scripts/install_skill.py",
    "skills/ai-agent-guides/SKILL.md",
] + [f"sources/{name}" for name in SOURCES]
# The skill bundles the playbook and the search script so it works alone.
# Each pair must stay byte identical or the skill and guide have drifted.
# The full source files stay in the guide, linked from the skill.
BUNDLE_PAIRS = [
    ("PLAYBOOK.md", "skills/ai-agent-guides/references/PLAYBOOK.md"),
    ("scripts/search_guides.py", "skills/ai-agent-guides/scripts/search_guides.py"),
]
OWNER_SPOTS = {"README.md", "LICENSE"}
FORBIDDEN = ["~/workspace", "custom-skills"]


def owner_first_name(root):
    """First name from the LICENSE copyright line, kept out of the guide body."""
    licence = root / "LICENSE"
    if not licence.is_file():
        return None
    match = re.search(r"Copyright \(c\) \d{4} (\w+)", licence.read_text(encoding="utf-8"))
    return match.group(1).lower() if match else None


def rule_lines(text):
    """Numbered lines inside the distilled rules section."""
    section = text.split("## Distilled rules", 1)
    if len(section) < 2:
        return []
    body = section[1].split("\n## ", 1)[0]
    return [line for line in body.splitlines() if re.match(r"^\d+\.\s", line)]


def validate(root):
    problems = []
    for rel in REQUIRED:
        if not (root / rel).is_file():
            problems.append(f"missing required file: {rel}")
    for guide_rel, bundle_rel in BUNDLE_PAIRS:
        guide, bundle = root / guide_rel, root / bundle_rel
        if not bundle.is_file():
            problems.append(f"missing skill bundle file: {bundle_rel}")
        elif guide.is_file() and guide.read_bytes() != bundle.read_bytes():
            problems.append(f"skill bundle drift: {bundle_rel} differs from {guide_rel}")

    total_rules = 0
    owner = owner_first_name(root)
    text_files = sorted(
        path
        for pattern in ("*.md", "*.txt", "*.py")
        for path in root.rglob(pattern)
        if "__pycache__" not in path.parts
    )
    for path in text_files:
        rel = str(path.relative_to(root))
        text = path.read_text(encoding="utf-8")
        if "\u2014" in text:
            problems.append(f"{rel}: contains an em dash character")
        if "\u2013" in text:
            problems.append(f"{rel}: contains an en dash character")
        lowered = text.lower()
        # This file names the forbidden terms in order to check for them.
        if rel != "scripts/validate_library.py":
            for term in FORBIDDEN:
                if term in lowered:
                    problems.append(f"{rel}: contains forbidden term {term!r}")
        if owner and rel not in OWNER_SPOTS and owner in lowered:
            problems.append(f"{rel}: names the owner outside the allowed owner spots")
        if rel.startswith("sources/") and rel.endswith(".md"):
            rules = rule_lines(text)
            total_rules += len(rules)
            if not rules:
                problems.append(f"{rel}: no distilled rules found")
            for line in rules:
                if "http" not in line:
                    problems.append(f"{rel}: rule without a source link: {line[:80]}")

    readme = root / "README.md"
    if readme.is_file():
        match = re.search(r"Total distilled rules: (\d+)", readme.read_text(encoding="utf-8"))
        if not match:
            problems.append("README.md: rule total line not found")
        elif int(match.group(1)) != total_rules:
            problems.append(
                f"README.md: rule total says {match.group(1)} but source files hold {total_rules}"
            )
    return problems, total_rules


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
    problems, total_rules = validate(root)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        print(f"{len(problems)} problem(s) found.")
        return 1
    print(f"OK library valid: {len(SOURCES)} source files, {total_rules} distilled rules, dash count zero.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
