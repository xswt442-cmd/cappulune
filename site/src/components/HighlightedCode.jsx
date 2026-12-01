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
  /("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`|#[^\n]*|\/\/[^\n]*|\b\d+(?:\.\d+)?\b|[A-Za-z_$][\w$]*|[+\-*/%=<>!&|^~?:]+)/g;

export function HighlightedLine({ line }) {
  const parts = [];
  let lastIndex = 0;
  let match;

  while ((match = TOKEN_PATTERN.exec(line))) {
    if (match.index > lastIndex) {
      parts.push(line.slice(lastIndex, match.index));
    }

    const token = match[0];
    let kind = "";

    if (token.startsWith("#") || token.startsWith("//")) {
      kind = "comment";
    } else if (/^["'`]/.test(token)) {
      kind = "string";
    } else if (/^\d/.test(token)) {
      kind = "number";
    } else if (KEYWORDS.has(token)) {
      kind = "keyword";
    } else if (/^[A-Z]/.test(token)) {
      kind = "type";
    } else if (/^\s*\(/.test(line.slice(match.index + token.length))) {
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

export function CodeBlock({ source, showLineNumbers = false, highlightedLine = 0 }) {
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
            <HighlightedLine line={line} />
          </code>
        </div>
      ))}
    </div>
  );
}
