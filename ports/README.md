# Ports

All ports are generated from [the canonical palette](../palettes/cappulune.json).

| Port | Usage |
| --- | --- |
| [VS Code](vscode/) | Six editor and syntax themes |
| [Windows Terminal](windows-terminal/) | Six terminal color schemes |
| [Codex Desktop](codex-desktop/) | Six importable app themes |
| [CSS](css/) | Custom properties for all 26 colors in every variant |

Run `python scripts/generate.py` from the repository root after changing palette data or mappings. Run `python scripts/generate.py --check` to detect stale outputs. Python 3.10+ is sufficient; no packages are required. [简体中文](README.zh-CN.md)
