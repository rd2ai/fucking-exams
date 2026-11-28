# Java重载与重写怎样区分，方法调用怎样确定？

## 题目

通过Java示例区分重载的编译期选择和重写的运行期分派。

## 题解

重载是在同一可见方法集合中使用相同方法名、不同参数列表；编译器根据参数数量、类型和转换规则选择签名。仅返回类型不同无法构成重载。

重写发生在子类对可继承实例方法提供新实现。调用签名确定后，运行时通常根据实际对象类型分派到覆盖实现。下面演示静态声明与实际对象的区别：

```java
class ParentTechGuide {
    String speak() { return "parent"; }
    String pick(Object x) { return "object"; }
}
class ChildTechGuide extends ParentTechGuide {
    @Override String speak() { return "child"; }
    String pick(String x) { return "string"; }
}
// 方法体内：
// ParentTechGuide p = new ChildTechGuide();
// p.speak() 返回 child；p.pick("x")选择父类型可见的pick(Object)
```
重写不会把重载选择推迟到运行时。子类方法要满足访问权限、返回类型与异常等规则，@Override帮助编译器检查。static方法属于隐藏而非实例动态重写，private与final方法也有相应限制。回答时先分清签名选哪个，再看这个签名由哪个实现执行。
