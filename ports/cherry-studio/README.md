# Cherry Studio

Custom CSS themes for Cherry Studio v2.x (`Settings → Appearance → Custom CSS`), overriding only Cherry Studio's public semantic variables (`shadcn.css` and `product.css`).

| Flavor | Scope | File |
| --- | --- | --- |
| Foam | Light (`:root`) | [foam.css](foam.css) |
| Cappuccino Light | Light (`:root`) | [cappuccino-light.css](cappuccino-light.css) |
| Cappuccino Dark | Dark (`.dark`) | [cappuccino-dark.css](cappuccino-dark.css) |
| Dirty | Dark (`.dark`) | [dirty.css](dirty.css) |
| Lungo | Dark (`.dark`) | [lungo.css](lungo.css) |
| Espresso | Dark (`.dark`) | [espresso.css](espresso.css) |
| Ristretto | Dark (`.dark`) | [ristretto.css](ristretto.css) |
| Cappuccino pair | Light + Dark | [cappulune-cappuccino.css](cappulune-cappuccino.css) |
| Dirty pair | Light + Dark | [cappulune-dirty.css](cappulune-dirty.css) |
| Foam + Espresso pair | Light + Dark | [cappulune-espresso.css](cappulune-espresso.css) |

Open **Settings → Appearance → Custom CSS** and paste either a single flavor or a light + dark pair. You can also combine any light file and any dark file in the same box to follow system appearance.

Covers interface surfaces, sidebar, message bubbles, composer, feedback tones and Cherry Studio's built-in default code theme (`--cherry-code-*`). If you select a third-party Shiki/Prism code theme, code syntax follows that theme instead. Only Cherry Studio v2.x is supported.

If bad CSS makes the UI unusable, open DevTools and run `document.getElementById('user-defined-custom-css').remove()`. [简体中文](README.zh-CN.md)
