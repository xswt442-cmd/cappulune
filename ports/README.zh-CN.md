# 平台移植

所有移植版本都由[权威配色](../palettes/cappulune.json)生成。

| 移植 | 类别 | 用途 |
| --- | --- | --- |
| [VS Code](vscode/) | 编辑器 / IDE | 六套编辑器与语法主题（兼容 Cursor、Windsurf、Kiro 等） |
| [Zed](zed/) | 编辑器 / Agent | 包含全部六套风味的单文件 `v0.2.0` JSON 主题包 |
| [Codex Desktop](codex-desktop/) | Agent 桌面端 | 六套可导入的应用主题串 |
| [Codex CLI](codex-cli/) | Agent CLI / TUI | 六套代码块和 diff 高亮主题，通过 `/theme` 选择 |
| [Cherry Studio](cherry-studio/) | Agent 桌面端 | 适用于 Cherry Studio v2.x 的自定义 CSS（6 套单变体 + 2 套亮暗配对） |
| [OpenCode Desktop](opencode-desktop/) | Agent 桌面端 | 通过 `cappulune` npm 插件安装四组深浅配色 |
| [OpenCode（TUI）](opencode/) | Agent CLI / TUI | 六套 `~/.config/opencode/themes/` 主题 JSON |
| [Claude Code](claude-code/) | Agent CLI / TUI | 六套 `~/.claude/themes/` 自定义主题 JSON |
| [Gemini CLI](gemini-cli/) | Agent CLI / TUI | 适用于 `~/.gemini/settings.json` 的 `ui.customThemes` 片段 |
| [Aider](aider/) | Agent CLI / TUI | 六套 `.aider.conf.yml` 配色片段 |
| [Windows Terminal](windows-terminal/) | 终端 | 六套终端配色方案 |
| [Warp](warp/) | 终端 | 六套 YAML 主题 |
| [Ghostty](ghostty/) | 终端 | 六套 Ghostty 主题文件 |
| [WezTerm](wezterm/) | 终端 | 六套独立 TOML 配色方案 |
| [Kitty](kitty/) | 终端 | 六套 `.conf` 主题文件 |
| [Alacritty](alacritty/) | 终端 | 六套 TOML 配色文件 |
| [CSS](css/) | Web / 变量 | 每套变体全部 26 个颜色与语法角色的自定义属性 |

修改配色数据或映射后，在项目根目录运行 `python scripts/generate.py`。运行 `python scripts/generate.py --check` 可检查生成文件是否过期。需要 Python 3.10+，无需安装第三方包。[English](README.md)
