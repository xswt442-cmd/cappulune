import { useEffect, useLayoutEffect, useRef, useState } from "react";
import heroLogoUrl from "../../logo/transparent-bg/cappulune-logo-512.webp";
import * as DropdownMenu from "@radix-ui/react-dropdown-menu";
import * as Tabs from "@radix-ui/react-tabs";
import * as ToggleGroup from "@radix-ui/react-toggle-group";
import {
  ArrowRight,
  BookOpen,
  Check,
  ChevronDown,
  ExternalLink,
  Palette,
  Tag,
} from "lucide-react";
import {
  defaultVariant,
  logoUrl,
  palette,
  repoUrl,
  variantEntries,
} from "./data.js";
import { copy } from "./copy.js";
import codexThemes from "../../ports/codex-desktop/themes.json";
import project from "../../package.json";
import RegularView from "./views/RegularView.jsx";
import AgentView from "./views/AgentView.jsx";
import IdeView from "./views/IdeView.jsx";

const LANGS = ["en", "zh-CN"];
const VIEWS = ["regular", "agent", "ide"];
const releaseTag = `v${project.version}`;

const linkTargets = {
  github: repoUrl,
  palette: `${repoUrl}/blob/main/palettes/cappulune.json`,
  readme: `${repoUrl}#readme`,
  release: `${repoUrl}/releases/tag/${releaseTag}`,
};

const linkIcons = {
  github: GithubMark,
  palette: Palette,
  readme: BookOpen,
  release: Tag,
};

function GithubMark({ size = 16 }) {
  return (
    <svg
      aria-hidden="true"
      height={size}
      viewBox="0 0 16 16"
      width={size}
      fill="currentColor"
    >
      <path d="M8 0C3.58 0 0 3.64 0 8.13c0 3.59 2.29 6.64 5.47 7.72.4.08.55-.18.55-.39 0-.19-.01-.82-.01-1.49-2.01.44-2.53-.5-2.69-.96-.09-.23-.48-.96-.82-1.15-.28-.16-.68-.55-.01-.56.63-.01 1.08.59 1.23.83.72 1.23 1.87.88 2.33.67.07-.53.28-.88.51-1.08-1.78-.21-3.64-.91-3.64-4.02 0-.89.31-1.62.82-2.19-.08-.21-.36-1.05.08-2.18 0 0 .67-.22 2.2.84A7.4 7.4 0 0 1 8 3.91c.68 0 1.36.09 2 .27 1.53-1.06 2.2-.84 2.2-.84.44 1.13.16 1.97.08 2.18.51.57.82 1.29.82 2.19 0 3.12-1.87 3.81-3.65 4.02.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.47.55.39A8.13 8.13 0 0 0 16 8.13C16 3.64 12.42 0 8 0Z" />
    </svg>
  );
}

function readLanguage() {
  const requested = new URLSearchParams(location.search).get("lang");
  return LANGS.includes(requested) ? requested : "en";
}

function systemVariant() {
  if (!window.matchMedia) return defaultVariant;
  const preferred = window.matchMedia("(prefers-color-scheme: dark)").matches
    ? "cappuccino-dark"
    : "cappuccino-light";
  return palette.variants[preferred] ? preferred : defaultVariant;
}

function readTheme() {
  const params = new URLSearchParams(location.search);
  const requested = params.get("theme") ?? params.get("variant");
  return palette.variants[requested] ? requested : systemVariant();
}

function readPreviewTheme(fallback) {
  const requested = new URLSearchParams(location.search).get("preview");
  return palette.variants[requested] ? requested : fallback;
}

function readView() {
  const requested = location.hash.slice(1);
  return VIEWS.includes(requested) ? requested : "regular";
}

function useSlidingIndicator(containerRef, activeKey) {
  const [style, setStyle] = useState({ opacity: 0 });

  useLayoutEffect(() => {
    const container = containerRef.current;
    if (!container) return;

    const update = () => {
      const active = container.querySelector('[data-state="on"], [data-state="active"]');
      if (!active) {
        setStyle({ opacity: 0 });
        return;
      }
      setStyle({
        opacity: 1,
        width: `${active.offsetWidth}px`,
        height: `${active.offsetHeight}px`,
        transform: `translate3d(${active.offsetLeft}px, ${active.offsetTop}px, 0)`,
      });
    };

    update();
    if (typeof ResizeObserver === "undefined") return;
    const observer = new ResizeObserver(update);
    observer.observe(container);
    return () => observer.disconnect();
  }, [activeKey, containerRef]);

  return style;
}

function CopyCodexTheme({ variant, text }) {
  const [status, setStatus] = useState("");
  const theme = codexThemes.variants[variant.slug].theme;
  async function copyTheme() {
    try {
      await navigator.clipboard.writeText(theme);
      setStatus("copied");
    } catch {
      setStatus("manual");
    }
  }
  return (
    <div>
      <button type="button" className="button-secondary" onClick={copyTheme}>
        {text.copyCodex} · {variant.name}
      </button>
      <span role="status">{status === "copied" && text.copied}</span>
      {status === "manual" && (
        <label>{text.manualCopy}<input readOnly value={theme} onFocus={event => event.target.select()} /></label>
      )}
    </div>
  );
}

export default function App() {
  const [language, setLanguage] = useState(readLanguage);
  const [themeSlug, setThemeSlug] = useState(readTheme);
  const [previewSlug, setPreviewSlug] = useState(() => readPreviewTheme(readTheme()));
  const [view, setView] = useState(readView);
  const langToggleRef = useRef(null);
  const sceneTabsRef = useRef(null);
  const variantTabsRef = useRef(null);
  const langIndicatorStyle = useSlidingIndicator(langToggleRef, language);
  const sceneIndicatorStyle = useSlidingIndicator(sceneTabsRef, `${view}-${language}`);
  const variantIndicatorStyle = useSlidingIndicator(variantTabsRef, `${previewSlug}-${language}`);
  const text = copy[language];
  const themeVariant = variantEntries.find((item) => item.slug === themeSlug) ?? variantEntries[0];
  const previewVariant =
    variantEntries.find((item) => item.slug === previewSlug) ?? variantEntries[0];
  const previewStyle = {
    colorScheme: previewVariant.mode,
    ...Object.fromEntries(
      Object.entries(previewVariant.colors).map(([name, color]) => [`--cp-${name}`, color.hex]),
    ),
  };

  useEffect(() => {
    const root = document.documentElement;
    root.lang = language;
    root.style.colorScheme = themeVariant.mode;
    root.dataset.cappulune = themeVariant.slug;
    Object.entries(themeVariant.colors).forEach(([name, color]) => {
      root.style.setProperty(`--cp-${name}`, color.hex);
    });
    document.title = text.title;
  }, [language, text.title, themeVariant]);

  useEffect(() => {
    const url = new URL(location.href);
    url.searchParams.set("theme", themeSlug);
    url.searchParams.delete("variant");
    if (previewSlug === themeSlug) {
      url.searchParams.delete("preview");
    } else {
      url.searchParams.set("preview", previewSlug);
    }
    if (language === "en") {
      url.searchParams.delete("lang");
    } else {
      url.searchParams.set("lang", language);
    }
    history.replaceState(null, "", url);
  }, [language, previewSlug, themeSlug]);

  const changeView = (nextView) => {
    if (nextView) setView(nextView);
  };

  return (
    <div className="site">
      <header className="site-header">
        <div className="header-inner">
          <a className="brand" href="#intro" onClick={() => setView("regular")}>
            <img src={logoUrl} alt="" />
            <span>Cappulune</span>
          </a>

          <nav className="site-nav" aria-label={text.nav.label}>
            <a href="#intro">{text.nav.intro}</a>
            <a href="#preview">{text.nav.preview}</a>
            <a href="#links">{text.nav.links}</a>
          </nav>

          <div className="header-actions">
            <DropdownMenu.Root>
              <DropdownMenu.Trigger asChild>
                <button className="theme-menu-trigger" type="button" aria-label={text.hero.current}>
                  <span
                    className="theme-menu-swatch"
                    style={{
                      background: themeVariant.colors.base.hex,
                      boxShadow: `inset 0 0 0 4px ${themeVariant.colors.peach.hex}`,
                    }}
                  />
                  <span>{themeVariant.name}</span>
                  <ChevronDown size={14} />
                </button>
              </DropdownMenu.Trigger>
              <DropdownMenu.Portal>
                <DropdownMenu.Content className="theme-menu-content" sideOffset={8} align="end">
                  <DropdownMenu.RadioGroup
                    value={themeSlug}
                    onValueChange={(value) => value && setThemeSlug(value)}
                  >
                    {variantEntries.map((item) => (
                      <DropdownMenu.RadioItem
                        className="theme-menu-item"
                        key={item.slug}
                        value={item.slug}
                      >
                        <span
                          className="theme-menu-swatch"
                          style={{
                            background: item.colors.base.hex,
                            boxShadow: `inset 0 0 0 4px ${item.colors.peach.hex}`,
                          }}
                        />
                        <span className="theme-menu-label">
                          <strong>{item.name}</strong>
                          <small>{item.mode === "light" ? text.hero.light : text.hero.dark}</small>
                        </span>
                        <DropdownMenu.ItemIndicator>
                          <Check size={14} />
                        </DropdownMenu.ItemIndicator>
                      </DropdownMenu.RadioItem>
                    ))}
                  </DropdownMenu.RadioGroup>
                </DropdownMenu.Content>
              </DropdownMenu.Portal>
            </DropdownMenu.Root>
            <a
              className="icon-link"
              href={repoUrl}
              target="_blank"
              rel="noreferrer"
              aria-label={text.nav.github}
            >
              <GithubMark size={17} />
            </a>
            <ToggleGroup.Root
              ref={langToggleRef}
              className="language-toggle"
              type="single"
              value={language}
              onValueChange={(value) => value && setLanguage(value)}
              aria-label={text.language.label}
            >
              <span className="sliding-indicator" aria-hidden="true" style={langIndicatorStyle} />
              <ToggleGroup.Item value="en">{text.language.en}</ToggleGroup.Item>
              <ToggleGroup.Item value="zh-CN">{text.language.zh}</ToggleGroup.Item>
            </ToggleGroup.Root>
          </div>
        </div>
      </header>

      <main>
        <div id="intro">
          <div className="hero-opening" aria-hidden="true">
            <div className="hero-mark">
              <span className="hero-mark-glow" />
              <img src={heroLogoUrl} alt="" width="512" height="512" />
            </div>
          </div>
        </div>

        <section className="hero-section">
          <div className="hero-copy">
            <h1>{text.hero.title}</h1>
            <p className="intro-name">Cappuccino &amp; Lune</p>
            <div className="hero-actions">
              <a className="button-primary" href="#preview">
                {text.hero.primary}
                <ArrowRight size={16} />
              </a>
              <a className="button-secondary" href={repoUrl} target="_blank" rel="noreferrer">
                <GithubMark size={15} />
                {text.hero.secondary}
              </a>
            </div>
          </div>

          <div className="palette-card">
            <div className="palette-card-head">
              <div>
                <span>{text.hero.current}</span>
                <strong>{themeVariant.name}</strong>
              </div>
              <span className="mode-label">
                {themeVariant.mode === "light" ? text.hero.light : text.hero.dark}
              </span>
            </div>
            <div className="palette-strip" aria-label={text.hero.palette}>
              {Object.entries(themeVariant.colors).map(([name, color]) => (
                <span
                  key={name}
                  title={`${name} ${color.hex}`}
                  style={{ background: color.hex }}
                />
              ))}
            </div>
            <div className="palette-card-foot">
              <span>{text.hero.palette}</span>
              <span>{text.hero.colors}</span>
            </div>
          </div>
        </section>

        <section className="preview-section" id="preview">
          <div className="section-heading">
            <h2>{text.preview.title}</h2>
            <p>{text.preview.body}</p>
          </div>

          <Tabs.Root
            className={`preview-shell cappulune-${previewVariant.slug}`}
            style={previewStyle}
            value={view}
            onValueChange={changeView}
          >
            <div className="preview-toolbar">
              <Tabs.List ref={sceneTabsRef} className="scene-tabs" aria-label={text.preview.eyebrow}>
                <span className="sliding-indicator" aria-hidden="true" style={sceneIndicatorStyle} />
                <Tabs.Trigger value="regular">{text.preview.scenes.regular}</Tabs.Trigger>
                <Tabs.Trigger value="agent">{text.preview.scenes.agent}</Tabs.Trigger>
                <Tabs.Trigger value="ide">{text.preview.scenes.ide}</Tabs.Trigger>
              </Tabs.List>

              <div className="variant-control">
                <span>{text.preview.variant}</span>
                <ToggleGroup.Root
                  ref={variantTabsRef}
                  className="variant-tabs"
                  type="single"
                  value={previewSlug}
                  onValueChange={(value) => value && setPreviewSlug(value)}
                  aria-label={text.preview.variant}
                >
                  <span className="sliding-indicator" aria-hidden="true" style={variantIndicatorStyle} />
                  {variantEntries.map((item) => (
                    <ToggleGroup.Item key={item.slug} value={item.slug} title={item.zh}>
                      {item.name}
                    </ToggleGroup.Item>
                  ))}
                </ToggleGroup.Root>
              </div>
            </div>

            <Tabs.Content className="scene-content" value="regular" forceMount>
              <RegularView text={text.regular} variant={previewVariant} />
            </Tabs.Content>
            <Tabs.Content className="scene-content" value="agent" forceMount>
              <AgentView text={text.agent} variant={previewVariant} />
            </Tabs.Content>
            <Tabs.Content className="scene-content" value="ide" forceMount>
              <IdeView text={text.ide} variant={previewVariant} />
            </Tabs.Content>
          </Tabs.Root>
          <CopyCodexTheme key={previewSlug} variant={previewVariant} text={text.preview} />
        </section>

        <section className="links-section" id="links">
          <div className="section-heading">
            <h2>{text.links.title}</h2>
            <p>{text.links.body}</p>
          </div>

          <div className="link-grid">
            {text.links.items.map((item) => {
              const Icon = linkIcons[item.key] ?? ExternalLink;
              return (
                <a
                  className="link-card"
                  href={linkTargets[item.key]}
                  key={item.key}
                  target="_blank"
                  rel="noreferrer"
                >
                  <span className="link-icon"><Icon size={18} /></span>
                  <span>
                    <strong>{item.label}</strong>
                    {item.key === "release" ? (
                      <small className="release-tag">{releaseTag}</small>
                    ) : (
                      <small>{item.description}</small>
                    )}
                  </span>
                  <ExternalLink className="link-arrow" size={15} />
                </a>
              );
            })}
          </div>
        </section>
      </main>

      <footer className="site-footer">
        <div className="footer-mark">
          <img src={logoUrl} alt="" />
          <span>Cappulune</span>
          <small>{text.footer.copy}</small>
        </div>
        <p>{text.footer.signoff}</p>
        <a href={`${repoUrl}/blob/main/LICENSE`} target="_blank" rel="noreferrer">
          {text.footer.license}
        </a>
      </footer>
    </div>
  );
}
