# Java异常体系怎样区分Error、Exception和受检异常？

## 题目

说明Java Throwable层级、受检异常与运行时异常，展示资源关闭和处理方式。

## 题解

Throwable下主要分Error与Exception。Error通常表示运行时或资源层严重问题，业务很难按普通逻辑恢复；Exception用于表达程序或业务执行异常。RuntimeException及其子类属于非受检异常，其他常见Exception子类通常受编译期检查。

受检异常要求调用方捕获或在方法签名声明。这个分类体现语言检查规则，并不直接等同于异常是否严重或能否恢复。空指针可能只是局部代码缺陷，网络受检异常也可能让当前业务彻底失败。

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
class ReadTechGuide {
    static String firstTechGuide(Path path) throws IOException {
        try (var reader = Files.newBufferedReader(path)) {
            return reader.readLine();
        }
    }
}
```
捕获后要有明确动作：恢复、转换为有业务含义的错误，或继续抛出并保留cause。避免空catch和每一层重复打印日志。资源用try-with-resources清理，异步任务的异常通过Future、回调或执行器机制观察，防止任务悄悄失败。
