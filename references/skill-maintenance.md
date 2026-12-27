# 本机 Skill 与插件维护

共享技能放在 `~/.agents/skills`。Codex 可直接发现；Claude Code 与 Antigravity CLI 按当前配置目录和版本链接需要的技能。全局规则、共享技能和插件是三个独立入口。 [Codex 技能发现](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

- **共享技能目录（`~/.agents/skills`）**：仅用于本机安装和链接，不随本仓库发布。
- **插件技能**：`craft-super-code`（含 `craft-clarify`、`craft-code-review`、`craft-security`、`craft-product-qa`、`craft-rollover`）、`craft-context`、`craft-codebase`、`craft-datasec`、`craft-slim`、`craft-usage`、`technical-writer` 等由各客户端插件体系独立维护，不放入 `~/.agents/skills`。
- **冲突与去重**：外部原版与镜像同名时优先外部原版；避免在 `~/.agents/skills` 中为同一目标保留多个符号链接（如同时存在指向同一目录的别名链接），防止重复加载浪费常驻 token。
- **路由边界**：项目专用工具只在对应项目的规则中声明，不写入全局规则或通用工具清单。

## 检查是否真的接入

先查当前宿主的插件清单，确认来源、版本和启用状态。再用 [Craft Marketplace](https://github.com/wdx9413/craft-marketplace) 的 Doctor 检查该端实际加载的插件目录，最后在新会话用无敏感信息的小任务核对事件和预期结果。安装成功、脚本可运行、宿主实际触发是三件事。`execution` 或 `trust` 为 `unknown` 时，不能声称保护已生效。

- 本地市场可能直接读取源码，其他客户端可能使用安装时的缓存。升级时核对实际加载路径和版本，不能只看市场版本号。
- `craft-datasec` 的事件覆盖因宿主而异。提交材料前先检查接收方、授权和敏感内容，不能把插件当作发送前的最后一道拦截。
- `craft-context` 的自动学习、记忆同步、验证回执和草稿是不同的写入路径。关闭自动学习不代表不落盘。持久化个人偏好、将草稿转为长期记忆或扩大共享范围前先确认。
- 插件缺失或不可用时，按[工程索引](engineering-standards.md)和项目检查命令完成等效验证；无法替代的检查标出缺口，不自动安装或授信。
