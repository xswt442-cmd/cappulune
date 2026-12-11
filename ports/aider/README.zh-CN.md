# Aider

七套适用于 Aider（`.aider.conf.yml`）的 YAML 配色配置片段。

| 风味 | 模式 | 文件 |
| --- | --- | --- |
| Foam | 浅色 | [foam.aider.conf.yml](foam.aider.conf.yml) |
| Cappuccino Light | 浅色 | [cappuccino-light.aider.conf.yml](cappuccino-light.aider.conf.yml) |
| Cappuccino Dark | 深色 | [cappuccino-dark.aider.conf.yml](cappuccino-dark.aider.conf.yml) |
| Dirty | 深色 | [dirty.aider.conf.yml](dirty.aider.conf.yml) |
| Lungo | 深色 | [lungo.aider.conf.yml](lungo.aider.conf.yml) |
| Espresso | 深色 | [espresso.aider.conf.yml](espresso.aider.conf.yml) |
| Ristretto | 深色 | [ristretto.aider.conf.yml](ristretto.aider.conf.yml) |

将对应文件内容合并进 `~/.aider.conf.yml`（或通过 `aider --config` 指定）。请保留十六进制色值外的引号，以免 YAML 将 `#` 解析为注释。

Aider 的 `code-theme` 仅支持内置 Pygments 样式名，不支持自定义十六进制语法色；建议搭配同风味的终端主题一起使用。[English](README.md)
