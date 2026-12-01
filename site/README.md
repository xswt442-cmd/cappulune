# Cappulune site

React + Vite single-page site for Cappulune. The site imports the canonical palette, logo and code samples from the repository root, so there is no second copy of the color data.

## Local development

```sh
cd site
npm install
npm run dev
```

The local server uses the first free port from 9193 down to 9000.

## Build

```sh
npm run build
```

The output is written to `site/dist/`.

## Cloudflare Pages

- Root directory: `site`
- Build command: `npm ci && npm run build`
- Build output directory: `dist`
- Node.js: current LTS or newer

The app uses `/` as its base path and is ready for a Pages project or a custom domain at the domain root. [简体中文](README.zh-CN.md)
