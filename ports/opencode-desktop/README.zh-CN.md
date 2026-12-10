# OpenCode Desktop

遵循 `anomalyco/opencode` 官方 `desktop-theme.schema.json`（`$schema: https://opencode.ai/desktop-theme.json`）的桌面端主题 JSON。由于 OpenCode Desktop 要求每个主题文件同时包含 `light` 与 `dark` 两套变体，六套 Cappulune 风味按四组双模文件提供：

| 主题 | 浅色 | 深色 | 文件 |
| --- | --- | --- | --- |
| Cappulune Dirty | Dirty Light | Dirty Dark | [cappulune-dirty.json](cappulune-dirty.json) |
| Cappulune Lungo | Foam | Lungo | [cappulune-lungo.json](cappulune-lungo.json) |
| Cappulune Espresso | Foam | Espresso | [cappulune-espresso.json](cappulune-espresso.json) |
| Cappulune Ristretto | Foam | Ristretto | [cappulune-ristretto.json](cappulune-ristretto.json) |

当前 OpenCode Desktop 在构建期打包内置主题，暂不自动扫描 `~/.config/opencode/themes/`。这些 JSON 适用于通过实验性 `@opencode/plugin/gui` 插件（`ctx.add(Theme, theme)`）注册加载，或提交至上游 `anomalyco/opencode` 收录。

如果使用 OpenCode 终端 TUI，请改用 [ports/opencode](../opencode/)。[English](README.md)
