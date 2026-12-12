"""Every SKILL.md must load in Codex and the Agent Skills standard, not just Claude Code.
Codex silently skips a skill whose description is over 1024 characters (v0.7.0 shipped 1118).
Run: py tools/test_skill_frontmatter.py"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bad = []
files = sorted(ROOT.glob("skills/*/SKILL.md")) + sorted(ROOT.glob("directory/*/skills/*/SKILL.md"))
for f in files:
    t = f.read_text(encoding="utf-8").replace("\r\n", "\n")
    fm = re.match(r"---\n(.*?)\n---\n", t, re.S)
    if not fm:
        bad.append(f"{f}: no frontmatter"); continue
    name = re.search(r"(?m)^name:\s*(.+)$", fm.group(1))
    desc = re.search(r"(?m)^description:\s*(.+)$", fm.group(1))
    if not name or name.group(1).strip() != f.parent.name or len(name.group(1).strip()) > 64:
        bad.append(f"{f}: name missing, over 64 chars, or not the folder name")
    if not desc or len(desc.group(1).strip()) > 1024:
        bad.append(f"{f}: description missing or {len(desc.group(1).strip()) if desc else 0} chars (max 1024)")
assert files, "no SKILL.md found"
print("\n".join(bad) or f"ok: {len(files)} skills")
sys.exit(1 if bad else 0)
