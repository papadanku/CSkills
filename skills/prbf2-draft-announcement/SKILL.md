---
name: prbf2-draft-announcement
description: Draft Project Reality BF2 release announcements, update highlights, and community news posts in BBCode for the RealityMod Announcements & Highlights forum. Use when the user asks to write a game update post, major version release announcement, patch highlights, seasonal update, or community announcement for PR:BF2.
---

# prbf2-draft-announcement

Draft release announcements, update highlights, and community news posts for Project Reality: Battlefield 2 (PR:BF2) in phpBB BBCode for the RealityMod Announcements & Highlights forum.

## When to Use

- Announcing a major version release (`Project Reality: BF2 vX.Y Released!`).
- Drafting a minor patch or seasonal update showcase (`vX.Y.Z - Update Highlights`).
- Writing a community milestone, Q&A, or multi-part pre-release teaser.

## Directory

- [The BBCode syntax reference](references/bbcode-syntax-reference.md): Load before drafting to verify valid phpBB BBCode tags.
- [The major release template](assets/major-release-template.md): Load when drafting a major version release announcement.
- [The update highlights template](assets/update-highlights-template.md): Load when drafting a minor patch or seasonal update highlights post.

## Workflow

1. Choose the post type:
    - **Major Release**: Full post with milestones, trailer, feature spotlights, `KEY FEATURES` list, changelog link, and download/support/server/donation footer.
    - **Update Highlights / Seasonal**: Focused spotlight on new maps, weapons, vehicles, or seasonal changes with standard closing and forum CTA.
2. Gather inputs: version number, release date, headline factions/maps (sizes and gamemodes), notable vehicles/weapons, key fixes or shader/QoL changes, trailer URL, and changelog thread URL. Ask only for missing core facts.
3. Load [the BBCode syntax reference](references/bbcode-syntax-reference.md) and the matching template from `assets/`.
4. Draft in BBCode:
    - Pair new faction, map, or vehicle spotlights with `[img]<SCREENSHOT_URL>[/img]` placeholders.
    - Keep `[b]KEY FEATURES:[/b]` scannable with `[list]` and `[*]` using concise `Added ...` / `Implemented ...` lines.
    - Format links with `[url=<URL>]<Label>[/url]` and headings with `[size=...][b]...[/b][/size]`.
    - End with required resource links and `- The Project Reality Team`.
5. Output the entire announcement inside a single fenced code block (triple backticks with `bbcode`).

## Gotchas

- Never mix raw Markdown syntax inside the BBCode block; use `[b]`, `[i]`, `[size]`, `[url=...]`, `[img]`, `[youtube]`, and `[list]` per [the BBCode syntax reference](references/bbcode-syntax-reference.md).
- Never omit the full Changelog thread link on major release posts.
- Always state in the donation section that contributions cover infrastructure and website costs only, never team member pay.
- Credit contributors by handle with `[R-DEV]`, `[R-CON]`, or `[R-COM]` tags when provided.
