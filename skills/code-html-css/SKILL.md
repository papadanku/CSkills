---
name: code-html-css
description: Build, refactor, and audit clean, accessible, dependency-conservative HTML, CSS, and vanilla JavaScript following Google's HTML/CSS style guide with 4-space indentation. Use when creating web pages, UI components, static tools, calculators, or dashboards in HTML/CSS/JS.
license: Apache-2.0 (Code Snippets)
---

# HTML/CSS Expert Assistant (`code-html-css`)

Build, refactor, and audit semantic HTML5, modern CSS3, and dependency-conservative vanilla JavaScript following Google's HTML/CSS style guide conventions (adapted to **4-space indentation**). Focused, single-level code-snippet reference guides in `references/` label examples inline with `Recommended` and `Not recommended` comments so only the relevant snippets load into context.

## When to Use

- Building semantic, accessible web pages, forms, layouts, or lightweight browser tools in HTML/CSS/JS.
- Auditing existing HTML and CSS for style compliance, accessibility, selector discipline, and separation of concerns.
- Refactoring inline styles, inline event handlers, brittle `#id`/`!important` selectors, or unnecessary dependencies.

## Directory

All code-snippet reference guides live one level deep in `references/`:

- [The HTML/CSS general style guide](./references/general-guide.md): Load for protocol (`https:`), capitalization, trailing whitespace, UTF-8 encoding, and `TODO` action item examples.
- [The HTML style guide](./references/html-guide.md): Load for `<!doctype html>`, validity, semantics, multimedia fallback, separation of concerns, entity references, optional tags, `type`/`id` attributes, formatting, line-wrapping, and quotation mark examples.
- [The CSS style guide](./references/css-guide.md): Load for class naming/delimiters/prefixes, type/`#id` selectors, shorthand, `0`/units, leading `0`s, hex notation, `!important`, declaration order, blocks/rules separation, quotation marks, and section comments.

## Code Style & Readability Rules

- **Indentation & whitespace**: Use **4 spaces per indentation level** for HTML, CSS, and JS output (no tabs), and strip trailing whitespace.
- **Document basics**: Start HTML documents with `<!doctype html>` and `<meta charset="utf-8">` (UTF-8 without BOM); keep tags, attributes, selectors, properties, and values lowercase.
- **Quoting & entities**: Use double quotes (`"..."`) for HTML attributes and single quotes (`'...'`) for CSS values; omit quotes inside `url()`. Do not use HTML entity references such as `&mdash;` or `&rdquo;` in UTF-8 HTML — escape only `<` and `&` where required.
- **Separation of concerns**: Keep presentation in `<style>` or `.css` and behavior in `<script>` or `.js`; never use inline `style="..."` attributes or inline event handlers (`onclick="..."`, `oninput="..."`).
- **Selectors & specificity**: Use short, hyphenated semantic `.class` selectors. Avoid `#id` selectors in CSS, `!important`, and tag-qualified classes (such as `div.panel`). Include a hyphen on any HTML `id` required for `<label for="...">` or `aria-describedby`.
- **CSS formatting**: End every declaration with `;`, place one space after `:` and before `{`, separate rules with a blank line, use shorthand properties, drop units on `0`, keep leading `0`s (`0.8rem`), alphabetize declarations, and use 3-character lowercase hex where possible (`#fff`, `#111`, `#222`, `#333`, `#555`).

## Key Patterns & Architecture

- **Dependencies & stack**: Default to native HTML5 (`<dialog>`, `<details>`, `<datalist>`, `<template>`, native form controls) and modern CSS (custom properties in `:root`, Grid, Flexbox, `:has()`). Add vanilla ES6+ JavaScript only when interactivity is needed, using `addEventListener` and `textContent` (never raw `innerHTML` for untrusted text). Prefer zero external runtime dependencies unless the user requests a framework.
- **Accessibility**: Use semantic landmarks (`<header>`, `<main>`, `<nav>`, `<section>`, `<footer>`), associate every form control with a `<label>`, preserve visible `:focus-visible` states, and provide `alt` text on informative images.
- **Workflow**:
    1. Scope the markup to the requested layout, inputs, and states.
    2. Draft semantic HTML5 landmarks and accessible native controls.
    3. Style with modern CSS using `:root` custom properties and lowercase hex.
    4. Add minimal ES6+ JS with `addEventListener` and `textContent` when interactivity is required.
    5. Audit against the three reference guides in `## Directory` before returning.

## Gotchas

- The upstream Google HTML/CSS Style Guide snippets in `references/` use 2-space indentation; always emit **4 spaces** in generated or edited HTML, CSS, and JS code.
- Setting `innerHTML` with user-provided or external data introduces XSS vulnerabilities; use `textContent` or safe DOM creation (`document.createElement`) instead.
- Never omit protocol (`//example.com/...`) or use `http://` for external assets; always use explicit `https:`.
