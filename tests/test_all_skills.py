#!/usr/bin/env python3
"""End-to-end automated verification suite for all skills, plugins, and helper scripts."""

from __future__ import annotations

import base64
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
PLUGINS_DIR = ROOT / "plugins"

V_SKILL = SKILLS_DIR / "skill-plugin-forge/scripts/validate_skill.py"
V_SVG = SKILLS_DIR / "deterministic-svg-diagram/scripts/check_svg_hygiene.py"
V_MD = SKILLS_DIR / "verifiable-tech-writing/scripts/verify_markdown_report.py"
V_DECK = SKILLS_DIR / "slide-deck-craft/scripts/verify_deck.py"
ASSEMBLER = SKILLS_DIR / "slide-deck-craft/examples/pptx-ooxml-assembler.py"
STARTER_HTML = SKILLS_DIR / "slide-deck-craft/examples/html-deck-starter.html"

TINY_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+X2dIAAAAASUVORK5CYII="
)


def run_py(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", str(script), *args],
        capture_output=True,
        text=True,
    )


def dir_digest_map(directory: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for p in sorted(directory.rglob("*")):
        if p.is_file():
            rel = p.relative_to(directory).as_posix()
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


class TestAgentSkillsRepo(unittest.TestCase):
    def test_all_standalone_skills_pass_validator(self) -> None:
        skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
        self.assertEqual(len(skill_dirs), 6)
        proc = run_py(V_SKILL, *(str(d) for d in skill_dirs), "--format", "json")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertTrue(data["ok"])
        for res in data["results"]:
            self.assertEqual(res["errors"], [], res)
            self.assertEqual(res["warnings"], [], res)

    def test_all_plugins_pass_validator(self) -> None:
        plugin_dirs = sorted(p for p in PLUGINS_DIR.iterdir() if p.is_dir())
        self.assertEqual(len(plugin_dirs), 3)
        proc = run_py(V_SKILL, *(str(d) for d in plugin_dirs), "--format", "json")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertTrue(data["ok"])
        for res in data["results"]:
            self.assertEqual(res["errors"], [], res)
            self.assertEqual(res["warnings"], [], res)

    def test_plugins_are_mece_and_byte_synced_with_skills(self) -> None:
        standalone = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
        seen: dict[str, str] = {}
        for plugin_dir in sorted(p for p in PLUGINS_DIR.iterdir() if p.is_dir()):
            bundled_root = plugin_dir / "skills"
            self.assertTrue(bundled_root.is_dir(), f"{plugin_dir.name} missing skills/")
            for bundled in sorted(p for p in bundled_root.iterdir() if p.is_dir()):
                self.assertNotIn(
                    bundled.name,
                    seen,
                    f"Duplicate skill '{bundled.name}' in {plugin_dir.name} and {seen.get(bundled.name)}",
                )
                seen[bundled.name] = plugin_dir.name
                self.assertEqual(
                    dir_digest_map(SKILLS_DIR / bundled.name),
                    dir_digest_map(bundled),
                    f"Plugin copy of '{bundled.name}' diverged from skills/{bundled.name}",
                )
        self.assertEqual(set(seen.keys()), standalone)

    def test_all_svgs_and_starter_html_pass_hygiene(self) -> None:
        svg_targets = sorted(PLUGINS_DIR.glob("*/assets/logo.svg"))
        self.assertEqual(len(svg_targets), 3)
        proc = run_py(V_SVG, *(str(p) for p in svg_targets), str(STARTER_HTML), "--fail-on-overlap", "--format", "json")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_starter_html_passes_strict_deck_verification(self) -> None:
        proc = run_py(V_DECK, str(STARTER_HTML), "--strict", "--format", "json")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        rep = json.loads(proc.stdout)["reports"][0]
        self.assertEqual(rep["slides"], 3)
        self.assertEqual(rep["errors"], [])
        self.assertEqual(rep["warnings"], [])

    def test_markdown_tables_in_repo_docs_pass_verifier(self) -> None:
        md_files = [ROOT / "README.md", *sorted(PLUGINS_DIR.glob("*/README.md")), *sorted(SKILLS_DIR.glob("*/references/*.md"))]
        for md in md_files:
            proc = run_py(V_MD, str(md), "--format", "json")
            self.assertEqual(proc.returncode, 0, f"{md}: {proc.stdout}")

    def test_ooxml_assembler_end_to_end_and_security_guards(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            layers = t / "layers"
            (layers / "s01").mkdir(parents=True)
            (layers / "s02").mkdir(parents=True)
            (layers / "s01/base.png").write_bytes(TINY_PNG)
            (layers / "s02/base.png").write_bytes(TINY_PNG)
            (layers / "s01/card.jpeg").write_bytes(TINY_PNG)
            manifest = [
                {
                    "slide": 1,
                    "title": '打破"黑盒"与瓶颈',
                    "notes": "P01 封面讲稿",
                    "base": "s01/base.png",
                    "layers": [
                        {
                            "id": "hero",
                            "file": "s01/card.jpeg",
                            "box": [120, 120, 1600, 720],
                            "anim": {"group": "entry", "kind": "slide_right", "delay": 0, "dur": 400},
                        }
                    ],
                },
                {
                    "slide": 2,
                    "title": "闭环验证架构",
                    "notes": "P02 架构讲稿",
                    "base": "s02/base.png",
                    "layers": [
                        {
                            "id": "loop",
                            "file": "s01/card.jpeg",
                            "box": [200, 200, 2400, 1200],
                            "anim": {"group": "click1", "kind": "wipe_right", "delay": 0, "dur": 460},
                        }
                    ],
                },
            ]
            (layers / "layers_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            out_pptx = t / "deck.pptx"
            build_proc = run_py(ASSEMBLER, str(layers), str(out_pptx), "--title", "CI Deck")
            self.assertEqual(build_proc.returncode, 0, build_proc.stdout + build_proc.stderr)

            with zipfile.ZipFile(out_pptx) as z:
                names = z.namelist()
                self.assertEqual(len(names), len(set(names)))
                self.assertIn("#ppt_x-0.018", z.read("ppt/slides/slide1.xml").decode("utf-8"))

            ver_proc = run_py(V_DECK, str(out_pptx), "--strict", "--format", "json")
            self.assertEqual(ver_proc.returncode, 0, ver_proc.stdout + ver_proc.stderr)
            rep = json.loads(ver_proc.stdout)["reports"][0]
            self.assertEqual(rep["slides"], 2)
            self.assertEqual(rep["notesSlidesWithText"], 2)
            self.assertEqual(rep["animatedSlides"], 2)

            # Reject path traversal
            (layers / "layers_manifest.json").write_text(
                json.dumps([{"slide": 1, "title": "bad", "base": "../../../etc/hosts", "layers": []}]),
                encoding="utf-8",
            )
            bad_proc = run_py(ASSEMBLER, str(layers), str(t / "bad.pptx"))
            self.assertNotEqual(bad_proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
