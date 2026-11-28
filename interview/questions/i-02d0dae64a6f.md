# Java构造方法能用final修饰吗，编译期怎样检查？

## 题目

解释Java构造方法允许的修饰符及继承关系，给出编译期错误示例。

## 题解

Java构造方法用于初始化新对象，不会被子类继承或重写，因此不能声明为final。给构造方法加final属于语法或修饰符规则错误，编译器就会拒绝，不会等到运行时再发生所谓“继承冲突”。

```java
class ParentTechGuide {
    ParentTechGuide() {}
    // final ParentTechGuide() {} // 非法，仅用于说明编译错误
}
class ChildTechGuide extends ParentTechGuide {
    ChildTechGuide() { super(); }
}
```
禁止子类继承应修饰类，禁止重写某实例方法则修饰方法。子类构造通过super调用父类构造完成父类部分初始化，这种调用关系与继承构造方法不同。

构造方法可以按参数重载，并有访问控制；private构造能限制外部创建路径，但不等于给构造“加锁”或让对象不可变。分析问题时先区分类、方法、构造与变量分别允许什么修饰，避免把同一个关键词效果互相套用。
