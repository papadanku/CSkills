---
name: prbf2-draft-update
description: Draft Project Reality BF2 Developer Blogs and technical development updates in BBCode for the RealityMod Development Blogs forum. Use when the user asks to write a dev blog, development update, feature deep-dive, multi-part technical showcase, or behind-the-scenes post for PR:BF2.
---

# prbf2-draft-update

Draft technical Developer Blogs for Project Reality: Battlefield 2 (PR:BF2) in phpBB BBCode for the RealityMod Development Blogs forum.

## When to Use

- Writing a single-part or multi-part Developer Blog post (such as "Part 1/3").
- Turning developer notes, PRs, design docs, or experiments into a community-facing dev blog.
- Showcasing new mechanics, shaders, animations, maps, vehicles, or open-source tooling.

## Directory

- [The BBCode syntax reference](references/bbcode-syntax-reference.md): Load before drafting to verify valid phpBB BBCode tags.
- [The dev blog template](assets/dev-blog-template.md): Load for the BBCode post structure.

## Workflow

1. Gather inputs: topic, audience (players vs. modders), author handle/role, series info, and media placeholders (YouTube embeds, screenshots, diagrams). Ask only for missing core technical details or design rationale.
2. Load [the BBCode syntax reference](references/bbcode-syntax-reference.md) and [the dev blog template](assets/dev-blog-template.md).
3. Draft the post in BBCode:
    - Open with a friendly greeting (`Hello, everyone!` or `Hey everyone,`) and brief context.
    - State the problem or motivation before diving into the implementation.
    - Add an upfront `[b]Acknowledgements[/b]` or `[b]Scope & Caveats[/b]` section when limitations or deferred work exist.
    - Organize technical details into scannable `[b]` or `[size=...][b]` sections connected to gameplay impact, using `[list]` and `[*]`.
    - Place `[img]<URL_OR_PLACEHOLDER>[/img]` and `[youtube]<VIDEO_ID>[/youtube]` tags where media belongs.
    - Close with a brief thank-you and sign-off (`- <Author>` or `- The Project Reality Team`).
4. Verify all tags against [the BBCode syntax reference](references/bbcode-syntax-reference.md) and output the entire post inside a single fenced code block (triple backticks with `bbcode`).

## Gotchas

- Never use raw Markdown (`#`, `**bold**`, `[text](url)`) inside the BBCode block; use `[b]`, `[i]`, `[size]`, `[url=...]`, `[img]`, and `[list]`.
- Avoid vague marketing hype; PR:BF2 readers expect concrete mechanics, trade-offs, and honest caveats.
- Write descriptive media placeholders so contributors know which screenshots or clips to capture.
