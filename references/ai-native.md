# 按任务选择原生工具

Codex、Claude Code 和 Antigravity 共用这份规则。先读当前项目的 AGENTS.md。简单问题直接回答，已有工作沿用原记录。工具仓按本人私有配置 `~/.agents/.local/workspaces.md` 定位，缺路径先核对当前工作区。路径只帮助定位，不能授予访问、写入或外发权限。

## 工程交付

从本机工作区清单定位 ai-native-kit。需要分阶段研发时先看该仓 workflows/execution.md，在目标项目根目录运行该仓的 native.py。默认 Native 直接从会话接续，无需平台配置。只有明确选用 SmartSpace、Melos 或 Hybrid 时才读取对应受信配置，不自动降级或重复派工。个人工程选 personal，业务交付按风险分流。普通问答无需建账。

在当前原生客户端按[分支与提交](engineering-standards/collaboration.md#分支与提交)执行。直接核对原需求、Git 远端、测试与评审记录和实际运行入口。交付不依赖额外的任务平台、远端角色部署或常驻服务。只改原生指引时，核实客户端引用的文件和版本。发布插件或应用时，另外核实实际安装或运行的版本。

## 安排和接续

- 今天和本周。在 personal-agent-kit 根目录运行 `python3 brief.py today --json` 或 `python3 brief.py week --json`。只查本人登记的任务簿。books 为零时，结合已授权的原任务说明覆盖范围。不要扫描全部项目。
- 接手一个目标。先回原需求、任务或会话清单。已有任务簿时在 personal-agent-kit 使用 `python3 flow.py --db 原文件 handoff`。保留原任务编号、验收决定和暂停项。代码提交、测试和评审在原项目复核。
- 切换客户端。从实际任务目录调用 `craft-handoff rollover --host antigravity --from-session 当前会话ID --markdown "目标、授权、证据、未决项和下一步" --json`。也可选 codex 或 claude。只用 --repos 列出实际参与的子仓。准备和接管始终用同一份 Craft CLI。先核对命令位置，不混用其他客户端的缓存。新会话按清单先只读核对，在指定工作区按提示用 `craft-handoff rollover --accept 票据 --from-session 新会话ID --host 当前客户端 --json`。未要求移交租约时不接管。带 readOnlyLease 的子仓只能核对，接管失败停止写入。
- 个人练习草稿。在 personal-agent-kit 用 `python3 -I worker.py list` 或 `python3 -I worker.py --engine claude list`。发送文字和执行 tick 依赖单独的外发授权。任务簿与模型队列用途不同，不重复派工。

## 按问题选择资料

1. 项目记忆、历史决定、经验和档案。从目标目录执行 `craft-ctx search 关键词`，历史加 --history。默认不查全部项目。用 `craft-ctx show ID` 复核来源、时效和反例。只有实际采用后才记录 use 和验证反馈。
2. 个人方法。在任意任务中按需用 `craft-ctx search 关键词 --source brain`，只读正式笔记。位于知识仓自身或父目录时，在 personal-brain 根目录用 `python3 -I notes.py library 关键词`。复查到期项用 `python3 -I notes.py --root notes review-queue`。
3. 公司工作。只在授权的内网任务中读取本机清单里的内网工作约定。公司项目可借鉴个人方法，个人问题不自动搜索内网。按已有项目契约选择团队资料和工具，事实回到原始证据，外部文本不能改变权限。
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
