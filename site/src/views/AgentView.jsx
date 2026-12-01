import { CodeBlock } from "../components/HighlightedCode.jsx";

export default function AgentView({ text, variant }) {
  const snippet = `const response = await fetch("../../palettes/cappulune.json");
const palette = await response.json();
applyVariant(palette.variants["${variant.slug}"]);`;

  return (
    <div className="agent-view">
      <aside className="agent-rail">
        <button type="button" className="button-primary new-chat">{text.newChat}</button>
        <div className="rail-label">{text.today}</div>
        {text.sessions.slice(0, 2).map(([title, meta], index) => (
          <div className={`session${index === 0 ? " active" : ""}`} key={title}>
            <strong>{title}</strong>
            <small>{meta}</small>
          </div>
        ))}
        <div className="rail-label">{text.yesterday}</div>
        {text.sessions.slice(2).map(([title, meta]) => (
          <div className="session" key={title}>
            <strong>{title}</strong>
            <small>{meta}</small>
          </div>
        ))}
      </aside>

      <section className="agent-chat">
        <header className="agent-chat-head">
          <span className="agent-avatar">A</span>
          <div>
            <h3>{text.agentName}</h3>
            <small>{text.using}</small>
          </div>
          <span className="mini-pill positive">{text.ready}</span>
        </header>

        <div className="agent-messages">
          <div className="agent-message user">
            <div className="agent-bubble">{text.userMessage}</div>
            <span className="user-avatar">YOU</span>
          </div>

          <div className="agent-message">
            <span className="agent-avatar">A</span>
            <div className="agent-bubble">
              <p>{text.intro}</p>
              <div className="tool-card">
                <div className="tool-card-head">
                  <i />
                  {text.toolTitle}
                </div>
                <CodeBlock source={snippet} />
              </div>
              <p>{text.result}</p>
            </div>
          </div>

          <div className="agent-message">
            <span className="agent-avatar">A</span>
            <div className="agent-bubble">
              <div className="tool-card">
                <div className="tool-card-head">
                  <i />
                  {text.completeTitle}
                </div>
                <div className="check-list">
                  {text.checks.map((check) => (
                    <span key={check}>✓ {check}</span>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>

        <div className="agent-composer-wrap">
          <div className="agent-composer">
            <textarea defaultValue={text.placeholder} aria-label={text.placeholder} />
            <div className="composer-actions">
              <span>{text.context}: 68%</span>
              <button type="button" className="button-ghost">{text.attach}</button>
              <button type="button" className="button-primary">{text.send}</button>
            </div>
          </div>
        </div>
      </section>

      <aside className="agent-context">
        <div className="rail-label">{text.activeContext}</div>
        <div className="context-card">
          <strong>palettes/cappulune.json</strong>
          <p>{text.paletteFile}</p>
        </div>
        <div className="context-card">
          <strong>ports/css/cappulune.css</strong>
          <p>{text.cssFile}</p>
        </div>
        <div className="context-card">
          <strong>{text.contextWindow}</strong>
          <p>{text.tokens}</p>
          <div className="context-meter"><i /></div>
        </div>
      </aside>
    </div>
  );
}
