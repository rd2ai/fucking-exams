# 栈和队列的访问顺序、基本操作与应用场景有什么区别？

## 题目

比较栈和队列的访问顺序、操作与典型用途，展示Java用法。

## 题解

栈是后进先出，最后压入的元素最先弹出，适合括号匹配、回溯和显式调用帧。队列是先进先出，先进入的元素先处理，适合任务排队和广度优先遍历。

```java
var stackTechGuide = new java.util.ArrayDeque<Integer>();
stackTechGuide.push(1);
stackTechGuide.push(2);
int topTechGuide = stackTechGuide.pop(); // 2
var queueTechGuide = new java.util.ArrayDeque<Integer>();
queueTechGuide.offer(1);
queueTechGuide.offer(2);
int frontTechGuide = queueTechGuide.poll(); // 1
```
这是方法中的局部示例。Deque能支持两端操作，同一容器可按规则用作栈或队列；空容器时poll与remove、peek与get等接口的返回或异常语义要分别核对。

抽象顺序不规定唯一底层结构。数组通常局部性好，链式结构有节点与指针成本；动态数组扩容可能出现单次搬迁。多线程使用并发或阻塞容器，设置容量形成背压，普通ArrayDeque并非线程安全。
