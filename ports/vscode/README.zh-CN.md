# VS Code 主题

七套主题：Foam、Cappuccino Light、Cappuccino Dark、Dirty、Lungo、Espresso 和 Ristretto。

## 从源码试用

在项目根目录运行：

```sh
code --extensionDevelopmentPath="$(pwd)/ports/vscode" samples
```

PowerShell:

```powershell
code --extensionDevelopmentPath="$PWD/ports/vscode" samples
```

在 Extension Development Host 中打开 **Preferences: Color Theme**（Ctrl+K Ctrl+T），选择 Cappulune 主题。[样例](../../samples/)包含语法示例。

## 安装

从 [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=xswt.cappulune) 安装 **Cappulune**；在 Cursor、Windsurf、Kiro、VSCodium 等 VS Code 系 IDE 中可从 [Open VSX](https://open-vsx.org/extension/xswt/cappulune) 安装。在扩展面板搜索 “Cappulune”，或运行：

```sh
code --install-extension xswt.cappulune
```

需要安装指定版本时，从 [GitHub 最新发布](https://github.com/xswt442-cmd/cappulune/releases/latest)下载 `cappulune-0.0.5.vsix`。在命令面板中选择 **Extensions: Install from VSIX…**，然后选中下载的文件，也可以运行：

```sh
code --install-extension cappulune-0.0.5.vsix
```

打开 **Preferences: Color Theme**，选择一套 Cappulune 主题。

主题包含工作台颜色、TextMate 作用域、语义 token 和终端颜色。注释使用色板中的 `subtext0` 以保证可读性。浅色主题中部分强调色与底色的对比度低于 4.5:1，颜色按设计保留。

[VS Code 颜色主题文档](https://code.visualstudio.com/api/extension-guides/color-theme)。[English](README.md)
