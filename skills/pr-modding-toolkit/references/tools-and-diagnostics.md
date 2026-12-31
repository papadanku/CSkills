# Tools, Debugger, and Diagnostics

Grounded in RealityDocs (`devtools/tools-and-resources.rst`, `troubleshooting/running-the-debugger.rst`, and `troubleshooting/common-issues.rst`).

## Modding Tools and Languages

- **Languages used in PR:BF2**:
    - **CON/Tweak/Inc/AI**: Object templates, HUD, materials, level logic, and bot AI.
    - **Python 2.7**: Gameplay mechanics and game modes in `mods/pr_repo/python/game/`.
    - **C# (`.csx`)**: Build automation and PRBuild tooling.
    - **HLSL (SM3.0 / D3D9)**: RealityShaders in `shaders/`, `shaders_high/`, and `shaders_low/`.
    - **PowerShell & Regex**: Batch auditing and large-scale refactors (for example `fetchVars.ps1` in `pr_repo`).
    - **reStructuredText (`.rst`)**: RealityDocs technical documentation.
- **Texture and 3D asset tools**:
    - **BF MeshViewer**: Inspect BF2 meshes without opening the BF2 Editor.
    - **bf2-blender**: Import/export skeletons, animations, static, skinned, bundled, and collision meshes.
    - **vBF2/PR 3dsMax Tools**: Lightmaps, animations, and legacy export workflows.
    - **AMD Compressonator / Texconv**: Generate mipmaps and compress/transcode `.dds` textures.
    - **FindBad3dSounds.exe**: Audit 3D sound configurations from the `pr_repo` root.
- **Terrain and map packaging**:
    - **BF2 TPaint**, **Secondary Heightmap Generator**, and **Terrain Patch Grid**.
    - **Map Build Script**: Packs maps into `client.zip` and `server.zip`.

## Running the PR Debugger

1. Extract the Debugger files into the main Project Reality BF2 directory and the modified menu files into `mods/pr_edit/content` (after BF2 Editor setup).
2. Right-click **PLAY** in the PR launcher and choose **Launch Debugger**.
3. Create an offline profile and use **Convert Profile** to turn it into a debugger profile.
4. In launcher **Options**, lower resolution and **disable fullscreen** (windowed mode shows critical error dialogs in addition to writing logs).
5. Launch the debugger again with the converted profile.

During loading in windowed mode, recurring texture-coordinate error popups can usually be ignored (click Continue).

## Reading Logs

- **BF2 Debugger logs**: Saved in `mods/pr/logs` (or `mods/pr_repo/Logs` in the dev repo).
    - **Debug log**: Verbose activity trace containing `Debug`, `Warning`, `Error`, and `Assert` lines.
    - **BFLog**: Standard error summary focused on errors.
    - Do **not** inspect only the final line. Collision mesh and template errors frequently appear earlier in the Debug log before the eventual crash.
- **Python error log**: `settings/python_errors_vRepo.log` captures server-side Python 2.7 tracebacks.
- **Engine script log**: `RealityScript.log` in the `pr_repo` root records script engine diagnostics.
- **Duplicate object reports**: `prbuild_output/FindDuplicateObjects-Core.txt` and `prbuild_output/FindDuplicateObjects-Levels.txt`.

## Common Runtime Issues

- **RendDX9 error on Intel Core (11th gen+), N-series, Pentium G7xxx, or Intel Arc**: Force `prbf2.exe` to use the discrete GPU in Windows Graphics Settings, or update the Intel Xe/Arc driver.
- **`memory.dll` crashes after long sessions**: Experimental workaround is DXVK with `d3d9.deviceLossOnFocusLoss = True`.
- **No audio**: Disable positional audio in Mumble or switch to a wired USB/analog audio device.
- **Infinite black screen**: Check antivirus exclusions and test with an offline profile to rule out network issues.
- **Stuck on "Joining Server"**: Test wired Ethernet/VPN and confirm PR is installed on an internal NTFS drive.
