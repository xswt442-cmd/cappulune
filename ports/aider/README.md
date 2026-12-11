# Aider

Seven YAML color configuration snippets for Aider (`.aider.conf.yml`).

| Flavor | Mode | File |
| --- | --- | --- |
| Foam | Light | [foam.aider.conf.yml](foam.aider.conf.yml) |
| Cappuccino Light | Light | [cappuccino-light.aider.conf.yml](cappuccino-light.aider.conf.yml) |
| Cappuccino Dark | Dark | [cappuccino-dark.aider.conf.yml](cappuccino-dark.aider.conf.yml) |
| Dirty | Dark | [dirty.aider.conf.yml](dirty.aider.conf.yml) |
| Lungo | Dark | [lungo.aider.conf.yml](lungo.aider.conf.yml) |
| Espresso | Dark | [espresso.aider.conf.yml](espresso.aider.conf.yml) |
| Ristretto | Dark | [ristretto.aider.conf.yml](ristretto.aider.conf.yml) |

Merge the matching file into `~/.aider.conf.yml` (or pass it with `aider --config`). Keep quotes around hex values so YAML does not treat `#` as a comment.

Aider's `code-theme` option only accepts built-in Pygments style names, not raw hex tokens; pair this config with a matching Cappulune terminal theme for the background. [简体中文](README.zh-CN.md)
