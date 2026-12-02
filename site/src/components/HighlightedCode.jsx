const KEYWORDS = new Set([
  "as",
  "async",
  "await",
  "break",
  "case",
  "class",
  "const",
  "continue",
  "def",
  "else",
  "enum",
  "export",
  "extends",
  "false",
  "fn",
  "for",
  "from",
  "function",
  "if",
  "impl",
  "import",
  "in",
  "interface",
  "let",
  "match",
  "mut",
  "new",
  "None",
  "null",
  "pub",
  "return",
  "self",
  "Self",
  "struct",
  "super",
  "this",
  "trait",
  "true",
  "type",
  "use",
  "var",
  "while",
  "with",
  "yield",
]);

const TOKEN_PATTERN =
  /("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`|<!--.*?-->|\/\*.*?\*\/|#[^\n]*|\/\/[^\n]*|\b\d+(?:\.\d+)?\b|[A-Za-z_$][\w$]*|[+\-*/%=<>!&|^~?:]+)/g;

const CSS_TOKENS = /\/\*.*?\*\/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|--[\w-]+|[.#:][\w-]+|\d+(?:\.\d+)?|[a-zA-Z][\w-]*/g;

export function HighlightedLine({ line, language }) {
  const parts = [];
  let lastIndex = 0;
  let match;

  const pattern = language === "CSS" ? CSS_TOKENS : TOKEN_PATTERN;
  while ((match = pattern.exec(line))) {
    if (match.index > lastIndex) {
      parts.push(line.slice(lastIndex, match.index));
    }

    const token = match[0];
    let kind = "";

    const after = line.slice(match.index + token.length);
    if (token.startsWith("//") || token.startsWith("/*") || token.startsWith("<!--") ||
        (language !== "CSS" && token.startsWith("#"))) {
      kind = "comment";
    } else if (language === "HTML" && /^[A-Za-z]/.test(token) && /<\/?$/.test(line.slice(0, match.index))) {
      kind = "tag";
    } else if (language === "HTML" && /^[<>/]+$/.test(token)) {
      kind = "tag-punctuation";
    } else if (language === "HTML" && /^\s*=/.test(after)) {
      kind = "property";
    } else if (language === "CSS" && token.startsWith("--")) {
      kind = "custom-property";
    } else if (language === "CSS" && /^[.#]/.test(token) && after.includes("{")) {
      kind = "type";
    } else if (language === "CSS" && token.startsWith(":") && after.includes("{")) {
      kind = "keyword";
    } else if (language === "CSS" && /^\s*:/.test(after)) {
      kind = "property";
    } else if (/^["'`]/.test(token)) {
      kind = "string";
    } else if (/^\d/.test(token)) {
      kind = "number";
    } else if (language === "CSS" && /^\s*\(/.test(after)) {
      kind = "function";
    } else if (language !== "HTML" && KEYWORDS.has(token)) {
      kind = "keyword";
    } else if (language === "TypeScript" && /^[A-Z][A-Z_\d]+$/.test(token)) {
      kind = "constant";
    } else if (language !== "HTML" && /^[A-Z]/.test(token)) {
      kind = "type";
    } else if (/^\s*\(/.test(after)) {
      kind = "function";
    } else if (/^[+\-*/%=<>!&|^~?:]+$/.test(token)) {
      kind = "operator";
    }

    parts.push(
      kind ? (
        <span className={`token token-${kind}`} key={`${match.index}-${token}`}>
          {token}
        </span>
      ) : (
        token
      ),
    );
    lastIndex = match.index + token.length;
  }

  if (lastIndex < line.length) {
    parts.push(line.slice(lastIndex));
  }

  return parts;
}

export function CodeBlock({ source, language, showLineNumbers = false, highlightedLine = 0 }) {
  const lines = source.replace(/\r\n/g, "\n").replace(/\n$/, "").split("\n");

  return (
    <div className={`code-block${showLineNumbers ? " numbered" : ""}`}>
      {lines.map((line, index) => (
        <div
          className={`code-line${index + 1 === highlightedLine ? " highlighted" : ""}`}
          key={`${index}-${line}`}
        >
          {showLineNumbers && <span className="code-line-number">{index + 1}</span>}
          <code>
            <HighlightedLine line={line} language={language} />
          </code>
        </div>
      ))}
    </div>
  );
}
