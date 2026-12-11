# Codex Desktop

Codex Desktop 可以直接导入主题串，不需要安装扩展。

| 风味 | 变体 | 文件 |
| --- | --- | --- |
| Foam | 浅色 | [foam.txt](foam.txt) |
| Cappuccino Light | 浅色 | [cappuccino-light.txt](cappuccino-light.txt) |
| Cappuccino Dark | 深色 | [cappuccino-dark.txt](cappuccino-dark.txt) |
| Dirty | 深色 | [dirty.txt](dirty.txt) |
| Lungo | 深色 | [lungo.txt](lungo.txt) |
| Espresso | 深色 | [espresso.txt](espresso.txt) |
| Ristretto | 深色 | [ristretto.txt](ristretto.txt) |

打开 Codex Desktop → Settings → Appearance。在 **Light theme** 或 **Dark theme** 下点击 **Import**，粘贴对应文件中的完整单行内容。浅色文件只能导入 Light，深色文件只能导入 Dark；变体不匹配时 Codex 会拒绝导入。

主题串控制应用界面、强调色、diff 和 skill 颜色。代码语法高亮仍使用 Codex 内置代码主题（默认 ChatGPT）；这个导入格式不包含自定义语法色。

[themes.json](themes.json) 提供同样的内容，方便工具读取。[English](README.md)
