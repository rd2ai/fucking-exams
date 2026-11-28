# HashSet和TreeSet怎样去重与排序，比较器要注意什么？

## 题目

比较两种集合判断重复的依据、顺序及常见复杂度。

## 题解

HashSet基于哈希表，适合主要做去重和成员判断的场景，正常哈希分布下常见操作平均为常数级。遍历顺序没有稳定排序保证。TreeSet基于有序树，添加、删除和查找通常为O(log n)，还能查询上下界。

```java
var scoresTechGuide = new java.util.TreeSet<Integer>();
scoresTechGuide.add(80);
scoresTechGuide.add(95);
scoresTechGuide.add(80);
System.out.println(scoresTechGuide);           // [80, 95]
System.out.println(scoresTechGuide.ceiling(90)); // 95
```

自定义对象放HashSet，需要让equals和hashCode遵守一致契约。TreeSet依据compareTo或Comparator的结果决定顺序，比较为0时视为同一个集合元素。仅按姓名排序时，同名不同ID可能被合并；需要同时保留时应把ID纳入比较规则。

集合中影响哈希或排序的字段应保持稳定。原地修改这些字段后，元素可能位于错误位置，查找和删除会出现意外。
