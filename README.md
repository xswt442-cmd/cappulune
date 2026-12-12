<p align="center">
  <img src="logo/transparent-bg/cappulune-logo-256.png" alt="Cappulune" width="136">
</p>

<h1 align="center">Cappulune</h1>

<p align="center"><em>Cappuccino &amp; Lune</em></p>

<p align="center">
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="#flavors">Flavors</a> ·
  <a href="site/">Previews</a> ·
  <a href="#ports">Install</a>
</p>

<p align="center">
  <a href="#flavors"><img src="https://img.shields.io/badge/FLAVORS-7%20variants-A8C29F?style=for-the-badge&amp;labelColor=251E1A" alt="7 variants" height="26"></a>
  <a href="palettes/cappulune.json"><img src="https://img.shields.io/badge/PALETTE-26%20colors-B4B0CE?style=for-the-badge&amp;labelColor=251E1A" alt="26 colors" height="26"></a>
  <a href="https://github.com/xswt442-cmd/cappulune/releases/latest"><img src="https://img.shields.io/github/v/release/xswt442-cmd/cappulune?label=RELEASE&amp;style=for-the-badge&amp;labelColor=251E1A&amp;color=E4CC93" alt="Latest release" height="26"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/LICENSE-MIT-DDAC86?style=for-the-badge&amp;labelColor=251E1A" alt="MIT License" height="26"></a>
</p>

<br>

## 🌙 Intro

`Cappulune` is a low-glare warm palette for late nights and long reading sessions. It moves from milk-foam cream to deep espresso brown, keeping the warmth while reducing sharp glare.

## ☕ Flavors

<p align="center">
  <img src="assets/palette.svg" alt="Cappulune flavors" width="680">
</p>

Six flavors, seven variants. Cappuccino comes in light and dark; `Dirty` is a separate dark variant.

- [Full palette](palettes/cappulune.json) — every color value across all seven variants
- [Previews and samples](samples/) — interface and syntax rendering in different flavors
- [Palette notes](palettes/) — contrast trade-offs and color choices

## 🧰 Ports

| Platform | Usage |
| --- | --- |
| [VS Code](ports/vscode/) | Install from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=xswt.cappulune) or [Open VSX](https://open-vsx.org/extension/xswt/cappulune) (Cursor, Windsurf, Kiro and other VS Code forks), or use the VSIX from the [latest release](https://github.com/xswt442-cmd/cappulune/releases/latest) |
| [Zed](ports/zed/) | Copy `cappulune.json` into `~/.config/zed/themes/` |
| [Codex Desktop](ports/codex-desktop/) | Import the matching theme string in Settings → Appearance |
| [Codex CLI](ports/codex-cli/) | Seven code and diff themes available through `/theme` |
| [Cherry Studio](ports/cherry-studio/) | Paste the matching CSS into Settings → Appearance → Custom CSS |
| [OpenCode (TUI)](ports/opencode/) | Copy JSON theme(s) into `~/.config/opencode/themes/` |
| [OpenCode Desktop](ports/opencode-desktop/) | Install five light/dark pairs with the `cappulune` npm plugin |
| [Claude Code](ports/claude-code/) | Copy JSON theme(s) into `~/.claude/themes/` |
| [Gemini CLI](ports/gemini-cli/) | Merge `ui.customThemes` into `~/.gemini/settings.json` |
| [Aider](ports/aider/) | Merge the matching YAML snippet into `~/.aider.conf.yml` |
| [Terminals](ports/) | Schemes for [Windows Terminal](ports/windows-terminal/), [Warp](ports/warp/), [Ghostty](ports/ghostty/), [WezTerm](ports/wezterm/), [Kitty](ports/kitty/) and [Alacritty](ports/alacritty/) |
| [CSS](ports/css/) | Include the matching CSS custom properties |

Install the palette with `npm install cappulune`. Use `cappulune/cappulune.css` for the CSS variables or `cappulune/palette.json` for the seven palettes as data.

> Some accents in the light variants fall below 4.5:1 contrast. The designed colors are retained; check combinations in the actual interface.

## 🔗 Links

[Changelog](CHANGELOG.md) · [Contributing](.github/CONTRIBUTING.md) · [Logo](logo/) · [MIT License](LICENSE)

<br>

<p align="center"><em>To a good night.</em></p>
