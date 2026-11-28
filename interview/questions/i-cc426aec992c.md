# Python 的 threading.local 怎样隔离线程变量？

## 题目

说明同一个 local 对象如何在不同线程保有独立属性。

## 题解

两个线程共用同一个 `threading.local()` 对象，分别写入不同的请求 ID。两边读取的是各自线程上保存的值，所以同一份日志代码可以看到当前线程对应的请求。下面的代码用 `try/finally` 在任务结束时把值删掉。

为什么要删？线程池会复用工作线程，下一个任务可能还在同一个线程上运行。如果没清理，又恰好没写入新值，它就会读到上一个请求。若并发发生在同一线程的不同协程里，则更适合使用 `ContextVar` 表达任务上下文。

如果同一线程上还会嵌套执行任务，进入时先保存旧值，结束时恢复。示例适合每次独占该值的任务入口。

```python
from threading import local

techguide_context = local()

def run_techguide(request_id, task):
    techguide_context.request_id = request_id
    try:
        return task()
    finally:
        del techguide_context.request_id
```
