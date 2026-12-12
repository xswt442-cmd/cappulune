<p align="center">
  <img src="logo/transparent-bg/cappulune-logo-256.png" alt="Cappulune" width="136">
</p>

<h1 align="center">Cappulune</h1>

<p align="center"><em>Cappuccino &amp; Lune</em></p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#flavors">风味</a> ·
  <a href="site/">预览示例</a> ·
  <a href="#ports">安装使用</a>
</p>

<p align="center">
  <a href="#flavors"><img src="https://img.shields.io/badge/FLAVORS-7%20variants-A8C29F?style=for-the-badge&amp;labelColor=251E1A" alt="7 variants" height="26"></a>
  <a href="palettes/cappulune.json"><img src="https://img.shields.io/badge/PALETTE-26%20colors-B4B0CE?style=for-the-badge&amp;labelColor=251E1A" alt="26 colors" height="26"></a>
  <a href="https://github.com/xswt442-cmd/cappulune/releases/latest"><img src="https://img.shields.io/github/v/release/xswt442-cmd/cappulune?label=RELEASE&amp;style=for-the-badge&amp;labelColor=251E1A&amp;color=E4CC93" alt="最新发布" height="26"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/LICENSE-MIT-DDAC86?style=for-the-badge&amp;labelColor=251E1A" alt="MIT License" height="26"></a>
</p>

<br>

## 🌙 Intro

`Cappulune` 是一套为深夜与长时间阅读设计的低眩光暖色配色。从“奶泡”般的浅米色过渡到“浓缩咖啡”般的深棕，保留暖意，同时压低刺眼的眩光。

## ☕ Flavors

<p align="center">
  <img src="assets/palette.svg" alt="Cappulune flavors" width="680">
</p>

六种风味，七套配色；Cappuccino 提供浅色与深色两套，`Dirty` 是独立的深色变体。

- [完整色板](palettes/cappulune.json) — 查看七套配色的全部色值
- [预览与代码样例](samples/) — 查看不同风味下的界面与代码渲染效果
- [配色说明](palettes/) — 对比度取舍与用色原则

## 🧰 Ports

| 平台 | 使用方式 |
| --- | --- |
| [VS Code](ports/vscode/) | 从 [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=xswt.cappulune) 或 [Open VSX](https://open-vsx.org/extension/xswt/cappulune)（Cursor、Windsurf、Kiro 等 VS Code 系 IDE）安装，也可从[最新发布](https://github.com/xswt442-cmd/cappulune/releases/latest)下载 VSIX |
| [Zed](ports/zed/) | 将 `cappulune.json` 复制到 `~/.config/zed/themes/` |
| [Codex Desktop](ports/codex-desktop/) | 在 Settings → Appearance 中导入对应主题串 |
| [Codex CLI](ports/codex-cli/) | 七套代码块和 diff 高亮主题，通过 `/theme` 选择 |
| [Cherry Studio](ports/cherry-studio/) | 将对应 CSS 粘贴到 设置 → 外观 → 自定义 CSS |
| [OpenCode（TUI）](ports/opencode/) | 将 JSON 主题复制到 `~/.config/opencode/themes/` |
| [OpenCode Desktop](ports/opencode-desktop/) | 通过 `cappulune` npm 插件安装五组深浅配色 |
| [Claude Code](ports/claude-code/) | 将 JSON 主题复制到 `~/.claude/themes/` |
| [Gemini CLI](ports/gemini-cli/) | 将 `ui.customThemes` 合并到 `~/.gemini/settings.json` |
| [Aider](ports/aider/) | 将对应 YAML 片段合并到 `~/.aider.conf.yml` |
| [终端全家桶](ports/) | 覆盖 [Windows Terminal](ports/windows-terminal/)、[Warp](ports/warp/)、[Ghostty](ports/ghostty/)、[WezTerm](ports/wezterm/)、[Kitty](ports/kitty/) 与 [Alacritty](ports/alacritty/) |
| [CSS](ports/css/) | 直接引入对应的 CSS 变量表 |

> 浅色变体的部分强调色对比度低于 4.5:1。当前保留设计原色，请在实际界面中检查搭配。

运行 `npm install cappulune` 安装色板。通过 `cappulune/cappulune.css` 引入 CSS 变量，或通过 `cappulune/palette.json` 读取七套色板数据。

## 🔗 Links

[CHANGELOG](CHANGELOG.md) · [CONTRIBUTING](.github/CONTRIBUTING.md) · [Logo](logo/) · [MIT License](LICENSE)

<br>

<p align="center"><em>敬晚安。</em></p>
