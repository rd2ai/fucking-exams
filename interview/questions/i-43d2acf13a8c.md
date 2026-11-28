# JDK动态代理和基于子类的代理有什么区别？

## 题目

比较接口代理与子类代理，并说明调用边界。

## 题解

动态代理在调用方与目标对象之间增加一个入口，把日志、鉴权、事务等公共逻辑放在这个入口处理。JDK代理与子类代理的差异，来自代理类怎样建立。

#### 两种代理如何接住调用
JDK动态代理根据接口生成代理类，方法调用交给InvocationHandler；子类代理继承目标类，通过覆写可增强的方法加入逻辑。前者围绕接口契约工作，后者受继承与方法可覆盖性约束。

```java
interface GreetingTechGuide { String hello(); }
GreetingTechGuide targetTechGuide = () -> "hello";
GreetingTechGuide proxyTechGuide = (GreetingTechGuide) Proxy.newProxyInstance(
    GreetingTechGuide.class.getClassLoader(),
    new Class<?>[]{GreetingTechGuide.class},
    (proxy, method, args) -> method.invoke(targetTechGuide, args)
);
System.out.println(proxyTechGuide.hello());
```

#### 从代理进入才会触发相应增强
在Spring默认代理模式下，外部调用Bean代理会经过拦截器；目标对象内部`this`调用直接发生在目标对象上。分析事务是否生效，要看这次调用经过哪条路径，以及是否已经处于外层事务。

生产代理还需处理Object方法、异常展开和代理身份等细节。把职责拆到合适Bean，让调用关系明确，通常更容易维护。

#### 代理对象与目标对象
调用方拿到的可能是代理，代理内部持有目标对象并组织拦截链。检查对象类型、接口和调用栈，能帮助判断增强入口。equals、hashCode与toString等Object方法的处理也要明确，避免代理用于集合或日志时出现难理解行为。
