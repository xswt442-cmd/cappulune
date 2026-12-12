# Cappulune for VS Code

Seven themes: Foam, Cappuccino Light, Cappuccino Dark, Dirty, Lungo, Espresso and Ristretto.

## Try from source

From the repository root:

```sh
code --extensionDevelopmentPath="$(pwd)/ports/vscode" samples
```

PowerShell:

```powershell
code --extensionDevelopmentPath="$PWD/ports/vscode" samples
```

In the Extension Development Host, open **Preferences: Color Theme** (Ctrl+K Ctrl+T) and select a Cappulune theme. The [samples](../../samples/) contain syntax examples.

## Install

Install **Cappulune** from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=xswt.cappulune), or from [Open VSX](https://open-vsx.org/extension/xswt/cappulune) in Cursor, Windsurf, Kiro, VSCodium and other VS Code forks. Search for "Cappulune" in the Extensions view, or run:

```sh
code --install-extension xswt.cappulune
```

To install a specific build, download `cappulune-0.0.5.vsix` from the [latest GitHub release](https://github.com/xswt442-cmd/cappulune/releases/latest). In the Command Palette, choose **Extensions: Install from VSIX…** and select the file, or run:

```sh
code --install-extension cappulune-0.0.5.vsix
```

Select a Cappulune theme under **Preferences: Color Theme**.

The themes include workbench colors, TextMate scopes, semantic tokens and terminal colors. Comments use the palette's `subtext0` for readability. Some accents in the light themes have less than 4.5:1 contrast on the base; the colors are retained as designed.

[VS Code color theme documentation](https://code.visualstudio.com/api/extension-guides/color-theme). [简体中文](README.zh-CN.md)
