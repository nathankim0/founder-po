# AGENTS.md

Instructions for any coding agent (Claude Code, Codex, others) working in this repository. `CLAUDE.md` is a symlink to this file; edit `AGENTS.md` only.

## What this repo is

founder-po is an agent skill that decides what an app product should build and why. It ships as a Claude Code plugin (marketplace), and the `skills/founder-po/` folder can be copied into any agent that reads skills.

```text
skills/founder-po/SKILL.md            always-loaded body (under 200 lines, Korean)
skills/founder-po/references/         on-demand playbooks, conflict rules, operating loop, memory rules, sources
skills/founder-po/templates/          formats for the project's .po/ files and task specs
skills/founder-po/scripts/po_lint.py  size and freshness check for .po/ (standard library only)
tests/                                lint tests and labeled idea pairs for checking the judge role
.claude-plugin/                       plugin and marketplace manifests
ATTRIBUTIONS.md                       credits for the talks and open-source projects studied
```

## Rules for every change

1. **Commit and push after every change.** One logical change per commit. Push to `main` right after committing.
2. **Release only for distribution changes.** Changes under `skills/` or `.claude-plugin/` are distribution changes. For these:
   - bump `version` in `.claude-plugin/plugin.json` and `metadata.version` in `.claude-plugin/marketplace.json` one step: patch for fixes and small tweaks, minor for new features, major for breaking changes
   - move the `Unreleased` notes in `CHANGELOG.md` under the new version
   - commit `Release vX.Y.Z`, push, then tag and release:
     ```bash
     git tag -a vX.Y.Z -m "vX.Y.Z"
     git push origin vX.Y.Z
     gh release create vX.Y.Z --title "vX.Y.Z" --notes-file <notes>
     ```
3. **Docs-only changes do not release.** README, AGENTS.md, images, and typo fixes get no version bump.
4. **Keep READMEs in sync.** `README.md` (English, default), `README.ko.md` (Korean), `README.zh.md` (Simplified Chinese), and `README.es.md` (Spanish) have the same sections in the same order. A change to one goes into all four in the same commit.
5. **Validate before committing** a distribution change: `claude plugin validate .` passes, `python3 -m unittest discover tests` passes, and `python3 skills/founder-po/scripts/po_lint.py <dir>` prints `ok` on a `.po/` made from the templates. When the judge rule in `references/roles.md` changes, give a fresh subagent only that rule and the unlabeled pairs from `tests/idea_pairs.tsv` and `tests/idea_pairs_heldout.tsv`, and check its answers against the labels.
6. **Never commit secrets or private information**: no tokens, employer or internal names, personal emails, or home paths.

## Project rules

- The skill body (`skills/founder-po/`) is written in Korean. Keep it in Korean unless a full translation is planned.
- Keep `SKILL.md` under 200 lines. Move detail into `references/`.
- Every new claim carries a source citation `[videoId@m:ss]`. No uncited claims.
- When two sources disagree, do not delete either side. Add a condition-based rule to `references/conflicts.md`.
- No copying text. Take nothing from repositories without a license.
- The skill depends on no specific tool, agent, or analytics product, and uses no absolute paths.
- Examples are real run output or clearly marked as illustrative.

## Commit messages

Imperative, short subject. Example: `Add stage check before bottleneck diagnosis`.
