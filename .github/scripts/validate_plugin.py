#!/usr/bin/env python3
"""Stdlib-only validator for Claude/Antigravity plugin manifests, skills, and links."""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.DOTALL)
FENCED_BLOCK_RE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKILL_NAME_RE = re.compile(r"^[a-z0-9-]+$")
IGNORED_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Extract top-level YAML-like scalar keys from Markdown frontmatter."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0].isspace():
            continue
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        fields[key.strip()] = val.strip().strip('"').strip("'")
    return fields


def validate_json_manifests(repo_root: Path) -> tuple[int, list[str]]:
    """Validate all plugin.json and marketplace.json files in the repository."""
    errors: list[str] = []
    checked = 0
    for filename in ("plugin.json", "marketplace.json"):
        for path in sorted(repo_root.rglob(filename)):
            if ".git" in path.parts:
                continue
            checked += 1
            rel = path.relative_to(repo_root).as_posix()
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"Invalid JSON in {rel}: {exc}")
                continue
            if not isinstance(data, dict):
                errors.append(f"{rel}: root JSON value must be an object")
                continue
            if not str(data.get("name", "")).strip():
                errors.append(f"{rel}: missing or empty 'name'")
            if filename == "marketplace.json":
                plugins = data.get("plugins")
                if not isinstance(plugins, list) or not plugins:
                    errors.append(f"{rel}: 'plugins' must be a non-empty list")
                    continue
                for idx, entry in enumerate(plugins):
                    if not isinstance(entry, dict):
                        errors.append(f"{rel}: plugins[{idx}] must be an object")
                        continue
                    src = entry.get("source")
                    if isinstance(src, str) and src.startswith("."):
                        resolved = (path.parent.parent / src).resolve()
                        if not resolved.exists():
                            resolved_root = (repo_root / src).resolve()
                            if not resolved_root.exists():
                                errors.append(
                                    f"{rel}: plugins[{idx}].source '{src}' does not exist"
                                )
    if checked == 0:
        errors.append("No plugin.json or marketplace.json files found")
    return checked, errors


def validate_skills(repo_root: Path) -> tuple[int, list[str]]:
    """Validate SKILL.md frontmatter (name and description)."""
    errors: list[str] = []
    checked = 0
    for path in sorted(repo_root.rglob("SKILL.md")):
        if ".git" in path.parts or "evals" in path.parts:
            continue
        checked += 1
        rel = path.relative_to(repo_root).as_posix()
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm is None:
            errors.append(f"{rel}: missing YAML frontmatter delimited by '---'")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name or not SKILL_NAME_RE.fullmatch(name):
            errors.append(
                f"{rel}: frontmatter 'name' must be non-empty lowercase kebab-case (got {name!r})"
            )
        if not desc:
            errors.append(f"{rel}: frontmatter 'description' must be non-empty")
    if checked == 0:
        errors.append("No SKILL.md files found")
    return checked, errors


def validate_plugin_links(repo_root: Path) -> tuple[int, list[str]]:
    """Verify all relative markdown links inside plugins/ resolve to existing files."""
    plugins_dir = repo_root / "plugins"
    if not plugins_dir.is_dir():
        return 0, ["Missing plugins/ directory"]

    errors: list[str] = []
    checked = 0
    for md_path in sorted(plugins_dir.rglob("*.md")):
        rel = md_path.relative_to(repo_root).as_posix()
        text = FENCED_BLOCK_RE.sub("", md_path.read_text(encoding="utf-8"))
        for raw_target in MD_LINK_RE.findall(text):
            target = raw_target.strip().strip("<>")
            if not target or target.startswith("#") or target.startswith(IGNORED_SCHEMES):
                continue
            target_no_frag = target.split("#", 1)[0].split("?", 1)[0].strip()
            if not target_no_frag:
                continue
            checked += 1
            resolved = (md_path.parent / target_no_frag).resolve()
            try:
                resolved.relative_to(repo_root.resolve())
            except ValueError:
                errors.append(f"{rel}: relative link '{raw_target}' escapes repository root")
                continue
            if not resolved.exists():
                errors.append(f"{rel}: broken relative link '{raw_target}'")
    return checked, errors


def main() -> int:
    repo_root = Path(os.environ.get("GITHUB_WORKSPACE") or ".").resolve()
    json_count, json_errs = validate_json_manifests(repo_root)
    skill_count, skill_errs = validate_skills(repo_root)
    link_count, link_errs = validate_plugin_links(repo_root)

    all_errors = json_errs + skill_errs + link_errs
    if all_errors:
        print("PLUGIN VALIDATION FAILED:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"Plugin validation PASSED "
        f"({json_count} manifests, {skill_count} SKILL.md files, {link_count} relative links)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
