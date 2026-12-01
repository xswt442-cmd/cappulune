const barHeights = [32, 48, 39, 63, 76, 55, 86, 68, 92, 64, 47, 36];

export default function RegularView({ text, variant }) {
  const accents = Object.entries(variant.colors)
    .filter(([, color]) => color.accent)
    .map(([, color]) => color.hex);
  const activeAccents = accents.length ? accents : [variant.colors.blue.hex];

  return (
    <div className="regular-view">
      <aside className="mini-sidebar">
        <div className="mini-brand">
          <span className="mini-mark">C</span>
          <div>
            <strong>{text.brand}</strong>
            <small>{text.workspace}</small>
          </div>
        </div>

        <div className="mini-label">{text.workspace}</div>
        <nav className="mini-nav" aria-label={text.workspace}>
          {Object.values(text.nav).map((label, index) => (
            <span className={index === 0 ? "active" : ""} key={label}>
              <i />
              {label}
            </span>
          ))}
        </nav>
      </aside>

      <section className="regular-main">
        <header className="mini-titlebar">
          <div>
            <h3>{text.title}</h3>
            <p>{text.subtitle}</p>
          </div>
          <div className="mini-actions">
            <button type="button" className="button-secondary">{text.export}</button>
            <button type="button" className="button-primary">{text.newReport}</button>
          </div>
        </header>

        <div className="stat-grid">
          {text.stats.map((stat) => (
            <article className="stat-card" key={stat.label}>
              <span>{stat.label}</span>
              <strong>{stat.value}</strong>
              <small className={`tone-${stat.tone}`}>{stat.note}</small>
            </article>
          ))}
        </div>

        <div className="regular-grid">
          <article className="mini-panel chart-panel">
            <div className="mini-panel-head">
              <h3>{text.chartTitle}</h3>
              <span>{text.chartNote}</span>
            </div>
            <div className="chart-bars" aria-hidden="true">
              {barHeights.map((height, index) => (
                <i
                  key={`${height}-${index}`}
                  style={{
                    height: `${height}%`,
                    background: activeAccents[index % activeAccents.length],
                  }}
                />
              ))}
            </div>
            <div className="chart-labels">
              <span>08:00</span>
              <span>12:00</span>
              <span>16:00</span>
              <span>20:00</span>
            </div>
          </article>

          <article className="mini-panel queue-panel">
            <div className="mini-panel-head">
              <h3>{text.queueTitle}</h3>
              <span className="mini-pill info">{text.queueActive}</span>
            </div>
            <div className="queue-list">
              {text.tasks.map((task) => (
                <div className="queue-row" key={task.title}>
                  <span className={`queue-check${task.done ? " done" : ""}`}>
                    {task.done ? "✓" : ""}
                  </span>
                  <div>
                    <strong>{task.title}</strong>
                    <small>{task.meta}</small>
                  </div>
                  <span className={`mini-pill ${task.tone}`}>{task.state}</span>
                </div>
              ))}
            </div>
          </article>
        </div>

        <article className="mini-panel form-panel">
          <div className="mini-panel-head">
            <h3>{text.formTitle}</h3>
            <span>{text.draft}</span>
          </div>
          <div className="form-grid">
            <label>
              {text.form.name}
              <input defaultValue="Cortado" />
            </label>
            <label>
              {text.form.base}
              <input defaultValue={text.form.baseValue} />
            </label>
            <label>
              {text.form.notes}
              <input defaultValue={text.form.notesValue} />
            </label>
            <label>
              {text.form.visibility}
              <input defaultValue={text.form.visibilityValue} />
            </label>
          </div>
          <div className="form-notice">
            <span>!</span>
            <p>{text.notice}</p>
          </div>
          <div className="form-actions">
            <button type="button" className="button-primary">{text.save}</button>
            <button type="button" className="button-ghost">{text.discard}</button>
          </div>
        </article>
      </section>
    </div>
  );
}
