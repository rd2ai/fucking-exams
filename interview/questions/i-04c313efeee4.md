# Spring Boot服务怎样在启动后触发预热并控制就绪状态？

## 题目

为Spring Boot预热选择生命周期钩子，并说明健康、就绪与外部触发的关系。

## 题解

预热先区分“必须完成才能接流量”和“可以后台逐渐完成”。缓存关键字典、建立必要连接等必需步骤，可以用ApplicationRunner或CommandLineRunner，在其完成前保持外部就绪门槛；可选预取则按容量后台执行。

下面是启动钩子示例，实际预热逻辑通过已有Bean调用：

```java
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.stereotype.Component;
@Component
class WarmupTechGuide implements ApplicationRunner {
    public void run(ApplicationArguments args) {
        // 调用已初始化服务，完成必要预热并检查结果
    }
}
```
应用端口监听与业务可接流量要分开。探针、负载均衡和部署平台应遵循就绪状态；不要只因为端口能连就把新实例放入全部流量。

如果希望启动后手动发起预热，提供受权限保护、限流且幂等的管理操作，显示状态和失败原因。尽量直接调用服务层，确需自请求时处理连接、认证与超时，避免形成递归。失败后按重要程度阻止就绪或降级，并保留重试入口。
