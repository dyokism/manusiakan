#!/usr/bin/env python3
"""Check Manusiakan's package files and extract GitHub Release notes without external dependencies."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SEMVER_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")
SEMVER_TAG_RE = re.compile(r"^v([0-9]+\.[0-9]+\.[0-9]+)$")


def read_package_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        raise SystemExit(f"Cannot read {path.relative_to(ROOT)}: {error}")


def require_match(match: re.Match[str] | None, message: str) -> re.Match[str]:
    if match is None:
        raise SystemExit(message)
    return match


def extract_changelog_section(changelog_text: str, version: str) -> str:
    if not SEMVER_RE.match(version):
        raise SystemExit(f"Invalid three-part version: {version}")

    heading_match = re.search(
        rf"(?m)^##\s+{re.escape(version)}\s*$",
        changelog_text,
    )
    if heading_match is None:
        raise SystemExit(f"Missing CHANGELOG.md section for version {version}")

    rest = changelog_text[heading_match.end() :]
    next_heading = re.search(r"(?m)^##\s+", rest)
    section = rest[: next_heading.start()] if next_heading else rest
    body = section.strip()
    if not body:
        raise SystemExit(f"CHANGELOG.md section for version {version} is empty")
    return body


def list_semver_tags(repo_root: Path = ROOT) -> list[str]:
    result = subprocess.run(
        [
            "git",
            "-C",
            str(repo_root),
            "-c",
            "versionsort.suffix=-",
            "tag",
            "--list",
            "v*",
            "--sort=-v:refname",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(f"Failed to list git tags: {result.stderr.strip()}")
    return [line.strip() for line in result.stdout.splitlines() if SEMVER_TAG_RE.match(line.strip())]


def build_release_notes(tag: str, repo: str, repo_root: Path = ROOT) -> str:
    tag_match = require_match(
        SEMVER_TAG_RE.match(tag),
        f"Tag must match vX.Y.Z format: {tag}",
    )
    version = tag_match.group(1)
    changelog = read_package_file(repo_root / "CHANGELOG.md")
    body = extract_changelog_section(changelog, version)

    tags = list_semver_tags(repo_root)
    if tag not in tags:
        raise SystemExit(f"Git tag {tag} not found in repository")

    idx = tags.index(tag)
    if idx + 1 < len(tags):
        prev_tag = tags[idx + 1]
        compare_line = f"**Full Changelog**: https://github.com/{repo}/compare/{prev_tag}...{tag}"
    else:
        compare_line = f"**Full Changelog**: https://github.com/{repo}/commits/{tag}"

    return f"{body}\n\n{compare_line}\n"


def validate_package(check_tag: str | None = None, repo_root: Path = ROOT) -> tuple[str, int]:
    skill_path = repo_root / "SKILL.md"
    skill = read_package_file(skill_path)
    readme = read_package_file(repo_root / "README.md")
    changelog = read_package_file(repo_root / "CHANGELOG.md")

    try:
        plugin = json.loads(read_package_file(repo_root / ".claude-plugin" / "plugin.json"))
    except json.JSONDecodeError as error:
        raise SystemExit(f"Fix the JSON in .claude-plugin/plugin.json: {error}")

    yaml_metadata = require_match(
        re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL),
        "SKILL.md must begin with YAML metadata",
    ).group(1)

    for unsupported_field in ("version:", "compatibility:", "allowed-tools:"):
        if re.search(rf"(?m)^{re.escape(unsupported_field)}", yaml_metadata):
            raise SystemExit(f"Remove unsupported YAML field: {unsupported_field[:-1]}")

    skill_name = require_match(
        re.search(r"(?m)^name:\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*$", yaml_metadata),
        "Use a lowercase kebab-case skill name in SKILL.md",
    ).group(1)
    if skill_name != plugin.get("name"):
        raise SystemExit(
            f"Keep SKILL.md name ({skill_name}) aligned with plugin.json ({plugin.get('name')})"
        )

    skill_version = require_match(
        re.search(
            r'(?m)^\s+version:\s*["\']?([0-9]+\.[0-9]+\.[0-9]+)["\']?\s*$',
            yaml_metadata,
        ),
        "Add metadata.version to SKILL.md as a three-part version",
    ).group(1)
    changelog_version = require_match(
        re.search(r"(?m)^##\s+([0-9]+\.[0-9]+\.[0-9]+)\s*$", changelog),
        "Add a version heading to CHANGELOG.md",
    ).group(1)

    package_versions = {
        skill_version,
        changelog_version,
        str(plugin.get("version", "")),
    }
    if len(package_versions) != 1:
        raise SystemExit(
            f"Use one package version in all files: {sorted(package_versions)}"
        )

    extract_changelog_section(changelog, skill_version)

    if check_tag is not None:
        tag_match = require_match(
            SEMVER_TAG_RE.match(check_tag),
            f"Tag must match vX.Y.Z format: {check_tag}",
        )
        if tag_match.group(1) != skill_version:
            raise SystemExit(
                f"Tag {check_tag} does not match package version {skill_version}"
            )

    for asset_path in re.findall(r'src="(assets/[^"]+)"', readme):
        if not (repo_root / asset_path).is_file():
            raise SystemExit(f"Missing README asset: {asset_path}")

    skill_files = {path.relative_to(repo_root) for path in repo_root.rglob("SKILL.md")}
    if skill_path.is_symlink() or skill_files != {Path("SKILL.md")}:
        raise SystemExit("Keep one regular SKILL.md at the repo root")
    if plugin.get("skills") != ["./"]:
        raise SystemExit("Point the Claude plugin skill loader at the repo root")

    skill_description = " ".join(
        require_match(
            re.search(
                r"(?m)^description: (?:\||>-?)\n((?:  .*\n)+)",
                yaml_metadata + "\n",
            ),
            "Write the SKILL.md description as an indented block",
        )
        .group(1)
        .split()
    )
    marketplace = json.loads(
        read_package_file(repo_root / ".claude-plugin" / "marketplace.json")
    )
    package_descriptions = {
        str(plugin.get("description", "")),
        *(str(entry.get("description", "")) for entry in marketplace.get("plugins", [])),
    }
    if len(package_descriptions) != 1 or not skill_description.startswith(
        next(iter(package_descriptions))
    ):
        raise SystemExit(
            "Use the first sentence of the SKILL.md description in every plugin manifest: "
            f"{sorted(package_descriptions)}"
        )

    # Every word of SKILL.md is read on each use, so the budget is in words.
    skill_words = len(skill.split())
    if skill_words > 5500:
        raise SystemExit(f"Keep SKILL.md at 5,500 words or fewer; it has {skill_words}")

    return skill_version, skill_words


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Validate Manusiakan package files or extract release notes from CHANGELOG.md."
    )
    parser.add_argument(
        "--check-tag",
        metavar="TAG",
        help="Validate package files and assert TAG (vX.Y.Z) matches package version.",
    )
    parser.add_argument(
        "--release-notes",
        metavar="TAG",
        help="Print formatted GitHub Release notes for TAG (vX.Y.Z) from CHANGELOG.md to stdout.",
    )
    parser.add_argument(
        "--repo",
        default=os.environ.get("GITHUB_REPOSITORY", "dyokism/manusiakan"),
        help="GitHub owner/repo used for the Full Changelog compare link.",
    )
    args = parser.parse_args(argv)

    if args.release_notes:
        print(build_release_notes(args.release_notes, args.repo), end="")
        return

    skill_version, skill_words = validate_package(check_tag=args.check_tag)
    print(f"Manusiakan package v{skill_version} is valid ({skill_words} words)")


if __name__ == "__main__":
    main()
