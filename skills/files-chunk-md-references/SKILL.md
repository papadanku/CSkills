---
name: files-chunk-md-references
description: Chunk large Markdown files into smaller, focused, kebab-case reference files one level deep for Agent Skills. Use when splitting large Markdown documentation, organizing a skill's references/ directory, or refactoring oversized reference files to reduce agent context usage.
---

# files-chunk-md-references

Split large Markdown files into focused, self-contained reference files placed one level deep in `references/` with consistent kebab-case filenames.

## When to Use

- Converting a large Markdown document or knowledge base into a skill's `references/` directory.
- Refactoring an oversized `SKILL.md` or reference file that consumes too much context when loaded at once.
- Standardizing reference filenames to descriptive kebab-case so the agent can infer contents before loading.
- Flattening nested reference subdirectories into a single level (`references/<file>.md`).

## Core Rules

1. **One level deep**: Place every chunk directly inside `references/` (for example, `references/api-auth-oauth2.md`). Never create nested subdirectories or chain links from one reference file to another.
2. **Focused chunks**: Aim for one coherent topic per file (50 to 300 lines, under 500 lines max). Split at headings, never mid-paragraph, mid-table, or mid-code-block.
3. **Kebab-case names**: Use lowercase alphanumeric words separated by single hyphens (`a-z`, `0-9`, `-`). Prefix with the domain or topic (for example, `billing-webhook-events.md` rather than `part-2.md` or `overview.md`).
4. **No scripts required**: Perform analysis and file splitting directly without external scripts.

## Workflow

Progress:

- [ ] Step 1: Inspect the source heading hierarchy and line counts
- [ ] Step 2: Design consistent kebab-case filenames for the whole set
- [ ] Step 3: Write the chunked reference files under `references/`
- [ ] Step 4: Add a `## Directory` section in `SKILL.md`
- [ ] Step 5: Validate paths, links, and formatting

### Step 1: Inspect the Source File

Read the target file's heading hierarchy (`#`, `##`, `###`) and approximate line counts per section:

- If `##` sections are 50 to 300 lines, split at `##`.
- If a `##` section exceeds 300 lines with clear `###` subsections, split at `###` and carry the parent `##` title into both the filename prefix and the chunk's `#` heading.
- Group consecutive short `##` sections (under 30 lines each) that share a topic into one file.
- Save a substantive intro before the first heading as `<topic>-overview.md`; merge a short intro into `SKILL.md`.

### Step 2: Design Filenames

- Use the pattern `<domain-or-category>-<specific-topic>.md`.
- Strip leading section numbers (turn `2.1 Rate Limits` into `rate-limits.md`).
- Replace spaces, underscores, slashes, and punctuation with single hyphens; collapse consecutive hyphens and trim leading or trailing hyphens.

### Step 3: Write the Chunked Files

- Start each file with a clear `# Title` reflecting its full context.
- Adjust subheading levels so headings descend cleanly (`#` -> `##` -> `###`).
- Never split inside a fenced code block (triple backticks or `~~~`) or a Markdown table; ignore `#` lines inside code blocks.
- Keep each file self-contained with no required cross-file hops.

### Step 4: Update `SKILL.md`

Add a `## Directory` section listing each file one level deep and stating when to load it:

```markdown
## Directory

- [The API authentication guide](references/api-authentication-oauth2.md): Load for OAuth2 token flows, scopes, and refresh handling.
- [The API rate limits guide](references/api-rate-limits-quotas.md): Load for per-endpoint quotas, headers, and backoff rules.
```

### Step 5: Validate

- All reference files live directly under `references/` (depth 1).
- Every filename matches lowercase kebab-case ending in `.md`.
- Every link in `SKILL.md` resolves to an existing file in `references/`.
- No chunk is empty or truncated mid-code-block.

## Gotchas

- Lines starting with `#` inside Bash, Python, or YAML fenced code blocks are comments, not Markdown headings. Always track fence boundaries when picking split points.
- Splitting every 10-line `###` subsection creates fragmented files and bloats `SKILL.md`. Keep tightly related short subsections together.
- Generic names like `overview.md` or `configuration.md` become ambiguous across topics. Always include a subject prefix (for example, `postgres-configuration.md`).
- Avoid reference chains where `references/a.md` requires reading `references/b.md`. Keep all navigation anchored in `SKILL.md`.
