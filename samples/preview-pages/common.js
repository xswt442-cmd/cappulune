const PALETTE_URL = "../../palettes/cappulune.json";

const palette = await loadPalette().catch(showLoadError);

if (palette) {
  applyVariant(variantFromUrl());
  renderHeader();
  await renderCodeSamples();
  document.body.dataset.ready = "true";
}

function variantFromUrl() {
  const requested = new URLSearchParams(location.search).get("variant");
  return requested && palette.variants[requested] ? requested : Object.keys(palette.variants)[0];
}

async function loadPalette() {
  const response = await fetch(PALETTE_URL);
  if (!response.ok) {
    throw new Error(`Cannot load ${PALETTE_URL}: HTTP ${response.status}`);
  }
  return response.json();
}

function applyVariant(slug) {
  const variant = palette.variants[slug];
  const root = document.documentElement;
  root.dataset.cappulune = slug;
  root.style.colorScheme = variant.mode;
  for (const [name, color] of Object.entries(variant.colors)) {
    root.style.setProperty(`--cp-${name}`, color.hex);
  }
}

function renderHeader() {
  const current = variantFromUrl();
  const variant = palette.variants[current];
  const host = document.querySelector("[data-variant-links]");
  if (host) {
    host.replaceChildren(...Object.keys(palette.variants).map((slug) => {
      const link = document.createElement("a");
      const item = palette.variants[slug];
      link.className = "variant-button";
      link.href = `?variant=${encodeURIComponent(slug)}`;
      link.textContent = item.name;
      link.title = `${item.zh} — ${item.tagline}`;
      if (slug === current) link.setAttribute("aria-current", "true");
      return link;
    }));
  }
  document.querySelectorAll("[data-page-link]").forEach((link) => {
    const separator = link.href.includes("?") ? "&" : "?";
    link.href += `${separator}variant=${encodeURIComponent(current)}`;
  });
  const context = document.querySelector("[data-variant-context]");
  if (context) {
    context.replaceChildren(
      element("strong", `${variant.name} · ${variant.zh}`),
      element("small", variant.tagline),
    );
  }
  const labels = document.querySelectorAll("[data-variant-label]");
  labels.forEach((label) => {
    label.textContent = variant.name;
  });
  const descriptions = document.querySelectorAll("[data-variant-description]");
  descriptions.forEach((description) => {
    description.textContent = variant.description;
  });
  const baseValues = document.querySelectorAll("[data-color='base']");
  baseValues.forEach((value) => {
    value.textContent = variant.colors.base.hex;
  });
}

function element(tag, text, className) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (className) node.className = className;
  return node;
}

function showLoadError(error) {
  const message = document.querySelector("[data-load-error]");
  if (!message) return;
  message.hidden = false;
  message.textContent = `配色数据没有加载成功：${error.message}。请通过本地 HTTP 服务器打开此页面，例如在项目根目录运行 python -m http.server 9193，再访问 http://localhost:9193/samples/preview-pages/。`;
  document.body.dataset.ready = "error";
}

async function renderCodeSamples() {
  const hosts = document.querySelectorAll("[data-source]");
  await Promise.all([...hosts].map(async (host) => {
    try {
      const response = await fetch(host.dataset.source);
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      const source = await response.text();
      host.replaceChildren(...highlightPython(source));
    } catch (error) {
      host.replaceChildren(element("span", `Cannot load ${host.dataset.source}: ${error.message}`, "muted"));
    }
  }));
}

function highlightPython(source) {
  const tokens = [];
  const pattern = /(#[^\n]*|f?"(?:\\.|[^"\\])*"|f?'(?:\\.|[^'\\])*'|\b\d+\b|[A-Za-z_]\w*|\s+|.)/g;
  const keywords = new Set("from import as class def return if else elif for while in not and or is None True False async await pass break continue with try except finally raise lambda global nonlocal yield".split(" "));
  let match;
  while ((match = pattern.exec(source))) {
    const value = match[0];
    let className = "";
    if (value.startsWith("#")) className = "comment";
    else if (/^f?["']/.test(value)) className = "string";
    else if (/^\d+$/.test(value)) className = "number";
    else if (keywords.has(value)) className = "keyword";
    else if (/^[A-Z]\w*$/.test(value)) className = "type";
    else if (value === "dataclass") className = "property";
    tokens.push(className ? element("span", value, className) : document.createTextNode(value));
  }
  const lines = [];
  let line = [];
  for (const token of tokens) {
    if (token.nodeType === Node.TEXT_NODE && token.textContent.includes("\n")) {
      const parts = token.textContent.split("\n");
      parts.forEach((part, index) => {
        if (index > 0) {
          lines.push(line);
          line = [];
        }
        if (part) line.push(document.createTextNode(part));
      });
    } else {
      line.push(token);
    }
  }
  lines.push(line);
  return lines.map((parts, index) => {
    const row = element("span", "", "code-line");
    if (index === 7) row.classList.add("highlighted");
    row.append(...parts);
    if (index < lines.length - 1) row.append(document.createTextNode("\n"));
    return row;
  });
}

window.cappulunePreview = {
  palette,
  variant: variantFromUrl(),
};
