"""Generate the first-party ports from the canonical palette. Python 3.10+, no dependencies."""

import argparse
import json
import plistlib
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ACCENTS = "rosewater flamingo pink mauve red maroon peach yellow green teal sky sapphire blue lavender".split()
NEUTRALS = "text subtext1 subtext0 overlay2 overlay1 overlay0 surface2 surface1 surface0 base mantle crust".split()
HEX = re.compile(r"#[0-9A-Fa-f]{6}")
CODEX_CODE_THEME = "codex"
PRIMARY_ACCENTS = {
    "foam": "blue",
    "cappuccino-light": "blue",
    "cappuccino-dark": "blue",
    "dirty": "teal",
    "lungo": "blue",
    "espresso": "blue",
    "ristretto": "blue",
}
CODEX_ACCENTS = PRIMARY_ACCENTS
OPENCODE_DESKTOP_PAIRS = [
    ("cappulune-cappuccino", "Cappulune Cappuccino", "cappuccino-light", "cappuccino-dark"),
    ("cappulune-dirty", "Cappulune Dirty", "foam", "dirty"),
    ("cappulune-lungo", "Cappulune Lungo", "foam", "lungo"),
    ("cappulune-espresso", "Cappulune Espresso", "foam", "espresso"),
    ("cappulune-ristretto", "Cappulune Ristretto", "foam", "ristretto"),
]
CHERRY_STUDIO_PAIRS = [
    ("cappulune-cappuccino", "cappuccino-light", "cappuccino-dark"),
    ("cappulune-dirty", "foam", "dirty"),
    ("cappulune-espresso", "foam", "espresso"),
]


def mix_hex(fg, bg, weight):
    """Linearly blend fg into bg in sRGB; weight in [0, 1] is the fg share."""
    f = [int(fg[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]
    out = [round(fc * weight + bc * (1.0 - weight)) for fc, bc in zip(f, b)]
    return f"#{out[0]:02X}{out[1]:02X}{out[2]:02X}"


def with_alpha(color, alpha_hex):
    return color + alpha_hex.upper()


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


def cherry_studio_block(variant, c, accent):
    selector = ".dark" if variant["dark"] else ":root"
    primary = c[accent]
    primary_fg = c["crust"] if variant["dark"] else c["base"]
    popover = c["surface1"] if variant["dark"] else c["base"]
    syntax = variant["syntax"]
    comment = variant["commentForeground"]
    lines = [
        f"{selector} {{",
        f"  --background: {c['base']};",
        f"  --foreground: {c['text']};",
        f"  --card: {c['surface0']};",
        f"  --card-foreground: {c['text']};",
        f"  --popover: {popover};",
        f"  --popover-foreground: {c['text']};",
        f"  --primary: {primary};",
        f"  --primary-foreground: {primary_fg};",
        f"  --secondary: {c['surface0']};",
        f"  --secondary-foreground: {c['text']};",
        f"  --muted: {c['surface0']};",
        f"  --muted-foreground: {c['subtext0']};",
        f"  --accent: {c['surface1']};",
        f"  --accent-foreground: {c['text']};",
        f"  --destructive: {c['red']};",
        f"  --destructive-foreground: {primary_fg};",
        f"  --border: {c['surface1']};",
        f"  --input: {c['surface2']};",
        f"  --ring: color-mix(in srgb, {primary} 45%, transparent);",
        f"  --sidebar: {c['mantle']};",
        f"  --sidebar-foreground: {c['text']};",
        f"  --sidebar-primary: {primary};",
        f"  --sidebar-primary-foreground: {primary_fg};",
        f"  --sidebar-accent: {c['surface0']};",
        f"  --sidebar-accent-foreground: {c['text']};",
        f"  --sidebar-border: {c['surface1']};",
        f"  --sidebar-ring: color-mix(in srgb, {primary} 45%, transparent);",
        f"  --background-subtle: {c['mantle']};",
        f"  --foreground-tertiary: {c['overlay2']};",
        f"  --foreground-disabled: {c['overlay0']};",
        f"  --border-subtle: {c['surface0']};",
        f"  --border-strong: {c['overlay0']};",
        f"  --border-selected: {c['overlay1']};",
        f"  --link: {primary};",
        f"  --success: {c['green']};",
        f"  --success-subtle: color-mix(in srgb, {c['green']} 14%, {c['base']});",
        f"  --success-subtle-foreground: {c['green']};",
        f"  --success-border: color-mix(in srgb, {c['green']} 35%, {c['base']});",
        f"  --warning: {c['yellow']};",
        f"  --warning-subtle: color-mix(in srgb, {c['yellow']} 14%, {c['base']});",
        f"  --warning-subtle-foreground: {c['yellow']};",
        f"  --warning-border: color-mix(in srgb, {c['yellow']} 35%, {c['base']});",
        f"  --info: {c['sapphire']};",
        f"  --info-subtle: color-mix(in srgb, {c['sapphire']} 14%, {c['base']});",
        f"  --info-subtle-foreground: {c['sapphire']};",
        f"  --info-border: color-mix(in srgb, {c['sapphire']} 35%, {c['base']});",
        f"  --error: {c['red']};",
        f"  --error-subtle: color-mix(in srgb, {c['red']} 14%, {c['base']});",
        f"  --error-subtle-foreground: {c['red']};",
        f"  --error-border: color-mix(in srgb, {c['red']} 35%, {c['base']});",
        f"  --chat-message-well: {c['base']};",
        f"  --chat-message-well-solid: {c['base']};",
        f"  --composer-surface: {c['surface0']};",
        f"  --chat-user: {c['surface0']};",
        f"  --resource-list-row-selected: {c['surface1']};",
        "  --resource-list-row-hover: var(--resource-list-row-selected);",
        "  --resource-list-row-active: var(--accent);",
        f"  --resource-list-row-active-foreground: {c['text']};",
        f"  --resource-list-row-selected-foreground: {c['text']};",
        f"  --reference: {c['surface1']};",
        f"  --reference-foreground: {c['text']};",
        f"  --reference-subtle: {c['surface0']};",
        f"  --highlight: color-mix(in srgb, {c['yellow']} 28%, {c['base']});",
        f"  --highlight-foreground: {c['text']};",
        f"  --highlight-accent: {c['peach']};",
        f"  --markdown-important: {c['mauve']};",
        f"  --code-block: {c['mantle']};",
        f"  --inline-code: {c['surface0']};",
        f"  --inline-code-foreground: {c['maroon']};",
        "  --cherry-code-background: transparent;",
        f"  --cherry-code-foreground: {c['text']};",
        f"  --cherry-code-muted: {comment};",
        f"  --cherry-code-selection: color-mix(in srgb, {c['blue']} 22%, transparent);",
        f"  --cherry-code-keyword: {c[syntax['keyword']]};",
        f"  --cherry-code-string: {c[syntax['string']]};",
        f"  --cherry-code-constant: {c['pink']};",
        f"  --cherry-code-type: {c[syntax['type']]};",
        f"  --cherry-code-function: {c[syntax['function']]};",
        f"  --cherry-code-tag: {c[syntax['tag']]};",
        "  --cherry-code-link: var(--link);",
        f"  --cherry-code-inserted: {c['green']};",
        f"  --cherry-code-deleted: {c['red']};",
        "}",
    ]
    return "\n".join(lines)


def opencode_desktop_variant(variant, c, accent):
    syntax = variant["syntax"]
    info = c["blue"] if accent == "teal" else c["teal"]
    return {
        "palette": {
            "neutral": c["base"],
            "ink": c["text"],
            "primary": c[accent],
            "accent": c["mauve"],
            "interactive": c[accent],
            "success": c["green"],
            "warning": c["yellow"],
            "error": c["red"],
            "info": info,
            "diffAdd": c["green"],
            "diffDelete": c["red"],
        },
        "overrides": {
            "text-weak": c["subtext0"],
            "syntax-comment": variant["commentForeground"],
            "syntax-keyword": c[syntax["keyword"]],
            "syntax-string": c[syntax["string"]],
            "syntax-primitive": c[syntax["function"]],
            "syntax-variable": c["text"],
            "syntax-property": c[syntax["property"]],
            "syntax-type": c[syntax["type"]],
            "syntax-constant": c["pink"],
            "syntax-operator": c["sky"],
            "syntax-punctuation": c["overlay2"],
            "syntax-object": c["maroon"],
            "syntax-regexp": c["teal"],
            "markdown-heading": c["blue"],
            "markdown-text": c["text"],
            "markdown-link": c["blue"],
            "markdown-link-text": c["sapphire"],
            "markdown-code": c["green"],
            "markdown-block-quote": c["subtext1"],
            "markdown-emph": c["yellow"],
            "markdown-strong": c["peach"],
            "markdown-horizontal-rule": c["overlay0"],
            "markdown-list-item": c["blue"],
            "markdown-list-enumeration": c["teal"],
            "markdown-image": c["blue"],
            "markdown-image-text": c["sapphire"],
            "markdown-code-block": c["text"],
        },
    }


def opencode_tui_v1(variant, c, accent):
    syntax = variant["syntax"]
    diff_weight = 0.16 if variant["dark"] else 0.14
    defs = {**c, "comment": variant["commentForeground"],
            "diffAddedBg": mix_hex(c["green"], c["base"], diff_weight),
            "diffRemovedBg": mix_hex(c["red"], c["base"], diff_weight)}
    secondary = "blue" if accent == "teal" else "teal"
    return {
        "$schema": "https://opencode.ai/theme.json",
        "defs": defs,
        "theme": {
            "primary": accent,
            "secondary": secondary,
            "accent": "peach",
            "error": "red",
            "warning": "yellow",
            "success": "green",
            "info": "sapphire",
            "text": "text",
            "textMuted": "subtext0",
            "background": "base",
            "backgroundPanel": "mantle",
            "backgroundElement": "surface0",
            "backgroundMenu": "surface0",
            "border": "surface1",
            "borderActive": accent,
            "borderSubtle": "surface0",
            "diffAdded": "green",
            "diffRemoved": "red",
            "diffContext": "subtext0",
            "diffHunkHeader": "mauve",
            "diffHighlightAdded": "green",
            "diffHighlightRemoved": "red",
            "diffAddedBg": "diffAddedBg",
            "diffRemovedBg": "diffRemovedBg",
            "diffContextBg": "base",
            "diffLineNumber": "overlay0",
            "diffAddedLineNumberBg": "diffAddedBg",
            "diffRemovedLineNumberBg": "diffRemovedBg",
            "markdownHeading": "blue",
            "markdownLink": "blue",
            "markdownLinkText": "sapphire",
            "markdownCode": "green",
            "markdownBlockQuote": "subtext1",
            "markdownEmph": "yellow",
            "markdownStrong": "peach",
            "markdownHorizontalRule": "overlay0",
            "markdownListItem": "blue",
            "markdownListEnumeration": "teal",
            "markdownImage": "blue",
            "markdownImageText": "sapphire",
            "markdownCodeBlock": "text",
            "syntaxComment": "comment",
            "syntaxKeyword": syntax["keyword"],
            "syntaxFunction": syntax["function"],
            "syntaxVariable": "text",
            "syntaxString": syntax["string"],
            "syntaxNumber": "peach",
            "syntaxType": syntax["type"],
            "syntaxOperator": "sky",
            "syntaxPunctuation": "subtext1",
        },
    }


def opencode_tui(variant, colors, accent):
    feedback = {"error": "red", "warning": "yellow", "success": "green", "info": "blue"}
    colored = {"red": "red", "orange": "peach", "yellow": "yellow", "green": "green",
               "cyan": "teal", "blue": "blue", "purple": "mauve"}
    hues = {"gray": dict(zip(range(100, 1000, 100), (colors[key] for key in
            ("text", "subtext1", "subtext0", "overlay2", "surface2", "surface1", "surface0", "mantle", "base"))))}
    for hue, role in colored.items():
        color = colors[role]
        hues[hue] = {
            step: mix_hex(color, colors["text"], step / 400) if step < 400
            else mix_hex(color, colors["base"], (900 - step) / 500)
            for step in range(100, 1000, 100)
        }
    hues.update(neutral="$hue.gray", interactive="$hue.accent",
                accent="$hue.cyan" if accent == "teal" else "$hue.blue")
    syntax = {**variant["syntax"], "variable": "text", "number": "peach",
              "operator": "sky", "punctuation": "subtext1"}
    diffs = {"added": colors["green"], "removed": colors["red"]}
    fills = {key: mix_hex(value, colors["base"], 0.16) for key, value in diffs.items()}
    markdown = {"text": "text", "heading": "blue", "link": "blue", "linkText": "sapphire",
                "code": "green", "blockQuote": "subtext1", "emphasis": "yellow", "strong": "peach",
                "horizontalRule": "overlay2", "listItem": "blue", "listEnumeration": "teal",
                "image": "blue", "imageText": "sapphire", "codeBlock": "text"}
    base = {
        "categorical": ["blue", "purple", "green", "orange", "red"],
        "text": {
            "base": colors["text"], "muted": colors["subtext0"],
            "action": {"primary": {"base": colors["text"], "$focused": colors[accent]},
                       "secondary": {"base": colors["subtext1"]}, "destructive": {"base": colors["base"]}},
            "formfield": {"base": colors["text"]},
            "feedback": {key: {"base": colors[role]} for key, role in feedback.items()},
        },
        "background": {
            "base": colors["base"], "selection": colors["surface2"],
            "raised": {"base": colors["surface0"], "high": colors["surface1"], "max": colors["surface2"]},
            "action": {"primary": {"base": "transparent", "$focused": colors["surface1"],
                                   "$hovered": colors["surface0"], "$selected": colors["surface1"]},
                       "secondary": {"base": "transparent"}, "destructive": {"base": colors["red"]}},
            "formfield": {"base": colors["mantle"]},
            "feedback": {key: {"base": colors["base"]} for key in feedback},
        },
        "border": {"base": colors["surface2"]}, "scrollbar": {"base": colors["overlay1"]},
        "syntax": {key: colors[syntax[key]] for key in
                   ("keyword", "function", "variable", "string", "number", "type", "operator", "punctuation")},
        "markdown": {key: colors[role] for key, role in markdown.items()},
        "diff": {"text": {**diffs, "context": colors["subtext0"], "hunkHeader": colors["mauve"]},
                 "background": {**fills, "context": colors["base"]}, "highlight": diffs,
                 "lineNumber": {"text": colors["subtext0"], "background": fills}},
    }
    base["syntax"]["comment"] = variant["commentForeground"]
    return {"base": base, variant["mode"]: {"hue": hues}}


def codex_cli(editor):
    colors = editor["colors"]
    settings = [{"settings": {"background": colors["editor.background"], "foreground": colors["editor.foreground"]}}]
    for token in editor["tokenColors"]:
        scope = token["scope"]
        settings.append({**token, "scope": ", ".join(scope) if isinstance(scope, list) else scope})
    return plistlib.dumps({"name": editor["name"], "settings": settings}, sort_keys=False).decode("utf-8")


def claude_code(name, variant, c, accent):
    diff_weight = 0.18 if variant["dark"] else 0.14
    return {
        "name": name,
        "base": variant["mode"],
        "overrides": {
            "claude": c["peach"],
            "text": c["text"],
            "inactive": c["subtext0"],
            "userMessageBackground": c["surface0"],
            "subtle": c["overlay2"],
            "permission": c[accent],
            "promptBorder": c["overlay2"],
            "error": c["red"],
            "success": c["green"],
            "warning": c["yellow"],
            "diffAdded": mix_hex(c["green"], c["base"], diff_weight),
            "diffRemoved": mix_hex(c["red"], c["base"], diff_weight),
        },
    }


def gemini_cli_theme(name, variant, c, accent):
    diff_weight = 0.18 if variant["dark"] else 0.14
    return {
        "name": name,
        "type": "custom",
        "background": {
            "primary": c["base"],
            "diff": {
                "added": mix_hex(c["green"], c["base"], diff_weight),
                "removed": mix_hex(c["red"], c["base"], diff_weight),
            },
        },
        "text": {
            "primary": c["text"],
            "secondary": c["subtext0"],
            "link": c[accent],
            "accent": c["peach"],
        },
        "border": {
            "default": c["surface1"],
            "focused": c[accent],
        },
        "status": {
            "success": c["green"],
            "warning": c["yellow"],
            "error": c["red"],
        },
        "ui": {
            "comment": variant["commentForeground"],
            "symbol": c["sky"],
            "gradient": [c["peach"], c["mauve"], c[accent]],
        },
    }


def aider_config(name, variant, c, accent):
    mode_key = "dark-mode: true" if variant["dark"] else "light-mode: true"
    pygments_hint = "monokai" if variant["dark"] else "default"
    return "\n".join([
        f"# {name} — generated by scripts/generate.py.",
        mode_key,
        "pretty: true",
        f'user-input-color: "{c["green"]}"',
        f'assistant-output-color: "{c["text"]}"',
        f'tool-output-color: "{c["subtext1"]}"',
        f'tool-error-color: "{c["red"]}"',
        f'tool-warning-color: "{c["yellow"]}"',
        f'completion-menu-color: "{c["text"]}"',
        f'completion-menu-bg-color: "{c["mantle"]}"',
        f'completion-menu-current-color: "{c["base"]}"',
        f'completion-menu-current-bg-color: "{c[accent]}"',
        f"# code-theme uses built-in Pygments styles (cannot take raw hex); e.g.:",
        f"# code-theme: {pygments_hint}",
        "",
    ])


def zed_theme(name, variant, c, accent):
    dark = variant["dark"]
    a = ansi(c, dark)
    syntax = variant["syntax"]
    comment = variant["commentForeground"]
    primary = c[accent]
    style = {
        "border": c["surface1"],
        "border.variant": c["surface0"],
        "border.focused": primary,
        "border.selected": c["surface2"],
        "border.transparent": "#00000000",
        "border.disabled": c["surface0"],
        "elevated_surface.background": c["mantle"],
        "surface.background": c["mantle"],
        "background": c["crust"],
        "element.background": c["surface0"],
        "element.hover": c["surface1"],
        "element.active": c["surface2"],
        "element.selected": c["surface1"],
        "element.disabled": c["surface0"],
        "drop_target.background": with_alpha(primary, "33"),
        "ghost_element.background": "#00000000",
        "ghost_element.hover": c["surface0"],
        "ghost_element.active": c["surface1"],
        "ghost_element.selected": c["surface1"],
        "ghost_element.disabled": c["surface0"],
        "text": c["text"],
        "text.muted": c["subtext0"],
        "text.placeholder": c["overlay1"],
        "text.disabled": c["overlay0"],
        "text.accent": primary,
        "icon": c["text"],
        "icon.muted": c["subtext0"],
        "icon.disabled": c["overlay0"],
        "icon.placeholder": c["overlay1"],
        "icon.accent": primary,
        "status_bar.background": c["crust"],
        "title_bar.background": c["crust"],
        "title_bar.inactive_background": c["mantle"],
        "toolbar.background": c["base"],
        "tab_bar.background": c["mantle"],
        "tab.inactive_background": c["mantle"],
        "tab.active_background": c["base"],
        "search.match_background": with_alpha(c["peach"], "44"),
        "panel.background": c["mantle"],
        "panel.focused_border": primary,
        "pane.focused_border": primary,
        "scrollbar.thumb.background": with_alpha(c["overlay0"], "66"),
        "scrollbar.thumb.hover_background": with_alpha(c["overlay1"], "99"),
        "scrollbar.thumb.border": "#00000000",
        "scrollbar.track.background": "#00000000",
        "scrollbar.track.border": "#00000000",
        "editor.foreground": c["text"],
        "editor.background": c["base"],
        "editor.gutter.background": c["base"],
        "editor.subheader.background": c["mantle"],
        "editor.active_line.background": c["surface0"],
        "editor.highlighted_line.background": c["surface0"],
        "editor.line_number": c["overlay2"],
        "editor.active_line_number": c["text"],
        "editor.invisible": c["overlay0"],
        "editor.wrap_guide": c["surface1"],
        "editor.active_wrap_guide": c["overlay1"],
        "editor.document_highlight.read_background": with_alpha(c["surface2"], "66"),
        "editor.document_highlight.write_background": with_alpha(c["peach"], "40"),
        "terminal.background": c["mantle"],
        "terminal.foreground": c["text"],
        "terminal.bright_foreground": c["text"],
        "terminal.dim_foreground": c["subtext0"],
        "terminal.ansi.black": a["black"],
        "terminal.ansi.red": a["red"],
        "terminal.ansi.green": a["green"],
        "terminal.ansi.yellow": a["yellow"],
        "terminal.ansi.blue": a["blue"],
        "terminal.ansi.magenta": a["purple"],
        "terminal.ansi.cyan": a["cyan"],
        "terminal.ansi.white": a["white"],
        "terminal.ansi.bright_black": a["brightBlack"],
        "terminal.ansi.bright_red": a["brightRed"],
        "terminal.ansi.bright_green": a["brightGreen"],
        "terminal.ansi.bright_yellow": a["brightYellow"],
        "terminal.ansi.bright_blue": a["brightBlue"],
        "terminal.ansi.bright_magenta": a["brightPurple"],
        "terminal.ansi.bright_cyan": a["brightCyan"],
        "terminal.ansi.bright_white": a["brightWhite"],
        "link_text.hover": c["sapphire"],
        "conflict": c["yellow"],
        "conflict.background": with_alpha(c["yellow"], "26"),
        "conflict.border": c["yellow"],
        "created": c["green"],
        "created.background": with_alpha(c["green"], "26"),
        "created.border": c["green"],
        "deleted": c["red"],
        "deleted.background": with_alpha(c["red"], "26"),
        "deleted.border": c["red"],
        "error": c["red"],
        "error.background": with_alpha(c["red"], "26"),
        "error.border": c["red"],
        "hidden": c["overlay0"],
        "hidden.background": c["surface0"],
        "hidden.border": c["surface1"],
        "hint": c["teal"],
        "hint.background": with_alpha(c["teal"], "22"),
        "hint.border": c["teal"],
        "ignored": c["overlay2"],
        "ignored.background": c["surface0"],
        "ignored.border": c["surface1"],
        "info": c["blue"],
        "info.background": with_alpha(c["blue"], "26"),
        "info.border": c["blue"],
        "modified": c["yellow"],
        "modified.background": with_alpha(c["yellow"], "26"),
        "modified.border": c["yellow"],
        "predictive": c["overlay1"],
        "predictive.background": c["surface0"],
        "predictive.border": c["surface1"],
        "renamed": c["sapphire"],
        "renamed.background": with_alpha(c["sapphire"], "26"),
        "renamed.border": c["sapphire"],
        "success": c["green"],
        "success.background": with_alpha(c["green"], "26"),
        "success.border": c["green"],
        "unreachable": c["overlay1"],
        "unreachable.background": c["surface0"],
        "unreachable.border": c["surface1"],
        "warning": c["yellow"],
        "warning.background": with_alpha(c["yellow"], "26"),
        "warning.border": c["yellow"],
        "players": [
            {"cursor": c["rosewater"], "background": c["rosewater"], "selection": with_alpha(c["surface2"], "66")},
            {"cursor": c["peach"], "background": c["peach"], "selection": with_alpha(c["peach"], "3D")},
            {"cursor": c["blue"], "background": c["blue"], "selection": with_alpha(c["blue"], "3D")},
            {"cursor": c["green"], "background": c["green"], "selection": with_alpha(c["green"], "3D")},
        ],
        "syntax": {
            "attribute": {"color": c[syntax["property"]]},
            "boolean": {"color": c["pink"]},
            "comment": {"color": comment, "font_style": "italic", "font_weight": 700},
            "comment.doc": {"color": comment, "font_style": "italic", "font_weight": 700},
            "constant": {"color": c["pink"]},
            "constructor": {"color": c["sapphire"]},
            "embedded": {"color": c["flamingo"]},
            "emphasis": {"color": c["yellow"], "font_style": "italic"},
            "emphasis.strong": {"color": c["peach"], "font_weight": 700},
            "enum": {"color": c[syntax["type"]]},
            "function": {"color": c[syntax["function"]]},
            "keyword": {"color": c[syntax["keyword"]]},
            "label": {"color": c["sapphire"]},
            "link_text": {"color": c["sapphire"]},
            "link_uri": {"color": c["blue"]},
            "number": {"color": c["peach"]},
            "operator": {"color": c["sky"]},
            "preproc": {"color": c["flamingo"]},
            "property": {"color": c[syntax["property"]]},
            "punctuation": {"color": c["subtext1"]},
            "punctuation.bracket": {"color": c["subtext1"]},
            "punctuation.delimiter": {"color": c["overlay2"]},
            "punctuation.list_marker": {"color": c["blue"]},
            "punctuation.special": {"color": c["flamingo"]},
            "string": {"color": c[syntax["string"]]},
            "string.escape": {"color": c["teal"]},
            "string.regex": {"color": c["teal"]},
            "string.special": {"color": c["teal"]},
            "string.special.symbol": {"color": c["flamingo"]},
            "tag": {"color": c[syntax["tag"]]},
            "text.literal": {"color": c["green"]},
            "title": {"color": c["blue"], "font_weight": 700},
            "type": {"color": c[syntax["type"]]},
            "variable": {"color": c["text"]},
            "variable.special": {"color": c["maroon"]},
        },
    }
    return {"name": name, "appearance": variant["mode"], "style": style}


def warp_theme(name, variant, c, accent):
    a = ansi(c, variant["dark"])
    details = "darker" if variant["dark"] else "lighter"
    return "\n".join([
        f"# {name} — generated by scripts/generate.py.",
        f"name: {name}",
        f"accent: '{c[accent]}'",
        f"background: '{c['base']}'",
        f"foreground: '{c['text']}'",
        f"cursor: '{c['rosewater']}'",
        f"details: {details}",
        "terminal_colors:",
        "  normal:",
        f"    black: '{a['black']}'",
        f"    red: '{a['red']}'",
        f"    green: '{a['green']}'",
        f"    yellow: '{a['yellow']}'",
        f"    blue: '{a['blue']}'",
        f"    magenta: '{a['purple']}'",
        f"    cyan: '{a['cyan']}'",
        f"    white: '{a['white']}'",
        "  bright:",
        f"    black: '{a['brightBlack']}'",
        f"    red: '{a['brightRed']}'",
        f"    green: '{a['brightGreen']}'",
        f"    yellow: '{a['brightYellow']}'",
        f"    blue: '{a['brightBlue']}'",
        f"    magenta: '{a['brightPurple']}'",
        f"    cyan: '{a['brightCyan']}'",
        f"    white: '{a['brightWhite']}'",
        "",
    ])


def ghostty_theme(name, variant, c):
    a = ansi(c, variant["dark"])
    palette_order = [
        a["black"], a["red"], a["green"], a["yellow"],
        a["blue"], a["purple"], a["cyan"], a["white"],
        a["brightBlack"], a["brightRed"], a["brightGreen"], a["brightYellow"],
        a["brightBlue"], a["brightPurple"], a["brightCyan"], a["brightWhite"],
    ]
    lines = [
        f"# {name} — generated by scripts/generate.py.",
        f"background = {c['base']}",
        f"foreground = {c['text']}",
        f"cursor-color = {c['rosewater']}",
        f"cursor-text = {c['base']}",
        f"selection-background = {c['surface1']}",
        f"selection-foreground = {c['text']}",
    ]
    lines.extend(f"palette = {i}={color}" for i, color in enumerate(palette_order))
    return "\n".join(lines) + "\n"


def wezterm_theme(name, variant, c):
    a = ansi(c, variant["dark"])
    normals = [a["black"], a["red"], a["green"], a["yellow"], a["blue"], a["purple"], a["cyan"], a["white"]]
    brights = [
        a["brightBlack"], a["brightRed"], a["brightGreen"], a["brightYellow"],
        a["brightBlue"], a["brightPurple"], a["brightCyan"], a["brightWhite"],
    ]
    lines = [
        f"# {name} — generated by scripts/generate.py.",
        "[metadata]",
        f'name = "{name}"',
        'author = "Cappulune"',
        "",
        "[colors]",
        f'foreground = "{c["text"]}"',
        f'background = "{c["base"]}"',
        f'cursor_bg = "{c["rosewater"]}"',
        f'cursor_border = "{c["rosewater"]}"',
        f'cursor_fg = "{c["base"]}"',
        f'selection_bg = "{c["surface1"]}"',
        f'selection_fg = "{c["text"]}"',
        "ansi = [" + ", ".join(f'"{v}"' for v in normals) + "]",
        "brights = [" + ", ".join(f'"{v}"' for v in brights) + "]",
        "",
    ]
    return "\n".join(lines)


def kitty_theme(name, variant, c, accent):
    a = ansi(c, variant["dark"])
    palette_order = [
        a["black"], a["red"], a["green"], a["yellow"],
        a["blue"], a["purple"], a["cyan"], a["white"],
        a["brightBlack"], a["brightRed"], a["brightGreen"], a["brightYellow"],
        a["brightBlue"], a["brightPurple"], a["brightCyan"], a["brightWhite"],
    ]
    lines = [
        f"# {name} — generated by scripts/generate.py.",
        f"foreground {c['text']}",
        f"background {c['base']}",
        f"selection_foreground {c['text']}",
        f"selection_background {c['surface1']}",
        f"cursor {c['rosewater']}",
        f"cursor_text_color {c['base']}",
        f"url_color {c[accent]}",
        f"active_border_color {c[accent]}",
        f"inactive_border_color {c['surface1']}",
        f"active_tab_foreground {c['text']}",
        f"active_tab_background {c['surface1']}",
        f"inactive_tab_foreground {c['subtext0']}",
        f"inactive_tab_background {c['mantle']}",
    ]
    lines.extend(f"color{i} {color}" for i, color in enumerate(palette_order))
    return "\n".join(lines) + "\n"


def alacritty_theme(name, variant, c):
    a = ansi(c, variant["dark"])
    return "\n".join([
        f"# {name} — generated by scripts/generate.py.",
        "[colors.primary]",
        f'background = "{c["base"]}"',
        f'foreground = "{c["text"]}"',
        "",
        "[colors.cursor]",
        f'text = "{c["base"]}"',
        f'cursor = "{c["rosewater"]}"',
        "",
        "[colors.selection]",
        f'text = "{c["text"]}"',
        f'background = "{c["surface1"]}"',
        "",
        "[colors.normal]",
        f'black = "{a["black"]}"',
        f'red = "{a["red"]}"',
        f'green = "{a["green"]}"',
        f'yellow = "{a["yellow"]}"',
        f'blue = "{a["blue"]}"',
        f'magenta = "{a["purple"]}"',
        f'cyan = "{a["cyan"]}"',
        f'white = "{a["white"]}"',
        "",
        "[colors.bright]",
        f'black = "{a["brightBlack"]}"',
        f'red = "{a["brightRed"]}"',
        f'green = "{a["brightGreen"]}"',
        f'yellow = "{a["brightYellow"]}"',
        f'blue = "{a["brightBlue"]}"',
        f'magenta = "{a["brightPurple"]}"',
        f'cyan = "{a["brightCyan"]}"',
        f'white = "{a["brightWhite"]}"',
        "",
    ])


def outputs(variants):
    result = {}
    themes = []
    schemes = []
    zed_themes = []
    gemini_themes = {}
    css = ["/* Generated by scripts/generate.py. */"]
    codex_themes = {}
    missing_accents = set(variants) - set(PRIMARY_ACCENTS)
    if missing_accents:
        raise ValueError("Missing primary accents: " + ", ".join(sorted(missing_accents)))
    hex_map = {slug: {k: v["hex"] for k, v in variant["colors"].items()} for slug, variant in variants.items()}
    for slug, variant in variants.items():
        c = hex_map[slug]
        dark = variant["dark"]
        name = "Cappulune " + variant["name"]
        accent = PRIMARY_ACCENTS[slug]
        theme_path = f"themes/{slug}-color-theme.json"
        themes.append({"label": name, "uiTheme": "vs-dark" if dark else "vs", "path": "./" + theme_path})
        syntax = variant["syntax"]
        comment = variant["commentForeground"]
        editor = vscode(name, c, dark, syntax, comment)
        result["ports/vscode/" + theme_path] = dump(editor)
        result[f"ports/codex-cli/cappulune-{slug}.tmTheme"] = codex_cli(editor)
        schemes.append({"name": name, "foreground": c["text"], "background": c["base"],
                        "cursorColor": c["rosewater"], "selectionBackground": c["surface1"], **ansi(c, dark)})
        css.append(f':root[data-cappulune="{slug}"], .cappulune-{slug} {{')
        css.append("  color-scheme: " + variant["mode"] + ";")
        css.extend(f"  --cappulune-{key}: {value};" for key, value in c.items())
        css.extend(f"  --cappulune-code-{role}: var(--cappulune-{color});" for role, color in syntax.items())
        css.append(f"  --cappulune-code-comment: {comment};")
        css.append("}")
        css.append("")
        codex = codex_desktop(variant, c, accent)
        codex_line = "codex-theme-v1:" + json.dumps(codex, ensure_ascii=False, separators=(",", ":"))
        result[f"ports/codex-desktop/{slug}.txt"] = codex_line + "\n"
        codex_themes[slug] = {"name": name, "mode": variant["mode"], "theme": codex_line}
        # Desktop & CLI agent ports
        result[f"ports/cherry-studio/{slug}.css"] = (
            f"/* {name} for Cherry Studio v2.x — generated by scripts/generate.py. */\n"
            + cherry_studio_block(variant, c, accent)
            + "\n"
        )
        result[f"ports/opencode/cappulune-{slug}.json"] = dump(opencode_tui(variant, c, accent))
        result[f"ports/opencode/v1/cappulune-{slug}.json"] = dump(opencode_tui_v1(variant, c, accent))
        result[f"ports/claude-code/cappulune-{slug}.json"] = dump(claude_code(name, variant, c, accent))
        gemini_entry = gemini_cli_theme(name, variant, c, accent)
        gemini_themes[name] = gemini_entry
        result[f"ports/gemini-cli/{slug}.json"] = dump({"ui": {"customThemes": {name: gemini_entry}}})
        result[f"ports/aider/{slug}.aider.conf.yml"] = aider_config(name, variant, c, accent)
        zed_themes.append(zed_theme(name, variant, c, accent))
        # Terminal ports
        result[f"ports/warp/cappulune_{slug.replace('-', '_')}.yaml"] = warp_theme(name, variant, c, accent)
        result[f"ports/ghostty/cappulune-{slug}"] = ghostty_theme(name, variant, c)
        result[f"ports/wezterm/cappulune-{slug}.toml"] = wezterm_theme(name, variant, c)
        result[f"ports/kitty/cappulune-{slug}.conf"] = kitty_theme(name, variant, c, accent)
        result[f"ports/alacritty/cappulune-{slug}.toml"] = alacritty_theme(name, variant, c)
    # Paired light/dark desktop ports
    for pair_slug, light_slug, dark_slug in CHERRY_STUDIO_PAIRS:
        result[f"ports/cherry-studio/{pair_slug}.css"] = "\n\n".join([
            f"/* Cappulune ({variants[light_slug]['name']} + {variants[dark_slug]['name']}) for Cherry Studio v2.x — generated by scripts/generate.py. */",
            cherry_studio_block(variants[light_slug], hex_map[light_slug], PRIMARY_ACCENTS[light_slug]),
            cherry_studio_block(variants[dark_slug], hex_map[dark_slug], PRIMARY_ACCENTS[dark_slug]),
        ]) + "\n"
    desktop_themes = []
    for theme_id, theme_name, light_slug, dark_slug in OPENCODE_DESKTOP_PAIRS:
        desktop = {
            "$schema": "https://opencode.ai/desktop-theme.json",
            "name": theme_name,
            "id": theme_id,
            "light": opencode_desktop_variant(variants[light_slug], hex_map[light_slug], PRIMARY_ACCENTS[light_slug]),
            "dark": opencode_desktop_variant(variants[dark_slug], hex_map[dark_slug], PRIMARY_ACCENTS[dark_slug]),
        }
        result[f"ports/opencode-desktop/{theme_id}.json"] = dump(desktop)
        desktop_themes.append(desktop)
    result["ports/opencode-desktop/gui-experimental.cjs"] = (
        'const { Plugin, Theme } = require("@opencode/plugin/gui");\n'
        + "const themes = " + dump(desktop_themes).rstrip() + ";\n"
        + "exports.default = Plugin.define({\n  setup(ctx) {\n"
        + "    for (const theme of themes) ctx.add(Theme, theme);\n  },\n});\n"
    )
    result["ports/gemini-cli/custom-themes.json"] = dump({"ui": {"customThemes": gemini_themes}})
    result["ports/zed/cappulune.json"] = dump({
        "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
        "name": "Cappulune",
        "author": "Cappulune",
        "themes": zed_themes,
    })
    # A static overview for the GitHub README, using the same canonical colors.
    svg_height = len(variants) * 68 + 6
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {svg_height}" role="img" aria-label="Cappulune palette swatches">']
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
        "version": json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"],
        "publisher": "xswt", "license": "MIT",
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
