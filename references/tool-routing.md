# 工具与护栏

## 高频工具

优先 API、MCP 或 CLI。按用户和项目指定的入口执行，否则按当前宿主实际可用的能力选择。替换工具须保持权限与数据边界，说明影响验收的差异。

| 场景 | 工具或技能 |
| --- | --- |
| 取数、指标、表结构 | 项目已有取数工具；口径见项目文档 |
| 日志、监控、Trace | 项目已有日志和监控入口 |
| 浏览器、页面验收 | 默认用 [ego-lite](#浏览器路由) 复用登录态。抓取网页不能代替点击和回读验证 |
| 本机终端与桌面操作 | 使用当前终端；业务 API、MCP 或 CLI 无法完成时，才使用已授权的 `cua-driver` 或宿主桌面工具 |
| 研发流程、评审、安全与验收 | `craft-super-code`（含 `craft-clarify`、`craft-code-review`、`craft-security`、`craft-product-qa`、`craft-rollover`），见 [PR 与评审](engineering-standards/collaboration.md#pr-与评审) |
| 排障、提交与交接 | `diagnosing-bugs`、`git`、`craft-rollover`，遵守[全局授权边界](../AGENTS.md#授权与安全) |
| Office 与文档转换 | `officecli`、`pdf`、`markitdown` |
| 幻灯片、图表、页面、UI | `archify`、`diagram-design`、`ppt-master`、`visual-explainer`、`frontend-design`、`impeccable` |
| 搜索与平台只读抓取 | `anysearch`、`agent-reach`；项目数据使用项目授权的入口 |
| 今日安排、接续、周复盘 | 按 `personal-agent-kit/workflows/ai-native.md` 选原工单、`brief.py today`、`flow.py … handoff` 或 `brief.py week`；只用获准来源，未登记不等于没有事做。研发不重复建单 |
| 阅读、个人方法和复习 | 在 `personal-brain` 查正式库 `notes.py library` 和 `notes.py --root notes review-queue`；待验证判断只作假设，先设计反例。保留草稿和公开分别确认 |
| 记忆、知识、经验和档案 | [按任务选择原生工具](ai-native.md)。`craft-context` 检索和提炼候选，按原始来源复核。实际采用后才按专项验证结果反馈。失效经验要纠正，扩大共享范围须获授权 |
| 每日知识和复盘 | 默认只整理获准来源。只有明确要求用 Obsidian 时才考虑 daily-knowledge，普通总结不启动聊天采集、自动写库或外发 |
| 团队协作 | 先查工作区的阶段契约和原任务，按私有清单定位主线、排障和产品设计资料。分支、用途和时效分别核实，归档副本不用于新增记录 |
| 辅助能力 | `craft-codebase` 定位符号和影响面；`craft-datasec` 辅助脱敏；`craft-slim` 压缩输出；`craft-usage` 核对用量。均不能代替授权、原始证据或验收 |
| 调研、润色 | `research`（输出见[调研备忘模板](../templates/research-memo.md)）、`humanizer-zh` |
| 周报、纪要、会后行动 | 按[周报模板](../templates/weekly-report.md)或[纪要模板](../templates/meeting-notes.md)核对原文。需要推进时按 `personal-agent-kit/workflows/ai-native.md` 对照已有工单，区分承诺和提议，能做的先做。发出纪要和回写工单分别核对授权 |
| 原型、任务和工作区 | `prototype`、`using-git-worktrees`；任务系统按项目约定 |

## 浏览器路由

1. 业务查询优先走获准的 API、MCP 或 CLI。需要浏览器交互或实测时，默认用 ego-lite。先读 [ego-browser Skill](~/.agents/skills/ego-browser/SKILL.md)，运行 `ego-browser skill` 查看本机指引。用户或项目明确指定的入口、既有隔离 E2E 测试按原要求执行，单列其证据范围。
2. 通过 `ego-browser nodejs` 操作。一个目标只用一个任务空间，接续先确认原页面、环境和目标对象。复用现有登录态，不导出凭据，不清理站点数据，不关闭用户页面。用户接管即停，确需登录或验证时按技能交给用户。
3. 启动、连接、沙箱或脚本传递受阻时，按 [MCP 指引](~/.agents/skills/ego-browser/references/mcp.md) 只回退 ego-browser MCP。CLI 缺失按技能安装指引诊断，不擅自安装。两条路径均不可用时报告工具阻塞和未验证项，不自行切到内置浏览器、Playwright、DevTools 或桌面。切换通道先检查当前状态，避免重复提交。
4. 页面卡住先检查加载状态、弹窗和新标签。确认没有未保存编辑或重复写入风险后，才在原空间重新加载。仅依据实际页面或接口证据判断登录态与业务结果。工具连接失败不代表登录失效，出现登录页不等于服务故障。写入后回读同一目标，未知结果先核对，不盲重试。
5. 受管研发任务在允许记录且支持 `craft-delivery browser` 时按插件手册登记通道、切换原因、登录态和验收结果。只读咨询不另行落盘。不把地址、账号、凭据、页面正文、截图或原始报错写进 Trace。

## 澄清与技术写作

假设、方案和领域边界需要进一步澄清时，按任务选 `craft-clarify`、`grilling` 或 `domain-modeling`。

流程文档先读[流程设计](engineering-standards/delivery-and-flows.md#流程设计文档)。按交付物选一个当前客户端已启用的技能（`technical-writer:*` 仅 Claude Code 插件可用），无对应插件技能时改用模板：需求用 [PRD 模板](../templates/PRD.md)，设计方案用 `technical-writer:writing-design-docs` 或 [设计文档模板](../templates/design-doc.md)，架构决策用 `technical-writer:recording-decisions` 或 [决策备忘模板](../templates/decision-memo.md)，接口契约用 `technical-writer:documenting-contracts`，操作手册用 `technical-writer:writing-runbooks`，故障复盘用 `technical-writer:writing-postmortems`，文档评审用 `technical-writer:reviewing-technical-prose` 或 [文档评审模板](../templates/doc-review.md)。

技术方案确定后，按可独立验收的结果拆分交付项，保留依赖、反例与验证入口。写入外部任务系统前核对目标和授权。

## 本机护栏

研发安全与 SQL/DDL 门禁优先由 `craft-super-code` / `craft-security` 兜底；按需核对当前环境中的密钥文件访问限制、pre-commit 和 Semgrep，区分已配置、已执行与检查通过。

## 使用原则

- 通用路由只列跨项目可用的工具，项目专用工具在对应项目规则中声明。
- Web 需求变更按影响范围选验收用例。只要求用例时标记未执行。实测按[浏览器路由](#浏览器路由)执行。
- 同类问题反复出现且可稳定判定时，优先下沉为类型、lint、测试、hook、CI 或 `craft-*` 程序化门禁，不靠文字规则；失败信息应指出位置、约定与复跑命令，存量迁移用基线区分历史与新增。
- 高风险方案需要人工批注时用 Plannotator；涉及安全边界时按项目规则运行 `craft-security` 或 Semgrep。
- 代码实现与静态检查按[编码与验证](engineering-standards/coding-and-verification.md)。
- 技能与插件维护见 [skill-maintenance.md](skill-maintenance.md)。

## 长材料处理

- 日志、大列表 JSON、批量搜索结果和长文件先在工具侧筛选。仍很长时，在原文返回模型前用 `headroom_compress`（或参考 `headroom` 技能），保留压缩结果和可回查哈希。无法提前压缩时先返回计数和相关片段。
- 用户指令、待改代码、关键报错、精确数字和小输出保留原文。引用报错、行号或测试结果前回查原文。需要完整内容时用 `headroom_retrieve` 按哈希取回。
