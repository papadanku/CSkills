---
name: youtube-create-project
description: Drafts boilerplate YouTube video scripts and upload metadata (title, playlist, tags, category, game, description, timestamps, source credits, and hashtags) from user prompts using channel templates. Use when drafting a YouTube script, description, tags, or upload details for generic videos, Project Reality (devblogs, gameplay, media), or ReShade devlogs.
---

# YouTube Script & Upload Details Drafter

Draft ready-to-edit YouTube boilerplate scripts and upload metadata directly in chat (or as Markdown when requested) using the matching template from `assets/`.

## When to Use

- Drafting a boilerplate YouTube video script with timed sections (Introduction, Problem, Solution, Conclusion).
- Drafting YouTube upload details (title, playlist, tags, category, game, description, chapters, credits, tools, notes, and hashtags).
- Generating metadata for a generic video, Project Reality devlog/gameplay/media video, or ReShade devlog.

## Directory

Load only the template(s) needed for the user's request:

- [The boilerplate script template](assets/script-template.md) -- load when drafting a video script outline or timed script boilerplate.
- [The generic upload template](assets/upload-generic.md) -- default upload metadata template when no series is specified.
- [The Project Reality devblogs upload template](assets/upload-project-reality-devblogs.md) -- load for Project Reality devlog videos.
- [The Project Reality gameplay upload template](assets/upload-project-reality-gameplay.md) -- load for Project Reality gameplay videos (includes Session Information fields).
- [The Project Reality media upload template](assets/upload-project-reality-media.md) -- load for Project Reality media or showcase videos.
- [The ReShade devlogs upload template](assets/upload-reshade-devlogs.md) -- load for ReShade / CShade shader devlog videos.

## Workflow

1. Determine which deliverable(s) the user requested: script, upload details, or both.
2. Select the matching upload template from `## Directory` (default to [the generic upload template](assets/upload-generic.md) if the series is unspecified).
3. Draft the boilerplate by replacing placeholder text (such as `Lorem ipsum...`, `Video Name`, `Event 1`, `Link 1 Name`, and `Tool 1`) with facts from the user's prompt.
4. Keep unused optional sections clearly marked or omit them cleanly if the user says they do not apply (for example, omit `Products in This Video` or empty source lists when not needed).
5. Run the validation checklist before presenting the draft.

## Rules

- **Preserve series defaults**: Keep the template's default playlist, category, game, base tags, official project links (Project Reality or CShade), standard tool list, and disclaimer unless the user overrides them.
- **No fabricated details**: Do not invent URLs, music/video/image credits, session info (version, map, gamemode, server), or timestamps not provided by the user; leave clear placeholders for missing details.
- **Adapt script sections**: Keep the timed heading structure from `assets/script-template.md` as the default, adjusting section titles and duration estimates to match the user's topic and target length.
- **Output format**: Deliver the YouTube description inside a fenced code block so it is ready to copy-paste into YouTube Studio.

## Gotchas

- `assets/upload-project-reality-devblogs.md` intentionally omits `Sony a6000 with Viltrox AF 25mm F1.7 Air` from the tools list, while the other four upload templates include it--preserve each template's tool list as written.
- `assets/upload-project-reality-gameplay.md` includes a `Session Information` block (Version, Map, Gamemode, Server Name); keep those fields intact for gameplay videos.
- Never leave `Lorem ipsum` or `Rhoncus urna...` filler text in a finished draft.

## Validation

- [ ] Loaded only the matching template(s) from `assets/`.
- [ ] All `Lorem ipsum` and placeholder filler text replaced with prompt-grounded content (or explicit bracketed placeholders where details were missing).
- [ ] Series metadata (playlist, category, game, official links, hashtags) matches the selected template unless overridden.
- [ ] Description is wrapped in a copy-pasteable fenced block.
- [ ] Zero fabricated URLs, credits, or session details included.
