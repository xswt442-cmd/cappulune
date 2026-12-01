# CSS

Link [cappulune.css](cappulune.css) and set the variant on the root element:

```html
<html data-cappulune="foam">
  <head>
    <link rel="stylesheet" href="cappulune.css">
  </head>
</html>
```

```css
body {
  background: var(--cappulune-base);
  color: var(--cappulune-text);
}
```

Available values: `foam`, `dirty-light`, `dirty-dark`, `lungo`, `espresso`, `ristretto`. Alternatively use a class such as `cappulune-espresso` on any container. Each selector defines all 26 custom properties and its light/dark color scheme. It does not impose component styles.

Open [samples/preview.html](../../samples/preview.html) locally to see all six themes. [简体中文](README.zh-CN.md)
