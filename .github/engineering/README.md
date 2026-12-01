# Engineering notes

Cappulune is a design project with a small amount of supporting code. Add infrastructure when it solves a real problem.

- Keep personal paths, machine-specific scripts, credentials, temporary experiments and agent logs out of tracked files. Portable project scripts are welcome.
- Describe actual designs and supported features. Keep approved colors and brand assets intact unless the maintainer approves a change.
- Documentation should help its reader. No mandatory hierarchy, translations, section counts or prose linting.
- Use small Conventional Commits. Direct pushes to main or dev are allowed when authorized; pull requests are optional.
- Changelog entries describe meaningful user-visible changes under **What's Changed**. Use an optional **A Closer Look**, screenshots, compatibility notes or other headings when useful. No mandatory Added/Fixed/Improved categories.
- Check color data, generated files and actual visual results when relevant. Report limitations honestly; do not invent accessibility or platform support claims.

## Releases

The [CI workflow](../workflows/ci.yml) checks the generated ports, builds the site, and checks npm packaging. It uploads the VSIX and palette files as an Actions artifact. Install the VSIX from a successful run to test the themes before releasing.

Set the VS Code extension version in [the generator](../../scripts/generate.py) and the npm version in [the package manifest](../../package.json). Regenerate the ports and add a version heading such as `## v0.0.1` to [the changelog](../../CHANGELOG.md). After the release commit passes CI, push the matching tag. The [release workflow](../workflows/release.yml) uses that changelog section as the release notes and attaches the VSIX, Windows Terminal schemes, CSS and palette JSON.

Configure Trusted Publishing for `xswt442-cmd/cappulune` and `publish.yml` in each registry, leaving the environment field blank. Once the GitHub Release is public, run the [publish workflow](../workflows/publish.yml) from `main`, enter the release tag, and select a registry. Marketplace publishes the VSIX from GitHub. npm publishes the package from the tag.

See [AGENTS.md](../../AGENTS.md) for the repository entry point. [简体中文](README.zh-CN.md)
