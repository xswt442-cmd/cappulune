# VS Code 主题

六套主题：Foam、Dirty Light、Dirty Dark、Lungo、Espresso 和 Ristretto。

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

## 本地安装

在此目录中使用 VS Code 扩展打包工具打包（需要 Node.js 和 npm）：

```sh
npx --yes @vscode/vsce package --no-dependencies
code --install-extension cappulune-0.1.0.vsix
```

该扩展包没有发布到 Marketplace。VSIX 是本地构建产物。

主题包含工作台颜色、TextMate 作用域、语义 token 和终端颜色。注释使用色板中的 `subtext0` 以保证可读性。浅色主题中部分强调色与底色的对比度低于 4.5:1，颜色按设计保留。

[VS Code 颜色主题文档](https://code.visualstudio.com/api/extension-guides/color-theme)。[English](README.en.md)
