# 场景预览

Windows 下右键 [start.ps1](start.ps1)，选择 **Run with PowerShell**。macOS/Linux 下运行 `bash start.sh`。脚本会启动本地服务器、用默认浏览器打开预览，并在终端按 Enter 后停止服务器。它会从 9193 向下寻找第一个空闲端口，最低到 9000，并打印实际地址。

也可以在项目根目录手动启动：

```sh
python -m http.server 9193
# OR
python3 -m http.server 9193
```

然后访问 `http://localhost:9193/samples/preview-pages/`（手动选择其他端口时请相应调整）：

- [index.html](index.html) — 常规产品界面。
- [agent.html](agent.html) — 包含工具调用和代码输出的 Agent 对话。
- [ide.html](ide.html) — 带文件树、标签页、诊断信息和语法颜色的代码编辑器。

使用顶部的变体按钮，或在 URL 后追加 `?variant=<slug>`。可用值来自 `palettes/cappulune.json`。

页面在运行时读取权威配色 JSON，并根据当前颜色生成 CSS 自定义属性。IDE 场景的语法颜色遵循 `scripts/generate.py` 的角色映射，代码文本来自 `samples/`。不要在这些页面中复制十六进制色值。[English](README.en.md)
