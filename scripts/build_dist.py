#!/usr/bin/env python3
"""Build the distributable copies of the Prompt Design Machine.

Outputs (in dist/):
  prompt-design-machine-skill.zip  Claude skill: upload in Claude settings, or unzip into ~/.claude/skills/
  prompt-design-machine-bundle.md  Single file for any AI (ChatGPT, Gemini, Claude Projects, etc.)

Run from anywhere:  python3 scripts/build_dist.py
The build is deterministic, so CI can check that dist/ is up to date.
"""

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SKILL_NAME = "prompt-design-machine"

# Order matters for the bundle: instructions first, reference material after.
CORE_FILES = ["MACHINE.md", "INDEX.md", "guides/prompt-best-practices.md", "templates/prompt-template.md"]
CONTENT_DIRS = ["examples", "glossaries", "prompts"]


def collect():
    files = [ROOT / f for f in CORE_FILES]
    for d in CONTENT_DIRS:
        files += sorted((ROOT / d).rglob("*.md"))
    # Other guides and tool integrations (e.g. guides/design-quality.md, integrations/impeccable.md).
    for d in ("guides", "integrations"):
        files += [f for f in sorted((ROOT / d).rglob("*.md")) if f not in files]
    return files


def build_zip(files):
    out = DIST / f"{SKILL_NAME}-skill.zip"
    fixed_time = (2026, 1, 1, 0, 0, 0)
    entries = [("SKILL.md", ROOT / "skill" / "SKILL.md")]
    entries += [(f.relative_to(ROOT).as_posix(), f) for f in files]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for arc, src in entries:
            info = zipfile.ZipInfo(f"{SKILL_NAME}/{arc}", date_time=fixed_time)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, src.read_bytes())
    return out


def build_bundle(files):
    out = DIST / f"{SKILL_NAME}-bundle.md"
    parts = [
        "# Prompt Design Machine (single-file bundle)\n\n"
        "You have been given the whole Prompt Design Machine repository as one file. "
        "Each repository file appears below after a line of the form `=== FILE: <path> ===`. "
        "When a file links to another path, find it under that heading.\n\n"
        "**Your operating instructions are in `MACHINE.md`, the first file below. Follow them for every request.** "
        "Use `INDEX.md` to find which glossary sections to read.\n"
    ]
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        parts.append(f"\n\n=== FILE: {rel} ===\n\n{f.read_text(encoding='utf-8').strip()}\n")
    out.write_text("".join(parts), encoding="utf-8")
    return out


def main():
    DIST.mkdir(exist_ok=True)
    files = collect()
    for p in (build_zip(files), build_bundle(files)):
        print(f"wrote {p.relative_to(ROOT)} ({p.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
