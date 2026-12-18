---
name: prbf2-draft-changelog
description: Draft structured, versioned Project Reality BF2 changelogs and hotfix notes in BBCode for the RealityMod Changelogs forum. Use when the user asks to write, format, or organize a PR:BF2 changelog, patch notes, hotfix list, or release notes from commit logs or developer notes.
---

# prbf2-draft-changelog

Draft versioned changelogs and hotfix notes for Project Reality: Battlefield 2 (PR:BF2) in phpBB BBCode for the RealityMod Changelogs forum.

## When to Use

- Compiling a full major-version changelog (`PR:BF2 vX.Y.0.0 Changelog`).
- Drafting a hotfix or incremental patch changelog (`PR:BF2 vX.Y.0.1 Changelog`) to prepend to an existing release thread.
- Converting raw Git/SVN commit logs, QA notes, or developer bullet lists into formatted PR:BF2 patch notes.

## Directory

- [The BBCode syntax reference](references/bbcode-syntax-reference.md): Load before drafting to verify valid phpBB BBCode tags.
- [The changelog template](assets/changelog-template.md): Load for the exact BBCode structural layout.

## Workflow

1. Gather inputs: exact 4-part version (`vX.Y.Z.W`), release date (`YYYY/MM/DD`), release type (major or hotfix), and raw change list.
2. Load [the BBCode syntax reference](references/bbcode-syntax-reference.md) and [the changelog template](assets/changelog-template.md).
3. Categorize and normalize entries:
    - Sort into canonical categories (`General`, `COOP`, `Effects`, `Menu`, `Soldiers`, `Statics`, `Sounds`, `Vehicles`, `Weapons`, `Kits`, `Shaders`, `Levels`). Omit empty categories.
    - Start every entry with a capitalized past-tense verb (`Added`, `Updated`, `Improved`, `Fixed`, `Removed`, `Replaced`, `Reduced`, `Increased`, `Reverted`, `Optimized`) and end with a period.
    - Under `Levels:`, put global map additions/removals under `General:`, followed by affected maps in alphabetical order. Prefix layer-specific changes with the layer tag (for example, `AAS16:`, `AAS32 & AAS64:`, `INS64:`, `COOP32:`).
4. Add framing and footer:
    - For `.0.0` major releases, include the brief intro inviting QA Tester applications, an optional `[b]KEY FEATURES:[/b]` block, and the `Support Project Reality!` / `- The Project Reality Team` footer.
    - For hotfixes, output only the `PR:BF2 vX.Y.Z.W Changelog (YYYY/MM/DD)` block without repeating the major-release intro.
5. Output the entire changelog inside a single fenced code block (triple backticks with `bbcode`).

## Gotchas

- Never put raw Markdown inside the BBCode block; use `[b]`, `[url=...]`, `[list]`, and `[*]` per [the BBCode syntax reference](references/bbcode-syntax-reference.md).
- Never invent map names, layer sizes, vehicle variants, or bug fixes not present in the source notes.
- Group multiple changes for the same map layer under that map's subsection rather than scattering them under `General:`.
