---
name: prbf2-code-webapp
description: Build clean, dependency-conservative HTML, CSS, and vanilla JavaScript web applications and developer tools for Project Reality (PR) development, styled with Project Reality brand guidelines and compliant with Google's HTML/CSS style guide. Use when the user asks to build a PR web tool, calculator, `.con`/`.desc` generator, map/kit viewer, server utility, or dashboard in HTML/CSS/JS.
license: Apache-2.0 (Code Snippets)
---

# HTML/CSS Web App Expert Assistant (`prbf2-code-webapp`)

This skill provides comprehensive guidance for building, refactoring, and auditing dependency-conservative HTML, CSS, and vanilla JavaScript developer tools for Project Reality (PR:BF2). It pairs Project Reality branding and core web standards with focused, single-level code-snippet reference guides labeled inline with `Recommended` and `Not recommended` comments so only the relevant examples are loaded into context.

## Core Capabilities

- **PR Web Utility Drafting**:
    - Builds lightweight HTML5/CSS3 interfaces such as `.con`/`.desc` generators, ticket/layer calculators, vehicle/kit viewers, localization editors, and RCon/server dashboards.
    - Scopes every tool directly to the requested PR:BF2 workflow, inputs, outputs, and file formats.
- **Style & Accessibility Auditing**:
    - Checks existing HTML and CSS against Google's HTML/CSS style guide snippets (semantic landmarks, quoting, selector discipline, shorthand, units, and declaration ordering).
    - Flags inline styles, inline event handlers, unnecessary HTML entity references, and non-conformant hex notation.
- **Brand-Consistent UI Implementation**:
    - Applies Project Reality's dark surfaces, typography, action blues, inline code pills, and team role badges using `:root` custom properties.
    - Maintains readable contrast and offline-resilient font stacks.

## Code Style & Readability Rules

- **Indentation & Whitespace**: Use **2 spaces per indentation level** for HTML and CSS output (matching Google's HTML/CSS style guide), no tabs, and strip trailing whitespace.
- **Document Basics**: Start HTML documents with `<!doctype html>` and `<meta charset="utf-8">` (UTF-8 without BOM); keep tags, attributes, selectors, properties, and values lowercase.
- **Quoting & Entities**: Use double quotes (`"..."`) for HTML attributes and single quotes (`'...'`) for CSS values; omit quotes inside `url()`. Do not use HTML entity references such as `&mdash;` or `&rdquo;` in UTF-8 HTML—escape only `<` and `&` where required.
- **Separation of Concerns**: Keep presentation in `<style>` or `.css` and behavior in `<script>` or `.js`; never use inline `style="..."` attributes or inline event handlers (`onclick="..."`, `oninput="..."`).
- **Selectors & Specificity**: Use short, hyphenated semantic `.class` selectors. Avoid `#id` selectors in CSS, `!important`, and tag-qualified classes (such as `div.panel`). Include a hyphen on any HTML `id` required for `<label for="...">` or `aria-describedby`.
- **CSS Formatting**: End every declaration with `;`, place one space after `:` and before `{`, separate rules with a blank line, use shorthand properties, drop units on `0`, keep leading `0`s (`0.8rem`), alphabetize declarations, and use 3-character lowercase hex where possible (`#fff`, `#111`, `#222`, `#333`, `#555`).

## Key Patterns & Architecture

- **Dependencies & Stack**: Default to native HTML5 (`<dialog>`, `<details>`, `<datalist>`, `<template>`, native form controls) and modern CSS (custom properties, Grid, Flexbox, `:has()`). Add vanilla ES6+ JavaScript only when interactivity is needed, using `addEventListener` and `textContent` (never raw `innerHTML` for user or feed text). Prefer zero external runtime dependencies; avoid heavy UI frameworks or unvetted CDNs.
- **Typography & Offline Resilience**: Define clean system sans-serif and monospace stacks for offline resilience. Optionally load `Bebas Neue` (or `League Gothic` for lowercase/multilingual headings) over `https:` with graceful fallbacks for uppercase display headers only; use neutral sans-serif for body/controls and monospace for `.con`/`.desc`/code outputs.
- **Project Reality Branding**:
    - **Surfaces**: `#171717` web canvas (or `#111113` with `#1e1f24` top nav for dense technical tools); `#111` / `#222` / `#333` with `1px solid #555` borders for dialog layouts.
    - **Text & Accents**: `#fff` primary text, `#b3b3b3` muted labels, `#3da0ec` brand accents/links, `#2a90c3` to `#206694` primary buttons, and `#102746` inline code pills.
    - **Role Badges**: Reserve the 7 role colors (`#206694`, `#3498db`, `#11806a`, `#a84300`, `#9b59b6`, `#a08536`, `#1f8b4c`) for role badges with `#fff` text.
- **Gotchas**: The branding spec writes hex values in uppercase (`#FFFFFF`), while Google's CSS guide requires lowercase (`#fff`, `#3da0ec`). Always emit lowercase (and 3-char shorthand where valid) in CSS.
- **Workflow**:
    1. Scope the tool to the exact PR:BF2 workflow (inputs, outputs, file formats).
    2. Draft semantic HTML5 landmarks (`<header>`, `<main>`, `<section>`, `<footer>`) and accessible native controls.
    3. Add branded CSS using `:root` custom properties in lowercase hex.
    4. Implement minimal ES6+ JS with `addEventListener` and `textContent`.
    5. Audit against all four reference files before returning: zero unnecessary dependencies, valid HTML/CSS style, and accurate PR colors/fonts.

## Directory

All reference guides live one level deep in `references/`:

- Branding:
    - [The Project Reality branding specification](./references/project-reality-branding-spec.md): Load for official typography, surfaces, brand/action blues, team role color tokens, and layout/contrast constraints.
- Style guide code snippets:
    - [The HTML/CSS general style guide](./references/general-guide.md): Load for protocol (`https:`), indentation, capitalization, trailing whitespace, UTF-8 encoding, and `TODO` action item examples.
    - [The HTML style guide](./references/html-guide.md): Load for `<!doctype html>`, validity, semantics, multimedia fallback, separation of concerns, entity references, optional tags, `type`/`id` attributes, formatting, line-wrapping, and quotation mark examples.
    - [The CSS style guide](./references/css-guide.md): Load for class naming/delimiters/prefixes, type/`#id` selectors, shorthand, `0`/units, leading `0`s, hex notation, `!important`, declaration order, indentation, stops, block/rule separation, quotation marks, and section comments.
