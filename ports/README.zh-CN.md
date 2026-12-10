# 平台移植

所有移植版本都由[权威配色](../palettes/cappulune.json)生成。

| 移植 | 用途 |
| --- | --- |
| [VS Code](vscode/) | 六套编辑器与语法主题 |
| [Windows Terminal](windows-terminal/) | 六套终端配色方案 |
| [Codex Desktop](codex-desktop/) | 六套可导入的应用主题 |
| [CSS](css/) | 每套变体全部 26 个颜色的自定义属性 |

修改配色数据或映射后，在项目根目录运行 `python scripts/generate.py`。运行 `python scripts/generate.py --check` 可检查生成文件是否过期。需要 Python 3.10+，无需安装第三方包。[English](README.md)
