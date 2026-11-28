# Runnable和Callable有什么区别，怎样提交并取得结果？

## 题目

比较Java Runnable与Callable的签名、返回和异常，并展示线程池提交。

## 题解

Runnable的run方法返回void，签名不声明受检异常；Callable的call可以返回值并声明异常。两者都能表达待执行任务，常交给线程池而不是为每个任务直接创建线程。

```java
import java.util.concurrent.*;
class TaskTechGuide {
    static int calculateTechGuide() throws Exception {
        ExecutorService poolTechGuide = Executors.newSingleThreadExecutor();
        try {
            Future<Integer> resultTechGuide = poolTechGuide.submit(() -> 42);
            return resultTechGuide.get();
        } finally {
            poolTechGuide.shutdown();
        }
    }
}
```
submit把任务结果和异常封装在Future里。get可能等待，失败通常通过ExecutionException暴露原因；InterruptedException要按调用方取消策略处理，必要时恢复中断标志。可使用有超时的get控制等待。

Runnable也能submit，但无业务返回值的重载通常完成后得到null。取消任务通常通过中断协作实现，任务代码要响应；线程池关闭与任务完成也需按服务生命周期管理。生产上设置合适池和队列上限，避免无限积压。
