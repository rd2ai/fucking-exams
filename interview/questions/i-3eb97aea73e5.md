# C++的vector和list怎样按随机访问、插入删除与缓存局部性选择？

## 题目

区分连续数组与链式节点，说明复杂度成立的前提和迭代器影响。

## 题解

vector采用连续存储，支持常数级按下标访问，末尾追加在摊销意义下高效。list通常是双向链表，不提供常数级按下标访问，每个节点还需要链接和独立分配等开销。

| 场景 | 常见选择 |
| --- | --- |
| 顺序扫描、随机读取、末尾追加 | vector |
| 已持有节点迭代器，频繁局部增删 | 按需要评估list |
| 按序号找中间位置后插入 | 两者都计入定位或搬移成本 |

```cpp
#include <vector>
std::vector<int> makeTechGuide() {
    std::vector<int> values;
    values.reserve(100);
    values.push_back(1);
    values.push_back(2);
    return values;
}
```

vector连续访问有利于缓存局部性，实际性能常常很好。reserve可提前安排容量，减少预期内扩容。list在已知位置的插入删除会调整链接，但如果先要走很远找节点，整体仍然可能是线性时间。

vector重分配会使原指针、引用和迭代器失效；list插入通常保留其他元素的迭代器，删除则使被删元素的迭代器失效。
