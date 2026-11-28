# 怎样估算Java对象占用内存，为什么只加字段大小容易算错？

## 题目

区分浅大小与保留大小，说明对象头、引用、对齐及测量方法。

## 题解

Java对象的浅大小包含对象头、实例字段和对齐填充。引用字段在对象自身中占一个引用槽，所指向的String、数组等通常是另外的对象，需要继续计算对象图。

#### 用具体布局核对
HotSpot中的对象头、压缩引用、对象对齐和字段布局会受JDK版本与启动参数影响。可在与线上相同的运行配置下使用JOL查看布局，用Instrumentation.getObjectSize观察浅大小。

```java
// 依赖JOL；示例类可放入同名Java源文件。
public class ObjectSizeTechGuide {
    static class PriceTechGuide {
        long itemId;
        long amount;
        String currency;
    }
    public static void main(String[] args) {
        System.out.println(org.openjdk.jol.info.ClassLayout
            .parseInstance(new PriceTechGuide()).toPrintable());
    }
}
```

#### 从单对象到整体容量
估算十万条价格时，还要计入容器、数组空位、Map节点和装箱等开销。多个对象共享同一个币种字符串时，整体对象图不应把共享对象反复相加；长期保留的对象数量也可能与请求创建数量不同。

用Heap Dump和分析工具核对实例数、浅大小与保留大小，再留出GC与波动空间。保留大小描述移除某个引用支配关系后可释放的对象范围，需要结合对象图解释。
