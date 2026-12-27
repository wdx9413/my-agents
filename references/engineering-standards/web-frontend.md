# TypeScript 与前端

- 新建 Web 前端且没有既定框架时，优先选 Vue。已有项目及其新增页面沿用所在项目的框架。
- 界面文案应帮助用户判断状态或执行操作。删去重复提示，保留必要的操作条件、状态反馈和出错后的恢复方式。

- 接口、事件及存储读入的未知值先按已有解析器或类型收窄处理，避免用 `any` 或类型断言绕过运行时校验。接口响应、展示状态与提交数据有不同约束时分别建模。
- 用户发起的异步操作按需表达进行中、空、失败和成功。处理重复提交、过期响应覆盖新状态和取消后的恢复，复用框架已有机制。后端副作用的幂等由写入端保证。 [TypeScript 类型收窄](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
- Vue 列表渲染为每个节点使用稳定且唯一的 `key`。需要按条件显示列表时，先筛选数据或在外层判断，避免在同一元素同时使用 `v-if` 和 `v-for`。 [Vue 必要规则](https://vuejs.org/style-guide/rules-essential.html)
- 用户或第三方内容优先按文本展示。功能确需渲染 HTML 或使用动态 URL 时，复用项目已有的净化与校验入口，核对内容来源、允许的协议及目标，验证不可信输入的实际效果。 [Vue 安全指南](https://vuejs.org/guide/best-practices/security.html)
