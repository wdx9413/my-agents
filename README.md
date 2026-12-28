# 本机 Agent 配置

这里维护全局授权、验收底线和工具入口。**只改一段代码，直接在目标项目做；不必先建个人任务簿。**

- 直接说“今天先做什么”“接着做这项，验到可用为止”或“复盘本周返工”。助手按 [Personal Agent Kit 的工作流程](https://github.com/wdx9413/personal-agent-kit/blob/main/workflows/ai-native.md)查允许的原记录，自己排步骤和核对结果。仅询问安排时只给建议，不领取任务。跨项目只协调里程碑，不复制原工单。
- [跨客户端工作约定](references/ai-native.md)用 `craft-context` 管理记忆、知识、经验和档案。结论回到原证据核对，个人方法查 [Personal Brain](https://github.com/wdx9413/personal-brain)。笔记不能代替项目规则或验收。

本机找不到两个个人仓库时，可在 Git 忽略的 `~/.agents/.local/workspaces.md` 中各写一行仓库名和本机真实根目录。只在需要时读取，核对仓库和权限后再操作；找不到就说明缺口，不自动克隆或上传材料。

## 写文档

从[模板目录](templates/README.md)按问题选一篇。想把同一件事讲给不同的人听，可以对照[读者怎么预约](templates/PRD.md)和[研发怎么防止重复扣名额](templates/design-doc.md)。

## 在 Claude Code 中使用 AGENTS.md

### 全局规则

1. 将本仓库放在 `~/.agents`。全局只维护 `~/.agents/AGENTS.md`，各项目的 `AGENTS.md` 仍写本项目的差异。
2. 入口默认为 `~/.claude/CLAUDE.md`；设置了 `CLAUDE_CONFIG_DIR` 时使用该目录的 `CLAUDE.md`。先核对已有文件，保留独立规则。每个入口只选一种方式：直接建指向全局文件的符号链接；或在已有文件的代码块之外单独写 `@~/.agents/AGENTS.md`。不要复制正文。
3. 新开会话，用 `/context all` 或 `/memory` 检查实际加载来源。若同时看到用户级和项目级入口，先核对两者是否指向同一源文件，避免再加一层导入。

macOS / Linux 用 `ln -s`。Windows PowerShell 使用 `New-Item -ItemType SymbolicLink`，需要创建链接的权限。下面只为**尚不存在**的 Claude 入口建链，不覆盖旧文件：

```powershell
$dir = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME '.claude' }
New-Item -ItemType SymbolicLink -Path (Join-Path $dir 'CLAUDE.md') -Target (Join-Path $HOME '.agents/AGENTS.md')
```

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
4. 验证：先检查文件指向，再在新会话核对已加载的规则和项目覆盖项。
5. 如果设置了 `CODEX_HOME`，把路径换成 `$CODEX_HOME/AGENTS.md`。Codex 不保证支持 `@` 导入，用符号链接保持单一事实来源；合并后的规则总量约 32 KiB 封顶（可通过 `project_doc_max_bytes` 调整，超限会静默跳过深层文件）。

#### Antigravity 用户级入口

1. 对照[官方规则说明](https://antigravity.google/docs/rules-workflows)检查 `~/.gemini/` 和 `~/.gemini/config/` 下已有的 `AGENTS.md`、`GEMINI.md`。规则会累加，同一份只挂一次。推荐将 `~/.gemini/AGENTS.md` 链接到 `~/.agents/AGENTS.md`，重开会话核对。
2. **可选按需条件规则**：若希望在特定文件类型或场景下自动注入专题提醒，可在 `~/.gemini/config/rules/*.md` 放置带 `trigger: glob` 或 `trigger: model_decision` 的薄指针文件，指向 `~/.agents/references/...`，不复制正文。
3. **可选技能瘦身**：通过 `~/.gemini/config/skills.json` 的 `exclude` 按需屏蔽低频技能，降低每轮技能描述的常驻 token 开销。

只维护一份 `AGENTS.md` 作为事实来源。特定工具的差异用一行 `@AGENTS.md` 或符号链接桥接，不复制内容。

规则文件只提供指引，不会安装技能或启用插件。分别检查当前客户端的技能入口、插件和事件，见[技能与插件维护](references/skill-maintenance.md)。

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
| 记忆、知识、经验和档案的检索、采用、验证反馈和纠错 | `craft-context` 插件（默认本机 `~/.craft_data/`）；召回是线索，不是采纳或验证 |
| 符号与影响分析、辅助脱敏、输出压缩、用量核对 | 分别由 `craft-codebase`、`craft-datasec`、`craft-slim`、`craft-usage` 辅助，按当前宿主实际启用能力使用 |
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
- `humanizer-zh`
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

### 引用自 SmartWork

本机按需安装 `smartwork-cli` 和 `smartwork-grove`。使用前核对当前工作区的权限和数据范围。
