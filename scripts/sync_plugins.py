#!/usr/bin/env python3
"""Sync standalone skills from skills/<name>/ into their canonical MECE plugin bundles."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_MAP = {
    "plugin-craft-kit": ["skill-plugin-forge"],
    "local-ai-app-kit": ["local-first-ai-gateway", "macos-companion-app"],
    "academic-craft-kit": ["verifiable-tech-writing", "deterministic-svg-diagram", "slide-deck-craft"],
}


def main() -> int:
    for plugin_name, skill_names in PLUGIN_MAP.items():
        plugin_skills = ROOT / "plugins" / plugin_name / "skills"
        plugin_skills.mkdir(parents=True, exist_ok=True)
        for skill in skill_names:
            src = ROOT / "skills" / skill
            dst = plugin_skills / skill
            if not src.is_dir():
                raise FileNotFoundError(f"Missing standalone skill source: {src}")
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
            print(f"Synced {skill} -> plugins/{plugin_name}/skills/{skill}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
