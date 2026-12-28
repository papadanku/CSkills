---
name: pr-draft-post
description: Draft Project Reality BF2 forum posts in phpBB BBCode: release announcements, update highlights, versioned changelogs/hotfixes, and technical Developer Blogs. Use when writing PR:BF2 community posts or patch notes.
---

# Project Reality: BF2 Forum Post Drafter (`pr-draft-post`)

Draft release announcements, update highlights, versioned changelogs/hotfix notes, and technical Developer Blogs for Project Reality: Battlefield 2 (PR:BF2) in phpBB BBCode.

## Template Router

Always load [the BBCode syntax reference](./references/bbcode-syntax-reference.md) before drafting to verify valid phpBB BBCode tags, then select the matching template:

| Post Type | Target Forum | Template |
| :--- | :--- | :--- |
| Major release (`vX.Y Released!`) | Announcements & Highlights | [major-release-template.md](./assets/major-release-template.md) |
| Minor patch / seasonal update / teaser | Announcements & Highlights | [update-highlights-template.md](./assets/update-highlights-template.md) |
| Versioned changelog or hotfix (`vX.Y.0.Z`) | Changelogs | [changelog-template.md](./assets/changelog-template.md) |
| Developer Blog / technical deep-dive | Development Blogs | [dev-blog-template.md](./assets/dev-blog-template.md) |

## Workflow

1. Identify the post type from the table above and load its template plus `references/bbcode-syntax-reference.md`.
2. For changelogs, group raw Git/SVN commit logs, QA notes, or developer bullets into clear categorized PR:BF2 patch notes (prepending hotfixes to existing release threads when applicable).
3. For Developer Blogs, support single-part or multi-part showcases (e.g., "Part 1/3") turning PRs, design docs, or experiments into community-facing technical posts.
4. Double-check all BBCode tags are properly balanced and closed before finalizing.
