#!/usr/bin/env python3
"""Search the AI Agent Guides library by keyword.

Usage:
    python3 scripts/search_guides.py anti-jobs
    python3 scripts/search_guides.py --source openai approval gate

Every word must appear on the line. Prints file, line number, and text.
Exits 0 when something matched, 1 when nothing did.
"""

import argparse
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
# Repository layout keeps the library at the root. The bundled skill keeps
# it under references/. Support both so one script serves guide and skill.
ROOT = BASE / "references" if (BASE / "references" / "PLAYBOOK.md").is_file() else BASE
SOURCE_NAMES = ["anthropic", "openai", "spacex-xai", "google-deepmind", "meta"]


def search(root, words, source=None):
    files = [root / "PLAYBOOK.md"]
    names = [source] if source else SOURCE_NAMES
    files += [root / "sources" / f"{name}.md" for name in names]
    hits = []
    for path in files:
        if not path.is_file():
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            lowered = line.lower()
            if all(word in lowered for word in words):
                hits.append((str(path.relative_to(root)), number, line.strip()))
    return hits


def main():
    parser = argparse.ArgumentParser(description="Search the AI Agent Guides library.")
    parser.add_argument("words", nargs="+", help="words that must all appear on a line")
    parser.add_argument("--source", choices=SOURCE_NAMES, help="limit to one lab source file")
    parser.add_argument("--limit", type=int, default=40, help="maximum hits to print")
    args = parser.parse_args()

    hits = search(ROOT, [word.lower() for word in args.words], args.source)
    for rel, number, line in hits[: args.limit]:
        text = line if len(line) <= 240 else line[:237] + "..."
        print(f"{rel}:{number}: {text}")
    if len(hits) > args.limit:
        print(f"... and {len(hits) - args.limit} more. Narrow the words or use --source.")
    if not hits:
        print("No matches. Try fewer or different words.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
