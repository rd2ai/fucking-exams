# Go Context怎样传播超时、取消与请求级状态？

## 题目

用Go Context传播调用截止时间和取消，说明Value的适用范围。

## 题解

Context携带截止时间、取消信号和请求范围值。入口创建或接收ctx，调用数据库、HTTP和子任务时继续传递；子Context可以缩短期限，父取消会传播给相应子任务。

```go
package example
import (
    "context"
    "time"
)
func waitTechGuide(parent context.Context) error {
    ctx, cancel := context.WithTimeout(parent, time.Second)
    defer cancel()
    select {
    case <-time.After(2 * time.Second):
        return nil
    case <-ctx.Done():
        return ctx.Err()
    }
}
```
取消是协作信号，任务或客户端库要观察Done或支持ctx，才能及时停止；它不会自动撤销已经完成的外部写操作。跨机器需要把截止时间和必要元数据映射到协议，由远端建立自己的上下文。

Value适合请求级追踪等数据，不用它隐藏必需业务参数或塞大量对象。context通常显式作为首个参数传递，取消函数及时调用，异步任务若脱离请求也要明确自己的生命周期。
