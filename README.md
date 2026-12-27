# 本机 Agent 配置

## 写文档

从[模板目录](templates/README.md)按问题选一篇。想把同一件事讲给不同的人听，可以对照[读者怎么预约](templates/PRD.md)和[研发怎么防止重复扣名额](templates/design-doc.md)。

## 在 Claude Code 中使用 AGENTS.md

### 全局规则

1. 将本仓库放在 `~/.agents`。
2. 打开或创建 `~/.claude/CLAUDE.md`，保留已有内容，在代码块之外单独添加下面一行。

   ```text
   @~/.agents/AGENTS.md
   ```

3. 新开 Claude Code 会话，运行 `/context all`，在 **Memory files** 中检查加载情况。也可用 `/memory` 查看和打开规则文件。

只保留这一种加载方式。不要再把 `AGENTS.md` 符号链接到 `~/.claude`，否则同一份规则会被加载两次。

[规则文件导入说明](https://code.claude.com/docs/en/memory#import-additional-files) · [加载排查](https://code.claude.com/docs/en/memory#troubleshoot-memory-issues)

### 项目规则

将 `AGENTS.md` 放在仓库根目录。Claude Code 从 2.1.277 起支持直接加载。默认情况下，如果工作目录或其上级目录存在 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md`，Claude Code 会选用这些项目规则文件。要同时加载两套规则，在 Claude Code 中运行 `/config`，将 **Project instructions** 设为 `claude-md-and-agents-md`。若当前会话不支持直接加载，可在与 `AGENTS.md` 同目录的 `CLAUDE.md` 中加入 `@AGENTS.md`。 [项目规则加载说明](https://code.claude.com/docs/en/memory#agentsmd)

项目入口模板见 [templates/project-AGENTS.md](templates/project-AGENTS.md)。

### 其他编码工具

`AGENTS.md` 是跨工具格式，但各工具的读取方式不同：

- Codex 默认把多个 `AGENTS.md` 合并后注入，总量约 32 KiB 封顶，超长会被截断。
- Zed、Cursor 等工具有各自的规则文件和解析顺序，可能先读到旧文件。
- Claude Code 在项目没有 `CLAUDE.md` 时才回退读取 `AGENTS.md`，且受 **Project instructions** 设置影响。

#### Codex 用户级入口

1. 创建目录：`mkdir -p ~/.codex`。
2. 建立符号链接：`ln -s ~/.agents/AGENTS.md ~/.codex/AGENTS.md`；已有同名文件时先备份或合并，再替换为链接。
3. 如果已有 `~/.codex/AGENTS.override.md`，它优先于 `AGENTS.md`；先核对其中是否有旧规则，或把覆盖内容合并回本仓库。
4. 验证：`codex --ask-for-approval never "Summarize the current instructions."`。
5. 如果设置了 `CODEX_HOME`，把路径换成 `$CODEX_HOME/AGENTS.md`。Codex 不保证支持 `@` 导入，用符号链接保持单一事实来源；合并后的规则总量约 32 KiB 封顶（可通过 `project_doc_max_bytes` 调整，超限会静默跳过深层文件）。

#### Antigravity 用户级入口

1. 建立符号链接：`ln -s ~/.agents/AGENTS.md ~/.gemini/AGENTS.md`（覆盖 Antigravity App、Antigravity CLI 与 Antigravity IDE/插件全部端；单文件上限 24 KB，常驻与全局规则共享 20,000 tokens 预算）。
2. **可选按需条件规则**：若希望在特定文件类型或场景下自动注入专题提醒，可在 `~/.gemini/config/rules/*.md` 放置带 `trigger: glob` 或 `trigger: model_decision` 的薄指针文件，指向 `~/.agents/references/...`，不复制正文。
3. **可选技能瘦身**：通过 `~/.gemini/config/skills.json` 的 `exclude` 按需屏蔽低频技能，降低每轮技能描述的常驻 token 开销。

只维护一份 `AGENTS.md` 作为事实来源。特定工具的差异用一行 `@AGENTS.md` 或符号链接桥接，不复制内容。

共享规则可按客户端使用已启用的技能。Codex 直接发现 `~/.agents/skills`，本机 Claude Code 通过 `~/.claude/skills` 的符号链接访问该目录。插件和所需工具按客户端配置。 [本机技能维护](references/skill-maintenance.md)

### 维护规则

- 根文件只保留跨任务、代码里看不出来的约束。任务细节（含线上/调度/SQL/稳定性细则）放 `references/`，按需读取。
- 根文件控制在 50 行 / ~3 KB 以内，所有外部引用写成 `~/.agents/...`，避免作为全局规则跨仓库加载时相对路径失效；超出时优先下沉到专题，而不是继续加规则。
- 新增场景时先加路由行，指向本机已有技能；只有技能不知道的团队约定才写专题。新增技能前先查本机是否已有同类能力，避免重复和固定 token 成本。
- `references/work-conventions.md` 控制在 50 行以内，模板控制在 15–45 行。
- 新增专题或模板后，提交时把它们纳入版本控制，避免根入口引用远端不存在的文件。
- 同一错误反复出现时，先判断能否用 hook、lint、CI 或测试拦住。能用护栏就不用文字规则。
- 每季度复核一次：删除模型本来就会遵守的规则，更新失效路径和工具名。
- **保留 README 技能清单**：常用技能及其历史清单供人工查阅，精简配置时不要删除。
- 规则变更记录在 [CHANGELOG.md](CHANGELOG.md)。

## 规则放在哪里

| 内容 | 维护入口 |
| --- | --- |
| 跨客户端授权、安全、交付底线与常驻偏好 | [全局规则](AGENTS.md) |
| 研发流程、简洁编码基线、安全/DDL 门禁、评审、QA 与交接 | `craft-super-code` 插件（内置 `craft-clarify` / `craft-code-review` / `craft-security` / `craft-product-qa` / `craft-rollover`） |
| 跨会话记忆、知识沉淀、本机环境参数与文档审计 | `craft-context` 插件（数据收口于 `~/.craft_data/`） |
| 领域/并发/SQL/线上专项检查、本机静态检查与无插件兜底 | [工程索引](references/engineering-standards.md)、[编码与验证](references/engineering-standards/coding-and-verification.md) |
| 项目命令、差异基线、覆盖率阈值与 CI | 仓库自身配置和项目规则，见[项目模板](templates/project-AGENTS.md) |
| 非研发写作、长度预算、模板与非 craft 工具路由 | [工作约定](references/work-conventions.md)、[工具路由](references/tool-routing.md)、[templates/](templates/) |

全局规则提供默认值，不会修改项目 CI 或替插件传参。规划时逐项核对有效阈值和来源。长材料先筛选，引用关键证据前回查原文。

## Skill 目录

> 常用技能和已删除技能的清单供人工查阅，不要整段删除或替换为查看命令。仅在明确要求时增量同步。

以下按入口名列出部分常用技能。清单不代表本机已安装，实际可用性以当前客户端为准。共享技能放在 `~/.agents/skills`，插件由各客户端管理。仓库忽略本机技能、安装状态和 `.local/` 中的个人配置，克隆后需要按需安装。详见[技能与插件维护](references/skill-maintenance.md)。

公开来源：`pdf` 见 [Anthropic Skills](https://github.com/anthropics/skills/tree/main/skills)，`markitdown` 见 [K-Dense Skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/markitdown)。

### 常用技能（44）

- `agent-reach`
- `anysearch`
- `archify`
- `cn-humanizer`
- `code-review`
- `codebase-design`
- `create-statusline`
- `database-schema-designer`
- `diagnosing-bugs`
- `diagram-design`
- `domain-modeling`
- `ego-skills`
- `find-skills`
- `frontend-design`
- `grill-me`
- `grill-with-docs`
- `grilling`
- `handoff`
- `headroom`
- `imagegen`
- `impeccable`
- `implement`
- `improve-codebase-architecture`
- `markitdown`
- `officecli`
- `openai-docs`
- `pdf`
- `ponytail`
- `ppt-master`
- `prototype`
- `research`
- `resolving-merge-conflicts`
- `retro`
- `review-agent`
- `setup-matt-pocock-skills`
- `skill-creator`
- `skill-installer`
- `tdd`
- `to-spec`
- `to-tickets`
- `ub-mode`
- `using-git-worktrees`
- `visual-explainer`
- `writing-for-agents`

### 常用技能（已删除）（32）

以下技能曾列入常用技能，但当前不在 `~/.agents/skills` 目录中。其中 `banner-design`、`brand`、`design`、`design-system`、`ui-styling`、`ui-ux-pro-max` 仍可通过 ui-ux-pro-max 插件使用。保留名称便于查找历史。

- `answer-me-with-html`
- `ask-matt`
- `banner-design`
- `brainstorming`
- `brand`
- `design`
- `design-system`
- `docx`
- `git-guardrails-claude-code`
- `hallmark`
- `hatch-pet`
- `i-have-adhd`
- `implement-spec`
- `migrate-to-shoehorn`
- `playwright`
- `pptx`
- `pr`
- `scaffold-exercises`
- `screenshot`
- `setup-pre-commit`
- `speak-human`
- `teach`
- `to-questionnaire`
- `triage`
- `ui-styling`
- `ui-ux-pro-max`
- `wait-what`
- `wayfinder`
- `web-incremental-acceptance`
- `wizard`
- `writing-plans`
- `xlsx`
