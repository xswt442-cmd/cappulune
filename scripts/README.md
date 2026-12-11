# Palette tooling

`python scripts/generate.py` generates all first-party ports (CSS, VS Code, Zed, Codex CLI, Codex Desktop, Cherry Studio, OpenCode Desktop, OpenCode TUI, Claude Code, Gemini CLI, Aider, Windows Terminal, Warp, Ghostty, WezTerm, Kitty and Alacritty) and `assets/palette.svg` from the canonical JSON. `python scripts/generate.py --check` verifies that the generated outputs match the source and checks the color names, hex values and RGB metadata. No third-party Python dependencies are required. [简体中文](README.zh-CN.md)
