import { useState } from "react";
import { CodeBlock } from "../components/HighlightedCode.jsx";
import { samples } from "../data.js";

export default function IdeView({ text, variant }) {
  const [activeFile, setActiveFile] = useState(samples[0].file);
  const sample = samples.find((item) => item.file === activeFile) ?? samples[0];

  return (
    <div className="ide-view">
      <aside className="ide-activity" aria-label={text.explorer}>
        <span className="active">▤</span>
        <span>⌕</span>
        <span>⑂</span>
        <span>▶</span>
        <span>⊞</span>
        <span className="bottom">⚙</span>
      </aside>

      <aside className="ide-explorer">
        <div className="rail-label">{text.explorer}</div>
        <div className="tree-title">▾ {text.project}</div>
        <div className="tree-title nested">▾ {text.samples}</div>
        {samples.map((item) => (
          <button
            className={`tree-file${item.file === activeFile ? " active" : ""}`}
            key={item.file}
            onClick={() => setActiveFile(item.file)}
            type="button"
          >
            {item.file}
            {item.file === "rust.rs" && <span className="git-added">A</span>}
            {item.file === "typescript.ts" && <span className="git-modified">M</span>}
          </button>
        ))}
        <div className="tree-folder">▸ {text.palette}</div>
        <div className="tree-folder">▸ {text.ports}</div>
      </aside>

      <section className="ide-editor">
        <div className="ide-tabs">
          {samples.map((item) => (
            <button
              className={`ide-tab${item.file === activeFile ? " active" : ""}`}
              key={item.file}
              onClick={() => setActiveFile(item.file)}
              type="button"
            >
              {item.file}
              {item.file === activeFile && <span>●</span>}
            </button>
          ))}
        </div>
        <div className="ide-breadcrumb">
          cappulune › samples › {activeFile}
        </div>

        <div className="ide-code">
          <CodeBlock
            source={sample.source}
            language={sample.language}
            showLineNumbers
            highlightedLine={8}
          />
        </div>

        <div className="ide-diagnostics">
          <div className="diagnostic-tabs">
            <span className="active">{text.problems} 2</span>
            <span>{text.output}</span>
            <span>{text.terminal}</span>
            <span>{text.debug}</span>
          </div>
          {text.diagnostics.map((diagnostic) => (
            <div className="diagnostic-row" key={diagnostic.text}>
              <span className={`diagnostic-${diagnostic.severity}`}>
                {diagnostic.severity === "warning" ? "▲" : "i"}
              </span>
              <span>{diagnostic.text}</span>
            </div>
          ))}
        </div>
      </section>

      <footer className="ide-status">
        <span>⑂ {text.status.branch}</span>
        <span>⊗ 0&nbsp;&nbsp;⚠ 2</span>
        <span className="right">{text.status.line}</span>
        <span>{text.status.encoding}</span>
        <span>{sample.language}</span>
        <span>{variant.name}</span>
      </footer>
    </div>
  );
}
