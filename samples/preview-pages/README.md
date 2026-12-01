# Scene previews

On Windows, right-click [start.ps1](start.ps1) and choose **Run with PowerShell**. On macOS/Linux, run `bash start.sh`. The script starts a local server, opens the preview in your default browser, and stops the server when you press Enter in the terminal. It uses the first free port from 9193 down to 9000 and prints the selected URL.

To start it manually from the repository root:

```sh
python -m http.server 9193
# OR
python3 -m http.server 9193
```

Then visit `http://localhost:9193/samples/preview-pages/` (adjust the port if you chose another one):

- [index.html](index.html) — a conventional product interface.
- [agent.html](agent.html) — an Agent conversation with tool calls and code output.
- [ide.html](ide.html) — a code editor with file tree, tabs, diagnostics and syntax colors.

Use the variant buttons in the header or append `?variant=<slug>` to the URL. Available values come from `palettes/cappulune.json`.

The pages fetch the canonical palette JSON at runtime and derive CSS custom properties from its current colors. The syntax colors in the IDE scene follow the role mapping in `scripts/generate.py`; code text comes from `samples/`. Do not copy hex values into these pages. [简体中文](README.zh-CN.md)
