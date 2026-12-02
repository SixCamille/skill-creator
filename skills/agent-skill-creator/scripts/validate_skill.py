#!/usr/bin/env python3
"""Validate the portable structure and discoverability of an Agent Skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote


NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
TOP_LEVEL_RE = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):(?:\s*(.*))?$", re.MULTILINE)
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME)\b|\[TODO[^\]]*\]", re.IGNORECASE)
RESOURCE_DIRS = {"references", "scripts", "assets"}


def scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter delimited by ---")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter has no closing --- delimiter")
    raw = text[4:end]
    values = {match.group(1): scalar(match.group(2) or "") for match in TOP_LEVEL_RE.finditer(raw)}
    return values, text[end + 5 :]


def iter_skill_files(root: Path):
    for path in root.rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            yield path


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_skill.py PATH_TO_SKILL", file=sys.stderr)
        return 2

    root = Path(sys.argv[1]).expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []
    skill_file = root / "SKILL.md"

    if not root.is_dir():
        print(f"ERROR: skill directory does not exist: {root}", file=sys.stderr)
        return 1
    if not skill_file.is_file():
        print(f"ERROR: missing {skill_file}", file=sys.stderr)
        return 1

    try:
        text = skill_file.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("ERROR: SKILL.md must be UTF-8", file=sys.stderr)
        return 1

    try:
        metadata, body = parse_frontmatter(text)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    name = metadata.get("name", "")
    description = metadata.get("description", "")
    compatibility = metadata.get("compatibility", "")

    if not name:
        errors.append("frontmatter requires a non-empty name")
    elif len(name) > 64 or not NAME_RE.fullmatch(name):
        errors.append("name must be <=64 characters using lowercase letters, digits, and single hyphens")
    if name and root.name != name:
        errors.append(f"directory name {root.name!r} does not match skill name {name!r}")
    if not description:
        errors.append("frontmatter requires a non-empty description")
    elif len(description) > 1024:
        errors.append("description exceeds 1024 characters")
    if compatibility and len(compatibility) > 500:
        errors.append("compatibility exceeds 500 characters")
    if "allowed-tools" in metadata:
        warnings.append("allowed-tools is experimental; confirm that every pre-approved tool is necessary")
    if PLACEHOLDER_RE.search(text):
        errors.append("SKILL.md contains an unfinished placeholder")
    if not body.strip():
        errors.append("SKILL.md has no instruction body")

    line_count = text.count("\n") + 1
    if line_count > 500:
        warnings.append(f"SKILL.md has {line_count} lines; the specification recommends fewer than 500")
    if len(text) / 4 > 5000:
        warnings.append("SKILL.md is roughly above the recommended 5,000-token instruction budget")

    markdown_files = [path for path in iter_skill_files(root) if path.suffix.lower() == ".md"]
    corpus_parts: list[str] = []
    for markdown in markdown_files:
        try:
            content = markdown.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"Markdown file is not UTF-8: {markdown.relative_to(root)}")
            continue
        corpus_parts.append(content)
        for target in LINK_RE.findall(content):
            target = target.split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (markdown.parent / unquote(target)).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                errors.append(f"link escapes the skill directory: {markdown.relative_to(root)} -> {target}")
                continue
            if not resolved.exists():
                errors.append(f"broken relative link: {markdown.relative_to(root)} -> {target}")

    corpus = "\n".join(corpus_parts)
    for resource in iter_skill_files(root):
        relative = resource.relative_to(root)
        if not relative.parts or relative.parts[0] not in RESOURCE_DIRS:
            continue
        relative_posix = relative.as_posix()
        if relative_posix not in corpus and str(relative) not in corpus:
            warnings.append(f"resource may be orphaned (not referenced by Markdown): {relative_posix}")

    openai_yaml = root / "agents" / "openai.yaml"
    if openai_yaml.is_file():
        try:
            ui_text = openai_yaml.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append("agents/openai.yaml must be UTF-8")
        else:
            if name and f"${name}" not in ui_text:
                warnings.append("agents/openai.yaml default_prompt should explicitly mention the skill name")

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARNING: {message}")

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"OK: {root} ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
