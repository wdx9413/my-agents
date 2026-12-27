# Go

- 接收方需要替换实现时，在消费处定义需要的最小接口。遵循仓库的错误包装与比对方式。沿调用链传递取消与截止时间，给启动的 goroutine 明确退出条件与所有者。 [Uber Go Style Guide](https://github.com/uber-go/guide/blob/master/style.md)
