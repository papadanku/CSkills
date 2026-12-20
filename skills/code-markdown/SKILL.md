---
name: code-markdown
description: Provides accurate guidance on basic and extended Markdown syntax, formatting rules, compatibility best practices, and troubleshooting. Use this skill whenever the user asks to write, edit, convert, review, or fix Markdown (.md) documents, tables, code blocks, lists, links, footnotes, task lists, or other Markdown elements.
license: CC BY-SA 4.0
---

# Markdown Syntax Guide

Write, format, and troubleshoot basic and extended Markdown (`.md`) documentation cleanly and portably using 4-space indentation.

## When to Use

- Authoring, reviewing, or converting `.md` files using basic Markdown syntax (headings, emphasis, lists, blockquotes, links, images, code, horizontal rules, escaping, HTML).
- Formatting extended Markdown elements (tables, fenced code blocks, footnotes, heading IDs, definition lists, strikethrough, task lists, emoji, highlight, subscript, superscript, automatic URL linking).
- Choosing portable Markdown syntax across processors and enforcing consistent 4-space indentation.

## Directory

### References (`references/`)

- Quick reference:
    - [The Markdown cheat sheet quick reference](./references/markdown-cheat-sheet-quick-reference.md): Load for a single-page overview of both basic and extended syntax elements.
- Basic syntax:
    - [The basic syntax overview](./references/markdown-basic-syntax-overview.md): Load for an introduction to John Gruber's original Markdown elements.
    - [The basic syntax headings reference](./references/markdown-basic-syntax-headings.md): Load for ATX (`#`) and alternate (`===`/`---`) headings and best practices.
    - [The basic syntax paragraphs reference](./references/markdown-basic-syntax-paragraphs.md): Load for paragraph spacing and indentation rules.
    - [The basic syntax line breaks reference](./references/markdown-basic-syntax-line-breaks.md): Load for trailing spaces, backslash breaks, and portability notes.
    - [The basic syntax emphasis reference](./references/markdown-basic-syntax-emphasis.md): Load for combined bold and italic (`***`, `___`) emphasis rules.
    - [The basic syntax bold reference](./references/markdown-basic-syntax-bold.md): Load for bold text (`**`, `__`) and mid-word emphasis compatibility.
    - [The basic syntax italic reference](./references/markdown-basic-syntax-italic.md): Load for italic text (`*`, `_`) and mid-word emphasis compatibility.
    - [The basic syntax blockquotes reference](./references/markdown-basic-syntax-blockquotes.md): Load for single, multi-paragraph, and nested blockquotes.
    - [The basic syntax lists reference](./references/markdown-basic-syntax-lists.md): Load for adding paragraphs, blockquotes, code blocks, images, and nested lists inside lists.
    - [The basic syntax ordered lists reference](./references/markdown-basic-syntax-ordered-lists.md): Load for numbered list formatting and numbering behavior.
    - [The basic syntax unordered lists reference](./references/markdown-basic-syntax-unordered-lists.md): Load for bullet list markers (`-`, `*`, `+`) and nesting rules.
    - [The basic syntax code reference](./references/markdown-basic-syntax-code.md): Load for inline code spans, escaping backticks, and indented code blocks.
    - [The basic syntax horizontal rules reference](./references/markdown-basic-syntax-horizontal-rules.md): Load for `---`, `***`, and `___` dividers and spacing rules.
    - [The basic syntax links reference](./references/markdown-basic-syntax-links.md): Load for inline, reference-style, URL, and email links.
    - [The basic syntax images reference](./references/markdown-basic-syntax-images.md): Load for image syntax, alt text, titles, and linked images.
    - [The basic syntax escaping characters reference](./references/markdown-basic-syntax-escaping-characters.md): Load for backslash-escaping literal Markdown punctuation.
    - [The basic syntax HTML reference](./references/markdown-basic-syntax-html.md): Load for mixing raw HTML safely inside Markdown documents.
- Extended syntax:
    - [The extended syntax overview](./references/markdown-extended-syntax-overview.md): Load for an overview of extended Markdown features.
    - [The extended syntax availability reference](./references/markdown-extended-syntax-availability.md): Load to check processor support for extended elements.
    - [The extended syntax tables reference](./references/markdown-extended-syntax-tables.md): Load for GFM tables, column alignment, and cell formatting.
    - [The extended syntax fenced code blocks reference](./references/markdown-extended-syntax-fenced-code-blocks.md): Load for fenced code blocks (`` ``` `` / `~~~`) and syntax highlighting.
    - [The extended syntax footnotes reference](./references/markdown-extended-syntax-footnotes.md): Load for footnote markers (`[^1]`) and definitions.
    - [The extended syntax heading IDs reference](./references/markdown-extended-syntax-heading-ids.md): Load for custom heading anchors (`{#custom-id}`).
    - [The extended syntax definition lists reference](./references/markdown-extended-syntax-definition-lists.md): Load for term-and-definition (`: `) list syntax.
    - [The extended syntax strikethrough reference](./references/markdown-extended-syntax-strikethrough.md): Load for `~~strikethrough~~` text.
    - [The extended syntax task lists reference](./references/markdown-extended-syntax-task-lists.md): Load for `- [x]` and `- [ ]` checkbox lists.
    - [The extended syntax emoji reference](./references/markdown-extended-syntax-emoji.md): Load for emoji shortcodes and copy-paste usage.
    - [The extended syntax highlight reference](./references/markdown-extended-syntax-highlight.md): Load for `==highlight==` syntax and HTML `<mark>` fallback.
    - [The extended syntax subscript reference](./references/markdown-extended-syntax-subscript.md): Load for `~subscript~` syntax and HTML `<sub>` fallback.
    - [The extended syntax superscript reference](./references/markdown-extended-syntax-superscript.md): Load for `^superscript^` syntax and HTML `<sup>` fallback.
    - [The extended syntax automatic URL linking reference](./references/markdown-extended-syntax-automatic-url-linking.md): Load for bare URL autolinking and disabling it with backticks.

## Workflow

1. Check whether the target Markdown processor supports basic syntax only or extended syntax features before using extensions.
2. Load only the specific reference file(s) from `## Directory` that match the element being authored or fixed.
3. Use 4-space indentation for all nested list items and continuation blocks inside lists (8 spaces for indented code blocks inside a list).
4. Favor portable basic syntax defaults (asterisks for mid-word emphasis, blank lines around blocks and headings, pipes on both ends of table rows).
5. Escape literal Markdown punctuation with backslashes when it should render as plain text.
6. Verify that all links, tables, lists, and code fences render cleanly without unclosed delimiters.

## Gotchas

- Always indent nested lists and elements inside list items by 4 spaces (or 8 spaces for indented code blocks inside a list) so parsers preserve list continuity across Markdown flavors.
- Put blank lines before and after headings, horizontal rules, tables, and block-level elements; omitting them can cause parsers to misinterpret content (such as turning a paragraph above `---` into a Setext heading).
- Use asterisks (`*` / `**` / `***`) instead of underscores for mid-word emphasis, as many Markdown processors ignore mid-word underscores.
- Escape literal backticks inside inline code spans by wrapping with a longer backtick delimiter (for example, `` `` `code` `` ``).
- Do not rely on Markdown syntax inside raw block-level HTML tags like `<div>` or `<p>`.

## Validation

- [ ] Nested lists and continuation elements inside lists use consistent 4-space indentation.
- [ ] Every heading, horizontal rule, table, and fenced code block has blank lines separating it from surrounding paragraphs.
- [ ] All fenced code blocks open and close with matching delimiters.
- [ ] Table rows have consistent pipe delimiters and matching column counts.
- [ ] Extended syntax elements are only used when supported by the target Markdown processor.
- [ ] Internal references and links use valid relative paths or full URLs with no broken targets.
