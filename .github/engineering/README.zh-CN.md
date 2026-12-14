# 工程约定

Cappulune 是设计项目，只附带少量支撑代码。基础设施只在确实解决问题时添加。

- 个人路径、机器专用脚本、凭据、临时实验和 Agent 日志不进入 Git；可移植的项目脚本可以保留。
- 文档只描述实际设计和已支持的功能。未经维护者批准，不改动已确定的配色和品牌资产。
- 定稿资源放在 `logo/`，只维护一份英文 README。
- 成套样式使用相同的 64、256 和 1024 像素 PNG 文件名。以 1024 像素文件为新增尺寸的来源，替换资源前检查透明度和缩小后的辨识度。
- 文档服务于读者。不强制规定层级、翻译、章节数量或文案检查规则。
- 使用简短的 Conventional Commit。任务获得授权后，可直接推送到 `main` 或 `dev`；PR 可选。
- Changelog 在 **What's Changed** 下记录用户可感知的改动。**A Closer Look**、截图、兼容性说明等标题按需使用，不强制 Added/Fixed/Improved 分类。
- 涉及配色时，检查颜色数据、生成文件和真实视觉效果。如实说明限制，不虚构无障碍或平台支持结论。

## 发布

[CI 工作流](../workflows/ci.yml)会核对生成的端口文件、构建站点、检查 npm 打包，并将 VSIX 和色板文件上传到 Actions。发版前，从通过的运行记录下载 VSIX，安装并检查主题。

在 [npm 包清单](../../package.json)中设置版本，重新生成端口文件，并在[更新日志](../../CHANGELOG.md)中添加对应版本。发布提交通过 CI 后推送同版本 tag。GitHub Release 附带 VSIX、Windows Terminal 配色、CSS、色板 JSON 和全部端口的 ZIP 包。

在两个平台的 Trusted Publishing 设置中绑定仓库 `xswt442-cmd/cappulune` 和工作流 `publish.yml`，Environment 留空。GitHub Release 公开后，在 `main` 手动运行[平台发布工作流](../workflows/publish.yml)，填 tag 并选择平台。Marketplace 使用 GitHub 上的 VSIX，npm 从 tag 读取并发布包。

仓库入口见 [AGENTS.md](../../AGENTS.md)。[English](README.md)
