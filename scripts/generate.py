"""Generate the first-party ports from the canonical palette. Python 3.10+, no dependencies."""

import argparse
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ACCENTS = "rosewater flamingo pink mauve red maroon peach yellow green teal sky sapphire blue lavender".split()
NEUTRALS = "text subtext1 subtext0 overlay2 overlay1 overlay0 surface2 surface1 surface0 base mantle crust".split()
HEX = re.compile(r"#[0-9A-Fa-f]{6}")
CODEX_CODE_THEME = "codex"
CODEX_ACCENTS = {
    "foam": "blue",
    "dirty-light": "blue",
    "dirty-dark": "teal",
    "lungo": "blue",
    "espresso": "blue",
    "ristretto": "blue",
}


def read_palette():
    data = json.loads((ROOT / "palettes/cappulune.json").read_text(encoding="utf-8"))
    variants = data["variants"]
    if not variants:
        raise ValueError("No variants")
    for slug, variant in variants.items():
        if not re.fullmatch(r"[a-z]+(?:-[a-z]+)*", slug):
            raise ValueError(f"Invalid variant: {slug}")
        if variant["mode"] not in ("light", "dark") or variant["dark"] != (variant["mode"] == "dark"):
            raise ValueError(f"Invalid mode: {slug}")
        if set(variant["colors"]) != set(ACCENTS + NEUTRALS):
            raise ValueError(f"Unexpected color names: {slug}")
        if not HEX.fullmatch(variant["commentForeground"]):
            raise ValueError(f"Invalid comment foreground: {slug}")
        for name, entry in variant["colors"].items():
            value = entry["hex"]
            if not HEX.fullmatch(value):
                raise ValueError(f"Invalid hex: {slug}/{name}")
            rgb = [int(value[i:i+2], 16) for i in (1, 3, 5)]
            if rgb != [entry["rgb"][channel] for channel in ("r", "g", "b")]:
                raise ValueError(f"RGB mismatch: {slug}/{name}")
    return variants


def dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def ansi(c, dark):
    roles = {
        "black": "surface2" if dark else "text",
        "red": "red", "green": "green", "yellow": "yellow",
        "blue": "blue", "purple": "mauve", "cyan": "teal",
        "white": "subtext1" if dark else "subtext0",
        "brightBlack": "overlay2", "brightRed": "maroon", "brightGreen": "green",
        "brightYellow": "peach", "brightBlue": "sapphire", "brightPurple": "pink",
        "brightCyan": "sky", "brightWhite": "text",
    }
    return {key: c[role] for key, role in roles.items()}


def vscode(name, c, dark, syntax, comment):
    # Use the canonical neutrals for selected text and controls in both light and dark modes.
    roles = {
        "foreground": "text", "descriptionForeground": "subtext0", "errorForeground": "red",
        "focusBorder": "blue", "textLink.foreground": "blue", "textLink.activeForeground": "sapphire",
        "editor.background": "base", "editor.foreground": "text",
        "editorCursor.foreground": "rosewater", "editorLineNumber.foreground": "overlay2",
        "editorLineNumber.activeForeground": "text", "editor.lineHighlightBackground": "surface0",
        "editor.selectionBackground": "surface1", "editor.selectionForeground": "text",
        "editor.inactiveSelectionBackground": "surface0", "editor.selectionHighlightBackground": "surface0",
        "editorWhitespace.foreground": "overlay0", "editorIndentGuide.background1": "surface1",
        "editorIndentGuide.activeBackground1": "overlay1", "editorBracketMatch.background": "surface1",
        "editorBracketMatch.border": "overlay2", "editorError.foreground": "red",
        "editorWarning.foreground": "yellow", "editorInfo.foreground": "blue",
        "editorGroupHeader.tabsBackground": "mantle", "editorGroup.border": "surface0",
        "tab.activeBackground": "base", "tab.activeForeground": "text",
        "tab.inactiveBackground": "mantle", "tab.inactiveForeground": "subtext0",
        "tab.border": "crust", "tab.activeBorderTop": "peach",
        "sideBar.background": "mantle", "sideBar.foreground": "text",
        "sideBar.border": "surface0", "sideBarSectionHeader.background": "crust",
        "sideBarSectionHeader.foreground": "text", "sideBarTitle.foreground": "text",
        "activityBar.background": "crust", "activityBar.foreground": "text",
        "activityBar.inactiveForeground": "overlay2", "activityBarBadge.background": "surface2",
        "activityBarBadge.foreground": "text", "activityBar.activeBorder": "peach",
        "statusBar.background": "crust", "statusBar.foreground": "text",
        "statusBar.noFolderBackground": "crust", "statusBar.debuggingBackground": "surface2",
        "statusBar.debuggingForeground": "text", "titleBar.activeBackground": "crust",
        "titleBar.activeForeground": "text", "titleBar.inactiveBackground": "mantle",
        "titleBar.inactiveForeground": "subtext0", "panel.background": "mantle",
        "panel.border": "surface1", "panelTitle.activeForeground": "text",
        "panelTitle.inactiveForeground": "subtext0", "panelTitle.activeBorder": "peach",
        "terminal.background": "mantle", "terminal.foreground": "text",
        "terminalCursor.foreground": "rosewater", "terminal.selectionBackground": "surface1",
        "input.background": "surface0", "input.foreground": "text", "input.border": "surface2",
        "input.placeholderForeground": "subtext0", "dropdown.background": "surface0",
        "dropdown.foreground": "text", "dropdown.border": "surface2",
        "button.background": "surface2", "button.foreground": "text",
        "button.hoverBackground": "surface1", "list.hoverBackground": "surface0",
        "list.activeSelectionBackground": "surface1", "list.activeSelectionForeground": "text",
        "list.inactiveSelectionBackground": "surface0", "list.inactiveSelectionForeground": "text",
        "list.highlightForeground": "blue", "editorWidget.background": "mantle",
        "editorWidget.foreground": "text", "editorWidget.border": "surface1",
        "editorSuggestWidget.background": "mantle", "editorSuggestWidget.foreground": "text",
        "editorSuggestWidget.selectedBackground": "surface1", "editorSuggestWidget.highlightForeground": "blue",
        "quickInput.background": "mantle", "quickInput.foreground": "text",
        "menu.background": "mantle", "menu.foreground": "text",
        "menu.selectionBackground": "surface1", "menu.selectionForeground": "text",
        "badge.background": "surface2", "badge.foreground": "text",
        "gitDecoration.addedResourceForeground": "green", "gitDecoration.modifiedResourceForeground": "yellow",
        "gitDecoration.deletedResourceForeground": "red", "gitDecoration.untrackedResourceForeground": "green",
        "gitDecoration.ignoredResourceForeground": "overlay2",
        "editorGutter.addedBackground": "green", "editorGutter.modifiedBackground": "yellow",
        "editorGutter.deletedBackground": "red",
    }
    colors = {key: c[role] for key, role in roles.items()}
    colors.update({"terminal.ansi" + ("Magenta" if key == "purple" else "BrightMagenta" if key == "brightPurple" else key[0].upper() + key[1:]): value for key, value in ansi(c, dark).items()})
    scopes = [
        ("Strings", ["string"], syntax["string"]),
        ("Escape and regex", ["constant.character.escape", "string.regexp"], "teal"),
        ("Numbers", ["constant.numeric"], "peach"),
        ("Constants", ["constant.language", "constant.other", "variable.other.constant"], "pink"),
        ("Keywords", ["keyword", "storage", "storage.type"], syntax["keyword"]),
        ("Operators", ["keyword.operator"], "sky"),
        ("Functions", ["entity.name.function", "support.function", "meta.function-call entity.name.function"], syntax["function"]),
        ("Types", ["entity.name.type", "entity.name.class", "support.type", "support.class"], syntax["type"]),
        ("Constructors", ["entity.name.function.constructor"], "sapphire"),
        ("Variables", ["variable", "variable.other"], "text"),
        ("Parameters", ["variable.parameter"], "maroon"),
        ("Properties", ["variable.other.property", "support.variable.property", "meta.object-literal.key",
                        "support.type.property-name.css"], syntax["property"]),
        ("CSS class and ID selectors", ["entity.other.attribute-name.class.css", "entity.other.attribute-name.id.css"], syntax["type"]),
        ("CSS pseudo selectors", ["entity.other.attribute-name.pseudo-class.css", "entity.other.attribute-name.pseudo-element.css"], syntax["keyword"]),
        ("CSS custom properties", ["variable.css", "variable.argument.css"], "teal"),
        ("Tags", ["entity.name.tag"], syntax["tag"]),
        ("Attributes", ["entity.other.attribute-name"], syntax["property"]),
        ("Special", ["punctuation.definition.tag", "punctuation.section.embedded"], "flamingo"),
        ("Invalid", ["invalid"], "red"),
        ("Markdown headings", ["markup.heading"], "blue"),
        ("Markdown links", ["markup.underline.link"], "sapphire"),
        ("Markdown code", ["markup.inline.raw", "markup.fenced_code"], "green"),
        ("Diff added", ["markup.inserted"], "green"),
        ("Diff deleted", ["markup.deleted"], "red"),
    ]
    tokens = [{"name": label, "scope": scope, "settings": {"foreground": c[role]}} for label, scope, role in scopes]
    tokens += [
        {"name": "Comments", "scope": ["comment", "punctuation.definition.comment"],
         "settings": {"foreground": comment, "fontStyle": "bold italic"}},
        {"scope": "markup.bold", "settings": {"fontStyle": "bold"}},
        {"scope": "markup.italic", "settings": {"fontStyle": "italic"}},
    ]
    semantic = {**dict.fromkeys(("class", "interface", "type", "enum", "struct", "typeParameter"), syntax["type"]),
                "function": syntax["function"], "method": syntax["function"],
                "parameter": "maroon", "property": syntax["property"], "variable.readonly": "pink",
                "enumMember": "pink", "namespace": "sapphire", "number": "peach",
                "string": syntax["string"], "keyword": syntax["keyword"], "operator": "sky"}
    return {"name": name, "type": "dark" if dark else "light", "semanticHighlighting": True,
            "colors": colors, "tokenColors": tokens,
            "semanticTokenColors": {**{k: c[v] for k, v in semantic.items()},
                                    "comment": {"foreground": comment, "bold": True, "italic": True}}}


def codex_desktop(variant, c, accent):
    return {
        "codeThemeId": CODEX_CODE_THEME,
        "theme": {
            "accent": c[accent],
            "contrast": 45 if variant["mode"] == "light" else 60,
            "fonts": {"code": None, "ui": None},
            "ink": c["text"],
            "opaqueWindows": True,
            "semanticColors": {
                "diffAdded": c["green"],
                "diffRemoved": c["red"],
                "skill": c["mauve"],
            },
            "surface": c["base"],
        },
        "variant": variant["mode"],
    }


def outputs(variants):
    result = {}
    themes = []
    schemes = []
    css = ["/* Generated by scripts/generate.py. */"]
    codex_themes = {}
    missing_accents = set(variants) - set(CODEX_ACCENTS)
    if missing_accents:
        raise ValueError("Missing Codex accents: " + ", ".join(sorted(missing_accents)))
    for slug, variant in variants.items():
        c = {key: value["hex"] for key, value in variant["colors"].items()}
        dark = variant["dark"]
        name = "Cappulune " + variant["name"]
        theme_path = f"themes/{slug}-color-theme.json"
        themes.append({"label": name, "uiTheme": "vs-dark" if dark else "vs", "path": "./" + theme_path})
        syntax = variant["syntax"]
        comment = variant["commentForeground"]
        result["ports/vscode/" + theme_path] = dump(vscode(name, c, dark, syntax, comment))
        schemes.append({"name": name, "foreground": c["text"], "background": c["base"],
                        "cursorColor": c["rosewater"], "selectionBackground": c["surface1"], **ansi(c, dark)})
        css.append(f':root[data-cappulune="{slug}"], .cappulune-{slug} {{')
        css.append("  color-scheme: " + variant["mode"] + ";")
        css.extend(f"  --cappulune-{key}: {value};" for key, value in c.items())
        css.extend(f"  --cappulune-code-{role}: var(--cappulune-{color});" for role, color in syntax.items())
        css.append(f"  --cappulune-code-comment: {comment};")
        css.append("}")
        css.append("")
        codex = codex_desktop(variant, c, CODEX_ACCENTS[slug])
        codex_line = "codex-theme-v1:" + json.dumps(codex, ensure_ascii=False, separators=(",", ":"))
        result[f"ports/codex-desktop/{slug}.txt"] = codex_line + "\n"
        codex_themes[slug] = {"name": name, "mode": variant["mode"], "theme": codex_line}
    # A static overview for the GitHub README, using the same canonical colors.
    rows = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 408" role="img" aria-label="Cappulune palette swatches">']
    for i, variant in enumerate(variants.values()):
        c = {key: value["hex"] for key, value in variant["colors"].items()}
        y = i * 68
        rows.append(f'<rect x="0" y="{y}" width="900" height="62" rx="12" fill="{c["base"]}" stroke="{c["surface2"]}"/>')
        rows.append(f'<text x="18" y="{y+27}" fill="{c["text"]}" font-family="sans-serif" font-size="17" font-weight="bold">{escape(variant["name"])}</text>')
        rows.append(f'<text x="18" y="{y+46}" fill="{c["subtext0"]}" font-family="monospace" font-size="12">{c["base"]}</text>')
        for j, key in enumerate(ACCENTS):
            rows.append(f'<rect x="{180+j*50}" y="{y+12}" width="43" height="38" rx="6" fill="{c[key]}"/>')
    rows.append("</svg>")
    result["assets/palette.svg"] = "\n".join(rows) + "\n"
    result["ports/css/cappulune.css"] = "\n".join(css)
    result["ports/windows-terminal/schemes.json"] = dump(schemes)
    result["ports/codex-desktop/themes.json"] = dump({
        "schema": "codex-theme-v1",
        "codeThemeId": CODEX_CODE_THEME,
        "variants": codex_themes,
    })
    result["ports/vscode/package.json"] = dump({
        "name": "cappulune", "displayName": "Cappulune", "description": "Warm coffee-inspired color themes.",
        "version": "0.0.2", "publisher": "xswt", "license": "MIT",
        "engines": {"vscode": "^1.80.0"}, "categories": ["Themes"],
        "repository": {"type": "git", "url": "https://github.com/xswt442-cmd/cappulune.git"},
        "contributes": {"themes": themes}
    })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check committed ports without writing files")
    args = parser.parse_args()
    files = outputs(read_palette())
    stale = []
    for path, content in files.items():
        dest = ROOT / path
        if args.check:
            if not dest.is_file() or dest.read_text(encoding="utf-8") != content:
                stale.append(path)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        parser.exit(1, "Stale generated files: " + ", ".join(stale) + "\n")
    print(f"{'Checked' if args.check else 'Generated'} {len(files)} files for {len(read_palette())} variants.")


if __name__ == "__main__":
    main()
