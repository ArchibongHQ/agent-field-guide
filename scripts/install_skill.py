#!/usr/bin/env python3
"""Install the ai-agent-guides skill into an agent skills folder.

Usage:
    python3 scripts/install_skill.py ~/.claude/skills
    python3 scripts/install_skill.py ~/.codex/skills --dry-run
    python3 scripts/install_skill.py .agents/skills --force

The target is the skills folder itself. The script creates an
ai-agent-guides folder inside it and copies SKILL.md, the bundled
playbook reference, and the search script. It refuses to overwrite an
existing install unless --force is given. Standard library only.
"""

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_SOURCE = ROOT / "skills" / "ai-agent-guides"
SKILL_NAME = "ai-agent-guides"


def skill_files(source):
    """Every file in the skill folder, relative paths, sorted."""
    return sorted(
        path.relative_to(source) for path in source.rglob("*") if path.is_file()
    )


def install(target, dry_run=False, force=False):
    """Copy the skill into target. Returns (destination, copied list)."""
    if not (SKILL_SOURCE / "SKILL.md").is_file():
        raise SystemExit(f"skill source not found: {SKILL_SOURCE}")
    destination = target / SKILL_NAME
    if destination.exists() and not force and not dry_run:
        raise SystemExit(
            f"already installed at {destination}. "
            "Pass --force to replace it, or choose another target folder."
        )
    copied = []
    for rel in skill_files(SKILL_SOURCE):
        copied.append(rel)
        if dry_run:
            print(f"would copy {rel} -> {destination / rel}")
        else:
            out = destination / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(SKILL_SOURCE / rel, out)
            print(f"copied {rel} -> {out}")
    return destination, copied


def main():
    parser = argparse.ArgumentParser(
        description="Install the ai-agent-guides skill into an agent skills folder."
    )
    parser.add_argument(
        "target",
        help="skills folder to install into, for example ~/.claude/skills, "
        "~/.codex/skills, .claude/skills, or .agents/skills",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="print what would be copied and copy nothing",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="replace an existing ai-agent-guides install in the target",
    )
    args = parser.parse_args()
    target = Path(args.target).expanduser()
    destination, copied = install(target, dry_run=args.dry_run, force=args.force)
    verb = "would install" if args.dry_run else "installed"
    print(f"{verb} {SKILL_NAME}: {len(copied)} files at {destination}")
    if not args.dry_run:
        print("Next: ask your agent about agent design, delegation, tools,")
        print("autonomy, approval gates, or evals, and the skill should route")
        print("it to the bundled playbook first.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
