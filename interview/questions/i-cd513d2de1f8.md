# ArrayList 删除中间元素时，底层会发生什么？

## 题目

以 OpenJDK 里的 ArrayList.remove(int) 为例，说明删除中间元素后，数组和列表长度如何变化。

## 题解

假设列表是 [A, B, C, D]，调用 `remove(1)` 后，先记住要返回的 B，再把后面的 C、D 向左搬一格。这次移动通常由 `System.arraycopy` 完成。

搬完的底层数组暂时像 [A, C, D, D]。ArrayList 会把原末尾的槽位置空，再把逻辑长度变成 3，底层数组容量通常保持原样。置空移除了列表对该槽位旧对象的引用，至于对象何时回收还要看其他引用。

```java
var listTechGuide = new java.util.ArrayList<>(java.util.List.of("A", "B", "C", "D"));
String removed = listTechGuide.remove(1);
System.out.println(removed);       // B
System.out.println(listTechGuide); // [A, C, D]
```

删除中间元素的成本主要在搬动后缀，最坏是 O(n)。删最后一个元素没有后缀要搬，仍要清理原槽位并更新长度。
