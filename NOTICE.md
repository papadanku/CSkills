# Third-Party Notices and Attributions

This project (**CSkills**, licensed under the BSD 3-Clause License) includes third-party code samples from **Google's Style Guides**. These third-party materials remain subject to their original license as detailed below.

## Google Style Guides (C++, HTML/CSS)

- **Source:** [Google Style Guides](https://google.github.io/styleguide/)
- **Author / Copyright Holder:** Google LLC
- **Included Files:**
    - `skills/pr-code-cpp/references/cpp-classes-and-functions.md`
    - `skills/pr-code-cpp/references/cpp-comments.md`
    - `skills/pr-code-cpp/references/cpp-features-aliases-and-switch.md`
    - `skills/pr-code-cpp/references/cpp-features-lambdas-concepts-ranges.md`
    - `skills/pr-code-cpp/references/cpp-features-memory-rtti-macros.md`
    - `skills/pr-code-cpp/references/cpp-features-type-deduction-and-init.md`
    - `skills/pr-code-cpp/references/cpp-formatting-directives-classes-whitespace.md`
    - `skills/pr-code-cpp/references/cpp-formatting-functions-and-calls.md`
    - `skills/pr-code-cpp/references/cpp-formatting-statements-and-expressions.md`
    - `skills/pr-code-cpp/references/cpp-header-files.md`
    - `skills/pr-code-cpp/references/cpp-naming.md`
    - `skills/pr-code-cpp/references/cpp-scoping-namespaces-and-linkage.md`
    - `skills/pr-code-cpp/references/cpp-scoping-variables.md`
    - `skills/pr-webdev-and-branding/references/css-guide.md`
    - `skills/pr-webdev-and-branding/references/general-guide.md`
    - `skills/pr-webdev-and-branding/references/html-guide.md`

### Licensing

Per Google's Style Guides repository:

- **Code Samples (Included):** Licensed under the [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0) (full license text included in `LICENSE-Apache-2.0`).

### Summary of Modifications

In accordance with Apache License 2.0 Section 4(b), the following modifications were made to the original Google Style Guide files:

1. **Prose Removal:** Removed all explanatory prose, commentary, and narrative style guide documentation. Only the code snippets, structural headings, standalone inline code tokens (e.g., `` `<!doctype html>` ``, `` `<meta charset="utf-8">` ``, `` `TODO` ``), and example-quality labels (`Good Code:` / `Bad Code:` / `Neutral Code:` for C++; `Recommended` / `Not recommended` comments for HTML/CSS) were retained.
2. **HTML & Formatting Cleanup:** Stripped redundant HTML markup and metadata (such as table-of-contents blocks, `<a id="...">` anchors, inline header anchor attributes, and custom wrapper `<div>` tags), normalized Markdown headings, added language syntax-highlighting hints (`cpp`, `html`, `css`, `django`) to fenced code blocks, and cleaned up leading/extra blank lines and trailing whitespace.
3. **Modular Splitting:** Split the unified guides into separate topic-focused reference files under `skills/pr-code-cpp/references/` and `skills/pr-webdev-and-branding/references/` for use by the skills.
4. **Doxygen Documentation Comments (C++):** Added and converted documentation comments in `skills/pr-code-cpp/references/cpp-comments.md`, `skills/pr-code-cpp/references/cpp-header-files.md`, and `skills/pr-code-cpp/references/cpp-classes-and-functions.md` to Doxygen-style comments (`/** ... */` and `///` using `@brief`, `@param`, `@tparam`, `@return`, `@throws`, and `@note`), and aligned those edited snippets to 4-space indentation.
5. **No Substantive Code Alterations:** The underlying code examples themselves were preserved without changing their technical behavior or intent.

### License Compatibility Notice (BSD 3-Clause)

- **Code Samples (Apache 2.0):** Both Apache 2.0 and the BSD 3-Clause License are permissive open-source licenses. Because all CC-BY 3.0 prose has been removed, the third-party reference files listed above contain only Apache 2.0-licensed code snippets and remain governed by Apache 2.0. They are distributed alongside the BSD 3-Clause-licensed repository files (including `SKILL.md` and `skills/pr-webdev-and-branding/references/project-reality-branding-spec.md`) with copyright/license notices (`LICENSE-Apache-2.0`) and the modification summary above retained.
