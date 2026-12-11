# CSS

引入 [cappulune.css](cappulune.css)，并在根元素上设置变体：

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

可用值：`foam`、`cappuccino-light`、`cappuccino-dark`、`dirty`、`lungo`、`espresso`、`ristretto`。也可以在任何容器上使用 `cappulune-espresso` 这样的类名。每个选择器都定义全部 26 个自定义属性和对应的明暗配色，不会强制组件样式。

在本地打开 [samples/preview.html](../../samples/preview.html) 可查看七套主题。[English](README.md)
