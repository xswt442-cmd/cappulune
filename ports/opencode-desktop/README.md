# OpenCode Desktop

Desktop theme JSON files following the `anomalyco/opencode` `desktop-theme.schema.json` contract (`$schema: https://opencode.ai/desktop-theme.json`). Because OpenCode Desktop requires both `light` and `dark` variants in every file, the six Cappulune flavors are paired into four dual-mode themes:

| Theme | Light | Dark | File |
| --- | --- | --- | --- |
| Cappulune Dirty | Dirty Light | Dirty Dark | [cappulune-dirty.json](cappulune-dirty.json) |
| Cappulune Lungo | Foam | Lungo | [cappulune-lungo.json](cappulune-lungo.json) |
| Cappulune Espresso | Foam | Espresso | [cappulune-espresso.json](cappulune-espresso.json) |
| Cappulune Ristretto | Foam | Ristretto | [cappulune-ristretto.json](cappulune-ristretto.json) |

OpenCode Desktop currently bundles built-in themes at build time and does not auto-load `~/.config/opencode/themes/` like OpenCode TUI does. Use these JSON files either by registering them through an `@opencode/plugin/gui` plugin (`ctx.add(Theme, theme)`) or when contributing built-in themes to upstream `anomalyco/opencode`.

For the terminal TUI (`~/.config/opencode/themes/`), use [ports/opencode](../opencode/) instead. [简体中文](README.zh-CN.md)
