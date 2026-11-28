# Java有哪些基本类型，各占多少位，和对象存储有什么关系？

## 题目

列出8种基本类型，区分数值范围、字符编码单元和JVM对象内存占用。

## 题解

Java有8种基本类型。整数位宽固定：byte为8位、short为16位、int为32位、long为64位，均为有符号整数。float为32位、double为64位浮点类型，char为16位无符号UTF-16代码单元，boolean取true或false。

```java
int countTechGuide = 10;
long totalTechGuide = 3_000_000_000L;
double ratioTechGuide = 1.0 / 3;
char letterTechGuide = 'A';
boolean readyTechGuide = true;
```

位宽说明值的表示范围，类实例中的实际占用还会受对象头、字段布局和对齐影响。boolean在不同存储位置的实现也需要具体看运行时，Java语言层面没有统一规定它必须恰好占1字节。

一个Unicode补充字符可能需要两个char构成代理对。处理完整字符时，可按code point遍历，而非默认每个char就是一个完整字符。金额等要求十进制精确计算的场景通常采用整数最小货币单位或BigDecimal。
