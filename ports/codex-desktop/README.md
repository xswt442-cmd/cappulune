# Codex Desktop

Codex Desktop imports themes directly from Settings → Appearance. This port is not an extension.

| Flavor | Variant | File |
| --- | --- | --- |
| Foam | Light | [foam.txt](foam.txt) |
| Cappuccino Light | Light | [cappuccino-light.txt](cappuccino-light.txt) |
| Cappuccino Dark | Dark | [cappuccino-dark.txt](cappuccino-dark.txt) |
| Dirty | Dark | [dirty.txt](dirty.txt) |
| Lungo | Dark | [lungo.txt](lungo.txt) |
| Espresso | Dark | [espresso.txt](espresso.txt) |
| Ristretto | Dark | [ristretto.txt](ristretto.txt) |

Open Codex Desktop → Settings → Appearance. Click **Import** under **Light theme** or **Dark theme**, then paste the entire single-line value from the matching file. Import a light file only into the Light slot and a dark file only into the Dark slot; Codex rejects a variant mismatch.

The theme string controls the app chrome, accent, diff colors and skill color. Code syntax uses the selected built-in Codex code theme (the default is ChatGPT); this import format does not carry custom syntax colors.

[themes.json](themes.json) contains the same values for tooling. [简体中文](README.zh-CN.md)
