# Java虚拟线程怎样承载阻塞任务，有哪些使用边界？

## 题目

以JDK 21为基准，说明虚拟线程的调度、阻塞处理与资源约束，并提示版本差异。

## 题解

虚拟线程是JVM管理的轻量线程，运行时挂载到平台线程上执行。遇到受支持的阻塞操作时，可以卸载并让出承载线程，让其他虚拟线程继续运行，因此适合大量需要等待I/O的任务。

```java
import java.util.concurrent.Executors;
class DemoTechGuide {
    public static void main(String[] args) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            var task = executor.submit(() -> "任务完成");
            System.out.println(task.get());
        }
    }
}
```
这个JDK 21示例按任务创建虚拟线程。它减少线程等待时的资源负担，CPU密集计算的上限仍由处理器决定；数据库连接、接口配额和内存也需要信号量或其他机制限制。

以JDK 21讨论固定到承载线程的情况时，要关注`synchronized`中的部分阻塞路径以及本地调用。后续版本已有改进，具体应核对目标JDK。迁移前测尾延迟、连接数与固定事件，并检查ThreadLocal等按线程保留的大对象。
