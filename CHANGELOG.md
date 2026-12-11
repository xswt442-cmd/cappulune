# Changelog

## Unreleased

## v0.0.5

- Added Cappuccino Light and Cappuccino Dark, completing the six-flavor, seven-variant set.
- Renamed Dirty Dark to Dirty; Dirty Light is replaced by Cappuccino Light.
- Refined Foam into a cooler cream tone and reworked the light and dark semantic color families for clearer syntax separation.
- Reorganized logo assets into `logo/transparent-bg/` and `logo/light-bg/`, with complete icon and logo sizes up to 1024px.
- Updated every port, the preview site and documentation for the new variant set.

## v0.0.4

- Install the four paired OpenCode Desktop themes with the `cappulune` npm plugin, or use the six OpenCode 2 CLI themes. OpenCode 1.x files are available in `ports/opencode/v1/`.
- Added six Codex CLI TextMate themes for code blocks and diffs. The website can now copy the previewed flavor for Codex Desktop.
- Updated Claude Code colors for secondary text, message backgrounds, dividers, and permission prompts.
- Download `cappulune-ports.zip` for the complete collection and installation guides.

## v0.0.3

- Added Agent desktop ports: Codex Desktop (`codex-theme-v1`), Cherry Studio v2.x (public semantic Custom CSS), and OpenCode Desktop (`desktop-theme.json`).
- Added Agent CLI / TUI and editor ports: OpenCode TUI, Claude Code, Gemini CLI, Aider, and Zed (`v0.2.0` single-file bundle).
- Added terminal ports for Warp, Ghostty, WezTerm, Kitty, and Alacritty alongside Windows Terminal.
- Added dark-background app icon assets.
- Updated the showcase site with frosted translucent surfaces, damped sliding controls, and fixed preview text inheritance across mixed light/dark themes.

## v0.0.2

- Grouped syntax colors into three families: Foam and Dirty Light, Dirty Dark, and the three roasts.
- Improved code readability with more distinct type and string colors, stronger comment colors, and dedicated CSS highlighting for selectors and custom properties.
- Softened Dirty Dark's coffee tint and gave Ristretto a near-black background with a hint of warmth.
- Updated the [live preview](https://cappulune.xswt.fyi/) to show the revised syntax colors.

## v0.0.1

### What's Changed

- Introduced Foam, Dirty Light, Dirty Dark, Lungo, Espresso and Ristretto, with 26 colors in each variant.
- Added themes for VS Code, Windows Terminal and CSS.
- Added coding samples and a browser palette preview.
- Added the Cappulune brand logo in PNG, WebP and ICO formats.

### A Closer Look

![The first six Cappulune variants](https://raw.githubusercontent.com/xswt442-cmd/cappulune/v0.0.1/assets/palette.svg)

Download the corresponding file from this release and follow the installation instructions for [VS Code](https://github.com/xswt442-cmd/cappulune/tree/v0.0.1/ports/vscode), [Windows Terminal](https://github.com/xswt442-cmd/cappulune/tree/v0.0.1/ports/windows-terminal), or [CSS](https://github.com/xswt442-cmd/cappulune/tree/v0.0.1/ports/css). The palette JSON contains the source values for all six variants.

Some accents in the light variants have a contrast ratio below 4.5:1 against the base color.
