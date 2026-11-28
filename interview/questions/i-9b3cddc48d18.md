# @Transactional在哪些场景下失效，怎样定位？

## 题目

以Spring声明式事务的默认代理模式为前提，分析事务未生效或未回滚的原因。

## 题解

排查`@Transactional`可以沿着代理入口、事务配置、实际执行结果三条线看。注解告诉Spring应怎样管理事务，调用路径和异常处理决定它最终怎样生效。

#### 先找代理入口
对象需要由Spring管理，调用要经过事务代理。同类方法直接调用另一个带注解的方法时，默认代理模式拦截不到这次内部调用。方法可见性与代理类型、Spring版本有关；对外业务入口使用可代理的公开方法最容易解释和验证。

#### 再看为何没有回滚
默认通常对运行时异常和`Error`回滚，受检异常需按业务配置。异常被方法内部捕获并正常返回时，事务拦截器也就看不到它。还应检查是否选错事务管理器、表引擎是否支持事务、传播行为是否符合预期。

```java
@Transactional(rollbackFor = Exception.class)
public void createOrderTechGuide() throws Exception {
    orderMapper.insertOrder();
    inventoryMapper.reduceStock();
    // 让需要回滚的异常传播到事务边界
}
```
上面是业务方法示意。定位时开启事务日志，观察事务是否创建、提交或回滚；涉及异步线程时，需要在新线程内建立自己的事务边界。
