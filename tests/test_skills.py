#!/usr/bin/env python3
"""Checks that every guide is complete and loads. Standard library only.

    python3 tests/test_skills.py

A guide is text, so there are no sums to test here. What can break is the
structure: a file that was renamed, a link to nothing, a description that is
too long for Claude to accept.
"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = sorted(path.parent for path in ROOT.glob("skills/*/SKILL.md"))
FILE_MENTION = re.compile(r"(?:references|templates)/[\w-]+\.md")
MAX_DESCRIPTION = 1024  # Claude's limit for a skill description


def front_matter(skill):
    """The name and description at the top of a SKILL.md file."""
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    header = text.split("---\n")[1]
    name = re.search(r"^name:\s*(\S+)", header, re.M).group(1)
    description = header.split("description:", 1)[1].lstrip(" >\n")
    return name, " ".join(description.split())


class SkillTests(unittest.TestCase):
    def test_all_four_guides_are_here(self):
        self.assertEqual(
            [skill.name for skill in SKILLS],
            ["compass", "mini-wealth-manager", "startup-idea-test", "venture-guide"],
        )

    def test_name_matches_folder_and_description_fits(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                name, description = front_matter(skill)
                self.assertEqual(name, skill.name)
                self.assertTrue(0 < len(description) <= MAX_DESCRIPTION, len(description))

    def test_every_mentioned_file_exists(self):
        for skill in SKILLS:
            for page in skill.rglob("*.md"):
                for mention in FILE_MENTION.findall(page.read_text(encoding="utf-8")):
                    with self.subTest(page=str(page.relative_to(ROOT)), mention=mention):
                        self.assertTrue((skill / mention).is_file())

    def test_every_extra_file_is_used(self):
        for skill in SKILLS:
            used = set(FILE_MENTION.findall((skill / "SKILL.md").read_text(encoding="utf-8")))
            files = {str(p.relative_to(skill)) for p in skill.rglob("*.md") if p.name != "SKILL.md"}
            with self.subTest(skill=skill.name):
                self.assertEqual(files - used, set())


class PluginTests(unittest.TestCase):
    def test_plugin_and_marketplace_use_the_same_name(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual([entry["name"] for entry in market["plugins"]], [plugin["name"]])


if __name__ == "__main__":
    unittest.main()
