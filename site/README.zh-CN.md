# Cappulune 站点

Cappulune 的 React + Vite 单页站点。站点直接从仓库根目录导入权威配色、Logo 和代码样例，不复制第二份颜色数据。

## 本地开发

```sh
cd site
npm install
npm run dev
```

本地服务器从 9193 向下寻找第一个空闲端口，最低到 9000。

## 构建

```sh
npm run build
```

产物输出到 `site/dist/`。

## Cloudflare Pages

- 根目录：`site`
- 构建命令：`npm ci && npm run build`
- 构建输出目录：`dist`
- Node.js：当前 LTS 或更高版本

应用使用 `/` 作为基础路径，可以直接部署到 Pages 项目或自定义域名的根路径。[English](README.md)
