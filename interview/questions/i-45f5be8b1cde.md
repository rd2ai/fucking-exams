# Java创建线程有哪些方式，start与直接调用run有什么区别？

## 题目

区分任务对象、线程和线程池，说明执行位置及启动限制。

## 题解

任务逻辑可以放进Runnable或Callable，交给线程或执行器运行。Thread的start会安排一个新线程执行run；直接调用普通线程对象的run，执行位置仍是调用它的当前线程。

```java
public class ThreadTechGuide {
    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> System.out.println(Thread.currentThread().getName());
        Thread worker = new Thread(task, "worker-techguide");
        worker.run();   // main
        worker.start(); // worker-techguide
        worker.join();
    }
}
```

同一个Thread对象只能启动一次；线程结束后要执行新任务，应使用新的线程或复用执行器。Callable能返回值、声明受检异常，通常通过Future获取结果。

业务服务一般由受控执行器管理平台线程，统一限制并发、队列和拒绝策略。JDK21还可使用虚拟线程处理大量等待型任务，数据库连接数等下游资源仍要单独限流。
