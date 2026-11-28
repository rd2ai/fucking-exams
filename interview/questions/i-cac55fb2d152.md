# Java内存模型怎样约束可见性、有序性与线程通信？

## 题目

解释Java内存模型的happens-before规则，区分JMM与运行时堆栈划分。

## 题解

JMM描述线程怎样通过共享内存交互，规定读操作可以观察哪些写入，以及同步动作之间的顺序关系。堆和栈是运行时存储区域话题，和JMM关注层次不同。

happens-before建立可见性与顺序保证。同线程程序顺序、解锁到后续同锁加锁、volatile写到相应后续读，以及start、join等规则可以连接成跨线程关系。

下面是安全发布一个普通字段的简化示例，需要发布线程先调用publish，再由另一线程调用read：

```java
class PublishTechGuide {
    private int value;
    private volatile boolean ready;
    void publishTechGuide() { value = 42; ready = true; }
    int readTechGuide() { return ready ? value : -1; }
}
```
读到相应ready=true后，前面的value写入可通过volatile关系获得可见性。volatile不把多个普通读改写合成事务，计数和跨字段约束还需原子类或锁。正确同步后再由编译器和硬件优化实现，不应靠猜测缓存何时刷新维护业务正确性。
