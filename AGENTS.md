# CSkills Repository Guide

Specialized skills and automation scripts for AI coding assistants and OpenCode (`plugin.json`).

## Architecture & Structure

- **Plugin Manifest**: `plugin.json` maps `./skills` as an OpenCode plugin source.
- **Skill Structure**: Each skill directory contains a `SKILL.md` file along with optional `references/`, `assets/`, and `scripts/`.
- **Domain Modules**:
  - **General Coding**: C++20 (`code-cpp`), C# (`code-csharp`), HLSL (`code-hlsl`), HTML/CSS (`code-html-css`), and Python 3 (`code-python`).
  - **Project Reality: BF2**: C++20 (`prbf2-code-cpp`), Python 2.7.18 (`prbf2-code-python`), C# CS-Script (`prbf2-code-csharp`), HLSL Shaders (`prbf2-code-shaders`), modding scripts (`prbf2-code-scripts`), web/branding (`prbf2-code-webapp`, `prbf2-manage-brand`), and drafting (`prbf2-draft-*`).
  - **Other Tooling**: Markdown reference chunking (`files-chunk-md-references`), ReShadeFX shaders (`reshade-code-fx`), Sphinx reStructuredText (`sphinx-code-rst`), YouTube video projects (`youtube-create-project`), and git diff summarization (`git-summarize-diff`).

## Development & Utility Commands

- **Build / Compilation**: None required (static markdown & script repository).
