# std::map与std::unordered_map怎样组织数据、选择与分析复杂度？

## 题目

比较C++有序map与unordered_map的组织、复杂度和使用边界。

## 题解

std::map按键的比较关系保持有序，常见实现是平衡搜索树，查找、插入和删除通常是O(log n)。std::unordered_map使用哈希桶，平均查改可达O(1)，冲突严重时最坏可能退化。

```cpp
#include <map>
#include <unordered_map>
int main() {
    std::map<int, int> orderedTechGuide{{2, 20}, {1, 10}};
    auto firstTechGuide = orderedTechGuide.lower_bound(1);
    std::unordered_map<int, int> hashedTechGuide;
    hashedTechGuide.reserve(100);
    hashedTechGuide.emplace(1, 10);
}
```
有序需求直接影响接口。范围和前驱后继适合map；只做键查找可评估哈希。哈希结构要关注负载因子、哈希质量与重哈希成本，不能只背平均复杂度。

map键的等价由比较器决定，unordered_map的相等判断应与哈希一致。迭代顺序与失效规则也不同，尤其重哈希会影响迭代器。真实选择还看元素大小、分配、局部性和攻击输入，按负载测量。
