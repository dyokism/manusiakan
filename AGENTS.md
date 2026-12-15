# AGENTS.md

Guidance for AI coding agents and contributors working in **Manusiakan**.

Manusiakan is a standalone Markdown agent skill for removing synthetic AI patterns from Indonesian prose. There is no build step; `SKILL.md` at the repository root is the single source of truth loaded by agents.

## Validation Commands

Run this check after every edit before finishing:

```bash
python3 scripts/validate-package.py
```

Expected output: `Manusiakan package vX.Y.Z is valid (... words)`.

## Repository Map

- `SKILL.md`: Prompt rules, YAML frontmatter, 3-pass workflow (Audit, Refactor, Finalize), and Indonesian translationese table.
- `README.md`: Public documentation in Indonesian, Before/After examples, and platform install guides.
- `CHANGELOG.md`: Release history, newest version at the top (`## X.Y.Z`).
- `.claude-plugin/plugin.json`: Claude Code plugin manifest pointing to `./`.
- `.claude-plugin/marketplace.json`: Plugin marketplace manifest for `/plugin marketplace add`.
- `assets/banner.svg`: README header banner.
- `scripts/validate-package.py`: Zero-dependency validator for version sync, YAML frontmatter, kebab-case naming, local README assets, and word budget.
- `.github/workflows/validate.yml`: CI checks on pull requests and pushes to `main`.
- `.github/workflows/release.yml`: Packages `SKILL.md` and `manusiakan.zip` on version tags.

## Invariants

1. **Version Sync**: Keep 3-part SemVer (`X.Y.Z`) identical across:
   - `SKILL.md` (`metadata.version`)
   - `CHANGELOG.md` (top `## X.Y.Z` heading)
   - `.claude-plugin/plugin.json` (`"version"`)
   - `README.md` (version badge)
2. **Description Sync**: The first sentence of `description` in `SKILL.md` must exactly match `description` in `.claude-plugin/plugin.json` and the plugin entry in `.claude-plugin/marketplace.json`.
3. **Word Budget**: `SKILL.md` is loaded into model context on every invocation. Keep it under **5,500 words**.
4. **Skill Name**: Keep `name` in `SKILL.md` lowercase kebab-case and identical to `"name"` in `.claude-plugin/plugin.json`.
5. **Language & Fact Preservation**: Write `SKILL.md` and `README.md` in direct, natural Indonesian (EYD V) without bureaucratic phrasing or translationese. Never weaken rules that preserve facts, numbers, dates, quotes, or technical markup.

## Agent Boundaries

- **Always**:
  - Run `python3 scripts/validate-package.py` after edits and confirm it exits `0`.
  - Keep `SKILL.md` vendor-neutral so it works across Gemini Web, Claude.ai, ChatGPT, Claude Code, Google Antigravity, Cursor, Codex, and OpenCode.
- **Ask First**:
  - Before bumping the package version, altering the 3-pass workflow structure in `SKILL.md`, or adding new files to the repository.
- **Never**:
  - Add runtime scripts, network calls, or external dependencies to `SKILL.md`.
  - Commit directly to `main`, push branches or git tags, or trigger releases. Version tagging and publishing are maintainer-only actions.
