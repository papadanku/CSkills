---
name: prbf2-manage-brand
description: Audit, review, and apply Project Reality brand guidelines across software GUIs, UI themes, desktop launchers, web documentation, promotional images, screenshots, and videos. Use when the user asks to review an app interface or promotional media for Project Reality brand compliance, check colors/fonts/logos against Project Reality standards, or restyle/theme software UIs (CSS, Tailwind, Qt, Electron, React, Sphinx, HonKit, etc.) using Project Reality's official visual identity.
---

# prbf2-manage-brand

Audit and apply the official Project Reality visual identity across desktop software, web documentation, and promotional media, grounded in the developer branding guidelines (`https://forum.realitymod.org/viewtopic.php?t=156071`) and official properties (`https://www.realitymod.org/`, `https://www.realitymod.org/manual/en/`, `https://realitymod.gitlab.io/public/RealityDocs/`).

## When to Use

- Auditing desktop apps (launchers, options dialogs, overlays) and web apps/docs for brand compliance.
- Reviewing promotional images, screenshots, thumbnails, trailers, and videos for watermark, typography, logo, and color compliance.
- Theming software UIs (CSS, Tailwind, Qt, Electron, React, Sphinx, HonKit) with Project Reality's dark-first palette.

## Brand Tokens

### Typography

- **Primary display**: `Bebas Neue` (`https://fonts.google.com/specimen/Bebas+Neue`) for launcher menus (`PLAY`, `MANUAL`, `OPTIONS`), promotional titles, watermarks, and uppercase display headers.
- **Alternative / multilingual**: `League Gothic` (`https://fonts.google.com/specimen/League+Gothic`) whenever lowercase letters or extended diacritics are required.
- **Body and code**: Clean neutral sans-serif for labels, navigation, and long-form prose; monospace for file paths, code pills, and keyboard shortcuts.

### Surfaces and Accents

- **Reality Gray**: `#171717` -- primary dark background for web pages, HonKit manual, and screenshot watermarks.
- **Deep Doc Canvas**: `#111113` (with `#1E1F24` top nav/cards) -- dense technical docs (RealityDocs).
- **Desktop Dialog Surfaces**: `#111111` titlebar, `#222222` outer frame, `#333333` inner tabbed panel, `1px` `#555555` borders.
- **Reality White**: `#FFFFFF` -- headings, primary text, watermark lettering, high-contrast desktop controls.
- **Reality Blue**: `#3DA0EC` -- primary brand accent, links, header titles, callouts.
- **Action / Active Blue**: `#2A90C3` to `#206694` (and `#2D789F` active sidebar pills) -- primary action buttons and active navigation.
- **Inline Code Pill (Dark Docs)**: `#102746` background tint.

### Team Role Colors

Use strictly for role badges, contributor tags, author labels, and credits:

- Lead Developer Blue: `#206694` (`--pr-role-lead-dev`)
- Developer Blue: `#3498DB` (`--pr-role-dev`)
- Retired Cyan: `#11806A` (`--pr-role-retired`)
- Tech Support Orange: `#A84300` (`--pr-role-support`)
- Contributor Violet: `#9B59B6` (`--pr-role-contributor`)
- Tester Orange: `#A08536` (`--pr-role-tester`)
- Community Green: `#1F8B4C` (`--pr-role-community`)

### Logo and Iconography

- Use `Project_Reality_logo_256.png` or the metallic PR dog-tag/shield icon for desktop titlebars.
- Preserve aspect ratio without stretching, skewing, or recoloring.
- Place over `#171717`, `#111111`, or clean dark/neutral areas with clear padding.

## Workflows

### 1. Auditing Software GUIs (Desktop and Web)

1. Check surface hierarchy (`#171717` web or `#111113`/`#1E1F24` docs; `#111111`/`#222222`/`#333333` desktop dialogs).
2. Check primary buttons and active nav items (`#3DA0EC` or `#2A90C3`--`#2D789F`) and desktop control contrast.
3. For launcher key-art screens, check right-aligned `Bebas Neue` uppercase menu items (`PLAY` emphasized), top-left dark square social buttons, bottom-left news ticker, and unescaped HTML entities (such as `&amp;`).
4. Check role colors and typography contrast.
5. Report findings in a table with columns: `Component`, `Current Value`, `Guideline`, `Severity`, and `Recommended Fix`.

### 2. Auditing Visual Media

1. Check watermarks, title cards, lower-thirds, and description bars against `#171717`, `#FFFFFF`, and `#3DA0EC`.
2. Verify `Bebas Neue` for uppercase titles/watermarks and `League Gothic` for lowercase/extended character sets.
3. Confirm logo is uncropped, undistorted, and legible, and that on-screen role credits match the Team Role Colors.
4. Confirm tone matches Project Reality's tactical aesthetic rather than neon-arcade styling.

### 3. Applying a GUI Theme

1. Locate the styling layer (CSS custom properties, Tailwind config, SCSS, Qt QSS, GTK CSS, Sphinx/HonKit CSS, React theme, or ImGui palette).
2. Map all core surface, text, accent, and action tokens above.
3. Expose all seven `--pr-role-*` tokens for staff/community badges.
4. Configure `Bebas Neue` (and `League Gothic` if needed), neutral sans-serif body font, and monospace code font.
5. Run the UI build/check and confirm no broken font imports, unescaped entities, or low-contrast pairs remain.

## Gotchas

- `Bebas Neue` lacks lowercase letters and extended diacritics; switch to `League Gothic` rather than forcing faux-lowercase.
- Do not apply `Bebas Neue` or `League Gothic` to long-form prose or dense settings forms.
- Do not confuse role blues (`#3498DB`, `#206694`) with Reality Blue (`#3DA0EC`) or active button blues (`#2A90C3`--`#2D789F`).
- Dark role colors (`#11806A`, `#206694`, `#A84300`) lose legibility as thin text on `#171717`; use solid pills with `#FFFFFF` text.
- Decode HTML entities (such as `&amp;`) in RSS/blog-fed news tickers.
