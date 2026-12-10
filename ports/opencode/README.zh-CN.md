# OpenCode（TUI）

六套符合 `https://opencode.ai/theme.json` 格式（`defs` + `theme`）的 OpenCode 终端主题文件。

| 风味 | 模式 | 文件 |
| --- | --- | --- |
| Foam | 浅色 | [cappulune-foam.json](cappulune-foam.json) |
| Dirty Light | 浅色 | [cappulune-dirty-light.json](cappulune-dirty-light.json) |
| Dirty Dark | 深色 | [cappulune-dirty-dark.json](cappulune-dirty-dark.json) |
| Lungo | 深色 | [cappulune-lungo.json](cappulune-lungo.json) |
| Espresso | 深色 | [cappulune-espresso.json](cappulune-espresso.json) |
| Ristretto | 深色 | [cappulune-ristretto.json](cappulune-ristretto.json) |

将需要的 JSON 文件复制到 `~/.config/opencode/themes/`（Windows 为 `%USERPROFILE%\.config\opencode\themes\`，或项目内 `.opencode/themes/`），然后在 OpenCode 中执行 `/theme` 切换，或在 `opencode.json` 中设置 `"theme": "cappulune-dirty-dark"`。

桌面端请参见 [ports/opencode-desktop](../opencode-desktop/)。[English](README.md)
