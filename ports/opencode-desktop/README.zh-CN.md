# OpenCode Desktop

遵循 `anomalyco/opencode` 官方 `desktop-theme.schema.json`（`$schema: https://opencode.ai/desktop-theme.json`）的桌面端主题 JSON。由于 OpenCode Desktop 要求每个主题文件同时包含 `light` 与 `dark` 两套变体，七套 Cappulune 变体按五组双模文件提供：

| 主题 | 浅色 | 深色 | 文件 |
| --- | --- | --- | --- |
| Cappulune Cappuccino | Cappuccino Light | Cappuccino Dark | [cappulune-cappuccino.json](cappulune-cappuccino.json) |
| Cappulune Dirty | Foam | Dirty | [cappulune-dirty.json](cappulune-dirty.json) |
| Cappulune Lungo | Foam | Lungo | [cappulune-lungo.json](cappulune-lungo.json) |
| Cappulune Espresso | Foam | Espresso | [cappulune-espresso.json](cappulune-espresso.json) |
| Cappulune Ristretto | Foam | Ristretto | [cappulune-ristretto.json](cappulune-ristretto.json) |

在 OpenCode Desktop 2.x 的全局 `opencode.json` 或 `opencode.jsonc` 中，将 `"cappulune@0.0.5"` 加入 `plugins` 数组。重新打开应用，在 **Settings → Appearance → Theme** 选择风味。

如果使用 OpenCode 终端 TUI，请改用 [ports/opencode](../opencode/)。[English](README.md)
