import palette from "../../palettes/cappulune.json";
import logoUrl from "../../logo/transparent-bg/cappulune-logo-256.png";
import cSource from "../../samples/c.c?raw";
import cppSource from "../../samples/cpp.cpp?raw";
import cssSource from "../../samples/css.css?raw";
import goSource from "../../samples/go.go?raw";
import htmlSource from "../../samples/html.html?raw";
import javascriptSource from "../../samples/javascript.js?raw";
import jsonSource from "../../samples/json.json?raw";
import markdownSource from "../../samples/markdown.md?raw";
import powershellSource from "../../samples/powershell.ps1?raw";
import pythonSource from "../../samples/python.py?raw";
import rustSource from "../../samples/rust.rs?raw";
import shellSource from "../../samples/shell.sh?raw";
import sqlSource from "../../samples/sql.sql?raw";
import typescriptSource from "../../samples/typescript.ts?raw";
import yamlSource from "../../samples/yaml.yaml?raw";

export { logoUrl, palette };

export const variantEntries = Object.entries(palette.variants).map(([slug, variant]) => ({
  slug,
  ...variant,
}));

export const defaultVariant = palette.variants.espresso
  ? "espresso"
  : variantEntries[0].slug;

export const samples = [
  {
    file: "python.py",
    language: "Python",
    source: pythonSource,
  },
  {
    file: "typescript.ts",
    language: "TypeScript",
    source: typescriptSource,
  },
  {
    file: "javascript.js",
    language: "JavaScript",
    source: javascriptSource,
  },
  {
    file: "rust.rs",
    language: "Rust",
    source: rustSource,
  },
  {
    file: "go.go",
    language: "Go",
    source: goSource,
  },
  {
    file: "c.c",
    language: "C",
    source: cSource,
  },
  {
    file: "cpp.cpp",
    language: "C++",
    source: cppSource,
  },
  {
    file: "html.html",
    language: "HTML",
    source: htmlSource,
  },
  {
    file: "css.css",
    language: "CSS",
    source: cssSource,
  },
  {
    file: "json.json",
    language: "JSON",
    source: jsonSource,
  },
  {
    file: "yaml.yaml",
    language: "YAML",
    source: yamlSource,
  },
  {
    file: "sql.sql",
    language: "SQL",
    source: sqlSource,
  },
  {
    file: "shell.sh",
    language: "Shell",
    source: shellSource,
  },
  {
    file: "powershell.ps1",
    language: "PowerShell",
    source: powershellSource,
  },
  {
    file: "markdown.md",
    language: "Markdown",
    source: markdownSource,
  },
];

export const repoUrl = "https://github.com/xswt442-cmd/cappulune";
