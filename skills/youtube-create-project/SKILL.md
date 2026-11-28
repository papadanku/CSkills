---
name: youtube-create-project
description: Skill for creating and managing YouTube video projects. Use this skill to duplicate a YouTube video template, initiate a new video project, and edit the script within the template.
metadata:
  content-source: https://github.com/sphinx-themes/sphinx-themes.org
  content-source-license: BSD-2-Clause (https://opensource.org/licenses/BSD-2-Clause)
---

# YouTube Video Creator Skill

This skill provides functionality for managing YouTube video projects, including creating new projects from a template and editing their scripts.

## Bundled Files

- `assets/youtube-template/`
  - [Script Template](assets/youtube-template/script.md)
  - [Thumbnail Template](assets/youtube-template/thumbnail.xcf)
  - `assets/youtube-template/assets/`
    - [Audio README](assets/youtube-template/assets/audio/README.md)
    - [Images README](assets/youtube-template/assets/images/README.md)
    - [Other README](assets/youtube-template/assets/other/README.md)
    - [Video README](assets/youtube-template/assets/video/README.md)
  - `assets/youtube-template/upload-details/` (pre-defined video details and descriptions)
    - [Generic Upload Template](assets/youtube-template/upload-details/upload-generic.md)
    - [Project Reality Devblogs Upload Template](assets/youtube-template/upload-details/upload-project-reality-devblogs.md)
    - [Project Reality Gameplay Upload Template](assets/youtube-template/upload-details/upload-project-reality-gameplay.md)
    - [Project Reality Media Upload Template](assets/youtube-template/upload-details/upload-project-reality-media.md)
    - [ReShade Devlogs Upload Template](assets/youtube-template/upload-details/upload-reshade-devlogs.md)
- `scripts/`
  - [create_project.cjs](scripts/create_project.cjs)
  - [edit_script.cjs](scripts/edit_script.cjs)

## Usage

### 1. Create a New Video Project

To create a new YouTube video project based on the standard template, use [create_project.cjs](scripts/create_project.cjs). This will duplicate the `youtube-template` from the skill's assets to a new directory and copy a specified upload detail template into the new project as `upload.md`. If no upload template is specified, the [Generic Upload Template](assets/youtube-template/upload-details/upload-generic.md) will be used by default.

**Command:**

```bash
node scripts/create_project.cjs <NewProjectName> [upload-template-name.md]
```
- `<NewProjectName>`: The desired name for your new video project directory (e.g., `My Awesome Video`).
- `[upload-template-name.md]`: (Optional) The filename of the upload detail template to use from the `upload-details` directory (e.g., `upload-project-reality-devblogs.md`).

### 2. Edit a Video Project Script

To edit the `script.md` file of an existing YouTube video project, use [edit_script.cjs](scripts/edit_script.cjs).

**Command:**

```bash
node scripts/edit_script.cjs <ProjectName> "<NewScriptContent>"
```

- `<ProjectName>`: The name of the existing video project (e.g., `My Awesome Video`).
- `<NewScriptContent>`: The entire new content for the `script.md` file, enclosed in double quotes. Be careful with special characters and newlines within the string. For complex edits, it might be better to read the file, modify it programmatically, and then write it back.
