# Java 21 有哪些值得了解的新特性？

## 题目

选几项 Java 21 的代表特性，说明各自解决的开发问题，并区分正式与预览功能。

## 题解

面试里可以选三类讲。并发方面，虚拟线程适合一个请求一个线程、请求中又常等待数据库或 HTTP 响应的场景。等待期间可以让出承载它的平台线程。下游连接池仍要控制并发，上了虚拟线程也要限制同时打到数据库的请求数。

语言方面，`switch` 可以按对象类型选分支，record 模式还能直接拆出字段。例如处理支付结果时，可以把成功记录的订单号直接绑定到局部变量。以下是放在类里的成员示例。

```java
record Paid(String orderId) {}

static String describeTechGuide(Object event) {
    return switch (event) {
        case Paid(String orderId) -> "支付完成 " + orderId;
        case null -> "缺少事件";
        default -> "其他事件";
    };
}
```

集合方面，Sequenced Collections 给有明确遍历顺序的集合提供统一的取首尾和反向视图接口。比如 `LinkedHashSet` 还保留去重语义，可以通过 `getFirst()` 取遍历顺序里的第一项。结构化并发在 Java 21 属于预览功能，跨项目使用前要核对目标版本。
