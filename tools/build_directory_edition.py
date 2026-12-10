"""Build the Claude directory edition into directory/small-business-advisor-kit/.

The live marketplace plugin (repo root, name sbdc-toolkit) keeps every file.
The directory accepts only Markdown, text, JSON, YAML and images from
unverified organizations, so this copies skills/ minus everything else.
Run after any skill change:  py tools/build_directory_edition.py
"""
import json, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "directory" / "small-business-advisor-kit"
OK = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp"}
TEXT = {".md", ".txt", ".json", ".yaml", ".yml"}
# ponytail: sbdc-workshops is Brandon-specific (his Chrome, forms, handoff log) and is mostly scripts.
SKIP_SKILLS = {"sbdc-workshops"}
MAX_TEXT = 256 * 1024
# ponytail: (c) 2007 Corporate Turnaround, all rights reserved; keep third-party copyrighted text out of the public listing.
SKIP_FILES = {"mdsbdc-debt-helper/references/restructuring-debt-guide.md"}

src = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))

if OUT.exists():
    shutil.rmtree(OUT)
skills = sorted(d.name for d in (ROOT / "skills").iterdir() if d.is_dir() and d.name not in SKIP_SKILLS)
problems = []
for name in skills:
    for f in (ROOT / "skills" / name).rglob("*"):
        if not f.is_file() or f.suffix.lower() not in OK or f.relative_to(ROOT / "skills").as_posix() in SKIP_FILES:
            continue
        if f.suffix.lower() in TEXT:
            b = f.read_bytes()
            if b"\x00" in b or len(b) > MAX_TEXT:
                problems.append(f"{f.relative_to(ROOT)}: NUL byte or over 256 KB")
                continue
            b.decode("utf-8")  # raises on non-UTF-8, which the directory refuses
        dest = OUT / "skills" / f.relative_to(ROOT / "skills")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, dest)

(OUT / ".claude-plugin").mkdir(parents=True)
shutil.copyfile(ROOT / ".claude-plugin" / "icon.png", OUT / ".claude-plugin" / "icon.png")
plugin = {
    "name": "small-business-advisor-kit",
    "description": f"Small business advisor kit: {len(skills)} skills for client follow-up emails, meeting notes, SOPs, re-engagement, underwriting and capital coaching, debt workouts, grants, business model canvas, TAM-SAM-SOM, marketing plans, government proposals, success stories, referrals, and training newsletters.",
    "version": src["version"],
    "author": src["author"],
    "icon": "./.claude-plugin/icon.png",
}
(OUT / ".claude-plugin" / "plugin.json").write_text(json.dumps(plugin, indent=2) + "\n", encoding="utf-8", newline="\n")
(OUT / "README.md").write_text(
    f"# Small Business Advisor Kit\n\n{len(skills)} skills for small business advisors: client follow-up, meeting notes, SOPs, "
    "capital and debt coaching, grants, market sizing, marketing plans, proposals, success stories and referrals.\n\n"
    "Built from the Maryland SBDC AI Co-Working team's toolkit (https://github.com/bwfnx/sbdc-toolkit). "
    "This edition holds Markdown and images only.\n\n## Skills\n\n" + "".join(f"- `{s}`\n" for s in skills),
    encoding="utf-8", newline="\n")

files = [f for f in OUT.rglob("*") if f.is_file()]
print(f"{len(skills)} skills, {len(files)} files -> {OUT.relative_to(ROOT)}")
assert len(files) <= 512, "directory limit is 512 files"
if problems:
    sys.exit("Refused files left out, fix them in skills/:\n  " + "\n  ".join(problems))
