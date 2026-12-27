# 本机 Skill 与插件维护

本机以 `~/.agents/skills` 作为跨客户端共享技能入口：Codex 直接发现该目录，Claude Code（`~/.claude/skills`）与 Antigravity（`~/.gemini/antigravity-cli/skills`）通过符号链接读取同一份文件。技能、插件及其依赖工具是否可用，以当前客户端实际启用为准。 [Codex 技能发现](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

- **共享技能目录（`~/.agents/skills`）**：仅用于本机安装和链接，不随本仓库发布。
- **插件技能**：`craft-super-code`（含 `craft-clarify`、`craft-code-review`、`craft-security`、`craft-product-qa`、`craft-rollover`）、`craft-context`、`craft-codebase`、`craft-datasec`、`craft-slim`、`craft-usage`、`technical-writer` 等由各客户端插件体系独立维护，不放入 `~/.agents/skills`。
- **冲突与去重**：外部原版与镜像同名时优先外部原版；避免在 `~/.agents/skills` 中为同一目标保留多个符号链接（如同时存在指向同一目录的别名链接），防止重复加载浪费常驻 token。
- **路由边界**：项目专用工具只在对应项目的规则中声明，不写入全局规则或通用工具清单。
