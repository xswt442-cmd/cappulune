# Cappulune for VS Code

Six themes: Foam, Dirty Light, Dirty Dark, Lungo, Espresso and Ristretto.

## Try from source

From the repository root:

```sh
code --extensionDevelopmentPath="$(pwd)/ports/vscode" samples
```

PowerShell:

```powershell
code --extensionDevelopmentPath="$PWD/ports/vscode" samples
```

In the Extension Development Host, open **Preferences: Color Theme** (Ctrl+K Ctrl+T) and select a Cappulune theme. The [samples](https://github.com/xswt442-cmd/cappulune/tree/main/samples) contain syntax examples.

## Install locally

From this directory, package the theme with VS Code's extension packager (requires Node.js and npm):

```sh
npx --yes @vscode/vsce package --no-dependencies
code --install-extension cappulune-0.1.0.vsix
```

The package is not published to the Marketplace. The VSIX is a local build artifact.

The themes include workbench colors, TextMate scopes, semantic tokens and terminal colors. Comments use the palette's `subtext0` for readability. Some accents in the light themes have less than 4.5:1 contrast on the base; the colors are retained as designed.

[VS Code color theme documentation](https://code.visualstudio.com/api/extension-guides/color-theme).
