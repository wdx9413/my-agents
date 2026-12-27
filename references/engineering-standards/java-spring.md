# Java 与 Spring

- **框架选型。** 已有项目及其新增模块沿用项目技术栈。新建 Java 后端服务且项目没有既定选型时，默认使用 Spring Boot；需要访问关系数据库时，持久层优先使用 MyBatis。
- **JDK。** 本机交互式 Zsh 可用 `jdk8`、`jdk17`、`jdk21`、`jdk25` 切换到相应版本。新 Java 项目优先 JDK 25，构建、CI 与部署环境须兼容。已有项目及其新增模块沿用现有基线。
- **JSON。** 新增 JSON 读写统一用 Jackson，复用项目已配置的映射器。禁止新增 Fastjson 或 Fastjson2 依赖及调用。迁移存量调用时用历史样本核对字段名、日期、数值和空值的兼容性。大整数 JSON 字段见[接口契约规则](interfaces-and-failures.md#契约与兼容性)。
- **Guava。** 简单分组优先用 JDK。模块已使用 Guava 且语义匹配时，复用 `Multimap` 或 `BiMap`。新增 Guava 应能省去手写约束，例如用 `BiMap` 保证值唯一并支持反向查找。 [Guava 集合语义](https://github.com/google/guava/wiki/NewCollectionTypesExplained)
- **依赖声明。** 代码直接使用的第三方库在所属模块显式声明。版本沿用项目的依赖管理平台或 BOM。新增、升级时核对最终解析版本及冲突，尤其是 Jackson 各模块的兼容组合。 [Jackson BOM](https://github.com/FasterXML/jackson-bom)
- **Spring 与资源。** 必需依赖优先用构造器注入。方法持有的资源用 try-with-resources，托管资源遵循框架生命周期。实体与 API 的可见字段或生命周期不同时，在边界转换。
- **事务。** 从真实调用入口验证事务传播和异常回滚规则。跨服务副作用见[状态与并发](state-and-concurrency.md)。 [Spring 事务回滚](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html)
- **线程上下文。** 在线程池任务中写入 `ThreadLocal` 时，沿用项目已有的上下文传递与清理机制。由当前任务持有的值在 `finally` 中移除，验证复用线程时不会把上一次请求的上下文带入下一次。 [阿里巴巴 Java 开发手册](https://github.com/alibaba/Alibaba-Java-Coding-Guidelines)
- **精确十进制。** 金额或其他要求十进制精确的计算，沿用项目的整数最小单位或 `BigDecimal` 方案。十进制输入从字符串或整数构造，避免先经过 `float`/`double` 运算，按业务契约指定舍入规则。 [BigDecimal 文档](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html)
- **对象相等。** 修改 `equals` 时同步核对 `hashCode`，用作为 `Map` 键或 `Set` 元素的样例验证查找和去重行为。 [Object 文档](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html)
- **集合键冲突。** 使用 `Collectors.toMap` 时核对键是否可能重复。可能重复时按业务规则选择报错或明确的合并策略，并用重复键样例验证结果。 [Collectors 文档](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)
