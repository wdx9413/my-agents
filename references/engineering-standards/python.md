# Python

- 新增或变更公共边界时，按仓库规范给关键参数与返回值标注类型，选择当前 Python 版本支持的语法。跨层反复传递的业务记录优先复用现有类型或模型，序列化由已有边界负责。
- 用上下文管理器释放当前方法拥有的资源。转换异常时用 `raise … from …` 保留原始原因。 [PEP 8](https://peps.python.org/pep-0008/)
- 每次调用都需要新列表、字典或集合时，以 `None` 为默认值并在函数内创建。共享默认对象只用于明确需要跨调用共享状态的接口。 [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html#Default_Argument_Values)
