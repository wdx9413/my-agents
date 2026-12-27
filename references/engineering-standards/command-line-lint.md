# 命令行静态检查

优先运行项目已有的检查命令及配置。以下用户级工具可直接从命令行调用；使用前确认目标文件、项目配置和语言版本，报告命令、范围和结果。

- Java：`java-lint 8 path/to/File.java` 或 `java-lint 25 path/to/src`，版本参数支持 8、17、21、25。该命令运行 PMD 7 的通用规则，覆盖最佳实践、易错点、并发和性能；违规退出码为 4，解析错误为 5。它不是阿里 P3C 的完整规则，必须结合项目已有检查和代码审查。
- 阿里 Java 规则：`p3c path/to/File.java` 使用 P3C 2.1.1 的 10 组规则，默认按 Java 8 语法解析，可用 `--java-version 11` 指定旧版 PMD 支持的语法。该版本不支持 Java 17、21、25 的全部语法；解析或规则执行错误会返回非零，不能视为扫描通过。新版 Java 尚无已验证的完整 P3C 等价规则。
- Python：`ruff check path/to/file.py`，按项目配置执行。
- JavaScript / TypeScript：`eslint path/to/file.js` 使用项目 ESLint 配置；项目未接入时，`ali-eslint path/to/file.js` 使用用户级阿里基础规则，React 可用 `ali-eslint --react path/to/file.jsx`。阿里规则的 TypeScript 类型检查依赖目标项目 `tsconfig.json`；用户级基础规则不等于项目全部框架规则，Vue 文件沿用项目配置。
- 可选快速检查：`oxlint --deny-warnings path/to/file.js`。规则与 ESLint 不完全相同，不能代替项目规定的检查；省略 `--deny-warnings` 时告警通常不使命令失败。

工具安装在 `~/.local/share/agent-lint`，命令入口在 `~/.local/bin`；Ruff 使用既有用户环境。以上检查不会自行触发，Agent 应在代码修改后执行。不得以未命中告警替代类型检查、测试或业务语义审查。
