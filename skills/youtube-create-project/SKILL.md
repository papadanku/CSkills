---
name: youtube-create-project
description: Skill for creating and managing YouTube video projects. Use this skill to duplicate a YouTube video template, initiate a new video project, and edit the script within the template.
metadata:
    content-source: https://github.com/sphinx-themes/sphinx-themes.org
    content-source-license: BSD-2-Clause (https://opensource.org/licenses/BSD-2-Clause)
---

# youtube-create-project

Create YouTube video project folders from the bundled template and update project `script.md` files using the bundled Node.js scripts.

## When to Use

- Initializing a new YouTube video project directory from `assets/youtube-template/`.
- Selecting an upload metadata template (`upload-generic.md`, PR devblogs/gameplay/media, or ReShade devlogs).
- Replacing the contents of an existing project's `script.md`.

## Directory

### Assets (`assets/`)

- Project template (`assets/youtube-template/`):
    - [The script template](assets/youtube-template/script.md): Load when inspecting or drafting the project script format.
    - [The thumbnail template](assets/youtube-template/thumbnail.xcf): GIMP source template copied into new projects.
- Asset folder READMEs (`assets/youtube-template/assets/`):
    - [The audio folder README](assets/youtube-template/assets/audio/README.md): Audio asset placement conventions.
    - [The images folder README](assets/youtube-template/assets/images/README.md): Image asset placement conventions.
    - [The other assets README](assets/youtube-template/assets/other/README.md): Miscellaneous asset placement conventions.
    - [The video folder README](assets/youtube-template/assets/video/README.md): Video asset placement conventions.
- Upload detail templates (`assets/youtube-template/upload-details/`):
    - [The generic upload template](assets/youtube-template/upload-details/upload-generic.md): Default upload metadata template.
    - [The Project Reality devblogs upload template](assets/youtube-template/upload-details/upload-project-reality-devblogs.md): Load for PR devblog videos.
    - [The Project Reality gameplay upload template](assets/youtube-template/upload-details/upload-project-reality-gameplay.md): Load for PR gameplay videos.
    - [The Project Reality media upload template](assets/youtube-template/upload-details/upload-project-reality-media.md): Load for PR media/trailer videos.
    - [The ReShade devlogs upload template](assets/youtube-template/upload-details/upload-reshade-devlogs.md): Load for ReShade devlog videos.

### Scripts (`scripts/`)

- [create-project.cjs](scripts/create-project.cjs): Copies `assets/youtube-template/` to a new project directory and sets `upload.md`.
- [edit-script.cjs](scripts/edit-script.cjs): Replaces `script.md` inside an existing project directory.

## Workflow

### 1. Create a New Video Project

Run [create-project.cjs](scripts/create-project.cjs) with the target directory name and optional upload template filename (defaults to `upload-generic.md`):

```bash
node scripts/create-project.cjs "<NewProjectName>" [upload-template-name.md]
```

- `<NewProjectName>`: Target project folder name (for example, `my-awesome-video`).
- `[upload-template-name.md]`: Optional filename from `assets/youtube-template/upload-details/` (for example, `upload-project-reality-devblogs.md`).

### 2. Edit a Project Script

Run [edit-script.cjs](scripts/edit-script.cjs) to overwrite `script.md`:

```bash
node scripts/edit-script.cjs "<ProjectName>" "<NewScriptContent>"
```

- For long or multi-line scripts containing quotes or special characters, write `script.md` directly instead of passing it through shell quoting.

## Gotchas

- Always quote `<NewProjectName>` and `<NewScriptContent>` when they contain spaces.
- Do not modify files inside `assets/youtube-template/` directly; edit the copied project directory instead.
