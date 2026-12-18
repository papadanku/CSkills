---
name: prbf2-code-webapp
description: Build clean, dependency-conservative HTML, CSS, and vanilla JavaScript web applications and developer tools for Project Reality (PR) development, styled with Project Reality brand guidelines and compliant with Google's HTML/CSS style guide. Use when the user asks to build a PR web tool, calculator, `.con`/`.desc` generator, map/kit viewer, server utility, or dashboard in HTML/CSS/JS.
license: Apache-2.0 (Style Guide); CC-BY 3.0 (Code)
---

# prbf2-code-webapp

Build dependency-conservative HTML, CSS, and vanilla JavaScript developer tools for Project Reality (PR:BF2), following Project Reality branding and Google's HTML/CSS style guide.

## When to Use

- Building PR web utilities (`.con`/`.desc` generators, ticket/layer calculators, vehicle/kit viewers, localization editors, or RCon/server dashboards).
- Creating lightweight HTML5/CSS3 interfaces with minimal or zero external dependencies.

## Directory

- [The Project Reality branding specification](references/project-reality-branding-spec.md): Load for official typography, surfaces, brand/action blues, and team role color tokens.
- [The Google HTML/CSS general style guide](references/general-guide.md): Load for general rules (HTTPS, UTF-8 without BOM, lowercase, whitespace).
- [The Google HTML style guide](references/html-guide.md): Load for `<!doctype html>`, semantic elements, quoting, and separation of concerns.
- [The Google CSS style guide](references/css-guide.md): Load for selectors, shorthand, units, hex formatting, and alphabetized declarations.

## Core Rules

### Dependencies and Stack

- Default to native HTML5 (`<dialog>`, `<details>`, `<datalist>`, `<template>`, native form controls) and modern CSS (custom properties, Grid, Flexbox, `:has()`). Add vanilla ES6+ JavaScript only when interactivity is needed.
- Prefer zero external runtime dependencies; avoid heavy UI frameworks or unvetted CDNs.
- Define clean system sans-serif and monospace stacks for offline resilience; optionally load `Bebas Neue` or `League Gothic` over `https:` with graceful fallbacks.

### HTML and CSS Style

- Note: Google's HTML/CSS style guide uses **2-space indentation** for HTML/CSS code output (do not use tabs, strip trailing whitespace).
- Start with `<!doctype html>` and `<meta charset="utf-8">`; keep tags, attributes, selectors, properties, and values lowercase.
- Use double quotes (`"..."`) in HTML attributes and single quotes (`'...'`) in CSS values; omit quotes inside `url()`.
- Keep presentation in `<style>` or `.css` and behavior in `<script>` or `.js`; never use inline `style="..."` or `onclick="..."` handlers.
- Style with short, hyphenated semantic `.class` selectors (avoid `#id` selectors in CSS, `!important`, and tag-qualified classes like `div.panel`). Include a hyphen on any HTML `id` required for `<label for="...">` or `aria-describedby`.
- End every CSS declaration with `;`, put one space after `:` and before `{`, separate rules with a blank line, use shorthand properties, drop units on `0`, keep leading `0`s (`0.8rem`), alphabetize declarations, and use 3-character lowercase hex where possible (`#fff`, `#111`, `#222`, `#333`, `#555`).

### Project Reality Branding

- **Surfaces**: `#171717` web canvas (or `#111113` with `#1e1f24` top nav for dense technical tools); `#111` / `#222` / `#333` with `1px solid #555` borders for dialog layouts.
- **Text and accents**: `#fff` primary text, `#b3b3b3` muted labels, `#3da0ec` brand accents/links, `#2a90c3` to `#206694` primary buttons, and `#102746` inline code pills.
- **Typography**: `Bebas Neue` (or `League Gothic` for lowercase/multilingual) for uppercase display headers only; neutral sans-serif for body/controls and monospace for `.con`/`.desc`/code outputs.
- **Role badges**: Reserve the 7 role colors (`#206694`, `#3498db`, `#11806a`, `#a84300`, `#9b59b6`, `#a08536`, `#1f8b4c`) for role badges with `#fff` text.

## Workflow

1. Scope the tool to the exact PR:BF2 workflow (inputs, outputs, file formats).
2. Draft semantic HTML5 landmarks (`<header>`, `<main>`, `<section>`, `<footer>`) and accessible native controls.
3. Add branded CSS using `:root` custom properties in lowercase hex.
4. Implement minimal ES6+ JS with `addEventListener` and `textContent` (never raw `innerHTML` for user/feed text).
5. Audit against all four reference files before returning: zero unnecessary dependencies, valid HTML/CSS style, and accurate PR colors/fonts.

## Gotchas

- The branding spec writes hex values in uppercase (`#FFFFFF`), while Google's CSS guide requires lowercase (`#fff`, `#3da0ec`). Always emit lowercase (and 3-char shorthand where valid) in CSS.
- Do not use HTML entity references like `&mdash;` or `&rdquo;` in UTF-8 HTML; escape only `<` and `&` where required.
- Never use inline event handlers (`onclick="..."`, `oninput="..."`); attach listeners via `addEventListener`.
