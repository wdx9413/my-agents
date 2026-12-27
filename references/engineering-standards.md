# 工程总纲与专题索引

写/改代码先读[编码与验证](engineering-standards/coding-and-verification.md)；代码评审直接按[PR 与评审](engineering-standards/collaboration.md#pr-与评审)。技术方案、架构设计、线上变更或跨栈任务按本页总纲与路由表选读对应专题。

## 按影响执行

研发分级、前置澄清（`craft-clarify`）、增量验证、安全/DDL 门禁、子代理评审（`craft-code-review`）和独立验收（`craft-product-qa`）优先由 `craft-super-code` 组织，跨会话知识由 `craft-context` 管理；沿用已有成果，不重复建档。插件不可用时按下列范围兜底，必需检查无法完成就列出阻塞项：

- **轻量**（文案、纯样式）：核对差异与实际呈现。
- **常规**（功能、修复、重构）：查入口、调用方、项目检查命令和相关 CI，逐项关联验收条件、实现与证据，检查遗漏、反例和范围外改动。
- **高风险**（跨仓/跨服务、契约、权限、线上、资金、用户数据、并发、迁移或回滚）：先说明假设、范围、非目标与验收条件；核心链路、批处理、调度、SQL 扫描和分布式协调按影响核对生产基线、成本、执行计划、一致性与资源峰值。

业务预期以已确认规则和契约为准，实现以当前代码和测试为准，运行事实按环境取证；差异记录并复核。共享结论保留仓内出处，个人记忆（`craft-context`）只作检索线索。

新建项目规则用[项目模板](../templates/project-AGENTS.md)。涉及凭据先查[凭据配置](engineering-standards/security-and-privacy.md#凭据配置)。

## 方案与验收总纲

- **第一性原理与关键假设核实。** 先明确要解决的问题与必须满足的约束，优先选择能满足验收条件的极简可靠方案。复杂方案依赖尚未证实的关键假设时，说明什么情况会改变选择，并用现有调用方、真实样例或最小实验核对该假设。
- **可观察验收口径。** 当验收口径影响实现时，先在任务说明中写清可观察结果：延迟目标注明计时起止、请求样本、负载、缓存状态与统计窗口，区分单次上限与 P99；涉及数据新鲜度写明允许读旧值的条件；限时可见写清时限及逾期行为。实现偏离预期按原口径修复；业务预期变化先更新验收项并记录原因。

## 按任务读取

按行为变化和风险选读相关小节。语言或框架细节优先查目标模块配置、版本和现有实现，项目约定不足或涉及专项风险时再查语言专题。跨栈任务核对各端实际受影响的边界。

| 触发条件 | 对应专题 |
| --- | --- |
| 写/改代码、日常编码约束、静态检查与增量覆盖率 | [编码与验证](engineering-standards/coding-and-verification.md) |
| 多人跨模块交付、分工或联调 | [跨模块交付](engineering-standards/delivery-and-flows.md#跨模块交付) |
| 有线上影响的发布方案、核心链路改造（生产基线/混跑/回滚/行为与成本增量）、配置切换或数据迁移 | [发布验收](engineering-standards/delivery-and-flows.md#发布验收) |
| 断言有效性、依赖选择、端到端或跨端验收 | [测试与跨端验收](engineering-standards/testing.md) |
| 线上告警、故障、复盘、容量、灰度或调度资源观测 | [可观测性与运维](engineering-standards/observability-and-ops.md) |
| 分支、提交、代码评审、PR、版本或变更日志 | [协作与交付](engineering-standards/collaboration.md) |
| 安全基线、不可信内容、依赖或供应链 | [安全与隐私](engineering-standards/security-and-privacy.md) |
| 新业务方案、核心业务规则变化，或调整模块职责、数据归属及依赖方向 | [领域与模块设计](engineering-standards/interfaces-and-failures.md#领域与模块设计) |
| 新增或修改密码、令牌、密钥等配置 | [凭据配置](engineering-standards/security-and-privacy.md#凭据配置) |
| 公开接口、授权、事件格式或历史数据变化 | [契约与兼容性](engineering-standards/interfaces-and-failures.md#契约与兼容性) |
| API 设计、错误体、限流或版本弃用 | [API 设计](engineering-standards/interfaces-and-failures.md#api-设计) |
| 外部 I/O、重试、降级、跨服务回调重入、边界极端情况、热点耗时或共享资源峰值（用相同代表性负载对比前后指标） | [超时、异常与稳定性](engineering-standards/interfaces-and-failures.md#超时异常与稳定性) |
| 跨请求共享或持久化状态、重复提交、事务或并发写入 | [状态、原子性与幂等](engineering-standards/state-and-concurrency.md#状态原子性与幂等) |
| 锁竞争、续租、租约失效、多实例调度协调（Redis 锁与 MySQL 短事务边界） | [锁与租约](engineering-standards/state-and-concurrency.md#锁与租约) |
| 批量处理、周期调度、定时/轮询/补偿任务、多实例负载或游标推进 | [批量与周期调度](engineering-standards/state-and-concurrency.md#批量与周期调度) |
| Redis 缓存键、失效策略或事务 | [Redis](engineering-standards/state-and-concurrency.md#redis) |
| 消息收发、确认或重放 | [MQ](engineering-standards/state-and-concurrency.md#mq) |
| InnoDB 查询、事务或迁移 | [MySQL](engineering-standards/state-and-concurrency.md#mysql) |
| 新建或修改 Java 服务、Spring 组件、Maven 依赖或 JDK 配置 | [Java 与 Spring](engineering-standards/java-spring.md) |
| 新建 Web 前端或修改 Vue、TypeScript、页面交互及请求状态 | [TypeScript 与前端](engineering-standards/web-frontend.md) |
| 前端可访问性、国际化、性能预算或埋点 | [前端质量](engineering-standards/frontend-quality.md) |
| 编写或修改 Python 服务、脚本或任务 | [Python](engineering-standards/python.md) |
| 编写或修改 Go 模块 | [Go](engineering-standards/go.md) |
| MySQL 数据模型、建表或表结构变更的方案与评审，或编写、修改 SQL 查询、分页、`LIMIT`/扫描边界及批量写入 | [SQL 与数据库](engineering-standards/sql.md) |
| 数据生命周期、备份恢复或数据质量 | [SQL 与数据库 › 数据治理](engineering-standards/sql.md#数据治理) |
| 修改 Flutter 平台通道、页面生命周期或 Android、iOS 宿主构建配置 | [移动端宿主与构建](engineering-standards/mobile.md) |
