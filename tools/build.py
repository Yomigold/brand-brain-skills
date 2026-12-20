#!/usr/bin/env python3
"""Validate every skill in skills/ and package each one as dist/<name>.skill (a zip) for upload.

Usage:
    python3 tools/build.py            # validate + package
    python3 tools/build.py --check    # validate only (used in CI)
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SECRET_RE = re.compile(r"(\b\d{1,3}(\.\d{1,3}){3}\b|sk_live_|ghp_[A-Za-z0-9]{20,}|BEGIN [A-Z ]*PRIVATE KEY)")


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with '---' frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter is not closed with '---'")
    data = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"bad frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def validate(skill_dir: Path) -> list[str]:
    errors = []
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]
    text = md.read_text(encoding="utf-8")
    try:
        fm = parse_frontmatter(text)
    except ValueError as e:
        return [f"{skill_dir.name}: {e}"]
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{skill_dir.name}: name must be kebab-case, max 64 chars (got {name!r})")
    if name != skill_dir.name:
        errors.append(f"{skill_dir.name}: name {name!r} must match folder name")
    if any(w in name for w in ("claude", "anthropic")):
        errors.append(f"{skill_dir.name}: name must not contain 'claude' or 'anthropic'")
    if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
        errors.append(f"{skill_dir.name}: description required, max 1024 chars, no angle brackets")
    if len(text.splitlines()) > 500:
        errors.append(f"{skill_dir.name}: SKILL.md should stay under 500 lines")
    for f in skill_dir.rglob("*"):
        if f.is_file() and f.suffix in {".md", ".py", ".html", ".txt", ".json"}:
            m = SECRET_RE.search(f.read_text(encoding="utf-8", errors="ignore"))
            if m:
                errors.append(f"{f.relative_to(ROOT)}: looks like a secret or server IP ({m.group(0)!r})")
    return errors


def package(skill_dir: Path) -> Path:
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{skill_dir.name}.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill_dir.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, Path(skill_dir.name) / f.relative_to(skill_dir))
    return out


def main() -> int:
    check_only = "--check" in sys.argv
    dirs = sorted(d for d in SKILLS.iterdir() if d.is_dir())
    if not dirs:
        print("No skills found", file=sys.stderr)
        return 1
    errors = [e for d in dirs for e in validate(d)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"OK: {len(dirs)} skills valid ({', '.join(d.name for d in dirs)})")
    if not check_only:
        for d in dirs:
            print(f"packaged {package(d).relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
