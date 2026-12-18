---
name: git-summarize-diff
description: Summarizes staged git changes concisely in objective plain English or Conventional Commits format. Use when the user asks to summarize staged changes, prepare a commit message, describe a git diff, or review staged modifications before committing.
---

# git-summarize-diff

Analyze staged git changes and return a single concise, objective summary line.

## When to Use

- Summarizing staged modifications from `git diff --cached`.
- Drafting a short commit message subject line before committing.
- Describing what a staged diff changes functionally.

## Workflow

1. Run `git diff --cached` to inspect staged changes.
    - If no changes are staged, output exactly: `No staged changes to summarize`
2. Identify the core functional change (what was added, modified, fixed, refactored, or removed).
    - If multiple unrelated changes are staged, prioritize the most significant functional or architectural change.
3. Draft the summary line using these constraints:
    - **Length**: Maximum 50 characters.
    - **Voice**: Active imperative verb (`Add`, `Fix`, `Update`, `Refactor`, `Remove`).
    - **Tone**: Objective and neutral; describe the result, not the process.
    - **Format**: A single plain-text line with no bullet points, no quotes, and no trailing period.
4. Count the characters before replying. If over 50 characters, rewrite more concisely until it fits.

## Examples

- Bad: `I have updated the user authentication logic to make it more secure` (too long, first person)
- Good: `Update user authentication logic for security`
- Bad: `The function for calculating taxes was fixed` (passive voice)
- Good: `Fix tax calculation logic`

## Gotchas

- Avoid vague qualifiers such as `improved`, `better`, or `cleaned up`. State the concrete action and target.
- Do not include unstaged working-tree edits unless the user explicitly asks to inspect `git diff` instead of `git diff --cached`.
