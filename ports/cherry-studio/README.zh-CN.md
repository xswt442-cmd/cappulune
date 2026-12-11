# Cherry Studio

适用于 Cherry Studio v2.x（`设置 → 外观 → 自定义 CSS`）的主题文件，仅覆写 Cherry Studio 的公开语义 CSS 变量（`shadcn.css` 与 `product.css`），不依赖内部私有变量或组件 class。

| 风味 | 作用域 | 文件 |
| --- | --- | --- |
| Foam | 浅色（`:root`） | [foam.css](foam.css) |
| Cappuccino Light | 浅色（`:root`） | [cappuccino-light.css](cappuccino-light.css) |
| Cappuccino Dark | 深色（`.dark`） | [cappuccino-dark.css](cappuccino-dark.css) |
| Dirty | 深色（`.dark`） | [dirty.css](dirty.css) |
| Lungo | 深色（`.dark`） | [lungo.css](lungo.css) |
| Espresso | 深色（`.dark`） | [espresso.css](espresso.css) |
| Ristretto | 深色（`.dark`） | [ristretto.css](ristretto.css) |
| Cappuccino 自动配对 | 浅色 + 深色 | [cappulune-cappuccino.css](cappulune-cappuccino.css) |
| Dirty 自动配对 | 浅色 + 深色 | [cappulune-dirty.css](cappulune-dirty.css) |
| Foam + Espresso 自动配对 | 浅色 + 深色 | [cappulune-espresso.css](cappulune-espresso.css) |

打开 **设置 → 外观 → 自定义 CSS**，粘贴任意单风味文件或亮暗配对文件即可生效；也可以把任意一个浅色文件和一个深色文件依次粘贴到同一输入框里实现跟随系统切换。

覆盖主界面、侧边栏、消息气泡、输入框、状态反馈色及内置默认代码高亮（`--cherry-code-*`）。若代码块切换了第三方 Shiki/Prism 主题，代码高亮以所选代码主题为准。仅适用于 Cherry Studio v2.x。

如果误粘贴异常样式导致界面无法操作，可打开开发者工具控制台执行 `document.getElementById('user-defined-custom-css').remove()` 恢复。[English](README.md)
