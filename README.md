
# Welcome to CSkills!

CSkills is a repository of specialized skills designed to extend the capabilities of various AI development tools that support agent skills.

- **Who is CSkills for?**: CSkills was created and is maintained for developers and AI tool users looking to extend their CLI and desktop agent capabilities with domain-specific expertise.
- **What is CSkills?**: CSkills is a collection of specialized skills designed to help AI agents perform specific tasks, generate content, or interact with various systems more effectively.
- **Where was CSkills created?**: CSkills originated in the developer workspace.
- **When was CSkills created?**: CSkills was developed to address evolving needs in multi-agent and CLI-based development tooling.
- **Why CSkills?**: CSkills aims to provide a **free, open-source framework** to help create **streamlined, efficient, specialized AI agent workflows** accessible to all developers.

## Features

The **Skills** directory contains expert instructions and automation tools for diverse technical domains:

- **files-chunk-md-references**: Chunks large Markdown files into smaller, focused, kebab-case reference files one level deep for Agent Skills.
- **git-summarize-diff**: Summarizes staged changes concisely using the Conventional Commits format or objective plain English.
- **pr-code-cpp**: C++20 assistant following the Google C++ Style Guide (4-space indentation), with chunked code-snippet references for general and Project Reality: BF2 native/engine development.
- **pr-code-csharp**: C# assistant (Microsoft conventions, 4-space indentation, Allman braces) for general .NET applications/tools and Project Reality: BF2 CS-Script (`.csx`) build automation.
- **pr-code-hlsl**: HLSL shader assistant covering Direct3D SM3.0–SM6.x and Project Reality: BF2 RealityShaders (`.fx`, `.fxh`, `.mfx`, Direct3D 9 / SM3.0).
- **pr-code-python**: Python assistant (PEP 8, 4-space indentation) covering Python 3 scripts/CLIs/tests and Project Reality: BF2 Python 2.7.18 game logic in `mods/pr_repo/python`.
- **pr-draft-post**: Project Reality: BF2 phpBB BBCode forum post drafter with shared syntax reference and templates for release announcements, update highlights, versioned changelogs/hotfixes, and Developer Blogs.
- **pr-modding-toolkit**: Project Reality: BF2 modding toolkit for `.con`, `.tweak`, `.inc`, and `.ai` scripts, grounded in `mods/pr_repo` and RealityDocs. Includes `object-properties-part-*` and `Vars.set` docs, AI/ESAI and co-op guides, PRBuild repo guardrails, CTD/log triage, starter templates, and agent-safe Python 3 audit, trace, scaffold, and conversion scripts.
- **pr-webdev-and-branding**: HTML, CSS, and vanilla JavaScript assistant (Google style, 4-space indentation) paired with Project Reality web development and cross-platform brand compliance guidelines.
- **repo-tooling**: Maintainer utilities for chunking large Markdown reference guides one level deep and summarizing staged git diffs.
- **reshade-code-fx**: Expert ReShadeFX (HLSL) assistant for finding bugs, generating shader code, and suggesting optimized revisions.
- **sphinx-code-rst**: reStructuredText (RST) syntax, Sphinx documentation structure, directives, and language domain reference.
- **youtube-create-project**: Facilitates the creation and management of YouTube video projects, including scripts and assets.

## Installation Instructions - Plugin

### Prerequisite: Download Plugin

You need to download the repository as a `.zip` file from either method below.

- Clicking the **Download ZIP** button on GitHub's green **<> Code** button.
- Clicking the **Download .zip** button on CSkills' project page (https://papadanku.github.io/CSkills/)

### ChatGPT (OpenAI)

1. **Install the Plugin in ChatGPT Desktop App**:
    1. Open the ChatGPT desktop app.
    1. Click on the plugin icon on the top-left corner.
    1. Click the **Add** button on the top-right corner.
    1. On the **Add** menu, select the **Upload plugin archive** option.
    1. Drag and drop the downloaded `.zip` file into the upload box.
    1. Click the **Install plugin** button.
1. **Enable the Plugin**:
    1. Once installed, the plugin will appear in your list of available plugins.
    1. Enable the plugin to make the skills available for use in ChatGPT.

### Claude (Anthropic)

1. **Install the Plugin in Claude Desktop App**:
    1. Open the Claude desktop app.
    1. Click on the **Explore** icon on the top-left corner.
    1. Click on the **Plugins** tab next to the **Artifacts** tab.
    1. Click the **Add** button in the top-right corner.
    1. Choose the **Upload plugin** option.
    1. Drag the `.zip` file you created from the `/plugin` folder into the **Plugin file** box.
    1. Click the **Upload** button.
    1. Wait for the installation to complete.
1. **Enable the Plugin**:
    1. Once installed, the plugin will appear in your list of available plugins.
    1. Enable the plugin to make the skills available for use in Claude.

## Installation Instructions - Skills

### Gemini (Google)

1. Open the Gemini desktop app.
1. Click the settings gear icon in the bottom-left corner.
1. In the settings menu, select **Skills**.
1. Click the **Create** button in the top-right corner.
1. Choose **Upload** from the options.
1. Drag and drop the entire skill folder (e.g., `skills/git-summarize-diff/`) into the upload box.
1. Once the upload completes, click **Create** to add the skill.

### Vibe (Mistral AI)

1. Open the Vibe desktop app.
1. Click the **Context** icon in the top-left corner.
1. In the Context menu, select **Skills**.
1. Click the **Import** button in the top-right corner (next to the **+ New skill** button).
1. Choose **Upload skill folder** from the options.
1. Select an entire skill folder (e.g., `skills/git-summarize-diff/`).
1. Click the **Upload** button.
1. Once the upload completes, click the **Create skill** button on the top-left corner to add the skill.

## Installation Instructions - CLI Agents

**Copy** CSkills' `skills` folder into the following paths:

- **Antigravity (Google)**
    - `~/.gemini/config/skills/` (global)
    - `<workspace-root>/.agents/skills/` (workspace)
- **Claude Code (Anthropic)**
    - `~/.claude/skills/` (global)
    - `<workspace-root>/.claude/skills/` (workspace)
- **Codex (OpenAI)**
    - `~/.agents/skills/` (global)
    - `<workspace-root>/.agents/skills/` (workspace)
- **OpenCode**
    - `~/.config/opencode/skills/` (global)
    - `<workspace-root>/.opencode/skills/` (workspace)
- **Vibe (Mistral AI)**
    - `~/.vibe/skills/` (global)
    - `<workspace-root>/.vibe/skills/` (workspace)

## Supported Platforms Reference

CSkills is supported in the following products:

- **ChatGPT (OpenAI)**:
    - Download ChatGPT: https://chatgpt.com/download/
    - Download Codex: https://openai.com/codex/
    - Docs (Skills): https://developers.openai.com/plugins/concepts/skills
    - Docs (Plugins): https://developers.openai.com/plugins/concepts/plugins
- **Claude (Anthropic)**: https://claude.com/product/claude-code
    - Download Claude: https://claude.com/download
    - Docs (Skills): https://support.claude.com/en/articles/12512180-use-skills-in-claude
    - Docs (Plugins): https://support.claude.com/en/articles/13837440-use-plugins-in-claude
- **Gemini (Google)**
    - Download Antigravity: https://antigravity.google/
    - Download Gemini: https://gemini.google/desktop/
    - Docs (Skills): https://docs.cloud.google.com/gemini/enterprise/docs/skills
- **Vibe (Mistral AI)**:
    - Download Vibe: https://mistral.ai/products/vibe/
    - Docs (Skills): https://docs.mistral.ai/getting-started/quickstarts/vibe-work/create-first-skill
- **OpenCode**: https://opencode.ai/
- And more... https://agentskills.io/clients

# AI Diligence Statement

While developing and maintaining CSkills, I used AI models as tools to streamline documentation, version control, and technical research. **Google's Gemini** model helped write project documentation, served as a skill creator, helping me build and structure the skills CSkills relies on.

I affirm that all AI-assisted content, documentation, and frameworks have undergone human review, evaluation, and adaptation. The final implementation, architecture, and output reflect my decisions, expertise, and intended design. While these AI models provided valuable assistance throughout development, I remain responsible for the project's codebase, accuracy, and overall direction. This disclosure is provided in the spirit of transparency, open-source integrity, and a commitment to acknowledging the collaborative tools utilized in CSkills's creation.
