#!/usr/bin/env python3
"""Validate the repository's single portable lecture skill (stdlib only)."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skills = root / "plugins/teach/skills"
folders = sorted(p.name for p in skills.iterdir() if p.is_dir())
errors = []
if folders != ["make-lecture-deck"]:
    errors.append(f"Expected exactly one skill, found {folders}")
skill = skills / "make-lecture-deck"
entry = skill / "SKILL.md"
if not entry.is_file():
    errors.append("Missing SKILL.md")
else:
    text = entry.read_text()
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append("Missing frontmatter")
    else:
        fields = {}
        for line in match.group(1).splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                fields[key.strip()] = value.strip()
        if fields.get("name") != skill.name:
            errors.append("Skill name must match folder")
        desc = fields.get("description", "")
        if not desc or len(desc) > 1024:
            errors.append("Skill description missing or too long")
    for ref in re.findall(r"references/[\w-]+\.md", text):
        if not (skill / ref).is_file():
            errors.append(f"Missing reference: {ref}")

readme = (root / "README.md").read_text()
plugin = json.loads((root / "plugins/teach/.claude-plugin/plugin.json").read_text())
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
version = plugin["version"]
if market["plugins"][0]["version"] != version or f"(v{version})" not in readme:
    errors.append("Version mismatch")
if f"## {version}" not in (root / "CHANGELOG.md").read_text():
    errors.append("Missing change log entry")
if "`make-lecture-deck`" not in readme:
    errors.append("README does not list skill")
for error in errors:
    print("ERROR:", error)
if not errors:
    print(f"One skill checked, version {version}")
sys.exit(bool(errors))
