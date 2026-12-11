# Ports

All ports are generated from [the canonical palette](../palettes/cappulune.json).

| Port | Category | Usage |
| --- | --- | --- |
| [VS Code](vscode/) | Editor / IDE | Six editor and syntax themes (also works in Cursor, Windsurf, Kiro, etc.) |
| [Zed](zed/) | Editor / Agent | Single `v0.2.0` JSON bundle with all six variants |
| [Codex Desktop](codex-desktop/) | Agent Desktop | Six importable app theme strings |
| [Codex CLI](codex-cli/) | Agent CLI / TUI | Six code and diff themes available through `/theme` |
| [Cherry Studio](cherry-studio/) | Agent Desktop | Custom CSS variables for Cherry Studio v2.x (6 flavors + 2 light/dark pairs) |
| [OpenCode Desktop](opencode-desktop/) | Agent Desktop | Install four light/dark pairs with the `cappulune` npm plugin |
| [OpenCode (TUI)](opencode/) | Agent CLI / TUI | Six `theme.json` files for `~/.config/opencode/themes/` |
| [Claude Code](claude-code/) | Agent CLI / TUI | Six custom theme JSON files for `~/.claude/themes/` |
| [Gemini CLI](gemini-cli/) | Agent CLI / TUI | `ui.customThemes` JSON snippets for `~/.gemini/settings.json` |
| [Aider](aider/) | Agent CLI / TUI | Six `.aider.conf.yml` color snippets |
| [Windows Terminal](windows-terminal/) | Terminal | Six terminal color schemes |
| [Warp](warp/) | Terminal | Six YAML themes |
| [Ghostty](ghostty/) | Terminal | Six Ghostty theme files |
| [WezTerm](wezterm/) | Terminal | Six standalone TOML color schemes |
| [Kitty](kitty/) | Terminal | Six `.conf` theme files |
| [Alacritty](alacritty/) | Terminal | Six TOML color files |
| [CSS](css/) | Web / Tokens | Custom properties for all 26 colors and syntax tokens in every variant |

Run `python scripts/generate.py` from the repository root after changing palette data or mappings. Run `python scripts/generate.py --check` to detect stale outputs. Python 3.10+ is sufficient; no packages are required. [简体中文](README.zh-CN.md)
