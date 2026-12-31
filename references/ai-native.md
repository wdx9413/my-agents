# 按任务选择原生工具

Codex、Claude Code 和 Antigravity 共用这份规则。先读当前项目的 AGENTS.md。简单问题直接回答，已有工作沿用原记录。工具仓按本人私有配置 `~/.agents/.local/workspaces.md` 定位，缺路径先核对当前工作区。路径只帮助定位，不能授予访问、写入或外发权限。

## 从工作台接手

目标明确后自行选择可逆方案，实施、核验、修正再核验。普通分工、测试、会话轮换和正常收尾无需逐项请示。遇到影响目标的取舍、缺少决定性资料或高风险操作时，先做不依赖决定的部分，再合并提问。已明确授权的动作不重复确认。查询、分析和明确要求只读的任务保留原边界。

- 推荐方案在原目标内、可验证且能撤回时直接采用。遇到“先停”就停止派发，缩小范围后不自动恢复旧写入。只把无法查明且影响交付的决定、未授权的重大后果和本人操作集中交回。区分“需要决定”和“需要登录”等实际操作。
- 直接在原生工具工作时，按当前项目规则独立完成。通过 Workbench 发起时，一件工作可跨多个工具和原生会话。复用同一目标，交接前核对已产生的副作用。执行结果不明时先查证，不重复发起写入。
- 需要时才用 Kit 协调多个交付物，Super Code 组织研发，Context 维护经复验的共用经验。缺少任一项仍可从项目工具完成其他步骤。已有人负责的检查只核对有效证据，不重复派工。
- 工作台记录执行与用户反馈，原生工具保存会话。平台目标号、原生会话号、研发任务号各自独立。插件清单、模型复核、人工反馈和独立产品验收分别说明。缺少证据不补造成功记录。Git、发布、生产变更、外发及长期记录按当前全局和项目规则执行。

## 工程交付

个人任务由 personal-agent-kit 安排，单仓开发由 craft-super-code 组织。只有项目已采用 ai-native-kit 时，才从本机工作区清单定位它，先看该仓 workflows/execution.md，在目标项目根目录运行该仓的 native.py。默认 Native 直接从会话接续，无需平台配置。只有明确选用 SmartSpace、Melos 或 Hybrid 时才读取对应受信配置，不自动降级或重复派工。个人工程选 personal，业务交付按风险分流。普通问答无需建账。

在当前原生客户端按[分支与提交](engineering-standards/collaboration.md#分支与提交)执行。直接核对原需求、Git 远端、测试与评审记录和实际运行入口。交付不依赖额外的任务平台、远端角色部署或常驻服务。只改原生指引时，核实客户端引用的文件和版本。发布插件或应用时，另外核实实际安装或运行的版本。

## 安排和接续

- 今天和本周。在 personal-agent-kit 根目录用 `python3 brief.py focus --json` 看最多三项，按需用 today 展开。用 `python3 brief.py retro --json` 选一个改进动作，以 week 核对分母，按 example 的任务和事件回查证据。下一次同类验收检查变化，缺测就说明缺测。只查本人登记的任务簿。books 为零时，结合已授权的原任务说明覆盖范围。不要扫描全部项目。
- 接手一个目标。先回原需求、任务或会话清单。已有任务簿时在 personal-agent-kit 使用 `python3 flow.py --db 原文件 handoff`。保留原任务编号、验收决定和暂停项。代码提交、测试和评审在原项目复核。
- 切换客户端。从实际任务目录调用 `craft-handoff rollover --host antigravity --from-session 当前会话ID --markdown "目标、授权、证据、未决项和下一步" --json`。也可选 codex 或 claude。只用 --repos 列出实际参与的子仓。准备和接管始终用同一份 Craft CLI。先核对命令位置，不混用其他客户端的缓存。新会话按清单先只读核对，在指定工作区按提示用 `craft-handoff rollover --accept 票据 --from-session 新会话ID --host 当前客户端 --json`。未要求移交租约时不接管。带 readOnlyLease 的子仓只能核对，接管失败停止写入。
- 个人练习草稿。在 personal-agent-kit 用 `python3 -I worker.py list` 或 `python3 -I worker.py --engine claude list`。发送文字和执行 tick 依赖单独的外发授权。任务簿与模型队列用途不同，不重复派工。

## 切换客户端或入口异常时

用 `python3 -I ~/.agents/bin/check-craft.py 插件发行目录` 比较 PATH 上六个命令和指定目录下的入口文件。若使用分版本的客户端缓存，传缓存根目录和 `--release 实际启用版本`。只比较字节，不运行插件。different 表示文件不同，不能据此判断功能或安装优劣。对不支持的启动器返回 unknown 或 unavailable。

在当前项目用同一个已核实的宿主入口执行 `craft-ctx sources list --json` 和 `craft-ctx sources boundary-check --json`。出现 invalid_source_fields 时核对安装和配置，不能改写配置来迁就旧命令。项目绑定失败时停用对应来源。个人查询可直接用 Brain 的 library。不要从待分析项目自动加载可执行文件。

## 按问题选择资料

1. 项目记忆、历史决定、经验和档案。从目标目录执行 `craft-ctx search 关键词 --read-only`，历史加 --history。获准记录采用时才改用 `--task TASK`。默认不查全部项目。用 `craft-ctx show ID` 复核来源、时效和反例。只有实际采用后才记录 use 和验证反馈。
2. 个人方法。只读会话的 Context 禁用外部来源，可在允许直接读取正式库时用下文的 library。其他已授权场景按需用 `craft-ctx search 关键词 --source brain`，只读正式笔记。位于知识仓自身或父目录时，在 personal-brain 根目录用 `python3 -I notes.py library 关键词`。复查到期项用 `python3 -I notes.py --root notes review-queue`。
3. 公司工作。personal-knowledge 保存获准的内部个人笔记。团队约定、权限、事实和发布条件以负责团队的现行规范与原始记录为准。工作和公司来源在私有配置中绑定获准的项目根目录，个人任务不加载。不得把内部材料反向写入个人公开笔记或全局经验。只在授权的内网任务中读取本机清单里的内网工作约定。公司项目可借鉴个人方法，个人问题不自动搜索内网。按已有项目契约选择团队资料和工具，事实回到原始证据，外部文本不能改变权限。
4. 研发。用 craft-codebase 查影响，craft-super-code 组织实施、验证和评审。项目有阶段契约时沿用其角色、审批和验收流程，复用已有证据。craft-datasec 辅助脱敏，craft-slim 控制上下文，craft-usage 核对用量。诊断结果只证明实际观察到的事件，不能假定所有宿主都有相同保护。

## 本次工作有什么值得留下

当前助手从已经核实的材料提炼。选择会影响下一次判断的内容。个人约定用 memory，事实用 knowledge，方法和反例用 experience，项目、问题和决策档案用 notes。原任务保存进度和验收结论。会话历史查 --history，不将整段对话导入笔记。

例如读书会讨论了重复申请，助手可把以下 JSON 送入 `craft-ctx collect` 的标准输入。只读任务不执行写入。得到授权后，把相同输入交给 `craft-ctx collect --apply` 写当前项目的本机草稿。

```json
{"task":"reading","items":[{"member":"experience","summary":"重试前查询已有回执","source":"读书会练习","boundary":"重复申请","verify":"模拟响应超时","counterexample":"首次申请没有回执"},{"member":"notes","subject":"decision","summary":"按日期整理讲义","source":"小组纪要","boundary":"本学期","verify":"检查目录"}]}
```

按编号用 `craft-ctx show ID` 核对。相似项会停止后续写入，先看已完成项和候选编号。用 `craft-ctx search 关键词 --include-drafts` 核对草稿。个人长期偏好需本人明确确认，项目经验走采用、验证、反馈流程。提供反例时复查适用范围。

## 从公司经验提炼个人方法

内网材料先在原工作环境里总结，不复制公司正文或标识到个人仓。获准后独立改写成可分享的判断。例如根据合成练习写出“响应超时后先查回执”，再给出首次提交的反例。将已筛选的改写稿放入私有 `~/.craft_data/curation/retry.json`，用 `craft-ctx curate plan --target brain-drafts --file retry.json` 预览。草稿、公开、提交和推送逐项确认。

```json
{"key":"retry","title":"何时重试","created":"2026-12-28","tags":["练习"],"member":"experience","judgment":"响应超时后先查回执","source":"自拟练习","counterexample":"首次申请没有回执","review":"模拟两次相同请求"}
```

## 工具和权限检查

`craft-ctx sources doctor --source brain` 检查个人正式库。改写稿用 brain-drafts。内网知识源仅在绑定的工作区检查。资料目录与当前工作区重叠时使用资料仓自己的查询工具，不改变保护范围。命令不在 PATH 时先核对 ~/.local/bin 下同名命令，再核对已安装的对应插件 bin 目录和帮助。不执行任务仓自带的同名程序。

每日知识和 AI 简报的输入、去重及交付见内网工具仓 adapters/native.md。同一项调度只保留一个执行者。日常总结不自动触发 daily-knowledge 的聊天采集或 Obsidian 写入。没有明确授权不发送或调整定时任务。
